import os
from pathlib import Path

ENTRY = (
    "Formula: [Name], saw [trigger] at [company] — how [peer] "
    "got [result] in [timeframe]\n"
    "Example: Maya, saw six new SDRs at Acme — how Loop got "
    "31 meetings in 30 days"
)


def validate(text: str) -> str:
    """Gate: 1-280 UTF-8 characters; task: under 40 words in total."""
    assert text.strip(), "entry must not be blank"
    assert 1 <= len(text) <= 280, f"entry is {len(text)} characters"
    assert len(text.split()) < 40, f"entry is {len(text.split())} words"
    assert text.startswith("Formula: "), "formula line must come first"
    assert "\nExample: " in text, "filled example line must follow"
    formula, example = text.split("\n", 1)
    for slot in ("[Name]", "[trigger]", "[company]", "[peer]", "[result]", "[timeframe]"):
        assert slot in formula, f"formula is missing the {slot} slot"
    assert "[" not in example, "example must be filled, with no slots left"
    return text


def main() -> None:
    text = validate(ENTRY)
    output_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
