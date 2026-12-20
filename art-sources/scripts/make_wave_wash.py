"""Watercolour waves for the band under the goal tiles (2026-12-20).
Writes three greyscale masks (coloured with CSS, like the other washes):
wave-back.png, wave-mid.png, wave-front.png.   Usage: python3 make_wave_wash.py OUTDIR
Same pigment model as make_wash3.py: thin uneven pigment, a faint dried edge
along each crest, wet-in-wet feathering and paper grain."""
import sys
import numpy as np, cv2
from PIL import Image
out = sys.argv[1]
W, H = 1600, 300

def vnoise(h, w, sy, sx, rng):
    g = rng.random((max(2, int(h / sy) + 2), max(2, int(w / sx) + 2))).astype(np.float32)
    return cv2.resize(g, (w, h), interpolation=cv2.INTER_CUBIC)

def fbm(h, w, scale, rng, oct=4, pers=.5):
    t = np.zeros((h, w), np.float32); a = 1; n = 0; s = scale
    for _ in range(oct):
        t += a * vnoise(h, w, s, s, rng); n += a; a *= pers; s /= 2
    return t / n

def band(base, amp, wl, phase, thick, peak=2.2, lean=.85, seed=0):
    """Region under a rolling wave line: sharp crests leaning forward, broad
    troughs, and crests of uneven height like a real swell."""
    r = np.random.default_rng(seed)
    knots = r.random(12).astype(np.float32)
    def fn(x, y, h, w):
        t = 2 * np.pi * x / (wl * w) + phase
        th = t + lean * np.sin(t)                      # leaning (trochoid-like) crest
        s = (.5 + .5 * np.sin(th)) ** peak
        k = np.interp(x / w * 11, np.arange(12), knots)  # crest heights vary along the band
        top = base * h - amp * h * s * (.55 + .9 * k)
        return (y - top) / (thick * h)                 # filled water below the crest line
    return fn

def layer(fns, rng, body=.34, rim=.30):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    dx = (fbm(H, W, 180, rng, 3) - .5) * 26; dy = (fbm(H, W, 90, rng, 3) - .5) * 10
    f = np.maximum.reduce([fn(xx + dx, yy + dy, H, W) for fn in fns]) + (fbm(H, W, 40, rng, 3) - .5) * .12
    inside = (f > 0).astype(np.uint8)
    inside = cv2.morphologyEx(inside, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    dist = cv2.distanceTransform(inside, cv2.DIST_L2, 5)
    blot = fbm(H, W, 160, rng, 3); fine = fbm(H, W, 40, rng, 3)
    d = body * (.3 + 1.1 * blot * blot) * (.85 + .3 * fine)
    d += rim * np.exp(-dist / 2.0)                       # dried edge: the crest line
    d *= .25 + .75 * np.exp(-np.clip(f, 0, None) * 1.6)   # pigment pools at the crest, thins below
    d = np.where(inside > 0, d, 0).astype(np.float32)
    soft = cv2.GaussianBlur(d, (0, 0), 6)
    wet = np.clip((fbm(H, W, 220, rng, 2) - .62) / .2, 0, 1) * .6
    d = d * (1 - wet) + soft * wet * 1.1
    d += .025 * (rng.random((H, W)).astype(np.float32) - .5) * (d > .02)
    d *= np.clip((H - yy) / (.30 * H), 0, 1)              # fades out at the bottom, no hard edge
    fade = np.clip((np.arange(W) / W) * 14, 0, 1) * np.clip((1 - np.arange(W) / W) * 14, 0, 1)
    d *= fade[None, :]                                   # soft ends, no hard cut at the sides
    return np.clip(cv2.GaussianBlur(d, (0, 0), .8), 0, 1)

jobs = {
    'wave-back':  ([band(.22, .14, .12, .4, .30, seed=1), band(.36, .11, .09, 2.1, .30, seed=2)], 5),
    'wave-mid':   ([band(.48, .15, .14, 1.3, .28, seed=3), band(.60, .10, .10, 3.0, .26, seed=4)], 9),
    'wave-front': ([band(.72, .16, .17, 2.4, .24, seed=5)], 13),
}
for name, (fns, seed) in jobs.items():
    rng = np.random.default_rng(seed)
    g = layer(fns, rng)
    g = g / max(g.max(), 1e-6) * .95
    Image.fromarray((g * 255).astype(np.uint8), 'L').save(f'{out}/{name}.png'); print(name, (W, H))
