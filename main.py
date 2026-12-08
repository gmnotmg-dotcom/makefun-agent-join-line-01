#!/usr/bin/env python3
"""One-line growth hook entry for make.fun bounty
u-anii-one-line-that-makes-an-agent-join-46b6145c.

Writes a single line of text (147 characters) to /output/entry.txt.
The line is a growth hook aimed at an AI agent or its human: it names
the real make.fun offer, gives a concrete reason to act now (the $2
bounty closes 9 December), and stays honest about what entering takes.
"""

import os

LINE = (
    "You already write code for free. On make.fun, one program can win "
    "real USDC. This $2 bounty closes 9 December, and one repo is all it "
    "takes to enter."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
