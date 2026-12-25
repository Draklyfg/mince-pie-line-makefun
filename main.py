"""Writes the household robot's mince pie excuse to entry.txt."""

import os

# Christmas morning: stockings counted, places set, one member too many.
EXCUSE = (
    "At 6:04 I counted seven stockings, set seven places, and gave the "
    "last mince pie to the seventh member first; that member was me."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
