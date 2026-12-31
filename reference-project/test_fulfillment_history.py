"""Reproduce the historical CL-001 AC-03 defect and correction.

Uses immutable GitHub commits and the same recorded browser regression for both
snapshots. No ref changes, network requests outside the local Java lab, model
calls, or release approval. Only run on trusted repository history.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

from verify_scope import verify

ROOT = Path(__file__).resolve().parent.parent
BASE = "1302b24c804d8c8b81e09c4738ecc885aa6d2570"
FIX = "ea2c89a31b83f3dbadc4ec3731b8f7dd717144df"
TEST_COMMIT = "be84e062fb2b6d2871b7c96332a67f7853a02a17"
TEST = "reference-project/test_fulfillment_conflict_browser.py"
SOURCE = (
    "reference-project/CheckoutDemo.java",
    "reference-project/web/index.html",
    "reference-project/web/app.js",
    "reference-project/web/style.css",
)
EXPECTED_RED = 'assert conflict == {**original, "fulfillment": changed}'


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, timeout=30)


def replay(commit, test_source):
    with tempfile.TemporaryDirectory(prefix="checkout-history-") as folder:
        tree = Path(folder)
        for path in SOURCE:
            target = tree / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(git("show", f"{commit}:{path}"))
        (tree / TEST).write_bytes(test_source)
        return subprocess.run(
            [sys.executable, TEST], cwd=tree,
            capture_output=True, text=True, timeout=120,
        )


def main():
    # Verify the actual submitted commit, not just a reconstructed fixture.
    result = verify(BASE, FIX)
    if not result["scope_pass"] or result["changed"] != ["reference-project/web/app.js"]:
        raise RuntimeError("Historical change does not match the one-file contract")
    git("merge-base", "--is-ancestor", FIX, TEST_COMMIT)
    if git("rev-parse", "--verify", TEST_COMMIT + "^{commit}").decode().strip() != TEST_COMMIT:
        raise RuntimeError("Historical test is not pinned to a commit")
    test_source = git("show", f"{TEST_COMMIT}:{TEST}")
    red = replay(BASE, test_source)
    # Do not accept a missing browser, startup error, timeout or unrelated failure.
    if red.returncode != 1 or EXPECTED_RED not in red.stderr or not red.stderr.rstrip().endswith("AssertionError"):
        print(red.stdout, red.stderr, file=sys.stderr)
        raise RuntimeError("Baseline did not fail on the expected AC-03 payload assertion")
    print(f"EXPECTED FAIL {BASE}: selected fulfillment did not reach the API")
    green = replay(FIX, test_source)
    if green.returncode != 0 or green.stdout.count("PASS AC-03 ") != 4:
        print(green.stdout, green.stderr, file=sys.stderr)
        raise RuntimeError("Historical fix failed the identical four-scenario regression")
    print(green.stdout, end="")
    print(f"PASS {FIX}: same pinned test {TEST_COMMIT}; scope verified; release not authorized")


if __name__ == "__main__":
    main()
