#!/usr/bin/env python3
"""Catalog supplier-space measurement engine (Engine A: PyMuPDF).

Measures how much page area each supplier occupies in a catalog PDF using exact
PDF coordinate geometry. Never estimates from text or keywords.

Usage:
    python3 catalog_page_counts.py selftest <sample.pdf>
    python3 catalog_page_counts.py measure <catalog.pdf> <regions.json> <out.csv> [overlay_dir]

regions.json is either:
    [ {"page": 1, "supplier": "Acme", "rect": [x0,y0,x1,y1], "billable": true}, ... ]
or:
    {"meta": {"header_h": 45.0, "footer_y": 746.9}, "regions": [ ... ]}

Page numbers are 1-based. Coordinates are PDF points, origin top-left.
"""

import csv
import json
import os
import sys

try:
    import fitz  # PyMuPDF
except ImportError:  # pragma: no cover - surfaced to the caller, never worked around
    fitz = None

# A run that leaves more than this fraction of the content band unattributed is flagged.
UNATTRIBUTED_FLAG_THRESHOLD = 0.15
# Overlap smaller than this (sq pt) is treated as a shared edge, not a real overlap.
OVERLAP_TOLERANCE_SQPT = 1.0
# How far a region may poke into an exclusion band before it counts as a leak.
BAND_LEAK_TOLERANCE_PT = 0.5


# --------------------------------------------------------------------------
# Geometry primitives (pure, unit-testable)
# --------------------------------------------------------------------------

def rect_area(r):
    """Area of [x0, y0, x1, y1] in square points. Degenerate rects are 0."""
    return max(0.0, r[2] - r[0]) * max(0.0, r[3] - r[1])


def rect_intersection(a, b):
    """Intersection rect of two rects, or None when they do not overlap."""
    x0, y0 = max(a[0], b[0]), max(a[1], b[1])
    x1, y1 = min(a[2], b[2]), min(a[3], b[3])
    if x1 <= x0 or y1 <= y0:
        return None
    return [x0, y0, x1, y1]


def intersection_area(a, b):
    inter = rect_intersection(a, b)
    return rect_area(inter) if inter else 0.0


def content_rect(page_rect, header_h, footer_y):
    """The billable content band: the full page minus the header and footer bands."""
    return [page_rect[0], header_h, page_rect[2], footer_y]


# --------------------------------------------------------------------------
# Page-geometry derivation
# --------------------------------------------------------------------------

def derive_bands(page):
    """Recover this page's header-band bottom and footer-band top from its own art.

    The header is the filled masthead banner across the top; the footer is the
    lowest full-width horizontal rule. Falls back to proportional defaults when
    the page carries neither, and reports which path was taken.
    """
    pr = page.rect
    header_h, footer_y = None, None

    for dr in page.get_drawings():
        r = dr["rect"]
        if dr.get("fill") is not None and r.y0 < 0.10 * pr.height and r.width > 0.5 * pr.width:
            header_h = max(header_h or 0.0, r.y1)

    rules = [
        dr["rect"] for dr in page.get_drawings()
        if dr["rect"].width > 0.5 * pr.width and dr["rect"].height < 2.0
    ]
    below = [r.y0 for r in rules if r.y0 > 0.85 * pr.height]
    if below:
        footer_y = max(below)

    derived = (header_h is not None, footer_y is not None)
    if header_h is None:
        header_h = 0.06 * pr.height
    if footer_y is None:
        footer_y = 0.95 * pr.height
    return float(header_h), float(footer_y), derived


# --------------------------------------------------------------------------
# Measurement
# --------------------------------------------------------------------------

def load_regions(path):
    """Load a regions spec, returning (regions, meta)."""
    with open(path) as fh:
        raw = json.load(fh)
    if isinstance(raw, dict):
        return raw.get("regions", []), raw.get("meta", {})
    return raw, {}


