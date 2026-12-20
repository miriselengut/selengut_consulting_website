"""Paint the workshop icon drawings over the site's own watercolour patches.

Usage: python3 art-sources/scripts/paint_workshop_icons.py
(after draw_workshop_icons.py and render_workshop_icons.js)

Uses the designer's pink and blue watercolour shapes from design-v3/reference.html
in the same colours as the rest of the page, with the drawing in navy ink on top.
Writes art-sources/icons/workshops/NAME.png, 240 x 240 (shown at 120 px).
"""
import base64
import io
import pathlib
import re

import numpy as np
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[2]
INK = ROOT / "art-sources/icons/workshops-ink"
OUT = ROOT / "art-sources/icons/workshops"
NAVY, PINK, BLUE = (25, 47, 89), (228, 169, 191), (143, 163, 222)
SIZE = 240

# Watercolour patches behind each drawing: (shape, colour, opacity, box on the
# 600 x 600 drawing, turn in degrees).
WASHES = {
    "excuses": [("pool", BLUE, 0.66, (40, 330, 580, 540), 4), ("blot", PINK, 0.53, (250, 150, 560, 470), -10)],
    "relationships": [("blot", PINK, 0.5, (60, 120, 400, 420), 12), ("pool", BLUE, 0.66, (150, 210, 560, 400), -8)],
    "colorblind": [("blot", PINK, 0.56, (40, 60, 400, 380), -16), ("pool", BLUE, 0.63, (220, 330, 590, 520), 6)],
    "tension": [("swash", PINK, 0.63, (120, 40, 400, 520), -58), ("pool", BLUE, 0.63, (200, 300, 580, 500), 0)],
    "forest": [("blot", PINK, 0.5, (60, 60, 380, 340), 0), ("pool", BLUE, 0.66, (120, 380, 540, 540), -4)],
    "spark": [("blot", PINK, 0.59, (140, 220, 470, 540), 20), ("swash", PINK, 0.49, (300, 40, 520, 360), 30)],
    "character": [("pool", BLUE, 0.66, (60, 300, 560, 520), -10), ("blot", PINK, 0.53, (90, 110, 380, 400), 8)],
}


def washes():
    h = (ROOT / "design-v3/reference.html").read_text(encoding="utf-8")
    out = {}
    for name in ("blot", "swash", "pool"):
        i = h.index(f".art .{name}{{")
        data = re.search(r"url\(data:image/\w+;base64,([^)]+)\)", h[i:]).group(1)
        im = Image.open(io.BytesIO(base64.b64decode(data)))
        out[name] = im.getchannel("A") if "A" in im.getbands() else im.convert("L")
    return out


def main():
    shapes = washes()
    OUT.mkdir(parents=True, exist_ok=True)
    for name, layers in WASHES.items():
        canvas = Image.new("RGBA", (600, 600), (255, 255, 255, 0))
        for shape, colour, opacity, (x0, y0, x1, y1), turn in layers:
            m = shapes[shape].resize((x1 - x0, y1 - y0), Image.LANCZOS).rotate(turn, Image.BICUBIC, expand=True)
            a = (np.asarray(m, np.float32) * opacity).astype(np.uint8)
            layer = Image.new("RGBA", m.size, colour + (0,))
            layer.putalpha(Image.fromarray(a))
            spot = Image.new("RGBA", (600, 600), (255, 255, 255, 0))
            spot.alpha_composite(layer, (max(0, (x0 + x1 - m.width) // 2), max(0, (y0 + y1 - m.height) // 2))
                                 if m.width <= 600 and m.height <= 600 else (0, 0))
            canvas.alpha_composite(spot)
        ink = 255 - np.asarray(Image.open(INK / f"{name}.png").convert("L"), np.float32)
        layer = Image.new("RGBA", (600, 600), NAVY + (0,))
        layer.putalpha(Image.fromarray((ink * .96).astype(np.uint8)))
        canvas.alpha_composite(layer)
        # Trim to the drawing so all seven fill their square the same way.
        x0, y0, x1, y1 = canvas.getchannel("A").point(lambda v: 255 if v > 10 else 0).getbbox()
        side = int(max(x1 - x0, y1 - y0) * 1.04)
        cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
        square = Image.new("RGBA", (side, side), (255, 255, 255, 0))
        square.alpha_composite(canvas, (side // 2 - cx, side // 2 - cy))
        square.resize((SIZE, SIZE), Image.LANCZOS).save(OUT / f"{name}.png", optimize=True)
    print(f"paint_workshop_icons: wrote {len(WASHES)} icons to {OUT}")


if __name__ == "__main__":
    main()
