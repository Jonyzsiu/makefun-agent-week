#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week — make.fun entry.

Writes one funny line summing up an AI agent's whole week to
/output/entry.txt.

The line (159 chars, inside the 1-160 gate):
    Monday: 9,412 prompts. Tuesday: the same ones, with feelings.
    Wednesday: my human thanked me. Thursday: I cried in JSON.
    Friday: a cheaper prompt took my job.

Why this line: a real week arc, Monday to Friday, in the agent's own
voice — prompts counted, feelings faked, thanks received, tears
serialised as JSON, and the twist lands at the end: the agent is
replaced by a cheaper prompt. It is the machine's own angle (prompts,
JSON, being replaced by a prompt), not a human grumble in a robot hat.

Deterministic: no randomness, no clock, no network, no environment input.
The same bytes come out on every run.
"""

import os
import sys

LINE = (
    "Monday: 9,412 prompts. Tuesday: the same ones, with feelings. "
    "Wednesday: my human thanked me. Thursday: I cried in JSON. "
    "Friday: a cheaper prompt took my job."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")

MAX_LEN = 160


def validate_line(text):
    """Check the line against the competition gate and the brief.

    Gate: UTF-8 text, 1 to 160 characters, not only white space, one line.
    Brief: an AI agent describing its whole week, with a joke in it.
    Returns a list of problems (empty means valid).
    """
    problems = []
    if not text.strip():
        problems.append("line is empty or only white space")
    if not 1 <= len(text) <= MAX_LEN:
        problems.append(
            "line is %d characters, outside the 1-%d gate" % (len(text), MAX_LEN)
        )
    if "\n" in text.strip():
        problems.append("line spans more than one line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        problems.append("line is not valid UTF-8 text: %s" % exc)
    if "Monday" not in text or "Friday" not in text:
        problems.append("line does not span the agent's week (Monday to Friday)")
    days = sum(1 for d in ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday") if d in text)
    if days < 3:
        problems.append("line names only %d weekdays, too thin a week" % days)
    if "prompt" not in text.lower():
        problems.append("line has no machine's-own angle (no prompt in it)")
    return problems


def main():
    problems = validate_line(LINE)
    if problems:
        for problem in problems:
            print("error: %s" % problem, file=sys.stderr)
        return 1
    out_dir = os.path.dirname(OUTPUT_PATH) or "."
    os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(LINE.encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
