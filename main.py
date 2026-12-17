"""The Perfect Iced Matcha Latte in Grams (<=500 chars).

A short gram-precise recipe with whisking/layering steps and one
temperature/ratio tip, written to entry.txt in MAKEFUN_OUTPUT_DIR.
"""

import os

RECIPE = """Perfect Iced Matcha Latte
4 g ceremonial matcha · 60 g water (75°C) · 12 g honey · 180 g cold milk · 90 g ice
1. Sift matcha; whisk with 20 g water to a lump-free paste.
2. Add 40 g water; whisk fast W strokes 20 sec until glossy, fine foam.
3. Stir honey in while warm so it dissolves.
4. Ice in glass, milk over it, float matcha over a spoon's back for clean layers. Stir, drink.
Tip: boiling water turns matcha bitter; 75°C keeps it sweet and green. Ratio: 1:15:45 matcha:water:milk."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = RECIPE.strip()
    assert 1 <= len(text) <= 500, len(text)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)  # no trailing newline: the gate counts every char


if __name__ == "__main__":
    main()
