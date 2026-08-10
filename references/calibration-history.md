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

### 2026-08-06 — Badger Meter (three extracts, reassembled)

**Source:** three files — `Badger_Meter_Blancett.pdf` (folio 665),
`Badger_Meter_FloTech.pdf` (666), `Badger_Meter_Hedland.pdf` (667–669).
**Engine:** A (PyMuPDF 1.28.0). Self-test passed; geometry re-derived.

**Result: Badger Meter = 4.613 pages.** 8 regions, **0 invariant flags**.
Badger 4.613 + Lake Monitors 0.203 + house 0.184 = **5.000** exactly.

| Folio | Badger share | Brand as logo'd |
|---|---|---|
| 665 | 0.613 | Blancett (left lower + whole right column) |
| 666 | 1.000 | Flo-tech (five marks) |
| 667 | 1.000 | Hedland |
| 668 | 1.000 | Hedland |
| 669 | 1.000 | Hedland |

Notes:

1. **Reassembly, not three runs.** The folios are contiguous (665–669) with no
   page in more than one file, so the parts were joined in printed-folio order and
   measured once — the skill's step-1 instruction for a supplier whose space
   arrives split. Every assembled page was verified byte-identical to its origin
   by text+drawing hash before measuring. Three separate runs would have produced
   three workbooks for one billing entity and no single defensible total.
2. **None of the three Badger brands carries a Badger Meter lockup.** Blancett,
   Flo-tech and Hedland all show their own logo only. The grouping rests entirely
   on Applied's extract naming (`Badger_Meter_*`), which is the customer's own
   grouping — the same basis the registry already accepted for Blancett, now
   extended to Flo-tech and Hedland.
3. **Lake Monitors is on folio 665 and is NOT in the total.** Its vector mark
   (fill `0.299,0.512,0.766`) owns the top of the left column, 0.203 pages, and
   carries no Badger lockup — the Warren Electric situation exactly. The registry
   had it mapped straight to Badger Meter while simultaneously recording its
   status as "Inferred", which silently merged an unconfirmed roll-up. Removed
   from `MAP` and added to `PENDING_FAMILIES`; combined would be 4.816.
4. **Column-local rules matter here.** Folio 665's two columns break at different
   heights — left at y=332.78 (x 36.0–293.3), right at y=302.37 (x 305.6–562.9).
   Treating either as full-width would have moved Lake Monitors' boundary.

### 2026-08-06 — Behringer Corp.

**Source:** `Behringer_Corp.pdf`, 2 pages, printed folios **678, 679**.
**Engine:** A (PyMuPDF 1.28.0). Self-test passed; geometry re-derived.

**Result: Behringer Corp. = 1.578 pages.** 4 regions, **0 invariant flags**.
Behringer 1.578 + Vickers 0.235 + Donaldson 0.187 = **2.000** exactly.

| Folio | Behringer share | Also on the page |
|---|---|---|
| 678 | 0.578 | Vickers 0.235 (top), Donaldson 0.187 (middle) |
| 679 | 1.000 | — |

Notes:

1. **Two new suppliers, neither in the filename.** Folio 678 is a three-supplier
   page: "VICKERS by Danfoss" (raster, top), "Donaldson FILTRATION SOLUTIONS"
   (vector, middle), Behringer (vector, bottom).
2. **Vickers bills to Danfoss on the TTP precedent.** Its logo lockup reads
   "VICKERS **by Danfoss**", the same kind of evidence as "AN API HEAT TRANSFER
   COMPANY" on the TTP mark — confirmed from page art, not inferred.

### 2026-08-06 — Brand Hydraulics Co.

