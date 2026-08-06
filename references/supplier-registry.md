# Supplier registry — brand-as-logo'd → billing entity

Maps the logo that physically appears on a catalog page to the entity that gets
invoiced. Kept in sync with `MAP` in `scripts/catalog_billing_workbook.py`.

## Applied Industrial Technologies master catalog

| Brand (as logo'd on the page) | Bills to | Basis | Status |
|---|---|---|---|
| Ashcroft | Ashcroft | Own logo | Confirmed from page art |
| Weksler | Weksler | Own logo | **Roll-up unresolved** — see below |
| Thermal Transfer Products (TTP) | API Heat Transfer | Logo lockup reads "AN **API** HEAT TRANSFER COMPANY" | Confirmed from page art |
| Warren Electric Heating Technologies | Warren Electric | Own logo, no API lockup | **Roll-up unresolved** — see below |
| Blancett | Badger Meter | Badger Meter industrial flow brand | Confirmed by extract naming (`Badger_Meter_Blancett.pdf`) |
| Lake Monitors | Badger Meter | Badger Meter industrial flow brand | Inferred — confirm with supplier master |
| Anchor Wiping Cloth | Anchor Wiping Cloth Co. | Own logo | Confirmed from page art |
| Osborn | Osborn | Own logo | Confirmed from page art |
| Parker | Parker Hannifin | Own logo | Confirmed from page art |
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

## House / non-billable content seen in this catalog

Identified by an Applied mark or the absence of any supplier logo:

- "Technical Training" / MaintenancePRO promo box (folio 665)
- "Not Finding What You Need?" callout box (folio 673)
- Masthead banner (y 18–45) and footer band (below the rule at y 746.9)
- Page-edge section thumb tabs (bleed art outside the text block)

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
