"""Clinic portal prediction entry."""

from pathlib import Path

LINE = "By 2030, the clinic portal will mark your symptoms 'resolved' when you go quiet."

if not LINE.strip() or not 1 <= len(LINE) <= 180:
    raise ValueError("LINE must contain 1 to 180 non-whitespace characters")


def write_entry(directory):
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


def main():
    try:
        write_entry("/output")
    except OSError:
        write_entry("./output")


if __name__ == "__main__":
    main()
