#!/usr/bin/env python3
"""Turn a measurement CSV into a supplier space billing workbook (.xlsx).

    python3 catalog_billing_workbook.py <measure.csv> <pages> <out.xlsx> \
            [ad_pages] [note] [subject] [brand] [pdf_path]

<pages> maps each measured PDF page to the number PRINTED on it:
  * an integer offset for a contiguous run (printed = pdf page + offset), or
  * a path to a folio-map JSON for a non-contiguous extract: {"1": 272, "2": 278}

Supplier extracts pull scattered pages, so the folio map is the common case.
Unmapped pages are labelled "~N?" rather than silently mislabelled.

<ad_pages>  comma-separated PRINTED page numbers to report separately rather
            than fold into the main total (full-page third-party ads / promos).
<note>      provenance stamp (engine + version, catalog, flag count).
<subject>   the supplier this run is FOR. Runs are one supplier at a time, but a
            page can be shared, so other suppliers still get measured to make
            the page tile. Naming the subject puts its total in the headline and
            files everyone else under "other suppliers on these pages", so the
            all-supplier total can never be misread as the subject's number.
<pdf_path>  the source PDF measurements.csv was measured against. Used only to read
            the printed CHAPTER title off each page's own masthead for the
            "Per-page detail" sheet - never guessed, never keyword-matched. Omit
            to leave the Chapter column blank (e.g. the source PDF is unavailable).

Every sheet is stamped DRAFT - FOR FINANCE REVIEW - NOT FOR INVOICING. That is
unconditional: this tool does not finalize supplier charges.
"""

import csv
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mini_xlsx import Style, Workbook  # noqa: E402

DRAFT_STAMP = "DRAFT - FOR FINANCE REVIEW - NOT FOR INVOICING"

# Brand-as-logo'd  ->  the billing entity it rolls up to.
# Extend as new brand families are confirmed; see references/supplier-registry.md.
MAP = {
    "Thermal Transfer Products": "API Heat Transfer",
    # Badger Meter brand family. Blancett / Flo-tech / Hedland each arrived in an
    # extract named Badger_Meter_*, which is Applied's own grouping; none of the
    # three logos carries a Badger Meter lockup on the page.
    "Blancett": "Badger Meter",
    "Flo-tech": "Badger Meter",
    "Hedland": "Badger Meter",
    # NOT mapped: Lake Monitors. It appears INSIDE the Blancett extract without
    # being named in the filename and with no Badger lockup on its logo - the same
    # situation as Warren Electric inside the API extract. Kept as its own entity
    # and surfaced as a pending family below, per the never-silently-merge rule.
    "Anchor Wiping Cloth": "Anchor Wiping Cloth Co.",
    "Osborn": "Osborn",
    "Ashcroft": "Ashcroft",
    "Weksler": "Weksler",
    "Warren Electric": "Warren Electric",
    "Parker": "Parker Hannifin",
    # Danfoss brand family. All three marks name Danfoss on the page itself.
    "Vickers": "Danfoss",              # logo lockup reads "VICKERS by Danfoss"
    "Danfoss Char-Lynn": "Danfoss",    # wordmark reads "Danfoss Char-Lynn®"
    "Danfoss": "Danfoss",              # the plain red Danfoss mark
    "Weatherhead": "Danfoss",          # logo lockup reads "Weatherhead by Danfoss"
    "Synflex Eclipse": "Danfoss",      # logo lockup reads "Synflex Eclipse by Danfoss"
    # NOT mapped to Danfoss: Canfield Connector and Nycoil. Both sit inside the
    # Danfoss extracts with their own logo and no Danfoss lockup - the Warren
    # Electric / Lake Monitors situation again.
    "Canfield Connector": "Canfield Connector",
    "Nycoil": "Nycoil",
    "Donaldson": "Donaldson",
    "Continental": "Continental",
    "Brennan": "Brennan Industries",
    "Dixon": "Dixon",
    "Martin": "Martin",
    "Hi-Tech Duravent": "Hi-Tech Duravent",
    "Northpointe Industries": "Northpointe Industries",
    "Des-Case": "Des-Case Corp.",
    "Deublin": "Deublin Co.",
    "DynaQuip": "DynaQuip Controls",
    "Reelcraft": "Reelcraft",
    # NOT mapped to Parker Hannifin: Legris. Parker owns the Legris brand
    # commercially, but the mark on folio 576 carries no Parker lockup - the same
    # evidential standard applied to Lake Monitors, GoldSpec, Nycoil and Canfield.
    "Legris": "Legris",
    # Janitorial / breakroom pages, supplied as five "Essendant_<brand>" extracts.
    # Each page carries many manufacturers' marks; these are the families where one
    # supplier owns several of them, on the same extract-naming basis as Badger.
    "KleenGuard": "Kimberly-Clark",
    "Scott": "Kimberly-Clark",
    "WypAll": "Kimberly-Clark",
    "Kleenex": "Kimberly-Clark",
    "Clorox Professional Products": "Clorox Professional",
    "P&G Professional": "P&G Professional",
    "Dart": "Dart",
    "Krystal": "Krystal",
    # Everything else on these pages is its own entity: Ziploc, Drano, fantastik,
    # OFF!, Raid (SC Johnson brands - no SCJ extract supplied, so not merged),
    # Rubbermaid Commercial, Boardwalk, Rust-Oleum, PIP, Master Lock, Simple Green,
    # Mean Green, Concrobium, Roto-Rooter, Permatex, Krud Kutter, Sprayon,
    # Reckitt Benckiser, Pure Bright, CRC, Loctite, Osborn.
    "Behringer": "Behringer Corp.",
    "Brand Hydraulics": "Brand Hydraulics Co.",
    "Cross": "Cross",                  # own logo; no fuller legal name on the page
    # NOT mapped: GoldSpec. Four marks on folio 648 inside the Brand Hydraulics
    # extract, no parent lockup - roll-up unknown, see pending families.
}

