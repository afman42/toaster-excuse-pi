import os
from pathlib import Path

ENTRY_TEXT = "You clean the air fryer with a toothbrush but bang me over the sink, so I burned your toast; ask your favorite child to make breakfast."


def write_entry():
    assert 1 <= len(ENTRY_TEXT) <= 160
    assert "\n" not in ENTRY_TEXT and "\r" not in ENTRY_TEXT
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    write_entry()
