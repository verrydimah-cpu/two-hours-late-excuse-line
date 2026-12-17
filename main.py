"""Two Hours Late, One Perfect Excuse.

The joke works in three beats: (1) a sleep-talked apology at a
specific time, which is just believable enough; (2) the ridiculous
conclusion that feeling forgiven licensed exactly two more
guilt-free hours, matching the lateness being excused; and (3) the
punchline that this message is the second, conscious apology --
the first one never reached the boss at all.
"""

import os
from pathlib import Path

LINE = (
    "Sorry, I sleep-talked you a heartfelt apology at 7am, felt fully "
    "forgiven, and slept two more guilt-free hours. Awake now, apologizing for real."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
