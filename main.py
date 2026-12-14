"""Every Floorboard Knows My Name.

Writes a one-sentence excuse for lateness to entry.txt in the
output directory. The output directory comes from the OUTPUT_DIR
environment variable when set, and defaults to /output, matching the
grader. Standard library only; no network access.
"""

import os
from pathlib import Path

# The entry: one sentence, well under the 160-character gate. The excuse
# is a quiet departure betrayed by a house that knows its tenant too well,
# and the punch lands on the final word.
EXCUSE = (
    "Sorry I'm late — I tried to sneak out, but every floorboard "
    "in my house knows my name and announced me."
)


def main() -> None:
    """Write the excuse to entry.txt inside the output directory."""
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
