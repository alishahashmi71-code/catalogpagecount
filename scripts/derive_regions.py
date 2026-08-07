#!/usr/bin/env python3
"""Derive a regions spec from page geometry, for multi-page runs.

Hand-writing regions is fine for a 4-page extract; it does not scale to 47. This
encodes the same rules the hand-written specs in suppliers/*/regions.json follow,
so a large run can be derived and then verified rather than typed:

  1. The content band is the page minus the header and footer bands.
  2. Full-width stroked rules cut the band into tiers.
  3. A printed vertical rule (gutter) splits a tier into columns; a tier with no
     gutter overlapping it stays full-width.
  4. Column-local rules cut a column cell further.
  5. Each cell takes the brand of the logo inside it. A cell with no logo
     inherits from the nearest logo above it in the same column (the catalog's
     continuation convention) and is marked so the inheritance is reviewable.
  6. An Applied callout box is house content: not billable, bounded by its own
     border, never redistributed.
  7. Vertically adjacent cells in one column with the same brand are merged.

Anything the rules cannot resolve is emitted as supplier "UNRESOLVED" so the
measurement engine's own invariants still see a tiled page and the ambiguity
surfaces as a review item instead of a silent guess.

Usage:
    python3 derive_regions.py <catalog.pdf> <brands.json> <out_regions.json> [--folio-offset N]

brands.json maps a logo signature to a brand name, plus optional "exclude" list:
    {"brands": {"vec[0.98,0.65,0.10]:101x18": "Continental", ...},
     "exclude": ["img:03e125f90f"]}
"""
import json
import os
import sys
from collections import defaultdict

import fitz

# The edition's calibrated bands, confirmed by hand off the printed art. Detection
# below snaps to these when it lands within SNAP_PT, so the content band is the
# same 701.9 pt in every run regardless of what the PDF library reports for a
# zero-height rule. See bands().
HEADER_FALLBACK = 45.0
FOOTER_FALLBACK = 746.9
SNAP_PT = 0.5
FURNITURE = {(0.903, 0.907, 0.91), (0.577, 0.586, 0.596), (1.0, 1.0, 1.0)}
MINW, MAXW, MINH, MAXH = 38.0, 240.0, 10.0, 56.0
COLX = [35.6, 36.0, 36.1, 40.4, 40.5, 44.2, 305.2, 305.6, 309.7, 310.0]
HOUSE_WORDS = ("Applied", "MaintenancePRO", "Learn More", "Not Finding",
               "Conveniently Located", "Storeroom", "MRO", "Chapter",
               "Technical Training", "service centers", "Right Tool")
# A cell shorter than this is page furniture (a stray rule), not a section.
MIN_CELL_H = 12.0


def at_column(x):
    """Is x the left edge of a logo sitting at a column margin?

    Exact-match was too strict. A mark's leftmost *filled* element can sit a little
    inside the margin when its left-hand art is an unfilled stroke or an embedded
    image: DEUBLIN's mark begins at x=40.5 visually, but its arrow shaft is a
    stroke with no fill and the ring is an image, so the filled cluster starts at
    x=58.6 and the whole logo was discarded. Allow a small positive inset - the
    signature is unaffected, and an admitted cluster still has to match a known
    signature to mean anything. A small NEGATIVE inset is allowed too: Windex's mark
    on folio 171 bleeds 5.5 pt left of the text margin, and rejecting it let its
    section be absorbed into the fantastik region below.
    """
    return any(-8.0 < x - c < 26.0 for c in COLX)


# ---------------------------------------------------------------- page features
def bands(pg):
    """The header and footer band boundaries, snapped to the edition's calibration.

    Both are detected off the page's own art, but a detected value that lands
    within SNAP_PT of the calibrated band is snapped to it. The footer rule is
    drawn at y=746.9375 and the edition's confirmed footer band starts at 746.9,
    so an unsnapped run measures a content band 0.04 pt shorter and every area on
    the page shifts in the 5th decimal. Worse, whether the rule is reported at all
    depends on the PDF library build - it is zero-height, and a MuPDF upgrade
    started returning it, which silently re-cut the bottom tier of all 14 derived
    runs. Billing figures must not move when a dependency moves, so the band is
    pinned. A detection further off than SNAP_PT is a genuinely different layout:
    it is used as-is and reported, not silently overridden.
    """
    pr = pg.rect
    header = None
    for dr in pg.get_drawings():
        r = dr["rect"]
        if dr.get("fill") is not None and r.y0 < 0.10 * pr.height and r.width > 0.5 * pr.width:
            header = max(header or 0.0, r.y1)
    rules = [dr["rect"] for dr in pg.get_drawings()
             if dr["rect"].width > 0.5 * pr.width and dr["rect"].height < 2.0]
    below = [r.y0 for r in rules if r.y0 > 0.85 * pr.height]
    return (snap(header, HEADER_FALLBACK, pg),
            snap(max(below) if below else None, FOOTER_FALLBACK, pg))


