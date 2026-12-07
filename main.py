#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off entry.

Writes one original office-life joke, in exactly one sentence, to
/output/entry.txt.
"""

import os

JOKE = "Our standup meeting is the only place where fifteen people say 'no blockers' and then spend forty minutes explaining why nothing shipped."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)

if __name__ == "__main__":
    main()
