import os

# One-pan peas and egg on toast: a 10-minute, high-protein student breakfast.
ENTRY = """One-Pan Peas and Egg on Toast

2 slices bread, 2 eggs, 100g frozen peas, 30g cheese, 1 tsp butter, salt, pepper, chilli flakes.
1. Toast the bread in the dry pan, 1 minute a side, and set aside.
2. Melt the butter, tip in the peas and cook 2 minutes until they stop steaming.
3. Beat the eggs with salt and pepper, pour over the peas, and scramble gently until just set.
4. Pile the scramble on the toast, grate the cheese over so it melts, and finish with chilli flakes.
Protein: about 24g per serving.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
