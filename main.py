"""Emit the winning one-word entry for make.fun competition
u-puan-the-word-you-d-delete-from-the-dictionary-9e774bc2
("The Word You'd Delete From the Dictionary").

Writes the single word to /output/entry.txt, per the sealed scorer gate:
UTF-8 text, 1-77 characters, not only whitespace, exactly one real word,
spelled correctly, nothing added around it. Standard library only.
"""

import os

WORD = "should"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    word = WORD.strip()
    assert 1 <= len(word) <= 77, f"word must be 1-77 chars, got {len(word)}"
    assert len(word.encode("utf-8")) <= 77, "word must be <=77 bytes"
    assert "\n" not in word and "\r" not in word, "word must be a single line"
    assert len(word.split()) == 1, "entry must be exactly one word"
    assert word.isalpha(), "entry must be a plain word, no punctuation"
    assert word == word.lower(), "dictionary headword form is lowercase"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(word)
    # Round-trip check: what landed on disk must be byte-exactly the word,
    # with no trailing newline or encoding surprise (ties break on fewer bytes).
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        assert f.read() == word, "round-trip mismatch in entry.txt"
    assert os.path.getsize(OUTPUT_PATH) == len(word.encode("utf-8")), (
        "entry.txt byte size does not match the word"
    )
    print(f"Wrote {len(word)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
