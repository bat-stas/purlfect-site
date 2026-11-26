# Crochet patterns — computed checks

Five `PatternDocument` files (spec 013 §6), written 2026-11-26. No test-crocheting (D-037); every stitch count below is computed, and every row's text ends with the same number it carries in `stitchCount`.

Conventions shared by all five:

- Counts in `(N sts)` are the stitches of the round or row only: chain spaces, turning chains and the joining sl st are not counted. Amigurumi rows use `(N sc)`.
- `counter` is `null` for sections the Rows counter drives; sections worked in rounds carry `{"kind": "rows", "title": "Rounds", "repeatEvery": null}` so the counter is still the Rows counter (summed into the target) but reads "Rounds". `CounterKind` has no "rounds" case.
- Reminders are `atValue` at the absolute row of every `colourChange`, counting `repeatCount` and sections in order. No section uses `repeatEvery`, so no `everyN` reminders.
- `free` is not a `PatternDocument` field; it belongs to the feed entry (`index.json`, `kind: purlfect`). Intended values: granny square **free**, the other four **Pro**.

## 1. `classic-granny-square-blanket` — Classic Granny Square Blanket

The sample's six rounds (`docs/design/assets/sample-pattern.html`), structured. The foundation ring (ch 4, join) is folded into Rnd 1 so the Square section is exactly 6 rounds. The sample's parentheticals "(12 side clusters)" on Rnd 4 and "(16 side clusters)" on Rnd 5 are one round off (total clusters per round are 4, 8, 12, 16, 20, 24, so Rnd 4 has 16 and Rnd 5 has 20); they are replaced by dc counts.

| Section | Row | × | Count | Derivation |
| --- | --- | --- | --- | --- |
| Square (make 48) · Rounds | Rnd 1 | 1 | 12 | 4 clusters × 3 dc |
| | Rnd 2 | 1 | 24 | 4 corners × 2 clusters |
| | Rnd 3 | 1 | 36 | 8 corner + 4 side clusters |
| | Rnd 4 (Change to B) | 1 | 48 | 8 + 8 |
| | Rnd 5 | 1 | 60 | 8 + 12 |
| | Rnd 6 (Change to C) | 1 | 72 | 8 + 16 → 18 dc and 5 ch-1 sps per side |
| Joining · Rows | Strips 1–6 | 6 | 126 | 7 seams × 18 sl sts |
| | Long seams 1–5 | 5 | 151 | 8 squares × 18 + 7 meeting points |
| Border · Rows | Rnd 1 | 1 | 716 | long edge 8×(18+5)+7×2 = 198; short edge 6×23+5×2 = 148; 2×198 + 2×148 + 4 corners × 6 |

