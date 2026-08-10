# Supplier registry — brand-as-logo'd → billing entity

Maps the logo that physically appears on a catalog page to the entity that gets
invoiced. Kept in sync with `MAP` in `scripts/catalog_billing_workbook.py`.

## Applied Industrial Technologies master catalog

| Brand (as logo'd on the page) | Bills to | Basis | Status |
|---|---|---|---|
| Ashcroft | Ashcroft | Own logo — vector, brand fill `0.0, 0.542, 0.764`, two rects per mark | Confirmed from page art (folios 757–760) |
| Weksler | Weksler | Own logo — vector, brand fill `0.0, 0.441, 0.674` | **Roll-up unresolved** — see below |
| Thermal Transfer Products (TTP) | API Heat Transfer | Logo lockup reads "AN **API** HEAT TRANSFER COMPANY" — vector art | Confirmed from page art (folios 670, 671, 673, 674) |
| Warren Electric Heating Technologies | Warren Electric | Own logo — **raster** image, no API lockup | **Roll-up unresolved** — see below |
| Blancett | Badger Meter | Badger Meter industrial flow brand | Confirmed by extract naming (`Badger_Meter_Blancett.pdf`); **no Badger lockup on the logo** |
| Flo-tech | Badger Meter | Badger Meter hydraulic diagnostics brand | Confirmed by extract naming (`Badger_Meter_FloTech.pdf`); no Badger lockup on the logo (folio 666) |
| Hedland | Badger Meter | Badger Meter variable-area flow brand | Confirmed by extract naming (`Badger_Meter_Hedland.pdf`); no Badger lockup on the logo (folios 667–669) |
| Parker | Parker Hannifin | Own logo — **black** vector rect 65.7×25.2 pt, reversed white type | Confirmed from page art (folios 674, 649, 650, 651, 653) — see the black-logo warning below |
| Lake Monitors | *(own entity — NOT merged)* | Own logo, no Badger lockup, appears inside the Blancett extract | **Roll-up unresolved** — see below |
| Vickers | Danfoss | Logo lockup reads "VICKERS **by Danfoss**" | Confirmed from page art (folio 678) |
| Donaldson | Donaldson | Own logo, no parent lockup | Confirmed from page art (folio 678) |
| Behringer | Behringer Corp. | Own logo | Confirmed from page art (folios 678, 679) |
| Brand Hydraulics | Brand Hydraulics Co. | Own logo — raster, dark red, 74×32 pt | Confirmed from page art (folios 644–653) |
| Cross | Cross | Own logo — vector, fill `0.162,0.206,0.512` | Logo confirmed; **no fuller legal name appears on any page** — match to the supplier master before invoicing |
| GoldSpec | *(own entity — NOT merged)* | Own logo, no parent lockup, appears inside the Brand Hydraulics extract | **Roll-up unresolved** — see below |
| Danfoss Char-Lynn | Danfoss | Wordmark reads "**Danfoss** Char-Lynn®" | Confirmed from page art (folios 656–659) |
| Danfoss *(plain red mark)* | Danfoss | Own logo | Confirmed from page art (folios 643, 692) |
| Continental | Continental | Own logo — orange wordmark + horse, fill `0.98,0.65,0.10`, in 101×18 / 99×18 / 118×21 variants | Confirmed from page art (47 folios) |
| Brennan | Brennan Industries | Own logo — "bi BRENNAN", multi-colour (blue swoosh + black letters + grey disc), 119×29 and 99×24 variants | Confirmed from page art (folios 688–692, 739, 740) |
| Dixon | Dixon | Own logo — "DIXON / The Right Connection", 63×36 | Confirmed from page art (folios 714–725) |
| Martin | Martin | Own logo — blue script, 63×27 | Confirmed from page art (folios 493, 501) |
| Hi-Tech Duravent | Hi-Tech Duravent | Own logo — "HI-TECH DURAVENT / Flexible Hose & Ducting", 62×32 | Confirmed from page art (folio 740) |
| Northpointe Industries | Northpointe Industries | Own logo, 62×19 | Confirmed from page art (folio 643) |
| Weatherhead | Danfoss | Logo lockup reads "Weatherhead **by Danfoss**" | Confirmed from page art (folios 685–687, 710) |
| Synflex Eclipse | Danfoss | Logo lockup reads "Synflex Eclipse **by Danfoss**" | Confirmed from page art (folio 621) |
| Canfield Connector | *(own entity — NOT merged)* | Own logo, no Danfoss lockup, appears inside the Danfoss extracts | **Roll-up unresolved** — see below |
| Des-Case | Des-Case Corp. | Own logo — "DC" device + wordmark, 120×14 | Confirmed from page art (folios 631–633) |
| Deublin | Deublin Co. | Own logo — "DEUBLIN" + ring/arrow, 126×29 | Confirmed from page art (folio 698) |
| Reelcraft | Reelcraft | Own logo — boxed "REELCRAFT", 98×15 | Confirmed from page art (folios 603, 698) |
| DynaQuip | DynaQuip Controls | Own logo — blue "DynaQuip" + orange swoosh, 75×29 / 77×30 / 94×36 | Confirmed from page art (folios 576, 654, 655, 742–745) |
| Legris | *(own entity — NOT merged)* | Own logo — black "legris" wordmark, no Parker lockup | **Roll-up unresolved** — see below |
| Precision Brand | Precision Brand | Own logo — "PRECISION BRAND", 80×22 | Confirmed from page art (folio 704) |
| KleenGuard / Scott / WypAll / Kleenex | Kimberly-Clark | Kimberly-Clark Professional brands. WypAll 89×22, Scott 71×47 | Confirmed by extract naming (`Essendant_KimberlyClark.pdf`, and `Essendant_WypAll.pdf` for WypAll specifically); no KC lockup on the individual marks, so **the roll-up rests on the extract names, not the page art** |
| Clorox Professional Products | Clorox Professional | Own logo | Confirmed from page art (folios 170–172) |
| P&G Professional | P&G Professional | Own logo, 88×30 | Confirmed from page art (folios 174, 175, 178, 185) |
| Dart | Dart | Own logo | Confirmed from page art (folio 185) |
| Krystal | Krystal | Own logo | Confirmed from page art (folio 175) |
| Windex, Ziploc, Drano, fantastik, OFF!, Raid, Scrubbing Bubbles | *(own entities — NOT merged)* | SC Johnson brands; no SCJ extract supplied and no SCJ lockup on the marks | **Roll-up unresolved** — seen on folios 170–174, 182, 185 |
| Rubbermaid Commercial | Rubbermaid Commercial | Own logo — "Rubbermaid" + "Commercial Products" lockup, 72×36 | Confirmed from page art (folios 185, 186); own extract `Essendant_Rubbermaid.pdf` |
| Reckitt Benckiser | Reckitt Benckiser | Own CORPORATE logo, 66×29. **LYSOL is its product line, not a separate mark** — every Lysol section is headed by the Reckitt Benckiser logo, so Lysol space bills to Reckitt Benckiser | Confirmed from page art (folios 170–172, 174); own extract `Essendant_Reckitt_Benckiser_LYSOL.pdf` |
| Simple Green | Simple Green | Own logo — green wordmark, 55×36 | Confirmed from page art (folio 174); own extract `Essendant_Simple_Green.pdf` |
| Boardwalk | Boardwalk | Own logo — boxed "BOARDWALK" raster, 96×25 | Confirmed from page art (folios 182, 183, 185, 186); own extract `Essendant_Boardwalk.pdf` |
| Rust-Oleum, PIP, Master Lock, Mean Green, Concrobium, Roto-Rooter, Permatex, Krud Kutter, Sprayon, Pure Bright, CRC, Loctite | *(own entities)* | Own logos on the janitorial pages | Confirmed from page art (folios 49, 170–186) |
| Applied *(own logo heading a product section)* | *(house — not billed)* | Applied owns the catalog; its own branded sections are not supplier space | Confirmed from page art (folio 634 "Filter Cart") |
| Nycoil | *(own entity — NOT merged)* | Own logo (black letters + red swoosh, 63×20), no Danfoss lockup, appears inside `Danfoss.pdf` | **Roll-up unresolved** — see below |
| Anchor Wiping Cloth | Anchor Wiping Cloth Co. | Own logo — raster "A+" device, no wordmark | Logo confirmed from page art (folio 184); **the brand name is not readable from the art** — identity rests on extract naming + product category, worth a nod from the supplier master |
| Osborn | Osborn | Own logo — blue vector wordmark, fill `0.0,0.334,0.721` | Confirmed from page art |
| Applied / MaintenancePRO | *(house — not billed)* | Applied's own promo | Confirmed from page art |

### Unresolved roll-ups

These are reported as **separate billing entities** and additionally shown as a
clearly-labelled "PENDING CONFIRMATION" subtotal on the Page Counts sheet. They
are never silently merged, because either reading changes the invoice.

1. **Weksler → Ashcroft?** The two brands share a supplier extract
   (`Ashcroft_Weksler.pdf`) and Weksler content sits inside an Ashcroft page
   (folio 759), which suggests one commercial relationship. But a second extract
   (`Ashcroft.pdf`) carries Ashcroft alone. Combined would be **6.000** pages.
2. **Warren Electric → API Heat Transfer?** Warren Electric appears inside the
   API Heat Transfer extract (folio 670) but carries its own logo with no API
   lockup, unlike the TTP mark on the same page. Combined would be **3.523** pages.
   **Confirmed by measurement 2026-08-06:** API 3.092007 + Warren 0.431272 =
   3.523279 → 3.523, reproduced independently by the API Heat Transfer run without
   reference to this figure. Reported separately as 3.092 and 0.431.
3. **Lake Monitors → Badger Meter?** Owns the top of folio 665's left column
   (0.203), inside `Badger_Meter_Blancett.pdf`, with no Badger lockup on its logo.
   Combined with Badger Meter would be **4.816** pages over folios 665–669.
   *This entry was previously mapped straight to Badger Meter in `MAP` while its
   status here read "Inferred" — an unconfirmed roll-up being silently merged,
   which is exactly what this section exists to prevent. Corrected 2026-08-06.*
4. **GoldSpec → Brand Hydraulics Co.?** Four marks own folio 648's upper band
   (0.806), inside `Brand_Hydraulics.pdf`, with no parent lockup on the logo.
   Combined would be **3.039** pages over folios 644–653.
5. **Nycoil → Danfoss?** Owns the top of folio 608 (0.761) inside `Danfoss.pdf`,
   own logo, no Danfoss lockup — while the section directly beneath it *does* carry
   the red Danfoss mark.
6. **Canfield Connector → Danfoss?** Owns the lower half of folio 646 (0.414)
   inside `Danfoss.pdf`, own logo, no Danfoss lockup, directly beneath a Danfoss
   AxisPro section. Danfoss + Nycoil + Canfield combined would be **16.824**.
7. **Legris → Parker Hannifin?** Owns folio 576's left column top (0.172) inside
   `DynaQuip_Controls.pdf`. Parker owns the Legris brand commercially, but the mark
   carries no Parker lockup, and this repo's standard is what the page says.
   Combined with Parker would be **3.807**.

## House / non-billable content seen in this catalog

Identified by an Applied mark or the absence of any supplier logo:

- "Technical Training" / MaintenancePRO promo box (folio 665)
- "Not Finding What You Need?" callout box (folio 673) — **measured 2026-08-06**:
  white-filled black-stroked rect `[36.5, 660.9, 562.0, 737.5]`, billed to house
  at 0.123 of the content page. Its own border is the boundary used, in preference
  to a whitespace midpoint, on the same principle as a separator rule
- Masthead banner (y 18–45) and footer band (below the rule at y 746.9)
- Page-edge section thumb tabs (bleed art outside the text block)
- "PRE-PACKED QUANTITIES" icon (folio 184, x 547.8–567.0, y 53.9–79.2) — an
  Applied merchandising icon, treated as incidental furniture inside whichever
  supplier band it sits in, not carved out
- "DROP SHIP ONLY" icons (folios 670–674, x ~526–567 near each section head) —
  same treatment, incidental
- **Measured house boxes** (each bounded by its own stroked border, excluded and
  never redistributed to the supplier above):

  | Folio | Box | Rect | Share |
  |---|---|---|---|
  | 665 | MaintenancePRO Technical Training | `[36.5,618.0,562.0,738.1]` | 0.184 |
  | 649 | "Applied Carries the Right Tool for the Right Job" | `[36.5,666.5,562.0,737.7]` | 0.115 |
  | 652 | "Are Your MRO Parts Scattered Everywhere?" | `[41.0,589.9,566.5,737.8]` | 0.224 |
  | 653 | "Conveniently Located Wherever You Are" | `[305.7,588.9,562.0,737.3]` | 0.113 |
  | 673 | "Not Finding What You Need?" | `[36.5,660.9,562.0,737.5]` | 0.123 |

  Folio 653's is the only **single-column** box seen so far: it ends the right
  column's supplier while the left column continues to the footer band.

## Edition geometry — Applied master catalog

Re-derive per edition; these are the values confirmed for the pages measured here.

| Property | Value |
|---|---|
| Page size | 603 × 783 pt |
| Header band | y 0 → 45.0 (filled masthead banner, 18→45) |
| Footer band | y 746.9 → 783 (full-width rule at 746.9) |
| Content band height | 701.9 pt → content area 423,245.7 sq pt |
| Text block | x 36.0 → 562.5 (right/odd folios), x 40.5 → 567.0 (left/even folios) |
| Column gutter | printed vertical divider, e.g. x = 299.3 on folio 665 |
| Section boundaries | full-width stroked rules, width > 250 pt, height < 2 pt |

**Logos are frequently vector, not raster.** TTP, Parker, Weksler, Ashcroft,
Osborn and Blancett marks on these pages return nothing from
`get_image_info()`. Always run the `get_drawings()` fill-cluster scan before
concluding a page is single-supplier.

**Count marks by clustering, not by counting rects.** An Ashcroft mark is drawn as
*two* brand-fill rects roughly 2 pt apart in y, so a raw rect count doubles the
logo count and the second rect's y looks like a separate mark sitting 2 pt below a
real one. This is what produced the two wrong folio-759 notes corrected on
2026-08-06. Group rects into marks (same x within ~20 pt, same y within ~8 pt)
before reporting positions.

**NEVER exclude pure black from the fill scan — filter by DIMENSIONS instead.**
Parker's mark is a **black filled rect 65.7 × 25.2 pt** with reversed white type.
Because black is also the colour of body-text art and the DROP-SHIP icons, the
obvious shortcut is to skip `(0,0,0)` — and that skip hid **all seven** Parker
marks in `Brand_Hydraulics.pdf`, making 1.730 pages of Parker sections look
logo-less (folio 650's top tier, both columns of 649's lower tier, 651's bottom,
653's right column). Keep black in the scan and select candidates by logo-like
size (w 40–220 pt, h 12–45 pt). Same size signature identified Parker on folio
674 in the API run.

**Three guards that logo detection needs, each learned by having it fail:**

1. **Exclude the header/footer bands before clustering.** The masthead is a
   full-width filled banner ending ~9 pt above the first logo. Leave it in and a
   colour-blind cluster swallows the logo, exceeds the max logo width, and drops
   it — emptying the top tier of every page.
2. **A section rule starts at its column's own text margin and spans most of the
   column.** Folio 651 carries ten table-row borders at x 416–562 inside a column
   starting at x 305; treat those as section rules and the column shatters into
   slivers that then inherit a brand and look authoritative.
3. **Allow a small inset on the column-edge test.** A mark's leftmost *filled*
   element can sit inside the column margin when its left-hand art is an unfilled
   stroke or an embedded image. DEUBLIN's mark begins at x=40.5 but its filled
   cluster starts at 58.6, and an exact-match test discarded the logo entirely —
   which also hid **Reelcraft** on folio 603 and cost Continental a 0.718-page
   mis-attribution that was delivered before being caught.
4. **Snap near-identical gutters to one value.** Donaldson folio 635 prints its
   upper tier's gutter at x=299.25 and its lower tier's at x=299.00. Cells from the
   two tiers then merge (0.5 pt tolerance) into a rect overlapping the neighbouring
   column. The engine's no-overlap invariant catches it, but the fix belongs in the
   deriver.
5. **Register signatures from `derive_regions.py dump-marks`, never from a separate
   scanner.** Cluster boundaries depend on the exact merge rules, so another script's
   clusters have different sizes and therefore different signatures; registering
   those means the deriver never matches them and the section reads as logo-less. It
   mis-registered Des-Case once and hid P&G Professional and Rubbermaid on folio 185.
6. **An unidentified logo-shaped mark at a section top BLOCKS the cell.** Otherwise a
   recognised neighbour absorbs the space: Windex's mark on folio 171 was rejected by
   two marginal filters and its section was billed to fantastik below. Logo marks can
   bleed a few pt left of the text margin and can exceed 50 pt tall, so the window is
   now w 38–240, h 10–56, inset −8 to +26 pt.
7. **Merge clusters to a fixed point, not in one pass.** Elements are visited in
   y order, so a piece that bridges two halves of a mark can arrive after both
   halves have already become separate clusters — and a single-pass merge never
   joins them. Nycoil's mark on folio 608 split into a 13×18 "N" and a 37×20
   remainder, both below the minimum logo width, so the mark disappeared and the
   section read as logo-less. Repeat merging until nothing changes.
4. **A printed gutter is a hard cluster barrier.** On folio 725 the right
   column's Dixon mark merged with art just left of the gutter, changing its
   signature from `63x36` to `118x36` — unrecognised, so the section read as
   logo-less. Columns are independent.

**Continuation markers exist in this catalog and should be used.** Continental
prints "Continued from previous page." / "Continued on next page." on 33 of its 47
pages. Where a page is a logo-less continuation, that chain — not an inference —
is the evidence for billing it to the originating supplier.

**Ashcroft and Weksler blues are close but distinct** — `0.0, 0.542, 0.764` vs
`0.0, 0.441, 0.674`. On folio 759, where both appear, this pair is the whole basis
for telling the two suppliers apart. Both values are stored in `brand_fills` in
each run's `regions.json`.

**But not always — run both scans on every page.** On folio 184 the Anchor "A+"
mark is a genuine raster image while the three Osborn wordmarks on the same page
are vector paths. Either scan alone would have missed one of the two suppliers.

**Brand tokens in the text layer are not a supplier index.** Folio 184 contains
the token "Osborn" once (body copy) and "Anchor" not at all, yet Anchor owns the
larger share of the page. Text is a navigation layer only; attribution comes from
the logo art and the separator rules.
