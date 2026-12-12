"""Dog Yelp v6 — one-line Yelp review from the dog under Sam's desk.

Writes the single champion line to entry.txt in MAKEFUN_OUTPUT_DIR
(falling back to /output). Deterministic, no network, no randomness.
"""

import os
from pathlib import Path

# The review: praise goes to the laptop, loyalty stays for the foot.
LINE = (
    "4 stars: Sam says 'good boy' to his laptop all day, never to the "
    "actual boy under the desk; I return for the foot that scratches "
    "without looking."
)


def write_entry() -> Path:
    """Write the champion line (145 chars + newline) and return its path."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    return entry_path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
