"""Draw the seven workshop icons as engraved line art in the site's own style.

Usage: python3 art-sources/scripts/draw_workshop_icons.py
Then:  node art-sources/scripts/render_workshop_icons.js

The subjects follow the owner's flyer (mountain with flag, bird, speech bubbles,
brain, tree, flame, puzzle pieces), but they are drawn like the designer's line
art: navy ink, outlines and shading lines, a slight hand-drawn wobble. The
render step paints them over the site's own pink and blue watercolour patches.
Writes art-sources/icons/workshops-svg/NAME.svg (600 x 600).
"""
import math
import pathlib

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "art-sources/icons/workshops-svg"
W = 600
LINE, THIN, HATCH = 9, 5.5, 4.2


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def curve(pts, closed=False):
    """A smooth path through the points (Catmull-Rom)."""
    p = [np.asarray(q, float) for q in pts]
    if closed:
        p = [p[-1]] + p + [p[0], p[1]]
    else:
        p = [p[0]] + p + [p[-1]]
    d = f"M{f(p[1][0])},{f(p[1][1])}"
    for i in range(1, len(p) - 2):
        a, b, c, e = p[i - 1], p[i], p[i + 1], p[i + 2]
        c1 = b + (c - a) / 6
        c2 = c - (e - b) / 6
        d += f" C{f(c1[0])},{f(c1[1])} {f(c2[0])},{f(c2[1])} {f(c[0])},{f(c[1])}"
    return d + (" Z" if closed else "")


def poly(pts, closed=True):
    d = "M" + " L".join(f"{f(x)},{f(y)}" for x, y in pts)
    return d + (" Z" if closed else "")


def stroke(d, w=LINE, extra=""):
    return f'<path d="{d}" fill="none" stroke="#000" stroke-width="{f(w)}" stroke-linecap="round" stroke-linejoin="round"{extra}/>'


def fill(d):
    return f'<path d="{d}" fill="#000"/>'


