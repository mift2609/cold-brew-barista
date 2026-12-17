#!/usr/bin/env python3
"""Write one cold brew concentrate recipe (<=180 chars) to entry.txt.

Ratio check: 100 g coffee to 500 g water is a 1:5 concentrate;
diluted 1:2 it lands near a normal-strength cup over ice.
"""
import os

RECIPE = (
    "100g coarse sea-salt coffee + 500g cold water (1:5) in a jar. "
    "Stir 30s, cover, fridge-steep 16h. Paper-filter; never squeeze "
    "grounds—fines turn bitter. Dilute 1:2, pour over ice."
)

REQUIRED = ("100g", "500g", "coarse", "1:5", "16h", "1:2", "never squeeze")


def main() -> None:
    assert 1 <= len(RECIPE) <= 180, len(RECIPE)
    assert RECIPE.strip()
    for token in REQUIRED:
        assert token in RECIPE, token
    assert 500 / 100 == 5  # concentrate ratio sanity
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(RECIPE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
