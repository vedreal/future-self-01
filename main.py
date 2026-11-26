"""Texts from your future self.

Entry for the make.fun bounty
u-motasimfuad-texts-from-your-future-self-dd44595e.

The text: a message from the writer's future self, sent back
to the present self. The "I'll start Monday" plan finally
worked — in 2029. The twist is the secret: the plan only
worked once it started on a Wednesday, and the future self
refuses to explain why. A specific voice, a flash of
recognition, and a punchline that arrives fast.

The program writes the single text message to /output/entry.txt.
"""

import os

ENTRY = (
    "Future self here. Your 'I'll start Monday' plan finally "
    "worked — in 2029. The secret was starting on a Wednesday. "
    "Don't ask why."
)


def main() -> None:
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry must not be empty or whitespace only")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
