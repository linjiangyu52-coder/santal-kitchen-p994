#!/usr/bin/env python3
"""Write a beginner Santal 33-inspired perfume recipe to /output/entry.txt.

The recipe is built in three kitchen-table stages (base woods, powdery
heart, green sparkle) so a first-time blender never has to handle all
eight aroma materials at once. Amounts are grams for a 100 g batch.
"""

import os
import sys

# (ingredient, grams) grouped by the order they go into the bottle.
STAGES = [
    ("Jar 1, the woods", [
        ("sandalwood oil", 6.0),
        ("cedarwood oil", 3.0),
        ("papyrus (cypriol) oil", 1.0),
        ("leather accord", 1.0),
    ]),
    ("Jar 2, the powder", [
        ("ambroxan", 2.0),
        ("iris butter", 1.5),
    ]),
    ("Jar 3, the sparkle", [
        ("cardamom oil", 1.2),
        ("violet leaf absolute", 0.3),
    ]),
]
ALCOHOL_GRAMS = 84.0  # perfumer's alcohol; 16 g fragrance = 16% EDP

REQUIRED_NOTES = [
    "sandalwood", "cardamom", "iris", "violet",
    "ambrox", "leather", "papyrus", "cedar",
]


def check_recipe(text):
    total = ALCOHOL_GRAMS + sum(g for _, items in STAGES for _, g in items)
    assert abs(total - 100.0) < 1e-9, f"batch totals {total} g, not 100 g"
    assert 1 <= len(text) <= 1000, f"recipe is {len(text)} characters"
    lowered = text.lower()
    missing = [n for n in REQUIRED_NOTES if n not in lowered]
    assert not missing, f"missing notes: {missing}"


def build_recipe():
    lines = [
        "Three Jars to Santal (100 g, about 16% EDP)",
        "",
        "Weigh into a clean glass bottle, one jar at a time:",
    ]
    for stage, items in STAGES:
        parts = ", ".join(f"{name} {grams:g} g" for name, grams in items)
        lines.append(f"{stage}: {parts}.")
    lines += [
        f"Top up with perfumer's alcohol {ALCOHOL_GRAMS:g} g.",
        "",
        "Stir ambroxan and iris butter into a spoonful of the alcohol in "
        "a warm water bath until dissolved, then add the rest, cardamom "
        "and violet last so their sparkle stays bright. Cap, shake 30 "
        "seconds, label with the date.",
        "",
        "Macerate 4 weeks in a dark cupboard, shaking daily the first "
        "week. Rest 2 days, filter through a coffee filter into a spray "
        "bottle. Creamy sandalwood leads; cedar, papyrus and leather "
        "keep it dry, iris and violet soften it.",
        "",
        "Safety: patch-test on your inner elbow, wait 24 hours, and stop "
        "if it itches or reddens. Never spray broken skin or face; keep "
        "away from flame and children; follow suppliers' usage limits.",
    ]
    return "\n".join(lines) + "\n"


def main():
    text = build_recipe()
    check_recipe(text)
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {path}: {len(text)} characters, batch 100.0 g")
    return 0


if __name__ == "__main__":
    sys.exit(main())
