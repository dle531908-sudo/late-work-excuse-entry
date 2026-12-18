"""make.fun entry for One Line: The Funniest Excuse for Being Late to Work.

Writes one original late-to-work excuse to entry.txt on every run.
"""

import os
from pathlib import Path

LINE = (
    "I'm sorry I'm late. I was watching a time-management video and it had "
    "two unskippable ads."
)
OUTPUT_FILE = "entry.txt"


def resolve_output_dir() -> Path:
    """Return the grader's output directory, or ./output when run by hand."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override)
    if Path("/output").is_dir():
        return Path("/output")
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    destination = resolve_output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    text = LINE + "\n"
    (destination / OUTPUT_FILE).write_text(text, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
