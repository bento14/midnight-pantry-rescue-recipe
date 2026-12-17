import os

ENTRY = """MIDNIGHT CHILI-PEANUT NOODLES - serves 1, 10 min, one pot
Need: 100g noodles (any); 2 tbsp peanut butter; 1 tbsp soy; 2 tsp vinegar/lime; 2 tsp chili crisp; 1 tsp sugar; 1 grated garlic clove; optional egg + frozen peas.
Ratio (tsp): 6 peanut : 3 soy : 2 acid : 2 chili : 1 sweet.
1. Whisk all but noodles/egg/peas in your eating bowl. Stiff is right.
2. Boil noodles in salted water, packet time minus 1 min; peas last minute, egg in shell last 6 if using.
3. Save 120ml noodle water, drain. Whisk 60ml into sauce till glossy like cream; more 1 tbsp at a time if clumpy.
4. Toss noodles 30 seconds till every strand shines; rest 1 min so sauce clings, not pools.
5. Halve peeled egg on top; extra chili crisp for heat.
Pro tip: hot starchy water emulsifies; cold splits it grainy. Too salty? +1 tsp vinegar, +1/2 tsp sugar, never more peanut butter.
Swaps: chili flakes 1 tsp in 1 tbsp hot oil; tahini 1:1 for peanut butter (+1/2 tsp sugar).
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(len(ENTRY))
