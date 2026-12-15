# Kitchen Perfumery: An Inspired-by La Vie Est Belle Recipe

[![make.fun](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/emasinves0-commits/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/emasinves0-commits/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)

Entry for the [Kitchen Perfumery: An Inspired-by La Vie Est Belle Recipe](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b) bounty on make.fun: one short, simple DIY perfume recipe inspired by La Vie Est Belle's public notes, at most 800 characters.

## Entry

The recipe in `main.py`: a 100g batch where every amount is a whole gram, so any 1g kitchen scale can weigh it — base first (praline, vanilla, patchouli, tonka bean), heart next (iris, jasmine, orange blossom), top last (blackcurrant, pear) so the bright fruit stays fresh. The nine note oils sum to exactly 20g, plus 80g perfumer's alcohol = 100g at 20% strength. It is honest about shopping (blackcurrant, pear, iris, praline, vanilla and tonka are bought as fragrance oils, not pretend essential oils), macerates 14 days with blotter tests on days 7 and 14, carries a one-line fix-it for a too-sweet batch, and ends with a single patch-test note.

## How it works

`main.py` writes the entry text to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), validating that it is 1–800 characters of non-whitespace UTF-8 text and that the formula arithmetic holds (whole grams, oils 20g, total 100g, 20%). The entry is deterministic: the same text on every run.
