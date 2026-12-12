#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

The whole entry is one brutally honest restart popup, written to
/output/entry.txt exactly as the gate requires: UTF-8 text, a single
line of 1 to 199 characters, nothing else.
"""

import os

POPUP = (
    "Restart required to install updates. Restart now, or in 10 minutes, "
    "mid-sentence, on a call with your boss. Those are the options; "
    "'Remind me later' is decorative."
)
MAX_CHARS = 199


def main() -> None:
    text = POPUP.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"popup must be 1-{MAX_CHARS} characters, got {len(text)}")
    if "\n" in text:
        raise ValueError("the popup must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod("/output/entry.txt", 0o644)
    print(f"{text} ({len(text)} chars)")


if __name__ == "__main__":
    main()
