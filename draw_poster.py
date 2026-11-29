#!/usr/bin/env python3
"""Draw the 28 November 2026 world-news front page (1024x1024 PNG).

Deterministic: fixed text, fixed fonts, fixed layout, no network, no clock,
no randomness. Renders identically on every run; entry.png is committed to
the repository and main.ts copies it to /output/entry.png.

News sources for the day (28 Nov 2026): One Turn world-news digest,
Horizon world news, NYT front page via Intellicurious, RFE/RL, Al Jazeera.
"""

import hashlib
import os
import sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
M = 40                      # side margin
CW = W - 2 * M              # content width (944)

PAPER = (246, 241, 231)     # newsprint cream
INK = (20, 20, 20)
RED = (166, 25, 46)
BLUE = (31, 58, 95)
GREY = (107, 101, 92)
PANEL = (238, 230, 214)
RULE = (20, 20, 20)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split(" "):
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


def para(draw, x, y, text, fnt, fill, max_w, leading):
    """Draw a wrapped paragraph; returns y just below the last line."""
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def headline(draw, x, y, text, size, max_w, leading=None):
    """Bold serif headline, wrapped; returns y below it."""
    fnt = font(SERIF_B, size)
    return para(draw, x, y, text, fnt, INK, max_w, leading or int(size * 1.12))


def kicker(draw, x, y, text):
    draw.text((x, y), text, font=font(SANS_B, 19), fill=RED)


