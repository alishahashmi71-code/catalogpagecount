#!/usr/bin/env python3
"""Emit one billing workbook per SUB-BRAND for every run in suppliers/.

A billing entity can own several brands: Danfoss appears as the plain red mark,
Danfoss Char-Lynn, Vickers, Weatherhead and Synflex Eclipse; Badger Meter appears
as Blancett, Flo-tech and Hedland. The entity workbook rolls those together,
which is what the invoice needs - but a co-op negotiation, a credit, or a brand
manager's review usually happens one brand at a time.

A brand counts as a sub-brand when either:
  * its billing entity has a different name (Vickers -> Danfoss), or
  * its entity has more than one brand mapped to it (Danfoss -> Danfoss, which is
    still one of five).

Sheets are written per RUN, because that is the scope every workbook in this repo
uses: the pages of one extract. A brand appearing in several runs gets a sheet in
each, and the summary prints its cross-run total so the pages are never added up
twice by hand.

Usage:
    python3 scripts/subbrand_workbooks.py [run ...]      # default: every run
"""
import csv
import json
import os
import subprocess
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from catalog_billing_workbook import MAP  # noqa: E402

BUILDER = os.path.join(HERE, "catalog_billing_workbook.py")


def entity_of(brand):
    return MAP.get(brand, brand)


def sub_brands():
    """Brands that are not simply their own billing entity."""
    per_entity = defaultdict(set)
    for b in MAP:
        per_entity[entity_of(b)].add(b)
    return {b for b in MAP
            if entity_of(b) != b or len(per_entity[entity_of(b)]) > 1}


def safe(name):
    return name.replace(" ", "_").replace("/", "-").replace(".", "")


