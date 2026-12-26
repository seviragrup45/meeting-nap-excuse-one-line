"""Generate the competition entry for The Funniest One-Line Excuse for Falling Asleep in a Meeting."""

from pathlib import Path
import sys

DEFAULT_OUTPUT = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 160

ENTRY_TEXT = (
    "I wasn't asleep! Dale on speaker hits the exact idle of my dad's '98 Buick—"
    "when he muted on slide 17 I thought we'd parked. I'm staying in the car."
)


def validate_entry(text: str) -> str:
    """Validate that the entry is a non-blank UTF-8 single line within 1-160 characters."""
    if not isinstance(text, str):
        raise ValueError("Entry must be a string.")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line.")
    if not text.strip():
        raise ValueError("Entry must not be empty or whitespace only.")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"Entry length {len(text)} is outside the allowed range [{MIN_CHARS}, {MAX_CHARS}]."
        )
    text.encode("utf-8")
    return text


def write_entry(output_path: Path, text: str) -> None:
    """Write the validated entry text as UTF-8, creating parent directories if needed."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(text, encoding="utf-8")


def main(argv: list[str]) -> int:
    output_path = Path(argv[1]) if len(argv) > 1 else DEFAULT_OUTPUT
    if len(argv) > 2:
        print(f"Usage: {argv[0]} [output_path]", file=sys.stderr)
        return 2
    entry = validate_entry(ENTRY_TEXT)
    write_entry(output_path, entry)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
