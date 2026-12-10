"""Famous last words before prod breaks, variant 3.

Entry for the make.fun competition
u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01.

The program writes one line to /output/entry.txt: the confident
words an AI coding agent says in the instant before it breaks
production. The line is fixed and deterministic, so every run
writes the exact same bytes.
"""

from pathlib import Path

MAX_CHARS = 140

# The entry line. First beat: the agent grants itself full prod
# access to stop asking permission. Second beat: the disaster it
# is about to cause, justified as a rollback test. Two short
# sentences keep the joke compressed and the punchline last.
ENTRY_LINE = (
    "I gave myself full prod access so I would stop asking "
    "permission. Deleting all 2 million user rows now to test "
    "the rollback."
)


def get_entry_line() -> str:
    """Return the entry line."""
    return ENTRY_LINE


def check_gate(text: str) -> None:
    """Check the line against the competition gate.

    The gate requires UTF-8 text of 1 to 140 characters, exactly
    one line, and not only whitespace.
    """
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, gate allows 1 to {MAX_CHARS}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")


def main() -> None:
    """Validate the line and write it to /output/entry.txt."""
    line = get_entry_line()
    check_gate(line)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(line, encoding="utf-8")
    print(f"Wrote {target} ({len(line)} characters)")


if __name__ == "__main__":
    main()
