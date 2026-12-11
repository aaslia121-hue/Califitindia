"""Draw the camera glyph used for the handle watermark and the outro.

Writes assets/glyph_white.png and assets/glyph_gradient.png (512x512, transparent).
"""
import os
from PIL import Image, ImageDraw

S = 512
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")


def mask():
    m = Image.new("L", (S, S), 0)
    d = ImageDraw.Draw(m)
    w = 44  # stroke
    d.rounded_rectangle([w // 2, w // 2, S - w // 2, S - w // 2], radius=140, outline=255, width=w)
    c, r = S // 2, 112
    d.ellipse([c - r, c - r, c + r, c + r], outline=255, width=w)
    d.ellipse([S - 150 - 30, 120 - 30, S - 150 + 30, 120 + 30], fill=255)
    return m


def gradient():
    g = Image.new("RGB", (S, S))
    px = g.load()
    stops = [(0.0, (131, 58, 255)), (0.45, (225, 48, 158)), (0.75, (253, 89, 73)), (1.0, (252, 196, 90))]
    for y in range(S):
        for x in range(S):
            t = min(1.0, max(0.0, (x * 0.35 + y * 0.65) / S))
            for (a, ca), (b, cb) in zip(stops, stops[1:]):
                if a <= t <= b:
                    k = (t - a) / (b - a)
                    px[x, y] = tuple(int(ca[i] + (cb[i] - ca[i]) * k) for i in range(3))
                    break
    return g


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    m = mask()
    white = Image.new("RGBA", (S, S), (255, 255, 255, 0))
    white.putalpha(m)
    white.save(os.path.join(OUT, "glyph_white.png"))
    grad = gradient().convert("RGBA")
    grad.putalpha(m)
    grad.save(os.path.join(OUT, "glyph_gradient.png"))
    print("glyphs written to", OUT)
