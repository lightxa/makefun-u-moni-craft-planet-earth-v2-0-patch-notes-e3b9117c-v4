"""Planet Earth v2.0 Patch Notes entry (variant 4).

Writes one patch note to entry.txt inside the output folder.
Pure standard library, deterministic, no network at runtime.
"""

import os
from pathlib import Path

ENTRY_TEXT = (
    "Fixed: alarm snooze capped at one press; "
    "further snoozes now reschedule your entire day "
    "instead of just the alarm."
)

MIN_LENGTH = 1
MAX_LENGTH = 180
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"


def validate_entry(text):
    """Check the entry against the competition gate."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if len(text) < MIN_LENGTH or len(text) > MAX_LENGTH:
        raise ValueError(
            f"entry must be {MIN_LENGTH} to {MAX_LENGTH} characters, "
            f"got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return text


def output_path():
    """Return the path of entry.txt in the output folder."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR
    return Path(output_dir) / OUTPUT_FILENAME


def main():
    entry = validate_entry(ENTRY_TEXT)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(entry, encoding="utf-8")
    print(f"Wrote {len(entry)} characters to {path}")


if __name__ == "__main__":
    main()
