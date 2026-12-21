"""Make the live site from the designer's version 3 reference page.

Run from the repo folder:   python3 build/make_live_v3.py
Build a preview elsewhere:  python3 build/make_live_v3.py --out FOLDER
Take the text from the owner's published Google Doc first (the hourly GitHub job):
                            python3 build/make_live_v3.py --doc
Take the text from another file (to preview new words before they are in the Doc):
                            python3 build/make_live_v3.py --copy FILE --out FOLDER
All the page's words come from build/site-copy.json (see build/site_copy.py).
Never run it into docs/ (the default) without the owner's explicit approval:
docs/ on main is what selengutconsulting.com shows.

Source: design-v3/reference.html, the designer handoff's Preview.html, unchanged.
Following the handoff's own instructions this script:
- swaps the preview's blocked sign-up for the production Mailchimp form
- removes the preview-only "No email sent" handler
It also adds what the live site already had (canonical link, sharing tags, site
icons, CNAME) and the owner's requests of 2026-12-20: designer credit in the
footer, a "New program" label on The Leader Within, executive directors in the
audience line, a larger middle coaching paragraph, the four services in one row,
Gmail links for email, in-page buttons that scroll by themselves, and the
workshops as a sideways scroller with an icon on each (the flyer's subjects drawn
in the site's style), and the designer's waves tucked up behind the goal tiles.
It stops if any change cannot be made, so a changed reference never goes live
half-converted.
"""
import base64
import io
import json
import pathlib
import urllib.parse
import re
import sys

from PIL import Image

import site_copy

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


# ---- Owner's changes, round 5 (2026-12-20, from the implementation handoff) ----
# The brushstroke under "Extraordinary.": one tapered, gently curved stroke.
BRUSH = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 24" preserveAspectRatio="none">'
         '<path fill="#e3a6ba" d="M1.6 17.9C24 14.2 58 11.1 101 9.4c46-1.8 93-2.1 135-3.4 21-.7 40-2 57.7-3.9 '
         '1.6-.2 2.2 1 1 1.8-7.6 4.9-25.4 8.1-46.7 10.2-37.6 3.6-79.3 5.6-121.4 7.6-35.3 1.7-65.1 3.4-118.6 '
         '2.9-4.2-.1-6.6-1.4-6.4-3.4.1-1.2.7-2.3 0-3.3z"/>'
         '<path fill="#e3a6ba" opacity=".55" d="M40 20.7c51-2.7 109-5.6 160-8.8 25-1.6 49-3.6 70-6.3-15 '
         '4.4-44 7.4-70 9.1-53 3.4-106 5.5-160 6z"/></svg>')

