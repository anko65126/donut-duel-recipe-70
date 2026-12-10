"""Build a single donut entry and save it under /output."""

from pathlib import Path

TITLE = "Cardamom Sugar Donuts with Brown Butter Glaze (makes 12)"

PANTRY = (
    "Dough: 480g bread flour, 55g sugar, 7g instant yeast, 6g salt, "
    "2 tsp cardamom, 2 eggs, 230ml milk at 38C, 55g soft butter. "
    "Fry in 1L neutral oil. Glaze: 90g butter, 170g icing sugar, "
    "35ml milk, 1 tsp vanilla, pinch salt. Coat: 60g sugar + 1 tsp cardamom."
)

STEPS = (
    "Method: Whisk flour, sugar, yeast, salt and cardamom. Add eggs and milk, "
    "mix 2 minutes, knead 7 minutes, work in butter, knead 5 minutes more until "
    "smooth. Flour hands if sticky. Rise 60 minutes at 25C until "
    "doubled. Roll to 12mm, cut 12 rings (8cm outside, 3cm hole), proof 30 minutes "
    "at 25C. Heat oil to 175C, fry 3 at a time for 80 seconds per side until "
    "golden, drain 2 minutes; let oil return to 175C between batches. Brown glaze "
    "butter 3 minutes, whisk with sugar, milk, "
    "vanilla and salt. Dip warm donuts, toss in cardamom sugar, rest 8 minutes to set."
)

CLOSING = (
    "I made 12, photographed 12, and served 11. Somewhere between the rack "
    "and the table, quality control happened."
)


def compose_entry() -> str:
    sections = [TITLE, PANTRY, STEPS, CLOSING]
    return "\n".join(sections)


def save_entry() -> None:
    body = compose_entry()
    if len(body) > 1000:
        raise ValueError(f"entry too long: {len(body)}")
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(body + "\n", encoding="utf-8")


if __name__ == "__main__":
    save_entry()
