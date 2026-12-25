"""Regression tests for the model-neutral, one-file context bridge."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from agent_bridge import POLICY_PATHS
TOOL = Path(__file__).resolve().with_name("agent_bridge.py")
TARGET = "reference-project/web/app.js"
OTHER = "reference-project/web/index.html"

class BridgeTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.git("init", "-q")
        self.git("config", "user.name", "Fixture")
        self.git("config", "user.email", "fixture@example.invalid")
        for path in (*POLICY_PATHS, TARGET, OTHER):
            self.write(path, "baseline:" + path)
        self.git("add", ".")
        self.git("commit", "-qm", "baseline")
        self.base = self.git("rev-parse", "HEAD")
        self.blob = self.git("rev-parse", "HEAD:" + TARGET)

    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.root).decode().strip()

    def write(self, path, content):
        target = self.root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")

    def run_mode(self, mode="context", path=TARGET, base=None, task="A bounded change", response=None, expected=0):
        result = subprocess.run([sys.executable, str(TOOL), mode, base or self.base, path, task],
                                input=json.dumps(response) if response is not None else "",
                                text=True, cwd=self.root, capture_output=True, timeout=30)
        self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
        self.assertEqual(self.git("rev-parse", "HEAD"), self.base)
        report = json.loads(result.stdout)
        self.assertFalse(report["model_executed"])
        self.assertFalse(report["release_authorized"])
        return report

    def proposal(self, **kwargs):
        return {"path": TARGET, "expected_blob": self.blob, "content": "new source", **kwargs}

    def test_context_pins_committed_source_not_worktree(self):
        self.write(TARGET, "dirty")
        report = self.run_mode()
        self.assertEqual(report["target"]["content"], "baseline:" + TARGET)
        self.assertEqual(report["target"]["blob"], self.blob)
        self.assertEqual([p["path"] for p in report["policy_context"]], list(POLICY_PATHS))

    def test_candidate_bound_to_operator_target(self):
        report = self.run_mode(mode="candidate", response=self.proposal())
        self.assertTrue(report["scope_pass"])
        self.assertEqual(report["changed"], [TARGET])
        self.assertEqual(self.git("show", report["candidate"] + ":" + TARGET), "new source")
        self.assertEqual(self.git("status", "--porcelain"), "")

    def test_different_allowed_target_is_rejected(self):
        self.run_mode(mode="candidate", response=self.proposal(path=OTHER, expected_blob=self.git("rev-parse", "HEAD:" + OTHER)), expected=1)

    def test_policy_target_is_rejected(self):
        self.run_mode(path="AGENTS.md", expected=1)

    def test_unpinned_ref_is_rejected(self):
        self.run_mode(base="HEAD", expected=1)

    def test_stale_blob_is_rejected(self):
        self.run_mode(mode="candidate", response=self.proposal(expected_blob="0"*40), expected=1)

    def test_oversized_task_is_rejected(self):
        self.run_mode(task="x"*2049, expected=1)

    def test_proposal_cannot_claim_approval(self):
        self.run_mode(mode="candidate", response=self.proposal(release_authorized=True), expected=1)

if __name__ == "__main__":
    unittest.main()