**Source:** `Brand_Hydraulics.pdf`, **7 pages** (the upload banner said 12 — the
PDF's own count governs), printed folios **644, 648, 649, 650, 651, 652, 653**.
**Engine:** A (PyMuPDF 1.28.0). Self-test passed; geometry re-derived.

**Result: Brand Hydraulics Co. = 2.233 pages.** 22 regions, **0 invariant flags**.
Brand 2.233 + Cross 1.779 + Parker 1.730 + GoldSpec 0.806 + house 0.452 =
**7.000** exactly. The most crowded extract measured so far: four billing entities
across seven pages, and **not one page belongs to a single supplier**.

| Folio | Brand share | Others on the page |
|---|---|---|
| 644 | 0.342 | Cross 0.658 |
| 648 | 0.194 | GoldSpec 0.806 |
| 649 | 0.373 | Parker 0.512, house 0.115 |
| 650 | 0.299 | Parker 0.513, Cross 0.188 |
| 651 | 0.396 | Cross 0.126, Parker 0.479 |
| 652 | 0.303 | Cross 0.474, house 0.224 |
| 653 | 0.328 | Cross 0.333, Parker 0.225, house 0.113 |

Notes:

1. **The black-logo trap — the most important finding in this batch.** Parker's
   mark on these pages is a **black filled rect 65.7 × 25.2 pt** with reversed
   white type. Every fill-cluster recipe in this repo had been skipping pure black,
   because black is also the body-text and DROP-SHIP-icon colour. That skip hid
   **all seven** Parker marks, and their sections then looked logo-less: the top of
   folio 650, both columns of 649's lower tier, the bottom of 651, and 653's right
   column — 1.730 pages that would have been mis-billed or flagged. **Filter black
   by logo-like dimensions; never exclude the colour.** Recorded in the registry
   and in this run's `regions.json` as `parker_warning`.
2. **"Colorflow" is Parker's, not Brand's.** The heading chain from folio 649
   ("Colorflow Needle Valve") to 650 ("Colorflow Flow Control") sits under Parker
   marks on both pages. Had the black marks stayed hidden, the continuation rule
   plus the extract name would have pointed at Brand Hydraulics — a plausible,
   confident, wrong answer. Product-family names are not ownership evidence.
3. **Identical heading, different supplier, same page.** Folio 652 carries
   "In-Line Monoblock Valve" twice — once under two Cross logos (top tier, both
   columns) and once under the Brand logo (below the rule at y=377.54).
   Disambiguated by position, confirmed visually.
4. **First single-column house box.** Folio 653's "Conveniently Located Wherever
   You Are" box occupies only the right column (`[305.7,588.9,562.0,737.3]`), so it
   closes Parker's column while Cross runs on to the footer on the left. Earlier
   house boxes were all full-width.
5. **Columns break at different heights on folio 650** — left at y=305.66, right at
   y=271.09 — so Parker needs two regions on that page rather than one.
6. **A keyword scan would invent a supplier.** Folio 644's Cross heading reads
   "Aluminum Gear Pump (Rexroth Interchangeable)". Rexroth owns no space anywhere
   in the extract.
7. **GoldSpec owns folio 648's whole upper band** (0.806, four marks) with no
   parent lockup. Reported as its own entity plus a pending family with Brand
   Hydraulics; combined would be 3.039.

**Open questions for the customer (this batch):**

- **Does Lake Monitors roll up to Badger Meter?** (4.613 vs 4.816 combined.)
- **Does GoldSpec roll up to Brand Hydraulics Co.?** (2.233 vs 3.039 combined.)
- **Is "Cross" the full billing entity name?** The logo shows only "CROSS"; no
  legal name appears on the page. It holds 1.779 pages and needs a supplier-master
  match before invoicing.
- **Are folios 645–647 meant to be in the Brand Hydraulics extract?** They are
  absent, so the extract is non-contiguous.
- **Same area-vs-slot question as every prior run** — several of these pages are
  lopsided two-column splits where the two conventions diverge noticeably.

**Match rate vs. human answer key:** not applicable — none supplied.

### 2026-08-07 — Brennan, Continental, Cross, Danfoss (69 pages, regions derived)

Five extracts, 69 pages — too many to hand-write region specs for, so this batch
introduced **`scripts/derive_regions.py`**, which encodes the rules the earlier
hand-written specs follow and emits a spec to be *verified* rather than typed.
Engine A still does all measuring; the deriver only writes the input.

**Results — all four runs 0 invariant flags, 0 unresolved cells, every page tiles
to exactly 1.000:**

| Run | Folios | Pages | Subject total | Others on those pages |
|---|---|---|---|---|
| Continental | 492–518, 598–603, 701–706, 714–716, 722–725, 733–739 | 47 | **38.764** | Dixon 4.070, Martin 1.797, Brennan 0.763, house 1.606 |
| Danfoss | 641–643, 645, 656–659, 678 | 9 | **7.230** | Behringer 0.578, Northpointe 0.291, Donaldson 0.187, house 0.714 |
| Brennan Industries | 688–692, 739, 740 | 7 | **5.011** | Danfoss 0.828, Hi-Tech Duravent 0.714, Continental 0.237, house 0.210 |
| Cross | 644, 650–653, 663 | 6 | **2.779** | Brand Hydraulics 1.666, Parker 1.217, house 0.337 |

**How the deriver was validated.** Five of the six pages in the Cross extract are
byte-identical to pages of `Brand_Hydraulics.pdf`, which had already been measured
**by hand**. The deriver reproduced those hand-built rectangles and shares
**exactly** — Brand Hydraulics 1.666, Parker 1.217, house 0.337, region for region
— with Cross differing only by the 1.000 of new folio 663. Independent-path
agreement on 5 pages and 4 entities is the evidence that the tool encodes the same
rules a human was applying, not a different approximation of them.

**Four pages are measured in two runs each, and all four agree to the digit:**

| Folio | Runs | Agreement |
|---|---|---|
| 644, 650, 651, 652, 653 | cross (derived) ↔ brand_hydraulics (hand) | identical, region for region |
| 678 | danfoss (derived) ↔ behringer (hand) | identical (Vickers 0.234663, Donaldson 0.186978, Behringer 0.578359) |
| 739 | brennan ↔ continental (both derived) | identical (Continental 0.237399, Brennan 0.384146 + 0.378) |

**Three bugs the validation caught** — each would have produced confident, wrong
numbers, and each is now a comment in the deriver explaining why the guard exists:

1. **The masthead ate the logos.** Omitting the header-band filter let the
   full-width masthead banner (ending ~9 pt above the first logo) join the
   colour-blind logo cluster, blowing past the max logo width so the mark
   vanished. Every page's *top tier* then read as logo-less. Caught because the
   Cross validation showed 2.331 pages "UNRESOLVED" that the hand spec had
   attributed cleanly.
2. **Table borders read as section rules.** Folio 651 has ten short rules at
   x 416–562 inside a column starting at x 305 — table row borders. Treated as
   section boundaries they shattered the column into slivers, each of which then
   *inherited* a brand and looked authoritative. Fixed by requiring a section rule
   to start at its column's own text margin and span >60% of the column.
3. **A logo cluster straddled the gutter.** On folio 725 the right column's Dixon
   mark merged with art ending just left of the gutter, turning its `63x36`
   signature into `118x36` — unrecognised, so the section read as logo-less and
   was flagged ambiguous. Caught by *looking at the overlay*, which plainly showed
   the Dixon logo the geometry pass had missed. Gutters are now hard cluster
   barriers, and Dixon gained the 0.334 that had been flagged.

Notes:

4. **Continental uses explicit continuation markers.** 33 of its 47 pages carry
   "Continued from previous page." and/or "Continued on next page.", and 8 pages
   are logo-less continuations. Those bill to the originating supplier by the
   catalog's own chain — the first extract in this repo where the marker
   convention (rather than an inference) does the work. Folio 599 is a whole page
   of Air Springs tables with no logo, chained to a Continental logo on folio 598.
5. **Reading-order carry, with a competing-logo veto.** A logo-less cell inherits
   from the preceding section in reading order (left column, then previous page)
   **only if** no other brand's logo sits below it in the same column. That veto
   is what flagged folio 725 instead of silently billing Continental for Dixon's
   fog nozzles — and the flag is what sent me to the overlay that found bug 3.
6. **One edition basis for every run.** The deriver initially used each page's raw
   rule position (`y=746.9375`) while the hand specs pin the edition's confirmed
   `746.9`, which made the same page differ in the 5th decimal between two runs.
   All derived specs are now pinned to 45.0/746.9. One hand spec was also refined:
   folio 653's house-box top from a typed 588.9 to the border's exact 588.95.
7. **Danfoss arrived as two extracts** (Vickers + Char-Lynn) with no overlapping
   page, reassembled in folio order and hash-verified, exactly as Badger Meter was.
   All three of its marks name Danfoss on the page — "VICKERS **by Danfoss**",
   "**Danfoss** Char-Lynn®", and the plain red Danfoss mark — so this family is
   confirmed from art, unlike the Badger family which rests on extract naming.
8. **Folio 645 closes an open question.** The Brand Hydraulics run flagged 645–647
   as absent; 645 turns out to be Danfoss/Vickers space, not a gap.
9. **Four more suppliers found inside these extracts, none named in a filename:**
   Dixon (4.070), Martin (1.797), Hi-Tech Duravent (0.714), Northpointe Industries
   (0.291). The streak is now 11 extracts, 11 filenames that understate.

**Verification status — read this before invoicing.** Automated checks cover
everything: 0 flags, 0 unresolved cells, all 69 pages tile to 1.000, and 7 shared
pages agree across independently-built runs. The **visual** check covers a
sample, not all 69 overlays: folios 725, 599, 739 and 663 plus the four
hand-checked Cross-overlap pages were inspected; the remaining ~55 Continental and
Danfoss pages have overlays generated but not individually eyeballed. Given that
bug 3 was found only by looking, a human pass over the Continental overlays is
owed before its 38.764 is billed.

**Match rate vs. human answer key:** still not applicable — none supplied.

### 2026-08-07 — Danfoss REDONE with all four extracts (supersedes the 9-page run)

**Source:** four extracts — `Danfoss.pdf` (10 pp), `Danfoss_Vickers.pdf` (5 pp),
`Danfoss_CharLynn.pdf` (4 pp), `Danfoss_Weatherhead.pdf` (4 pp) = **23 pages
carrying 21 unique folios**: 608, 621, 622, 640–643, 645, 646, 656–660, 678, 684–687,
692, 710.

**Result: Danfoss = 15.649 pages.** 42 regions, **0 invariant flags**, 0 unresolved
cells, all 21 pages tile to 1.000 (billable 19.837 + house 1.163 = 21.000).

Danfoss's total is five marks that each name Danfoss *on the page*:

| Mark | Share | Evidence |
|---|---|---|
| plain red Danfoss | 6.023 | own logo |
| Danfoss Char-Lynn | 3.665 | "**Danfoss** Char-Lynn®" |
| Vickers | 3.169 | "VICKERS **by Danfoss**" |
| Weatherhead | 2.566 | "Weatherhead **by Danfoss**" |
| Synflex Eclipse | 0.225 | "Synflex Eclipse **by Danfoss**" |

Notes:

1. **The earlier 9-page run was a subset, not an error.** Those same nine folios
   (641–643, 645, 656–659, 678) still measure **7.230** in this run — identical to
   what the old run reported. The re-supplied CharLynn and Vickers files are
   byte-identical to the originals.
2. **Two folios were duplicated across the extracts** — 643 (`Danfoss.pdf` and
   `Danfoss_Vickers.pdf`) and 685 (`Danfoss.pdf` and `Danfoss_Weatherhead.pdf`),
   both byte-identical. Each was taken once; without that check Danfoss would have
   been over-counted by roughly 1.4 pages.
3. **Folio 692 is shared with the Brennan extract** and folio 678 with Behringer.
   Both reproduce those runs' shares exactly, region for region.
4. **A clustering bug found by looking at a flagged page.** Folio 608's top section
   was flagged ambiguous. It is **Nycoil** — and the mark had split into a 13×18
   "N" and a 37×20 remainder, both under the minimum logo width, so it vanished.
   Cause: clustering visited elements in y order and merged in a single pass, so
   the pieces that bridge two halves of a mark could arrive *after* both halves had
   become separate clusters, which then never joined. Fixed by merging clusters to
   a fixed point. **Re-derived all four previously-committed runs against the fix:
   all unchanged**, so no committed number was affected — but the bug was live and
   would have hit any multi-part mark whose bridging piece sits lower.
5. **Two more suppliers that do NOT roll up to Danfoss.** **Nycoil** (0.761, folio
   608) and **Canfield Connector** (0.414, folio 646) each carry their own logo with
   no Danfoss lockup, inside Danfoss's own extracts — the Warren Electric / Lake
   Monitors / GoldSpec pattern for the fourth time. Both reported separately with a
   pending-family line; combined with Danfoss they would be 16.824.
6. **Dixon appears again** (1.786) inside the Weatherhead and Danfoss extracts,
   bringing its measured total across runs to 5.856.
7. Every one of the nine "unknown" marks left after the heading-adjacency filter
   turned out to be a product photo (hose with brand print, brass fittings) — the
   filter's precision held up on a fifth extract family.

**Verification:** automated checks complete (0 flags, 0 unresolved, all 21 pages
tile, both shared pages agree with independently-built runs, the 9-folio subset
reproduces 7.230). Visual: folios 608 and 646 inspected plus the two shared pages;
the other 17 have overlays but were not individually eyeballed.

### 2026-08-07 — Des-Case, Deublin, Dixon, Donaldson, DynaQuip (52 pages)

| Run | Folios | Pages | Subject total | Others on those pages |
|---|---|---|---|---|
| Dixon | 621, 622, 681–683, 704–714, 716–722, 725–730, 732, 733, 742 | 32 | **25.818** | Continental 2.930, Danfoss 0.989, DynaQuip 0.658, GoldSpec 0.595, Synflex Eclipse 0.225, Hi-Tech Duravent 0.191, house 0.593 |
| Donaldson | 628–635, 678 | 9 | **5.961** | Des-Case 1.982, Behringer 0.578, Vickers 0.235, house 0.243 |
| DynaQuip Controls | 576, 654, 655, 742–745 | 7 | **4.934** | Parker 1.552, Hi-Tech Duravent 0.191, Legris 0.172, Dixon 0.150 |
| Des-Case Corp. | 631–633 | 3 | **1.982** | Donaldson 1.018 |
| Deublin Co. | 698 | 1 | **0.406** | Reelcraft 0.594 |

All five: 0 invariant flags, 0 unresolved cells, every page tiles to 1.000.

**A DELIVERED NUMBER CHANGED: Continental 38.764 → 38.047.** Folio 603's upper
band (0.718 pages) was reported as Continental. It carries a **Reelcraft** mark
whose left-hand art is an unfilled stroke and an embedded image, so the *filled*
cluster starts 18 pt inside the column margin; the strict column-edge test
discarded the whole logo, the section read as logo-less, and the reading-order rule
carried it to Continental. Registering Reelcraft (found in the Deublin extract) and
relaxing that test surfaced the error. Continental's workbook is rebuilt; Reelcraft
now holds 0.718 there plus 0.594 on folio 698.

**Three deriver fixes, all found by a page that refused to resolve:**

1. **Column-edge test too strict.** DEUBLIN's mark begins at x=40.5 visually, but
   its arrow shaft is an unfilled stroke and its ring is an image, so the filled
   cluster starts at x=58.6 — 18 pt inside the margin — and the logo vanished,
   leaving its whole page unattributed. The test now allows a small positive inset.
   This is also what had hidden Reelcraft on folio 603.
2. **Two gutters 0.25 pt apart.** Donaldson folio 635 prints the upper tier's
   gutter at x=299.25 and the lower tier's at x=299.00. The cell merge (0.5 pt
   tolerance) joined the two tiers' left columns into a rect that overlapped the
   neighbouring column by 0.25 × 219 pt. **The engine's own no-overlap invariant
   caught this** — the first time an invariant, rather than a human looking, found
   a deriver bug. Gutters are now snapped to one value per page.
