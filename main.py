import os
from pathlib import Path

ENTRY = "My brain filed your meeting under 'fiction' and refused to index it."
ENTRY_LENGTH = 68
ENTRY_WORDS = 12


def check_entry():
    # 机检：单句、≤20 词、1-150 字符，与比赛 gate 一致
    assert ENTRY.strip(), "entry must not be blank"
    assert ENTRY.endswith("."), "entry must be one complete sentence"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 150, "entry length must be 1-150 characters"
    assert len(ENTRY) == ENTRY_LENGTH, "entry length must match ENTRY_LENGTH"
    assert len(ENTRY.split()) == ENTRY_WORDS <= 20, "entry must be at most 20 words"


def main():
    check_entry()
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
