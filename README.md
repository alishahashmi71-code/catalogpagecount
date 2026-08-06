# Catalog page counts — supplier space billing

Measures how much printed-page space each supplier occupies in a catalog PDF
using **exact PDF coordinate geometry** — never OCR, never keyword matching —
and produces a supplier space billing workbook.

## Layout

```
scripts/
  catalog_page_counts.py        Engine A (PyMuPDF): measure + selftest + audit overlays
  catalog_billing_workbook.py   measurement CSV -> 3-sheet .xlsx billing workbook
  mini_xlsx.py                  stdlib-only .xlsx writer (no openpyxl dependency)
references/
  supplier-registry.md          brand-as-logo'd -> billing entity, + edition geometry
  calibration-history.md        catalogs run so far and what each one taught us
work/                           a completed run (see below)
```

## Usage

```bash
pip install pymupdf

# 1. Verify the engine hasn't drifted, and confirm this edition's geometry
python3 scripts/catalog_page_counts.py selftest <catalog.pdf>

# 2. Measure -> CSV + supplier rollup + audit overlay PNGs
python3 scripts/catalog_page_counts.py measure <catalog.pdf> <regions.json> <out.csv> [overlay_dir]

# 3. Build the billing workbook (folio map for non-contiguous supplier extracts)
python3 scripts/catalog_billing_workbook.py <out.csv> <folio_map.json> <billing.xlsx> [ad_pages] [note]
```

`regions.json`:

```json
{ "meta":    { "header_h": 45.0, "footer_y": 746.9 },
  "regions": [ {"page": 1, "supplier": "Acme", "rect": [0, 45.0, 603, 427.7],
                "billable": true, "section": "...", "note": "..."} ] }
```

Page numbers are 1-based; coordinates are PDF points, origin top-left. Region
areas are clipped to the content band, so full-bleed rects tile a page exactly
without leaking into the header or footer.

### Invariants the engine enforces

Regions on a page may not overlap; may not extend into the header/footer bands;
and any page leaving more than 15% of its content area unattributed is flagged.
**A run that produces flags is not a finished run.**

## Method

1. Derive this edition's header band, footer band and column gutter from the
   page's own art — never reuse a prior job's geometry.
2. Find supplier logos. **They are usually vector, not raster**: cluster
   `get_drawings()` paths by fill colour as well as reading `get_image_info()`.
   A page can return zero images and still carry three supplier logos.
3. Take section boundaries from the layout's own full-width separator rules.
4. Write regions full-bleed to the page edges so margin whitespace is
   attributed rather than piling up as unattributed area.
5. Measure, then **visually check every overlay on a multi-supplier page**
   before anyone sees a number.

## Guardrails

- Billing output is always a **draft for finance review** — every sheet carries
  the stamp, and there is no switch to remove it.
- Ambiguous attribution goes to a human, flagged, never guessed.
- Every delivered figure has an audit overlay behind it.
- Geometry or nothing: a keyword estimate of supplier space is never an
  acceptable substitute, even when the tooling is hard to install.
- Catalog content stays with its owner — PDFs and rendered pages are not
  committed to this repo.

## Completed run

`work/` holds a full run against 5 Applied Industrial Technologies supplier
extracts (12 unique printed folios): the regions spec, folio map, measurement
CSV, billing workbook and 12 audit overlays. 0 invariant flags; billable 11.694
+ house 0.306 = 12.000 exactly. See `references/calibration-history.md` for the
findings and the open questions that still need a customer ruling.

## Known gap

Engine B (`catalog_page_counts_poppler.py`, the dependency-free poppler/
`xpdfimport` fallback for environments where `pip install pymupdf` is blocked)
is referenced by the method but is not present in this repo. Engine A installed
cleanly here, so it was not needed for this run.
