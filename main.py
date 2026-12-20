#!/usr/bin/env python3
"""Emit the kitchen perfumery recipe for the make.fun harness."""

from pathlib import Path

RECIPE = (
    "Black Opium-inspired kitchen perfume (not the original formula) — "
    "100g batch, 15% strength.\n"
    "Weigh on a 0.1g scale: perfumer's alcohol 85.0g (85%).\n"
    "Top: pear fragrance oil (skin-safe) 1.5g (1.5%), orange blossom "
    "absolute 1.5g (1.5%), pink pepper oil 0.5g (0.5%).\n"
    "Heart: black coffee absolute/CO2 3.0g (3%), jasmine absolute 2.0g (2%).\n"
    "Base: vanilla absolute 3.5g (3.5%), patchouli oil 1.5g (1.5%), "
    "cedarwood oil 1.5g (1.5%). Total 100.0g.\n"
    "Method: Warm thick absolutes (closed bottles, warm water). Add alcohol "
    "to a clean glass bottle, then base, heart and top groups, swirling "
    "between each. Cap and shake 30 seconds.\n"
    "Macerate 2-4 weeks in a dark cupboard, shaking daily; rest 48 hours, "
    "chill overnight, coffee-filter if cloudy, then bottle. Too strong? "
    "Add 5.0g alcohol and rest 48 hours.\n"
    "Safety: Patch-test inside the elbow and wait 24 hours. Follow each "
    "supplier's skin-safe/IFRA limit (use less if lower). Avoid eyes, "
    "broken skin and flames; keep from children and pets. Stop if irritated."
)
LIMIT = 1000
REQUIRED_NOTES = (
    "coffee", "vanilla", "jasmine", "orange blossom",
    "pear", "pink pepper", "patchouli", "cedar",
)


def validate(recipe: str) -> str:
    if recipe.strip() != recipe:
        raise ValueError("recipe has stray outer whitespace")
    if not 1 <= len(recipe) + 1 <= LIMIT:
        raise ValueError(f"recipe plus newline is {len(recipe) + 1} characters")
    lowered = recipe.lower()
    for note in REQUIRED_NOTES:
        if note not in lowered:
            raise ValueError(f"missing public note: {note}")
    for phrase in ("not the original formula", "Patch-test",
                   "Macerate 2-4 weeks", "100.0g", "85.0g"):
        if phrase not in recipe:
            raise ValueError(f"missing required phrase: {phrase}")
    return recipe


def destination() -> Path:
    sandbox = Path("/output")
    if sandbox.is_dir():
        return sandbox / "entry.txt"
    local = Path(__file__).resolve().parent / "output"
    local.mkdir(parents=True, exist_ok=True)
    return local / "entry.txt"


def main() -> None:
    recipe = validate(RECIPE)
    target = destination()
    target.write_text(recipe + "\n", encoding="utf-8")
    print(f"wrote {len(recipe)} characters (+ newline) to {target}")
    print(recipe)


if __name__ == "__main__":
    main()