def snap(detected, calibrated, pg):
    if detected is None or abs(detected - calibrated) <= SNAP_PT:
        return calibrated
    print(f"!! p{pg.number + 1}: band detected at {detected:.4f} is more than "
          f"{SNAP_PT} pt off the calibrated {calibrated} - using the detected value")
    return detected


def logos(doc, pg, table, header_h, footer_y, gutter_xs=(), keep_unknown=False):
    """Logo marks with a brand resolved from the signature table.

    The header/footer exclusion is load-bearing, not tidiness: the masthead is a
    full-width filled banner ending ~9 pt above the first logo, so leaving it in
    lets the colour-blind cluster swallow the logo, blow past MAXW, and vanish.
    That bug silently emptied the top tier of every page it touched.
    """
    brands, exclude = table["brands"], set(table.get("exclude", []))
    out = []
    for im in pg.get_image_info(xrefs=True):
        b = im["bbox"]
        w, h = b[2] - b[0], b[3] - b[1]
        if not (MINW <= w <= MAXW and MINH <= h <= MAXH) or not at_column(b[0]):
            continue
        if b[1] < header_h - 5 or b[3] > footer_y:
            continue
        try:
            import hashlib
            sig = "img:" + hashlib.md5(doc.extract_image(im["xref"])["image"]).hexdigest()[:10]
        except Exception:
            continue
        # An explicitly excluded signature (a reviewed product photo) is dropped
        # even when unknown marks are being kept - otherwise the unknown-logo
        # guardrail re-flags every photo that was already ruled out.
        if sig in exclude or (not keep_unknown and sig not in brands):
            continue
        out.append({"brand": brands.get(sig, "?"), "sig": sig, "x": b[0], "y": b[1],
                    "w": w, "h": h})

    items = []
    for dr in pg.get_drawings():
        r, f = dr["rect"], dr.get("fill")
        if f is None:
            continue
        k = tuple(round(c, 3) for c in f)
        if k in FURNITURE or r.width < 2 or r.height < 2:
            continue
        if r.y1 <= header_h or r.y0 >= footer_y:
            continue
        items.append((r, k))
    def bbox(c):
        return (min(x[0].x0 for x in c), min(x[0].y0 for x in c),
                max(x[0].x1 for x in c), max(x[0].y1 for x in c))

    def joinable(a, b):
        ax0, ay0, ax1, ay1 = bbox(a)
        bx0, by0, bx1, by1 = bbox(b)
        # A cluster may not straddle a printed gutter. On folio 725 the right
        # column's Dixon mark merged with art ending just left of the gutter,
        # turning its 63x36 signature into 118x36 - unrecognised, so the section
        # read as logo-less. Columns are independent; the gutter is a barrier.
        if any(min(ax0, bx0) < g < max(ax1, bx1) for g in gutter_xs):
            return False
        gap_x = max(bx0 - ax1, ax0 - bx1)
        gap_y = max(by0 - ay1, ay0 - by1)
        return gap_x < 26 and gap_y < 12

    # One pass is not enough: elements are visited in y order, so a piece that
    # would bridge two halves of a mark can arrive after both halves have become
    # separate clusters, and they then never join. Nycoil's mark on folio 608 split
    # into a 13x18 "N" and a 37x20 remainder - both under the minimum logo width,
    # so the mark vanished entirely. Merge to a fixed point instead.
    clusters = [[it] for it in sorted(items, key=lambda t: (t[0].y0, t[0].x0))]
    changed = True
    while changed:
        changed = False
        for i in range(len(clusters)):
            if not clusters[i]:
                continue
            for j in range(i + 1, len(clusters)):
                if clusters[j] and joinable(clusters[i], clusters[j]):
                    clusters[i].extend(clusters[j])
                    clusters[j] = []
                    changed = True
    clusters = [c for c in clusters if c]
    for c in clusters:
        x0 = min(x[0].x0 for x in c); x1 = max(x[0].x1 for x in c)
        y0 = min(x[0].y0 for x in c); y1 = max(x[0].y1 for x in c)
        w, h = x1 - x0, y1 - y0
        if not (MINW <= w <= MAXW and MINH <= h <= MAXH) or not at_column(x0):
            continue
        cols = "+".join(f"{a:.2f},{b:.2f},{c2:.2f}" for a, b, c2 in sorted({k for _, k in c}))
        sig = f"vec[{cols}]:{round(w)}x{round(h)}"
        if sig in exclude or (not keep_unknown and sig not in brands):
            continue
        out.append({"brand": brands.get(sig, "?"), "sig": sig, "x": x0, "y": y0,
                    "w": w, "h": h})

    out.sort(key=lambda m: (m["y"], m["x"]))
    keep = []
    for m in out:
        if any(abs(k["x"] - m["x"]) < 14 and abs(k["y"] - m["y"]) < 14 for k in keep):
            continue
        keep.append(m)
    return keep


