"""Fridge Raid Breakfast entry for make.fun.

Writes one complete 10-minute high-protein student breakfast recipe
to /output/entry.txt: crispy toast, soft pea scramble, cool
chili-yogurt. Deterministic: the same bytes on every run.
"""

import os
import sys

ENTRY = (
    "Chili-Yogurt Eggs on Crispy Toast (serves 1, about 9 minutes)\n"
    "You need: 3 eggs; 1 thick slice of bread; 100g Greek yogurt; "
    "80g frozen peas; 1 tsp oil; 1 pinch of chili flakes; "
    "salt and black pepper.\n"
    "1. Put the bread in a dry pan over medium heat, 1 minute a side, "
    "until crisp and golden. Set aside.\n"
    "2. Add the oil and peas to the same pan. Cook 2 minutes, stirring, "
    "until hot and bright green.\n"
    "3. Whisk the eggs with a pinch of salt. Pour over the peas and "
    "stir slowly for about 2 minutes, until soft, glossy curds form. "
    "Take off the heat.\n"
    "4. Stir the yogurt with the chili flakes and a pinch of salt.\n"
    "5. Pile the eggs on the toast and spoon the cool yogurt over. "
    "Eat straight away: crisp toast, soft eggs, sweet peas, gentle heat.\n"
    "Protein: about 34g per serving."
)


def validate(entry: str) -> str:
    """Hold the entry to the gate: UTF-8 text of 1-1000 characters."""
    if not 1 <= len(entry) <= 1000:
        raise ValueError(f"entry is {len(entry)} characters, gate allows 1-1000")
    if not entry.strip():
        raise ValueError("entry must not be only white space")
    entry.encode("utf-8")
    return entry


def main() -> int:
    text = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    with open("/output/entry.txt", encoding="utf-8") as f:
        if f.read() != text:
            raise ValueError("written entry does not match the recipe")
    return 0


if __name__ == "__main__":
    sys.exit(main())
