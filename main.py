"""What Your Smart Fridge Judges You For at 2 AM — make.fun text entry.

Prints the entry line and also writes the exact same text to
/output/entry.txt, which is where the grader reads it.
"""

# Construction notes:
# - One sentence only, so the escalation has to happen inside the commas:
#   a counted offence ("Fourth opening"), a timestamp as evidence, then a
#   courtroom the food has organised against the human.
# - The cheese testifying is the smallest, most specific witness available,
#   which is why it lands harder than the restraining order before it.

import os

ENTRY = (
    "Fourth opening tonight, 2:07 a.m.: the leftovers have filed a "
    "restraining order, and the cheese has agreed to testify."
)

OUTPUT_PATH = "/output/entry.txt"


def char_count():
    """Return the entry length, for a quick self-check against the cap."""
    return len(ENTRY)


def write_entry(path=OUTPUT_PATH):
    """Write ENTRY to path, creating the directory; tolerate OSError."""
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        # Local runs may not have a writable /output; printing still counts.
        pass


def main():
    print(ENTRY)
    write_entry()


if __name__ == "__main__":
    main()