def rules_and_gutters(pg, header_h, footer_y):
    full, local, gutters = [], [], []
    for dr in pg.get_drawings():
        r = dr["rect"]
        if dr["type"] != "s":
            continue
        if r.height < 2.0 and r.width > 140 and header_h < r.y0 < footer_y - 1:
            (full if r.width > 400 else local).append(r)
        if r.width < 2.0 and r.height > 60:
            gutters.append(r)
    return full, local, gutters


def house_boxes(pg, lg, header_h, footer_y):
    out = []
    for dr in pg.get_drawings():
        r = dr["rect"]
        if not (r.width > 150 and r.height > 40 and dr["type"] in ("fs", "s")):
            continue
        if r.y0 <= header_h or r.y1 > footer_y + 2:
            continue
        if any(r.x0 - 2 <= m["x"] <= r.x1 and r.y0 - 2 <= m["y"] <= r.y1 for m in lg):
            continue  # a bordered box containing a supplier logo is not house content
        txt = pg.get_text("text", clip=r)
        if any(w in txt for w in HOUSE_WORDS):
            out.append({"rect": [r.x0, r.y0, r.x1, r.y1],
                        "label": " ".join(txt.split())[:70]})
    return out


# ---------------------------------------------------------------- region build
def derive_page(doc, pno, table, diag, carry):
    pg = doc[pno - 1]
    header_h, footer_y = bands(pg)
    W = pg.rect.width
    full, local, gutters = rules_and_gutters(pg, header_h, footer_y)

    # Snap near-identical gutter positions to one value. A page can print the
    # upper tier's gutter at x=299.25 and the lower tier's at x=299.00 (Donaldson
    # folio 635); the layout means one column boundary, but two values make two
    # tiers' left columns almost-but-not-quite identical, and the cell merge
    # (0.5 pt tolerance) then joins them into a rect that overlaps the neighbouring
    # column by 0.25 pt x 219 pt. The engine's no-overlap invariant catches it,
    # which is how this was found - but the fix belongs here.
    snapped = []
    for g in sorted({round(g.x0, 2) for g in gutters}):
        if snapped and abs(g - snapped[-1]) < 1.5:
            continue
        snapped.append(g)
    for g in gutters:
        for s in snapped:
            if abs(g.x0 - s) < 1.5:
                g.x0 = g.x1 = s
                break

    lg = logos(doc, pg, table, header_h, footer_y, snapped, keep_unknown=True)
    houses = house_boxes(pg, lg, header_h, footer_y)

    # Vertical cuts that apply across the whole width.
    cuts = {header_h, footer_y}
    for r in full:
        cuts.add(round(r.y0, 2))
    for h in houses:
        if h["rect"][2] - h["rect"][0] > 400:      # full-width house box
            cuts.add(round(h["rect"][1], 2))
    ys = sorted(cuts)
    tiers = [(ys[i], ys[i + 1]) for i in range(len(ys) - 1) if ys[i + 1] - ys[i] > MIN_CELL_H]

    cells = []
    for ty0, ty1 in tiers:
        gx = sorted({round(g.x0, 2) for g in gutters
                     if g.y0 < ty1 - 6 and g.y1 > ty0 + 6})
        xedges = [0.0] + gx + [W] if gx else [0.0, W]
        for i in range(len(xedges) - 1):
            cx0, cx1 = xedges[i], xedges[i + 1]
            sub = {ty0, ty1}
            for r in local:
                # A section rule spans its column and starts at the column's own
                # text margin. An inset rule is a TABLE border - folio 651 has ten
                # of them at x 416-562 inside a column starting at x 305, and
                # treating those as section boundaries shatters the column into
                # slivers that then inherit a brand and look authoritative.
                if not (ty0 < r.y0 < ty1):
                    continue
                col_w = cx1 - cx0
                starts_at_margin = any(abs(r.x0 - (cx0 + m)) < 9 for m in (35.6, 36.0, 40.5, 44.2, 0.0)) \
                    or abs(r.x0 - cx0) < 9
                if starts_at_margin and r.width > 0.6 * col_w and r.x1 <= cx1 + 6:
                    sub.add(round(r.y0, 2))
            for h in houses:                       # column-width house box top
                hx0, hx1, hy0 = h["rect"][0], h["rect"][2], h["rect"][1]
                if hx1 - hx0 <= 400 and cx0 - 6 <= hx0 and hx1 <= cx1 + 6 and ty0 < hy0 < ty1:
                    sub.add(round(hy0, 2))
            sy = sorted(sub)
            for j in range(len(sy) - 1):
                if sy[j + 1] - sy[j] > MIN_CELL_H:
                    cells.append({"rect": [cx0, sy[j], cx1, sy[j + 1]]})

    # Assign a brand to every cell.
    for c in cells:
        x0, y0, x1, y1 = c["rect"]
        hit = [h for h in houses
               if h["rect"][0] >= x0 - 6 and h["rect"][2] <= x1 + 6 and abs(h["rect"][1] - y0) < 8]
        if hit:
            c.update(brand="Applied (house)", billable=False, why=f"house box: {hit[0]['label']}")
            continue
        inside = [m for m in lg if x0 - 6 <= m["x"] < x1 and y0 - 6 <= m["y"] < y1]
        # An unidentified logo-shaped cluster sitting where a section heading's logo
        # sits means this cell's ownership is not established, even if another
        # recognised mark is also inside it. Windex's mark on folio 171 was rejected
        # by a size filter and its section was silently absorbed into fantastik's
        # region. Treat such a cell as unresolved rather than letting the recognised
        # brand take the space. Unknown clusters lower down are product photos.
        unknown_top = [m for m in lg if m["brand"] == "?" and x0 - 6 <= m["x"] < x1
                       and y0 - 6 <= m["y"] < y0 + 16]
        brands = sorted({m["brand"] for m in inside if m["brand"] != "?"})
        if unknown_top:
            c.update(brand="UNRESOLVED", billable=True,
                     why="AMBIGUOUS - an UNIDENTIFIED logo-shaped mark sits at the top of this "
                         "cell at " + ", ".join(f"({m['x']:.1f},{m['y']:.1f}) {m['sig']}"
                                                for m in unknown_top) +
                         (f"; a recognised {'/'.join(brands)} mark is also inside, but an "
                          f"unidentified logo means ownership is not established" if brands else "") +
                         ". Identify the mark and register its signature, then re-derive.")
            diag["unknown_logo"].append((pno, c["rect"], unknown_top[0]["sig"]))
            continue
        if len(brands) == 1:
            # Applied's own logo heading a product section makes it house content:
            # Applied owns the catalog, so it is not buying space in it.
            c.update(brand=brands[0], billable=not brands[0].startswith("Applied"),
                     why="logo " + ", ".join(f"{m['brand']}@({m['x']:.1f},{m['y']:.1f})" for m in inside))
        elif len(brands) > 1:
            c.update(brand="UNRESOLVED", billable=True,
                     why="MULTIPLE brands in one cell (a section rule was not found): " +
                         ", ".join(f"{m['brand']}@({m['x']:.1f},{m['y']:.1f})" for m in inside))
            diag["multi"].append((pno, c["rect"], brands))
        else:
            c["_orphan"] = True   # resolved after the page's cells are known

    # ---- resolve logo-less cells -------------------------------------------
    # Three rules, in order of how well the page's own evidence supports them.
    # Anything they cannot settle stays UNRESOLVED rather than being guessed.
    carried = carry.get("last_brand")
    marker = "Continued from previous page" in pg.get_text()
    for c in sorted([c for c in cells if c.get("_orphan")],
                    key=lambda c: (c["rect"][0], c["rect"][1])):
        x0, y0, x1, y1 = c["rect"]
        above = [m for m in lg if x0 - 6 <= m["x"] < x1 and m["y"] <= y0 + 2]
        below = [m for m in lg if x0 - 6 <= m["x"] < x1 and m["y"] > y1 - 2]
        # A: the catalog's own continuation marker, on the page's first cell.
        is_first = abs(y0 - header_h) < 1.0 and abs(x0) < 1.0
        if is_first and marker and carried:
            c.update(brand=carried, billable=True,
                     why=f"NO logo - page carries 'Continued from previous page.' and the "
                         f"previous page ended in {carried}; billed to the originating "
                         f"supplier per the continuation convention")
            diag["continued"].append((pno, c["rect"], carried))
            continue
        # B: nearest logo above, same column.
        if above:
            src = max(above, key=lambda m: m["y"])
            c.update(brand=src["brand"], billable=True,
                     why=f"NO logo in cell - inherited from {src['brand']}@"
                         f"({src['x']:.1f},{src['y']:.1f}) above in the same column")
            diag["inherited"].append((pno, c["rect"], src["brand"]))
            continue
        # C: reading-order predecessor (left column, then previous page) - but only
        # when this column carries no OTHER brand's logo below the cell. On folio
        # 725 the right column's top section has a Dixon logo directly beneath it
        # while the left column ends in Continental: the two signals disagree, so
        # guessing either way would be a silent billing decision.
        # House content is never a predecessor: an Applied callout box does not
        # "continue" into the next column, and inheriting it would move billable
        # space into the non-billable bucket.
        pred = None
        left = [d for d in cells if d.get("brand") and d["rect"][2] <= x0 + 1
                and d.get("billable") and d["brand"] != "UNRESOLVED"]
        if left:
            pred = max(left, key=lambda d: (d["rect"][0], d["rect"][1]))["brand"]
        elif carried:
            pred = carried
        competing = {m["brand"] for m in below} - {pred}
        if pred and not competing:
            c.update(brand=pred, billable=True,
                     why=f"NO logo in cell - inherited from {pred} as the preceding section "
                         f"in reading order; no other brand's logo appears below it in this "
                         f"column, so nothing contradicts the carry")
            diag["flow"].append((pno, c["rect"], pred))
            continue
        c.update(brand="UNRESOLVED", billable=True,
                 why="AMBIGUOUS - no logo in this cell, none above it in this column" +
                     (f", and a competing {'/'.join(sorted(competing))} logo sits below it "
                      f"while the preceding section in reading order is {pred}"
                      if competing else "") + ". Flagged for human review, not guessed.")
        diag["orphan"].append((pno, c["rect"]))

    # Remember what this page ended with, for the next page's continuation check.
    if cells:
        last = max((c for c in cells if c.get("billable") and c["brand"] != "UNRESOLVED"),
                   key=lambda c: (c["rect"][0], c["rect"][1]), default=None)
        if last:
            carry["last_brand"] = last["brand"]

    # Merge vertically adjacent same-brand cells within a column.
    merged = []
    for c in sorted(cells, key=lambda c: (c["rect"][0], c["rect"][1])):
        if merged:
            p = merged[-1]
            same_col = abs(p["rect"][0] - c["rect"][0]) < 0.5 and abs(p["rect"][2] - c["rect"][2]) < 0.5
            touching = abs(p["rect"][3] - c["rect"][1]) < 0.5
            if same_col and touching and p["brand"] == c["brand"] and p["billable"] == c["billable"]:
                p["rect"][3] = c["rect"][3]
                p["why"] += " | + " + c["why"]
                continue
        merged.append(c)
    return header_h, footer_y, merged


