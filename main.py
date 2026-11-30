#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe.

Writes one complete donut recipe for 1 kg of high-protein flour to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Standard library only, no network, deterministic output. The recipe
carries exact amounts for flour, yeast, sugar, eggs, milk, butter and
salt, timed kneading, proofing and frying steps, two toppings and three
fail-proof tips, and the script checks the text against the gate
(1 to 1000 characters, not only whitespace) before writing it.
"""

import os
import sys

MAX_CHARS = 1000

RECIPE = (
    "1 kg High-Protein Donuts - The Fluffy Ring\n"
    "Flour 1 kg high-protein; yeast 14 g instant; sugar 120 g; salt 12 g; "
    "eggs 4 (about 200 g); milk 480 ml warm; butter 100 g softened.\n"
    "Mix flour, yeast, sugar and salt. Beat in eggs and warm milk, knead "
    "10 minutes, work in the butter, knead 5 more minutes until the dough "
    "passes the windowpane test.\n"
    "Cover, proof 60 minutes at 28 C until doubled. Roll 2 cm thick, "
    "cut 9 cm rings with 3 cm holes, proof 30 minutes more.\n"
    "Fry at 175 C, 90 seconds a side, until deep gold. Drain on a rack, "
    "never paper, so the crust stays crisp.\n"
    "Topping 1, vanilla glaze: 200 g icing sugar, 3 tbsp milk, vanilla; "
    "dip warm. Topping 2, cinnamon sugar: 150 g sugar, 2 tsp "
    "cinnamon; toss hot from the oil.\n"
    "Tip 1: hold oil at 175 C - cooler oil soaks in grease, hotter "
    "oil burns the crust raw inside.\n"
    "Tip 2: never over-proof the cut rings or they collapse in the oil.\n"
    "Tip 3: rest dough 10 minutes before rolling so the strong gluten "
    "relaxes and donuts stay soft."
)


def main() -> int:
    text = RECIPE
    if not text or not text.strip():
        print("error: recipe is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"error: recipe is {len(text)} chars, over {MAX_CHARS}",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
