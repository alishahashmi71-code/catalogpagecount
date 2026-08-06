# Calibration history

Catalogs this method has been run against, and what each run taught us.

---

## 2026-08-06 — Applied Industrial Technologies master catalog, 5 supplier extracts

**Input:** `Ashcroft_Weksler.pdf` (3 pp), `Ashcroft.pdf` (4 pp),
`Badger_Meter_Blancett.pdf` (1 p), `Anchor_Wiping_Cloth_Co.pdf` (1 p),
`API_Heat_Transfer_Thermal_Transfer_Products.pdf` (4 pp) — 13 PDF pages,
**12 unique printed folios** (184, 665, 670, 671, 673, 674, 755–760).

**Engine:** A (PyMuPDF 1.28.0). Installed from PyPI; `poppler-utils` absent but
not needed — PyMuPDF renders its own overlay PNGs.

**Result:** 20 regions, **0 invariant flags**. Billable 11.694 + house 0.306 =
**12.000** exactly, i.e. the regions tile the 12 content bands with nothing
unattributed. No answer key was available, so this is an uncalibrated first run:
the numbers are geometrically exact but the *conventions* below still need a
human ruling.

### Rules and gotchas discovered

1. **Extract filenames understate the supplier count.** Every one of the three
   multi-page extracts contained a supplier not named in its filename:
   - `Badger_Meter_Blancett.pdf` → also **Lake Monitors** (0.204 of folio 665)
   - `Anchor_Wiping_Cloth_Co.pdf` → also **Osborn** (0.455 of folio 184)
   - `API_Heat_Transfer_...pdf` → also **Warren Electric** (0.431 of folio 670)
     and **Parker** (0.354 of folio 674)
   Never seed attribution from the filename.

2. **A page appeared in two extracts.** Folio 759 is present in both
   `Ashcroft.pdf` (p3) and `Ashcroft_Weksler.pdf` (p3), byte-identical by
   text+drawing hash. Measured **once**. Always hash-dedupe overlapping extracts
   before summing, or the shared page is billed twice.

3. **Logos are vector, not raster.** `get_image_info()` returned only product
   photos. The TTP, Parker, Weksler, Ashcroft, Osborn and Blancett marks were
   all found via `get_drawings()` fill-colour clustering. The Parker logo in
   particular is a black fill at `[40.5,506.4,106.2,531.6]` — the raster at
   `[40.5,462.7,152.8,485.1]` on the same page is a *product photo* for the
   section above it, and trusting it would have moved the Parker boundary ~44 pt
   too high.

4. **Section headings carry no brand token.** "Bladder Accumulator", "Pressure
   Snubber", "Flow Rate Transmitter" — nothing in the text layer identifies the
   owner. Only the logo above the block does. A keyword search would have
   attributed all of folio 674 to API Heat Transfer.

5. **The layout's own separator rules are reliable boundaries.** Full-width
   stroked rules (w > 250 pt, h < 2 pt) matched every visually-confirmed section
   break across all 12 pages. No geometric-midpoint fallback was needed.

6. **Full-bleed regions are what make the page sum to exactly 1.000.** Tiling
   `x 0 → 603` (and `0 → 299.3 / 299.3 → 603` on the one two-column page)
   attributes the side margins instead of accumulating them as unattributed area.

7. **Page-edge thumb tabs** (section-navigation bleed art, ~0.7% of the content
   band) fall inside whichever supplier band they sit in. Treated as incidental
   page furniture, same as margin whitespace. Disclosed, not carved out.

### Open questions handed to the customer

- Does **Weksler** roll up to Ashcroft? Combined = 6.000 vs. 3.764 / 2.236 split.
- Does **Warren Electric** roll up to API Heat Transfer? Combined = 3.523.
- Is **Lake Monitors** invoiced under Badger Meter? (Assumed yes.)
- **Area vs. slot convention:** this run measures exact area. A slot convention
  (folio 665's four sections = 0.25 each) would give materially different
  numbers on the lopsided pages — 665 and 759 especially.
- Are house promo boxes excluded from the page-count denominator, or does the
  supplier above them absorb that space?

**Match rate vs. human answer key:** not applicable — no answer key supplied.
Re-run this catalog against one before the numbers are used to invoice.