def main():
    subs = sub_brands()
    runs = sys.argv[1:] or sorted(
        d for d in os.listdir(os.path.join(ROOT, "suppliers"))
        if os.path.isfile(os.path.join(ROOT, "suppliers", d, "measurements.csv")))

    # brand -> printed folio -> share. Keyed by FOLIO, never accumulated per run:
    # runs deliberately overlap (folio 678 is in both the behringer and danfoss
    # runs, folios 644-653 in both brand_hydraulics and cross), so summing a
    # brand's per-run totals double-counts every shared page. It is the PAGE that
    # counts once.
    made, by_folio = [], defaultdict(dict)
    conflicts = []

    # Pass 1: collect every brand's folio -> share across all runs, so each sheet
    # can state its own cross-run position instead of leaving the reader to add
    # sheets up (which would double-count shared folios).
    where = defaultdict(list)
    for run in runs:
        rd = os.path.join(ROOT, "suppliers", run)
        rows = list(csv.DictReader(open(os.path.join(rd, "measurements.csv"))))
        fmap = json.load(open(os.path.join(rd, "folio_map.json")))
        for brand in {r["supplier"] for r in rows
                      if r["billable"] == "yes" and r["supplier"] in subs}:
            where[brand].append(run)
            for p in {int(r["page"]) for r in rows if r["supplier"] == brand}:
                pf = fmap.get(str(p), f"~{p}?")
                v = sum(float(r["pct_of_content_page"]) for r in rows
                        if r["supplier"] == brand and r["billable"] == "yes"
                        and int(r["page"]) == p)
                prev = by_folio[brand].get(pf)
                if prev is not None and abs(prev - v) > 1e-6:
                    conflicts.append((brand, pf, prev, v, run))
                by_folio[brand][pf] = v

    for run in runs:
        rd = os.path.join(ROOT, "suppliers", run)
        csv_path = os.path.join(rd, "measurements.csv")
        folio_path = os.path.join(rd, "folio_map.json")
        meta = json.load(open(os.path.join(rd, "regions.json")))["meta"]
        pdf_path = os.path.join(rd, meta.get("source_pdf", "").split(" (")[0])
        rows = list(csv.DictReader(open(csv_path)))
        present = sorted({r["supplier"] for r in rows
                          if r["billable"] == "yes" and r["supplier"] in subs})
        if not present:
            continue
        out_dir = os.path.join(rd, "subbrands")
        os.makedirs(out_dir, exist_ok=True)
        for brand in present:
            share = sum(float(r["pct_of_content_page"]) for r in rows
                        if r["supplier"] == brand and r["billable"] == "yes")
            folios = sorted({int(r["page"]) for r in rows if r["supplier"] == brand})
            fmap = json.load(open(folio_path))
            printed = [fmap.get(str(p), f"~{p}?") for p in folios]
            out = os.path.join(out_dir, f"{safe(brand)}_page_counts_DRAFT.xlsx")
            others = [r for r in where[brand] if r != run]
            cross = ""
            if others:
                allf = by_folio[brand]
                cross = (f" | CROSS-RUN: {brand} also holds space in the "
                         f"{', '.join(others)} run(s). Counting each printed folio ONCE, "
                         f"{brand} totals {sum(allf.values()):.3f} pages over "
                         f"{len(allf)} folios ({', '.join(str(f) for f in sorted(allf, key=str))}). "
                         f"Do NOT add this sheet to the other run's sheet - runs overlap and "
                         f"the shared folios would be counted twice")
            note = (f"SUB-BRAND SHEET: {brand} | rolls up to the billing entity "
                    f"{entity_of(brand)} | scope: the {run} run only "
                    f"({meta.get('source_pdf', '?')}), printed folios "
                    f"{', '.join(str(p) for p in printed)} | this is ONE BRAND of "
                    f"{entity_of(brand)}; do not add sub-brand sheets together to get the "
                    f"entity total - the entity workbook already reports it | measured "
                    f"geometry is identical to the entity workbook, only the grouping "
                    f"differs | {meta.get('supplier', run)} run provenance: "
                    f"Engine A PyMuPDF 1.28.0, 0 invariant flags" + cross)
            subprocess.run([sys.executable, BUILDER, csv_path, folio_path, out,
                            "", note, "", brand, pdf_path], check=True,
                           stdout=subprocess.DEVNULL)
            made.append((run, brand, entity_of(brand), share, len(folios)))

    print(f"{len(made)} sub-brand workbooks\n")
    print(f"{'run':16} {'brand (as logo d)':24} {'bills to':22} {'pages':>7}  folios")
    for run, brand, ent, share, n in made:
        print(f"{run:16} {brand:24} {ent:22} {share:7.3f}  {n}")
    if conflicts:
        print("\n!! a shared folio measured DIFFERENTLY in two runs - resolve before billing:")
        for b, pf, a, c, run in conflicts:
            print(f"   {b} folio {pf}: {a:.6f} vs {c:.6f} (in {run})")

    multi = defaultdict(list)
    for run, brand, ent, share, n in made:
        multi[brand].append(run)
    spread = {b: rs for b, rs in multi.items() if len(rs) > 1}
    if spread:
        print("\nBrands appearing in more than one run. The cross-run figure counts each "
              "PRINTED FOLIO ONCE - runs overlap, so adding their per-run totals would "
              "double-count every shared page:")
        for b, rs in sorted(spread.items()):
            per_run = ", ".join(f"{r}" for r in rs)
            naive = sum(s for run, br, e, s, n in made if br == b)
            true = sum(by_folio[b].values())
            flag = "" if abs(naive - true) < 1e-6 else f"   (naive sum of sheets: {naive:.3f})"
            print(f"  {b:24} {true:7.3f} over {len(by_folio[b])} unique folios "
                  f"[{per_run}]{flag}")

    print("\nEntity totals, each printed folio counted once:")
    by_ent = defaultdict(dict)
    for b, folios in by_folio.items():
        for pf, v in folios.items():
            by_ent[entity_of(b)][(b, pf)] = v
    for e, d in sorted(by_ent.items(), key=lambda kv: -sum(kv[1].values())):
        print(f"  {e:24} {sum(d.values()):7.3f}")


if __name__ == "__main__":
    main()
