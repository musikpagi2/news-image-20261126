#!/usr/bin/env python3
"""Draw the front page for THE WORLD TODAY — Thursday, 26 November 2026.

Fresh build, drawn in this session from news first reported on 26 Nov 2026.
Output: entry.png, 768x1024 JPEG.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 768, 1024
PAPER = (247, 243, 232)
INK = (18, 18, 18)
RED = (178, 34, 34)
GREY = (90, 88, 80)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, fill=INK, leading=None, align="left", max_w=None):
    if leading is None:
        leading = int(fnt.size * 1.25)
    for line in lines:
        lx = x + (max_w - draw.textlength(line, font=fnt)) / 2 if align == "center" else x
        draw.text((lx, y), line, font=fnt, fill=fill)
        y += leading
    return y


def fit_font(draw, text, path, start, max_w):
    size = start
    while size > 10:
        f = font(path, size)
        if draw.textlength(text, font=f) <= max_w:
            return f
        size -= 2
    return font(path, 10)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=2)
MX = 36
CW = W - 2 * MX  # 696

# ---- Masthead ----
y = 20
mast = fit_font(d, "THE WORLD TODAY", SERIF_B, 60, CW)
y = text_block(d, MX, y, ["THE WORLD TODAY"], mast, align="center", max_w=CW)
y += 2
d.line([(MX, y), (W - MX, y)], fill=INK, width=3)
y += 5
d.line([(MX, y), (W - MX, y)], fill=INK, width=1)
y += 8
date_f = font(SANS_B, 21)
y = text_block(d, MX, y, ["THURSDAY, 26 NOVEMBER 2026"], date_f, align="center", max_w=CW)
y += 4
d.line([(MX, y), (W - MX, y)], fill=INK, width=1)
y += 12

# ---- Lead story: Gulf ----
kick = font(SANS_B, 16)
d.text((MX, y), "MIDDLE EAST", font=kick, fill=RED)
y += 22
lead_h = font(SERIF_B, 36)
y = text_block(d, MX, y, wrap(d, "GULF ON EDGE AS DRONES HIT SAUDI REFINERY", lead_h, CW),
               lead_h, leading=41)
y += 4

# ---- Illustration: refinery at dusk (drawn on its own layer so nothing
#      spills past the panel edge) ----
IX, IY, IW, IH = MX, y, CW, 165
panel = Image.new("RGB", (IW, IH), PAPER)
p = ImageDraw.Draw(panel)
sky_top, sky_bot = (32, 42, 74), (232, 128, 52)
for i in range(IH):
    t = i / IH
    r = int(sky_top[0] + (sky_bot[0] - sky_top[0]) * t)
    g = int(sky_top[1] + (sky_bot[1] - sky_top[1]) * t)
    b = int(sky_top[2] + (sky_bot[2] - sky_top[2]) * t)
    p.line([(0, i), (IW, i)], fill=(r, g, b))
# Sun, upper left
p.ellipse([48, 18, 102, 72], fill=(255, 214, 120))
sil = (24, 22, 26)
base = IH - 30
# storage tanks
for tx, tw in [(20, 90), (130, 110), (480, 100)]:
    p.rectangle([tx, base - 52, tx + tw, base], fill=sil)
    p.ellipse([tx, base - 62, tx + tw, base - 42], fill=sil)
# distillation columns
for tx, th, tw in [(270, 118, 34), (320, 136, 28), (600, 108, 30)]:
    p.rectangle([tx, base - th, tx + tw, base], fill=sil)
    p.ellipse([tx, base - th - 10, tx + tw, base - th + 10], fill=sil)
# smoke above two columns
for cx, cy, r in [(287, base - 138, 20), (306, base - 150, 24),
                  (334, base - 156, 20), (615, base - 126, 18)]:
    p.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(140, 136, 130))
# flare stack with flame
fx = 390
p.rectangle([fx, base - 100, fx + 12, base], fill=sil)
p.polygon([(fx - 6, base - 100), (fx + 18, base - 100), (fx + 6, base - 124)],
          fill=(255, 170, 30))
p.polygon([(fx, base - 100), (fx + 12, base - 100), (fx + 6, base - 118)],
          fill=(255, 220, 90))
# ground + water
p.rectangle([0, base, IW, IH], fill=(16, 20, 30))
# tanker on the water
tx0, ty = 60, base + 6
p.rectangle([tx0, ty, tx0 + 230, ty + 18], fill=(200, 60, 40))
p.rectangle([tx0 + 28, ty - 18, tx0 + 95, ty], fill=(200, 60, 40))
p.rectangle([tx0 + 112, ty - 14, tx0 + 175, ty], fill=(220, 200, 90))
p.rectangle([tx0 + 190, ty - 24, tx0 + 212, ty], fill=(240, 240, 235))
p.line([(12, base + 26), (IW - 12, base + 26)], fill=(90, 110, 140), width=2)
img.paste(panel, (IX, IY))
d.rectangle([IX, IY, IX + IW, IY + IH], outline=INK, width=2)
y = IY + IH + 5
cap_f = font(SERIF_I, 14)
y = text_block(d, MX, y,
               ["Smoke over Ras Tanura, Saudi Arabia, after Houthi drones targeted the refinery."],
               cap_f, fill=GREY)
y += 4
lead_b = font(SERIF, 18)
y = text_block(d, MX, y, wrap(d, "Saudi defences shot down four drones over Ras Tanura, the "
                                  "kingdom's biggest refinery, as Houthi strikes spread to Red "
                                  "Sea ports. Tankers struck mines in the Strait of Hormuz; "
                                  "Brent crude climbed above $93.", lead_b, CW), lead_b, leading=22)
y += 8
d.line([(MX, y), (W - MX, y)], fill=INK, width=1)
y += 10

# ---- Two columns: Trade | Space ----
col_w = 336
col2_x = MX + col_w + 24
y0 = y
bottoms = []
for cx, kicker, head, body in [
    (MX, "TRADE", "US UNVEILS NEW TARIFFS ON 14 PARTNERS",
     "Washington proposes duties of up to 20% — 45% on some Chinese goods — after an "
     "eight-month probe into excess factory capacity. China, the EU, Japan and South "
     "Korea are among the targets."),
    (col2_x, "SPACE", "PAKISTAN'S FIRST ASTRONAUT HEADS FOR TIANGONG",
     "Muhammad Zeeshan Ali will fly aboard China's Shenzhou-24 to the Tiangong space "
     "station — the first foreign astronaut to visit the Chinese station."),
]:
    cy = y0
    d.text((cx, cy), kicker, font=kick, fill=RED)
    cy += 22
    hf = font(SERIF_B, 23)
    cy = text_block(d, cx, cy, wrap(d, head, hf, col_w), hf, leading=27)
    cy += 4
    bf = font(SERIF, 15)
    cy = text_block(d, cx, cy, wrap(d, body, bf, col_w), bf, leading=19)
    bottoms.append(cy)
y = max(bottoms) + 8
d.line([(MX, y), (W - MX, y)], fill=INK, width=1)
y += 10

# ---- Full-width story: Russia ----
d.text((MX, y), "UKRAINE", font=kick, fill=RED)
y += 22
hf = font(SERIF_B, 26)
y = text_block(d, MX, y, wrap(d, "RUSSIA'S OWN FIGURES PUT WAR DEAD NEAR 500,000", hf, CW),
               hf, leading=30)
y += 3
bf = font(SERIF, 16)
y = text_block(d, MX, y, wrap(d, "Moscow's own data show nearly half a million Russian military "
                                  "deaths in the war in Ukraine, a toll laid bare as the fighting "
                                  "grinds on into another winter.", bf, CW), bf, leading=20)
y += 8
d.line([(MX, y), (W - MX, y)], fill=INK, width=1)
y += 8

# ---- Briefs ----
brief_f = font(SANS, 14)
briefs = [
    "COLOMBIA — Police storm a supermarket and free 20 hostages held for 17 hours.",
    "CHESS — World champion Gukesh takes on Sindarov in Geneva for the world title.",
    "INDIA — Nation marks Constitution Day, 18 years on from the 26/11 Mumbai attacks.",
]
for b in briefs:
    d.text((MX + 12, y), "•", font=brief_f, fill=RED)
    y = text_block(d, MX + 28, y, wrap(d, b, brief_f, CW - 24), brief_f, leading=17)
    y += 1
y += 4
d.line([(MX, y), (W - MX, y)], fill=INK, width=1)
y += 6
foot_f = font(SANS, 13)
text_block(d, MX, y, ["THE WORLD TODAY  •  26 NOVEMBER 2026  •  All stories as reported on the day."],
           foot_f, fill=GREY, align="center", max_w=CW)

img.save("entry.png", "JPEG", quality=88, optimize=True)
print("saved entry.png", img.size, "final y:", y)