# Colours used only where the handoff names them; the site's own colours stay as they are.
CSS5 = """
/* Header: no navy strip above it; logo left, six links right, Contact boxed */
:root{scroll-padding-top:99px}
.bar{min-height:92px;gap:1.6rem}
.brand{width:271px;max-width:none}
header nav{gap:clamp(15px,1.65vw,28px)}
header nav a{text-decoration-thickness:1px;text-underline-offset:.3em}
header nav a[aria-current]{color:#803653;text-decoration:underline}
header nav a[href="#contact"]{border:1px solid #9b4e6a;color:#803653;padding:9px 20px;text-decoration:none}
header nav a[href="#contact"]:is(:hover,[aria-current]){background:#9b4e6a;color:#fff;text-decoration:none}
/* Opening */
.hero{padding:clamp(60px,5.8vw,84px) 0 clamp(46px,5vw,72px)}
.hero .duo{grid-template-columns:53% 39.5%;column-gap:7.5%}
.light{width:91%}
.hero .who{display:flex;align-items:center;flex-wrap:wrap;gap:.2rem .8rem;font-size:.875rem;letter-spacing:.1em;color:var(--pink);max-width:none}
.hero .who:before{content:'';flex:0 0 36px;height:1px;background:currentColor;opacity:.85}
.hero .who i{flex:0 0 6px;height:6px;background:currentColor;transform:rotate(45deg);opacity:.9}
.hero h1{font-size:11.5cqi;line-height:1.08;margin:.42em 0 .62em}
.hero h1 em{font-size:1.25em;position:relative;display:inline-block}
.hero h1 em:after{content:'';position:absolute;left:.03em;width:85%;bottom:-.1em;height:.2em;background:url("BRUSH") center/100% 100% no-repeat;pointer-events:none}
.hero .lead{font-size:clamp(1.0625rem,1.25vw,1.125rem);line-height:1.75;max-width:31em}
.hero .actions{margin-top:2rem;gap:14px 29px;align-items:center;flex-direction:row}
.hero .btn{background:#a4526e;min-height:54px;padding:.9rem 1.5rem;font-size:.94rem;letter-spacing:.02em;width:auto;max-width:none;flex:none}
.hero .btn:hover{background:#8c405b}
.hero .more{display:inline-flex;align-items:center;min-height:44px;font:700 .94rem/1.4 var(--sans);letter-spacing:.02em;color:#fff;text-decoration:underline;text-decoration-color:var(--pink);text-decoration-thickness:1px;text-underline-offset:7px}
.hero .more:hover{color:var(--pink);text-decoration-thickness:2px}
/* Goal tiles: each whole tile is a link */
.tiles li{padding:0;display:grid}
.tiles li:before{pointer-events:none}
.tiles a{display:flex;flex-direction:column;align-items:center;justify-content:center;padding:1.1rem .7rem;color:inherit;text-decoration:none;outline-offset:7px}
.tiles a:after{content:'';position:absolute;inset:-4% -3%}
.tiles a:is(:hover,:focus-visible) em{text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:.13em}
#one,#teams{scroll-margin-top:26px}
.services article.hit,html:not(.js) .services article:target{border-top-color:#9b4e6a;box-shadow:inset 0 1.5px 0 #9b4e6a}
.services article.hit h3,html:not(.js) .services article:target h3{color:#803653}
/* About Me: the four-student story stands out in the biography */
#about p.big{font:700 clamp(1.5625rem,2.2vw,1.875rem)/1.38 var(--serif);color:var(--blue);margin:1.2em 0;text-align:left}
@media(prefers-reduced-motion:no-preference){.tiles li{transition:transform .2s ease}.tiles li:hover{transform:translateY(-3px)}}
@media(min-width:1101px) and (max-width:1160px){header nav{gap:14px}.bar{gap:1.2rem}.brand{width:250px}}
@media(max-width:1100px){
 :root{scroll-padding-top:86px}
 .bar{min-height:78px}
 .brand{width:262px}
 header nav{max-height:calc(100dvh - 86px)}
 header nav a[href="#contact"]{border:0;padding:.8rem 0}
 header nav a[href="#contact"]:is(:hover,[aria-current]){background:none;color:#803653;text-decoration:underline}
 .hero .actions{gap:12px 24px}
}
@media(max-width:950px){
 .hero .who{flex-direction:column;align-items:flex-start;gap:.15rem}
 .hero .who:before,.hero .who i{display:none}
}
@media(max-width:900px){
 .hero .duo{grid-template-columns:55% 39%;column-gap:6%}
 .hero .lead{font-size:1rem}
}
@media(max-width:870px){
 .hero .actions{flex-direction:column;align-items:flex-start;gap:.7rem}
}
@media(max-width:740px){
 :root{scroll-padding-top:74px}
 .bar{min-height:70px;gap:10px}
 .brand{width:min(62%,250px)}
 header nav{left:calc(50% - 50vw);right:auto;width:100vw;max-height:calc(100dvh - 70px);padding:.2rem 21px .8rem;border-top:1px solid #1023571f;box-shadow:0 12px 22px #0815371f}
 header nav a{padding:.95rem 0}
 header nav a[href="#contact"]{padding:.95rem 0}
 .hero{padding:41px 0 clamp(1.9rem,6vw,2.4rem)}
 .hero .duo{grid-template-columns:100%;gap:2rem}
 .hero h1{font-size:11.65cqi;line-height:1.08;margin:.45em 0 .62em}
 .hero h1 em{font-size:1.3em}
 .hero .lead{font-size:1rem;line-height:1.72}
 .hero .actions{flex-direction:column;align-items:stretch;gap:.6rem;margin-top:1.6rem}
 .hero .btn{width:100%;min-height:51px;padding-inline:.6rem}
 .hero .more{align-self:center}
 .light{width:min(70%,280px)}
 .tiles a{padding:.9rem .5rem}
 .tiles li:nth-child(8) em{color:#fff}
 #about p.big{font-size:1.5rem}
}
@media(max-width:365px){
 .hero .btn{font-size:.875rem;white-space:normal;text-align:center}
}
"""

