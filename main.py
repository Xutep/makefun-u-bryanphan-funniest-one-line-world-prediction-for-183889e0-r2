from pathlib import Path

LINE = "By 2030, the clinic portal will mark your symptoms 'resolved' when you go quiet."

if not LINE.strip() or not 1 <= len(LINE) <= 180:
    raise ValueError("LINE must contain 1 to 180 non-whitespace characters")


def main():
    try:
        output_dir = Path("/output")
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        output_dir = Path("./output")
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
