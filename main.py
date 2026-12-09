"""The Funniest Lazy One-Liner — make.fun entry.

Writes a single lazy one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Standard library only, no network, no reads
outside this repository.
"""

import os

LINE = "I finally found my dream job: professional waiter \u2014 I wait for motivation, for deadlines, for someone else to do it."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
