#!/usr/bin/env python3
"""Draw "The World Today: 3 December 2026" -- a one-image newspaper
front page summing up the day's world news. Everything is drawn in
code with Pillow: no photographs, no network at runtime.

Run:  python3 draw.py        (writes entry.png next to this file)
"""

import math
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

# --- canvas -----------------------------------------------------------------
W, H = 1280, 1840
M = 56                      # outer margin
COL = W - 2 * M             # content width

# --- palette ----------------------------------------------------------------
PAPER = (247, 243, 232)
INK = (20, 20, 20)
SOFT = (74, 74, 66)
RED = (180, 35, 24)
NAVY = (27, 42, 74)
GOLD = (201, 162, 39)
SKY_TOP = (176, 205, 228)
SKY_BOT = (238, 222, 190)
RULE = (160, 152, 132)
CARD = (255, 255, 255)
CARD_LINE = (205, 198, 182)

# --- fonts ------------------------------------------------------------------
FD = "/usr/share/fonts/truetype/dejavu"
SERIF_B = os.path.join(FD, "DejaVuSerif-Bold.ttf")
SERIF = os.path.join(FD, "DejaVuSerif.ttf")
SANS = os.path.join(FD, "DejaVuSans.ttf")
SANS_B = os.path.join(FD, "DejaVuSans-Bold.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


F_TITLE = font(SERIF_B, 96)
F_DATE = font(SANS_B, 24)
F_KICK = font(SANS_B, 26)
F_HEAD = font(SERIF_B, 58)
F_HEAD2 = font(SERIF_B, 40)
F_SUB = font(SERIF, 30)
F_BODY = font(SANS, 27)
F_SMALL = font(SANS, 24)
F_TICK = font(SANS_B, 24)
F_FOOT = font(SANS, 22)


# --- helpers ----------------------------------------------------------------
def wrap(draw, text, fnt, max_w):
    """Greedy word wrap, returns a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, fill, max_w, leading=None):
    """Draw wrapped paragraph; returns y just below the last line."""
    if leading is None:
        leading = int(fnt.size * 1.32)
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def star_points(cx, cy, r_out, r_in, rot=-90):
    pts = []
    for i in range(10):
        r = r_out if i % 2 == 0 else r_in
        a = math.radians(rot + i * 36)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def draw_star(draw, cx, cy, r, fill):
    draw.polygon(star_points(cx, cy, r, r * 0.42), fill=fill)


def rr(draw, box, rad, fill=None, outline=None, width=1):
    draw.rounded_rectangle(box, radius=rad, fill=fill,
                           outline=outline, width=width)


def flag_china(draw, x, y, w, h):
    """Five-star red flag, simplified but recognisable."""
    draw.rectangle([x, y, x + w, y + h], fill=(222, 41, 16))
    draw_star(draw, x + w * 0.22, y + h * 0.28, h * 0.20, (255, 222, 0))
    for sx, sy in ((0.48, 0.16), (0.62, 0.30), (0.60, 0.52), (0.46, 0.60)):
        draw_star(draw, x + w * sx, y + h * sy, h * 0.09, (255, 222, 0))


def flag_nk(draw, x, y, w, h):
    """North Korean flag: blue / white / red / white / blue bands,
    white disc with a red star."""
    b = h * 0.14
    draw.rectangle([x, y, x + w, y + b], fill=(23, 84, 180))
    draw.rectangle([x, y + b, x + w, y + h - b], fill=(255, 255, 255))
    draw.rectangle([x, y + b + h * 0.05, x + w, y + h - b - h * 0.05],
                   fill=(237, 28, 36))
    draw.rectangle([x, y + h - b, x + w, y + h], fill=(23, 84, 180))
    cx, cy = x + w * 0.30, y + h * 0.5
    draw.ellipse([cx - h * 0.24, cy - h * 0.24, cx + h * 0.24, cy + h * 0.24],
                 fill=(255, 255, 255))
    draw_star(draw, cx, cy, h * 0.17, (237, 28, 36))


# --- lead illustration: red carpet in Beijing -------------------------------
def lead_scene(draw, x, y, w, h):
    # sky gradient
    for i in range(h):
        t = i / max(h - 1, 1)
        c = tuple(int(SKY_TOP[k] + (SKY_BOT[k] - SKY_TOP[k]) * t)
                  for k in range(3))
        draw.line([(x, y + i), (x + w, y + i)], fill=c)
    # sun
    sx, sy = x + w - 130, y + 78
    draw.ellipse([sx - 46, sy - 46, sx + 46, sy + 46], fill=(244, 196, 66))
    # distant skyline
    base = y + h - 150
    for bx, bw, bh in ((30, 90, 120), (150, 70, 170), (250, 110, 100),
                       (w - 380, 90, 150), (w - 260, 70, 110),
                       (w - 160, 110, 180)):
        draw.rectangle([x + bx, base - bh, x + bx + bw, base],
                       fill=(120, 130, 150))
    # Great Hall silhouette
    hall_x0, hall_x1 = x + w * 0.30, x + w * 0.70
    hall_top = y + 120
    draw.rectangle([hall_x0, hall_top, hall_x1, base], fill=(122, 32, 24))
    draw.rectangle([hall_x0 - 18, hall_top - 26, hall_x1 + 18, hall_top],
                   fill=(96, 24, 18))
    for i in range(9):
        cx = hall_x0 + 34 + i * ((hall_x1 - hall_x0 - 68) / 8)
        draw.rectangle([cx - 7, hall_top + 26, cx + 7, base - 6],
                       fill=(247, 243, 232))
    # flag poles on the hall
    for fx in (hall_x0 + 60, hall_x1 - 60):
        draw.line([(fx, hall_top - 96), (fx, hall_top - 26)],
                  fill=INK, width=4)
    flag_china(draw, hall_x0 + 64, hall_top - 96, 62, 42)
    flag_nk(draw, hall_x1 - 126, hall_top - 96, 62, 42)
    # ground + red carpet
    draw.rectangle([x, base, x + w, y + h], fill=(88, 92, 96))
    draw.polygon([(x + w * 0.42, y + h), (x + w * 0.58, y + h),
                  (x + w * 0.52, base), (x + w * 0.48, base)],
                 fill=(178, 34, 34))
    draw.line([(x + w * 0.42, y + h), (x + w * 0.48, base)],
              fill=(255, 215, 0), width=3)
    draw.line([(x + w * 0.58, y + h), (x + w * 0.52, base)],
              fill=(255, 215, 0), width=3)
    # armoured train, bottom left
    tx, ty = x + 36, y + h - 118
    draw.rounded_rectangle([tx, ty, tx + 330, ty + 74], radius=14,
                           fill=(38, 74, 48))
    draw.rectangle([tx + 8, ty + 12, tx + 322, ty + 30], fill=(24, 52, 34))
    for i in range(6):
        wx = tx + 26 + i * 50
        draw.rounded_rectangle([wx, ty + 40, wx + 34, ty + 62], radius=4,
                               fill=(255, 236, 160))
    draw.ellipse([tx + 52, ty + 74, tx + 84, ty + 92], fill=INK)
    draw.ellipse([tx + 246, ty + 74, tx + 278, ty + 92], fill=INK)
    # gun-salute puffs
    for px, py, pr in ((x + w * 0.72, y + 66, 16), (x + w * 0.80, y + 96, 12),
                       (x + w * 0.66, y + 108, 10)):
        draw.ellipse([px - pr, py - pr, px + pr, py + pr],
                     fill=(255, 255, 255), outline=(200, 200, 200))
    # two tiny figures shaking hands on the carpet
    hx, hy = x + w * 0.50, base + 34
    for ox in (-22, 22):
        draw.ellipse([hx + ox - 8, hy - 8, hx + ox + 8, hy + 8], fill=(30, 30, 30))
        draw.rectangle([hx + ox - 7, hy + 8, hx + ox + 7, hy + 44],
                       fill=(30, 30, 30))
        draw.line([(hx + ox, hy + 14), (hx, hy + 22)], fill=(30, 30, 30),
                  width=4)


# --- small story icons -------------------------------------------------------
def icon_spain(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(245, 222, 160))
    for i, bh in enumerate((34, 62, 96)):
        bx = x + 28 + i * 44
        draw.rectangle([bx, y + h - 22 - bh, bx + 32, y + h - 22],
                       fill=(RED if i == 2 else NAVY))
    draw.line([(x + 16, y + h - 22), (x + w - 16, y + h - 22)],
              fill=INK, width=3)
    draw.rectangle([x + w - 62, y + 16, x + w - 16, y + 44], fill=(255, 255, 255),
                   outline=INK, width=2)
    draw.line([(x + w - 56, y + 30), (x + w - 22, y + 30)], fill=RED, width=4)


def icon_kyiv(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(31, 42, 66))
    for bx, bw, bh in ((14, 34, 62), (58, 26, 88), (94, 40, 52)):
        draw.rectangle([x + bx, y + h - bh, x + bx + bw, y + h],
                       fill=(90, 102, 130))
        for wy in range(3):
            draw.rectangle([x + bx + 7, y + h - bh + 10 + wy * 18,
                            x + bx + 15, y + h - bh + 20 + wy * 18],
                           fill=(255, 220, 90))
    cx, cy = x + w - 42, y + 34
    draw_star(draw, cx, cy, 26, (255, 190, 60))
    draw_star(draw, cx, cy, 12, (255, 240, 160))


def icon_nepal(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(214, 232, 240))
    draw.polygon([(x + 8, y + h), (x + w * 0.42, y + 26),
                  (x + w * 0.72, y + h)], fill=(94, 116, 140))
    draw.polygon([(x + w * 0.42, y + 26), (x + w * 0.56, y + 62),
                  (x + w * 0.30, y + 62)], fill=(255, 255, 255))
    draw.polygon([(x + w * 0.55, y + h), (x + w * 0.86, y + 46),
                  (x + w - 6, y + h)], fill=(70, 92, 116))
    for wy in (h - 34, h - 20):
        draw.arc([x + 10, y + wy - 8, x + w - 10, y + wy + 14],
                 start=200, end=340, fill=(38, 110, 160), width=4)


def icon_hormuz(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(16, 66, 96))
    for wy in (h - 40, h - 24, h - 10):
        draw.arc([x + 6, y + wy - 8, x + w - 6, y + wy + 12],
                 start=200, end=340, fill=(120, 190, 220), width=4)
    draw.rectangle([x + 22, y + 52, x + w - 22, y + 78], fill=(40, 40, 40))
    draw.rectangle([x + 52, y + 30, x + 76, y + 52], fill=(120, 120, 120))
    draw.line([(x + 64, y + 14), (x + 64, y + 30)], fill=INK, width=3)
    fx, fy = x + w - 44, y + 34
    draw.ellipse([fx - 14, fy - 20, fx + 14, fy + 8], fill=(255, 140, 30))
    draw.ellipse([fx - 7, fy - 30, fx + 7, fy - 8], fill=(255, 210, 80))


# --- story card --------------------------------------------------------------
def story_card(draw, x, y, w, h, kicker, headline, body, icon_fn):
    rr(draw, [x, y, x + w, y + h], 10, fill=CARD, outline=CARD_LINE, width=2)
    iw, ih = 168, 118
    icon_fn(draw, x + 18, y + 18, iw, ih)
    tx = x + 18 + iw + 18
    tw = w - (18 + iw + 18) - 18
    draw.text((tx, y + 16), kicker, font=F_KICK, fill=RED)
    hy = para(draw, tx, y + 50, headline, F_HEAD2, INK, tw, leading=46)
    para(draw, x + 18, max(hy + 6, y + 150), body, F_BODY, SOFT,
         w - 36, leading=35)


# --- page --------------------------------------------------------------------
def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead
    d.text(((W - d.textlength("THE WORLD TODAY", font=F_TITLE)) / 2, 30),
           "THE WORLD TODAY", font=F_TITLE, fill=INK)
    d.line([(M, 148), (W - M, 148)], fill=INK, width=4)
    d.line([(M, 156), (W - M, 156)], fill=INK, width=1)
    date = "THURSDAY  3  DECEMBER  2026"
    d.text(((W - d.textlength(date, font=F_DATE)) / 2, 168), date,
           font=F_DATE, fill=SOFT)
    d.text((M, 168), "No. 337", font=F_DATE, fill=SOFT)
    d.text((W - M - d.textlength("ONE DAY, ONE PAGE", font=F_DATE), 168),
           "ONE DAY, ONE PAGE", font=F_DATE, fill=SOFT)

    # lead story
    ly = 224
    d.text((M, ly), "LEAD STORY  —  BEIJING", font=F_KICK, fill=RED)
    hy = para(d, M, ly + 38,
              "Kim Jong Un wraps up first state visit to China since 1982",
              F_HEAD, INK, COL, leading=66)
    sub = ("Arriving by armoured train to a 21-gun salute, the North Korean "
           "leader held talks and tea with Xi Jinping, then toured Tianjin "
           "before heading home — Beijing's bid to pull Pyongyang closer.")
    sy = para(d, M, hy + 8, sub, F_SUB, SOFT, COL, leading=38)
    scene_y = sy + 18
    scene_h = 480
    lead_scene(d, M, scene_y, COL, scene_h)
    d.rectangle([M, scene_y, M + COL, scene_y + scene_h], outline=INK, width=3)
    cap = ("The Great Hall of the People, Beijing — Kim's three-day visit "
           "ended on Thursday 3 December.")
    d.text((M, scene_y + scene_h + 10), cap, font=F_SMALL, fill=SOFT)

    # story grid
    gy = scene_y + scene_h + 52
    gw = (COL - 24) // 2
    gh = 280
    stories = [
        ("SPAIN", "Spain turns right",
         "The People's Party (132 seats) and Vox (52) win a majority; Pedro "
         "Sánchez concedes after eight years, on record turnout near 80%.",
         icon_spain),
        ("UKRAINE", "Kyiv shopping centre hit",
         "A Russian strike kills at least four in Kyiv; Germany summons "
         "Russia's ambassador after its embassy is damaged.",
         icon_kyiv),
        ("NEPAL", "Nepal declares 4,000 flood dead",
         "Nearly 4,000 people missing since August's floods are formally "
         "declared dead.",
         icon_nepal),
        ("STRAIT OF HORMUZ", "Tanker hit by mine, ablaze",
         "An oil tanker explodes and catches fire after striking a sea mine "
         "leaving the Strait of Hormuz, the IRGC navy says.",
         icon_hormuz),
    ]
    for i, (kick, head, body, icon) in enumerate(stories):
        cx = M + (i % 2) * (gw + 24)
        cy = gy + (i // 2) * (gh + 20)
        story_card(d, cx, cy, gw, gh, kick, head, body, icon)

    # ticker + footer
    ty = gy + 2 * gh + 20 + 22
    d.rectangle([M, ty, W - M, ty + 88], fill=NAVY)
    tick1 = ("ALSO TODAY  —  Europa Clipper swings past Earth to Jupiter")
    tick2 = ("Nvidia chief faces Senate over China   •   Eisenkot nears "
             "unseating Netanyahu")
    d.text((M + 18, ty + 12), tick1, font=F_TICK, fill=(255, 255, 255))
    d.text((M + 18, ty + 48), tick2, font=F_TICK, fill=(255, 255, 255))
    d.line([(M, H - 62), (W - M, H - 62)], fill=RULE, width=1)
    foot = ("Drawn entirely in code — no photographs.  Sources: Reuters, AP, "
            "Just Security, 3 Dec 2026.")
    d.text((M, H - 48), foot, font=F_FOOT, fill=SOFT)

    img.save(OUT, "PNG")
    return OUT


if __name__ == "__main__":
    print("wrote", build())
