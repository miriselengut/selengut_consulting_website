"""Write the website text as a Word file, laid out the way the Google Doc must be.

Usage: python3 build/make_copy_doc.py OUT.docx
The owner uploads it to Google Drive once, saves it as a Google Doc and publishes
it to the web. From then on the Doc is where the text is edited (see site_copy.py).
"""
import sys

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.shared import Pt, RGBColor

import site_copy as sc

NAVY = RGBColor(0x19, 0x2F, 0x59)
ROSE = RGBColor(0xA4, 0x54, 0x70)
GREY = RGBColor(0x6B, 0x6F, 0x80)

HOW = [
    "Change the text under each small heading. About an hour later the website shows your change.",
    "Keep every heading exactly as it is. If a heading is renamed, moved or deleted, or a box is left "
    "empty, the website keeps its last version and nothing breaks.",
    "Italic stays italic on the website. In the Opening title, the italic words go on the second line. "
    "In the Leader Within label, bold words appear in the rose badge.",
    "Tables: keep the first row (the column names). Boxes must stay 9 rows, Four services 4, Beliefs 4, "
    "Menu words 6 and Buttons 2. You can add or remove rows in Workshops and Issues. A new workshop "
    "shows without a drawing until one is made for it.",
    "Where the buttons lead, the email address, the pictures and the design stay as they are. "
    "To change those, ask whoever looks after the website.",
]

TIPS = {
    ("hero", "title"): "The italic words go on the second line.",
    ("goals", "tiles"): "Keep 9 rows. The second column shows in script.",
    ("help", "big"): "This paragraph shows larger and bold. Italic words stand out in rose.",
    ("leader", "label"): "Bold words appear in the rose badge.",
    ("lens", "title"): "The last word shows in rose.",
    ("pd", "workshops"): "Add or remove rows as needed.",
    ("lens", "issues"): "Add a row for each new issue, with its web address.",
    ("menu", "items"): "Change only the second column. Keep 6 rows, in this order.",
}


def runs_para(doc, runs):
    p = doc.add_paragraph()
    for text, style in runs:
        r = p.add_run(text)
        r.italic = style == "i"
        r.bold = style == "b"
    return p


def table(doc, cols, rows):
    t = doc.add_table(rows=1, cols=len(cols))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.LEFT
    for cell, name in zip(t.rows[0].cells, cols):
        cell.text = ""
        r = cell.paragraphs[0].add_run(name)
        r.bold = True
        r.font.color.rgb = GREY
    for row in rows:
        cells = t.add_row().cells
        for cell, text in zip(cells, row):
            cell.text = text
    doc.add_paragraph()


def main(out):
    c = sc.load()
    doc = Document()
    st = doc.styles["Normal"]
    st.font.name = "Arial"
    st.font.size = Pt(11)
    for name, size, colour in (("Heading 1", 18, NAVY), ("Heading 2", 12, ROSE)):
        h = doc.styles[name]
        h.font.size = Pt(size)
        h.font.color.rgb = colour
        h.font.name = "Arial"
    doc.add_heading("Selengut Consulting website text", 0)
    p = doc.add_paragraph()
    p.add_run("How this works").bold = True
    for line in HOW:
        doc.add_paragraph(line, style="List Bullet")
    for sec_title, skey, items in sc.SPEC:
        doc.add_heading(sec_title, 1)
        for title, key, kind, opt in items:
            tip = TIPS.get((skey, key))
            doc.add_heading(title + (f" ({tip})" if tip else ""), 2)
            v = c[skey][key]
            if kind == "text":
                doc.add_paragraph(v)
            elif kind == "rich":
                runs_para(doc, v)
            elif kind == "paras":
                for x in v:
                    doc.add_paragraph(x)
            elif kind == "list":
                for x in v:
                    doc.add_paragraph(x, style="List Bullet")
            elif skey == "menu":
                table(doc, opt["cols"], [[a, b] for a, b in zip(sc.MENU_TARGETS, v)])
            else:
                table(doc, opt["cols"], v)
    doc.save(out)
    print("make_copy_doc: wrote", out)


if __name__ == "__main__":
    main(sys.argv[1])
