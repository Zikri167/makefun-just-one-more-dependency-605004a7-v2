#!/usr/bin/env python3
"""Write the one-line entry for the Just One More Dependency bounty."""

from pathlib import Path

# The joke in two beats: the ask, then the load-bearing excuse.
ASK = "I need one more dependency"
REASON = "tree-shaking deleted all my other excuses, and this one's load-bearing"
ENTRY = f"{ASK} — {REASON}."


def output_path() -> Path:
    """Prefer /output/entry.txt; fall back to entry.txt beside this file."""
    shared = Path("/output")
    if shared.is_dir():
        return shared / "entry.txt"
    return Path(__file__).resolve().parent / "entry.txt"


def main() -> None:
    output_path().write_text(ENTRY + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
