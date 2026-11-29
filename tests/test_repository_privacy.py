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

    def test_content_workflows_check_privacy_before_artifact_upload(self):
        paths = (
            ".github/workflows/editorial.yml",
            ".github/workflows/full-html.yml",
            ".github/workflows/site-prototype.yml",
        )
        for relative_path in paths:
            with self.subTest(path=relative_path):
                workflow = (ROOT / relative_path).read_text(encoding="utf-8")
                guard = workflow.index("python scripts/require_private_repository.py")
                upload = workflow.index("actions/upload-artifact@v4")
                self.assertLess(guard, upload)
                self.assertIn("GH_TOKEN: ${{ github.token }}", workflow)

    def test_pages_publication_is_manual_and_explicit(self):
        workflow = (ROOT / ".github/workflows/publish-pages.yml").read_text(encoding="utf-8")
        self.assertIn("workflow_dispatch:", workflow)
        self.assertIn("confirm_publication:", workflow)
        self.assertIn("if: inputs.confirm_publication == true", workflow)
        self.assertNotIn("\n  push:\n", workflow)
        self.assertLess(
            workflow.index("python scripts/require_private_repository.py"),
            workflow.index("actions/deploy-pages@v4"),
        )


if __name__ == "__main__":
    unittest.main()
