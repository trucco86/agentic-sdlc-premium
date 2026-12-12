import unittest
from pathlib import Path

from scripts.require_private_repository import validate_repository_metadata


ROOT = Path(__file__).resolve().parents[1]


class RepositoryPrivacyTests(unittest.TestCase):
    def test_private_repository_is_accepted(self):
        self.assertIsNone(validate_repository_metadata({"private": True}))

    def test_public_repository_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "not private"):
            validate_repository_metadata({"private": False})

    def test_missing_or_non_boolean_visibility_is_rejected(self):
        for metadata in ({}, {"private": "true"}, None):
            with self.subTest(metadata=metadata):
                with self.assertRaises(ValueError):
                    validate_repository_metadata(metadata)

    def test_content_workflows_check_privacy_before_processing_and_upload(self):
        requirements = {
            ".github/workflows/editorial.yml": (
                "Check source presence",
                "Build private preview and run QA",
                "Verify private preview preserves source content",
                "Render review images and report",
                "actions/upload-artifact@v4",
            ),
            ".github/workflows/full-html.yml": (
                "Build complete HTML edition",
                "Validate all pages",
                "actions/upload-artifact@v4",
            ),
            ".github/workflows/site-prototype.yml": (
                "Validate local prototype and governance",
                "Enforce editorial content gate",
                "Validate source and independent review evidence",
                "Generate editorial decision report",
                "Audit actual GitHub PR reviews (read only)",
                "Consolidate safe release decision",
                "Render private human review summary",
                "actions/upload-artifact@v4",
            ),
        }
        for relative_path, markers in requirements.items():
            with self.subTest(path=relative_path):
                workflow = (ROOT / relative_path).read_text(encoding="utf-8")
                guard = workflow.index("python scripts/require_private_repository.py")
                self.assertIn("GH_TOKEN: ${{ github.token }}", workflow)
                for marker in markers:
                    with self.subTest(marker=marker):
                        self.assertLess(guard, workflow.index(marker))

    def test_private_artifact_uploads_are_not_unconditional(self):
        workflows = (
            ".github/workflows/editorial.yml",
            ".github/workflows/full-html.yml",
            ".github/workflows/site-prototype.yml",
        )
        for relative_path in workflows:
            with self.subTest(path=relative_path):
                lines = (ROOT / relative_path).read_text(encoding="utf-8").splitlines()
                upload_line = next(
                    index for index, line in enumerate(lines)
                    if "uses: actions/upload-artifact@v4" in line
                )
                step_start = max(
                    index for index in range(upload_line)
                    if lines[index].startswith("      - ")
                )
                step_end = next(
                    (
                        index for index in range(upload_line + 1, len(lines))
                        if lines[index].startswith("      - ")
                    ),
                    len(lines),
                )
                upload_step = "\n".join(lines[step_start:step_end])
                self.assertNotIn("if: always()", upload_step)
                self.assertNotIn("if: failure()", upload_step)
                self.assertIn("if: success()", upload_step)

    def test_pages_publication_is_manual_and_explicit(self):
        workflow = (ROOT / ".github/workflows/publish-pages.yml").read_text(encoding="utf-8")
        self.assertIn("workflow_dispatch:", workflow)
        self.assertIn("confirm_publication:", workflow)
        self.assertIn("if: inputs.confirm_publication == true", workflow)
        self.assertNotIn("\n  push:\n", workflow)
        privacy_gate = workflow.index("python scripts/require_private_repository.py")
        self.assertLess(privacy_gate, workflow.index("Build complete HTML edition"))
        self.assertLess(privacy_gate, workflow.index("actions/upload-pages-artifact@v3"))
        self.assertLess(privacy_gate, workflow.index("actions/deploy-pages@v4"))


if __name__ == "__main__":
    unittest.main()
