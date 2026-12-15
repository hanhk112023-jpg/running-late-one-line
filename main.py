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

# Excuses that were workshopped and struck from the record:
REJECTED = (
    # The cat is vivid, but every late person alive owns this story.
    "My cat sat on my chest and legally became my weighted "
    "blanket, and you don't move a weighted blanket with opinions.",
    # Sweet, yet the GPS apologises more than the driver does.
    "My GPS said 'recalculating' so many times I pulled over "
    "to comfort it, because clearly we were both lost.",
    # A classic key hunt: true, tidy, and forgotten by lunch.
    "My car key hid in the one pocket I never check, in the "
    "coat I swore I wasn't wearing today.",
)

# The blanket keeps its counsel because the escalation is the gag:
# a reasonable negotiation, a retained lawyer, then arbitration —
# three beats, one line, and the snooze button as Exhibit A.
WHY_IT_WINS = "negotiation, loophole, arbitration: lateness as litigation"


def main():
    line = " ".join(EXCUSE.split())
    assert 1 <= len(line) <= 200, len(line)
    assert line not in REJECTED and WHY_IT_WINS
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
