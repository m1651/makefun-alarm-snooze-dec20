"""The Funniest One-Line Text From Your Alarm Clock After the Fifth Snooze.

Choice of line: the clock speaks in flat, fed-up texts rather than
cheerleading. "I quit" gives it a deadpan personality after five
snoozes, the blanket having custody names the warm thing actually
keeping the owner in bed, last night's gym promise dying on the
cold floor is the specific vow meeting the specific obstacle, and
the 9 a.m. drafting "per my last email" turns the missed meeting
into a concrete, recognisable consequence.
"""

from pathlib import Path

LINE = (
    "Snooze five. I quit. Blanket has custody, "
    "last night's gym promise died on the cold floor, "
    "9 a.m. is drafting 'per my last email.'"
)
OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 139


def validate(line: str) -> None:
    """Raise ValueError unless the line satisfies the entry gate."""
    if not line.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters")
    line.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> None:
    validate(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
