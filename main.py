"""Entry for make.fun: The One-Sentence Dev Horror Story.

Writes the entry text (at most 200 characters) to /output/entry.txt.
"""

import os

TEXT = (
    "The deploy went all green, the team went home, and at 3 a.m. my phone "
    "rang with a call from the function I deleted last spring, asking why I "
    "never called back."
)

MAX_CHARS = 200


def main() -> None:
    assert 1 <= len(TEXT) <= MAX_CHARS, len(TEXT)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