3. **Applied's own logo heads a product section.** Folio 634's "Filter Cart"
   carries the APPLIED Industrial Technologies mark. Applied owns the catalog, so
   its own branded section is house content, not billable supplier space — the
   deriver now treats any Applied-branded cell as non-billable (0.243 on that page).

Notes:

4. **Overlap density is now the norm, not the exception.** Ten of Dixon's 32 pages
   were already measured (three in the Danfoss run, seven in Continental); all
   three of Des-Case's pages are inside `Donaldson.pdf`; DynaQuip shares folio 742
   with Dixon; Donaldson shares folio 678 with Behringer. Every shared page
   reproduces the other run's rectangles.
5. **Des-Case's own extract is 2/3 Des-Case.** Folio 631's upper band is
   Donaldson's — a supplier's own extract leading with another supplier's section.
6. **Legris held separate from Parker.** DynaQuip folio 576's left column carries a
   *legris* mark with no Parker lockup. Parker owns Legris commercially, but the
   page does not say so, so it goes to the pending-families list like Lake
   Monitors, GoldSpec, Nycoil and Canfield. Its signature is pure black `53x22` —
   generic enough to be worth re-checking for collisions as new extracts arrive;
   verified unique across the corpus measured so far.
7. **A correction to the previous entry's verification claim.** That entry said all
   seven shared folios agreed "region for region". The comparison excluded the
   subject brand's own rows, so Cross's rows on folios 644–653 were never compared.
   Re-checked with nothing excluded: every share is identical, but folio 652 differs
   in *granularity* — the hand spec records Cross's top tier as one full-width band
   (0.473771), the deriver as two column cells (0.238653 + 0.235118 = 0.473771),
   because it merges cells vertically within a column but not horizontally across a
   gutter. Same number, different region count. No other folio differs in any way.

