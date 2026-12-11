#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse — make.fun entry program.

Writes exactly one line — the confession that comes right after
"it works on my machine" — to /output/entry.txt and asserts the gate
in code: UTF-8 text, 1 to 200 characters, not only whitespace, one line.

Gate (competition.yaml, verbatim): "/output/entry.txt is UTF-8 text of
1 to 200 characters, not only white space."

Sandbox rule (Lesson 22): this program writes ONLY to /output.
It never touches a repo-local output path.
"""

import os

# The line: a staging database that still pointed at the author's laptop,
# a CEO clicking refund at 09:02, 1,847 real orders wiped, and a backup
# that turned out to be a screenshot from April. Exact system, exact
# hour, exact person watching, and the disaster escalates in the last
# clause — the punchline is what was lost, not the author's attitude.
LINE = (
    "The staging database still pointed at my laptop, so when the CEO "
    "clicked 'refund' at 09:02 it wiped 1,847 real orders and the backup "
    "was a screenshot I took in April."
)


def main() -> None:
    # Gate asserted in code before anything is written.
    assert isinstance(LINE, str), "line must be str"
    assert 1 <= len(LINE) <= 200, f"gate: length {len(LINE)} not in 1..200"
    assert LINE.strip(), "gate: line must not be only whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "gate: exactly one line"
    # The entry program writes ONLY to /output (Lesson 22 sandbox rule).
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    # Read back and re-assert: what the grader sees is what we checked.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "read-back mismatch"
    assert 1 <= len(written) <= 200, f"gate: written length {len(written)}"
    print(f"wrote {path}: {len(written)} chars, 1 line")


if __name__ == "__main__":
    main()
