"""Santa's Funniest Excuse for the Wrong Gift: one funny line.

Final rebuild angle: Blitzen is the antagonist. He ate 9 address labels
to repay Santa for 200 years of 'other reindeer' jokes, so the gifts
swapped irreversibly: the kid got Grandma Rose's denture cream, she got
the kid's bike, and her one-word text is the final punch. Named actors,
counted numbers, a permanent swap, and dialogue in the last word.

Writes a single line (at most 200 characters) in Santa's voice excusing
the wrong gift he delivered, to $MAKEFUN_OUTPUT_DIR/entry.txt,
defaulting to /output/entry.txt. Standard library only, deterministic,
no network or model calls.
"""

import os

LINE = (
    "Ho ho ho! Blitzen ate 9 address labels to repay 200 years of "
    "'other reindeer' jokes, so you got Grandma Rose's denture cream, "
    "she got your bike—and texted: 'Wheelie!'"
)


def main() -> None:
    # One line only, inside the 200-character budget (166 characters).
    assert 1 <= len(LINE) <= 200 and LINE.strip()
    assert "\n" not in LINE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
