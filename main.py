"""One Pan, One Perfect Omelette.

Writes one complete omelette recipe as plain text to /output/entry.txt.
Standard library only, deterministic output.
"""

import os

RECIPE = """ONE PERFECT OMELETTE (serves 1)

You need: 3 large eggs, 1 tbsp cold water, 1/2 tsp salt, pepper, 1 tbsp butter, 40 g grated Gruyere, 2 tbsp chopped chives.

1. Whisk the eggs with the water, salt and pepper for 30 seconds until frothy.
2. Melt the butter in a 20 cm non-stick pan over medium heat for 1 minute until foaming and nutty.
3. Pour in the eggs. Wait 10 seconds, then stir gently for 20 seconds until soft curds form.
4. Lower the heat, scatter cheese and chives over one half, and cook 40 seconds until just set but still glossy.
5. Fold the empty half over, slide onto a warm plate, rest 30 seconds and serve.

Variations: (1) Mushroom & thyme: fry 60 g mushrooms 2 minutes first. (2) Smoked salmon & dill: fold 30 g salmon ribbons and dill in with the cheese.

Tips: (1) Cold water makes steam that puffs the eggs. (2) Stop while glossy; the eggs finish on the plate. (3) A too-hot pan is the only way an omelette turns rubbery: if the butter browns, start again."""

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")
    print(f"Wrote {len(RECIPE)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
