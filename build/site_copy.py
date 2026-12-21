"""The homepage text, kept apart from the design so the owner can edit it in a Google Doc.

build/site-copy.json holds every piece of text on the page. make_live_v3.py builds
the page and then puts this text in (apply). With --doc it first reads the owner's
published Google Doc (address in build/doc-address.txt), checks it, and saves it to
site-copy.json. If anything in the Doc cannot be read, nothing changes.

The Doc's layout: a Heading 1 for each part of the page, a Heading 2 for each piece
of text, and the text (or a table, or a list) under it. Text before the first
Heading 1 is instructions and is ignored, and so are (tips in brackets) in headings
and any part of the Doc the page no longer uses (such as the old Top banner).
Italic and bold are kept where the page uses them. make_copy_doc.py writes the first version of the Doc as a Word file.
"""
import html as htmllib
import json
import pathlib
import re
import urllib.parse
import urllib.request
from html.parser import HTMLParser

ROOT = pathlib.Path(__file__).resolve().parent.parent
COPY_FILE = ROOT / "build" / "site-copy.json"
DOC_ADDRESS = ROOT / "build" / "doc-address.txt"

# (Heading 1, key, [(Heading 2, key, kind, options)])
# kinds: text (one paragraph), rich (one paragraph, italic/bold kept),
# paras (one or more paragraphs), parasbold (paragraphs; one that is bold all the
# way through is kept as {"bold": text} and shows large), list (bullets), table (rows; first row is the
# column names). options: rows = exact number of rows, cols = column names.
SPEC = [
    ("Search results", "search", [
        ("Page title", "title", "text", {}),
        ("Short description", "description", "text", {})]),
    ("Menu", "menu", [
        ("Menu words", "items", "table", {"rows": 6, "cols": ["Goes to", "Menu word"]})]),
    ("Opening", "hero", [
        ("Small line above the title", "kicker", "text", {}),
        ("Title", "title", "rich", {}),
        ("Text", "text", "text", {}),
        ("Buttons", "buttons", "list", {"rows": 2})]),
    ("Are You Looking To", "goals", [
        ("Small line above the title", "kicker", "text", {}),
        ("Title", "title", "text", {}),
        ("Boxes", "tiles", "table", {"rows": 9, "cols": ["First words", "Words in script"]})]),
    ("How I Can Help", "help", [
        ("Title", "title", "text", {}),
        ("Text before the large paragraph", "before", "paras", {}),
        ("Large paragraph", "big", "rich", {}),
        ("Text after the large paragraph", "after", "paras", {}),
        ("Four services", "services", "table", {"rows": 4, "cols": ["Name", "Text", "Link words"]})]),
    ("What I Believe", "beliefs", [
        ("Title", "title", "text", {}),
        ("Beliefs", "items", "table", {"rows": 4, "cols": ["Heading", "Text"]})]),
    ("Professional Development", "pd", [
        ("Title", "title", "text", {}),
        ("Line under the title", "sub", "text", {}),
        ("Workshops", "workshops", "table", {"cols": ["Name", "Text"]}),
        ("Button", "button", "text", {})]),
    ("Let's Begin", "begin", [
        ("Title", "title", "text", {}),
        ("Line under the title", "kicker", "text", {}),
        ("Text before the list", "intro", "text", {}),
        ("List", "items", "list", {}),
        ("Text after the list", "outro", "text", {}),
        ("Button", "button", "text", {})]),
    ("About Me", "about", [
        ("Title", "title", "text", {}),
        ("Line under the title", "kicker", "text", {}),
        ("Text", "paras", "parasbold", {}),
        ("Sign-off", "signoff", "text", {}),
        ("Name", "name", "text", {}),
        ("Line under the name", "role", "text", {})]),
    ("The Leader Within", "leader", [
        ("Label above the title", "label", "rich", {}),
        ("Title", "title", "text", {}),
        ("Line under the title", "kicker", "text", {}),
        ("Text", "paras", "paras", {}),
        ("Button", "button", "text", {}),
        ("Quote", "quote", "text", {})]),
    ("Leadership Lens", "lens", [
        ("Title", "title", "text", {}),
        ("Line under the title", "tagline", "text", {}),
        ("Small line in capitals", "kicker", "text", {}),
        ("Text", "summary", "text", {}),
        ("Issues", "issues", "table", {"cols": ["Title", "Text", "Web address"]}),
        ("Sign-up box title", "signup", "text", {}),
        ("Email box hint", "placeholder", "text", {}),
        ("Sign-up button", "subscribe", "text", {}),
        ("Link to past issues", "archive", "text", {})]),
    ("Contact", "contact", [
        ("Title", "title", "text", {}),
        ("Line under the title", "kicker", "text", {}),
        ("Text", "paras", "paras", {}),
        ("Button", "button", "text", {}),
        ("Email label", "email_label", "text", {}),
        ("Phone label", "phone_label", "text", {}),
        ("Phone number", "phone", "text", {}),
        ("Note under the phone number", "fund", "text", {})]),
    ("Footer", "footer", [
        ("Motto", "motto", "text", {}),
        ("Line under the motto", "kicker", "text", {}),
        ("Copyright line", "copyright", "text", {}),
        ("Designer credit", "credit", "text", {}),
        ("Designer phone", "credit_phone", "text", {})]),
]
MENU_TARGETS = ["About", "Coaching", "Professional Development", "The Leader Within", "Leadership Lens", "Contact"]
MENU_HREFS = ["#about", "#help", "#pd", "#leader", "#lens", "#contact"]
FOOTER_ORDER = ["#about", "#leader", "#help", "#lens", "#pd", "#contact"]
# Where each "Are You Looking To" tile goes, in reading order (the Doc has exactly 9).
TILE_TARGETS = ["#help", "#teams", "#pd", "#pd", "#pd", "#teams", "#one", "#pd", "#leader"]
# Anchors on the four services, so tiles can land on one of them.
SERVICE_IDS = ["one", None, "teams", None]
# The "Request a free consultation" links (opening button, One-on-one coaching,
# Let's begin) open an email to Ita straight away, like the other email buttons.
CONSULT = ('href="https://mail.google.com/mail/?view=cm&amp;fs=1&amp;to=iselengut@selengutconsulting.com'
           '&amp;su=Free%20consultation%20request" target="_blank" rel="noopener"')