def dump_marks(pdf, brands_path):
    """Print every logo-shaped cluster THIS script finds, with its signature.

    Register signatures from here, never from a separate scanning script. Cluster
    boundaries depend on the exact merge rules (transitive closure, gutter
    barriers, the column-inset test), so a differently-written scanner produces
    differently-sized clusters and therefore different signatures. Registering
    those means the deriver never matches them and the section silently reads as
    logo-less: it cost a mis-registered Des-Case mark in one batch and the P&G
    Professional and Rubbermaid marks in the next.
    """
    table = json.load(open(brands_path))
    permissive = {"brands": {}, "exclude": []}
    doc = fitz.open(pdf)
    print(f"# {pdf}")
    for pno in range(1, doc.page_count + 1):
        pg = doc[pno - 1]
        header_h, footer_y = bands(pg)
        _, _, gutters = rules_and_gutters(pg, header_h, footer_y)
        gx = sorted({round(g.x0, 2) for g in gutters})
        for m in logos(doc, pg, permissive, header_h, footer_y, gx, keep_unknown=True):
            known = table["brands"].get(m["sig"])
            state = known or ("EXCLUDED" if m["sig"] in table.get("exclude", []) else "unknown")
            print(f"p{pno}\t({m['x']:.1f},{m['y']:.1f})\t{m['w']:.1f}x{m['h']:.1f}\t{state}\t{m['sig']}")


