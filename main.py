"""Santa's Funniest Excuse for the Wrong Gift: one funny line.

Rebuild angle: instead of a generic sleigh-GPS swap, Santa blames the
kid's dad, who ate all 12 cookies and forged the kid's note to ask for
adult-size socks. The dad loses permanently: he stays on Santa's naughty
list until he is 90, and that number is the final punch.

Writes a single line (at most 200 characters) in Santa's voice excusing
the wrong gift he delivered, to $MAKEFUN_OUTPUT_DIR/entry.txt,
defaulting to /output/entry.txt. Standard library only, deterministic,
no network or model calls.
"""

import os

LINE = (
    "Ho ho ho! Your dad ate all 12 cookies, milk still on his chin, "
    "and forged your note to say 'socks, please, size 11'—blame him: "
    "he's on my naughty list until he's 90."
)


def main() -> None:
    # One line only, inside the 200-character budget (165 characters).
    assert 1 <= len(LINE) <= 200 and LINE.strip()
    assert "\n" not in LINE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
