"""Entry for make.fun bounty "Vibe Check".

Writes one line naming the vibe the codebase gives off to
/output/entry.txt. Gate: 1-199 UTF-8 characters, one sentence.
"""

import os

# The line is built from named parts so each beat can be tuned alone:
# the house it feels like, what still works, and the mystery left behind.
HOUSE = "My codebase gives off 'haunted house with good Wi-Fi' energy:"
ROOMS = "every room works, nobody knows why,"
MYSTERY = "and the previous owner left comments in a language no one speaks."

MAX_CHARS = 199


def build_line() -> str:
    """Assemble the single-sentence vibe check."""
    return " ".join([HOUSE, ROOMS, MYSTERY])


def main() -> None:
    line = build_line()
    assert 1 <= len(line) <= MAX_CHARS, f"line is {len(line)} chars, gate is 1-{MAX_CHARS}"
    assert line.count(".") >= 1, "line must read as a finished sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