def main():
    if sys.argv[1] == "dump-marks":
        dump_marks(sys.argv[2], sys.argv[3])
        return
    pdf, brands_path, out_path = sys.argv[1], sys.argv[2], sys.argv[3]
    table = json.load(open(brands_path))
    doc = fitz.open(pdf)
    diag = defaultdict(list)
    carry = {}
    regions, metas = [], set()
    for pno in range(1, doc.page_count + 1):
        header_h, footer_y, cells = derive_page(doc, pno, table, diag, carry)
        metas.add((round(header_h, 2), round(footer_y, 2)))
        for c in cells:
            regions.append({"page": pno, "supplier": c["brand"],
                            "rect": [round(v, 2) for v in c["rect"]],
                            "billable": c["billable"], "section": "", "note": c["why"][:600]})
    hh, fy = sorted(metas)[0]
    if len(metas) > 1:
        print(f"!! pages disagree on bands: {sorted(metas)} - using {hh}/{fy}")
    meta = {"source_pdf": os.path.basename(pdf), "header_h": hh, "footer_y": fy,
            "derived_by": "scripts/derive_regions.py"}
    # Re-deriving a run must not wipe the descriptive provenance a human wrote on
    # it (supplier, printed_folios, basis, assembled_from). Those keys are how a
    # reviewer knows what the run is and why its boundaries are where they are, and
    # they cannot be recovered from the PDF. Keys this pass computes always win.
    if os.path.exists(out_path):
        prior = json.load(open(out_path)).get("meta", {})
        if prior.get("source_pdf", "").startswith(os.path.basename(pdf)):
            meta["source_pdf"] = prior["source_pdf"]  # keeps the "(reassembled)" tag
        # Preserve the prior key ORDER too, so re-deriving an unchanged run rewrites
        # the file byte-for-byte and `git diff` stays empty.
        merged = {k: meta.get(k, prior[k]) for k in prior}
        merged.update({k: v for k, v in meta.items() if k not in merged})
        meta = merged
    json.dump({"meta": meta, "regions": regions}, open(out_path, "w"), indent=1)
    print(f"{len(regions)} regions over {doc.page_count} pages -> {out_path}")
    tot = defaultdict(float)
    for r in regions:
        a = (r["rect"][2] - r["rect"][0]) * (r["rect"][3] - r["rect"][1])
        tot[r["supplier"]] += a
    band = doc[0].rect.width * (fy - hh)
    for s, a in sorted(tot.items(), key=lambda kv: -kv[1]):
        print(f"   {s:26} ~{a / band:7.3f}")
    for key, label in [("multi", "cells with MULTIPLE brands (a section rule was not found)"),
                       ("orphan", "AMBIGUOUS cells - flagged for human review"),
                       ("continued", "cells resolved by a 'Continued from previous page.' marker"),
                       ("unknown_logo", "cells blocked by an UNIDENTIFIED logo-shaped mark"),
                       ("inherited", "cells inheriting from a logo above in the same column"),
                       ("flow", "cells inheriting from the preceding section in reading order")]:
        if diag[key]:
            print(f"\n{len(diag[key])} {label}:")
            for e in diag[key][:40]:
                print(f"   p{e[0]} {e[1]}" + (f" {e[2]}" if len(e) > 2 else ""))


if __name__ == "__main__":
    main()
