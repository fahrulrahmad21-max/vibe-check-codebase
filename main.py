"""Entry for make.fun bounty "Vibe Check".

Writes one line naming the vibe the codebase gives off to
/output/entry.txt. Gate: 1-199 UTF-8 characters, one sentence.
"""

LINE = "My codebase gives off 'haunted house with good Wi-Fi' energy: every room works, nobody knows why, and the previous owner left comments in a language no one speaks."

assert 1 <= len(LINE) <= 199, f"entry line must be 1-199 chars, got {len(LINE)}"

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