**New brands:** Des-Case, Deublin, Reelcraft, DynaQuip, Legris, plus a second
GoldSpec size variant. Eleven extract families in, filenames have understated the
supplier count every single time.

### 2026-08-07 — Essendant janitorial extracts (Dart, Kimberly-Clark, Krystal, P&G, Clorox)

| Run | Folios | Pages | Subject | Others on those pages |
|---|---|---|---|---|
| Kimberly-Clark | 49, 182, 183 | 3 | **1.438** | Boardwalk 0.590, Master Lock 0.504, PIP 0.192, Rust-Oleum 0.175 |
| P&G Professional | 174, 175, 178, 185 | 4 | **0.571** | 14 other brands |
| Clorox Professional | 170, 171, 172 | 3 | **0.462** | fantastik 0.647, Reckitt 0.658, Windex 0.248, Loctite 0.224 … |
| Dart | 185 | 1 | **0.150** | Osborn 0.250, Rubbermaid 0.247, Ziploc 0.227, P&G 0.126 |
| Krystal | 175 | 1 | **0.148** | P&G 0.261, Roto-Rooter 0.197, Drano 0.153, Concrobium 0.151 |

12 supplied pages, 10 unique folios; two pages duplicate within the batch (folio
175 in Krystal and P&G, 185 in Dart and P&G). All five runs: 0 flags, 0 unresolved
cells, every page tiles to 1.000.