def taper(a, b, w):
    """A shading line that is thick in the middle and thin at both ends."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    v = b - a
    n = np.array([-v[1], v[0]]) / (np.hypot(*v) + 1e-9)
    m = (a + b) / 2
    pts = [a + n * w * .12, m + n * w / 2, b + n * w * .12, b - n * w * .12, m - n * w / 2, a - n * w * .12]
    return fill(poly(pts))


class Icon:
    def __init__(self, name):
        self.name, self.parts, self.defs, self.n = name, [], [], 0

    def add(self, *s):
        self.parts.extend(s)

    def clip(self, d):
        self.n += 1
        cid = f"{self.name}{self.n}"
        self.defs.append(f'<clipPath id="{cid}"><path d="{d}"/></clipPath>')
        return cid

    def hatch(self, region, angle, gap, w=HATCH, box=(0, 0, W, W), weight=None):
        """Parallel tapered lines across a region (a path), like engraving."""
        cid = self.clip(region)
        x0, y0, x1, y1 = box
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        r = math.hypot(x1 - x0, y1 - y0) / 2
        t = math.radians(angle)
        u = np.array([math.cos(t), math.sin(t)])
        n = np.array([-u[1], u[0]])
        lines = []
        k = int(r // gap)
        for i in range(-k, k + 1):
            c = np.array([cx, cy]) + n * i * gap
            ww = w * (weight(i / k) if weight else 1)
            if ww > .4:
                lines.append(taper(c - u * r, c + u * r, ww))
        self.add(f'<g clip-path="url(#{cid})">' + "".join(lines) + "</g>")

    def svg(self):
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {W}" width="{W}" height="{W}">'
                '<defs><filter id="hand" x="-5%" y="-5%" width="110%" height="110%">'
                '<feTurbulence type="fractalNoise" baseFrequency="0.018" numOctaves="2" seed="7"/>'
                '<feDisplacementMap in="SourceGraphic" scale="7" xChannelSelector="R" yChannelSelector="G"/></filter>'
                + "".join(self.defs) + '</defs><g filter="url(#hand)">' + "".join(self.parts) + "</g></svg>")


def ellipse_pts(cx, cy, rx, ry, n=48, a0=0.0, a1=2 * math.pi, wobble=None):
    out = []
    for i in range(n):
        a = a0 + (a1 - a0) * i / n
        r = 1 + (wobble(a) if wobble else 0)
        out.append((cx + rx * r * math.cos(a), cy + ry * r * math.sin(a)))
    return out


# ---------------------------------------------------------------- the icons

def mountain():
    ic = Icon("mtn")
    outline = [(58, 470), (120, 362), (158, 300), (190, 262), (214, 288), (240, 250), (300, 132),
               (338, 196), (372, 238), (404, 276), (436, 258), (486, 352), (544, 470)]
    body = poly(outline + [(544, 470), (58, 470)])
    # Shadow faces: right of each ridge, below the snow.
    shade = poly([(300, 132), (318, 208), (300, 262), (322, 330), (306, 400), (326, 470), (544, 470), (486, 352),
                  (436, 258), (404, 276), (372, 238), (338, 196)])
    ic.hatch(shade, -58, 15, weight=lambda s: 1.15)
    shade2 = poly([(190, 262), (198, 318), (184, 372), (206, 470), (110, 470), (158, 300)])
    ic.hatch(shade2, -58, 17, w=3.6)
    # Snow: keep the top clear of shading by drawing a snow line.
    snow = [(262, 206), (276, 222), (288, 208), (300, 236), (314, 214), (328, 232), (342, 204)]
    ic.add(f'<path d="{poly([(300, 132), (342, 204), (328, 232), (314, 214), (300, 236), (288, 208), (276, 222), (262, 206)])}" fill="#fff" stroke="none"/>')
    ic.add(stroke(curve(snow), THIN))
    ic.add(stroke(poly(outline, closed=False), LINE))
    ic.add(stroke(curve([(300, 132), (318, 208), (300, 262), (322, 330), (306, 400), (326, 470)]), THIN))
    ic.add(stroke(curve([(190, 262), (198, 318), (184, 372), (206, 470)]), THIN))
    ic.add(stroke(curve([(436, 258), (430, 322), (452, 390), (440, 470)]), THIN))
    # Ground.
    ic.add(stroke(curve([(36, 474), (170, 478), (300, 472), (430, 478), (566, 472)]), LINE))
    for x, y, l in [(90, 500, 60), (200, 506, 90), (340, 500, 70), (460, 506, 60)]:
        ic.add(stroke(f"M{x},{y} L{x + l},{y}", THIN))
    # Flag on the summit.
    ic.add(stroke("M300,134 L300,40", 7))
    ic.add(fill("M300,42 C322,32 344,54 372,46 L358,64 L372,82 C344,90 322,68 300,80 Z"))
    # Two birds.
    for x, y, s in [(444, 120, 1), (486, 96, .8)]:
        ic.add(stroke(f"M{x - 16 * s},{y - 6 * s} Q{x - 6 * s},{y - 8 * s} {x},{y} Q{x + 6 * s},{y - 8 * s} {x + 16 * s},{y - 6 * s}", 4.5))
    return ic


def bez(p0, p1, p2, p3, t):
    p0, p1, p2, p3 = (np.asarray(q, float) for q in (p0, p1, p2, p3))
    return (1 - t) ** 3 * p0 + 3 * (1 - t) ** 2 * t * p1 + 3 * (1 - t) * t ** 2 * p2 + t ** 3 * p3


def bird():
    ic = Icon("bird")
    # A dove in flight, facing right, both wings raised.
    far = "M372,252 C404,178 396,92 344,30 C318,80 312,170 334,252 Z"
    ic.add(f'<path d="{far}" fill="#fff"/>')
    ic.hatch(far, 62, 11, w=3.6)
    ic.add(stroke(far, LINE))
    for k in range(1, 4):
        ic.add(stroke(f"M{344 + k * 4},{30 + k * 46} C{356 + k * 6},{100 + k * 40} {360},{200} {356},{252}", 3))
    body = ("M478,252 C474,222 440,212 418,230 C376,256 306,268 244,298 L204,316 "
            "C164,312 126,306 96,314 C94,338 102,366 120,390 C150,372 178,356 212,344 "
            "C276,362 364,354 414,318 C446,298 468,282 478,262 Z")
    ic.add(f'<path d="{body}" fill="#fff"/>')
    ic.hatch("M212,344 C276,362 364,354 414,318 C446,298 468,282 478,262 C452,290 404,316 334,330 C284,338 244,338 212,344 Z", 28, 10, w=3.4)
    ic.add(stroke(body, LINE))
    for y0, y1 in [(318, 330), (328, 356), (336, 378)]:
        ic.add(stroke(f"M200,{y0 + 6} C170,{y0 + 4} 140,{y1 - 6} 112,{y1}", 3.2))
    ic.add(fill("M476,246 L506,258 L474,266 Z"))
    ic.add('<circle cx="452" cy="242" r="6.5" fill="#000"/>')
    # Near wing.
    lead = [(392, 262), (414, 188), (352, 92), (246, 44)]
    trail = [(246, 44), (214, 120), (262, 226), (344, 272)]
    n = 7
    tips = [bez(*trail, i / n) for i in range(n + 1)]
    cen = np.array([300, 160])
    d = f"M{f(lead[0][0])},{f(lead[0][1])} C{f(lead[1][0])},{f(lead[1][1])} {f(lead[2][0])},{f(lead[2][1])} {f(lead[3][0])},{f(lead[3][1])}"
    for i in range(n):
        a, c = tips[i], tips[i + 1]
        m = (a + c) / 2
        out = m - cen
        out = out / np.hypot(*out) * (np.hypot(*(c - a)) * .42)
        q = m + out
        d += f" Q{f(q[0])},{f(q[1])} {f(c[0])},{f(c[1])}"
    d += " Z"
    ic.add(f'<path d="{d}" fill="#fff"/>')
    covert = [tuple(bez(*lead, t) * .45 + bez(*trail, 1 - t) * .55) for t in np.linspace(.06, .96, 12)]
    covert = covert[::-1]
    for i in range(1, n):
        t = i / n
        c = bez(*lead, 1 - t) * .5 + bez(*trail, t) * .5
        a = tips[i]
        ic.add(stroke(f"M{f(c[0])},{f(c[1])} L{f(a[0])},{f(a[1])}", 3.6))
    # Small covert feathers near the leading edge.
    for row, k in ((.22, 9), (.36, 8)):
        pts = [bez(*lead, t) * (1 - row) + bez(*trail, 1 - t) * row for t in np.linspace(.08, .88, k + 1)]
        dd = f"M{f(pts[0][0])},{f(pts[0][1])}"
        for i in range(k):
            a, c = pts[i], pts[i + 1]
            m = (a + c) / 2 + (np.array([-1, 1]) * 9)
            dd += f" Q{f(m[0])},{f(m[1])} {f(c[0])},{f(c[1])}"
        ic.add(stroke(dd, 3.2))
    ic.add(stroke(d, LINE))
    return ic


def bubbles():
    ic = Icon("talk")

    def bubble(cx, cy, rx, ry, a0, a1, tip):
        P = lambda a: (cx + rx * math.cos(math.radians(a)), cy + ry * math.sin(math.radians(a)))
        s, e = P(a1), P(a0)
        c1 = ((s[0] + tip[0]) / 2 + 6, (s[1] + tip[1]) / 2 - 10)
        c2 = ((e[0] + tip[0]) / 2 + 6, (e[1] + tip[1]) / 2 - 10)
        return (f"M{f(s[0])},{f(s[1])} A{rx},{ry} 0 1 1 {f(e[0])},{f(e[1])} "
                f"Q{f(c2[0])},{f(c2[1])} {f(tip[0])},{f(tip[1])} Q{f(c1[0])},{f(c1[1])} {f(s[0])},{f(s[1])} Z")

    back = bubble(246, 212, 176, 124, 112, 138, (92, 396))
    front = bubble(364, 356, 160, 112, 40, 64, (536, 506))
    ic.defs.append(f'<mask id="talkm"><rect width="{W}" height="{W}" fill="#fff"/>'
                   f'<path d="{front}" fill="#000" stroke="#000" stroke-width="28"/></mask>')
    cid = ic.clip(back)
    lines = []
    for i in range(-34, 35):
        c = np.array([246, 212]) + np.array([.7071, .7071]) * i * 13
        u = np.array([.7071, -.7071])
        lines.append(taper(c - u * 420, c + u * 420, 3.6))
    g = [f'<g clip-path="url(#{cid})">' + "".join(lines) + "</g>", stroke(back, LINE)]
    ic.add('<g mask="url(#talkm)">' + "".join(g) + "</g>")
    ic.add(stroke(front, LINE))
    ic.add(stroke("M228,316 A142,96 0 0 1 300,262", 3.4))
    ic.add(stroke(f"M{364 - 138},{356} A138,92 0 0 1 {364},{356 - 92}", 3.4))
    for x in (300, 364, 428):
        ic.add(f'<circle cx="{x}" cy="360" r="13" fill="#000"/>')
    return ic


def brain():
    import cv2
    ic = Icon("brain")
    outline = [(112, 318), (110, 250), (140, 186), (196, 138), (270, 112), (350, 112), (424, 140), (482, 192),
               (512, 262), (506, 332), (470, 376), (420, 384), (372, 398), (318, 408), (262, 404), (204, 390),
               (150, 362)]
    shape = curve(outline, closed=True)
    cere = curve(ellipse_pts(432, 404, 74, 44, n=16), closed=True)
    stem = "M352,396 C358,430 352,462 336,494 L382,500 C392,466 398,432 396,400 Z"
    ic.add(f'<path d="{stem}" fill="#fff"/>')
    ic.add(stroke("M352,396 C358,430 352,462 336,494", LINE), stroke("M396,400 C398,432 392,466 382,500", LINE))
    ic.hatch(stem, 75, 12, w=3)
    ic.add(f'<path d="{cere}" fill="#fff"/>', stroke(cere, LINE))
    cid = ic.clip(cere)
    ic.add(f'<g clip-path="url(#{cid})">' + "".join(
        stroke(curve([(350, 378 + k * 12), (430, 392 + k * 12), (510, 382 + k * 12)]), 3.2) for k in range(8)) + "</g>")
    ic.add(f'<path d="{shape}" fill="#fff"/>')
    # Folds: the edges of a maze-like pattern of even width, like the gyri.
    rng = np.random.default_rng(11)
    yy, xx = np.mgrid[0:W, 0:W].astype(float)
    field = np.zeros((W, W))
    for _ in range(40):
        a = rng.uniform(0, math.pi)
        k = 2 * math.pi / rng.uniform(50, 60)
        field += np.cos(k * (xx * math.cos(a) + yy * math.sin(a)) + rng.uniform(0, 2 * math.pi))
    contours, _ = cv2.findContours((field > 0).astype(np.uint8), cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)
    folds = []
    for c in contours:
        pts = c[:, 0, :].astype(float)
        if len(pts) < 40:
            continue
        pts = pts[::7]
        keep = (pts[:, 0] > 2) & (pts[:, 0] < W - 3) & (pts[:, 1] > 2) & (pts[:, 1] < W - 3)
        run = []
        for q, ok in zip(pts, keep):
            if ok:
                run.append(tuple(q))
            elif len(run) > 3:
                folds.append(stroke(curve(run), 4.6)); run = []
            else:
                run = []
        if len(run) > 3:
            folds.append(stroke(curve(run, closed=bool(keep.all())), 4.6))
    cid = ic.clip(shape)
    ic.add(f'<g clip-path="url(#{cid})">' + "".join(folds) + "</g>")
    # The two big grooves, with a clear margin.
    for g in (curve([(196, 336), (262, 300), (330, 284), (396, 266)]), curve([(318, 114), (330, 170), (312, 222), (326, 282)])):
        ic.add(stroke(g, 24).replace('stroke="#000"', 'stroke="#fff"'))
    ic.add(stroke(curve([(196, 336), (262, 300), (330, 284), (396, 266)]), 7.5))
    ic.add(stroke(curve([(318, 114), (330, 170), (312, 222), (326, 282)]), 7))
    ic.add(stroke(shape, LINE))
    return ic


def tree():
    ic = Icon("tree")
    def crown(cx, cy, rx, ry, k, ph):
        return ellipse_pts(cx, cy, rx, ry, n=96, wobble=lambda a: .09 * abs(math.sin(k * a + ph)) ** .55 - .05)
    canopy = crown(300, 214, 222, 166, 7, .4)
    cd = curve(canopy, closed=True)
    # Trunk, branches and roots.
    trunk = curve([(262, 500), (276, 440), (282, 380), (270, 330), (236, 290), (252, 286), (290, 322), (300, 300),
                   (296, 250), (312, 252), (314, 300), (330, 318), (370, 280), (384, 290), (338, 340), (324, 380),
                   (328, 440), (348, 500)], closed=False)
    ic.add(f'<path d="{trunk} Z" fill="#fff"/>', stroke(trunk, LINE))
    tid = ic.clip(trunk + " Z")
    ic.add(f'<g clip-path="url(#{tid})">' + "".join(
        stroke(curve([(x, 510), (x + 4, 440), (x - 3, 370), (x + 6, 300)]), 3.2) for x in (292, 306, 318, 330)) + "</g>")
    ic.add(f'<path d="{cd}" fill="#fff"/>')
    # Leaf clusters: scalloped arcs inside the crown, with shading under them.
    for cx, cy, rx, ry in [(210, 200, 90, 62), (330, 150, 96, 62), (402, 232, 84, 60), (286, 260, 110, 60), (190, 284, 70, 40)]:
        arc = ellipse_pts(cx, cy, rx, ry, n=40, a0=.15, a1=math.pi - .15, wobble=lambda a: .1 * abs(math.sin(6 * a)) ** .6)
        ic.add(stroke(curve(arc), THIN))
    shade = curve(crown(326, 254, 196, 124, 7, 1.1)[8:44], closed=True)
    ic.hatch(cd, -35, 12, w=3.4, weight=lambda s: max(0, min(1.2, (s + .1) * 2.2)))
    ic.add(stroke(cd, LINE))
    # Ground and grass.
    ic.add(stroke(curve([(150, 502), (240, 498), (300, 504), (360, 498), (450, 502)]), LINE))
    for x in (170, 214, 384, 426):
        ic.add(stroke(f"M{x},500 L{x - 6},484 M{x + 6},500 L{x + 8},482 M{x + 12},500 L{x + 20},488", 3.8))
    return ic


def flame():
    ic = Icon("fire")
    outer = [(300, 520), (238, 500), (196, 450), (182, 386), (196, 318), (226, 262), (236, 214), (226, 168),
             (262, 196), (278, 236), (288, 184), (284, 126), (300, 66), (332, 128), (362, 182), (374, 236),
             (382, 196), (400, 168), (412, 226), (418, 300), (420, 388), (402, 456), (360, 502)]
    inner = [(300, 498), (262, 480), (244, 438), (250, 388), (272, 344), (290, 300), (300, 252), (316, 300),
             (336, 346), (354, 396), (356, 446), (338, 482)]
    od, idd = curve(outer, closed=True), curve(inner, closed=True)
    # Contour lines between the outer and inner flame, on the shadow side.
    o = np.array(outer, float)
    for t in (.25, .5, .75):
        pts = []
        for i in range(len(outer)):
            a = o[i]
            j = int(round(i * len(inner) / len(outer))) % len(inner)
            b = np.array(inner[j], float)
            pts.append(tuple(a + (b - a) * t))
        ic.add(stroke(curve(pts[13:] + pts[:1]), 3.6))
    ic.add(stroke(od, LINE))
    ic.add(stroke(idd, 6.5))
    cid = ic.clip(idd)
    ic.add(f'<g clip-path="url(#{cid})">' + "".join(
        stroke(curve([(320 + k * 9, 520), (330 + k * 9, 420), (306 + k * 9, 300)]), 3.2) for k in range(5)) + "</g>")
    # Sparks.
    for x, y, s in [(170, 170, 1), (452, 130, 1.1), (444, 330, .8), (148, 300, .75), (400, 76, .7)]:
        ic.add(stroke(f"M{x},{y - 16 * s} L{x},{y + 16 * s} M{x - 16 * s},{y} L{x + 16 * s},{y}", 4.2))
        ic.add(stroke(f"M{x - 8 * s},{y - 8 * s} L{x + 8 * s},{y + 8 * s} M{x - 8 * s},{y + 8 * s} L{x + 8 * s},{y - 8 * s}", 2.6))
    return ic


def puzzle():
    ic = Icon("puzz")

    def edge(a, b, knob):
        """One side of a piece from a to b; knob +1 sticks out, -1 goes in, 0 flat."""
        a, b = np.asarray(a, float), np.asarray(b, float)
        v = b - a
        n = np.array([v[1], -v[0]]) / np.hypot(*v)
        if knob == 0:
            return [tuple(b)]
        L = np.hypot(*v)
        P = lambda s, h: tuple(a + v * s + n * h * L * knob)
        return [P(.36, 0), P(.38, .1), P(.32, .2), P(.4, .3), P(.5, .32), P(.6, .3), P(.68, .2), P(.62, .1), P(.64, 0), tuple(b)]

    def piece(x, y, s, knobs):
        c = [(x, y), (x + s, y), (x + s, y + s), (x, y + s)]
        pts = [c[0]]
        for k in range(4):
            pts += edge(c[k], c[(k + 1) % 4], knobs[k])
        return pts[:-1]

    def place(pts, ang, ox, oy):
        t = math.radians(ang)
        return [(ox + x * math.cos(t) - y * math.sin(t), oy + x * math.sin(t) + y * math.cos(t)) for x, y in pts]

    s = 190
    left = place(piece(-s, -s / 2, s, [1, 1, -1, 0]), -14, 268, 300)
    right = place(piece(0, -s / 2, s, [-1, 0, 1, -1]), -14, 300, 290)
    ld = poly(left)
    rd = poly(right)
    ic.add(f'<path d="{rd}" fill="#fff"/>')
    ic.hatch(rd, 40, 12, w=3.6)
    ic.add(stroke(rd, LINE))
    ic.add(f'<path d="{ld}" fill="#fff"/>')
    ic.add(stroke(ld, LINE))
    # A second, inner line on the front piece for an engraved edge.
    cx, cy = np.mean(np.array(left), axis=0)
    inner = [(cx + (x - cx) * .9, cy + (y - cy) * .9) for x, y in left]
    ic.add(stroke(poly(inner), 3.2))
    return ic


ICONS = {"excuses": mountain, "relationships": bird, "colorblind": bubbles, "tension": brain,
         "forest": tree, "spark": flame, "character": puzzle}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, make in ICONS.items():
        (OUT / f"{name}.svg").write_text(make().svg(), encoding="utf-8")
    print(f"draw_workshop_icons: wrote {len(ICONS)} drawings to {OUT}")


if __name__ == "__main__":
    main()
