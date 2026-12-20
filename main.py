"""Write the entry text to /output/entry.txt (judge sandbox),
or to output/entry.txt beside this file when run locally.
"""

import os

ENTRY = "Black Opium-inspired kitchen perfume (not the original formula) — 100g batch, 15% strength.\nWeigh on a 0.1g scale: perfumer's alcohol 85.0g (85%).\nTop: pear fragrance oil (skin-safe) 1.5g (1.5%), orange blossom absolute 1.5g (1.5%), pink pepper oil 0.5g (0.5%).\nHeart: black coffee absolute/CO2 3.0g (3%), jasmine absolute 2.0g (2%).\nBase: vanilla absolute 3.5g (3.5%), patchouli oil 1.5g (1.5%), cedarwood oil 1.5g (1.5%). Total 100.0g.\nMethod: Warm thick absolutes (closed bottles, warm water). Add alcohol to a clean glass bottle, then base, heart and top groups, swirling between each. Cap and shake 30 seconds.\nMacerate 2-4 weeks in a dark cupboard, shaking daily; rest 48 hours, chill overnight, coffee-filter if cloudy, then bottle. Too strong? Add 5.0g alcohol and rest 48 hours.\nSafety: Patch-test inside the elbow and wait 24 hours. Follow each supplier's skin-safe/IFRA limit (use less if lower). Avoid eyes, broken skin and flames; keep from children and pets. Stop if irritated."


def main() -> None:
    assert 1 <= len(ENTRY) + 1 <= 1000, f"entry plus newline must be 1-1000 chars, got {len(ENTRY) + 1}"
    assert ENTRY.strip() == ENTRY, "entry must have no stray outer whitespace"
    for note in ("coffee", "vanilla", "jasmine", "orange blossom", "pear",
                 "pink pepper", "patchouli", "cedar"):
        assert note in ENTRY.lower(), f"missing public note: {note}"
    assert "not the original formula" in ENTRY
    assert "Patch-test" in ENTRY and "Macerate 2-4 weeks" in ENTRY
    assert "100.0g" in ENTRY

    if os.path.isdir("/output"):
        out_path = "/output/entry.txt"
    else:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")

    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

    print(f"Wrote {len(ENTRY)} chars (+ newline) to {out_path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