# Entity groupings that are SUSPECTED but not confirmed by the catalog art.
# Reported as an clearly-labelled extra subtotal, never folded into the main total.
PENDING_FAMILIES = {
    "Ashcroft / Weksler (if Weksler rolls up to Ashcroft)": ["Ashcroft", "Weksler"],
    "API Heat Transfer / Warren Electric (if Warren Electric rolls up to API)":
        ["API Heat Transfer", "Warren Electric"],
    "Badger Meter / Lake Monitors (if Lake Monitors rolls up to Badger Meter)":
        ["Badger Meter", "Lake Monitors"],
    "Brand Hydraulics Co. / GoldSpec (if GoldSpec rolls up to Brand Hydraulics)":
        ["Brand Hydraulics Co.", "GoldSpec"],
    "Danfoss / Canfield Connector / Nycoil (if either rolls up to Danfoss)":
        ["Danfoss", "Canfield Connector", "Nycoil"],
    "Parker Hannifin / Legris (if Legris rolls up to Parker)":
        ["Parker Hannifin", "Legris"],
    "Essendant (if the five Essendant_* extracts bill to the distributor)":
        ["Dart", "Kimberly-Clark", "Krystal", "P&G Professional", "Clorox Professional"],
}

HDR = Style(bold=True, bg="1F3864", color="FFFFFF", size=11)
SUB = Style(bold=True, bg="D9E1F2")
TOTAL = Style(bold=True, bg="FFF2CC")
DRAFTS = Style(bold=True, color="C00000", size=12)
NOTE = Style(italic=True, size=9, color="595959")
NUM3 = Style(fmt="0.000")
NUM3B = Style(bold=True, fmt="0.000")
PCT = Style(fmt="0.0%")
HOUSE = Style(italic=True, color="7F7F7F")


