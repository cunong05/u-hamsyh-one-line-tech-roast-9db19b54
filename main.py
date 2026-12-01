#!/usr/bin/env python3
"""One-Line Tech Roast — make.fun bounty u-hamsyh-one-line-tech-roast-9db19b54.

Writes a single line roasting tech/AI to /output/entry.txt (the gate
requires UTF-8 text of 1 to 160 characters, not only whitespace).
"""

import os

ENTRY = (
    "AI promised to do my job, and now I spend my days babysitting "
    "a chatbot that confidently invents meetings I never had."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    # Validation gate: the entry must be exactly one line of 1-160
    # characters, no trailing newline, not only whitespace — otherwise
    # the sealed scorer marks it invalid and it never reaches the judge.
    if not ENTRY or not ENTRY.strip():
        raise SystemExit("entry is empty or only whitespace")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("entry must be a single line")
    if len(ENTRY) > 160:
        raise SystemExit(f"entry is {len(ENTRY)} chars, over the 160-char gate")
    if ENTRY != ENTRY.strip():
        raise SystemExit("entry has leading/trailing whitespace")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