- **Rows target: 6 + 11 + 1 = 18.** (The counter counts one square's rounds; the notes say to reset it for each of the 48 squares.)
- **Reminders:** row 4 "Change to B"; row 6 "Change to C".
- Verified by `12·n` for the rounds and the edge arithmetic above in a Python script; the checker re-read the files and compared each text tail with `stitchCount`.

## 2. `simple-dishcloth` — Simple Dishcloth

| Section | Row | × | Count | Derivation |
| --- | --- | --- | --- | --- |
| Body · Rows | Row 1 | 1 | 31 | ch 32, sc from 2nd ch |
| | Rows 2–34 | 33 | 31 | even |
| Border · Rows | Rnd 1 | 1 | 136 | corners 4 × 3; sides 33 row ends × 2; top 29 + bottom 29 (the two end sts of Row 34 and the two end loops of the chain are the corners) |

- **Rows target: 34 + 1 = 35.**
- **Reminders:** none.
- Verified: `3+33+3+29+3+33+3+29 = 136` computed in the generator; checker confirmed the range label 2–34 matches `repeatCount` 33.

## 3. `amigurumi-ball` — Amigurumi Ball

| Section | Row | × | Count | Instruction |
| --- | --- | --- | --- | --- |
| Ball · Rounds | Rnd 1 | 1 | 6 | magic ring |
| | Rnd 2 | 1 | 12 | inc in each |
| | Rnd 3 | 1 | 18 | (sc 1, inc) × 6 |
| | Rnd 4 | 1 | 24 | (sc 2, inc) × 6 |
| | Rnd 5 | 1 | 30 | (sc 3, inc) × 6 |
| | Rnd 6 | 1 | 36 | (sc 4, inc) × 6 |
| | Rnds 7–12 | 6 | 36 | even |
| | Rnd 13 | 1 | 30 | (sc 4, dec) × 6 |
| | Rnd 14 | 1 | 24 | (sc 3, dec) × 6 |
| | Rnd 15 | 1 | 18 | (sc 2, dec) × 6, stuff |
| | Rnd 16 | 1 | 12 | (sc 1, dec) × 6 |
| | Rnd 17 | 1 | 6 | dec around, close |

- **Rows target: 17.**
- **Reminders:** none.
- Verified: the checker parses each instruction ("*Sc in next k sts, inc/dec …", "Inc in each", "Dec around", "Sc in each st around") and recomputes the count from the previous round (`prev + prev/(k+1)` for inc, `prev − prev/(k+2)` for dec, asserting the division is exact); all 12 derived counts match.

## 4. `amigurumi-bunny` — Amigurumi Bunny

| Section | Row | × | Count | Instruction |
| --- | --- | --- | --- | --- |
| Head · Rounds | Rnd 1 | 1 | 6 | magic ring |
| | Rnd 2 | 1 | 12 | inc in each |
| | Rnd 3 | 1 | 18 | (sc 1, inc) × 6 |
| | Rnd 4 | 1 | 24 | (sc 2, inc) × 6 |
| | Rnd 5 | 1 | 30 | (sc 3, inc) × 6 |
| | Rnds 6–10 | 5 | 30 | even (eyes between Rnds 7 and 8) |
| | Rnd 11 | 1 | 24 | (sc 3, dec) × 6 |
| | Rnd 12 | 1 | 18 | (sc 2, dec) × 6, stuff |
| | Rnd 13 | 1 | 12 | (sc 1, dec) × 6 |
| | Rnd 14 | 1 | 6 | dec around, close |
| Body · Rounds | Rnd 1 | 1 | 6 | magic ring |
| | Rnd 2 | 1 | 12 | inc in each |
| | Rnd 3 | 1 | 18 | (sc 1, inc) × 6 |
| | Rnd 4 | 1 | 24 | (sc 2, inc) × 6 |
| | Rnds 5–8 | 4 | 24 | even |
| | Rnd 9 | 1 | 18 | (sc 2, dec) × 6 |
| | Rnds 10–11 | 2 | 18 | even |
| | Rnd 12 | 1 | 12 | (sc 1, dec) × 6, stuff, leave open |
| Ears (make 2) · Rounds | Rnd 1 | 1 | 6 | magic ring |
| | Rnd 2 | 1 | 9 | (sc 1, inc) × 3 |
| | Rnd 3 | 1 | 12 | (sc 2, inc) × 3 |
| | Rnds 4–9 | 6 | 12 | even |
| | Rnd 10 | 1 | 9 | (sc 2, dec) × 3, flatten |

- **Rows target: 14 + 12 + 10 = 36.** (The Ears section counts one ear; the notes say to reset it for the second.)
- **Reminders:** none.
- Verified: same instruction parser as the ball; all 17 shaping/even rounds re-derive to the stored counts. Assembly and the face live in `notes` because they have no stitch count.

## 5. `chunky-cowl` — Chunky Cowl

| Section | Row | × | Count | Instruction |
| --- | --- | --- | --- | --- |
| Cowl · Rows | Rnd 1 | 1 | 70 | ch 70 joined, hdc in each ch |
| | Rnds 2–7 | 6 | 70 | even |
| | Rnd 8 (Change to B) | 1 | 70 | even, color B |
| | Rnds 9–14 | 6 | 70 | even, fasten off after 14 |

- **Rows target: 1 + 6 + 1 + 6 = 14.**
- **Reminders:** row 8 "Change to B".
- Verified: constant 70 confirmed by the checker's "hdc in each st/ch around" rule; the two range labels match their `repeatCount`s (6 and 6) and 1 + 6 + 1 + 6 = 14.

## How the files were checked

A generator (`/tmp/purlfect-gen/gen.py`, not committed) computes every count from the shaping rule and appends the `(N sts)`/`(N sc)` tail from the same integer, so text and `stitchCount` cannot disagree. A separate checker (`check.py`) then re-reads the five JSON files and asserts: key order and types match §6 (`id, title, craft, level, type, summary, materials, tools, gauge, finishedSize, abbreviations, sections, notes`; rows `label, text, repeatCount, stitchCount, colourChange`; counters `kind, title, repeatEvery`); `type` and `level` are in the feed's lists; every text ends with `(N sts|sc)` equal to `stitchCount`; range labels ("Rnds 7–12") span exactly `repeatCount`; amigurumi and even rounds re-derive from the instruction text; and it prints the Rows target and the colour-change reminders per pattern:

```
amigurumi-ball: 17 rows; reminders []
amigurumi-bunny: 36 rows; reminders []
chunky-cowl: 14 rows; reminders [(8, 'Change to B')]
classic-granny-square-blanket: 18 rows; reminders [(4, 'Change to B'), (6, 'Change to C')]
simple-dishcloth: 35 rows; reminders []
0 errors
```
