"""Califit reel covers v2 — editorial / premium look.
1080x1920. Deep black canvas, rounded photo cards with soft shadow, light grade + grain,
Anton headline with a single yellow accent, tracked Inter labels. Key content inside the
IG profile-grid crop (3:4, y 240..1680)."""
import os, random
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont, ImageChops

C = "/home/user/clients/covers/"
OUT = "/home/user/output/clients/covers/"
os.makedirs(OUT, exist_ok=True)
W, H = 1080, 1920
YEL = (255, 212, 0); WHT = (255, 255, 255); GRY = (170, 170, 170)
ANTON = os.path.expanduser("~/.fonts/Anton-Regular.ttf")
IXB = "/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf"
ISB = "/usr/share/fonts/opentype/inter/InterDisplay-SemiBold.otf"
IMD = "/usr/share/fonts/opentype/inter/InterDisplay-Medium.otf"
F = lambda p, s: ImageFont.truetype(p, s)
random.seed(7)


# ---------- image helpers ----------
def grade(im):
    im = ImageEnhance.Contrast(im).enhance(1.10)
    im = ImageEnhance.Color(im).enhance(0.90)
    im = ImageEnhance.Brightness(im).enhance(0.97)
    r, g, b = im.split()  # gentle warm/teal split
    r = r.point(lambda v: min(255, int(v * 1.02 + 2)))
    b = b.point(lambda v: int(v * 0.97))
    return Image.merge("RGB", (r, g, b))


def fit(im, w, h, fx=0.5, fy=0.5):
    s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = int((im.width - w) * fx); y = int((im.height - h) * fy)
    im = im.crop((x, y, x + w, y + h))
    return im.filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))


def rmask(w, h, r):
    m = Image.new("L", (w * 2, h * 2), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, w * 2 - 1, h * 2 - 1), r * 2, fill=255)
    return m.resize((w, h), Image.LANCZOS)


def vgrad(w, h, top_a, bot_a, start=0.0):
    """vertical alpha gradient (black) from top_a to bot_a, beginning at fraction start"""
    g = Image.new("L", (1, h))
    for y in range(h):
        t = 0 if y < start * h else (y - start * h) / max(1, (1 - start) * h)
        g.putpixel((0, y), int(top_a + (bot_a - top_a) * (t ** 1.6)))
    return g.resize((w, h))


def card(cv, im, box, fx=0.5, fy=0.5, r=34, shade_bottom=True):
    x, y, w, h = box
    ph = grade(fit(im, w, h, fx, fy)).convert("RGBA")
    if shade_bottom:  # soft darkening at the bottom for label legibility
        sh = Image.new("RGBA", (w, h), (0, 0, 0, 255)); sh.putalpha(vgrad(w, h, 0, 175, 0.62))
        ph.alpha_composite(sh)
    # drop shadow
    s = Image.new("RGBA", cv.size, (0, 0, 0, 0))
    ImageDraw.Draw(s).rounded_rectangle((x, y + 18, x + w, y + h + 18), r, fill=(0, 0, 0, 200))
    cv.alpha_composite(s.filter(ImageFilter.GaussianBlur(26)))
    m = rmask(w, h, r)
    cv.paste(ph, (x, y), m)
    # hairline edge
    e = Image.new("RGBA", cv.size, (0, 0, 0, 0))
    ImageDraw.Draw(e).rounded_rectangle((x, y, x + w - 1, y + h - 1), r, outline=(255, 255, 255, 38), width=2)
    cv.alpha_composite(e)


def canvas():
    cv = Image.new("RGB", (W, H), (8, 8, 8))
    glow = Image.new("L", (W, H), 0)
    ImageDraw.Draw(glow).ellipse((-300, 500, W + 300, 2000), fill=26)
    glow = glow.filter(ImageFilter.GaussianBlur(220))
    cv = Image.composite(Image.new("RGB", (W, H), (34, 32, 26)), cv, glow)
    return cv.convert("RGBA")


