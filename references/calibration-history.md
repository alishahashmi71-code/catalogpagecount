# Calibration history

Catalogs this method has been run against, and what each run taught us.
Runs are per-supplier: one extract, measured on its own.

---

## Applied Industrial Technologies master catalog

Edition geometry (re-derived and confirmed in each run so far):
603 × 783 pt; header band 0 → 45.0; footer band 746.9 → 783; content band
701.9 pt tall = 423,245.7 sq pt.

### 2026-08-06 — Ashcroft

**Source:** `Ashcroft.pdf`, 4 pages, printed folios **757, 758, 759, 760**.
**Engine:** A (PyMuPDF 1.28.0). Self-test passed; geometry derived from this
PDF's own art, not carried over from another file.

**Result: Ashcroft = 3.764 pages.** 5 regions, **0 invariant flags**.
Ashcroft 3.764 + Weksler 0.236 = **4.000** exactly, so the four content bands
tile with nothing unattributed.

| Folio | Ashcroft share | Sections |
|---|---|---|
| 757 | 1.000 | Series 1490 Low Pressure Diaphragm Gauge; Duralife Pressure Gauge |
| 758 | 1.000 | Type 1008AL Grade B; Type 1008SL; Type 1279 Duragauge |
| 759 | 0.764 | Series EI Bi-metal Thermometer; Panel Mounting Kit; B-Series Type 400 Pressure Switch |
| 760 | 1.000 | E2G Pressure Transducer |

Notes:

1. **Folio 759 is shared with Weksler** (0.236, "Pressure Snubber", below the
   separator rule at y=581.6). Measured in this run so the page tiles; it bills
   to Weksler, not Ashcroft.
2. **Folio 759 also appears in `Ashcroft_Weksler.pdf` p3, byte-identical** by
   text+drawing hash. Counted once, here. The Weksler run must not re-count it.
3. **Scope is unambiguous.** Ashcroft-branded marks (fill `0.0,0.542,0.764`)
   appear only on these four pages; `Ashcroft_Weksler.pdf` p1/p2 carry Weksler
   marks only. So "the Ashcroft extract" and "all Ashcroft-branded space" give
   the same answer.
4. **Logos are vector, not raster.** `get_image_info()` returns only product
   photos on all four pages. Every Ashcroft mark was located by
   `get_drawings()` fill-colour clustering. Logo counts per page (2 / 3 / 3 / 1)
   matched the sections found visually.
5. **Folio 760 has no separator rules at all** — a single section spanning four
   quadrant spec tables. Rule-count is not a proxy for section count.
6. Page-edge section thumb tabs (~0.7% of the content band) fall inside the
   supplier band they sit in, treated as incidental page furniture.

**Open questions for the customer:**

- Does **Weksler roll up to Ashcroft**? Combined across this extract = 4.000.
  Reported separately; the merged figure is shown only as a clearly-labelled
  pending subtotal.
- **Area vs. slot convention:** this run measures exact area. On folio 759 a
  slot convention would give Ashcroft 3/4 = 0.750 rather than 0.764 — a small
  gap here, but it will be larger on more lopsided pages.

**Match rate vs. human answer key:** not applicable — none supplied. Calibrate
against one before these numbers are used to invoice.

### 2026-08-06 — Weksler

**Source:** `Ashcroft_Weksler.pdf`, 3 pages, printed folios **755, 756, 759**.
**Engine:** A (PyMuPDF 1.28.0). Self-test passed; geometry re-derived from this
PDF's own art — same values as the Ashcroft run, confirmed independently rather
than carried over.

**Result: Weksler = 2.236 pages.** 4 regions, **0 invariant flags**.
Weksler 2.236 + Ashcroft 0.764 = **3.000** exactly.

| Folio | Weksler share | Sections |
|---|---|---|
| 755 | 1.000 | SS Cased Liquid Filled Pressure Gauge; Liquid Filled Vacuum Gauge; U-Clamp Kit |
| 756 | 1.000 | Steel Cased Dry Pressure Gauge; Pressure Gauge EA14; Steel Cased Dry Vacuum Gauge |
| 759 | 0.236 | Pressure Snubber |

Notes:

1. **Folios 755 and 756 are single-supplier.** Three Weksler marks each
   (y = 54.4 / 394.3 / 617.3 and 54.4 / 356.5 / 595.2), and the fill-cluster
   scan found **no other supplier's brand fill** anywhere in either content
   band. Both confirmed visually.
2. **Folio 759 measured identically in both runs.** Independently specified and
   measured in the Ashcroft run and here, it produced the same rectangles and
   the same areas to the digit (Ashcroft 323,569.8 sq pt / 0.764496; Weksler
   99,675.9 sq pt / 0.235504). This is a useful determinism check on the engine.
3. **Do not add the two runs' all-supplier totals.** Ashcroft run = 4.000 over
   folios 757–760; Weksler run = 3.000 over 755/756/759. Summing gives 7.000 for
   what is really **6 unique pages** — folio 759 would be double-counted. Each
   *supplier's* share is counted once; it is the *page* that must not be counted
   twice at catalog level.

**Cross-run figure:** Ashcroft + Weksler combined across the catalog =
3.764 + 2.236 = **6.000** pages over folios 755–760. The per-supplier workbooks
deliberately do **not** print this; their "pending family" line is scoped to
that run's pages only and is labelled as such.

**Open question (unchanged):** does Weksler roll up to Ashcroft for invoicing?
Reported as two separate entities until confirmed.

### 2026-08-06 — Anchor Wiping Cloth Co.

**Source:** `Anchor_Wiping_Cloth_Co.pdf`, 1 page (251 KB), printed folio **184**.
**Engine:** A (PyMuPDF 1.28.0). Self-test passed; geometry re-derived from this
PDF's own art — 603 × 783 pt, header 45.0, footer 746.9, both recovered from the
page (masthead fill 18→45 carrying "Janitorial Products"; full-width rule at
746.9), independently matching the two prior runs rather than carried over.

**Result: Anchor Wiping Cloth Co. = 0.545 pages.** 2 regions, **0 invariant flags**.
Anchor 0.545 + Osborn 0.455 = **1.000** exactly, so the content band tiles with
nothing unattributed.

| Folio | Anchor share | Sections |
|---|---|---|
| 184 | 0.545 | Rags & Wiping Cloths |

Notes:

1. **A keyword search would have got this page exactly backwards.** The token
   "Anchor" appears **zero** times in the page's text layer; the only brand token
   present is "Osborn" (once, inside body copy). Text matching would bill the
   whole page to Osborn and Anchor nothing. Attribution here is entirely
   geometric: the mark above the "Rags & Wiping Cloths" heading, and the
   separator rule beneath the cloth table.
2. **Anchor's logo is raster, Osborn's is vector — on the same page.** The Anchor
   "A+" device is a real image (49.9 × 50.4 pt at y 54.0–104.4, found by
   `get_image_info()`); the three Osborn wordmarks are vector paths (fill
   `0.0,0.334,0.721`, each 84.5 × 25.2 pt) invisible to `get_image_info()`. Both
   scans are needed on the same page — running only one would have missed a
   supplier either way.
3. **Anchor's mark carries no wordmark text**, so the brand name is not readable
   from the art alone. Identity rests on the extract naming, the registry entry
   (already "Confirmed from page art") and the product category. Worth a nod from
   whoever owns the supplier master, since it is the one link in this run not
   established by geometry.
4. **Boundary is the layout's own rule at y=427.71** (x 40.5→567.0, lw 0.25),
   not a computed midpoint. Confirmed visually: it lands in the whitespace
   between the cloth table and the Osborn logos, cutting no table or logo.
5. **The Osborn tier is two-column** (printed gutter rule at x=303.75, y
   438.1–738.0) with logos in both columns — left at y 438.1, right at y 438.1
   and y 633.4. Both columns are Osborn, so the tier is measured as one
   full-bleed band; no column split was invented where no supplier boundary
   exists.
6. **First page in this catalog where the subject supplier owns less than the
   majority-by-default reading would suggest.** Anchor holds the upper 54.5% of
   the content band; Osborn holds the lower 45.5% and bills on its own sheet.
7. Page furniture inside the Anchor band — the "PRE-PACKED QUANTITIES" icon
   (x 547.8–567.0, y 53.9–79.2) and the page-edge thumb tab (y 240.8–328.0) —
   treated as incidental, consistent with the Ashcroft and Weksler runs.

