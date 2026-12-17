import os

ENTRY = """MIDNIGHT CHILI-PEANUT NOODLES - serves 1, 10 min, one pot
Need: 100g dry noodles (any); 2 tbsp peanut butter; 1 tbsp soy sauce; 2 tsp rice vinegar or lime; 2 tsp chili crisp; 1 tsp sugar or honey; 1 garlic clove, grated; 1 egg (optional).
Ratio (tsp): 6 peanut : 3 soy : 2 acid : 2 chili : 1 sweet.
1. Whisk everything but noodles/egg in your eating bowl. Stiff is right.
2. Boil noodles in salted water, packet time minus 1 min. Add egg in shell for last 6 min if using.
3. Save 120ml hot noodle water; drain. Whisk 60ml into sauce till glossy like pouring cream, more 1 tbsp at a time if thick.
4. Toss noodles 30 seconds till every strand shines; rest 1 min so sauce clings, not pools.
5. Halve peeled egg on top; extra chili crisp if you like heat.
Pro tip: hot starchy water emulsifies; cold water splits it grainy. Too salty? +1 tsp vinegar, +1/2 tsp sugar; never more peanut butter.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(len(ENTRY))
