#!/usr/bin/env python3
"""Write a one-line excuse for forgetting to reply to a text.

The joke builds in three beats: answering out loud at a red light,
the GPS seeming to approve, and the dashboard being trusted as the
messenger. The punchline lands in the final clause.
"""

import os
from pathlib import Path

LINE = (
    "Sorry, I answered your text out loud at a red light, my GPS said "
    "'continue straight,' and I drove off convinced the dashboard had "
    "delivered it."
)


def main() -> None:
    # The entry file, newline included, must stay within 200 characters.
    assert len(LINE) + 1 <= 200
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
