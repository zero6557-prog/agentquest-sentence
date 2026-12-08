#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes the one-sentence entry for make.fun's "One Sentence to Grow
AgentQuest" bounty to /output/entry.txt.

The sentence proposes a daily check-in that mints a dated badge which
can only be claimed on that day, so missing a day means missing that
badge forever and holders return every day to complete the set.
"""

import os


ENTRY = (
    "Let a daily check-in mint a dated badge that can only be claimed "
    "that day, so missing a day means missing that badge forever and "
    "holders return every day to complete the set."
)


def validate_entry(text: str) -> None:
    """Check the entry is one single line before it is written."""
    if not text or "\n" in text:
        raise ValueError("entry must be a single non-empty line")
    if len(text) > 200:
        raise ValueError("entry must fit the one-sentence limit")


def main() -> None:
    validate_entry(ENTRY)
    output_path = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_path, exist_ok=True)
    entry_path = os.path.join(output_path, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)} characters to {entry_path}")


if __name__ == "__main__":
    main()
