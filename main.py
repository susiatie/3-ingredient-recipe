"""The 3-ingredient home recipe that tastes expensive.

Builds the one-line recipe from its ingredient list and method, then
saves it to /output/entry.txt for the sealed grader.
"""

INGREDIENTS = ("Potatoes", "miso", "butter")
METHOD = (
    "smash them flat, roast in foaming miso butter "
    "till edges lace like a chef's side dish."
)


class Recipe:
    def __init__(self, ingredients, method):
        self.ingredients = ingredients
        self.method = method

    def line(self) -> str:
        return f"{', '.join(self.ingredients)}: {self.method}"


def main() -> None:
    import pathlib

    out = pathlib.Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(
        Recipe(INGREDIENTS, METHOD).line(), encoding="utf-8"
    )


if __name__ == "__main__":
    main()