class CopyError(Exception):
    pass


def norm(s):
    """Compare headings loosely: no case, spacing or punctuation, and no (tips)."""
    s = re.sub(r"\([^)]*\)", "", s)
    return re.sub(r"[^a-z0-9]+", "", s.lower().replace("’", "'"))


def clean(s):
    return re.sub(r"\s+", " ", s.replace("\xa0", " ")).strip()


# ------------------------------------------------------------- reading the Doc

class _DocHTML(HTMLParser):
    """Turns a published Google Doc into blocks: headings, paragraphs, list
    items and tables, each a list of runs (text, italic, bold, link)."""

    BLOCKS = {"h1", "h2", "h3", "h4", "h5", "h6", "p", "li"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.css, self.blocks = "", []
        self.in_style = False
        self.depth = 0
        self.contents = None          # div depth of #contents, when the page has one
        self.has_contents = False
        self.skip = 0                 # inside banners / footer of a published page
        self.cur = None
        self.spans = []
        self.link = None
        self.table = None
        self.cell = None

    def _style(self, attrs):
        cls = (attrs.get("class") or "").split()
        css = attrs.get("style") or ""
        it = any(c in self.italic for c in cls) or "font-style:italic" in css.replace(" ", "")
        bd = any(c in self.bold for c in cls) or re.search(r"font-weight:\s*(700|bold)", css) is not None
        return it, bd

    def feed_all(self, text):
        self.has_contents = 'id="contents"' in text
        styles = re.findall(r"<style[^>]*>(.*?)</style>", text, re.S)
        self.italic, self.bold = set(), set()
        for sel, body in re.findall(r"\.(c\d+)\{([^}]*)\}", " ".join(styles)):
            b = body.replace(" ", "")
            if "font-style:italic" in b:
                self.italic.add(sel)
            if re.search(r"font-weight:(700|bold)", b):
                self.bold.add(sel)
        self.feed(text)
        self.close()
        return self.blocks

    def _active(self):
        return (not self.has_contents or self.contents is not None) and not self.skip

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "style":
            self.in_style = True
        if tag == "div":
            self.depth += 1
            if a.get("id") == "contents":
                self.contents = self.depth
        if not self._active():
            return
        if tag == "table":
            self.table = []
        elif tag == "tr" and self.table is not None:
            self.table.append([])
        elif tag == "td" and self.table is not None:
            self.cell = []
            if not self.table:
                self.table.append([])
            self.table[-1].append(self.cell)
        elif tag in self.BLOCKS:
            self.cur = {"tag": tag, "runs": []}
            self.spans = [self._style(a)]
        elif tag == "span" and self.cur is not None:
            self.spans.append(self._style(a))
        elif tag == "a" and self.cur is not None and a.get("href"):
            self.link = a["href"]
        elif tag == "br" and self.cur is not None:
            self.cur["runs"].append([" ", False, False, None])

    def handle_endtag(self, tag):
        if tag == "style":
            self.in_style = False
        if tag == "div":
            if self.contents == self.depth:
                self.contents = None
                self.has_contents = True
                self.skip = 10 ** 6   # nothing after #contents counts
            self.depth -= 1
            return
        if not self._active():
            return
        if tag == "span" and len(self.spans) > 1:
            self.spans.pop()
        elif tag == "a":
            self.link = None
        elif tag in self.BLOCKS and self.cur is not None:
            block, self.cur = self.cur, None
            if self.cell is not None:
                self.cell.append(block)
            else:
                self.blocks.append(block)
        elif tag == "td":
            self.cell = None
        elif tag == "table" and self.table is not None:
            self.blocks.append({"tag": "table", "rows": self.table})
            self.table = None

    def handle_data(self, data):
        if self.in_style or self.cur is None or not self._active():
            return
        it = any(s[0] for s in self.spans)
        bd = any(s[1] for s in self.spans)
        self.cur["runs"].append([data, it, bd, self.link])


def _real_link(href):
    if not href:
        return None
    u = urllib.parse.urlparse(href)
    if u.netloc.endswith("google.com") and u.path == "/url":
        q = urllib.parse.parse_qs(u.query).get("q")
        if q:
            return q[0]
    return href


def _plain(runs):
    return clean("".join(r[0] for r in runs))


def _rich(runs):
    out = []
    for text, it, bd, _ in runs:
        style = "i" if it else "b" if bd else ""
        text = text.replace("\xa0", " ")
        if out and out[-1][1] == style:
            out[-1][0] += text
        else:
            out.append([text, style])
    # Tidy spaces but keep the gaps between differently styled words.
    joined = []
    for text, style in out:
        text = re.sub(r"\s+", " ", text)
        if text.strip() or (joined and text == " "):
            joined.append([text, style])
    if joined:
        joined[0][0] = joined[0][0].lstrip()
        joined[-1][0] = joined[-1][0].rstrip()
    return [r for r in joined if r[0]]


def parse_doc_html(text):
    """Read the published Doc and return the page text, or raise CopyError."""
    blocks = _DocHTML().feed_all(text)
    fields, sec, field = {}, None, None
    for b in blocks:
        if b["tag"] == "h1":
            sec, field = norm(_plain(b["runs"])), None
            continue
        if sec is None:
            continue
        if b["tag"] == "h2":
            field = (sec, norm(_plain(b["runs"])))
            fields.setdefault(field, [])
            continue
        if field is not None:
            fields[field].append(b)

    copy, problems = {}, []
    for sec_title, skey, items in SPEC:
        copy[skey] = {}
        for title, key, kind, opt in items:
            where = f"{sec_title} → {title}"
            got = fields.get((norm(sec_title), norm(title)))
            if got is None:
                problems.append(f"{where}: heading not found")
                continue
            paras = [b for b in got if b["tag"] != "table" and _plain(b["runs"])]
            tables = [b for b in got if b["tag"] == "table"]
            if kind == "text":
                value = clean(" ".join(_plain(b["runs"]) for b in paras))
                if not value:
                    problems.append(f"{where}: empty")
            elif kind == "rich":
                runs = []
                for i, b in enumerate(paras):
                    if i:
                        runs.append([" ", False, False, None])
                    runs += b["runs"]
                value = _rich(runs)
                if not value:
                    problems.append(f"{where}: empty")
            elif kind in ("paras", "list"):
                value = [_plain(b["runs"]) for b in paras]
                if not value:
                    problems.append(f"{where}: empty")
            elif kind == "parasbold":
                value = [{"bold": _plain(b["runs"])} if all(r[2] for r in b["runs"] if r[0].strip())
                         else _plain(b["runs"]) for b in paras]
                if not value:
                    problems.append(f"{where}: empty")
            else:
                if not tables:
                    problems.append(f"{where}: table not found")
                    continue
                value = []
                for row in tables[0]["rows"][1:]:
                    cells = []
                    for cell in row:
                        runs = [r for blk in cell for r in blk["runs"] + [[" ", False, False, None]]]
                        link = next((_real_link(r[3]) for r in runs if r[3]), None)
                        cells.append((_plain(runs), link))
                    if not any(c[0] for c in cells):
                        continue
                    need = len(opt["cols"])
                    if len(cells) < need or not all(c[0] for c in cells[:need]):
                        problems.append(f"{where}: a row has an empty box")
                        continue
                    if opt["cols"][-1] == "Web address":
                        addr = cells[need - 1][1] or cells[need - 1][0]
                        if not re.match(r"https?://", addr):
                            problems.append(f"{where}: “{addr}” is not a web address")
                        value.append([c[0] for c in cells[:need - 1]] + [addr])
                    else:
                        value.append([c[0] for c in cells[:need]])
                if not value:
                    problems.append(f"{where}: no rows")
            if "rows" in opt and value and len(value) != opt["rows"]:
                problems.append(f"{where}: needs exactly {opt['rows']} rows, found {len(value)}")
            copy[skey][key] = value
    if problems:
        raise CopyError("The Google Doc could not be used, so the website was not changed:\n- " + "\n- ".join(problems))
    copy["menu"]["items"] = [row[-1] for row in copy["menu"]["items"]]
    return copy


def read_doc(address=None):
    address = address or DOC_ADDRESS.read_text(encoding="utf-8").strip()
    req = urllib.request.Request(address, headers={"User-Agent": "selengut-site-builder"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return parse_doc_html(r.read().decode("utf-8", "replace"))


# --------------------------------------------------------- putting text in page

def e(s):
    return htmllib.escape(s, quote=False)


def ea(s):
    return htmllib.escape(s, quote=True)


def runs_html(runs, br_before_italic=False):
    out, seen_plain = "", False
    for text, style in runs:
        t = e(text)
        if style == "i":
            core, lead, trail = t.strip(), t[:len(t) - len(t.lstrip())], t[len(t.rstrip()):]
            if br_before_italic and seen_plain and "<br>" not in out:
                out = out.rstrip() + "<br> "
                lead = ""
            out += f"{lead}<em>{core}</em>{trail}"
        elif style == "b":
            core, lead, trail = t.strip(), t[:len(t) - len(t.lstrip())], t[len(t.rstrip()):]
            out += f"{lead}<b>{core}</b>{trail}"
        else:
            out += t
            seen_plain = seen_plain or bool(t.strip())
    return out


def tel(number):
    d = re.sub(r"\D", "", number)
    return "+1" + d if len(d) == 10 else "+" + d


def apply(page, c):
    """Put the text from c into the built page. Every place must be found once."""
    def sub(pattern, make, flags=re.S):
        nonlocal page
        found = list(re.finditer(pattern, page, flags))
        if len(found) != 1:
            raise CopyError(f"site_copy: expected one match for {pattern[:60]!r}, found {len(found)}")
        m = found[0]
        page = page[:m.start()] + make(m) + page[m.end():]

    s = c["search"]
    sub(r"<title>[^<]*</title>", lambda m: f"<title>{e(s['title'])}</title>")
    sub(r'<meta property="og:title" content="[^"]*">', lambda m: f'<meta property="og:title" content="{ea(s["title"])}">')
    sub(r'<meta name="description" content="[^"]*">', lambda m: f'<meta name="description" content="{ea(s["description"])}">')
    sub(r'<meta property="og:description" content="[^"]*">', lambda m: f'<meta property="og:description" content="{ea(s["description"])}">')

    labels = dict(zip(MENU_HREFS, c["menu"]["items"]))
    sub(r'<nav id="menu" aria-label="Main">.*?</nav>',
        lambda m: '<nav id="menu" aria-label="Main">' + "".join(f'<a href="{h}">{e(labels[h])}</a>' for h in MENU_HREFS) + "</nav>")
    sub(r'<nav aria-label="Footer">.*?</nav>',
        lambda m: '<nav aria-label="Footer">' + "".join(f'<a href="{h}">{e(labels[h])}</a>' for h in FOOTER_ORDER) + "</nav>")

    h = c["hero"]
    name, _, role = h["kicker"].rpartition(", ")
    who = (f'<span>{e(name)}</span><i aria-hidden="true"></i><span>{e(role)}</span>' if name
           else f'<span>{e(h["kicker"])}</span>')
    sub(r'<div class="intro">\n.*?<div class="actions">.*?</div>\n</div>', lambda m: (
        f'<div class="intro">\n<p class="kicker who">{who}</p>\n'
        f'<h1>{runs_html(h["title"], br_before_italic=True)}</h1>\n'
        f'<p class="lead">{e(h["text"])}</p>\n'
        f'<div class="actions"><a class="btn" {CONSULT}>{e(h["buttons"][0])}</a>'
        f'<a class="more" href="#help">{e(h["buttons"][1])}</a></div>\n</div>'))

    g = c["goals"]
    sub(r'(<section class="goals center"><div class="wrap">\n).*?</ul>', lambda m: (
        m.group(1) + f'<p class="kicker">{e(g["kicker"])}</p>\n<h2 class="script">{e(g["title"])}</h2>\n<ul class="tiles">\n'
        + "".join(f'<li><a href="{TILE_TARGETS[i]}">{e(a)} <em>{e(b2)}</em></a></li>\n'
                  for i, (a, b2) in enumerate(g["tiles"])) + "</ul>"))

    p = c["help"]
    sub(r'<div class="prose">\n.*?</div>', lambda m: (
        f'<div class="prose">\n<h2>{e(p["title"])}</h2>\n'
        + "".join(f"<p>{e(x)}</p>\n" for x in p["before"])
        + f'<p class="big">{runs_html(p["big"])}</p>\n'
        + "".join(f"<p>{e(x)}</p>\n" for x in p["after"]) + "</div>"))

    def services(m):
        links = re.findall(r"<a ([^>]*)>", m.group(0))
        return ('<div class="grid services">\n' + "".join(
            ("<article" + (f' id="{SERVICE_IDS[i]}"' if SERVICE_IDS[i] else "") + ">"
             f"<h3>{e(n)}</h3><p>{e(t)}</p><a {CONSULT if i == 0 else links[i]}>{e(w)}</a></article>\n")
            for i, (n, t, w) in enumerate(p["services"])) + "</div>")
    sub(r'<div class="grid services">\n.*?</div>', services)

    bl = c["beliefs"]
    sub(r'(<section class="beliefs[^"]*"><div class="wrap">\n)<h2>.*?</h2><div class="grid">\n.*?</div>', lambda m: (
        m.group(1) + f'<h2>{e(bl["title"])}</h2><div class="grid">\n'
        + "".join(f"<article><h3>{e(a)}</h3><p>{e(t)}</p></article>\n" for a, t in bl["items"]) + "</div>"))

    d = c["pd"]
    sub(r'(<section class="section center" id="pd"><div class="wrap">\n)<h2>.*?</h2>\n<p class="sub">.*?</p>',
        lambda m: m.group(1) + f'<h2>{e(d["title"])}</h2>\n<p class="sub">{e(d["sub"])}</p>')

    def workshops(m):
        icons = {norm(re.sub(r"<[^>]+>", "", t)): img
                 for img, t in re.findall(r'(<img class="ws-icon"[^>]*>)<h3>(.*?)</h3>', m.group(0))}
        cards = []
        for name, text in d["workshops"]:
            img = icons.get(norm(name), "")
            title = e(name).replace(" · ", " <span>·</span> ")
            cards.append(f'<article><div class="wc">{img}<h3>{title}</h3><p>{e(text)}</p></div></article>\n')
        return (m.group(1) + "".join(cards) + "</div>\n" + m.group(2).replace(m.group(3), f"1 / {len(cards)}")
                + f'<a class="btn outline" href="{m.group(4)}">{e(d["button"])}</a>')
    sub(r'(<div class="workshops" id="ws"[^>]*>\n).*?</div></article>\n</div>\n'
        r'(<div class="ws-nav" hidden>.*?<span id="ws-count" aria-live="polite">(\d+ / \d+)</span>.*?</div>\n)'
        r'<a class="btn outline" href="([^"]*)">[^<]*</a>', workshops)

    bg = c["begin"]
    sub(r'(<section class="begin[^"]*"><div class="wrap duo">\n)<div>.*?</div>(\n<div class="art wheel")', lambda m: (
        m.group(1) + f'<div><h2 class="script">{e(bg["title"])}</h2><p class="kicker">{e(bg["kicker"])}</p>\n'
        f'<p>{e(bg["intro"])}</p>\n<ul>' + "".join(f"<li>{e(x)}</li>" for x in bg["items"]) + "</ul>\n"
        f'<p>{e(bg["outro"])}</p>\n<a class="btn" {CONSULT}>{e(bg["button"])}</a></div>' + m.group(2)))

    ab = c["about"]

    def about_para(i, x):
        big = isinstance(x, dict)
        cls = " ".join(k for k in ("drop" if i == 0 else "", "big" if big else "") if k)
        return (f'<p class="{cls}">' if cls else "<p>") + f'{e(x["bold"] if big else x)}</p>\n'
    sub(r'(<div class="art badge".*?</div>\n)<div><h2>.*?\n</div>(</div></section>)', lambda m: (
        m.group(1) + f'<div><h2>{e(ab["title"])}</h2><p class="kicker">{e(ab["kicker"])}</p>\n'
        + "".join(about_para(i, x) for i, x in enumerate(ab["paras"]))
        + f'<p class="sign script">{e(ab["signoff"])}</p><p class="name">{e(ab["name"])}</p>'
        f'<p class="kicker">{e(ab["role"])}</p>\n</div>' + m.group(2)))

    ld = c["leader"]

    def leader(m):
        link = re.search(r'<a class="btn outline" ([^>]*)>', m.group(0)).group(1)
        return (m.group(1) + f'<div><p class="prog"><i aria-hidden="true"></i>{runs_html(ld["label"])}</p>'
                f'<h2>{e(ld["title"])}</h2><p class="kicker">{e(ld["kicker"])}</p>\n'
                + "".join(f"<p>{e(x)}</p>\n" for x in ld["paras"])
                + f'<a class="btn outline" {link}>{e(ld["button"])}</a></div>\n<blockquote>{e(ld["quote"])}</blockquote>')
    sub(r'(<section class="section" id="leader"><div class="wrap duo">\n)<div>.*?</div>\n<blockquote>.*?</blockquote>', leader)

    ln = c["lens"]
    words = ln["title"].rsplit(" ", 1)
    title = (e(words[0]) + " " if len(words) == 2 else "") + f"<span>{e(words[-1])}</span>"
    sub(r'(<section id="lens" class="section center"><div class="wrap">\n)<h2>.*?</h2><p class="tagline">.*?</p>'
        r'(\n<div class="rule" aria-hidden="true"></div>\n)<p class="kicker">.*?</p>\n<p class="summary">.*?</p>', lambda m: (
            m.group(1) + f'<h2>{title}</h2><p class="tagline">{e(ln["tagline"])}</p>' + m.group(2)
            + f'<p class="kicker">{e(ln["kicker"])}</p>\n<p class="summary">{e(ln["summary"])}</p>'))
    sub(r'<div class="grid articles">\n.*?</div>', lambda m: (
        '<div class="grid articles">\n' + "".join(
            f'<article><h3><a href="{ea(u)}" target="_blank" rel="noopener">{e(t)}</a></h3><p>{e(x)}</p></article>\n'
            for t, x, u in ln["issues"]) + "</div>"))
    sub(r'<label for="email">[^<]*</label>', lambda m: f'<label for="email">{e(ln["signup"])}</label>')
    sub(r'(<input type="email" id="email" name="EMAIL" )placeholder="[^"]*"', lambda m: m.group(1) + f'placeholder="{ea(ln["placeholder"])}"')
    sub(r'<button class="btn" type="submit">[^<]*</button>', lambda m: f'<button class="btn" type="submit">{e(ln["subscribe"])}</button>')
    sub(r'(<a href="https://sites\.google\.com/selengutconsulting\.com/selengutconsulting/home/leadership-lens">)[^<]*</a>',
        lambda m: m.group(1) + f'{e(ln["archive"])}</a>')

    ct = c["contact"]

    def contact(m):
        btn = re.search(r'<a class="btn" ([^>]*)>', m.group(0)).group(1)
        mail = re.search(r'<p class="kicker">[^<]*</p>(<a [^>]*>[^<]*</a>)<p class="kicker">', m.group(0)).group(1)
        return (m.group(1) + f'<div><h2>{e(ct["title"])}</h2><p class="kicker">{e(ct["kicker"])}</p>\n'
                + "".join(f"<p>{e(x)}</p>\n" for x in ct["paras"])
                + f'<a class="btn" {btn}>{e(ct["button"])}</a></div>\n'
                f'<address><p class="kicker">{e(ct["email_label"])}</p>{mail}<p class="kicker">{e(ct["phone_label"])}</p>'
                f'<a href="tel:{tel(ct["phone"])}">{e(ct["phone"])}</a><p class="fund">{e(ct["fund"])}</p></address>')
    sub(r'(<section class="section" id="contact"><div class="wrap duo">\n)<div>.*?</div>\n<address>.*?</address>', contact)

    f = c["footer"]
    sub(r'<div><p class="motto">.*?</p><p class="kicker">.*?</p></div>',
        lambda m: f'<div><p class="motto">{e(f["motto"])}</p><p class="kicker">{e(f["kicker"])}</p></div>')
    sub(r"<small><span>.*?</small>", lambda m: (
        f'<small><span>{e(f["copyright"])}</span><span>{e(f["credit"])} · '
        f'<a href="tel:{tel(f["credit_phone"])}">{e(f["credit_phone"])}</a></span></small>'))
    return page


def load():
    return json.loads(COPY_FILE.read_text(encoding="utf-8"))


def save(copy):
    COPY_FILE.write_text(json.dumps(copy, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
