"""Midnight Pantry Rescue recipe card (600-950 chars) to /output/entry.txt."""
import os

ENTRY = """Midnight Crispy Chickpea & Peanut Noodles (1 hungry cook, 12 min)
Ingredients: 80g spaghetti or instant noodles; 120g tinned chickpeas, drained; 1 tbsp peanut butter (16g); 2 tsp soy sauce; 1 tsp vinegar or lemon juice; 1 tsp sugar/honey; 1/2 tsp chilli flakes; 1 tbsp oil; 60ml hot noodle water; handful frozen peas (50g) if you have them.
1. Boil noodles in salted water 1 minute shy of packet time; add peas for last 2 minutes. Save 60ml water, drain.
2. Meanwhile fry chickpeas in oil on high 4-5 minutes, shaking once, until crisp-edged; salt lightly.
3. Whisk peanut butter, soy, vinegar, sugar, chilli and hot water to a pourable sauce (about 3 tbsp).
4. Toss noodles in sauce off the heat 30 seconds until glossy; top with chickpeas.
Pro tip: sauce too thick? Add hot water 1 tsp at a time — peanut sauce tightens as it cools, so serve it looser than looks right."""


def main() -> None:
    assert 600 <= len(ENTRY) <= 1000, len(ENTRY)
    out = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        out = "entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)


# Entry point: write the final recipe card exactly as judged.
if __name__ == "__main__":
    main()
