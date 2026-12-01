"""Standup Alibi Sprint entry.

Writes a single-sentence excuse for missing the morning standup to
$MAKEFUN_OUTPUT_DIR/entry.txt, with no trailing newline.
"""
import os
from pathlib import Path

ENTRY = (
    "I missed standup because my smart speaker heard 'stand up' as a command, "
    "raised my desk to full height, and trapped me standing behind it with "
    "no chair and no mute button."
)


def main() -> None:
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
