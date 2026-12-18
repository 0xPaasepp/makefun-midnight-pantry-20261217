import os

TEXT = """CHILI-PEANUT MIDNIGHT NOODLES (1 bowl, 8 min)
Salty, sweet, hot and glossy — from cupboard staples.
Need: 85g instant ramen/spaghetti; 80g frozen peas; 1 egg (peas/egg skippable).
Sauce: 2 tbsp peanut butter + 1 tbsp soy + 2 tsp vinegar/lime + 1 tsp sugar + 1-2 tsp chili crisp/flakes + 1 grated garlic clove (optional).
1. Boil noodles in 750ml water, 1 min shy of packet time; peas in for final 60 sec. Save 120ml noodle water, drain.
2. Whisk sauce in your eating bowl with 3 tbsp hot noodle water till pourable, like thin tahini.
3. Add noodles/peas; toss 30 sec, adding noodle water 1 tbsp at a time till glossy, not soupy.
4. Fry egg in 1 tsp oil over medium-high, 2 min: crisp edges, runny yolk. Top noodles, break yolk, eat.
Pro tip: Build sauce in the bowl first — starchy water melts peanut butter silky; stirred into drained noodles, it clumps and never fully lets go."""
OUTPUT = "/output/entry.txt"


def main():
    # Card sanity: title first, pro tip last, nothing trimmed in between.
    assert TEXT.startswith("CHILI-PEANUT") and "\nPro tip:" in TEXT
    assert 600 <= len(TEXT) <= 950
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
