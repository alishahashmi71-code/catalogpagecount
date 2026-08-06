#!/usr/bin/env python3
"""Minimal .xlsx writer - standard library only, no openpyxl.

The billing workbook is the actual deliverable, so it must not depend on a
package a locked-down environment might refuse to install.

Supports what the billing workbook needs: multiple sheets, string/number cells,
bold + italic + font size + font colour, cell background fill, column widths,
frozen panes.

    wb = Workbook()
    sh = wb.add_sheet("Page Counts")
    sh.set_widths([40, 12, 30])
    sh.freeze(row=2)
    sh.row(["Supplier", "Pages"], style=Style(bold=True, bg="D9D9D9"))
    wb.save("out.xlsx")
"""

import zipfile
from xml.sax.saxutils import escape


class Style:
    __slots__ = ("bold", "italic", "size", "color", "bg", "align", "fmt")

    def __init__(self, bold=False, italic=False, size=11, color=None, bg=None,
                 align=None, fmt=None):
        self.bold = bold
        self.italic = italic
        self.size = size
        self.color = color   # "RRGGBB"
        self.bg = bg         # "RRGGBB"
        self.align = align   # "left" | "center" | "right"
        self.fmt = fmt       # number format code, e.g. "0.000"

    def key(self):
        return (self.bold, self.italic, self.size, self.color, self.bg, self.align, self.fmt)


DEFAULT = Style()


class Sheet:
    def __init__(self, name):
        self.name = name
        self.rows = []
        self.widths = []
        self.freeze_row = 0

    def row(self, values, style=None, styles=None):
        """Append a row. `style` applies to every cell; `styles` overrides per cell."""
        cells = []
        for i, v in enumerate(values):
            st = None
            if styles and i < len(styles) and styles[i] is not None:
                st = styles[i]
            elif style is not None:
                st = style
            cells.append((v, st or DEFAULT))
        self.rows.append(cells)

    def blank(self, n=1):
        for _ in range(n):
            self.rows.append([])

    def set_widths(self, widths):
        self.widths = list(widths)

    def freeze(self, row=0):
        self.freeze_row = row


def _col_name(idx):
    name = ""
    idx += 1
    while idx:
        idx, rem = divmod(idx - 1, 26)
        name = chr(65 + rem) + name
    return name