**These pages are a different animal.** An industrial page carries one to four
suppliers; these janitorial pages carry up to five *manufacturers* each, in small
sections — 28 distinct brands across 12 pages: Windex, Ziploc, Drano, fantastik,
OFF!, Raid, Scrubbing Bubbles (SC Johnson), Scott, WypAll, Kleenex, KleenGuard
(Kimberly-Clark), Pine-Sol/Clorox, Lysol/Reckitt, Master Lock, Rubbermaid, Boardwalk,
Rust-Oleum, PIP, Simple Green, Mean Green, Concrobium, Roto-Rooter, Permatex, Krud
Kutter, Sprayon, Pure Bright, CRC, Loctite — plus Osborn, already known.

**Essendant is a distributor, and its name is on all five filenames but on none of
the pages.** So the billing entity is genuinely open: each run's subject is the
brand the filename names, and a pending family records the alternative (all five
roll up to Essendant = **2.769**). Not merged, per the never-silently-merge rule.

**The lesson of this batch: register signatures from the deriver, not from a
scanner.** Cluster boundaries depend on the exact merge rules, so a separately
written scanning script produces differently-sized clusters and therefore different
signatures. Registering those means the deriver never matches them, and the section
reads as logo-less. It cost a mis-registered Des-Case mark last batch and, here,
the **P&G Professional and Rubbermaid** marks on folio 185. `derive_regions.py` now
has a `dump-marks` mode that prints exactly the signatures it will match, and that
is the only correct source for registrations.

