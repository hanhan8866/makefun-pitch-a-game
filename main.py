"""Write the one-line entry for this make.fun Mini to /output/entry.txt.

Stdlib only. No network, no clock, no reads outside this file.
"""

from pathlib import Path

# The entry is exactly one line; the judge reads it as written, so the pitch has to name the game, the hook and the pull at once.
ENTRY = "PIGEON P.I.: you play a pigeon detective solving crimes — every witness is a bird, every clue is something a tourist just dropped."

OUT = Path("/output/entry.txt")


def main() -> None:
    """Write ENTRY to OUT, creating the output directory if needed."""
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
