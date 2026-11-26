# Knitting patterns — computed checks

Five `PatternDocument` files (spec 013 §6), written 2026-11-26. No test-knitting (D-037); every stitch count below is computed, and every row's text carries the same number as its `stitchCount`.

Conventions shared by all five:

- Row labels number rows continuously across sections (the Rows counter's value is the row label). `repeatCount` is in rows: "Rows 7–60" has `repeatCount` 54.
- `stitchCount` is the count at the **end** of the row or range; the text ends with `(N sts)`, and shawl ranges state interior checkpoints ("123 sts after row 120").
- `counter` is `null` where the Rows counter drives the section. The beanie's sections carry `{"kind": "rows", "title": "Rounds", "repeatEvery": null}` so the primary counter reads "Rounds" (`CounterKind` has no "rounds" case).
- Cast-on is folded into the first row's text; bind-off, seaming and blocking live in `notes` ("Finishing: …"), so the Rows target counts knitted rows only.
- Garter row gauge is 8 rows per inch (18 sts and 32 rows = 4 in on US 8 worsted); stockinette is 6 rows per inch (18 sts and 24 rows = 4 in). Lengths in the brief were turned into row counts at these gauges.
- `free` is a feed field (`index.json`), not a `PatternDocument` field. Intended values: beanie **free**, scarf **free**, shawl / headband / blanket **Pro**.

## 1. `everyday-ribbed-beanie` — Everyday Ribbed Beanie

CO 88 = 8 points × 11 sts. Each decrease round is `*k(n), k2tog*` over 8 points and removes 8 sts; a plain round follows each one except the last. Body 6.5 in at 6 rnds/in = 39 rnds from the cast-on edge (6 brim + 33 body).

| Section | Row | × | Count | Derivation |
| --- | --- | --- | --- | --- |
| Brim · Rounds | Rnds 1–6 | 6 | 88 | CO 88, 2×2 rib (88 = 4 × 22) |
| Body · Rounds | Rnds 7–39 | 33 | 88 | stockinette to 6.5 in |
| Crown · Rounds | Rnd 40 | 1 | 80 | *k9, k2tog* × 8 |
| | Rnd 41 | 1 | 80 | knit |
| | Rnd 42 | 1 | 72 | *k8, k2tog* × 8 |
| | Rnd 43 | 1 | 72 | knit |
| | Rnd 44 | 1 | 64 | *k7, k2tog* × 8 |
| | Rnd 45 | 1 | 64 | knit |
| | Rnd 46 | 1 | 56 | *k6, k2tog* × 8 (switch to DPNs) |
| | Rnd 47 | 1 | 56 | knit |
| | Rnd 48 | 1 | 48 | *k5, k2tog* × 8 |
| | Rnd 49 | 1 | 48 | knit |
| | Rnd 50 | 1 | 40 | *k4, k2tog* × 8 |
| | Rnd 51 | 1 | 40 | knit |
| | Rnd 52 | 1 | 32 | *k3, k2tog* × 8 |
| | Rnd 53 | 1 | 32 | knit |
| | Rnd 54 | 1 | 24 | *k2, k2tog* × 8 |
| | Rnd 55 | 1 | 24 | knit |
| | Rnd 56 | 1 | 16 | *k1, k2tog* × 8 |
| | Rnd 57 | 1 | 8 | *k2tog* × 8; gather (notes) |

- **Rows target: 6 + 33 + 18 = 57** (title "Rounds").
- **Reminders:** none (no `colourChange`, no `repeatEvery`).
- Verified: a Python loop generated the crown rounds as `88 − 8·i` and asserted the final 8 sts at Rnd 57; the checker re-read the file, compared each `(N sts)` with `stitchCount`, and checked labels are contiguous and each range length equals `repeatCount`.

## 2. `garter-stitch-scarf` — Garter Stitch Scarf

| Section | Row | × | Count | Derivation |
| --- | --- | --- | --- | --- |
| Scarf · Rows | Rows 1–480 | 480 | 36 | CO 36; 480 rows = 240 ridges = 60 in at 8 rows/in |
| Stripes (optional) · Repeats, every 20 | Rows 1–20 | 20 | 36 | A |
| | Rows 21–40 (Change to B) | 20 | 36 | |
| | Rows 41–60 (Change to A) | 20 | 36 | |
| | … 24 stripes, alternating, 23 `colourChange` rows … | | | |
| | Rows 461–480 (Change to B) | 20 | 36 | |

- **Rows target: 480** — the Scarf section only. The Stripes section describes the **same** 480 rows with colours; its counter is `{"kind": "repeats", "title": "Stripes", "repeatEvery": 20}` so that, per §6 ("the sum … over the sections whose counter is Rows"), it does not double the target.
- **Reminders:** `everyN` 20 "Stripes" from `repeatEvery`. The 23 `colourChange` rows (21, 41, 61 … 461, alternating "Change to B" / "Change to A") are on the stripes timeline, which is the same row numbering as the Scarf section. **Open point for projectSetup():** the "absolute row" of a `colourChange` in a section that is not Rows-driven is undefined in §6. If the implementation walks every section cumulatively it would place them at rows 501, 521 … — wrong. Suggested rule: only Rows-driven sections advance the absolute row; `colourChange` rows in other sections are offered as reminders at the row their label says (or skipped, leaving the `everyN` reminder). Alternatively drop the second section's `colourChange` values and keep only `repeatEvery`.
- **Deviation from the brief:** the brief said "garter 60 in, Rows 1–360". At any realistic garter row gauge (8–9 rows per inch for worsted on US 8) 360 rows is 40–45 in, not 60 in; 360 = 60 × 6 is the *stockinette* row gauge. The file keeps the 60 in length and uses 480 rows. To go back to 360 rows, change `SCARF_ROWS` (one number) and the size to 45 in / 114 cm; 360 / 20 = 18 stripes still divides.
- Verified: the stripes loop generated 24 entries from `SCARF_ROWS // STRIPE`; the checker asserted contiguity 1–480 in both sections and 36 sts everywhere.

## 3. `triangle-shawl` — Simple Triangle Shawl

CO 3. Row 1 (RS): kfb, k1, kfb → 5 sts. Row 2 (WS): knit. From Row 3, every RS row adds 2 (`k1, kfb, knit to last 2 sts, kfb, k1`), every WS row is knit. Closed form: after row *r* (r ≥ 1) the count is `5 + 2·⌊(r − 1)/2⌋`, i.e. **row + 3** after every WS row (row 120 → 123, matching the brief's example).

| Section | Row | × | Count | Derivation |
| --- | --- | --- | --- | --- |
| Set-up · Rows | Row 1 (RS) | 1 | 5 | CO 3; kfb, k1, kfb |
| | Row 2 (WS) | 1 | 5 | knit |
| Body · Rows | Rows 3–60 | 58 | 63 | 29 RS rows × 2; text: 33 after row 30 |
| | Rows 61–120 | 60 | 123 | 30 × 2; text: 93 after row 90 |
| | Rows 121–180 | 60 | 183 | 30 × 2; text: 153 after row 150 |
| | Rows 181–220 | 40 | 223 | 20 × 2; text: 203 after row 200 |

- **Rows target: 2 + 218 = 220.** BO is in notes.
- **Reminders:** none.
- Size at 20 sts / 40 rows = 4 in: 223 sts ≈ 45 in top edge, 220 rows ≈ 22 in deep.
- Note on wording: with the increases at the two edges and no centre spine, the piece is knitted from the **point up** (the wide bind-off edge is the neck edge). The brief said "top-down"; the pattern text says "from the bottom point up" because that is what the construction is.
- Verified: a Python function `5 + 2*((r-1)//2)` was compared with every range's `stitchCount` and with every "N sts after row M" checkpoint in the texts.

## 4. `garter-headband` — Garter Stitch Headband

| Section | Row | × | Count | Derivation |
| --- | --- | --- | --- | --- |
| Band · Rows | Rows 1–160 | 160 | 14 | CO 14; 160 rows = 80 ridges = 20 in at 8 rows/in |

- **Rows target: 160.** BO and seam are in notes.
- **Reminders:** none.
- Verified: single range; checker confirmed label span = `repeatCount` and `(14 sts)` in the text.

## 5. `baby-blanket` — Colour Block Baby Blanket

CO 120 (even, so seed stitch is `*k1, p1*` on RS rows and `*p1, k1*` on WS rows). Body RS: `[k1, p1] ×3, knit to last 6, [k1, p1] ×3`; WS: `[p1, k1] ×3, purl to last 6, [p1, k1] ×3`. Odd rows are RS, so rows 61, 121 and 175 are RS rows. Three equal 60-row colour blocks (A 1–60 incl. bottom border, B 61–120, C 121–180 incl. top border).

| Section | Row | × | Count | Derivation |
| --- | --- | --- | --- | --- |
| Bottom border (A) · Rows | Rows 1–6 | 6 | 120 | CO 120; seed |
| Body · Rows | Rows 7–60 | 54 | 120 | 27 two-row repeats in A |
| | Rows 61–120 (Change to B) | 60 | 120 | 30 repeats |
| | Rows 121–174 (Change to C) | 54 | 120 | 27 repeats |
| Top border (C) · Rows | Rows 175–180 | 6 | 120 | seed |

- **Rows target: 6 + 168 + 6 = 180.** BO is in notes.
- **Reminders:** row 61 "Change to B"; row 121 "Change to C" (`atValue`, absolute rows counted through sections in order: 6 + 54 = 60 rows precede row 61; 6 + 54 + 60 = 120 precede row 121).
- Size at 18 sts / 24 rows = 4 in: 120 sts ≈ 27 in, 180 rows = 30 in.
- Verified: the checker summed `repeatCount` per section, confirmed contiguity 1–180 and 120 sts throughout, and derived the two reminder rows from the cumulative sum; the seed-stitch parity was checked by hand (stitch *i* odd = knit on RS rows, purl-as-seen on WS rows, alternating each row).

## Totals

| Pattern | Rows target | Reminders |
| --- | --- | --- |
| everyday-ribbed-beanie | 57 (Rounds) | — |
| garter-stitch-scarf | 480 | everyN 20 "Stripes"; 23 colour changes on the optional stripes timeline (see open point) |
| triangle-shawl | 220 | — |
| garter-headband | 160 | — |
| baby-blanket | 180 | row 61 "Change to B", row 121 "Change to C" |

Checker: `/tmp/purlfect_gen/verify.py` (not committed) parses the five files, checks the key order of every object against §6, label ranges against `repeatCount` and contiguity, `(N sts)` / "N sts after row M" against `stitchCount` and against a first-principles simulation per pattern, and prints the totals and reminders above. Result: no problems.
