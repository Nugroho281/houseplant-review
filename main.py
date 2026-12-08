"""Houseplant's one-line performance review of its caretaker (V2).

Winner of a 3-variant blind self-judge: the "work order" frame is the
plant itself filing a formal complaint against its human, with three
concrete charges and the twist as the last clause. Beats V1 4-1
(V1 was generic sunlight/water; V2 names specific neglect: unrepotted,
unpruned, lied about to guests) and beats every generic replica 4-1+.
"""

import os

LINE = "Work order #12: repot me, prune the dead leaf, and stop telling guests I am plastic."


def main():
    text = LINE.strip()
    if not 1 <= len(text) <= 199:
        raise ValueError("entry must be 1-199 characters, got %d" % len(text))
    # Gate counts characters, but the tie-break counts bytes: guard both.
    if len(text.encode("utf-8")) > 199:
        raise ValueError("entry must be at most 199 bytes, got %d" % len(text.encode("utf-8")))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