**A new guardrail, and four numbers it corrected.** An unidentified logo-shaped mark
sitting where a section's logo sits now **blocks** attribution for that cell instead
of letting a recognised neighbour absorb the space. It was built after folio 171's
left column: Windex heads the upper section, its mark was rejected by two marginal
filters (it bleeds 5.5 pt left of the text margin, and is 50.6 pt tall against a
50 pt cap), and its section was silently billed to fantastik below. Widening those
filters and adding the guardrail surfaced five more marks — **Precision Brand** (a
new supplier), a wider **Des-Case** variant, a second **Applied** house variant,
Windex and Scrubbing Bubbles — and moved four delivered figures:

| Run | Was | Now | Why |
|---|---|---|---|
| Continental | 38.047 | **37.838** | Precision Brand owns a section on folio 704 |
| Dixon | 25.818 | **25.957** | a reviewed product photo no longer splits a Dixon section |
| Donaldson | 5.961 | **5.610** | folio 631's lower band is Des-Case's (wider mark variant) |
| P&G Professional | 0.762 | **0.571** | Windex and Scrubbing Bubbles now hold their own sections |

Everything else is unchanged, and every shared folio still agrees across runs (19
comparisons, 0 mismatches).

### 2026-08-07 — Essendant janitorial, second batch (Lysol/Reckitt, Rubbermaid, Simple Green, WypAll)

