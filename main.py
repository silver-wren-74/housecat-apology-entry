"""Sincerely Not Sorry: A Housecat's One-Line Apology — make.fun entry.

Writes a single one-sentence apology from a housecat for knocking a full
cup of coffee onto a keyboard to /output/entry.txt (gate: 1-200 UTF-8
characters, not only whitespace). Deterministic: the same line every run.
"""
import os

# One sentence, cat POV, zero remorse: the mug blocked the sunbeam, so the
# spill is a relocation, not an accident — and the joke lands on the last
# three words. 112 chars, 112 bytes (ASCII only).
LINE = "Sorry your coffee's on the keyboard, the mug was in my sunbeam, so I moved it to the floor, where drinks belong."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
