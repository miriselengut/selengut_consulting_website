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
icons, CNAME) and the owner's requests of 2026-12-20: designer credit in the
footer, "New program" labels on The Leader Within and Leadership Lens, then
executive directors in the audience line, watercolour waves, a larger middle
coaching paragraph, the four services in one row, Gmail links for email, and
in-page buttons that scroll by themselves.
It stops if any change cannot be made, so a changed reference never goes live
half-converted.
"""
import base64
import io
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

    # ---- Owner's changes, round 2 (2026-12-20) ----
    # Executive directors join the audience line, before principals.
    html = swap(html, '<p class="kicker">For board members, principals, educational leaders and teachers</p>',
                '<p class="kicker">For board members, executive directors, principals, educational leaders and teachers</p>')

    # Watercolour waves under the goal tiles, tucked up behind the last row.
    def mask(name):
        im = Image.open(ROOT / f"art-sources/washes/{name}.png").convert("L")
        rgba = Image.new("RGBA", im.size, (0, 0, 0, 0)); rgba.putalpha(im)
        buf = io.BytesIO(); rgba.save(buf, "WEBP", quality=82, method=6)
        return "data:image/webp;base64," + base64.b64encode(buf.getvalue()).decode()
    html = swap(html, '<div class="art surf" aria-hidden="true"><i class="pool"></i><i class="ink"></i></div>',
                '<div class="art surf" aria-hidden="true"><i class="wb"></i><i class="wm"></i><i class="wf"></i></div>')
    css2 = ("\n.art.surf{opacity:1;width:104%;left:-2%;aspect-ratio:1600/300;margin-top:-9%;z-index:0}"
            "\n.surf i{mask-size:100% 100%}"
            f"\n.surf .wb{{--img:url({mask('wave-back')});--paint:#dce3f6}}"
            f"\n.surf .wm{{--img:url({mask('wave-mid')});--paint:#8fa3de;opacity:.75}}"
            f"\n.surf .wf{{--img:url({mask('wave-front')});--paint:#3d5a9e;opacity:.6}}"
            "\n@media(max-width:740px){.art.surf{width:130%;left:-15%;aspect-ratio:1600/360;margin-top:-14%}}"
    # The middle coaching paragraph, larger and bold.
            "\n.prose p.big{font:700 clamp(1.45rem,2.15vw,1.85rem)/1.38 var(--serif);color:var(--blue);margin:1.05em 0}"
            "\n.prose p.big em{font-style:italic;color:var(--rose)}"
    # The four services in one row, headings, text and links lined up.
            "\n.grid.services{grid-template-columns:repeat(4,minmax(0,1fr));column-gap:2.2rem}"
            "\n.services article{display:grid;grid-row:span 3;grid-template-rows:subgrid;row-gap:0;align-content:start}"
            "\n.services article>*{margin-top:0}.services p{margin-top:.55rem}.services a{align-self:start;justify-self:start}"
            "\n@media(max-width:1100px){.grid.services{column-gap:1.5rem}}"
            "\n@media(max-width:900px){.grid.services{grid-template-columns:repeat(2,minmax(0,1fr))}}"
            "\n@media(max-width:740px){.grid.services{grid-template-columns:100%}}\n</style>")
    html = swap(html, "</style>", css2)
    html = swap(html, "<p>Coaching gives you the <em>time</em>", '<p class="big">Coaching gives you the <em>time</em>')

    # Email buttons and links open a Gmail message to Ita in a new tab.
    def gmail(m):
        subject = m.group(2) or ""
        url = "https://mail.google.com/mail/?view=cm&amp;fs=1&amp;to=" + m.group(1)
        if subject:
            url += "&amp;su=" + subject
        return f'href="{url}" target="_blank" rel="noopener"'
    html, n = re.subn(r'href="mailto:(iselengut@selengutconsulting\.com)(?:\?subject=([^"]*))?"', gmail, html)
    if n != 4:
        sys.exit(f"make_live_v3: expected 4 email links, found {n}")

    # In-page buttons (Request a free consultation, How coaching works and the menu)
    # scroll to their section themselves, so they also work inside preview viewers.
    jump = ("\n<script>document.addEventListener('click',e=>{const a=e.target.closest('a[href^=\"#\"]');"
            "if(!a||a.getAttribute('href').length<2)return;const t=document.getElementById(a.getAttribute('href').slice(1));"
            "if(!t)return;e.preventDefault();t.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'});"
            "if(!t.matches('a,button,input,[tabindex]'))t.setAttribute('tabindex','-1');t.focus({preventScroll:true});"
            "try{history.replaceState(null,'',a.getAttribute('href'))}catch(_){}})</script>\n</body>")
    html = swap(html, "</body>", jump)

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
