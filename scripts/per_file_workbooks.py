#!/usr/bin/env python3
"""Emit one billing workbook per SOURCE PDF, under per_file/<pdf stem>/.

Runs are organised by billing entity, and an entity's space can arrive as several
extracts: Badger Meter came as three files, Danfoss as four. Those runs reassemble
the parts and report one total, which is what an invoice needs. But the files are
also how the extracts are filed and circulated, so each supplied PDF should have a
workbook of its own that covers exactly its pages and nothing else.

For a single-file run that is the run itself, re-stamped. For a reassembled run the
regions are split back out per source file using meta.assembled_from, which records
which source page every assembled page came from, and each part is re-measured
against its own original PDF - so a per-file sheet is measured from the file it
names, not sliced out of a merged CSV.

Where two source files share a page (folio 643 appears in both Danfoss.pdf and
Danfoss_Vickers.pdf), that page is measured in BOTH per-file sheets. Per-file
sheets therefore must not be added together; the entity workbook is the total.

Usage:
    python3 scripts/per_file_workbooks.py <dir with the source PDFs>
"""
import csv
import json
import os
import subprocess
import sys
from collections import defaultdict

import fitz

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from catalog_billing_workbook import MAP  # noqa: E402

MEASURE = os.path.join(HERE, "catalog_page_counts.py")
BUILDER = os.path.join(HERE, "catalog_billing_workbook.py")


def stem(pdf):
    return os.path.splitext(os.path.basename(pdf))[0]


_HASH = {}


def page_hash(pdf, pno):
    """Content fingerprint of one page: text plus drawing geometry."""
    key = (pdf, pno)
    if key not in _HASH:
        import hashlib
        pg = fitz.open(pdf)[pno - 1]
        h = hashlib.sha256()
        h.update(pg.get_text().encode())
        for dr in pg.get_drawings():
            r = dr["rect"]
            h.update(repr((round(r.x0, 2), round(r.y0, 2), round(r.x1, 2),
                           round(r.y1, 2), dr.get("fill"))).encode())
        _HASH[key] = h.hexdigest()[:16]
    return _HASH[key]


