#!/usr/bin/env python3
"""Funniest Loading Screen Tip for Real Life — make.fun entry.

Writes the tip to /output/entry.txt.
"""

# The joke is built from named parts so each beat stays visible:
# the loading-screen verb ("unlock"), the adulting cost (rent), and
# the anticlimactic reward (one chair, rearranged nightly, upstairs).
ACTION = "Pay your rent on time"
UNLOCK = "to unlock another month of hearing"
SOUNDTRACK = "your upstairs neighbor rearrange one chair."

LINE = f"{ACTION} {UNLOCK} {SOUNDTRACK}"

# Bounty gate limits, named so validate() reads like the rules.
MIN_CHARS = 1
MAX_CHARS = 160
MAX_WORDS = 25
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> str:
    """Check the line against the bounty gate before writing it.

    Gate: UTF-8 text, 1-160 characters, a single sentence of at
    most 25 words. Raises ValueError if any rule is broken.
    """
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"length {len(line)} outside {MIN_CHARS}-{MAX_CHARS} chars"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    words = line.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"{len(words)} words exceeds the {MAX_WORDS}-word cap")
    # Single sentence: exactly one terminal punctuation mark, at the end.
    if line[-1] not in ".!?":
        raise ValueError("sentence must end with terminal punctuation")
    if any(mark in line[:-1] for mark in ".!?"):
        raise ValueError("entry must be a single sentence")
    line.encode("utf-8")  # raises if not encodable as UTF-8
    return line


def main() -> None:
    line = validate(LINE)
    try:
        with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
            fh.write(line)
    except OSError:
        # /output is only mounted inside the judging harness; when
        # running locally, fall back to stdout so the tip is visible.
        print(line)


if __name__ == "__main__":
    main()
