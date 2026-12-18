import csv, sys, pathlib
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from content import ROWS
root = pathlib.Path(__file__).resolve().parent.parent
HEAD = ["Where on the page", "Text", "More text", "Link", "Code (don't change)"]

# CSV in the same shape Google Sheets publishes
with open(root / "build" / "content.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(HEAD)
    for r in ROWS:
        if len(r) == 1: w.writerow([r[0][3:], "", "", "", ""])
        else:
            label, code, text, more, link = r
            w.writerow([label, text, more, link, code])

wb = Workbook()
ws = wb.active; ws.title = "Website text"
navy, mauve = "0C266D", "9C4673"
thin = Side(style="thin", color="E3D6DD")
ws.append(HEAD)
for c in ws[1]:
    c.font = Font(name="Arial", bold=True, color="FFFFFF", size=11)
    c.fill = PatternFill("solid", fgColor=navy)
    c.alignment = Alignment(vertical="center", wrap_text=True)
ws.row_dimensions[1].height = 30
grey = PatternFill("solid", fgColor="F2F2F4")
for r in ROWS:
    if len(r) == 1:
        ws.append([r[0][3:].upper(), "", "", "", ""])
        row = ws.max_row
        for c in ws[row]:
            c.fill = PatternFill("solid", fgColor="F3E3EB")
            c.font = Font(name="Arial", bold=True, color=mauve, size=11)
        ws.row_dimensions[row].height = 26
        continue
    label, code, text, more, link = r
    ws.append([label, text, more, link, code])
    row = ws.max_row
    a, b, c_, d, e = ws[row]
    a.font = Font(name="Arial", color="5D5F70", size=10)
    b.font = Font(name="Arial", color="2B2E40", size=11)
    c_.font = Font(name="Arial", color="2B2E40", size=10)
    d.font = Font(name="Arial", color="1155CC", size=10)
    e.font = Font(name="Arial", color="A0A0A8", size=9)
    for cell in (a, b, c_, d, e):
        cell.alignment = Alignment(vertical="top", wrap_text=True)
        cell.border = Border(bottom=thin)
    # grey out the cells a row doesn't use
    uses_more = code in ("offer", "belief", "workshop", "piece", "contact.email", "contact.phone", "contact.web")
    uses_link = code in ("piece", "pd.btn", "leader.btn", "lens.btn", "lens.past")
    if not uses_more: c_.fill = grey
    if not uses_link: d.fill = grey
    e.fill = grey
    lines = max(1, len(text) // 70 + text.count("\n") * 2 + 1, len(more) // 45 + 1)
    ws.row_dimensions[row].height = min(400, 16 * lines + 6)
for col, wdt in zip("ABCDE", (34, 72, 48, 34, 16)):
    ws.column_dimensions[col].width = wdt
ws.freeze_panes = "B2"

g = wb.create_sheet("How to edit")
tips = [
 ("How to edit your website", True),
 ("", False),
 ("Change any white cell in the Website text tab. The website updates by itself, usually within 5 minutes.", False),
 ("Leave the grey cells and the Code column as they are. The website uses the code to know where each piece of text goes.", False),
 ("New paragraph inside a cell: press Ctrl + Enter (on a Mac, Cmd + Enter).", False),
 ("*Stars* around words: in the Are You Looking To boxes they become the handwritten script; in a heading they turn mauve.", False),
 ("WORDS IN CAPITALS in the Are You Looking To boxes appear in the small, spaced lettering.", False),
 ("[Square brackets] after a workshop title show a small label, like [New this year].", False),
 ("To hide a piece of text, empty its Text cell.", False),
 ("", False),
 ("Lists you can grow or shrink", True),
 ("Services, beliefs, workshops, Let’s Begin list items and Leadership Lens pieces can have more or fewer rows.", False),
 ("To add one: right-click a row number, choose Insert 1 row below, then copy the row above into it (including its code) and change the text.", False),
 ("To remove one: right-click its row number and choose Delete row.", False),
 ("Leadership Lens: the website shows the first 6 pieces, so put the newest at the top.", False),
 ("Keep exactly 9 Are You Looking To boxes; the layout is made for 9.", False),
 ("", False),
 ("If something looks wrong", True),
 ("Use File > Version history to see or restore an earlier version of this sheet.", False),
 ("If the sheet ever can’t be reached, the website shows the text it was built with, so it never goes blank.", False),
]
for t, bold in tips:
    g.append([t])
    g.cell(row=g.max_row, column=1).font = Font(name="Arial", size=13 if bold else 11, bold=bold, color=navy if bold else "2B2E40")
    g.cell(row=g.max_row, column=1).alignment = Alignment(wrap_text=True, vertical="top")
g.column_dimensions["A"].width = 110
wb.move_sheet("How to edit", offset=-1)
wb.active = 1
out = root / "Selengut-website-text.xlsx"
wb.save(out)
print("wrote", out, "and build/content.csv;", sum(1 for r in ROWS if len(r) > 1), "text rows")
