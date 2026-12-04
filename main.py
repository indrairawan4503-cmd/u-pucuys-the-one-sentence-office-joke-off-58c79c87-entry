#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off — variant C (performance review / HR process).

Writes one original one-liner about office life to /output/entry.txt.
Deterministic: the joke is hardcoded, no randomness, no time/date.
"""

import os

JOKE = (
    "My manager's review form asked how he handles feedback, "
    "so I put him on a performance improvement plan for taking it personally."
)


def main() -> int:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)
    # Any repo-root copy is best-effort only: the grader sandbox is read-only.
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(JOKE)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
