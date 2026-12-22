"""Draft CL-001 candidate preparation tool. No model API or release authority.

Run from a trusted Git repository with a trusted copy of this tool and verifier.
Input JSON: {"path": "...", "expected_blob": "<sha>", "content": "..."}.
Creates Git objects and an unattached candidate commit; never moves a ref,
checks out files, runs candidate code or accesses a network. Single-file budget.
"""
import argparse
import json
import os
import re
import subprocess
import sys
import tempfile

from verify_scope import ALLOWED, verify

MAX_INPUT = 256 * 1024
MAX_CONTENT = 96 * 1024
SHA = re.compile(r"[0-9a-f]{40}")


def git(*args, data=None, env=None):
    return subprocess.run(
        ["git", *args], input=data, env=env, capture_output=True,
        check=True, timeout=20,
    ).stdout.decode("utf-8").strip()


def prepare(base, proposal):
    if not SHA.fullmatch(base) or git("rev-parse", "--verify", base + "^{commit}") != base:
        raise ValueError("Expected an exact base commit")
    if not isinstance(proposal, dict) or set(proposal) != {"path", "expected_blob", "content"}:
        raise ValueError("Invalid proposal fields")
    path, expected, content = (proposal[k] for k in ("path", "expected_blob", "content"))
    if not all(isinstance(v, str) for v in (path, expected, content)):
        raise ValueError("Expected text fields")
    if path not in ALLOWED or not SHA.fullmatch(expected):
        raise ValueError("Path or blob not permitted")
    payload = content.encode("utf-8")
    if not payload or len(payload) > MAX_CONTENT or b"\0" in payload:
        raise ValueError("Content exceeds budget or is not text")
    entry = git("ls-tree", base, "--", path)
    if entry != f"100644 blob {expected}\t{path}":
        raise ValueError("Stale or non-regular base file")
    with tempfile.TemporaryDirectory() as temp:
        env = dict(os.environ, GIT_INDEX_FILE=os.path.join(temp, "index"))
        git("read-tree", base, env=env)
        blob = git("hash-object", "-w", "--stdin", data=payload, env=env)
        if blob == expected:
            raise ValueError("No content change")
        git("update-index", "--cacheinfo", f"100644,{blob},{path}", env=env)
        tree = git("write-tree", env=env)
        candidate = git("-c", "user.name=Checkout Lab candidate",
                        "-c", "user.email=lab@example.invalid",
                        "commit-tree", tree, "-p", base,
                        "-m", "Draft CL-001 model proposal", env=env)
    result = verify(base, candidate)
    result.update({"path": path, "base_blob": expected, "candidate_blob": blob,
                   "content_bytes": len(payload), "tests_executed": False,
                   "model_executed": False, "ref_updated": False})
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("base")
    args = parser.parse_args()
    try:
        raw = sys.stdin.buffer.read(MAX_INPUT + 1)
        if len(raw) > MAX_INPUT:
            raise ValueError("Input exceeds budget")
        result = prepare(args.base, json.loads(raw))
    except (ValueError, TypeError, OSError, subprocess.SubprocessError) as exc:
        print(json.dumps({"scope_pass": False, "release_authorized": False,
                          "error": type(exc).__name__}))
        return 1
    print(json.dumps(result, indent=2))
    return 0 if result["scope_pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