# Scroll highlight in the menu (aria-current="location" on the current link only),
# the rose rule on a service when a tile lands on it, and anchors that stay clear
# of the header when a link with #... is opened directly.
JS5 = r"""
<script>(()=>{document.documentElement.classList.add('js');
const header=document.querySelector('header'),links=[...document.querySelectorAll('#menu a')];
const byId=new Map(links.map(a=>[a.getAttribute('href').slice(1),a])),secs=[...document.querySelectorAll('main > section')];
let cur=null,raf=0;
const set=a=>{if(a===cur)return;if(cur)cur.removeAttribute('aria-current');cur=a;if(a)a.setAttribute('aria-current','location')};
const spy=()=>{raf=0;const hb=header.getBoundingClientRect().bottom,line=hb+(innerHeight-hb)*.3;let s=null;
for(const x of secs){if(x.getBoundingClientRect().top<=line)s=x;else break}
if(scrollY>0&&innerHeight+scrollY>=document.documentElement.scrollHeight-2)s=secs[secs.length-1];
set(s&&byId.get(s.id)||null)};
addEventListener('scroll',()=>{if(!raf)raf=requestAnimationFrame(spy)},{passive:true});
addEventListener('resize',spy);
const hit=id=>document.querySelectorAll('.services article').forEach(a=>a.classList.toggle('hit',!!id&&a.id===id));
const fromHash=()=>hit(decodeURIComponent(location.hash.slice(1)));
document.addEventListener('click',e=>{const a=e.target.closest('a[href^="#"]');if(a)hit(a.getAttribute('href').slice(1))});
addEventListener('hashchange',fromHash);fromHash();spy();
if(location.hash.length>1){let moved=false;const stop=()=>{moved=true};
['wheel','touchstart','keydown','mousedown'].forEach(v=>addEventListener(v,stop,{once:true,passive:true}));
const fix=()=>{if(moved)return;const t=document.getElementById(decodeURIComponent(location.hash.slice(1)));if(!t)return;
const r=document.documentElement,sb=r.style.scrollBehavior;r.style.scrollBehavior='auto';t.scrollIntoView();r.style.scrollBehavior=sb};
fix();
addEventListener('load',fix);if(document.fonts)document.fonts.ready.then(fix)}})()</script>
</body>"""


# The owner's video, under How I Can Help, played by Google Drive's own player.
# The file stays in Drive and must stay shared as "Anyone with the link".
VIDEO_ID = "1E7EJjGBZVgVGZ6HJFqq7zloeP7ChecDA"
VIDEO = (f'<div class="video"><iframe src="https://drive.google.com/file/d/{VIDEO_ID}/preview" '
         'title="Video: Transformational Leadership Coaching" allow="autoplay; fullscreen" allowfullscreen '
         'loading="lazy"></iframe></div>')
CSS_VIDEO = """
#help .video{max-width:880px;margin:clamp(3rem,5.2vw,4.6rem) auto 0;padding:10px;background:#fff;border:1px solid #eadbe3;border-top:3px solid var(--rose)}
#help .video iframe{display:block;width:100%;aspect-ratio:16/9;border:0;background:var(--blue)}
@media(max-width:740px){#help .video{margin-top:2.4rem;padding:6px}}
"""


# Clouds and gulls beside "Are You Looking To…", in place of the waves (owner's
# choice, option 3 of 6). Cut from the lighthouse drawing already on the page.
SKY_PARTS = {"c1": (0, 0, 262, 100), "c2": (338, 146, 600, 284), "g1": (36, 186, 100, 244), "g2": (402, 410, 462, 452)}
SKY = '<div class="sky" aria-hidden="true"><i class="c1"></i><i class="c2"></i><i class="g1"></i><i class="g2"></i></div>'
CSS_SKY = """
.goals{padding-bottom:clamp(30px,3.6vw,58px)}
.sky{position:absolute;inset:0;pointer-events:none;font-size:clamp(3.4rem,5.6vw,5rem)}
.sky i{position:absolute;mask:var(--img) center/contain no-repeat;background:var(--blue);opacity:.38}
.sky .c1{width:21%;aspect-ratio:262/100;left:-1%;top:.25em}
.sky .c2{width:20%;aspect-ratio:262/138;right:-1%;top:-.1em}
.sky .g1{width:4.6%;aspect-ratio:64/58;left:18.5%;top:1.25em}
.sky .g2{width:4.1%;aspect-ratio:60/42;right:14.5%;top:1.45em}
@media(max-width:900px){
 .sky .c1,.sky .c2{width:16%;top:1.15em}
 .sky .c1{left:0}.sky .c2{right:0}
 .sky .g1,.sky .g2{display:none}
}
@media(max-width:740px){
 .goals .wrap{padding-top:15vw}
 .sky .c1{width:36%;left:-2%;top:0}
 .sky .c2{width:33%;right:-2%;top:-1.5vw}
 .sky .g1{display:block;width:8.5%;left:44%;top:4.5vw}
}
"""


