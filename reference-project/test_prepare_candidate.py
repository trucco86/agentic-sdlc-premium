"""Transactional candidate preparation tests using isolated temporary Git repositories."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

TOOL = Path(__file__).resolve().with_name("prepare_candidate.py")
FILE = "reference-project/web/app.js"


class CandidateTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.git("init", "-q")
        self.git("config", "user.name", "Fixture")
        self.git("config", "user.email", "fixture@example.invalid")
        self.target = self.root / FILE
        self.target.parent.mkdir(parents=True)
        self.target.write_text("baseline")
        self.git("add", ".")
        self.git("commit", "-qm", "baseline")
        self.base = self.git("rev-parse", "HEAD")
        self.blob = self.git("rev-parse", "HEAD:" + FILE)

    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.root).decode().strip()

    def run_tool(self, changes=None, base=None, expected=0):
        proposal = {"path": FILE, "expected_blob": self.blob, "content": "candidate"}
        proposal.update(changes or {})
        result = subprocess.run([sys.executable, str(TOOL), base or self.base],
                                input=json.dumps(proposal), text=True, cwd=self.root,
                                capture_output=True, timeout=30)
        self.assertEqual(result.returncode, expected, result.stderr + result.stdout)
        report = json.loads(result.stdout)
        self.assertFalse(report["release_authorized"])
        self.assertEqual(self.git("rev-parse", "HEAD"), self.base)
        self.assertEqual(self.target.read_text(), "baseline")
        self.assertEqual(self.git("status", "--porcelain"), "")
        return report

    def test_permitted_creates_candidate_without_ref_change(self):
        report = self.run_tool()
        self.assertTrue(report["scope_pass"])
        self.assertEqual(report["changed"], [FILE])
        self.assertEqual(self.git("show", report["candidate"] + ":" + FILE), "candidate")
        self.assertFalse(report["tests_executed"])
        self.assertFalse(report["model_executed"])

    def test_forbidden_path(self):
        self.run_tool({"path": "reference-project/AGENTS.md"}, expected=1)

    def test_stale_blob(self):
        self.run_tool({"expected_blob": "0" * 40}, expected=1)

    def test_noop(self):
        self.run_tool({"content": "baseline"}, expected=1)

    def test_budget(self):
        self.run_tool({"content": "a" * (96 * 1024 + 1)}, expected=1)

    def test_invalid_base(self):
        self.run_tool(base="HEAD", expected=1)

    def test_extra_field(self):
        self.run_tool({"command": "git push"}, expected=1)

    def test_nul_content(self):
        self.run_tool({"content": "bad\0text"}, expected=1)


if __name__ == "__main__":
    unittest.main()
