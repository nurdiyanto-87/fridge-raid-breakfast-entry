#!/usr/bin/env python3
"""Fridge Raid Breakfast entry — writes one recipe to /output/entry.txt.

Pure standard library only. Deterministic: the recipe text is a constant
written verbatim, so the grader sees exactly the text we tested locally.
"""

import os
import sys

RECIPE = """SUNRISE SMASH — golden oat-egg pan-cake with cool yogurt

A crispy oat and egg pan-cake studded with peas and sweetcorn, cool yogurt on top. One pan, ten minutes.

SERVES 1 — about 30 g protein

YOU NEED
- 2 eggs
- 40 g rolled oats
- 150 g Greek yogurt
- 80 g frozen peas and sweetcorn
- 1 tsp oil or butter
- 1/2 tsp smoked paprika
- Salt and pepper
- Hot sauce, to taste

METHOD
1. Whisk the eggs, oats, paprika, salt and pepper in a bowl. Rest 2 minutes so the oats soften.
2. Heat the oil in a small pan over medium heat. Fry the veg 1 minute until thawed and sizzling.
3. Pour the eggy oats over the veg, spread into a round, and cook 3-4 minutes until the edges are golden and the top is almost set.
4. Flip (or fold like an omelette) and cook 1-2 minutes more until firm.
5. Slide onto a plate, spoon the yogurt over, season with salt and paprika, and finish with hot sauce.

Protein: about 30 g per serving — eggs ~12 g, oats ~5 g, yogurt ~15 g. A rough estimate.
"""

OUTPUT_DEFAULT = "/output/entry.txt"


def main() -> int:
    out_path = os.environ.get("ENTRY_OUTPUT") or OUTPUT_DEFAULT
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    print(f"wrote {len(RECIPE.encode('utf-8'))} bytes, "
          f"{len(RECIPE)} chars -> {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