def load_folio(spec):
    """Return a function mapping a 1-based PDF page number to its printed folio."""
    try:
        off = int(spec)
        return lambda p: p + off
    except (ValueError, TypeError):
        pass
    with open(spec) as fh:
        raw = json.load(fh)
    table = {int(k): v for k, v in raw.items()}
    return lambda p: table.get(p)


_CHAPTER_CACHE = {}


def page_chapters(pdf_path):
    """1-based PDF page -> the chapter title printed in that page's own masthead.

    Every page in this catalog prints its chapter ("Hydraulic Products",
    "Janitorial Products", ...) in the header band - the same band
    derive_regions.py excludes from supplier space. Read directly off the page,
    never matched against a keyword list, so a run spanning several chapters
    (Continental's 47 pages cross three) gets the right title per page rather
    than one guessed for the whole run.
    """
    if not pdf_path or not os.path.exists(pdf_path):
        return {}
    if pdf_path not in _CHAPTER_CACHE:
        import fitz  # deferred: this module has no PDF dependency unless pdf_path is passed
        doc = fitz.open(pdf_path)
        _CHAPTER_CACHE[pdf_path] = {
            pg.number + 1: pg.get_text("text", clip=fitz.Rect(0, 0, pg.rect.width, 48)).strip()
            for pg in doc
        }
    return _CHAPTER_CACHE[pdf_path]


def stamp(sheet, note, ncols=1):
    sheet.row([DRAFT_STAMP], style=DRAFTS)
    if note:
        sheet.row([note], style=NOTE)
    sheet.blank()


