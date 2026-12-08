"""Houseplant's one-line performance review of its caretaker.

Winner of a 3-variant blind self-judge: the formal "Annual review" frame
is the plant itself acting as the manager, judging its human, with a dry
verdict as the last word.
"""

import os

LINE = "Annual review: punctual with sunlight, unreliable with water. Growth stalled pending management."


def main():
    text = LINE.strip()
    if not 1 <= len(text) <= 199:
        raise ValueError("entry must be 1-199 characters, got %d" % len(text))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
