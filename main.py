"""Prediction: Solana's lowest price in the next 24 hours.

Market read taken on 9 December 2026 (WIB): SOL traded near $59.50,
its 24-hour range was roughly $58.54-$61.14, and it was down about
15% over the preceding week. The $58.50 area had already been tested
repeatedly, so this entry calls for one final stop-flush below that
support before buyers catch the wick.
"""

from pathlib import Path

# One exact number, one concrete reason: the repeated $58.54 support
# test inside a steep weekly downtrend is the whole thesis.
LINE = (
    "$57.84 \u2014 SOL's 24-hour low: $58.54 support tested three times "
    "in a -15% week cracks on the fourth; stops under $58.50 flush "
    "before buyers catch the wick."
)

MAX_CHARS = 180


def output_path() -> Path:
    """Return the grader path, falling back to a local folder."""
    grader_dir = Path("/output")
    if grader_dir.is_dir():
        return grader_dir / "entry.txt"
    local_dir = Path("output")
    local_dir.mkdir(parents=True, exist_ok=True)
    return local_dir / "entry.txt"


def main() -> None:
    # Gate guard: one non-empty line inside the 1-180 character cap.
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    path = output_path()
    path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
