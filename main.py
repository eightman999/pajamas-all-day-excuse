import os
from pathlib import Path

LINE = "These aren't pajamas, they're my home office uniform: the meeting moved to my couch at 9, my commute is eleven steps, and HR approved the dress code in my dreams."


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
