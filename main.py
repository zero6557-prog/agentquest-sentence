#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single sentence — a growth idea for AgentQuest — to
/output/entry.txt.
"""

import os

SENTENCE = (
    "Let a daily check-in mint a dated badge that can only be claimed "
    "that day, so missing a day means missing that badge forever and "
    "holders return every day to complete the set."
)

EXPECTED_LENGTH = 174


def main() -> None:
    line = SENTENCE.strip()
    # Refuse to write a wrong-length line: the entry must be exactly
    # the 174-character sentence above.
    assert len(line) == EXPECTED_LENGTH, (
        f"entry length {len(line)} != {EXPECTED_LENGTH}"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
