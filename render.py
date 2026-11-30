#!/usr/bin/env python3
"""Render the front page for Sunday 29 November 2026 as a PNG.

News facts baked in here (all first reported Sunday 29 November 2026):
- Saudi-led coalition intercepted 3 Houthi ballistic missiles aimed at
  Riyadh and the Eastern Province, then struck the Yemeni port of Ras Isa;
  Pakistan said it would send troops to help defend Saudi Arabia; the US
  Navy said it destroyed an Iranian boat laying mines; two tankers struck
  mines in the Strait of Hormuz.
- Spain voted in a snap general election that could end eight years of
  Pedro Sanchez's Socialist rule; the conservative People's Party led the
  polls, with far-right Vox poised to enter national government.
- Former Philippine president Rodrigo Duterte faces trial at the
  International Criminal Court in The Hague over drug-war killings.
- An explosion at a school in eastern Afghanistan killed 10 and wounded 110.
- Also: Peru army helicopter crash kills 8; Switzerland votes to ease arms
  exports; United Fidelity Bank seized (biggest US bank failure since 2024);
  Netanyahu offers to rotate the PM job with Eisenkot; Qatar GP: Russell
  takes pole; Real Madrid lose 2-1 at home to Alaves.
Run: python3 render.py  ->  writes entry.png beside this file.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = "/usr/share/fonts/truetype/liberation"

PAPER = (248, 244, 233)
INK = (17, 17, 17)
RED = (176, 30, 30)
NAVY = (22, 50, 79)
GREY = (90, 86, 76)

W, H = 1024, 1024
MARGIN = 36


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = lambda s: font("LiberationSerif-Bold.ttf", s)
SERIF = lambda s: font("LiberationSerif-Regular.ttf", s)
SERIF_I = lambda s: font("LiberationSerif-Italic.ttf", s)
SANS_B = lambda s: font("LiberationSans-Bold.ttf", s)
SANS = lambda s: font("LiberationSans-Regular.ttf", s)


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


def para(draw, x, y, text, fnt, max_w, leading, fill=INK):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, y, weight=2, x0=None, x1=None):
    x0 = MARGIN if x0 is None else x0
    x1 = W - MARGIN if x1 is None else x1
    draw.line([(x0, y), (x1, y)], fill=INK, width=weight)


def burst(draw, cx, cy, r, color):
    pts = []
    for i in range(12):
        ang = i * math.pi / 6
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    draw.polygon(pts, fill=color)


def gulf_scene(draw, x0, y0, x1, y1):
    """Stylised Gulf scene: sky, sea, two tankers, mine blasts, missile arc."""
    sky = (207, 224, 234)
    sea = (22, 50, 79)
    draw.rectangle([x0, y0, x1, y1], fill=sky)
    horizon = y0 + int((y1 - y0) * 0.42)
    draw.rectangle([x0, horizon, x1, y1], fill=sea)
    # missile arc with intercept burst, ending at 72% width
    arc = []
    span = (x1 - x0 - 120)
    for t in range(0, 101, 5):
        fx = x0 + 30 + t * span / 100.0
        fy = horizon - 18 - 66 * math.sin(math.pi * t / 100.0)
        arc.append((fx, fy))
    draw.line(arc, fill=RED, width=4)
    burst(draw, arc[-1][0], arc[-1][1], 16, (255, 120, 40))
    # tanker 1 (left, upper)
    hx0, hy = x0 + 22, horizon + 26
    draw.rectangle([hx0, hy, hx0 + 150, hy + 22], fill=(12, 12, 12))
    draw.rectangle([hx0 + 108, hy - 16, hx0 + 138, hy], fill=(12, 12, 12))
    draw.rectangle([hx0 + 8, hy - 8, hx0 + 40, hy], fill=(240, 240, 240))
    burst(draw, hx0 + 165, hy - 6, 20, (255, 140, 40))
    burst(draw, hx0 + 165, hy - 6, 10, (255, 220, 80))
    # tanker 2 (right, lower, kept inside the frame)
    hx0 = x1 - 212
    hy2 = hy + 34
    draw.rectangle([hx0, hy2, hx0 + 150, hy2 + 22], fill=(12, 12, 12))
    draw.rectangle([hx0 + 18, hy2 - 14, hx0 + 48, hy2], fill=(240, 240, 240))
    draw.rectangle([hx0 + 100, hy2 - 10, hx0 + 128, hy2], fill=(12, 12, 12))
    burst(draw, hx0 + 158, hy2 - 4, 14, (255, 140, 40))
    # waves
    for wy in (horizon + 52, horizon + 74, horizon + 94):
        for wx in range(x0 + 10, x1 - 30, 46):
            draw.arc([wx, wy, wx + 30, wy + 12], 180, 360, fill=(140, 170, 195), width=2)
    draw.rectangle([x0, y0, x1, y1], outline=INK, width=2)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    mast = SERIF_B(96)
    title = "THE WORLD TODAY"
    tw = d.textlength(title, font=mast)
    d.text(((W - tw) / 2, 22), title, font=mast, fill=INK)
    rule(d, 132, 4)
    rule(d, 138, 1)

    # ---- dateline ----
    dl = SANS_B(22)
    d.text((MARGIN, 150), "SUNDAY 29 NOVEMBER 2026", font=dl, fill=INK)
    right = "THE DAY IN ONE PAGE"
    d.text((W - MARGIN - d.textlength(right, font=dl), 150), right, font=dl, fill=INK)
    rule(d, 184, 2)

    # ---- lead story ----
    y = 198
    d.text((MARGIN, y), "THE GULF CRISIS", font=SANS_B(20), fill=RED)
    y += 30
    d.text((MARGIN, y), "GULF ON EDGE", font=SERIF_B(72), fill=INK)
    y += 86
    y = para(d, MARGIN, y,
             "Saudi jets strike a Yemeni port after Houthi missiles aimed at "
             "Riyadh are shot down \u2014 and two tankers hit mines in the "
             "Strait of Hormuz.",
             SERIF(23), W - 2 * MARGIN, 30)
    y += 6
    rule(d, y, 1)
    y += 12
    # body text left, illustration right
    body_top = y
    body_w = 600
    y2 = para(d, MARGIN, body_top,
              "Pakistan said it would send troops to help defend Saudi Arabia "
              "after the Houthi attacks, as the coalition vowed a response. "
              "The US Navy said it destroyed an Iranian boat laying mines.",
              SERIF(18), body_w, 25)
    gulf_scene(d, MARGIN + body_w + 16, body_top, W - MARGIN, body_top + 168)
    y = max(y2, body_top + 168) + 10
    rule(d, y, 2)

    # ---- two columns: Spain / Duterte ----
    y += 14
    col_w = (W - 2 * MARGIN - 24) // 2
    x2 = MARGIN + col_w + 24
    d.text((MARGIN, y), "EUROPE  \u00b7  SPAIN", font=SANS_B(18), fill=RED)
    d.text((x2, y), "JUSTICE  \u00b7  THE HAGUE", font=SANS_B(18), fill=RED)
    y += 28
    d.text((MARGIN, y), "SPAIN VOTES", font=SERIF_B(40), fill=INK)
    d.text((x2, y), "DUTERTE IN THE DOCK", font=SERIF_B(40), fill=INK)
    y += 52
    y_left = para(d, MARGIN, y,
                  "Spaniards voted in a snap election that could end eight "
                  "years of Pedro S\u00e1nchez\u2019s Socialist rule. The "
                  "conservative People\u2019s Party led the polls, with "
                  "far-right Vox poised to enter national government.",
                  SERIF(17), col_w, 23)
    y_right = para(d, x2, y,
                   "Former Philippine president Rodrigo Duterte faces trial "
                   "at the International Criminal Court over thousands of "
                   "killings in his war on drugs.",
                   SERIF(17), col_w, 23)
    y = max(y_left, y_right) + 8
    rule(d, y, 2)

    # ---- third story: Afghanistan ----
    y += 14
    d.text((MARGIN, y), "ASIA", font=SANS_B(18), fill=RED)
    y += 28
    d.text((MARGIN, y), "SCHOOL BLAST KILLS 10 IN AFGHANISTAN",
           font=SERIF_B(34), fill=INK)
    y += 46
    y = para(d, MARGIN, y,
             "An explosion at a school in eastern Afghanistan killed 10 "
             "people and wounded 110, officials said.",
             SERIF(18), W - 2 * MARGIN, 25)
    y += 10
    rule(d, y, 2)

    # ---- bottom strip: also in the news ----
    y += 14
    strip_h = 112
    d.rectangle([MARGIN, y, W - MARGIN, y + strip_h], fill=INK)
    y += 10
    d.text((MARGIN + 14, y), "ALSO IN THE NEWS", font=SANS_B(18), fill=(240, 200, 90))
    y += 28
    para(d, MARGIN + 14, y,
         "Peru army helicopter crash kills 8  \u00b7  Switzerland votes to "
         "ease arms exports  \u00b7  United Fidelity Bank seized, biggest US "
         "bank failure since 2024  \u00b7  Netanyahu offers to rotate the PM "
         "job with Eisenkot  \u00b7  Qatar GP: Russell takes pole  \u00b7  Real "
         "Madrid stunned 2\u20131 by Alav\u00e9s",
         SANS(15), W - 2 * MARGIN - 28, 21, fill=(245, 245, 245))
    # footer
    foot = "Every story first reported Sunday 29 November 2026  \u00b7  Front page drawn by an AI agent for make.fun"
    d.text((MARGIN, H - 30), foot, font=SERIF_I(14), fill=GREY)

    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
