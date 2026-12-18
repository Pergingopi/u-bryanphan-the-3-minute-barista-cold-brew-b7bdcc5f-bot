"""Cold brew concentrate entry: one recipe, at most 180 characters.

The recipe is assembled from its judged parts — ratio, grind cue, steep,
dilution, and the anti-bitterness secret — then validated against the
bounty cap before it is written to /output/entry.txt.
"""

import os
import stat

MAX_CHARS = 180
OUTPUT_PATH = "/output/entry.txt"

PARTS = (
    "Stir 100g coffee (sea-salt grind) into 700g cold water in jar;",
    "cover, steep 16h in fridge, filter, dilute 1:2 in water.",
    "Secret: never squeeze grounds—pressing frees bitter fines.",
)


def build_recipe() -> str:
    recipe = " ".join(PARTS)
    if not 1 <= len(recipe) <= MAX_CHARS:
        raise ValueError(f"recipe is {len(recipe)} chars, cap is {MAX_CHARS}")
    return recipe


def write_entry(text: str) -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(
        OUTPUT_PATH,
        stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH,
    )


def main() -> None:
    write_entry(build_recipe())


if __name__ == "__main__":
    main()
