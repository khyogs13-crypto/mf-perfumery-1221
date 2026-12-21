"""VELVETHEEL - a Good Girl inspired kitchen perfumery recipe.

Writes one recipe (at most 1000 characters) to /output/entry.txt,
using only the seven public notes: almond, coffee, tuberose,
jasmine sambac, tonka bean, cacao and vanilla.
"""

import os

# Concentrate layers in build order: base first, heart, then top.
# Grams are for cosmetic fragrance oils/absolutes labelled skin-safe.
LAYERS = [
    ("Base", [("vanilla", 1.5), ("tonka bean", 1.5), ("cacao", 1.0)]),
    ("Heart", [("tuberose", 2.0), ("jasmine sambac", 1.5)]),
    ("Top", [("coffee", 1.5), ("almond", 1.0)]),
]
ALCOHOL_G = 40.0  # perfumer's alcohol carrier, not a scent note


def build_recipe():
    concentrate = sum(g for _, notes in LAYERS for _, g in notes)
    total = concentrate + ALCOHOL_G
    assert concentrate == 10.0 and total == 50.0, (concentrate, total)
    lines = [
        "VELVETHEEL: coffee-almond sparkle, tuberose-jasmine heart, "
        "tonka-cacao-vanilla warmth. Good Girl inspired; 50g, 20%. "
        "Skin-safe oils; obey supplier max %. Need 0.1g scale, "
        "glass bottle, pipettes.",
    ]
    for layer, notes in LAYERS:
        parts = ", ".join(f"{name} {g:.1f}g" for name, g in notes)
        lines.append(f"{layer}: {parts}.")
    lines += [
        f"Carrier: perfumer's alcohol {ALCOHOL_G:.1f}g. "
        "Check: 1.5+1.5+1.0+2.0+1.5+1.5+1.0=10.0g; +40.0=50.0g. "
        "No scale? ~20 drops=1g, rough only.",
        "Mix base, heart, top in bottle, swirling 30s/layer; add "
        "alcohol in 3 pours, swirling between. Sniff: coffee-"
        "almond, white flowers, sweet warmth. Cap tight.",
        "Macerate 4 weeks cool/dark; shake daily week 1, then "
        "weekly. Sniff on paper weeks 1, 2, 4; still sharp, cure "
        "1 more week.",
        "Keep 10g:40g exact. Fix one thing next batch (equal swap): "
        "too sweet -0.5g vanilla +0.5g coffee; flowers lost -0.5g "
        "cacao +0.5g tuberose.",
        "Safety: patch-test 1 drop inside elbow, wait 24h; stop if "
        "itchy/red. Avoid broken skin/eyes. Flammable; keep from "
        "flame, children, pets.",
    ]
    return "\n".join(lines) + "\n"


def main():
    recipe = build_recipe()
    assert 1 <= len(recipe) <= 1000, len(recipe)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(recipe)
    print(recipe)
    print(f"[{len(recipe)} characters]")


if __name__ == "__main__":
    main()
