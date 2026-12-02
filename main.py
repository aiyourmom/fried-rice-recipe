import os

# Recipe choice: chilli crisp is the upgrade — it replaces the default
# soy-and-egg sauce with heat, crunch and umami, and lap cheong gives
# the sweet-savoury protein the plain formula never has.
TEXT = """Seriously Upgraded Chilli-Crisp Fried Rice
3 cups day-old rice, cold. Sauce: 2 tbsp chilli crisp, 1 tbsp light soy, 1 tsp dark soy, 1 tsp rice vinegar, 1/2 tsp sugar. Protein: 2 lap cheong, diced. Veg: 4 spring onions; 1/2 cup frozen peas. Egg: 2, beaten. Aromatics: 4 garlic cloves; 1 tbsp minced ginger.
1. Heat a wok on high till it smokes, 2 min. Add 1 tbsp oil; fry lap cheong 90 seconds till crisp.
2. Add garlic and ginger; fry 30 seconds till gold, not brown.
3. Push aside, pour in the egg, scramble 30 seconds, break into ribbons.
4. Add rice, peas and onions; toss hard 2 minutes.
5. Pour sauce round the edge, not on top; toss 1 minute till smoky and glistening.
Variations: swap lap cheong for 150 g prawns, or use 200 g firm tofu, pressed and cubed.
Tips: cold day-old rice only — warm rice steams and clumps; let the wok smoke before the oil, that is the wok hei; never crowd the pan, cook in two batches.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
