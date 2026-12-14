"""One line from a phone battery at its last 3%.

Writes the entry text to /output/entry.txt (the program/v1 harness
artifact). Set ENTRY_OUTPUT to another path for local testing.
"""

import os
from pathlib import Path

# The verdict, tightened to a parallel punch: the stranger's sink got
# forty minutes of the owner's day; his mom got one word.
LINE = (
    "I'm at 3% because a stranger unclogging his sink got forty "
    'minutes; your mom got "busy".'
)


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