def sky_css(html):
    m = re.search(r"\.light \.ink\{--img:url\(data:image/[a-z]+;base64,([A-Za-z0-9+/=]+)\)", html)
    if not m:
        sys.exit("make_live_v3: lighthouse drawing not found for the clouds and gulls")
    light = Image.open(io.BytesIO(base64.b64decode(m.group(1))))
    css = CSS_SKY
    for name, box in SKY_PARTS.items():
        buf = io.BytesIO()
        light.crop(box).save(buf, "WEBP", lossless=True, method=6)
        css += f".sky .{name}{{--img:url(data:image/webp;base64,{base64.b64encode(buf.getvalue()).decode()})}}\n"
    return css


def round5(html):
    # 1. No announcement strip above the header (the header starts at the top).
    html = swap(html, r'<div class="announcement">.*?</div>\n', "", regex=True)
    brush = "data:image/svg+xml," + urllib.parse.quote(BRUSH, safe=" =:/,.-")
    html = swap(html, "</style>", CSS5.replace("BRUSH", brush.replace('"', "%22")) + CSS_VIDEO + sky_css(html) + "</style>")
    # 3. Clouds and gulls by the "Are You Looking To…" heading, in place of the waves.
    html = swap(html, '<div class="art surf" aria-hidden="true"><i class="pool"></i><i class="ink"></i></div>', SKY)
    # 2. The video, after the four services and before What I Believe.
    html = swap(html, '</div></div></section>\n<section class="beliefs', '</div>' + VIDEO + '</div></section>\n<section class="beliefs',
                count=1)
    html = swap(html, "</body>", JS5)
    return html


