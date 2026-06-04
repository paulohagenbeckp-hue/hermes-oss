#!/usr/bin/env python3
"""
Pure Python (no external deps) minimal XLSX creator.
Used for the price table extractions in the Hermes OSS project.
MIT licensed as part of the repo.
"""
import csv
import zipfile
import os
from xml.sax.saxutils import escape
import sys

def create_minimal_xlsx(csv_path, out_xlsx, sheet_name="Data", title=None):
    with open(csv_path, 'r', encoding='utf-8') as f:
        rows = list(csv.DictReader(f))
    if not rows:
        print("No data")
        return
    headers = list(rows[0].keys())

    def cell(ref, val, is_header=False):
        if val is None:
            return f'<c r="{ref}"/>'
        try:
            num = float(str(val).replace('R$', '').replace('.', '').replace(',', '.').strip())
            return f'<c r="{ref}" t="n"><v>{num}</v></c>'
        except:
            return f'<c r="{ref}" t="str"><v>{escape(str(val))}</v></c>'

    sheet_rows = []
    # header row
    hcells = [cell(f"{chr(64+c)}{1}", h, True) for c, h in enumerate(headers, 1)]
    sheet_rows.append(f'<row r="1">{"".join(hcells)}</row>')
    for ri, row in enumerate(rows, 2):
        rcells = [cell(f"{chr(64+c)}{ri}", row.get(h, '')) for c, h in enumerate(headers, 1)]
        sheet_rows.append(f'<row r="{ri}">{"".join(rcells)}</row>')

    sheet_xml = f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">
  <sheetData>
    {''.join(sheet_rows)}
  </sheetData>
</worksheet>'''

    styles = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">
  <fonts count="2"><font><sz val="11"/><name val="Arial"/></font><font><b/><sz val="11"/><name val="Arial"/></font></fonts>
  <fills count="2"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="solid"><fgColor rgb="2E3192"/></patternFill></fill></fills>
  <borders count="1"><border><left/><right/><top/><bottom/><diagonal/></border></borders>
  <cellXfs count="2"><xf numFmtId="0" fontId="1" fillId="1" borderId="0" applyFont="1" applyFill="1"/><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellXfs>
</styleSheet>'''

    wb = f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">
  <sheets><sheet name="{sheet_name}" sheetId="1" r:id="rId1"/></sheets>
</workbook>'''

    rels = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet1.xml"/>
  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>
</Relationships>'''

    ct = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>
  <Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>
  <Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>
</Types>'''

    root = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/>
</Relationships>'''

    with zipfile.ZipFile(out_xlsx, 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr('[Content_Types].xml', ct)
        z.writestr('_rels/.rels', root)
        z.writestr('xl/_rels/workbook.xml.rels', rels)
        z.writestr('xl/workbook.xml', wb)
        z.writestr('xl/styles.xml', styles)
        z.writestr('xl/worksheets/sheet1.xml', sheet_xml)

    print(f"Created {out_xlsx}")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python create_xlsx.py input.csv output.xlsx [sheet_name]")
        sys.exit(1)
    create_minimal_xlsx(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv)>3 else "Data")
