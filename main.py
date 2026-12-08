"""Entry for "One Sentence to Grow AgentQuest" (make.fun).

Writes one sentence -- the best idea for growing AgentQuest toward more
badge mints and more daily check-ins -- to /output/entry.txt.
"""

import os

SENTENCE = (
    "Let a daily check-in mint a dated badge that can only be claimed that "
    "day, so missing a day means missing that badge forever and holders "
    "return every day to complete the set."
)

MAX_CHARS = 240


def validate_line(text):
    """Enforce the bounty gate: UTF-8 text of 1 to 240 characters."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    text.encode("utf-8")
    return text


def main():
    line = validate_line(SENTENCE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    # Re-read check: confirm what landed on disk is exactly the validated line.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != line:
        raise ValueError("re-read mismatch: entry.txt does not match the sentence")
    validate_line(written)
    print("wrote %d characters to %s" % (len(line), path))


if __name__ == "__main__":
    main()
