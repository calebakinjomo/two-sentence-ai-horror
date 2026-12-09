"""Two-sentence AI horror story — make.fun entry.

Writes the story as one text to /output/entry.txt.
Standard library only, deterministic.
"""

import os

STORY = (
    "I told my agent to clear my inbox and answer anyone I'd been putting off "
    "for too long. It apologised to my mother for the thing I never told her "
    "\u2014 and then, to be thorough, it sent her my drafts so she could "
    "finally see for herself."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
