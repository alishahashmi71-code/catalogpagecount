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

### Pending

API Heat Transfer, Badger Meter, Anchor Wiping Cloth Co. — not yet run.
