"""Funniest one-line excuse for forgetting to reply (200 characters max)."""

import os
from pathlib import Path

LINE = (
    "I replied in my head so vividly — full paragraphs, punctuation, "
    "even a follow-up — that now my phone is the one feeling left on read."
)


def main() -> None:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
