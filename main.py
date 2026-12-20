"""The Funniest Text Your Dog Would Send You.

Writes one line (at most 160 characters) to entry.txt in the output
directory: the text a dog would send its owner if it had a phone.
Pure Python 3 standard library, no inputs.
"""

import os

# A dog negotiating like it has leverage: formal trade-offer framing,
# one (1) walk, full amnesty for the specific left shoe it chewed, and
# a deadline set by the owner's nose finding the mouse first.
LINE = (
    "trade offer: the dead mouse under the rug for one (1) walk and "
    "full amnesty for your left shoe. expires the second you smell it"
)

assert len(LINE) <= 160, len(LINE)
assert "\n" not in LINE


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