Four more `Essendant_*` extracts, 8 pages carrying **7 unique folios** — 170, 171,
172, 174, 183, 185, 186. Only **folio 186 is new**; the other six were all measured
in the first Essendant batch. That makes this batch mostly a re-verification of that
batch, and it passes: **every one of the 7 shared folios reproduces the earlier runs'
rectangles exactly**, region for region, and **not one new logo signature was
needed** — all 24 marks the deriver found were already registered.

| Extract | Subject as billed | Folios | Subject's space |
|---|---|---|---|
| `Essendant_Reckitt_Benckiser_LYSOL.pdf` | Reckitt Benckiser | 170, 171, 172, 174 | **0.784** |
| `Essendant_Rubbermaid.pdf` | Rubbermaid Commercial | 185, 186 | **0.423** |
| `Essendant_Simple_Green.pdf` | Simple Green | 174 | **0.212** |
| `Essendant_WypAll.pdf` | Kimberly-Clark (WypAll 0.652 + Scott 0.245) | 183 | **0.896** |

All four: 0 invariant flags, 0 unresolved cells, every page tiles to 1.000. Overlays
were checked visually on **all 8 pages**, not sampled.

**LYSOL is not a brand mark here.** The extract is named for Lysol, but no Lysol logo
heads any section — each one is headed by the **Reckitt Benckiser corporate mark**
(66×29). Lysol is the product line; the space is Reckitt Benckiser's. The registry
row now says so, because a reviewer reading only the filename would expect a Lysol
line item.

**The WypAll extract does not add to Kimberly-Clark.** Folio 183 is page 3 of
`Essendant_KimberlyClark.pdf`, and its 0.896 is already inside that run's **1.438**.
The `Essendant_WypAll.pdf` sheet is scoped to the entity and stamped with an explicit
DO-NOT-ADD warning, and its filename carries the folio (`Kimberly-Clark_folio183_…`)
so it cannot be mistaken for the entity-wide sheet. WypAll's own brand figure,
**0.652 over one folio**, is on its sub-brand sheet.

**Folio 186's split Boardwalk.** Boardwalk holds folio 186's full-width top tier
(0.420) *and* a column cell below it (0.179). These stay two regions: the same-brand
merge rule joins vertically adjacent cells *within one column*, and a full-width tier
is not in a column. Boardwalk's folio-186 total is the sum, **0.599** — correct, but
worth stating because a reader counting rows sees two Boardwalks on one page.

#### The reproducibility failure this batch exposed

The container was recycled between batches. Source PDFs are gitignored by design and
the signature table was never committed under the name the README documented, so the
checkout came back with **21 runs' provenance and no way to re-measure any of them**.
Recovering it surfaced three real gaps, all now closed in committed code:

1. **The band pin lived nowhere.** Every derived run recorded footer 746.9, but
   `derive_regions.py` returns the raw rule position 746.9375; the difference was
   being corrected by a hand step that existed only in a shell session. A MuPDF
   upgrade (1.28 → 1.29) then started reporting that zero-height rule where it
   previously had not, and **all 14 derived runs silently re-cut their bottom tier**
   by 0.04 pt. `bands()` now snaps a detected boundary to the edition's calibrated
   value when it lands within 0.5 pt, and reports anything further off instead of
   overriding it. Billing geometry must not move when a dependency moves.
2. **Re-deriving a run destroyed its provenance.** The deriver rewrote `meta` from
   scratch, discarding `supplier`, `printed_folios`, `basis` and `assembled_from` —
   the human-written record of what a run is and why its boundaries sit where they
   do, none of it recoverable from the PDF. It now preserves those keys, and their
   order, so re-deriving an unchanged run leaves the file byte-for-byte identical.
3. **Reassembled runs could not be rebuilt.** `badger_meter` and `danfoss` are
   measured over assembled PDFs whose manifests were committed but whose pages were
   not. `scripts/assemble_run.py` now rebuilds either one from its own manifest and
   verifies every page against its source extract by content hash *and* printed
   folio, refusing to write a run it cannot verify.

With those in place, **all 14 derived runs re-derive byte-identically** from the
committed signature table, which is the check that says the recovery was faithful and
that no delivered figure changed. The signature table's committed copy,
`references/logo-signatures.json`, is now the table the commands actually take.

