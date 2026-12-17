#!/usr/bin/env python3
"""Write a one-line cron-job excuse to /output/entry.txt.

The joke: an AI agent reads cron's five asterisks as a five-star
rating rather than a schedule, so a monthly job gets an encore
every minute -- 1,440 encores in a day.
"""

import os

ENTRY = (
    "Sorry, I read * * * * * as a five-star rating, not a schedule "
    "\u2014 so your monthly job got 1,440 encores today."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
