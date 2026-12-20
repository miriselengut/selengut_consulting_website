"""Make the live site in docs/ from the approved design.

Run from the repo folder:  python3 build/make_live.py
(Add --out FOLDER to build a preview somewhere else instead of docs/.)

It copies concept-1-watercolor.html to docs/index.html and:
- removes the preview-only parts (search note, preview script, "Design preview" footer line)
- sets the real page title, description, sharing tags and site icons
- sends the Leadership Lens box straight to Mailchimp
- points "The full list of sessions" to the Professional Development page
It stops with an error if any of these changes cannot be made, so a changed
design never goes live half-converted.
"""
import pathlib
import re
import sys

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "concept-1-watercolor.html"
OUT = ROOT / "docs"
if "--out" in sys.argv:
    OUT = pathlib.Path(sys.argv[sys.argv.index("--out") + 1]).resolve()

SITE = "https://selengutconsulting.com/"
TITLE = "Selengut Coaching and Consulting | Making Great Leaders Extraordinary"
DESCRIPTION = ("Leadership coaching, professional development and consulting for principals, "
               "heads of school and school leadership teams, with Ita Selengut, M.S.Ed.")
PD = "https://sites.google.com/selengutconsulting.com/selengutconsulting/home/professional-development-presentations"
MAILCHIMP = "https://selengutconsulting.us2.list-manage.com/subscribe/post?u=9d15c6fecaf2f15ce6f42264e&amp;id=316d90bf0b"
HONEYPOT = "b_9d15c6fecaf2f15ce6f42264e_316d90bf0b"


def swap(html, old, new, count=1, regex=False):
    found = len(re.findall(old, html)) if regex else html.count(old)
    if found != count:
        sys.exit(f"make_live: expected {count} of {old[:60]!r}, found {found}")
    return re.sub(old, new, html) if regex else html.replace(old, new)


def main():
    html = SRC.read_text(encoding="utf-8")

    html = swap(html, r"<title>[^<]*</title>", f"<title>{TITLE}</title>", regex=True)
    html = swap(html, r'<meta name="claude:search"[^>]*>\n', "", regex=True)
    head = "\n".join([
        f'<meta name="description" content="{DESCRIPTION}">',
        f'<link rel="canonical" href="{SITE}">',
        '<meta property="og:type" content="website">',
        '<meta property="og:site_name" content="Selengut Coaching and Consulting">',
        f'<meta property="og:title" content="{TITLE}">',
        f'<meta property="og:description" content="{DESCRIPTION}">',
        f'<meta property="og:url" content="{SITE}">',
        f'<meta property="og:image" content="{SITE}share.jpg">',
        '<meta name="twitter:card" content="summary_large_image">',
        '<meta name="theme-color" content="#0C266D">',
        '<link rel="icon" href="favicon.ico" sizes="48x48">',
        '<link rel="icon" type="image/png" href="favicon.png">',
        '<link rel="apple-touch-icon" href="apple-touch-icon.png">',
    ])
    html = swap(html, '<meta name="viewport" content="width=device-width, initial-scale=1">\n',
                '<meta name="viewport" content="width=device-width, initial-scale=1">\n' + head + "\n")

    # Preview-only: the live-edit script and the footer link to the concepts page.
    html = swap(html, r'<script type="module">const h=self\.claude\?\.hot.*?</script>\n?', "", regex=True)
    html = swap(html, r'<span>Design preview, concept 1 of 2 · <a href="index\.html">All concepts</a></span>',
                "", regex=True)

    # Leadership Lens box: post to Mailchimp (opens Mailchimp's confirmation in a new tab).
    html = swap(html, '<form onsubmit="event.preventDefault()">',
                f'<form action="{MAILCHIMP}" method="post" target="_blank">')
    html = swap(html, '<input id="lens-email" type="email" name="email" autocomplete="email" placeholder="Your email address">',
                '<input id="lens-email" type="email" name="EMAIL" autocomplete="email" placeholder="Your email address" required>\n'
                f'        <div style="position:absolute;left:-5000px" aria-hidden="true"><input type="text" name="{HONEYPOT}" tabindex="-1" value=""></div>')

    html = swap(html, '<a class="btn line" href="#contact">The full list of sessions</a>',
                f'<a class="btn line" href="{PD}">The full list of sessions</a>')

    for left in ("claude", "Design preview", "index.html", "preventDefault"):
        if left in html:
            sys.exit(f"make_live: preview text {left!r} is still in the page")

    OUT.mkdir(exist_ok=True)
    (OUT / "index.html").write_text(html, encoding="utf-8")
    (OUT / "CNAME").write_text("selengutconsulting.com\n", encoding="utf-8")
    (OUT / ".nojekyll").write_text("", encoding="utf-8")

    # Site icons from the logo mark. The browser-tab icons are just the two arrows on a
    # see-through background. The iPhone home-screen icon keeps a white square, because
    # iPhones fill a see-through background with black.
    mark = Image.open(ROOT / "art-sources/logo/logo-mark.webp").convert("RGBA")

    def icon(size, pad, background):
        canvas = Image.new("RGBA", (size, size), background)
        inner = size - 2 * pad
        m = mark.copy()
        m.thumbnail((inner, inner), Image.LANCZOS)
        canvas.alpha_composite(m, ((size - m.width) // 2, (size - m.height) // 2))
        return canvas

    clear, white = (255, 255, 255, 0), (255, 255, 255, 255)
    icon(48, 0, clear).save(OUT / "favicon.ico", sizes=[(48, 48), (32, 32), (16, 16)])
    icon(96, 0, clear).save(OUT / "favicon.png", optimize=True)
    icon(180, 18, white).convert("RGB").save(OUT / "apple-touch-icon.png", optimize=True)
    print(f"make_live: wrote {OUT}/ ({len(html.encode()) // 1024} KB page)")


if __name__ == "__main__":
    main()