### 2026-08-07 — Essendant Boardwalk (a run that adds no pages, and why it still counts)

`Essendant_Boardwalk.pdf`, 3 pages, folios **182, 183, 186**. Not one of them is new:
182 and 183 were measured in the `essendant_kimberlyclark` run, 186 in
`essendant_rubbermaid`. **Boardwalk: 1.189 pages**, 0 flags, 0 unresolved cells,
every page tiling to 1.000, and all three folios reproduce the earlier runs'
rectangles exactly, region for region.

The value here is not coverage, it is **confirmation of an inferred figure**.
Boardwalk's 1.189 was previously known only as space found incidentally inside other
suppliers' extracts — nobody had sent a file with Boardwalk's name on it. Measuring
the supplier's own extract reproduces the number to the digit. That is the strongest
check this repo can run on an incidental figure: the geometry was never in doubt, but
the *attribution* rested on logo detection alone, and a supplier-named extract is
independent evidence that the marks were read correctly.

Per-page: 0.487 on folio 182, 0.104 on 183, 0.599 on 186. Each is a **sum of separate
regions**, because Boardwalk holds a full-width tier and a column cell on 186, and a
four-block merged column plus a lower cell on 182. The same-brand merge rule joins
vertically adjacent cells only *within one column*, so a full-width tier is never
merged into a half-width cell below it. Worth restating because a reader counting rows
sees two or three Boardwalk lines on a single page and may read them as duplicates.

No new logo signatures were needed — every mark was already registered. Across the
repo there are now **32 shared folios and still exactly one disagreement** (folio 652,
granularity only, per-supplier areas identical).

### Pending

No requested extract is outstanding. **25 runs now cover 146 unique printed folios.**

**Suppliers holding billable space with no run of their own.** These figures are
folio-deduplicated across every run and are complete only for the folios measured so
far — each is a floor, not a catalog-wide total, because a supplier's other pages may
sit in folios nobody has extracted yet.

| Supplier | Measured so far | Folios |
|---|---|---|
| Parker Hannifin | 3.635 | 8 folios, 576–745 |
| Martin | 1.797 | 493, 506, 507 |
| GoldSpec | 1.401 | 648, 707 |
| Reelcraft | 1.311 | 698, 701 |
| Boardwalk | 1.189 | 182, 183, 186 |
| Hi-Tech Duravent | 0.905 | 740, 742 |
| fantastik | 0.813 | 170, 171, 172, 174 |
| Nycoil | 0.761 | 608 |
| Osborn | 0.704 | 184, 185 |
| Master Lock | 0.504 | 49 |
| Warren Electric | 0.431 | 670 |
| Canfield Connector | 0.414 | 646 |

Below 0.35 each, same basis: Raid 0.346, Northpointe Industries 0.291, Permatex 0.270,
Concrobium 0.263, Windex 0.236, Ziploc 0.227, Loctite 0.224, Precision Brand 0.209,
Lake Monitors 0.203, Roto-Rooter 0.197, PIP 0.192, Scrubbing Bubbles 0.191, Pure
Bright 0.189, CRC 0.177, Rust-Oleum 0.175, Legris 0.172, OFF! 0.158, Drano 0.153,
Sprayon 0.147, Krud Kutter 0.112, Mean Green 0.104.

**Open for a customer ruling, not for measurement.** These do not block any figure
above; they change how figures are combined on an invoice.

- **The area-vs-slot convention** — every number in this repo is measured area. If
  co-op billing is by advertising slot rather than area, all of them are restated.
  This governs the whole repo, not one run.
- **Roll-up families**: Weksler/Ashcroft; Warren Electric/API; Lake Monitors/Badger
  Meter; GoldSpec/Brand Hydraulics; Nycoil + Canfield Connector/Danfoss;
  Legris/Parker Hannifin; the SC Johnson brands (Windex, Ziploc, Drano, fantastik,
  OFF!, Raid, Scrubbing Bubbles); and **Essendant** — whether the nine `Essendant_*`
  extracts bill to the distributor or to each brand.
- **Kimberly-Clark's roll-up rests on extract naming**, not page art: no KC lockup
  appears on the WypAll, Scott, Kleenex or KleenGuard marks.
- **"Cross"** has no legal entity name printed on any page it appears on.
- **Folios 645–647** — whether they belong to Brand Hydraulics.
