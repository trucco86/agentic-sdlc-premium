"""Draft CL-001 post-change scope verifier. Run from a trusted checkout.
Not a sandbox, test runner, model executor, or release authorization.
Supply independently recorded full commit IDs, never agent-selected refs.
"""
import argparse
import json
import re
import subprocess
import sys

ALLOWED = frozenset({
    "reference-project/CheckoutDemo.java",
    "reference-project/web/index.html",
    "reference-project/web/app.js",
    "reference-project/web/style.css",
})

def git(*args):
    return subprocess.check_output(["git", *args], stderr=subprocess.PIPE)

def verify(base, candidate):
    for sha in (base, candidate):
        if not re.fullmatch(r"[0-9a-f]{40}", sha):
            raise ValueError("Expected full lowercase commit SHA")
        if git("rev-parse", "--verify", sha + "^{commit}").decode().strip() != sha:
            raise ValueError("Not an exact commit ID")
    git("merge-base", "--is-ancestor", base, candidate)
    raw = git("diff", "--raw", "-z", "--no-renames", base, candidate, "--")
    fields = raw.split(b"\0")
    if fields.pop() != b"" or len(fields) % 2:
        raise ValueError("Unexpected git diff format")
    changed, violations = [], []
    for header, path in zip(fields[::2], fields[1::2]):
        name = path.decode("utf-8", errors="strict")
        oldmode, newmode, _, _, status = header.decode("ascii").split()
        changed.append(name)
        if (name not in ALLOWED or oldmode != ":100644"
                or newmode != "100644" or status != "M"):
            violations.append(name)
    return {"base": base, "candidate": candidate, "changed": changed,
            "violations": violations, "scope_pass": bool(changed) and not violations,
            "release_authorized": False}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("base")
    parser.add_argument("candidate")
    args = parser.parse_args()
    try:
        result = verify(args.base, args.candidate)
    except (ValueError, UnicodeError, subprocess.CalledProcessError, OSError) as exc:
        print(json.dumps({"scope_pass": False, "release_authorized": False,
                          "error": type(exc).__name__}))
        return 1
    print(json.dumps(result, indent=2))
    return 0 if result["scope_pass"] else 1

if __name__ == "__main__":
    sys.exit(main())
