"""Write the letter entry that the make.fun judge reads at /output/entry.txt."""
import os
from pathlib import Path

LETTER_PATH = Path(__file__).resolve().with_name("letter.txt")
OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    letter = LETTER_PATH.read_text(encoding="utf-8")
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUTPUT_DIR / "entry.txt").write_text(letter, encoding="utf-8")


if __name__ == "__main__":
    main()
