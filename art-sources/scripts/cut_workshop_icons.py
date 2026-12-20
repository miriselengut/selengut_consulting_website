"""Cut the seven round workshop icons out of the owner's flyer picture.

Usage: python3 art-sources/scripts/cut_workshop_icons.py FLYER_IMAGE

The flyer itself is not kept in the repository. Each icon is found near its
known spot with a circle search, cut on a soft round edge just outside its
ring, and saved at twice its size (art-sources/icons/workshops/NAME.png) for
sharp phone screens. build/make_live_v3.py puts them on the workshop cards.
"""
import pathlib
import sys

import cv2
import numpy as np
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "art-sources/icons/workshops"
# Rough centre of each icon on the 953 x 1536 flyer.
SPOTS = {
    "excuses": (70, 552), "relationships": (543, 534), "colorblind": (70, 862),
    "tension": (533, 862), "forest": (68, 1095), "spark": (533, 1095), "character": (72, 1308),
}
SIZE = 176


def main():
    im = cv2.imread(sys.argv[1])
    if im is None or im.shape[:2] != (1536, 953):
        sys.exit("cut_workshop_icons: expected the 953 x 1536 flyer picture")
    gray = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
    rgb = cv2.cvtColor(im, cv2.COLOR_BGR2RGB).astype(np.float32)
    yy, xx = np.mgrid[0:im.shape[0], 0:im.shape[1]]
    OUT.mkdir(parents=True, exist_ok=True)
    for name, (gx, gy) in SPOTS.items():
        x0, y0 = max(0, gx - 80), max(0, gy - 80)
        sub = cv2.medianBlur(gray[y0:gy + 80, x0:gx + 80], 3)
        c = cv2.HoughCircles(sub, cv2.HOUGH_GRADIENT, 1, 40, param1=80, param2=25, minRadius=30, maxRadius=60)
        cx, cy, r = c[0][0]
        cx, cy = cx + x0, cy + y0
        # Walk outwards until the colour matches the card around the icon.
        dist = np.hypot(xx - cx, yy - cy)
        bg = np.median(rgb[(dist > r + 9) & (dist < r + 14)], axis=0)
        edge = r
        for rad in np.arange(r - 4, r + 8, .5):
            ring = (dist >= rad) & (dist < rad + .5)
            if np.abs(rgb[ring] - bg).sum(axis=1).mean() > 18:
                edge = rad + .5
        edge += .5
        # Crop, enlarge two times, and give it a soft round edge.
        half = int(np.ceil(edge)) + 2
        box = (int(round(cx)) - half, int(round(cy)) - half, int(round(cx)) + half, int(round(cy)) + half)
        crop = Image.fromarray(cv2.cvtColor(im, cv2.COLOR_BGR2RGB)).crop(box)
        scale = SIZE / (2 * edge)
        big = crop.resize((round(crop.width * scale), round(crop.height * scale)), Image.LANCZOS)
        ox = (cx - box[0]) * scale - SIZE / 2
        oy = (cy - box[1]) * scale - SIZE / 2
        big = big.crop((round(ox), round(oy), round(ox) + SIZE, round(oy) + SIZE)).convert("RGBA")
        k = 4
        my, mx = np.mgrid[0:SIZE * k, 0:SIZE * k]
        inside = (np.hypot(mx + .5 - SIZE * k / 2, my + .5 - SIZE * k / 2) <= SIZE * k / 2 - k * .5).astype(np.float32)
        alpha = inside.reshape(SIZE, k, SIZE, k).mean(axis=(1, 3))
        # Outside the ring, let the card colour fade away so no pale halo is left.
        pix = np.asarray(big.convert("RGB"), dtype=np.float32)
        gy2, gx2 = np.mgrid[0:SIZE, 0:SIZE]
        outer = np.hypot(gx2 + .5 - SIZE / 2, gy2 + .5 - SIZE / 2) > r * scale
        keep = np.clip(np.abs(pix - bg).sum(axis=2) / 45, 0, 1)
        alpha = np.where(outer, alpha * keep, alpha)
        big.putalpha(Image.fromarray((alpha * 255).round().astype(np.uint8)))
        big.save(OUT / f"{name}.png", optimize=True)
        print(f"{name}: centre {cx:.0f},{cy:.0f}  ring {r:.1f}  cut at {edge:.1f}")


if __name__ == "__main__":
    main()
