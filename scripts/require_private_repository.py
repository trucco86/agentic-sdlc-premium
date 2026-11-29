"""Fail closed when a workflow would process or upload private editorial content."""
import json
import sys
from pathlib import Path


def validate_repository_metadata(metadata):
    if not isinstance(metadata, dict) or metadata.get("private") is not True:
        raise ValueError(
            "Repository visibility is not private; refusing to process or upload editorial content."
        )


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 1:
        print("Usage: require_private_repository.py <repository-metadata.json>", file=sys.stderr)
        return 2
    try:
        metadata = json.loads(Path(argv[0]).read_text(encoding="utf-8"))
        validate_repository_metadata(metadata)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"::error::{exc}", file=sys.stderr)
        return 1
    print("Repository visibility verified as private.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