def grain(cv, amt=10):
    n = Image.effect_noise((W, H), 40).point(lambda v: 128 + (v - 128) * amt // 40)
    n = Image.merge("RGB", (n, n, n))
    base = cv.convert("RGB")
    return ImageChops.add(base, ImageChops.subtract(n, Image.new("RGB", (W, H), (128,) * 3)), 1, 0).convert("RGBA") \
        if False else Image.blend(base, ImageChops.overlay(base, n), 0.35).convert("RGBA")


# ---------- type helpers ----------
def tracked(d, x, y, text, font, fill, track, anchor="l"):
    ws = [d.textlength(c, font=font) for c in text]
    tot = sum(ws) + track * (len(text) - 1)
    if anchor == "c": x -= tot / 2
    elif anchor == "r": x -= tot
    for c, cw in zip(text, ws):
        d.text((x, y), c, font=font, fill=fill, anchor="ls"); x += cw + track
    return tot


def kicker(cv, left, right, y=282):
    d = ImageDraw.Draw(cv)
    f = F(IXB, 30)
    wl = sum(d.textlength(c, font=f) for c in left) + 6 * (len(left) - 1)
    wr = sum(d.textlength(c, font=f) for c in right) + 6 * (len(right) - 1) if right else 0
    sep = 46 if right else 0
    tot = 56 + wl + sep + wr; x = (W - tot) / 2
    d.rectangle((x, y - 13, x + 40, y - 9), fill=YEL)
    x += 56
    tracked(d, x, y, left, f, WHT, 6); x += wl
    if right:
        d.text((x + sep / 2, y - 2), "/", font=F(IMD, 30), fill=(110, 110, 110), anchor="ms")
        tracked(d, x + sep, y, right, f, YEL, 6)


def headline(cv, lines, top=330, size=150, maxw=960):
    d = ImageDraw.Draw(cv)
    y = top
    for segs in lines:
        s = size
        while sum(d.textlength(t, font=F(ANTON, s)) for t, _ in segs) > maxw: s -= 2
        f = F(ANTON, s)
        tw = sum(d.textlength(t, font=f) for t, _ in segs); x = (W - tw) / 2
        for t, col in segs:
            d.text((x, y - 0.31 * s), t, font=f, fill=col, anchor="la"); x += d.textlength(t, font=f)
        y += int(s * 1.02)
    return y


def label(cv, x, y, small, big, anchor="l", small_col=YEL):
    """two-line label: tracked small caps over Anton; (x,y) = baseline of big line"""
    d = ImageDraw.Draw(cv)
    fb = F(ANTON, 64)
    wb = d.textlength(big, font=fb)
    xb = x - wb if anchor == "r" else x
    sh = Image.new("RGBA", cv.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
    sd.text((xb + 2, y + 4), big, font=fb, fill=(0, 0, 0, 160), anchor="ls")
    cv.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
    d.text((xb, y), big, font=fb, fill=WHT, anchor="ls")
    tracked(d, x, y - 76, small, F(IXB, 24), small_col, 5, anchor=anchor)


def footer(cv):
    d = ImageDraw.Draw(cv)
    y = 1768
    d.line((W / 2 - 230, y - 62, W / 2 + 230, y - 62), fill=(60, 60, 60), width=2)
    f = F(ANTON, 40)
    t1, t2 = "CALIFIT", " COACH"
    w1 = tracked(ImageDraw.Draw(Image.new("RGB", (1, 1))), 0, 0, t1, f, WHT, 4)
    w2 = tracked(ImageDraw.Draw(Image.new("RGB", (1, 1))), 0, 0, t2, f, WHT, 4)
    x = (W - w1 - w2) / 2
    tracked(d, x, y, t1, f, YEL, 4); tracked(d, x + w1, y, t2, f, WHT, 4)
    tracked(d, W / 2, y + 44, "1-ON-1 ONLINE COACHING", F(ISB, 22), GRY, 5, anchor="c")


def live_window(cv, coach, x, y, w):
    h = round(coach.height * w / coach.width)
    ph = grade(coach.resize((w, h), Image.LANCZOS)).convert("RGBA")
    s = Image.new("RGBA", cv.size, (0, 0, 0, 0))
    ImageDraw.Draw(s).rounded_rectangle((x, y + 10, x + w, y + h + 10), 22, fill=(0, 0, 0, 210))
    cv.alpha_composite(s.filter(ImageFilter.GaussianBlur(16)))
    cv.paste(ph, (x, y), rmask(w, h, 22))
    e = Image.new("RGBA", cv.size, (0, 0, 0, 0)); ed = ImageDraw.Draw(e)
    ed.rounded_rectangle((x, y, x + w - 1, y + h - 1), 22, outline=(255, 212, 0, 255), width=4)
    # LIVE pill
    f = F(IXB, 22); t = "LIVE"; tw = sum(ed.textlength(c, font=f) for c in t) + 3 * 3
    px, py, pw_, ph_ = x + 16, y + 16, tw + 52, 38
    ed.rounded_rectangle((px, py, px + pw_, py + ph_), 19, fill=(0, 0, 0, 190))
    ed.ellipse((px + 14, py + 13, px + 26, py + 25), fill=(255, 59, 48, 255))
    tracked(ed, px + 36, py + 27, t, f, (255, 255, 255, 255), 3)
    cv.alpha_composite(e)
    return h


def save(cv, name):
    cv = grain(cv)
    cv.convert("RGB").save(OUT + name, quality=96, subsampling=0)
    print("saved", OUT + name)


L = lambda n: Image.open(C + n).convert("RGB")

# 1 — Mithun
cv = canvas()
kicker(cv, "CLIENT RESULT", "MITHUN")
headline(cv, [[("OFF THE WALL", WHT)], [("IN ", WHT), ("2 MONTHS", YEL)]], size=158)
y0, ch, cw, gap = 700, 950, 482, 36
card(cv, L("mA.png"), ((W - 2 * cw - gap) // 2, y0, cw, ch), fy=0.30)
card(cv, L("mB.png"), ((W + gap) // 2, y0, cw, ch), fy=0.30)
label(cv, (W - 2 * cw - gap) // 2 + 34, y0 + ch - 40, "BEFORE · NOV 2025", "ON THE WALL")
label(cv, (W + gap) // 2 + 34, y0 + ch - 40, "AFTER · JAN 2026", "FREESTANDING")
footer(cv); save(cv, "cover_r1_mithun.jpg")

# 2 — Apra push-ups
cv = canvas()
kicker(cv, "CLIENT RESULT", "APRA")
headline(cv, [[("FROM HER KNEES", WHT)], [("TO ", WHT), ("FULL PUSH-UPS", YEL)]], size=150)
cw, ch = 980, 450; x0 = (W - cw) // 2
card(cv, L("aA.png"), (x0, 690, cw, ch), fy=0.08, shade_bottom=False)
card(cv, L("aB.png"), (x0, 1186, cw, ch), fy=0.25, shade_bottom=False)
for yy, sm, bg in ((690, "BEFORE", "JULY 2022"), (1186, "AFTER", "APRIL 2023")):
    # label on a frosted tag, top-right (her head is on the left)
    d = ImageDraw.Draw(cv); fb = F(ANTON, 54); wb = d.textlength(bg, font=fb)
    tw_ = max(wb, 120) + 56; tx, ty = x0 + cw - 24 - tw_, yy + 24
    tag = Image.new("RGBA", cv.size, (0, 0, 0, 0))
    ImageDraw.Draw(tag).rounded_rectangle((tx, ty, tx + tw_, ty + 118), 18, fill=(10, 10, 10, 200))
    cv.alpha_composite(tag); d = ImageDraw.Draw(cv)
    tracked(d, tx + 28, ty + 40, sm, F(IXB, 22), YEL, 5)
    d.text((tx + 28, ty + 100), bg, font=fb, fill=WHT, anchor="ls")
footer(cv); save(cv, "cover_r2_apra_pushups.jpg")

# 3 — Apra headstand journey
cv = canvas()
kicker(cv, "CLIENT RESULT", "APRA")
headline(cv, [[("FROM HER KNEES", WHT)], [("TO A ", WHT), ("HEADSTAND", YEL)]], size=150)
cw, ch = 880, 950; x0 = (W - cw) // 2
card(cv, L("aH.png"), (x0, 690, cw, ch), fx=0.62, fy=0.18)
label(cv, x0 + 40, 690 + ch - 44, "FEBRUARY 2024", "HEADSTAND")
# 'where it started' window top-left of card (bright wall; she is centre-right)
iw, ih = 300, 210; ix, iy = x0 + 28, 690 + 28
ins = grade(fit(L("aA.png"), iw, ih, 0.3, 0.5)).convert("RGBA")
s = Image.new("RGBA", cv.size, (0, 0, 0, 0))
ImageDraw.Draw(s).rounded_rectangle((ix, iy + 8, ix + iw, iy + ih + 8), 20, fill=(0, 0, 0, 200))
cv.alpha_composite(s.filter(ImageFilter.GaussianBlur(14)))
cv.paste(ins, (ix, iy), rmask(iw, ih, 20))
e = Image.new("RGBA", cv.size, (0, 0, 0, 0)); ed = ImageDraw.Draw(e)
ed.rounded_rectangle((ix, iy, ix + iw - 1, iy + ih - 1), 20, outline=(255, 255, 255, 230), width=3)
ed.rounded_rectangle((ix + 12, iy + ih - 50, ix + 190, iy + ih - 12), 12, fill=(10, 10, 10, 210))
tracked(ed, ix + 26, iy + ih - 23, "JULY 2022", F(IXB, 22), (255, 212, 0, 255), 4)
cv.alpha_composite(e)
footer(cv); save(cv, "cover_r3_apra_headstand.jpg")

# 4 — Gunja
cv = canvas()
kicker(cv, "CLIENT RESULT", "GUNJA")
headline(cv, [[("3+ YEARS", WHT)], [("OF ", WHT), ("ONLINE COACHING", YEL)]], size=150)
cw, ch = 700, 950; x0 = (W - cw) // 2
card(cv, L("gS.png"), (x0, 690, cw, ch), fy=0.30)
label(cv, x0 + cw - 40, 690 + ch - 44, "STILL TRAINING", "2026", anchor="r")
footer(cv); save(cv, "cover_r4_gunja.jpg")

# 5 — What online coaching looks like
mf = L("m_full.png")
feed = mf.crop((432, 0, 1296, 1058)); coach = mf.crop((1291, 809, 1712, 1046))
cv = canvas()
kicker(cv, "1-ON-1", "LIVE · FROM ANYWHERE")
headline(cv, [[("ONLINE COACHING", WHT)], [("LOOKS LIKE ", WHT), ("THIS", YEL)]], size=150)
cw, ch = 820, 950; x0 = (W - cw) // 2
card(cv, feed, (x0, 690, cw, ch), fy=0.15)
live_window(cv, coach, x0 + cw - 330 - 26, 690 + 26, 330)
label(cv, x0 + 40, 690 + ch - 44, "MITHUN · JAN 2026", "LIVE SESSION")
footer(cv); save(cv, "cover_r5_online_coaching.jpg")


def tag(cv, box_x, box_y, small, big, side="r"):
    """frosted label tag inside a card corner; side r = anchored by its right edge"""
    d = ImageDraw.Draw(cv); fb = F(ANTON, 54); wb = d.textlength(big, font=fb)
    tw_ = max(wb, 120) + 56
    tx = box_x - tw_ if side == "r" else box_x
    t = Image.new("RGBA", cv.size, (0, 0, 0, 0))
    ImageDraw.Draw(t).rounded_rectangle((tx, box_y, tx + tw_, box_y + 118), 18, fill=(10, 10, 10, 200))
    cv.alpha_composite(t); d = ImageDraw.Draw(cv)
    tracked(d, tx + 28, box_y + 40, small, F(IXB, 22), YEL, 5)
    d.text((tx + 28, box_y + 100), big, font=fb, fill=WHT, anchor="ls")


# 6 — Yash: first pull-ups
cv = canvas()
kicker(cv, "CLIENT RESULT", "YASH")
headline(cv, [[("FROM HANGING", WHT)], [("TO ", WHT), ("PULL-UPS", YEL)]], size=158)
y0, ch, cw, gap = 700, 950, 482, 36
yAug = ImageEnhance.Brightness(L("yAug.png")).enhance(1.12)
card(cv, L("yFeb.png"), ((W - 2 * cw - gap) // 2, y0, cw, ch), fx=0.22, fy=0.0)
card(cv, yAug, ((W + gap) // 2, y0, cw, ch), fx=0.15, fy=0.0)
label(cv, (W - 2 * cw - gap) // 2 + 34, y0 + ch - 40, "BEFORE · FEB 2026", "LEARNING TO HANG")
label(cv, (W + gap) // 2 + 34, y0 + ch - 40, "AFTER · AUG 2026", "PULL-UPS")
footer(cv); save(cv, "cover_yash_pullups.jpg")

# 7 — Gunja: chair to floor push-ups
cv = canvas()
kicker(cv, "CLIENT RESULT", "GUNJA")
headline(cv, [[("FROM A CHAIR", WHT)], [("TO THE ", WHT), ("FLOOR", YEL)]], size=158)
cw, ch = 980, 450; x0 = (W - cw) // 2
card(cv, L("gChair.png"), (x0, 690, cw, ch), fy=0.55, shade_bottom=False)
card(cv, L("gFloor.png"), (x0, 1186, cw, ch), fy=0.75, shade_bottom=False)
tag(cv, x0 + 24, 690 + 24, "BEFORE", "JUNE 2023", side="l")
tag(cv, x0 + cw - 24, 1186 + 24, "AFTER", "MAY 2024", side="r")
footer(cv); save(cv, "cover_gunja_chair_to_floor.jpg")