def measure(pdf_path, regions_path, out_csv, overlay_dir=None):
    if fitz is None:
        raise RuntimeError(
            "PyMuPDF (fitz) is not importable. Install it, or run Engine B "
            "(catalog_page_counts_poppler.py). Never substitute a text estimate."
        )

    doc = fitz.open(pdf_path)
    regions, meta = load_regions(regions_path)

    by_page = {}
    for reg in regions:
        by_page.setdefault(int(reg["page"]), []).append(reg)

    rows, flags = [], []

    for pno in sorted(by_page):
        if pno < 1 or pno > doc.page_count:
            flags.append(f"page {pno}: outside the PDF (1..{doc.page_count})")
            continue
        page = doc[pno - 1]
        pr = [page.rect.x0, page.rect.y0, page.rect.x1, page.rect.y1]

        auto_h, auto_f, derived = derive_bands(page)
        header_h = float(meta.get("header_h", auto_h))
        footer_y = float(meta.get("footer_y", auto_f))
        if not meta and not all(derived):
            flags.append(
                f"page {pno}: header/footer band not found in page art; using proportional "
                f"defaults (header_h={header_h:.1f}, footer_y={footer_y:.1f}) - verify"
            )

        cr = content_rect(pr, header_h, footer_y)
        content_area = rect_area(cr)
        page_regions = by_page[pno]

        # Invariant: regions on a page may not overlap each other.
        for i in range(len(page_regions)):
            for j in range(i + 1, len(page_regions)):
                ov = intersection_area(page_regions[i]["rect"], page_regions[j]["rect"])
                if ov > OVERLAP_TOLERANCE_SQPT:
                    flags.append(
                        f"page {pno}: regions '{page_regions[i]['supplier']}' and "
                        f"'{page_regions[j]['supplier']}' overlap by {ov:.1f} sq pt"
                    )

        # Invariant: regions may not extend into the header or footer bands.
        for reg in page_regions:
            r = reg["rect"]
            if r[1] < header_h - BAND_LEAK_TOLERANCE_PT:
                flags.append(
                    f"page {pno}: region '{reg['supplier']}' starts at y={r[1]:.1f}, "
                    f"inside the header band (ends y={header_h:.1f})"
                )
            if r[3] > footer_y + BAND_LEAK_TOLERANCE_PT:
                flags.append(
                    f"page {pno}: region '{reg['supplier']}' ends at y={r[3]:.1f}, "
                    f"inside the footer band (starts y={footer_y:.1f})"
                )

        # Areas are clipped to the content band so a full-bleed rect cannot
        # inflate a supplier's share with header/footer or off-page space.
        billable_area = sum(
            intersection_area(reg["rect"], cr)
            for reg in page_regions if reg.get("billable", True)
        )
        attributed = sum(intersection_area(reg["rect"], cr) for reg in page_regions)
        unattributed = max(0.0, content_area - attributed)

        if content_area > 0 and unattributed / content_area > UNATTRIBUTED_FLAG_THRESHOLD:
            flags.append(
                f"page {pno}: {unattributed / content_area * 100:.1f}% of the content area is "
                f"unattributed (threshold {UNATTRIBUTED_FLAG_THRESHOLD * 100:.0f}%)"
            )

        for reg in page_regions:
            sq = intersection_area(reg["rect"], cr)
            billable = bool(reg.get("billable", True))
            rows.append({
                "page": pno,
                "supplier": reg["supplier"],
                "sq_pts": round(sq, 2),
                "pct_of_content_page": round(sq / content_area, 6) if content_area else 0.0,
                "pct_of_billable": round(sq / billable_area, 6) if (billable and billable_area) else 0.0,
                "billable": "yes" if billable else "no",
                "region_coordinates": ",".join(f"{c:.1f}" for c in reg["rect"]),
                "section": reg.get("section", ""),
                "note": reg.get("note", ""),
            })

        if overlay_dir:
            os.makedirs(overlay_dir, exist_ok=True)
            _draw_overlay(page, page_regions, cr, header_h, footer_y, content_area,
                          os.path.join(overlay_dir, f"page_{pno:03d}.png"))

    fields = ["page", "supplier", "sq_pts", "pct_of_content_page", "pct_of_billable",
              "billable", "region_coordinates", "section", "note"]
    with open(out_csv, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)

    rollup = {}
    for r in rows:
        if r["billable"] == "yes":
            rollup[r["supplier"]] = rollup.get(r["supplier"], 0.0) + r["pct_of_content_page"]

    print(f"Measured {len(by_page)} page(s), {len(rows)} region(s) -> {out_csv}")
    print("\nSupplier rollup (decimal pages, share of content page):")
    for sup, pages in sorted(rollup.items(), key=lambda kv: -kv[1]):
        print(f"  {sup:<38} {pages:7.3f}")
    print(f"  {'TOTAL (billable)':<38} {sum(rollup.values()):7.3f}")

    if flags:
        print(f"\n!! {len(flags)} FLAG(S) - resolve or hand to a human before invoicing:")
        for f in flags:
            print(f"   - {f}")
    else:
        print("\nNo invariant violations.")
    return rows, flags


