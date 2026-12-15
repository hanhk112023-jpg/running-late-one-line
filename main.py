#!/usr/bin/env python3
"""The funniest reason for running late today, in one line.

The alarm was reasonable. The blanket retained counsel. What should
have been five more minutes became a contract dispute, and the
snooze button is now Exhibit A.
"""

import os
import sys

EXCUSE = (
    "Sorry I'm late — my alarm and I agreed on a five-minute "
    "extension, then my blanket's lawyer found a loophole and "
    "we're still in arbitration."
)


def main():
    line = " ".join(EXCUSE.split())
    assert 1 <= len(line) <= 200, len(line)
    print(line)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
        os.chmod("/output/entry.txt", 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
    sys.exit(0)
