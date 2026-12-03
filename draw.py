#!/usr/bin/env python3
"""Build the front page for Thursday 3 December 2026.

A lead story on top, then five short stories in rows, then a footer
with four more briefs. All six main stories were first reported on
3 December 2026. Run with python3 draw.py; it writes entry.png.
"""
from PIL import Image, ImageDraw, ImageFont

CANVAS = (1024, 1024)
BG = (250, 248, 240)
DARK = (15, 23, 42)
CRIMSON = (178, 34, 34)
NAVY = (23, 58, 130)
TEAL = (11, 105, 105)
AMBER = (166, 110, 12)
WHITE = (255, 255, 255)
MUTED = (71, 85, 105)
LINE = (203, 199, 186)

BOLD_SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
BOLD_SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
PLAIN_SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"


def load(path, size):
    return ImageFont.truetype(path, size)


def split_lines(painter, sentence, face, limit):
    out, current = [], ""
    for piece in sentence.split():
        trial = (current + " " + piece).strip()
        if painter.textlength(trial, font=face) <= limit:
            current = trial
        else:
            out.append(current)
            current = piece
    out.append(current)
    return out


def banner(painter):
    painter.rectangle([0, 0, 1024, 96], fill=DARK)
    painter.text((512, 48), "THE WORLD TODAY", font=load(BOLD_SERIF, 58),
                 fill=WHITE, anchor="mm")
    painter.rectangle([0, 96, 1024, 148], fill=CRIMSON)
    painter.text((512, 122), "THURSDAY 3 DECEMBER 2026  •  WORLD NEWS IN ONE PAGE",
                 font=load(BOLD_SANS, 22), fill=WHITE, anchor="mm")


def lead(painter):
    painter.rounded_rectangle([28, 168, 996, 392], radius=16, fill=WHITE,
                              outline=LINE, width=2)
    painter.rectangle([28, 168, 996, 176], fill=CRIMSON)
    painter.text((56, 196), "LEAD  •  CHINA", font=load(BOLD_SANS, 20), fill=CRIMSON)
    painter.text((56, 232), "Kim Jong Un arrives", font=load(BOLD_SERIF, 44), fill=DARK)
    painter.text((56, 282), "in Beijing", font=load(BOLD_SERIF, 44), fill=DARK)
    body = ("North Korea's leader begins his first state visit to China "
            "in fifteen years, meeting Xi Jinping as Beijing and "
            "Pyongyang pledge closer ties.")
    y = 336
    for row in split_lines(painter, body, load(PLAIN_SANS, 22), 900):
        painter.text((56, y), row, font=load(PLAIN_SANS, 22), fill=MUTED)
        y += 28


def row(painter, top, kicker, shade, title, detail):
    painter.rounded_rectangle([28, top, 996, top + 92], radius=12, fill=WHITE,
                              outline=LINE, width=2)
    painter.ellipse([48, top + 22, 96, top + 70], fill=shade)
    painter.text((72, top + 46), kicker[0], font=load(BOLD_SANS, 26),
                 fill=WHITE, anchor="mm")
    painter.text((112, top + 16), kicker, font=load(BOLD_SANS, 18), fill=shade)
    painter.text((112, top + 42), title, font=load(BOLD_SERIF, 26), fill=DARK)
    painter.text((112, top + 72), detail, font=load(PLAIN_SANS, 18), fill=MUTED)


def footer(painter):
    painter.rounded_rectangle([28, 920, 996, 1000], radius=12, fill=DARK)
    painter.text((52, 934), "ALSO TODAY", font=load(BOLD_SANS, 18), fill=(232, 203, 122))
    note = ("Trump clears Syria for US military aid  •  Epstein estate's $35m "
            "settlement approved  •  UAE quits the Sudan peace group")
    y = 960
    for row in split_lines(painter, note, load(PLAIN_SANS, 17), 920):
        painter.text((52, y), row, font=load(PLAIN_SANS, 17), fill=WHITE)
        y += 22


def build():
    sheet = Image.new("RGB", CANVAS, BG)
    pen = ImageDraw.Draw(sheet)
    banner(pen)
    lead(pen)
    items = [
        ("INDIA", NAVY, "India redraws its parliament",
         "Lok Sabha passes the Delimitation Bill: 790 seats become 850."),
        ("GERMANY", TEAL, "Germany plans $7bn space defence",
         "Berlin to boost its armed forces' capabilities in space."),
        ("WEST BANK", AMBER, "Israel demolishes six settler outposts",
         "A rare crackdown on outposts blamed for attacks on Palestinians."),
        ("MAURITANIA", CRIMSON, "224 feared dead as a migrant boat sinks",
         "A boat carrying 300 people capsizes off the Mauritanian coast."),
        ("UKRAINE", NAVY, "Rubio warns the war could spill over",
         "US warns of unimaginable dangers as strikes kill 25 in Ukraine."),
    ]
    top = 412
    for kicker, shade, title, detail in items:
        row(pen, top, kicker, shade, title, detail)
        top += 102
    footer(pen)
    sheet.save("entry.png", optimize=True)


if __name__ == "__main__":
    build()
