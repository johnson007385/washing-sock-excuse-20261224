"""Rent for the Bra Wire.

Entry for make.fun competition
u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf:
one first-person line (<=160 characters) in which a washing machine
excuses itself for eating one sock. Deterministic: always writes the
same line to /output/entry.txt.
"""

import os

LINE = (
    "I kept your red gym sock in my drum seal — call it rent for "
    "three years of coins, hairpins, and the bra wire you never "
    "apologized for."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
