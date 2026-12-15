#!/usr/bin/env python3
"""Kitchen Perfumery: An Inspired-by La Vie Est Belle Recipe.

Writes one short DIY perfume recipe to /output/entry.txt.
Deterministic: the entry is a fixed string; the program only validates
it (1-800 characters, not whitespace-only, UTF-8) and writes it with
no trailing newline. Formula guard: the nine note oils sum to 20g,
plus 80g perfumer's alcohol = 100g at 20% strength, every amount a
whole gram a 1g kitchen scale can weigh.
"""
import os

ENTRY = """La Vie at the Kitchen Table — 100g, whole grams only
Original inspired-by blend from public notes. Need: 150ml dark bottle, 1g kitchen scale, funnel; fragrance oils (blackcurrant, pear, iris, praline, vanilla, tonka), jasmine, orange-blossom and patchouli oils, perfumer's alcohol.
Weigh into bottle, base first: praline 3g, vanilla 2g, patchouli 1g, tonka bean 2g. Heart: iris 2g, jasmine 3g, orange blossom 3g. Top last: blackcurrant 2g, pear 2g. Pour in 80g alcohol: oils 20g + 80g = 100g at 20%. Cap, shake 1 minute.
Macerate 14 days cool/dark, shake daily week 1; blotter days 7 and 14 — ready when praline-vanilla softens yet pear sparkles. Two sprays wear top, heart, then base in that order. Too sweet? Next batch praline 2g, iris 3g.
Patch-test inner elbow; wait 24 hours before wearing."""

# praline, vanilla, patchouli, tonka, iris, jasmine, orange blossom,
# blackcurrant, pear — whole grams, in weighing order.
NOTE_GRAMS = [3, 2, 1, 2, 2, 3, 3, 2, 2]
ALCOHOL_GRAMS = 80


def main():
    text = ENTRY
    assert 1 <= len(text) <= 800, f"entry length {len(text)} out of range"
    assert text.strip(), "entry is whitespace only"
    assert all(g == int(g) and g >= 1 for g in NOTE_GRAMS), "amounts must be whole grams"
    oils = sum(NOTE_GRAMS)
    assert oils == 20, f"note oils sum to {oils}g, not 20g"
    total = oils + ALCOHOL_GRAMS
    assert total == 100 and oils / total == 0.20, "batch must be 100g at 20%"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
