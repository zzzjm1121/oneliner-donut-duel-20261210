#!/usr/bin/env python3
"""Donut Duel: Recipes Go Head to Head — recipe entry for make.fun.

The entry program writes the entry text to the grader's output file.
Gate: 1000 characters of UTF-8 text (the sealed scorer accepts 1 to 1000),
written 2026-12-10. Revised once after the first local run: the entry stays
at 677 characters over 7 lines; the recipe itself is unchanged.

A yeasted brown-butter maple donut: exact amounts, timed method with
temperatures, and a glaze matched to the dough.
"""

import os

MAX_CHARS = 1000

PARTS = (
    "Brown-Butter Maple Donuts (makes 12)\n"
    "Dough: 500g bread flour, 60g sugar, 7g instant yeast, 8g salt, "
    "250ml warm milk, 1 egg plus 1 yolk, 60g soft butter.\n"
    "Mix flour, sugar, yeast and salt; add milk, egg and yolk, knead "
    "8 minutes, then knead in butter until smooth, 5 more minutes.\n"
    "Cover and rise 1 hour until doubled. Roll to 1.5cm thick, cut 8cm "
    "rings, rest 30 minutes until puffy.\n"
    "Fry in oil at 180C for 60-90 seconds per side until golden; drain "
    "on a rack for 5 minutes.\n"
    "Glaze: melt 40g butter until browned and nutty, whisk with 120g "
    "icing sugar, 3 tbsp maple syrup and 1 tbsp milk.\n"
    "Dip each warm donut, let set 10 minutes, and serve while the glaze "
    "is still slightly tacky."
)


def entry_text() -> str:
    """Join the parts and check the gate."""
    text = "".join(PARTS)
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry text outside the gate")
    if not text.strip():
        raise ValueError("entry text is blank")
    return text


# Entry point: write entry.txt and exit.
def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(entry_text() + "\n")


if __name__ == "__main__":
    main()
