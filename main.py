"""Kewpie-Yolk Tonkotsu — one-line ramen recipe entry.

Writes the single-sentence recipe to /output/entry.txt for the make.fun
gate (UTF-8, 1-200 characters) and pairwise judge. The line names the
broth build, noodle timing, tare/seasoning, toppings, and one memorable
trick (a Kewpie-and-yolk emulsion that turns chicken stock into a
tonkotsu-style cream), ending on the bowl being eaten.
"""

from pathlib import Path

ENTRY = (
    "Whisk 1 tbsp Kewpie, yolk, 1 tsp soy, garlic in bowl; pour 400ml hot "
    "chicken stock simmered 10 min with ginger over 90-sec ramen, top "
    "scallions, chili oil, slurp as tonkotsu-cream clings to noodles."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    """Write the entry line, creating /output if it does not exist."""
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} characters"
    # Plain ASCII keeps byte length equal to character length, which is
    # what the smaller-bytes tie-break measures.
    assert len(ENTRY.encode("utf-8")) == len(ENTRY), "entry must be ASCII"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be one line"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