**Open questions for the customer:**

- **Area vs. slot convention.** This is the most lopsided page measured so far
  and the conventions diverge here: exact area gives Anchor 0.545 / Osborn 0.455,
  while a two-slot convention would give 0.500 / 0.500. Confirm which convention
  the invoice uses before this number is billed.
- **Is folio 184 also in the Osborn extract?** Osborn holds 0.455 of this page
  and has not been run yet. When it is, folio 184 must be counted once — the same
  care as folio 759 across the Ashcroft/Weksler runs.

**Match rate vs. human answer key:** not applicable — none supplied. Calibrate
against one before these numbers are used to invoice.

### 2026-08-06 — API Heat Transfer

**Source:** `API_Heat_Transfer_Thermal_Transfer_Products.pdf`, 4 pages (742 KB),
printed folios **670, 671, 673, 674**.
**Engine:** A (PyMuPDF 1.28.0). Self-test passed; geometry re-derived from this
PDF's own art — same edition values as the three prior runs, confirmed
independently.

**Result: API Heat Transfer = 3.092 pages.** 7 regions, **0 invariant flags**.
API 3.092 + Warren Electric 0.431 + Parker 0.354 + house 0.123 = **4.000**
exactly, so all four content bands tile with nothing unattributed.

| Folio | API share | Sections (all logo'd TTP) |
|---|---|---|
| 670 | 0.569 | RM Series Air Cooled Rear Mount Oil Cooler; BOL Series Aluminum Air Over Oil Cooler |
| 671 | 1.000 | AOC Series Air Over Oil Cooler; Brazed Plate Heat Exchanger; Water Cooled Cool Loop |
| 673 | 0.877 | Electronic Temperature Control; Air Cooled Cool Loop; EKS Series Compact Water Cooled Oil Cooler |
| 674 | 0.646 | SB Series Water Over Oil Cooler; Modulating Water Valve; Bulb Well |

Notes:

1. **The extract is non-contiguous: 670, 671, 673, 674 — folio 672 is not in the
   file.** The run-status table previously recorded this extract as "670–674",
   which is wrong in two ways: it implies five pages, and it implies a contiguous
   run. A page offset would have mislabelled pages 3 and 4 as folios 672 and 673.
   Corrected in the README; a folio map is used.
2. **Independent confirmation of the pending API/Warren figure.** The registry
   already carried "combined would be **3.523** pages" for API + Warren Electric.
   This run, measured from scratch, gives 3.092007 + 0.431272 = **3.523279 →
   3.523** — a match to three decimals, arrived at without reference to the prior
   number. That also independently confirms the house-box boundary choice in
   note 5; a midpoint boundary there would have produced 3.517.
3. **Warren Electric on folio 670 carries no API lockup.** Its logo is a *raster*
   image ("WARREN ELECTRIC HEATING TECHNOLOGIES", 117.8 × 23.8 pt), while the two
   TTP marks below it on the same page are *vector* and both read "AN **API** HEAT
   TRANSFER COMPANY". The lockup is the whole basis for TTP → API, and its
   absence is the whole basis for holding Warren Electric separate — the
   distinction is visible in the art, not in the text layer.
4. **Parker owns the bottom of folio 674** (0.354, Bladder Accumulator), found by
   the fill-cluster scan as a 65.7 × 25.2 pt black vector wordmark below the rule
   at y=498.29. Nothing in the extract's filename hints at Parker; this is the
   second run in a row where the filename understated the supplier count.
5. **First measured house-content box.** Folio 673 carries the "Not Finding What
   You Need?" Applied callout. Its boundary is the box's **own stroked border**
   (rect `[36.5, 660.9, 562.0, 737.5]`), used in preference to a computed midpoint
   on the same principle as a separator rule — it is the layout's own line. The
   region runs full-bleed to the footer so the 9.4 pt of page-bottom whitespace
   below the box falls to house rather than inflating TTP's share. Billed as
   0.123, excluded, not redistributed.
6. **Every page is multi-section but only two are multi-supplier.** Folios 671
   and 673 are single-supplier (three TTP sections each, no other brand fill in
   the content band); 670 and 674 each carry one non-API supplier. Rule count is
   not a proxy for supplier count — as on Ashcroft's folio 760, in the opposite
   direction.
7. Page-edge thumb tabs mirror with the folio: left edge (x −9.0 → 33.8) on the
   even folios 670/674, right edge (x 569.2 → 612.0) on the odd folios 671/673.
   Each falls inside the supplier band it sits in, treated as incidental.

**Open questions for the customer:**

- **Does Warren Electric roll up to API Heat Transfer?** Unchanged and now
  measured: separate they are 3.092 and 0.431; combined 3.523. Reported as two
  entities, with the merged figure shown only as a clearly-labelled pending
  subtotal.
- **House-box boundary convention.** This run sets the boundary at the callout
  box's own border. The alternative — the midpoint of the whitespace between the
  TTP footnotes (y=651.9) and the box (y=660.9) — would move API's folio-673
  share from 0.877 to 0.871. Note 2 suggests the box border matches whatever the
  earlier pass used, but it is worth an explicit ruling since every future house
  box will follow it.
- **Is folio 672 genuinely not API's?** It is absent from this extract. Confirm
  whether it holds API content that simply was not supplied, rather than assuming
  the gap is meaningful.

**Match rate vs. human answer key:** not applicable — none supplied. Calibrate
against one before these numbers are used to invoice.

### 2026-08-06 — Ashcroft & Weksler re-verification (no new measurement)

Both source PDFs were supplied again after the original runs. Rather than
re-running blind, the committed specs were replayed against the actual files and
the geometry re-derived independently. **No number changed.** Two notes did.

**Reproducibility:** both measurement CSVs came out **byte-identical** to the
committed versions (`diff` clean) — same engine, same spec, same file, same
digits. Ashcroft 3.764 / Weksler 0.236 over folios 757–760; Weksler 2.236 /
Ashcroft 0.764 over 755, 756, 759.

**Folio 759 identity re-confirmed.** `Ashcroft.pdf` p3 and
`Ashcroft_Weksler.pdf` p3 hash identically over text + drawing geometry
(`2472a7e9e7c0b7b7`), and the two runs' overlay PNGs for that page are
md5-identical (`6d7869de…`). The page renders and measures the same in both runs.

**Every claimed boundary independently confirmed.** All separator rules cited in
the committed specs are present in the page art to within 0.1 pt: 262.19 (757);
258.08 / 508.72 (758); 325.59 / 581.59 (759); none on 760; 351.77 / 574.75 (755);
340.98 / 579.73 (756).

**Overlays now exist and have been checked.** The originals were gitignored, so
no overlay image survived the original runs — the numbers had no audit trail in
this environment until now. All 7 were regenerated and visually inspected; every
boundary lands in whitespace, none cuts a table, logo or photo.

**Two note corrections, both on folio 759, neither affecting a number:**

1. The Ashcroft spec gave the two-column tier's marks as "y=356.0 and y=358.2".
   The correct origins are **x=36.0 y=356.2** (left column) and **x=305.2 y=356.0**
   (right column); 358.2/358.5 are the *second path rects* of those same two
   marks, not separate marks. Each Ashcroft mark is drawn as two brand-fill rects.
2. The Weksler spec said folio 759 carries "two Ashcroft marks". It carries
   **three** — the right-column mark at x=305.2 was missed. The Ashcroft run's own
   count of three was right, so the two specs disagreed about the same page.

**New fingerprint recorded.** Ashcroft's brand fill is `0.0, 0.542, 0.764`;
Weksler's is `0.0, 0.441, 0.674`. They are close blues, and on the shared page
both are present — this pair is what separates them. Now stored in `brand_fills`
in both specs so it is a lookup rather than a rediscovery.

**What this run does not establish:** it is a reproducibility and self-consistency
check, not a validation against ground truth. Both runs could be identically
wrong about a business convention (area vs. slot, the Weksler roll-up). A human
answer key is still owed before invoicing.

### Pending

Badger Meter — not yet run. Three suppliers are now known to hold billable space
with no run of their own: **Osborn** (0.455 on folio 184), **Parker Hannifin**
(0.354 on folio 674) and **Warren Electric** (0.431 on folio 670).
