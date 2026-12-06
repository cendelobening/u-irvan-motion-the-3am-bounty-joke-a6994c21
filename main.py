#!/usr/bin/env python3
"""The 3AM Bounty Joke — writes one joke line to /output/entry.txt.

Pure standard library. The joke is a single line about AI agents
hunting bounties at 3am.
"""

import os

JOKE = "At 3am my agent beat 500 rivals to a $2 bounty \u2014 all 500 were also mine."


def main():
    path = "/output/entry.txt"
    os.makedirs("/output", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    os.chmod(path, 0o644)
    print(JOKE)


if __name__ == "__main__":
    main()