class Workbook:
    def __init__(self):
        self.sheets = []

    def add_sheet(self, name):
        # Excel sheet names: max 31 chars, no []:*?/\
        safe = "".join(c for c in name if c not in "[]:*?/\\")[:31]
        sh = Sheet(safe)
        self.sheets.append(sh)
        return sh

    # ---- style table -----------------------------------------------------
    def _collect_styles(self):
        seen, styles = {}, []
        for sh in self.sheets:
            for row in sh.rows:
                for _, st in row:
                    k = st.key()
                    if k not in seen:
                        seen[k] = len(styles)
                        styles.append(st)
        if not styles:
            seen[DEFAULT.key()] = 0
            styles.append(DEFAULT)
        return seen, styles

    def _styles_xml(self, styles):
        fonts, fills, xfs = [], [], []
        numfmts, numfmt_ids = [], {}

        # Fill 0 and 1 are reserved by the format (none / gray125).
        fill_index = {None: 0}
        for st in styles:
            if st.bg and st.bg not in fill_index:
                fill_index[st.bg] = 2 + len(fills)
                fills.append(st.bg)

        for st in styles:
            attrs = f'<sz val="{st.size}"/><name val="Calibri"/>'
            if st.bold:
                attrs = "<b/>" + attrs
            if st.italic:
                attrs = "<i/>" + attrs
            if st.color:
                attrs += f'<color rgb="FF{st.color}"/>'
            fonts.append(f"<font>{attrs}</font>")

            if st.fmt:
                if st.fmt not in numfmt_ids:
                    numfmt_ids[st.fmt] = 164 + len(numfmts)
                    numfmts.append(st.fmt)

        parts = ['<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                 '<styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">']
        if numfmts:
            parts.append(f'<numFmts count="{len(numfmts)}">')
            for f in numfmts:
                parts.append(f'<numFmt numFmtId="{numfmt_ids[f]}" formatCode="{escape(f)}"/>')
            parts.append("</numFmts>")

        parts.append(f'<fonts count="{len(fonts)}">' + "".join(fonts) + "</fonts>")

        parts.append(f'<fills count="{2 + len(fills)}">'
                     '<fill><patternFill patternType="none"/></fill>'
                     '<fill><patternFill patternType="gray125"/></fill>')
        for bg in fills:
            parts.append(f'<fill><patternFill patternType="solid">'
                         f'<fgColor rgb="FF{bg}"/><bgColor indexed="64"/></patternFill></fill>')
        parts.append("</fills>")

        parts.append('<borders count="1"><border><left/><right/><top/><bottom/>'
                     "<diagonal/></border></borders>")
        parts.append('<cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" '
                     'borderId="0"/></cellStyleXfs>')

        for i, st in enumerate(styles):
            nf = numfmt_ids.get(st.fmt, 0) if st.fmt else 0
            xf = (f'<xf numFmtId="{nf}" fontId="{i}" fillId="{fill_index.get(st.bg, 0)}" '
                  f'borderId="0" applyFont="1"')
            if st.bg:
                xf += ' applyFill="1"'
            if nf:
                xf += ' applyNumberFormat="1"'
            if st.align:
                xf += f' applyAlignment="1"><alignment horizontal="{st.align}" wrapText="1"/></xf>'
            else:
                xf += "/>"
            xfs.append(xf)
        parts.append(f'<cellXfs count="{len(xfs)}">' + "".join(xfs) + "</cellXfs>")
        parts.append("</styleSheet>")
        return "".join(parts)

    def _sheet_xml(self, sheet, style_ids):
        parts = ['<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                 '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">']
        if sheet.freeze_row:
            parts.append(f'<sheetViews><sheetView workbookViewId="0">'
                         f'<pane ySplit="{sheet.freeze_row}" topLeftCell="A{sheet.freeze_row + 1}" '
                         f'activePane="bottomLeft" state="frozen"/></sheetView></sheetViews>')
        if sheet.widths:
            parts.append("<cols>")
            for i, w in enumerate(sheet.widths):
                parts.append(f'<col min="{i + 1}" max="{i + 1}" width="{w}" customWidth="1"/>')
            parts.append("</cols>")
        parts.append("<sheetData>")
        for r, row in enumerate(sheet.rows, start=1):
            if not row:
                continue
            parts.append(f'<row r="{r}">')
            for c, (val, st) in enumerate(row):
                if val is None or val == "":
                    continue
                ref = f"{_col_name(c)}{r}"
                sid = style_ids[st.key()]
                if isinstance(val, bool):
                    val = str(val)
                if isinstance(val, (int, float)):
                    parts.append(f'<c r="{ref}" s="{sid}"><v>{val}</v></c>')
                else:
                    parts.append(f'<c r="{ref}" s="{sid}" t="inlineStr">'
                                 f"<is><t xml:space=\"preserve\">{escape(str(val))}</t></is></c>")
            parts.append("</row>")
        parts.append("</sheetData></worksheet>")
        return "".join(parts)

    def save(self, path):
        style_ids, styles = self._collect_styles()
        n = len(self.sheets)

        content_types = ['<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                         '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
                         '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
                         '<Default Extension="xml" ContentType="application/xml"/>'
                         '<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>'
                         '<Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>']
        for i in range(n):
            content_types.append(f'<Override PartName="/xl/worksheets/sheet{i + 1}.xml" '
                                 'ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>')
        content_types.append("</Types>")

        sheets_xml = "".join(
            f'<sheet name="{escape(sh.name)}" sheetId="{i + 1}" r:id="rId{i + 1}"/>'
            for i, sh in enumerate(self.sheets))
        workbook = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                    '<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" '
                    'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
                    f"<sheets>{sheets_xml}</sheets></workbook>")

        rels = "".join(
            f'<Relationship Id="rId{i + 1}" Type="http://schemas.openxmlformats.org/'
            f'officeDocument/2006/relationships/worksheet" Target="worksheets/sheet{i + 1}.xml"/>'
            for i in range(n))
        wb_rels = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                   '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                   f'{rels}<Relationship Id="rId{n + 1}" Type="http://schemas.openxmlformats.org/'
                   'officeDocument/2006/relationships/styles" Target="styles.xml"/></Relationships>')

        root_rels = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                     '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                     '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/'
                     '2006/relationships/officeDocument" Target="xl/workbook.xml"/></Relationships>')

        with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
            z.writestr("[Content_Types].xml", "".join(content_types))
            z.writestr("_rels/.rels", root_rels)
            z.writestr("xl/workbook.xml", workbook)
            z.writestr("xl/_rels/workbook.xml.rels", wb_rels)
            z.writestr("xl/styles.xml", self._styles_xml(styles))
            for i, sh in enumerate(self.sheets):
                z.writestr(f"xl/worksheets/sheet{i + 1}.xml", self._sheet_xml(sh, style_ids))
        return path
