"""Make the live site from the designer's version 3 reference page.

Run from the repo folder:   python3 build/make_live_v3.py
Build a preview elsewhere:  python3 build/make_live_v3.py --out FOLDER
Never run it into docs/ (the default) without the owner's explicit approval:
docs/ on main is what selengutconsulting.com shows.

Source: design-v3/reference.html, the designer handoff's Preview.html, unchanged.
Following the handoff's own instructions this script:
- swaps the preview's blocked sign-up for the production Mailchimp form
- removes the preview-only "No email sent" handler
It also adds what the live site already had (canonical link, sharing tags, site
icons, CNAME) and the owner's requests of 2026-12-20 (designer credit in the
footer, "New program" labels on The Leader Within and Leadership Lens).
It stops if any change cannot be made, so a changed reference never goes live
half-converted.
"""
import pathlib
import re
import sys

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "design-v3" / "reference.html"
OUT = ROOT / "docs"
if "--out" in sys.argv:
    OUT = pathlib.Path(sys.argv[sys.argv.index("--out") + 1]).resolve()

SITE = "https://selengutconsulting.com/"
CREDIT = 'Created by MiriamHudelDesignGroup · <a href="tel:+12038086390">203-808-6390</a>'

FORM_PREVIEW = '<form action="#lens" method="dialog">'
FORM_LIVE = ('<form action="https://selengutconsulting.us2.list-manage.com/subscribe/post?'
             'u=9d15c6fecaf2f15ce6f42264e&amp;id=316d90bf0b" method="post" target="_blank" rel="noopener">')
DEMO_HANDLER = ('\ndocument.querySelector("form").addEventListener("submit", e=>{e.preventDefault();'
                'document.querySelector("form button").textContent="Preview only · No email sent"});')


def swap(html, old, new, count=1, regex=False):
    found = len(re.findall(old, html)) if regex else html.count(old)
    if found != count:
        sys.exit(f"make_live_v3: expected {count} of {old[:70]!r}, found {found}")
    return re.sub(old, lambda m: new, html) if regex else html.replace(old, new)


def main():
    html = SRC.read_text(encoding="utf-8")

    # Sign-up: production Mailchimp form, no preview handler.
    html = swap(html, FORM_PREVIEW, FORM_LIVE)
    html = swap(html, DEMO_HANDLER, "")

    # Head: icons as files, plus the canonical and sharing tags the live site had.
    title = re.search(r"<title>([^<]*)</title>", html).group(1)
    desc = re.search(r'<meta name="description" content="([^"]*)">', html).group(1)
    head = "\n".join([
        f'<link rel="canonical" href="{SITE}">',
        '<meta property="og:type" content="website">',
        '<meta property="og:site_name" content="Selengut Consulting">',
        f'<meta property="og:title" content="{title}">',
        f'<meta property="og:description" content="{desc}">',
        f'<meta property="og:url" content="{SITE}">',
        f'<meta property="og:image" content="{SITE}share.jpg">',
        '<meta name="twitter:card" content="summary_large_image">',
        '<link rel="icon" href="favicon.ico" sizes="48x48">',
        '<link rel="icon" type="image/png" href="favicon.png">',
        '<link rel="apple-touch-icon" href="apple-touch-icon.png">',
    ])
    html = swap(html, r'<link rel="icon" href="data:[^"]*">', head, regex=True)

    # "New program" labels, using the header's logo mark once, in the stylesheet.
    mark = re.search(r'<a class="brand"[^>]*><img src="(data:image/webp;base64,[^"]+)"', html).group(1)
    css = ("\n.prog{display:flex;align-items:center;flex-wrap:wrap;gap:.55rem .75rem;margin:0 0 1.1rem;"
           "font:700 .75rem/1.4 var(--sans);letter-spacing:.135em;text-transform:uppercase;color:var(--blue)}"
           f"\n.prog i{{width:2.2rem;aspect-ratio:475/400;background:url({mark}) center/contain no-repeat}}"
           "\n.prog b{color:#fff;background:var(--rose);padding:.38rem .7rem .32rem}"
           "\n#lens .prog{justify-content:center}"
           "\nfooter small{display:flex;flex-wrap:wrap;justify-content:space-between;gap:.4rem 2rem}"
           "\nfooter small a{color:var(--pink);text-decoration:none}\n</style>")
    html = swap(html, "</style>", css)
    label = '<p class="prog"><i aria-hidden="true"></i><b>New program</b> from Selengut Consulting</p>'
    html = swap(html, "<div><h2>The Leader Within</h2>", f"<div>{label}<h2>The Leader Within</h2>")
    html = swap(html, "<h2>Leadership <span>Lens</span></h2>", f"{label}<h2>Leadership <span>Lens</span></h2>")

    # Footer credit beside the copyright line.
    html = swap(html, "<small>© 2026 Selengut Coaching and Consulting</small>",
                f"<small><span>© 2026 Selengut Coaching and Consulting</span><span>{CREDIT}</span></small>")

    for left in ("Preview only", 'method="dialog"'):
        if left in html:
            sys.exit(f"make_live_v3: preview text {left!r} is still in the page")

    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "index.html").write_text(html, encoding="utf-8")
    (OUT / "CNAME").write_text("selengutconsulting.com\n", encoding="utf-8")
    (OUT / ".nojekyll").write_text("", encoding="utf-8")

    # Tab icons: just the two arrows on a see-through background. The iPhone
    # home-screen icon keeps a white square (iPhones turn see-through black).
    logo = Image.open(ROOT / "art-sources/logo/logo-mark.webp").convert("RGBA")

    def icon(size, pad, background):
        canvas = Image.new("RGBA", (size, size), background)
        m = logo.copy()
        m.thumbnail((size - 2 * pad, size - 2 * pad), Image.LANCZOS)
        canvas.alpha_composite(m, ((size - m.width) // 2, (size - m.height) // 2))
        return canvas

    icon(48, 0, (255, 255, 255, 0)).save(OUT / "favicon.ico", sizes=[(48, 48), (32, 32), (16, 16)])
    icon(96, 0, (255, 255, 255, 0)).save(OUT / "favicon.png", optimize=True)
    icon(180, 18, (255, 255, 255, 255)).convert("RGB").save(OUT / "apple-touch-icon.png", optimize=True)
    print(f"make_live_v3: wrote {OUT}/ ({len(html.encode()) // 1024} KB page)")


if __name__ == "__main__":
    main()
