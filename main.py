"""One Word for Your Wi-Fi Speed Right Now — make.fun text entry.

Writes one word for the Wi-Fi speed right now plus a punchy note of at
most eight words and at most 100 characters, inside 180 characters total,
to /output/entry.txt (OUTPUT_PATH overrides the path for local testing).
"""

import os
import re

TEXT = "Catfished: Promised fiber, delivered endless buffering."


def check_format(text: str) -> None:
    """Assert the exact entry format: `Word: note.` on a single line."""
    assert text == text.strip(), "no leading/trailing whitespace"
    assert "\n" not in text, "single line only"
    assert text.isascii(), "plain English ASCII only"
    assert 1 <= len(text) <= 180, f"total length {len(text)} outside 1-180"

    match = re.fullmatch(r"([A-Z][a-z]+): (.+)\.", text)
    assert match, "format must be one capitalised word, colon, space, note, full stop"

    word, note = match.group(1), match.group(2) + "."
    assert " " not in word and "-" not in word, "the verdict is a single word"
    note_words = note.rstrip(".").split()
    assert 1 <= len(note_words) <= 8, f"note has {len(note_words)} words, max 8"
    assert len(note) <= 100, f"note is {len(note)} characters, max 100"


def main() -> None:
    check_format(TEXT)
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