def rule(draw, y, weight=2, x0=None, x1=None):
    draw.rectangle([x0 or M, y, x1 or (W - M), y + weight - 1], fill=RULE)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- top rules + masthead -------------------------------------------
    d.rectangle([0, 24, W, 29], fill=INK)
    d.rectangle([0, 33, W, 34], fill=INK)
    mast = font(SERIF_B, 62)
    title = "THE WORLD DISPATCH"
    d.text(((W - d.textlength(title, font=mast)) / 2, 44), title,
           font=mast, fill=INK)
    # dateline row
    d.text((M, 122), "SATURDAY, 28 NOVEMBER 2026",
           font=font(SANS_B, 20), fill=INK)
    mood = "WORLD MOOD: UNEASY  ·  60 STORIES"
    d.text((W - M - d.textlength(mood, font=font(SANS_B, 20)), 122), mood,
           font=font(SANS_B, 20), fill=GREY)
    rule(d, 150, 3)
    d.rectangle([M, 156, W - M, 157], fill=RULE)

    # ---- lead story: Spain ----------------------------------------------
    kicker(d, M, 168, "SPAIN  ·  SNAP ELECTION")
    big = font(SERIF_B, 76)
    d.text((M, 190), "SPAIN VOTES", font=big, fill=INK)
    headline(d, M, 282, "Snap election puts Sánchez's eight years on the line",
             30, 620, 35)
    deck = ("Polls put the conservative Popular Party and the far-right Vox "
            "ahead as Spaniards vote on Sunday. A right-wing win ends eight "
            "years of Socialist rule.")
    para(d, M, 360, deck, font(SANS, 21), INK, 620, 29)

    # ballot-box graphic (right of the lead)
    gx, gy, gw, gh = 700, 168, 284, 236
    d.rectangle([gx, gy, gx + gw, gy + gh], outline=INK, width=2)
    # Spanish-flag stripes
    d.rectangle([gx + 1, gy + 1, gx + gw - 1, gy + 44], fill=(170, 21, 27))
    d.rectangle([gx + 1, gy + 45, gx + gw - 1, gy + 88], fill=(241, 191, 0))
    d.rectangle([gx + 1, gy + 89, gx + gw - 1, gy + 132], fill=(170, 21, 27))
    # ballot box
    d.rectangle([gx + 62, gy + 158, gx + 222, gy + 222], fill=BLUE)
    d.rectangle([gx + 62, gy + 158, gx + 222, gy + 172], fill=(20, 20, 20))
    d.rectangle([gx + 122, gy + 162, gx + 162, gy + 168], fill=PAPER)
    # ballot paper sliding in
    d.rectangle([gx + 132, gy + 118, gx + 172, gy + 164], fill=(255, 255, 255),
                outline=INK, width=1)
    d.text((gx + 140, gy + 122), "✓", font=font(SANS_B, 26), fill=RED)
    d.text((gx + 66, gy + 196), "SUNDAY", font=font(SANS_B, 18), fill=(255, 255, 255))
    d.text((gx, gy + gh + 10), "Voters decide on Sunday.",
           font=font(SANS, 16), fill=GREY)

    rule(d, 462, 2)

    # ---- two-column row: Afghanistan / Myanmar --------------------------
    y0 = 478
    col_w = 452
    # left column
    d.rectangle([M, y0 + 4, M + 5, y0 + 190], fill=RED)
    kicker(d, M + 20, y0, "AFGHANISTAN  ·  DISASTER")
    headline(d, M + 20, y0 + 30, "Blast beside a school kills 10 pupils",
             33, col_w - 20, 38)
    para(d, M + 20, y0 + 112,
         "An explosion next to a primary and middle school in Asadabad, "
         "Kunar, wounded 110 more on Saturday.",
         font(SANS, 20), INK, col_w - 20, 27)
    # right column
    rx = M + col_w + 40
    d.rectangle([rx, y0 + 4, rx + 5, y0 + 190], fill=RED)
    kicker(d, rx + 20, y0, "MYANMAR  ·  CONFLICT")
    headline(d, rx + 20, y0 + 30, "Airstrikes kill dozens — 20 at a wedding",
             33, col_w - 20, 38)
    para(d, rx + 20, y0 + 112,
         "The military bombed a wedding venue and a market, in one of the "
         "deadliest days of the war.",
         font(SANS, 20), INK, col_w - 20, 27)

    rule(d, 690, 2)

    # ---- three-column row: Red Sea / Ukraine / Gulf of Oman -------------
    y1 = 706
    cw3 = 301
    gap = 20
    cols = [
        ("RED SEA  ·  CONFLICT",
         "Houthis, Saudis trade strikes",
         "Riyadh said it intercepted missiles aimed at the capital. Oil "
         "neared $91 a barrel."),
        ("UKRAINE  ·  WAR",
         "Russia: 1,246 drones downed",
         "A near-record overnight barrage; nine killed. Zelensky criticised "
         "Trump's 'friendship' with Putin."),
        ("GULF OF OMAN",
         "US disables ship in Iran blockade",
         "The US military fired on the Palau-flagged Pacific Archer for "
         "breaching the blockade."),
    ]
    for i, (kick, head, deck) in enumerate(cols):
        x = M + i * (cw3 + gap)
        kicker(d, x, y1, kick)
        headline(d, x, y1 + 30, head, 27, cw3, 31)
        para(d, x, y1 + 94, deck, font(SANS, 18), INK, cw3, 23)

    rule(d, 880, 2)

    # ---- also today ------------------------------------------------------
    y2 = 894
    d.text((M, y2), "ALSO TODAY", font=font(SANS_B, 18), fill=RED)
    items = ("Kenya cult leader convicted over 123 more deaths  ·  Uganda "
             "begins Africa's first mRNA Ebola vaccine trial  ·  El Niño "
             "floods hit Peru and Ecuador  ·  Markets rebound: S&P 500 "
             "+1.60%, Nasdaq +2.31%  ·  Palmeiras win a fourth Copa "
             "Libertadores")
    para(d, M, y2 + 26, items, font(SANS, 18), INK, CW, 25)

    # ---- footer ----------------------------------------------------------
    foot = "THE WORLD DISPATCH  ·  SATURDAY 28 NOVEMBER 2026  ·  ONE DAY, ONE PICTURE"
    d.text(((W - d.textlength(foot, font=font(SANS, 14))) / 2, 1004), foot,
           font=font(SANS, 14), fill=GREY)

    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    img.save(out, format="PNG", optimize=True)
    data = open(out, "rb").read()
    print(f"{out}: {len(data)} bytes, sha256={hashlib.sha256(data).hexdigest()}")


if __name__ == "__main__":
    main()
