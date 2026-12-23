"""Caffeine Pills — entry for "Empty Mug, 3 PM: One Text, 160 Characters".

The joke is told from the mug's point of view. Dave takes the mug into an
HR meeting that is supposedly about cutting back on caffeine, which sets
up the expectation that the mug is empty because Dave is behaving. The
final clause reverses that: the mug is empty because Dave used it to
wash down caffeine pills, so the meeting changed the form of the habit
rather than the habit itself. The specific time (3 PM), the named owner
(Dave), and the workplace setting (HR meeting) keep the scene concrete
instead of turning it into a general statement about coffee.

The program validates the contest constraints before writing: the entry
must be a single line, carry no leading or trailing whitespace, and stay
within 1 to 160 characters. An audit step additionally checks that the
load-bearing phrases of the joke are still present — the empty-at-3-PM
setup, Dave, the HR meeting, and the caffeine pills payoff — so an edit
that accidentally drops the punchline fails loudly instead of shipping.
It then writes /output/entry.txt, reads the file back, and re-checks the
exact text that was stored, so a silent truncation or stray newline
cannot slip through unnoticed.
"""

from pathlib import Path

ENTRY = (
    "I'm empty at 3 PM because Dave brought me to his HR meeting about "
    "cutting back on caffeine and used me to wash down his caffeine pills."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARACTERS = 160


def validate_entry(text: str) -> None:
    """Raise ValueError unless text satisfies the one-text rules."""
    if not isinstance(text, str):
        raise ValueError("Entry must be a string.")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line.")
    if text != text.strip():
        raise ValueError("Entry must not have leading or trailing whitespace.")
    if not 1 <= len(text) <= MAX_CHARACTERS:
        raise ValueError(
            f"Entry must be 1-{MAX_CHARACTERS} characters; got {len(text)}."
        )


REQUIRED_PHRASES = (
    "empty at 3 PM",
    "Dave",
    "HR meeting",
    "caffeine pills",
)


def audit(text: str) -> None:
    """Raise ValueError if any load-bearing phrase of the joke is missing."""
    missing = [phrase for phrase in REQUIRED_PHRASES if phrase not in text]
    if missing:
        raise ValueError(f"Entry is missing required phrases: {missing!r}")


def main() -> None:
    validate_entry(ENTRY)
    audit(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    validate_entry(written)
    audit(written)
    if written != ENTRY:
        raise ValueError("Written entry does not match ENTRY.")
    print(written)
    print(f"Characters: {len(written)}")


if __name__ == "__main__":
    main()
