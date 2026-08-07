# Catalog page counts — supplier space billing

Measures how much printed-page space each supplier occupies in a catalog PDF
using **exact PDF coordinate geometry** — never OCR, never keyword matching —
and produces a supplier space billing workbook.

## Layout

```
scripts/
  catalog_page_counts.py        Engine A (PyMuPDF): measure + selftest + audit overlays
  derive_regions.py             derive a regions spec from page geometry (multi-page runs)
  catalog_billing_workbook.py   measurement CSV -> 3-sheet .xlsx billing workbook
  subbrand_workbooks.py         one workbook per sub-brand, for every run
  per_file_workbooks.py         one workbook per source PDF
  mini_xlsx.py                  stdlib-only .xlsx writer (no openpyxl dependency)
references/
  supplier-registry.md          brand-as-logo'd -> billing entity, + edition geometry
  calibration-history.md        catalogs run so far and what each one taught us
suppliers/<name>/               one self-contained run per supplier (see below)
  regions.json                  the region spec, with the evidence for each boundary
  folio_map.json                PDF page -> printed page number
  measurements.csv              raw geometry behind every number
  <Name>_page_counts_DRAFT.xlsx the billing workbook (billing ENTITY scope)
  subbrands/<Brand>_...xlsx     one workbook per sub-brand (brand-as-logo'd scope)
  overlays/                     audit overlay PNGs (gitignored - catalog content)
per_file/<pdf stem>/            one workbook per SOURCE PDF (see below)
```

Three scopes, same measured geometry, different grouping:

| Scope | Answers | Where |
|---|---|---|
| **Entity** | what to invoice this supplier | `suppliers/<run>/<Name>_page_counts_DRAFT.xlsx` |
| **Sub-brand** | how one brand of a family performed | `suppliers/<run>/subbrands/<Brand>_...xlsx` |
| **Per source file** | what is in the extract someone sent | `per_file/<pdf stem>/<stem>_...xlsx` |

Runs are **one supplier at a time**: each supplier's extract is measured on its
own, from its own PDF, with geometry re-derived from that file. Nothing is
shared between runs except the engine and the registry, so a supplier's numbers
can be rebuilt or corrected without touching anyone else's.

## Usage

```bash
pip install pymupdf

# 1. Verify the engine hasn't drifted, and confirm this edition's geometry
python3 scripts/catalog_page_counts.py selftest <catalog.pdf>

# 2a. For a multi-page run, derive the region spec from the page geometry first
#     (brands.json maps each logo signature to a brand; see derive_regions.py)
python3 scripts/derive_regions.py <catalog.pdf> <brands.json> <regions.json>

# 2. Measure -> CSV + supplier rollup + audit overlay PNGs
python3 scripts/catalog_page_counts.py measure <catalog.pdf> <regions.json> <out.csv> [overlay_dir]

# 3. Build the billing workbook (folio map for non-contiguous supplier extracts)
python3 scripts/catalog_billing_workbook.py <out.csv> <folio_map.json> <billing.xlsx> \
        [ad_pages] [note] [subject] [brand]

# 4. Sub-brand sheets: one workbook per brand-as-logo'd, for every run
python3 scripts/subbrand_workbooks.py

# 5. Per-file sheets: one workbook per source PDF (pass the dir holding the PDFs)
python3 scripts/per_file_workbooks.py <dir with the source PDFs>
```

A per-file sheet covers exactly the pages of the PDF it names, re-measured against
that file. For a single-file run it is the run itself; for a reassembled run
(Badger Meter's three extracts, Danfoss's four) the regions are split back out per
file **by page content hash**, not by which file the merged run happened to take
each folio from — otherwise `Danfoss.pdf`'s own sheet would be missing the two
folios that the merged run sourced from its siblings.

**Per-file sheets must not be summed either** where two files carry the same page:
`Danfoss.pdf` shares folio 643 with `Danfoss_Vickers.pdf` and 685 with
`Danfoss_Weatherhead.pdf`, so the four Danfoss per-file sheets sum to 17.358 for an
entity total of 15.649 — the 1.709 difference is exactly those two folios. The
script prints that comparison for every multi-file entity.

Passing `brand` scopes a sheet to one brand **as logo'd** instead of to its billing
entity — grouping by brand and keeping only the pages that brand appears on. The
entity workbook is what an invoice needs; a sub-brand sheet is what a co-op
negotiation or a brand manager's review needs. Same measured geometry either way,
only the grouping differs.

**Never add sub-brand sheets together.** Runs overlap by design (folio 678 is in
both the Behringer and Danfoss runs; folios 644–653 in both Brand Hydraulics and
Cross), so a brand appearing in two runs has its shared folios in both sheets.
`subbrand_workbooks.py` prints the folio-deduplicated cross-run figure, and each
sheet's stamp names the other runs it must not be added to. Summing the sheets
naively inflates Parker from 2.084 to 3.301 and Brennan from 5.011 to 5.945.

