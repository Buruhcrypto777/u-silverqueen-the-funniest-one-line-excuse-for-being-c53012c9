"""A tiny deterministic entry that writes one late-arrival excuse.

The line is fixed on purpose: running this module always produces the
same single-sentence text file, with no randomness and no network use.
The destination folder comes from the OUTPUT_DIR environment variable
when it is set, and falls back to /output otherwise.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry I'm late \u2014 my 4-year-old hid my keys and charged me "
    "one fruit snack for the location. I paid."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
