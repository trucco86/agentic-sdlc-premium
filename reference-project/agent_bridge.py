"""Offline, provider-neutral bridge for the synthetic Checkout Lab.

The operator pins the base, selects a single implementation target, and gives
the model a bounded context packet. A model response is untrusted input.
This bridge never invokes a model, sends context to a service, runs candidate
code, changes refs, or authorizes a release.
"""
import argparse
import json
import subprocess
import sys

from prepare_candidate import MAX_CONTENT, MAX_INPUT, SHA, prepare
from verify_scope import ALLOWED

POLICY_PATHS = ("AGENTS.md", "reference-project/AGENTS.md",
                "reference-project/specs/CL-001-fulfillment.md")
MAX_FILE = 96 * 1024
MAX_CONTEXT = 256 * 1024


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, check=True,
                          timeout=20).stdout


def file_at(base, path):
    entry = git("ls-tree", base, "--", path).decode("utf-8").rstrip("\n")
    parts = entry.split("\t")
    if len(parts) != 2 or parts[1] != path:
        raise ValueError("Missing or ambiguous context path")
    mode, kind, sha = parts[0].split()
    if (mode, kind) != ("100644", "blob") or not SHA.fullmatch(sha):
        raise ValueError("Context requires a regular file")
    if int(git("cat-file", "-s", sha)) > MAX_FILE:
        raise ValueError("Context file exceeds byte budget")
    raw = git("cat-file", "blob", sha)
    if b"\0" in raw:
        raise ValueError("Context requires UTF-8 text")
    return {"path": path, "blob": sha, "content": raw.decode("utf-8")}


def context(base, path, task):
    if not SHA.fullmatch(base) or git("rev-parse", "--verify", base + "^{commit}").decode().strip() != base:
        raise ValueError("Expected exact baseline commit")
    if path not in ALLOWED:
        raise ValueError("Target outside implementation scope")
    if not task.strip() or len(task.encode("utf-8")) > 2048:
        raise ValueError("Task must be 1–2048 UTF-8 bytes")
    files = [file_at(base, p) for p in POLICY_PATHS]
    target = file_at(base, path)
    packet = {
        "schema_version": 1, "base": base, "task": task,
        "policy_context": files, "target": target,
        "instruction": ("Propose one complete replacement of the target file only. "
                        "Respect the pinned specification. Do not alter policy, tests, "
                        "workflows or authorization. Return JSON only, without Markdown. "
                        "If the task cannot fit this scope, stop and escalate."),
        "expected_response": {"path": path, "expected_blob": target["blob"],
                              "content": "Complete replacement UTF-8 source"},
        "limits": {"files": 1, "content_bytes": MAX_CONTENT},
        "model_executed": False, "release_authorized": False,
    }
    if len(json.dumps(packet, ensure_ascii=False).encode("utf-8")) > MAX_CONTEXT:
        raise ValueError("Context exceeds total byte budget")
    return packet


def candidate(base, path, task, proposal):
    packet = context(base, path, task)
    if not isinstance(proposal, dict) or proposal.get("path") != path:
        raise ValueError("Response does not match operator-selected target")
    if proposal.get("expected_blob") != packet["target"]["blob"]:
        raise ValueError("Response is not bound to the baseline")
    result = prepare(base, proposal)
    result["context_schema_version"] = packet["schema_version"]
    result["context_policy_blobs"] = {p["path"]: p["blob"] for p in packet["policy_context"]}
    result["model_executed"] = False
    result["proposal_source"] = "operator_supplied_unverified"
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("context", "candidate"))
    parser.add_argument("base")
    parser.add_argument("path")
    parser.add_argument("task")
    args = parser.parse_args()
    try:
        if args.mode == "context":
            result = context(args.base, args.path, args.task)
        else:
            raw = sys.stdin.buffer.read(MAX_INPUT + 1)
            if len(raw) > MAX_INPUT:
                raise ValueError("Response exceeds byte budget")
            result = candidate(args.base, args.path, args.task, json.loads(raw))
    except (ValueError, TypeError, OSError, subprocess.SubprocessError) as exc:
        print(json.dumps({"scope_pass": False, "release_authorized": False,
                          "model_executed": False, "error": type(exc).__name__}))
        return 1
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0 if args.mode == "context" or result["scope_pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
