import os
from pathlib import Path

LINE = "I am not in pajamas all day; I am in a board meeting that never ends, and this fleece two-piece is the only agenda item everyone agreed on."


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
