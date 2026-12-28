"""One-line grilled cheese recipe entry.

Bread, fat, cheese blend, low heat with timing, and the cold-pan start
that lets the middle melt before the crust can burn.
"""

import os

LINE = (
    "Butter two thick white slices outside, pack in ½ cup grated "
    "cheddar and mozzarella, start in a cold pan over medium-low, "
    "5 min a side, so the cheese melts before the crust can burn."
)


def main() -> None:
    # Gate: one line, 1-200 characters, written exactly as judged.
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
