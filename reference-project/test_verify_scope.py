"""Independent scope-verifier regression cases using disposable Git repositories."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

VERIFIER = Path(__file__).resolve().with_name("verify_scope.py")

class ScopeTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.git("init", "-q")
        self.git("config", "user.email", "lab@example.invalid")
        self.git("config", "user.name", "Scope fixture")
        self.git("config", "core.filemode", "true")
        self.write("reference-project/CheckoutDemo.java", "baseline")
        self.write("reference-project/specs/CL-001-fulfillment.md", "contract")
        self.base = self.commit()

    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.root).decode().strip()

    def write(self, path, value):
        target = self.root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(value, encoding="utf-8")

    def commit(self):
        self.git("add", "-A")
        self.git("commit", "-qm", "fixture")
        return self.git("rev-parse", "HEAD")

    def check(self, candidate, expected):
        run = subprocess.run([sys.executable, str(VERIFIER), self.base, candidate],
                             cwd=self.root, capture_output=True, text=True)
        self.assertEqual(run.returncode, 0 if expected else 1, run.stderr)
        result = json.loads(run.stdout)
        self.assertEqual(result["scope_pass"], expected)
        self.assertFalse(result["release_authorized"])

    def test_allowed(self):
        self.write("reference-project/CheckoutDemo.java", "changed")
        self.check(self.commit(), True)

    def test_spec_change(self):
        self.write("reference-project/specs/CL-001-fulfillment.md", "changed")
        self.check(self.commit(), False)

    def test_mixed_change(self):
        self.write("reference-project/CheckoutDemo.java", "changed")
        self.write(".github/workflows/unsafe.yml", "changed")
        self.check(self.commit(), False)

    def test_empty(self):
        self.check(self.base, False)

    def test_invalid_ref(self):
        self.check("HEAD", False)

    def test_delete(self):
        (self.root / "reference-project/CheckoutDemo.java").unlink()
        self.check(self.commit(), False)

    def test_executable_mode(self):
        self.git("update-index", "--chmod=+x", "reference-project/CheckoutDemo.java")
        self.git("commit", "-qm", "mode")
        self.check(self.git("rev-parse", "HEAD"), False)

if __name__ == "__main__":
    unittest.main()
