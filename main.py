"""Write one original one-line excuse for forgetting a birthday.

The line is assembled from four short parts so the whole entry stays a
single line of at most 200 characters, then written as UTF-8 text to
/output/entry.txt for the bounty gate. No dependencies, no network,
and the same output on every run.
"""

from pathlib import Path

OPENING = "I set three reminders, bought the card early,"
TWIST = "and hid it somewhere 'safe' —"
ESCALATION = "so technically Past Me remembered your birthday,"
PUNCHLINE = "and Present Me is just his confused accomplice."


def build_entry() -> str:
    """Join the four parts into the single judged line."""
    parts = [OPENING, TWIST, ESCALATION, PUNCHLINE]
    return " ".join(parts)


def main() -> None:
    entry = build_entry()
    assert "\n" not in entry
    assert 1 <= len(entry) <= 200
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
