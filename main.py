import os
from pathlib import Path


ENTRY_TEXT = "Add a shareable streak card after each check-in that lets friends mint the same badge in one tap and start their own streak, turning every daily check-in into a new badge mint."


def write_entry():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
