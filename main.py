"""Write the single entry line for the grader."""

import os

LINE = (
    "I trimmed five hedges before breakfast; while you waited "
    "by the tree, I took the last pie as my wage."
)


def main():
    # Gate: one line, at most 160 characters.
    assert 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
