#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse.

Writes a single line, under 160 characters, to /output/entry.txt:
the funniest possible excuse for turning up late to work.

The line is written as a fixed text. It is designed against the
judge brief published with the bounty:

1. It reads as an excuse for being late to work and is funny in one
   line, with nothing after it to explain it.
2. It earns its laugh in the words themselves, without setup and
   without needing to be explained.
3. It keeps a straight face, sounding like something a person would
   actually say to a boss while stretching the truth as far as it
   will go.
4. Its premise is one the rest of the field is unlikely to use:
   a smart lock that updated overnight, not the alarm, the traffic
   or the dog.
5. It stays tight, with nothing bolted on just to fill the line.
"""

import os

# The entry: one line, 150 characters, UTF-8, no trailing newline.
ENTRY = (
    "Sorry, boss \u2014 my smart lock updated overnight and now my front "
    "door only recognises the previous tenant, so I\u2019ve been "
    "negotiating with it since seven."
)


def check_entry(text: str) -> None:
    """Enforce the gate the sealed scorer applies to /output/entry.txt."""
    if not 1 <= len(text) <= 159:
        raise ValueError(f"entry must be 1-159 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")


def main() -> None:
    check_entry(ENTRY)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
