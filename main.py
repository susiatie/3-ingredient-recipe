"""Three ingredients, one line, expensive taste.

Bounty: The 3-Ingredient Home Recipe That Tastes Expensive.
The sealed grader reads /output/entry.txt; the recipe goes there,
laced edges and all, ready to cook tonight.
"""

STAPLES = "Potatoes, miso, butter"
TECHNIQUE = "smash them flat, roast in foaming miso butter till edges lace like a chef's side dish."


def recipe_line() -> str:
    return "%s: %s" % (STAPLES, TECHNIQUE)


def serve() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as plate:
        plate.write(recipe_line())


if __name__ == "__main__":
    serve()