def build(csv_path, pages_spec, out_xlsx, ad_pages=None, note="", subject="", brand="",
          pdf_path=""):
    """Build a billing workbook.

    Normally the sheet is scoped to a billing ENTITY: brands are rolled up through
    MAP, so Vickers / Char-Lynn / Weatherhead all land under Danfoss. Passing
    `brand` instead scopes it to one brand AS LOGO'D - grouping by brand rather
    than entity, and keeping only the pages that brand actually appears on. That is
    what a sub-brand sheet is: the same measured geometry, reported one brand at a
    time, for a family whose members may be negotiated or credited separately.
    """
    folio_of = load_folio(pages_spec)
    ads = {int(p.strip()) for p in ad_pages.split(",") if p.strip()} if ad_pages else set()
    chapter_of = page_chapters(pdf_path)

    rows = []
    with open(csv_path) as fh:
        for r in csv.DictReader(fh):
            pno = int(r["page"])
            f = folio_of(pno)
            rows.append({
                "pdf_page": pno,
                "folio": f if f is not None else f"~{pno}?",
                "folio_sort": f if f is not None else 10 ** 6 + pno,
                "chapter": chapter_of.get(pno, ""),
                "brand": r["supplier"],
                "entity": MAP.get(r["supplier"], r["supplier"]),
                "sq_pts": float(r["sq_pts"]),
                "pct_content": float(r["pct_of_content_page"]),
                "pct_billable": float(r["pct_of_billable"]),
                "billable": r["billable"] == "yes",
                "coords": r["region_coordinates"],
                "section": r.get("section", ""),
                "note": r.get("note", ""),
            })
    rows.sort(key=lambda r: (r["folio_sort"], r["coords"]))

    rolls_to = ""
    if brand:
        pages = {r["pdf_page"] for r in rows if r["brand"] == brand}
        if not pages:
            have = sorted({r["brand"] for r in rows})
            raise SystemExit(f"brand {brand!r} does not appear in {csv_path}; "
                             f"brands present: {', '.join(have)}")
        rows = [r for r in rows if r["pdf_page"] in pages]
        for r in rows:
            r["entity"] = r["brand"]        # group by brand, not billing entity
        subject = brand
        rolls_to = MAP.get(brand, brand)

    wb = Workbook()

    # ---------------- Sheet 1: Page Counts --------------------------------
    sh = wb.add_sheet("Page Counts")
    sh.set_widths([46, 14, 62, 14])
    stamp(sh, note)
    ent = {}
    for r in rows:
        if not r["billable"]:
            continue
        d = ent.setdefault(r["entity"], {"total": 0.0, "ad": 0.0, "pages": {}})
        bucket = "ad" if r["folio"] in ads else "total"
        d[bucket] += r["pct_content"]
        d["pages"][r["folio"]] = d["pages"].get(r["folio"], 0.0) + r["pct_content"]

    def detail_of(d):
        return ", ".join(f"{p}: {v:.3f}" for p, v in sorted(
            d["pages"].items(), key=lambda kv: (isinstance(kv[0], str), kv[0])))

    if subject and subject in ent:
        sh.row([f"{'SUB-BRAND' if brand else 'SUPPLIER'}: {subject}",
                round(ent[subject]["total"], 3),
                detail_of(ent[subject]), round(ent[subject]["ad"], 3) or ""],
               styles=[TOTAL, NUM3B, TOTAL, NUM3B])
        if brand:
            sh.row([f"^ billable page count for the {subject} brand alone. It rolls up to "
                    f"{rolls_to}" + (" (same name)" if rolls_to == brand else "") +
                    f" - the combined {rolls_to} figure is in that entity's own workbook, and "
                    f"adding sub-brand sheets together only reproduces it."], style=NOTE)
        else:
            sh.row(["^ this is the billable page count for this run"], style=NOTE)
        sh.blank()

    sh.row(["Brand (as logo'd)" if brand else "Supplier (billing entity)",
            "Total pages", "Per-page detail (printed page: share)",
            "Ad pages"], style=HDR)
    sh.freeze(row=len(sh.rows))

    ordered = sorted(ent, key=lambda k: (k != subject, -ent[k]["total"]))
    others_header_done = False
    for name in ordered:
        d = ent[name]
        if subject and name != subject and not others_header_done:
            sh.row(["Other brands sharing these pages (measured so the page tiles; each has "
                    "its own sheet - some roll up to the same entity as this brand)"
                    if brand else
                    "Other suppliers sharing these pages "
                    "(measured so the page tiles; billed on their own sheet)"], style=SUB)
            others_header_done = True
        label = f"{name}  <-- THIS RUN" if name == subject else f"  {name}"
        st = None if name == subject else HOUSE
        sh.row([label, round(d["total"], 3), detail_of(d), round(d["ad"], 3) or ""],
               styles=[st, NUM3, st, NUM3])

    sh.blank()
    all_total = round(sum(d["total"] for d in ent.values()), 3)
    total_label = ("Total measured space on these pages (ALL suppliers - not this supplier's bill)"
                   if subject and len(ent) > 1 else "GRAND TOTAL (billable)")
    sh.row([total_label, all_total, "", round(sum(d["ad"] for d in ent.values()), 3) or ""],
           styles=[TOTAL, NUM3B, TOTAL, NUM3B])

    house = [r for r in rows if not r["billable"]]
    if house:
        sh.blank()
        sh.row(["House / excluded content (not billed, not redistributed)"], style=SUB)
        for r in house:
            sh.row([f"  {r['brand']} - {r['section']}".rstrip(" -"),
                    round(r["pct_content"], 3), f"printed page {r['folio']}", ""],
                   styles=[HOUSE, NUM3, HOUSE, None])
        sh.row(["  Subtotal house / excluded", round(sum(r["pct_content"] for r in house), 3), "", ""],
               styles=[SUB, NUM3B, SUB, SUB])

    # Pending families are entity-level statements; in brand scope the keys are
    # brands, so the comparison would be meaningless. Skip it.
    pend = []
    for label, members in ({} if brand else PENDING_FAMILIES).items():
        present = [m for m in members if m in ent]
        if len(present) > 1:
            pend.append((label, sum(ent[m]["total"] for m in present)))
    if pend:
        sh.blank()
        # In a per-supplier run these sum only the pages in THIS run, so they are
        # not the catalog-wide combined figure. Say so, or the number reads as one.
        scope = (" - THIS RUN'S PAGES ONLY, not catalog-wide"
                 if subject else "")
        sh.row([f"Family subtotals PENDING CONFIRMATION{scope} "
                "(informational - not added to the total above)"], style=SUB)
        for label, v in pend:
            sh.row([f"  {label}", round(v, 3), "", ""], styles=[HOUSE, NUM3, None, None])
        if subject:
            sh.row(["  Catalog-wide combined figures require every affected supplier's run; "
                    "see references/calibration-history.md"], style=NOTE)

    sh.blank()
    sh.row(["Unit: decimal pages. 1.000 = one full printed page (content area, "
            "header/footer excluded)."], style=NOTE)
    sh.row(["Measured from exact PDF coordinate geometry - not OCR, not keyword matching."],
           style=NOTE)

    # ---------------- Sheet 2: Per-page detail ----------------------------
    sh2 = wb.add_sheet("Per-page detail")
    sh2.set_widths([12, 34, 10, 30, 30, 46, 12, 12, 11])
    stamp(sh2, note)
    sh2.row(["Printed page", "Chapter", "PDF page", "Brand (as logo'd)", "Bills to (entity)",
             "Section", "Share of page", "% of billable", "Billable"], style=HDR)
    sh2.freeze(row=len(sh2.rows))
    for r in rows:
        st = None if r["billable"] else HOUSE
        # Always the real billing entity here, even in brand scope, where
        # r["entity"] has been remapped to the brand for grouping purposes.
        # A sub-brand sheet is more useful when it still shows the roll-up.
        sh2.row([r["folio"], r["chapter"], r["pdf_page"], r["brand"],
                 MAP.get(r["brand"], r["brand"]), r["section"],
                 round(r["pct_content"], 3), round(r["pct_billable"], 4) if r["billable"] else "",
                 "yes" if r["billable"] else "no (house)"],
                styles=[st, st, st, st, st, st, NUM3, PCT, st])

    # ---------------- Sheet 3: Measurements -------------------------------
    sh3 = wb.add_sheet("Measurements")
    sh3.set_widths([12, 10, 30, 13, 15, 15, 11, 34, 44])
    stamp(sh3, note)
    sh3.row(["Printed page", "PDF page", "Supplier", "Area (sq pt)", "% of content page",
             "% of billable", "Billable", "Region rect [x0,y0,x1,y1] pt", "Note"], style=HDR)
    sh3.freeze(row=len(sh3.rows))
    for r in rows:
        sh3.row([r["folio"], r["pdf_page"], r["brand"], round(r["sq_pts"], 1),
                 round(r["pct_content"], 6), round(r["pct_billable"], 6),
                 "yes" if r["billable"] else "no", r["coords"], r["note"]],
                styles=[None, None, None, None, NUM3, NUM3, None, None, NOTE])

    wb.save(out_xlsx)
    print(f"Wrote {out_xlsx}")
    print(f"  {len(ent)} billing entities, {len(rows)} measured regions")
    for name in ordered:
        mark = "  <-- THIS RUN" if name == subject else ""
        print(f"    {name:<28} {ent[name]['total']:6.3f}{mark}")
    print(f"    {'all suppliers on these pages':<28} {all_total:6.3f}")
    return out_xlsx


if __name__ == "__main__":
    if len(sys.argv) < 4:
        print(__doc__)
        sys.exit(2)
    build(sys.argv[1], sys.argv[2], sys.argv[3],
          sys.argv[4] if len(sys.argv) > 4 else None,
          sys.argv[5] if len(sys.argv) > 5 else "",
          sys.argv[6] if len(sys.argv) > 6 else "",
          sys.argv[7] if len(sys.argv) > 7 else "",
          sys.argv[8] if len(sys.argv) > 8 else "")
