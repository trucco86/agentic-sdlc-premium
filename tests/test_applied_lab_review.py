"""Run the exact Java shown in the localized source-page correction notes."""
import html
import os
import re
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

from scripts.reader_polish import LAB_REVIEW_NOTES, VERIFIED_JAVA_EXAMPLES, technical_note


class AppliedLabTests(unittest.TestCase):
    def test_localized_notes_preserve_links_and_code(self):
        self.assertEqual(set(LAB_REVIEW_NOTES), {220, 225, 235, 244, 259, 271, 295, 302, 307, 315})
        self.assertEqual(set(VERIFIED_JAVA_EXAMPLES), {244, 259, 271, 295, 307})
        for n, (copy, refs) in LAB_REVIEW_NOTES.items():
            self.assertEqual(len(copy), 2)
            for lang in ("pt-BR", "en"):
                markup = technical_note(n, lang)
                self.assertIn(f'lang="{lang}"', markup)
                self.assertIn("lab-review", markup)
                for _, url in refs:
                    self.assertIn(f'href="{url}"', markup)
                if n in VERIFIED_JAVA_EXAMPLES:
                    filename, code = VERIFIED_JAVA_EXAMPLES[n]
                    self.assertIn(html.escape(code), markup)
                    self.assertIn(f"java {filename}", markup)
                    self.assertIn("<details>", markup)
                else:
                    self.assertNotIn("<details>", markup)

    def test_java_examples_execute_positive_and_negative_cases(self):
        # Prefer the preinstalled Java 21 on CI runners. No dependency downloads.
        home = os.environ.get("JAVA_HOME_21_X64")
        java = str(Path(home, "bin", "java")) if home and Path(home, "bin", "java").is_file() else shutil.which("java")
        if not java:
            if os.environ.get("CI"):
                self.fail("Java source-file launcher required in CI")
            self.skipTest("Java runtime unavailable locally")
        expected = {
            244: ["fresh", "missing evidence", "equal blank identifiers", "different merge group", "different policy", "expired at boundary", "future timestamp", "older than local policy", "missing timestamp", "failed invariant", "failed tests", "nonpositive maximum age"],
            259: ["independent proofs", "missing control", "duplicate control", "self approval", "unrecognized approver", "author verifies own change", "wrong verifier role", "unbound policy", "missing run", "signature rejected", "failed control"],
            271: ["baseline weak suite passes", "baseline boundary suite passes", "mutant survives weak suite", "boundary suite kills mutant"],
            295: ["valid evidence", "missing evidence", "empty digests", "null digest",
                  "malformed digest", "digest mismatch", "untrusted signer", "contract failure",
                  "security failure", "unhealthy canary", "readback failure", "missing commit"],
            307: ["authorized", "missing id", "blank id", "wrong status value",
                  "missing status", "wrong HTTP status", "null body", "null response",
                  "extra unrelated field"],
        }
        with tempfile.TemporaryDirectory() as directory:
            for n, (filename, code) in VERIFIED_JAVA_EXAMPLES.items():
                with self.subTest(page=n):
                    path = Path(directory, filename)
                    path.write_text(code, encoding="utf-8")
                    result = subprocess.run([java, str(path)], capture_output=True, text=True, timeout=60)
                    self.assertEqual(result.returncode, 0, result.stderr)
                    self.assertEqual(result.stdout.splitlines(), [f"PASS: {name}" for name in expected[n]])
                    # Mutate the first positive expectation: failure must surface even without -ea.
                    mutant = re.sub(r"(?ms)(^[ \t]+check\(.*?), true\);", r"\1, false);", code, count=1)
                    self.assertNotEqual(mutant, code)
                    path.write_text(mutant, encoding="utf-8")
                    result = subprocess.run([java, str(path)], capture_output=True, text=True, timeout=60)
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn("AssertionError", result.stderr)


if __name__ == "__main__":
    unittest.main()
