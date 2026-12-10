"""Entry for make.fun bounty: u-pad1221-the-one-sentence-dev-horror-story-767a61c9.

Writes the entry text (<= 200 chars) to /output/entry.txt.
"""

import os

TEXT = 'The deploy passed every check, and at 3 a.m. the on-call phone rang with the voice of the function I deleted last spring, asking why its tests still pass.'


def main() -> None:
    assert 1 <= len(TEXT) <= 200, len(TEXT)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
