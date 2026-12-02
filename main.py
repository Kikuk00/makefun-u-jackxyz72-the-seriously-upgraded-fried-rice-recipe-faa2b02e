"""Smoky Crispy-Edge Fried Rice: turns one plain bowl of cold cooked rice
into a wok-charred, deeply savoury fried rice. Deterministic output."""

import os

RECIPE = (
    "SMOKY CRISPY-EDGE FRIED RICE - from 1 bowl cold rice (300g).\n"
    "\n"
    "SAUCE: 1 tbsp light soy, 1 tsp dark soy, 1 tbsp kecap manis, 1 tsp oyster sauce, "
    "1 tsp sesame oil, 1/2 tsp rice vinegar.\n"
    "PROTEIN: 150g chicken thigh, diced 1cm. VEG: 80g peas+carrots, 3 spring onions. "
    "EGG: 2, beaten. AROMATICS: 3 garlic cloves, 1 tbsp ginger, 1 red chilli.\n"
    "\n"
    "1. HIGH 1 min till wok smokes. 1 tbsp oil; fry chicken 3 min. Remove.\n"
    "2. MEDIUM-HIGH: garlic, ginger, chilli 30 sec.\n"
    "3. Egg in, scramble 30 sec.\n"
    "4. HIGH: rice in, press flat, char 1 min, then toss. Sauce, peas, carrots in; toss 2 min.\n"
    "5. Chicken, spring onions back; toss 1 min. Rest 1 min so flavours settle.\n"
    "\n"
    "VARIATIONS: (1) Prawn-kimchi: 150g prawns, 60g kimchi at step 4. "
    "(2) Veggie: 100g mushrooms, 1 tsp miso in sauce.\n"
    "\n"
    "TIPS: (1) Cold day-old rice only - fresh rice clumps. "
    "(2) Wok must smoke first: that heat is wok hei. "
    "(3) Press, char, then toss - constant stirring steams grains soggy.\n"
)

# Gate: entry must be UTF-8 text of 1-1000 chars, not only whitespace.
assert RECIPE.strip(), "recipe must not be blank"
assert 1 <= len(RECIPE) <= 1000, "recipe must be 1-1000 chars, got %d" % len(RECIPE)
RECIPE.encode("utf-8")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(RECIPE)