Always pass `subject` on a per-supplier run. A shared page forces you to measure
other suppliers too (otherwise the page won't tile), so without a subject the
all-supplier total sits at the bottom of the sheet looking like the supplier's
bill. Naming the subject puts its number in the headline and files everyone else
under "other suppliers on these pages".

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
   before anyone sees a number. On a run too large to eyeball page by page, derive
   the spec with `derive_regions.py`, lean on the automated checks (0 flags, every
   page tiling to 1.000, shared pages agreeing across runs), and say plainly in the
   delivery which pages were seen and which were not. The gutter-straddling logo
   bug on folio 725 was found *only* by looking at an overlay.

## Guardrails

- Billing output is always a **draft for finance review** — every sheet carries
  the stamp, and there is no switch to remove it.
- Ambiguous attribution goes to a human, flagged, never guessed.
- Every delivered figure has an audit overlay behind it.
- Geometry or nothing: a keyword estimate of supplier space is never an
  acceptable substitute, even when the tooling is hard to install.
- Catalog content stays with its owner — PDFs and rendered pages are not
  committed to this repo.

## Run status — Applied Industrial Technologies catalog

| Supplier | Source extract | Folios | Result |
|---|---|---|---|
| Ashcroft | `Ashcroft.pdf` | 757–760 | **3.764** pages, 0 flags — done, re-verified |
| Weksler | `Ashcroft_Weksler.pdf` | 755, 756, 759 | **2.236** pages, 0 flags — done, re-verified |
| API Heat Transfer | `API_Heat_Transfer_...pdf` | 670, 671, 673, 674 | **3.092** pages, 0 flags — done |
| Badger Meter | `Badger_Meter_Blancett.pdf` + `_FloTech.pdf` + `_Hedland.pdf` (reassembled) | 665–669 | **4.613** pages, 0 flags — done |
| Behringer Corp. | `Behringer_Corp.pdf` | 678, 679 | **1.578** pages, 0 flags — done |
| Brand Hydraulics Co. | `Brand_Hydraulics.pdf` | 644, 648–653 | **2.233** pages, 0 flags — done |
| Anchor Wiping Cloth Co. | `Anchor_Wiping_Cloth_Co.pdf` | 184 | **0.545** pages, 0 flags — done |
| Osborn | *(shares folio 184)* | 184 | 0.455 measured there; no run of its own yet |
| Warren Electric | *(shares folio 670)* | 670 | 0.431 measured there; roll-up to API unresolved |
| Parker Hannifin | *(shares 674 + 649–653)* | 674, 649, 650, 651, 653 | 2.084 measured so far; no run of its own yet |
| GoldSpec | *(shares folio 648)* | 648 | 0.806 measured there; roll-up to Brand unresolved |
| Lake Monitors | *(shares folio 665)* | 665 | 0.203 measured there; roll-up to Badger unresolved |
| Continental | `Continental.pdf` | 492–518, 598–603, 701–706, 714–716, 722–725, 733–739 | **37.838** pages, 0 flags — done (regions derived; corrected twice — 38.764 → 38.047 for folio 603's Reelcraft band, → 37.838 for folio 704's Precision Brand section) |
| Danfoss | `Danfoss.pdf` + `_Vickers.pdf` + `_CharLynn.pdf` + `_Weatherhead.pdf` (reassembled) | 608, 621, 622, 640–643, 645, 646, 656–660, 678, 684–687, 692, 710 | **15.649** pages, 0 flags — done (regions derived; supersedes an earlier 9-page run that measured 7.230 over a subset) |
| Brennan Industries | `Brennan_Industries.pdf` | 688–692, 739, 740 | **5.011** pages, 0 flags — done (regions derived) |
| Cross | `Cross_Manufacturing_Inc.pdf` | 644, 650–653, 663 | **2.779** pages, 0 flags — done (regions derived) |
| Martin | *(shares 493, 501)* | 493, 501 | 1.797 measured there; no run of its own yet |
| Hi-Tech Duravent | *(shares folio 740)* | 740 | 0.714 measured there; no run of its own yet |
| Northpointe Industries | *(shares folio 643)* | 643 | 0.291 measured there; no run of its own yet |
| Nycoil | *(shares folio 608)* | 608 | 0.761 measured there; roll-up to Danfoss unresolved |
| Canfield Connector | *(shares folio 646)* | 646 | 0.414 measured there; roll-up to Danfoss unresolved |
| Dixon | `Dixon_Valve__Coupling.pdf` | 621, 622, 681–683, 704–714, 716–722, 725–730, 732, 733, 742 | **25.957** pages, 0 flags — done (regions derived) |
| Donaldson | `Donaldson.pdf` | 628–635, 678 | **5.610** pages, 0 flags — done (regions derived) |
| DynaQuip Controls | `DynaQuip_Controls.pdf` | 576, 654, 655, 742–745 | **4.934** pages, 0 flags — done (regions derived) |
| Des-Case Corp. | `DesCase_Corp.pdf` | 631–633 | **1.982** pages, 0 flags — done (regions derived) |
| Deublin Co. | `Deublin_Co.pdf` | 698 | **0.406** pages, 0 flags — done (regions derived) |
| Kimberly-Clark | `Essendant_KimberlyClark.pdf` | 49, 182, 183 | **1.438** pages, 0 flags — done (regions derived) |
| P&G Professional | `Essendant_PG_Professional.pdf` | 174, 175, 178, 185 | **0.571** pages, 0 flags — done (regions derived) |
| Clorox Professional | `Essendant_Clorox_Professional.pdf` | 170, 171, 172 | **0.462** pages, 0 flags — done (regions derived) |
| Dart | `Essendant_Dart.pdf` | 185 | **0.150** pages, 0 flags — done (regions derived) |
| Krystal | `Essendant_Krystal.pdf` | 175 | **0.148** pages, 0 flags — done (regions derived) |
| Precision Brand | *(shares folio 704)* | 704 | 0.209 measured there; no run of its own yet |
| Reelcraft | *(shares 603, 698)* | 603, 698 | 1.312 measured so far; no run of its own yet |
| Legris | *(shares folio 576)* | 576 | 0.172 measured there; roll-up to Parker unresolved |

The API Heat Transfer folios were previously recorded here as "670–674". They are
**670, 671, 673, 674** — four pages, not five, and not contiguous: folio 672 is
not in the extract. A page offset would have mislabelled two of the four pages.

See `references/calibration-history.md` for per-run findings and the open
questions that still need a customer ruling.

**Cross-run watch-outs** (recorded because they only show up when runs are
compared):

- Folio **759** appears byte-identical in both `Ashcroft.pdf` and
  `Ashcroft_Weksler.pdf`, so it is measured in *both* runs — each run needs it
  to make its own page set tile. That is safe because each **supplier's** share
  is counted once (Ashcroft 0.764, Weksler 0.236) and both runs produce the
  identical rectangles. What must not happen is adding the two runs'
  *all-supplier* totals: 4.000 + 3.000 = 7.000 for what is really 6 unique
  pages. It is the **page** that counts once, not the supplier's share.
- Catalog-wide combined figures (e.g. Ashcroft + Weksler = 6.000) exist only
  across runs. Per-supplier workbooks never print them; their "pending family"
  line is scoped to that run's pages and labelled as such.
- Extract filenames understate supplier counts. Several extracts contain
  suppliers not named in the filename, so each run re-scans every page for
  logos rather than trusting the file name.
- Folio **184** carries Anchor (0.545) above the rule and Osborn (0.455) below
  it. Osborn's own run must count that page once, exactly as folio 759 is
  counted once across the Ashcroft and Weksler runs.
- **Raster and vector logos coexist on one page.** Folio 184's Anchor mark is a
  raster image; the Osborn marks beside it are vector paths. Folio 670 repeats the
  pattern: raster Warren Electric above vector TTP. Run `get_image_info()` *and*
  the `get_drawings()` fill-cluster scan on every page — either one alone misses a
  supplier there.
- **A pending roll-up figure reproduced exactly.** The registry's "API + Warren =
  3.523" was carried before the API run existed; measuring from scratch gave
  3.523279. Independent agreement to three decimals, and it doubles as
  confirmation of the folio-673 house-box boundary (a midpoint there would have
  given 3.517).
- **Extract filenames keep understating supplier counts.** Anchor's extract
  contained Osborn; API's contained Warren Electric *and* Parker; Behringer's
  contained Vickers/Danfoss *and* Donaldson; Brand Hydraulics' contained Parker,
  Cross *and* GoldSpec. Seven runs, seven filenames that named fewer suppliers than
  the pages carried. Always re-scan every page.
- **Never exclude pure black from the logo scan.** Parker's mark is a black
  65.7 × 25.2 pt rect. Skipping black — tempting, since black is also body-text art
  and the DROP-SHIP icons — hid all seven Parker marks in the Brand Hydraulics
  extract and made 1.730 pages look logo-less. Filter black by logo-like
  *dimensions* instead.
- **Product-family names are not ownership evidence.** "Colorflow" reads like a
  Brand Hydraulics line and sits in the Brand Hydraulics extract; the logos above
  those sections are Parker's. "Rexroth" appears in a Cross heading and owns
  nothing. Ownership comes from the mark above the block, full stop.
- **One supplier can arrive as several files.** Badger Meter came as three
  extracts covering contiguous folios 665–669; they were reassembled in folio order
  and measured once, each page hash-verified against its origin, so the entity has
  one total and one workbook.

## Known gap

Engine B (`catalog_page_counts_poppler.py`, the dependency-free poppler/
`xpdfimport` fallback for environments where `pip install pymupdf` is blocked)
is referenced by the method but is not present in this repo. Engine A installed
cleanly for every run so far (`pip install pymupdf`, 1.28.0), so it has not been
needed.

A copy of Engine B does exist in the skill package, but it imports
`area, measure_page, CONFIG` from `catalog_page_counts.py` — names this repo's
Engine A does not define (it exposes `rect_area`, `measure`, and module-level
constants). Dropping that file in as-is would fail at import, so it is
deliberately still absent: porting it to the current Engine A API is the work
required, not copying it.
