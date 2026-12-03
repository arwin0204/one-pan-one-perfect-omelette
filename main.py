#!/usr/bin/env python3
"""One Pan, One Perfect Omelette — make.fun entry.

Writes one complete omelette recipe as plain text to /output/entry.txt:
exact amounts, numbered steps with times and heat, two variations,
and three tips for a fluffy, golden omelette that never turns rubbery.
Deterministic: the same text is written on every run. The gate requires
1-1000 characters; main() refuses to write anything outside that range,
so a bad edit fails loudly instead of producing an invalid entry.
"""

import os
import sys

RECIPE = """ONE-PAN PERFECT OMELETTE (serves 1)

Ingredients: 3 large eggs, 1 tbsp milk, 1 tbsp butter, 1/4 tsp salt, pinch of pepper, 30 g grated cheddar, 2 tbsp diced ham, 1 tbsp chopped chives.

1. Whisk eggs, milk, salt and pepper 30 seconds until just blended and frothy.
2. Melt butter in a 20 cm nonstick pan over medium heat, 1 minute, until foaming.
3. Pour in eggs; tilt pan to coat. Cook 20 seconds, then stir gently, pushing set edges to the centre.
4. When mostly set but still glossy on top (about 1 minute), scatter cheese and ham over one half.
5. Fold the empty half over, slide onto a warm plate, rest 30 seconds.

Variations: (1) Mediterranean — swap ham for sun-dried tomato, feta and spinach. (2) Mushroom & herb — saute mushrooms 2 minutes first, add thyme and Gruyere.

Tips: (1) Never brown the butter — golden, not rubbery, starts here. (2) Pull off the heat while eggs still look slightly wet; carryover heat finishes them. (3) Room-temperature eggs whisk fluffier and set evenly.
"""


def main() -> int:
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    text = RECIPE.strip() + "\n"
    if not (1 <= len(text) <= 1000):
        print(f"entry length {len(text)} out of gate range 1-1000", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
