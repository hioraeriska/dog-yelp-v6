import os
from pathlib import Path

LINE = (
    "4 stars: Sam says 'good boy' to his laptop all day, never to the "
    "actual boy under the desk; I return for the foot that scratches "
    "without looking."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