def main():
    copy = site_copy.load()
    if "--copy" in sys.argv:
        copy = json.loads(pathlib.Path(sys.argv[sys.argv.index("--copy") + 1]).read_text(encoding="utf-8"))
    if "--doc" in sys.argv:
        address = site_copy.DOC_ADDRESS.read_text(encoding="utf-8").strip() if site_copy.DOC_ADDRESS.exists() else ""
        if not address:
            print("make_live_v3: no Google Doc address in build/doc-address.txt yet; nothing to do")
            return
        try:
            copy = site_copy.read_doc(address)
        except site_copy.CopyError as err:
            sys.exit(str(err))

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

    # "New program" label on The Leader Within, using the header's logo mark once, in the stylesheet.
    mark = re.search(r'<a class="brand"[^>]*><img src="(data:image/webp;base64,[^"]+)"', html).group(1)
    css = ("\n.prog{display:flex;align-items:center;flex-wrap:wrap;gap:.55rem .75rem;margin:0 0 1.1rem;"
           "font:700 .75rem/1.4 var(--sans);letter-spacing:.135em;text-transform:uppercase;color:var(--blue)}"
           f"\n.prog i{{width:2.2rem;aspect-ratio:475/400;background:url({mark}) center/contain no-repeat}}"
           "\n.prog b{color:#fff;background:var(--rose);padding:.38rem .7rem .32rem}"
           "\nfooter small{display:flex;flex-wrap:wrap;justify-content:space-between;gap:.4rem 2rem}"
           "\nfooter small a{color:var(--pink);text-decoration:none}\n</style>")
    html = swap(html, "</style>", css)
    label = '<p class="prog"><i aria-hidden="true"></i><b>New program</b> from Selengut Consulting</p>'
    html = swap(html, "<div><h2>The Leader Within</h2>", f"<div>{label}<h2>The Leader Within</h2>")

    # Footer credit beside the copyright line.
    html = swap(html, "<small>© 2026 Selengut Coaching and Consulting</small>",
                f"<small><span>© 2026 Selengut Coaching and Consulting</span><span>{CREDIT}</span></small>")

    # ---- Owner's changes, round 2 (2026-12-20) ----
    # Executive directors join the audience line, before principals.
    html = swap(html, '<p class="kicker">For board members, principals, educational leaders and teachers</p>',
                '<p class="kicker">For board members, executive directors, principals, educational leaders and teachers</p>')

    # The middle coaching paragraph, larger and bold. (The designer's waves stay as
    # they are: the owner tried watercolour waves and asked for these back.)
    css2 = ("\n.prose p.big{font:700 clamp(1.45rem,2.15vw,1.85rem)/1.38 var(--serif);color:var(--blue);margin:1.05em 0}"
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

    # ---- Owner's changes, round 3 (2026-12-20) ----
    # Professional Development: one workshop at a time in a sideways scroller, with
    # the previous and next ones smaller and faded at the sides. It loops, so there
    # is always one on each side. Arrows, swipe, the arrow keys and a click on a side
    # card all move it. Without JavaScript it is a plain sideways list.
    # Each workshop gets an icon: the flyer's subjects, redrawn as engraved line art
    # over the site's watercolour (art-sources/icons/workshops/; see the
    # draw_, render_ and paint_workshop_icons scripts in art-sources/scripts/).
    icons = {"From Excuses to Excellence": "excuses", "Relationships to a T": "relationships",
             "Don’t Be Color Blind": "colorblind", "From Tension to Trust": "tension",
             "The Beauty of the Forest": "forest", "Spark Their Flame": "spark",
             "Character + Competence": "character"}
    for title, name in icons.items():
        buf = io.BytesIO()
        Image.open(ROOT / f"art-sources/icons/workshops/{name}.png").save(buf, "WEBP", quality=88, method=6)
        src = "data:image/webp;base64," + base64.b64encode(buf.getvalue()).decode()
        html = swap(html, f"<article><h3>{title}",
                    f'<article><img class="ws-icon" src="{src}" alt="" width="120" height="120"><h3>{title}')
    # Each card's look sits on an inner box, so the shrinking at the sides does not
    # move the points the browser lines the cards up on.
    a = html.index('<div class="grid workshops">')
    b = html.index('</div>\n<a class="btn outline"', a)
    block = html[a:b]
    if block.count("<article>") != 7 or block.count("</article>") != 7:
        sys.exit("make_live_v3: expected 7 workshops")
    html = html[:a] + block.replace("<article>", '<article><div class="wc">').replace("</article>", "</div></article>") + html[b:]
    html = swap(html, '<div class="grid workshops">',
                '<div class="workshops" id="ws" tabindex="0" role="region" aria-roledescription="carousel" aria-label="Workshops">')
    html = swap(html, '</div></article>\n</div>\n<a class="btn outline" href="https://sites.google.com/selengutconsulting.com/selengutconsulting/home/professional-development-presentations">',
                '</div></article>\n</div>\n<div class="ws-nav" hidden><button type="button" id="ws-prev" aria-label="Previous workshop">&#8249;</button>'
                '<span id="ws-count" aria-live="polite">1 / 7</span>'
                '<button type="button" id="ws-next" aria-label="Next workshop">&#8250;</button></div>\n'
                '<a class="btn outline" href="https://sites.google.com/selengutconsulting.com/selengutconsulting/home/professional-development-presentations">')
    css3 = ("\n#pd{overflow-x:clip}"
            "\n#pd .workshops{--card:min(440px,42%);position:relative;display:flex;gap:0;overflow-x:auto;scroll-snap-type:x mandatory;"
            "scrollbar-width:none;padding:1.6rem 0 1.4rem;margin-top:1.6rem;text-align:center;outline-offset:4px}"
            "\n#pd .workshops::-webkit-scrollbar{display:none}"
            "\n#pd .workshops article{flex:0 0 var(--card);scroll-snap-align:center;margin:0 .7rem;padding:0;border:0;display:flex;cursor:pointer}"
            "\n#pd .wc{flex:1;padding:2.1rem;background:#fff;border:1px solid #eadbe3;border-top:3px solid var(--rose);"
            "display:flex;flex-direction:column;align-items:center;transform-origin:center}"
            "\n#pd .workshops article.on{cursor:default}"
            "\n#pd .workshops article:before{display:none}"
            "\n#pd .ws-icon{display:block;width:120px;height:120px;margin:-.4rem auto .7rem}"
            "\n#pd .workshops h3{font-size:clamp(1.55rem,2.2vw,1.95rem);line-height:1.2;text-wrap:balance}"
            "\n#pd .workshops p{margin-top:.8rem;font-size:1.06rem;line-height:1.65;max-width:26em}"
            "\n.ws-nav{display:flex;justify-content:center;align-items:center;gap:1.1rem;margin-top:.4rem}"
            "\n.ws-nav[hidden]{display:none}"
            "\n.ws-nav button{width:46px;height:46px;display:grid;place-items:center;border:1.5px solid var(--blue);background:transparent;"
            "color:var(--blue);font:400 1.9rem/1 var(--serif);cursor:pointer;padding:0 0 .2rem}"
            "\n.ws-nav button:hover{background:var(--blue);color:#fff}"
            "\n#ws-count{font:700 .875rem/1 var(--sans);letter-spacing:.135em;color:var(--rose);min-width:4.6em}"
            "\n@media(max-width:900px){#pd .workshops{--card:50%}}"
            "\n@media(max-width:740px){#pd .workshops{--card:72%;margin-inline:calc(50% - 50vw)}"
            "#pd .workshops article{margin:0 .45rem}#pd .wc{padding:1.8rem 1.3rem 1.7rem}#pd .ws-icon{width:104px;height:104px}}\n</style>")
    html = swap(html, "</style>", css3)
    # Side cards shrink, fade and slide in to sit beside the middle one; cards
    # further out fade away, so only one shows on each side.
    carousel = r"""
<script>(()=>{const t=document.getElementById('ws');if(!t)return;
const real=[...t.children],n=real.length,count=document.getElementById('ws-count');
const mk=a=>{const c=a.cloneNode(true);c.setAttribute('aria-hidden','true');c.classList.add('clone');return c};
t.prepend(...real.map(mk));t.append(...real.map(mk));
const items=[...t.children],reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
const mid=a=>a.offsetLeft+a.offsetWidth/2;
const near=()=>{const c=t.scrollLeft+t.clientWidth/2;let b=0,bd=1e9;items.forEach((a,i)=>{const d=Math.abs(mid(a)-c);if(d<bd){bd=d;b=i}});return b};
const go=(i,smooth)=>t.scrollTo({left:mid(items[i])-t.clientWidth/2,behavior:smooth&&!reduce?'smooth':'auto'});
const paint=()=>{const c=t.scrollLeft+t.clientWidth/2,s=mid(items[1])-mid(items[0]),w=items[0].offsetWidth;
items.forEach(a=>{const r=(mid(a)-c)/s,d=Math.abs(r),k=Math.min(d,1),sc=1-.25*k,
o=d<=1?1-.55*k:Math.max(0,.45*(1-(d-1)/.35));
a.style.opacity=o.toFixed(3);a.style.pointerEvents=o<.05?'none':'';
a.firstElementChild.style.transform='translateX('+(-Math.sign(r)*k*(1-sc)*w/2).toFixed(1)+'px) scale('+sc.toFixed(3)+')'});
const i=near();items.forEach((a,k)=>a.classList.toggle('on',k===i));count.textContent=(i%n+1)+' / '+n};
const settle=()=>{const i=near();if(i<n)go(i+n,false);else if(i>=2*n)go(i-n,false)};
let raf=0,idle=0;
t.addEventListener('scroll',()=>{cancelAnimationFrame(raf);raf=requestAnimationFrame(paint);clearTimeout(idle);idle=setTimeout(settle,180)},{passive:true});
document.getElementById('ws-prev').addEventListener('click',()=>go(near()-1,true));
document.getElementById('ws-next').addEventListener('click',()=>go(near()+1,true));
t.addEventListener('keydown',e=>{if(e.key==='ArrowLeft'||e.key==='ArrowRight'){e.preventDefault();go(near()+(e.key==='ArrowLeft'?-1:1),true)}});
t.addEventListener('click',e=>{const a=e.target.closest('article');if(a&&!a.classList.contains('on'))go(items.indexOf(a),true)});
addEventListener('resize',()=>{go(near(),false);paint()});
t.parentElement.querySelector('.ws-nav').hidden=false;
requestAnimationFrame(()=>{go(n,false);paint()})})()</script>
</body>"""
    html = swap(html, "</body>", carousel)

    # (Round 4, the designer's waves tucked behind the tiles, was replaced in
    # round 5 by clouds and gulls beside the heading: see round5.)

    html = round5(html)

    # The words: every piece of text comes from the owner's copy.
    try:
        html = site_copy.apply(html, copy)
    except site_copy.CopyError as err:
        sys.exit(str(err))
    if "--doc" in sys.argv:
        site_copy.save(copy)

    for left in ("Preview only", 'method="dialog"'):
        if left in html:
            sys.exit(f"make_live_v3: preview text {left!r} is still in the page")

    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "index.html").write_text(html, encoding="utf-8")
    (OUT / "CNAME").write_text("selengutconsulting.com", encoding="utf-8")  # as GitHub writes it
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
