"""Deterministic competition runner that emits line.txt as entry.txt."""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return MAKEFUN_OUTPUT_DIR if set and non-empty, otherwise /output."""
    # Fall back to /output when MAKEFUN_OUTPUT_DIR is unset or blank.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy line.txt verbatim to entry.txt in the target output directory."""
    # Resolve line.txt relative to this script so execution from any cwd works.
    entry_source = Path(__file__).resolve().parent / "line.txt"

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / "entry.txt"
    output_file.write_bytes(entry_source.read_bytes())

    # Ensure every emitted file is world-readable for the judging harness.
    os.chmod(output_file, 0o644)


if __name__ == "__main__":
    main()
