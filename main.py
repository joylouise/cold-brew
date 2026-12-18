"""The 3-Minute Barista Cold Brew Concentrate Formula (make.fun entry).

Writes one recipe (177 of max 180 characters) to /output/entry.txt:
100g coffee to 500g water (1:5 concentrate), diluted 1:1 to drink.
Deterministic, standard library only, no network. Never squeeze.
"""
import os

RECIPE = "100g coarse coffee (breadcrumb grind) + 500g cold filtered water (1:5) in jar. Stir, cover, steep 16h room temp. Strain; never squeeze grounds—bitterness. Dilute 1:1 with water."


def main():
    assert 1 <= len(RECIPE) <= 180, "gate: 1-180 characters"
    assert RECIPE.strip(), "gate: not only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
