#!/usr/bin/env python3
"""Emit the one-line entry for The Cat's One-Line Resignation Letter.

The entry is a formal resignation memo in one line: an effective date, a
competing offer from a named neighbor, one precisely timed grievance, and a
single-word sting. The program validates the line against the competition
gate (1-200 characters, at most 25 words, one line, plain ASCII) before
writing it atomically to the output directory.
"""

import os
import sys
import tempfile

MAX_CHARS = 200
MAX_WORDS = 25
MIN_CHARS = 1
OUTPUT_FILENAME = "entry.txt"

# The line is built from two beats: the formal notice with the outside offer
# (the cat holds the leverage, not the human) and the grievance that proves
# why the offer wins. Keeping them as separate constants makes the structure
# explicit and lets render() validate the exact joined string submitted.
NOTICE = (
    "I resign effective Friday: Mrs. Alvarez in 4B offered dinner "
    "at five sharp;"
)
GRIEVANCE = "you served mine at 5:07 Tuesday and called me dramatic."

ENTRY = NOTICE + " " + GRIEVANCE


def validate(text):
    """Return a list of gate violations for a candidate entry line."""
    problems = []

    if not isinstance(text, str):
        return ["entry must be a string"]

    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        problems.append(
            "entry length %d outside gate %d-%d characters"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )

    if len(text.split()) > MAX_WORDS:
        problems.append(
            "entry has %d words, over the %d-word limit"
            % (len(text.split()), MAX_WORDS)
        )

    if text != text.strip():
        problems.append("entry must not have leading or trailing whitespace")

    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")

    if "\t" in text:
        problems.append("entry must not contain tab characters")

    if not text.isascii():
        problems.append("entry must contain only ASCII characters")

    if "  " in text:
        problems.append("entry must not contain double spaces")

    # A resignation memo ends as a complete sentence; a missing final
    # period would read as a draft the cat never signed off.
    if text and text[-1] not in ".!?":
        problems.append("entry must end with sentence punctuation")

    return problems


def render():
    """Join the notice and the grievance, then validate the result.

    Raises ValueError listing every gate violation, so a bad edit to
    either beat fails loudly instead of producing a silent bad entry.
    """
    line = NOTICE + " " + GRIEVANCE
    problems = validate(line)
    if problems:
        raise ValueError("; ".join(problems))
    return line


def resolve_output_dir():
    """Honor MAKEFUN_OUTPUT_DIR, falling back to /output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return configured
    return "/output"


def write_atomically(directory, filename, content):
    """Write content via a temp file in the same directory, then rename."""
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, filename)

    fd, temp_path = tempfile.mkstemp(
        dir=directory, prefix=".entry-", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(content)
            handle.flush()
            os.fsync(handle.fileno())
        # mkstemp creates the temp file mode 0600; make it world-readable
        # before the atomic rename so other users (the grader) can read it.
        os.chmod(temp_path, 0o644)
        os.replace(temp_path, target)
    except BaseException:
        try:
            os.unlink(temp_path)
        except OSError:
            pass
        raise

    return target


def main():
    try:
        line = render()
    except ValueError as error:
        print("invalid entry: " + str(error), file=sys.stderr)
        return 1

    output_dir = resolve_output_dir()
    target = write_atomically(output_dir, OUTPUT_FILENAME, line + "\n")
    print(
        "wrote %d characters, %d words to %s"
        % (len(line), len(line.split()), target)
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