def _draw_overlay(page, regions, cr, header_h, footer_y, content_area, out_png):
    """Render the page with the billed regions boxed and the exclusion bands grayed."""
    doc = fitz.open()
    tmp = doc.new_page(width=page.rect.width, height=page.rect.height)
    tmp.show_pdf_page(tmp.rect, page.parent, page.number)

    shade = (0.55, 0.55, 0.60)
    tmp.draw_rect(fitz.Rect(page.rect.x0, page.rect.y0, page.rect.x1, header_h),
                  color=None, fill=shade, fill_opacity=0.45)
    tmp.draw_rect(fitz.Rect(page.rect.x0, footer_y, page.rect.x1, page.rect.y1),
                  color=None, fill=shade, fill_opacity=0.45)

    palette = [(0.85, 0.10, 0.10), (0.05, 0.35, 0.85), (0.05, 0.60, 0.20),
               (0.85, 0.45, 0.00), (0.55, 0.10, 0.70), (0.00, 0.55, 0.60)]
    order = []
    for reg in regions:
        if reg["supplier"] not in order:
            order.append(reg["supplier"])

    for reg in regions:
        r = rect_intersection(reg["rect"], cr)
        if not r:
            continue
        billable = bool(reg.get("billable", True))
        color = (0.35, 0.35, 0.35) if not billable else palette[order.index(reg["supplier"]) % len(palette)]
        rr = fitz.Rect(*r)
        tmp.draw_rect(rr, color=color, width=2.0,
                      dashes="[4 3] 0" if not billable else None)
        share = rect_area(r) / content_area if content_area else 0.0
        label = f"{reg['supplier']} - {share:.3f}" + ("" if billable else " (HOUSE, not billed)")
        ly = min(rr.y0 + 13, page.rect.y1 - 4)
        tmp.draw_rect(fitz.Rect(rr.x0 + 2, ly - 10, min(rr.x0 + 12 + 5.6 * len(label), rr.x1), ly + 3),
                      color=None, fill=(1, 1, 1), fill_opacity=0.80)
        tmp.insert_text((rr.x0 + 5, ly), label, fontsize=9.5, color=color, fontname="hebo")

    tmp.get_pixmap(dpi=130).save(out_png)
    doc.close()


# --------------------------------------------------------------------------
# Self-test
# --------------------------------------------------------------------------

def selftest(sample_pdf=None):
    """Verify the area math and the invariant checks before a real billing run."""
    ok = True

    def check(name, cond):
        nonlocal ok
        print(f"  [{'PASS' if cond else 'FAIL'}] {name}")
        ok = ok and cond

    print("Geometry primitives:")
    check("area of a 100x200 rect is 20000", rect_area([0, 0, 100, 200]) == 20000)
    check("inverted rect has zero area", rect_area([100, 200, 0, 0]) == 0)
    check("disjoint rects do not intersect", rect_intersection([0, 0, 10, 10], [20, 20, 30, 30]) is None)
    check("edge-sharing rects do not intersect",
          rect_intersection([0, 0, 10, 10], [10, 0, 20, 10]) is None)
    check("overlap area is exact", intersection_area([0, 0, 10, 10], [5, 5, 15, 15]) == 25)
    check("clipping to the content band caps a full-bleed rect",
          intersection_area([0, 0, 603, 783], content_rect([0, 0, 603, 783], 45.0, 746.9))
          == rect_area([0, 45.0, 603, 746.9]))

    print("Tiling:")
    cr = content_rect([0, 0, 603, 783], 45.0, 746.9)
    tiles = [[0, 45.0, 603, 400.0], [0, 400.0, 603, 746.9]]
    tiled = sum(intersection_area(t, cr) for t in tiles)
    check("two stacked tiles cover the content band exactly", abs(tiled - rect_area(cr)) < 1e-6)
    check("stacked tiles do not overlap", intersection_area(tiles[0], tiles[1]) == 0)
    cols = [[0, 45.0, 299.3, 746.9], [299.3, 45.0, 603, 746.9]]
    check("two full-bleed columns cover the content band exactly",
          abs(sum(intersection_area(c, cr) for c in cols) - rect_area(cr)) < 1e-6)

    if sample_pdf:
        if fitz is None:
            check("PyMuPDF importable", False)
            return ok
        print(f"Live page geometry ({os.path.basename(sample_pdf)}):")
        doc = fitz.open(sample_pdf)
        check("PDF opens and has pages", doc.page_count > 0)
        page = doc[0]
        h, f, derived = derive_bands(page)
        print(f"       page rect = {page.rect}, header_h = {h:.1f}, footer_y = {f:.1f}, "
              f"derived from art = {derived}")
        check("header band sits above the footer band", 0 < h < f < page.rect.height)
        check("a text layer is present (not a scan)", len(page.get_text().strip()) > 50)

    print(f"\nSELF-TEST {'PASSED' if ok else 'FAILED'}")
    return ok


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    cmd = argv[1]
    if cmd == "selftest":
        return 0 if selftest(argv[2] if len(argv) > 2 else None) else 1
    if cmd == "measure":
        if len(argv) < 5:
            print("usage: measure <catalog.pdf> <regions.json> <out.csv> [overlay_dir]")
            return 2
        _, flags = measure(argv[2], argv[3], argv[4], argv[5] if len(argv) > 5 else None)
        return 0
    print(f"unknown command: {cmd}")
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
