"""Writes one donut recipe to /output/entry.txt."""

from pathlib import Path

RECIPE_LINES = [
    "Brown Butter Miso Donuts (makes 12)",
    "Ingredients: 500g bread flour, 60g sugar, 8g instant yeast, 5g salt, "
    "2 eggs, 240ml warm milk at 40C, 60g butter, 900ml neutral oil; glaze: "
    "80g browned butter, 25g white miso, 180g powdered sugar, 30ml milk, 1 tsp vanilla.",
    "Method: mix flour, sugar, yeast and salt; add eggs and milk, knead 8 minutes; "
    "knead in soft butter 4 more minutes until smooth. Rise 60 minutes at 26C until "
    "doubled. Roll to 12mm, cut 12 rings, proof 25 minutes. Fry in oil at 175C, "
    "75 seconds per side, until deep gold; drain 2 minutes. Whisk glaze until glossy, "
    "dip warm donuts once, rest 10 minutes so the miso caramel sets.",
    "The first bite is all brown butter and salt; the sweetness arrives late, "
    "like it had to think about it.",
]


def write_recipe() -> None:
    assert len("\n".join(RECIPE_LINES)) <= 1000
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(RECIPE_LINES) + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_recipe()
