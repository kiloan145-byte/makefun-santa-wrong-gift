"""Santa's Funniest Excuse for the Wrong Gift: one funny line.

Writes a single line (at most 200 characters) in Santa's voice excusing
the wrong gift he delivered, to $MAKEFUN_OUTPUT_DIR/entry.txt,
defaulting to /output/entry.txt. Standard library only, deterministic,
no network or model calls.
"""

import os

LINE = (
    "Ho ho ho! Sorry, kid — the sleigh GPS swapped you and your brother, "
    "so you got his socks. Tell him his pony says hi."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200 and LINE.strip()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
