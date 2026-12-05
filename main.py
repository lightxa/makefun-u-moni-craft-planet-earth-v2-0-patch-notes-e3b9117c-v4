"""Patch note for the Planet Earth v2.0 update.

One-line changelog entry, written out to entry.txt under /output.
Standard library only. Same output on every run. No network access.
"""

import os
from pathlib import Path

NOTE = "Fixed: alarm snooze capped at one press; further snoozes now reschedule your entire day instead of just the alarm."

LOWER_BOUND = 1
UPPER_BOUND = 180
OUT_DIR = "/output"
FILE_NAME = "entry.txt"


def _rule_not_empty(text):
    return bool(text.strip()), "entry must contain non-space characters"


def _rule_length(text):
    ok = LOWER_BOUND <= len(text) <= UPPER_BOUND
    return ok, "entry must be %d-%d chars, got %d" % (LOWER_BOUND, UPPER_BOUND, len(text))


def _rule_single_line(text):
    return ("\n" not in text and "\r" not in text), "entry must fit on one line"


def _rule_encodable(text):
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False, "entry must be valid UTF-8 text"
    return True, ""


GATE_RULES = (_rule_not_empty, _rule_length, _rule_single_line, _rule_encodable)


def check_entry(text):
    """Run every gate rule; raise on the first failure, else return text."""
    if not isinstance(text, str):
        raise ValueError("entry must be text, not %s" % type(text).__name__)
    for rule in GATE_RULES:
        passed, message = rule(text)
        if not passed:
            raise ValueError(message)
    return text


def resolve_destination():
    """Locate entry.txt inside the configured output directory."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or OUT_DIR
    return Path(base) / FILE_NAME


def emit_entry():
    """Validate the note, then write it out to entry.txt."""
    note = check_entry(NOTE)
    target = resolve_destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(note, encoding="utf-8")
    print("Wrote %d characters to %s" % (len(note), target))


if __name__ == "__main__":
    emit_entry()