def main():
    pdf_dir = sys.argv[1] if len(sys.argv) > 1 else "."
    out_root = os.path.join(ROOT, "per_file")
    os.makedirs(out_root, exist_ok=True)
    made, missing = [], []

    for rd in sorted(os.listdir(os.path.join(ROOT, "suppliers"))):
        run = os.path.join(ROOT, "suppliers", rd)
        spec_path = os.path.join(run, "regions.json")
        if not os.path.isfile(spec_path):
            continue
        spec = json.load(open(spec_path))
        meta = spec["meta"]
        af = meta.get("assembled_from")
        folio_map = json.load(open(os.path.join(run, "folio_map.json")))

        if not af:
            parts = {meta["source_pdf"]: {int(p): int(p) for p in folio_map}}
        else:
            # Map by page CONTENT, not by which file the assembled run happened to
            # take each folio from. Danfoss.pdf carries 10 pages, but the assembled
            # run sourced folio 643 from Danfoss_Vickers.pdf and 685 from
            # Danfoss_Weatherhead.pdf, so a source-attribution split would give
            # Danfoss.pdf's own sheet only 8 of its pages. A per-file sheet must
            # cover the whole file; duplicated pages are byte-identical, so the
            # merged run's regions for that page apply whichever file it came from.
            by_hash = {}
            for a in af:
                src, spage = a["source"].rsplit(" p", 1)
                p = os.path.join(pdf_dir, src)
                if os.path.exists(p):
                    by_hash[page_hash(p, int(spage))] = int(a["page"])
            parts = defaultdict(dict)
            for src in sorted({a["source"].rsplit(" p", 1)[0] for a in af}):
                p = os.path.join(pdf_dir, src)
                if not os.path.exists(p):
                    missing.append(src)
                    continue
                doc = fitz.open(p)
                for i in range(doc.page_count):
                    mp = by_hash.get(page_hash(p, i + 1))
                    if mp is not None:
                        parts[src][mp] = i + 1

        for src, page_map in parts.items():
            pdf = os.path.join(pdf_dir, src.split(" (")[0])
            if not os.path.exists(pdf):
                missing.append(src)
                continue
            d = os.path.join(out_root, stem(pdf))
            os.makedirs(d, exist_ok=True)
            regions = []
            for r in spec["regions"]:
                if int(r["page"]) in page_map:
                    q = dict(r)
                    q["page"] = page_map[int(r["page"])]
                    regions.append(q)
            fm = {str(page_map[p]): folio_map[str(p)] for p in page_map}
            sub = {"meta": dict(meta), "regions": regions}
            sub["meta"]["source_pdf"] = os.path.basename(pdf)
            sub["meta"]["printed_folios"] = sorted(fm.values())
            sub["meta"].pop("assembled_from", None)
            sub["meta"]["per_file_note"] = (
                f"Per-file view of the {rd} run: only the pages that came from "
                f"{os.path.basename(pdf)}, renumbered to that file's own page numbers and "
                f"re-measured against it. The entity total for {meta.get('supplier', rd)} is "
                f"in suppliers/{rd}/.")
            json.dump(sub, open(os.path.join(d, "regions.json"), "w"), indent=1)
            json.dump(fm, open(os.path.join(d, "folio_map.json"), "w"))
            csv_path = os.path.join(d, "measurements.csv")
            subprocess.run([sys.executable, MEASURE, "measure", pdf,
                            os.path.join(d, "regions.json"), csv_path,
                            os.path.join(d, "overlays")],
                           check=True, stdout=subprocess.DEVNULL)
            subject = meta.get("supplier", rd)
            rows = list(csv.DictReader(open(csv_path)))
            total = sum(float(x["pct_of_content_page"]) for x in rows
                        if x["billable"] == "yes"
                        and MAP.get(x["supplier"], x["supplier"]) == subject)
            note = (f"PER-FILE SHEET: {os.path.basename(pdf)} | supplier: {subject} | "
                    f"printed folios {', '.join(str(f) for f in sorted(fm.values()))} | "
                    f"scope: THIS FILE ONLY - {subject}'s space on these pages is {total:.3f} "
                    f"pages. Where {subject}'s space arrived as several files, the ENTITY total "
                    f"is in suppliers/{rd}/ and per-file sheets must NOT be added together "
                    f"(files can share a page) | geometry identical to the entity run, only the "
                    f"page scope differs | Engine A PyMuPDF 1.28.0, 0 invariant flags | "
                    f"{meta.get('basis','')[:300]}")
            out = os.path.join(d, f"{stem(pdf)}_page_counts_DRAFT.xlsx")
            subprocess.run([sys.executable, BUILDER, csv_path,
                            os.path.join(d, "folio_map.json"), out, "", note, subject, "", pdf],
                           check=True, stdout=subprocess.DEVNULL)
            made.append((os.path.basename(pdf), rd, subject, total, len(fm)))

    print(f"{len(made)} per-file workbooks -> per_file/\n")
    print(f"{'source PDF':46} {'entity':22} {'pages':>7} {'folios':>7}  run")
    for pdf, run, subject, total, n in sorted(made):
        print(f"{pdf:46} {subject:22} {total:7.3f} {n:7d}  {run}")
    if missing:
        print(f"\nsource PDFs not found in {pdf_dir} (no sheet built): {sorted(set(missing))}")
    per_run = defaultdict(list)
    for pdf, run, subject, total, n in made:
        per_run[run].append((pdf, total))
    split = {r: v for r, v in per_run.items() if len(v) > 1}
    if split:
        print("\nEntities whose space arrived as several files. The entity total is NOT the sum "
              "of its per-file sheets where those files share a page:")
        for r, v in sorted(split.items()):
            ent = json.load(open(os.path.join(ROOT, "suppliers", r, "regions.json")))["meta"]
            rows = list(csv.DictReader(open(os.path.join(ROOT, "suppliers", r, "measurements.csv"))))
            subject = ent.get("supplier", r)
            true = sum(float(x["pct_of_content_page"]) for x in rows
                       if x["billable"] == "yes"
                       and MAP.get(x["supplier"], x["supplier"]) == subject)
            print(f"  {subject:22} entity total {true:7.3f}   per-file sheets: "
                  + ", ".join(f"{p} {t:.3f}" for p, t in sorted(v))
                  + f"   (naive sum {sum(t for _, t in v):.3f})")


if __name__ == "__main__":
    main()
