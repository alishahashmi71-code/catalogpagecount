"""Rebuild a reassembled run's PDF from the manifest already in its regions.json.

Some suppliers arrive as several extracts that interleave in the printed book
(Danfoss came as four files covering 21 folios). Those runs are measured over a
single assembled PDF so that a folio appearing in two extracts is measured once,
and regions.json records where every assembled page came from under
meta.assembled_from.

Source PDFs are never committed (see .gitignore), so a fresh checkout has the
manifest but not the pages. This script puts the assembled PDF back:

    python3 scripts/assemble_run.py suppliers/danfoss <dir-holding-the-extracts>

Each rebuilt page is verified against the source page it claims to come from by
comparing page content (text plus drawing geometry), and the printed folio in the
footer is checked against the folio the manifest claims. A mismatch is fatal - a
silently mis-ordered assembly would move space between suppliers.
"""
import glob
import hashlib
import json
import os
import re
import sys

import fitz


def page_hash(pg):
    """Content fingerprint of one page: text plus drawing geometry.

    Same recipe as scripts/per_file_workbooks.py, so a hash is comparable
    across the two tools.
    """
    h = hashlib.sha256()
    h.update(pg.get_text().encode())
    for dr in pg.get_drawings():
        r = dr["rect"]
        h.update(repr((round(r.x0, 2), round(r.y0, 2), round(r.x1, 2),
                       round(r.y1, 2), dr.get("fill"))).encode())
    return h.hexdigest()[:16]


def printed_folio(pg):
    """The folio printed in the page footer, or None if it is not a bare number."""
    foot = pg.get_text("text", clip=fitz.Rect(0, 740, pg.rect.width, pg.rect.height))
    for tok in foot.split():
        if re.fullmatch(r"\d{1,4}", tok):
            return int(tok)
    return None


def find_source(src_dir, name):
    """Locate an extract by filename, allowing an upload's hash- prefix."""
    direct = os.path.join(src_dir, name)
    if os.path.exists(direct):
        return direct
    hits = sorted(set(glob.glob(os.path.join(src_dir, f"*-{name}"))))
    if len(hits) == 1:
        return hits[0]
    if len(hits) > 1:
        digests = {hashlib.md5(open(h, "rb").read()).hexdigest() for h in hits}
        if len(digests) == 1:
            return hits[0]
        raise SystemExit(f"!! {name}: {len(hits)} differing candidates in {src_dir}")
    raise SystemExit(f"!! {name}: not found in {src_dir}")


def main():
    run_dir, src_dir = sys.argv[1], sys.argv[2]
    spec = json.load(open(os.path.join(run_dir, "regions.json")))
    meta = spec["meta"]
    manifest = meta.get("assembled_from")
    if not manifest:
        raise SystemExit(f"!! {run_dir} is not a reassembled run")

    out_name = meta["source_pdf"].split(" (")[0]
    out = fitz.open()
    opened, problems = {}, []
    for entry in manifest:
        name, _, pspec = entry["source"].rpartition(" ")
        pno = int(pspec.lstrip("p"))
        path = find_source(src_dir, name)
        if path not in opened:
            opened[path] = fitz.open(path)
        doc = opened[path]
        if pno > doc.page_count:
            problems.append(f"p{entry['page']}: {name} has no page {pno}")
            continue
        out.insert_pdf(doc, from_page=pno - 1, to_page=pno - 1)
        got = printed_folio(doc[pno - 1])
        if got != entry["folio"]:
            problems.append(f"p{entry['page']}: manifest says folio {entry['folio']}, "
                            f"{name} p{pno} prints {got}")

    out_path = os.path.join(run_dir, out_name)
    out.save(out_path)

    # Every assembled page must be content-identical to the page it came from.
    check = fitz.open(out_path)
    if check.page_count != len(manifest):
        problems.append(f"assembled {check.page_count} pages, manifest has {len(manifest)}")
    for i, entry in enumerate(manifest):
        if i >= check.page_count:
            break
        name, _, pspec = entry["source"].rpartition(" ")
        src = opened[find_source(src_dir, name)][int(pspec.lstrip("p")) - 1]
        if page_hash(check[i]) != page_hash(src):
            problems.append(f"p{entry['page']}: content differs from {entry['source']}")

    if problems:
        for p in problems:
            print("  !! " + p)
        raise SystemExit(f"!! {out_path} failed verification - do not measure it")
    print(f"{out_path}: {check.page_count} pages, all verified against source "
          f"(content hash + printed folio)")


if __name__ == "__main__":
    main()
