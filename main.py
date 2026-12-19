import os

ENTRY = """MIDNIGHT CHILI-PEANUT NOODLES - 1 bowl, 11 min, 1 pot
Need: 100g noodles, 80g frozen peas, 1 egg, 1 tbsp crushed peanuts.
Sauce: 2 tbsp peanut butter, 1 tbsp soy, 2 tsp vinegar/lime, 2 tsp chili crisp, 1 tsp sugar, 1 garlic clove, grated. Ratio (tsp) 6:3:2:2:1.
1. Boil 750ml water + 1 tsp salt. Egg 6.5 min, lift to cold water; keep boiling. Whisk sauce in eating bowl meanwhile; stiff is right.
2. Noodles for packet time minus 1 min; peas for last 60 seconds.
3. Save 120ml water, drain. Whisk 60ml hot water into sauce till glossy like cream; more by tbsp if thick. This blooms the garlic.
4. Toss 30 sec, rest 1 min: sauce clings, not pools. Halve peeled jammy egg on top; scatter peanuts.
Pro tip: hot starchy water emulsifies; cold splits grainy. Too salty? +1 tsp acid, +1/2 tsp sugar, never more peanut butter.
Swap: no chili crisp? 1 tsp flakes in 1 tbsp oil, microwave 30 seconds.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(len(ENTRY))
