"""One Line: The Fridge at Midnight.

Writes a single one-sentence entry to /output/entry.txt.
The gate accepts UTF-8 text of 1 to 280 characters.
"""

import os

# Final line: a denial as setup, a shamefully specific image, then the
# absurd status twist as payoff. One sentence, well under 280 characters.
LINE = (
    "At midnight I'm not making a snack; I'm eating shredded cheese "
    "straight from the bag in front of the open fridge, like a raccoon "
    "who somehow got approved for a mortgage."
)


def main() -> None:
    """Write the entry, creating the output directory if needed."""
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
