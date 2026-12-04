#!/usr/bin/env python3
"""Draw THE WORLD TODAY front page for Friday 4 December 2026.

A single 1024x1024 newspaper front page, drawn entirely with PIL
vector shapes and DejaVu text. No photos, no network, no clock and
no randomness: the same input always produces the same PNG bytes.

Usage: python3 draw.py /output/entry.png
"""

import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 40
PAPER = (253, 251, 244)
INK = (17, 17, 17)
RED = (139, 26, 26)
GREY = (96, 94, 88)
RULE = (170, 164, 148)

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")
SERIF_B = str(FONT_DIR / "DejaVuSerif-Bold.ttf")
SERIF = str(FONT_DIR / "DejaVuSerif.ttf")
SERIF_I = str(FONT_DIR / "DejaVuSerif-Italic.ttf")
SANS = str(FONT_DIR / "DejaVuSans.ttf")
SANS_B = str(FONT_DIR / "DejaVuSans-Bold.ttf")


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.truetype(SERIF, size)


def wrap(text, fnt, width):
    """Greedy word wrap; returns a list of lines that fit `width`."""
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if fnt.getlength(trial) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, width, text, fnt, leading, color=INK):
    """Draw wrapped left-aligned text; return y below the last line."""
    for line in wrap(text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def headline(draw, x, y, width, text, size, leading, color=INK):
    """Draw a wrapped bold serif headline; return y below it."""
    fnt = font(SERIF_B, size)
    for line in wrap(text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def kicker(draw, x, y, text):
    draw.text((x, y), text, font=font(SANS_B, 15), fill=RED)
    return y + 22


def rule(draw, x0, x1, y, width=1):
    draw.line([(x0, y), (x1, y)], fill=RULE, width=width)


def draw_rocket(draw, cx, top, h):
    """Small Falcon 9 silhouette: body, nose, fins, flame."""
    body_w, body_h = 16, int(h * 0.62)
    x0, y0 = cx - body_w // 2, top
    draw.polygon([(x0, y0 + 14), (cx, y0), (x0 + body_w, y0 + 14)], fill=INK)
    draw.rectangle([x0, y0 + 14, x0 + body_w, y0 + 14 + body_h], fill=INK)
    draw.polygon([(x0, y0 + 14 + body_h), (x0 - 8, y0 + 14 + body_h + 12),
                  (x0, y0 + 14 + body_h + 6)], fill=INK)
    draw.polygon([(x0 + body_w, y0 + 14 + body_h), (x0 + body_w + 8, y0 + 14 + body_h + 12),
                  (x0 + body_w, y0 + 14 + body_h + 6)], fill=INK)
    fy = y0 + 14 + body_h + 8
    draw.polygon([(cx - 5, fy), (cx + 5, fy), (cx, fy + 18)], fill=RED)
    draw.line([(cx - 22, fy + 24), (cx + 22, fy + 24)], fill=GREY, width=1)


def draw_satellite(draw, cx, cy):
    """Small satellite: bus, two panels, dish, antenna."""
    draw.rectangle([cx - 14, cy - 10, cx + 14, cy + 10], fill=INK)
    draw.rectangle([cx - 46, cy - 8, cx - 16, cy + 8], outline=INK, width=2)
    draw.rectangle([cx + 16, cy - 8, cx + 46, cy + 8], outline=INK, width=2)
    draw.line([(cx - 46, cy), (cx - 16, cy)], fill=INK, width=1)
    draw.line([(cx + 16, cy), (cx + 46, cy)], fill=INK, width=1)
    draw.line([(cx, cy - 10), (cx, cy - 26)], fill=INK, width=2)
    draw.ellipse([cx - 4, cy - 32, cx + 4, cy - 24], fill=RED)
    draw.arc([cx + 14, cy - 26, cx + 34, cy - 6], 270, 90, fill=INK, width=2)


def draw_chessboard(draw, x, y, sq=17):
    """4x4 board fragment with a white king and black queen."""
    for r in range(4):
        for c in range(4):
            if (r + c) % 2 == 0:
                draw.rectangle([x + c * sq, y + r * sq,
                                x + (c + 1) * sq, y + (r + 1) * sq], fill=INK)
    draw.text((x + 1 * sq + 2, y + 0 * sq), "K",
              font=font(SERIF_B, 12), fill=PAPER)
    draw.text((x + 2 * sq + 2, y + 3 * sq), "Q",
              font=font(SERIF_B, 12), fill=RED)
    draw.rectangle([x, y, x + 4 * sq, y + 4 * sq], outline=INK, width=1)


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    x0, x1 = MARGIN, W - MARGIN

    # ---- top line -------------------------------------------------
    d.text((x0, 26), "FRIDAY, 4 DECEMBER 2026",
           font=font(SANS_B, 15), fill=INK)
    right = "WORLD EDITION  •  No. 339"
    d.text((x1 - font(SANS_B, 15).getlength(right), 26), right,
           font=font(SANS_B, 15), fill=INK)

    # ---- masthead -------------------------------------------------
    mast = font(SERIF_B, 84)
    title = "THE WORLD TODAY"
    d.text(((W - mast.getlength(title)) / 2, 42), title, font=mast, fill=INK)
    rule(d, x0, x1, 134, 3)
    rule(d, x0, x1, 140, 1)

    # ---- lead story: Miami peace talks ----------------------------
    y = 152
    y = kicker(d, x0, y, "UKRAINE  •  PEACE TALKS")
    y = headline(d, x0, y, x1 - x0,
                 "Kremlin envoy heads to Miami for peace talks", 50, 58)
    y += 4
    y = para(d, x0, y, x1 - x0,
             "Dmitriev to meet Witkoff and Kushner on Saturday as Washington "
             "pushes its plan to end the war, after Moscow talks ended in deadlock.",
             font(SERIF_I, 19), 24, GREY)
    y += 8
    col_w = 462
    y1 = para(d, x0, y, col_w,
              "A Kremlin envoy will travel to Florida to discuss the US plan "
              "to end the war in Ukraine, a US official said on Thursday, in "
              "the latest round of shuttle diplomacy by the Trump administration.",
              font(SERIF, 15), 20)
    y2 = para(d, x0 + col_w + 20, y, col_w,
              "Kirill Dmitriev, who heads Russia's sovereign wealth fund, is "
              "due to meet US envoy Steve Witkoff and Jared Kushner in Miami "
              "on Saturday, after talks with Kyiv and European officials in Berlin.",
              font(SERIF, 15), 20)
    y = max(y1, y2) + 6
    rule(d, x0, x1, y, 1)

    # ---- second row: two stories ----------------------------------
    row2_y = y + 12
    half = 462
    # SpaceX, left
    draw_rocket(d, x0 + 24, row2_y, 40)
    ky = kicker(d, x0 + 56, row2_y + 6, "SPACE  •  DOUBLE LAUNCH DAY")
    hy = headline(d, x0, row2_y + 72, half, "Two Falcon 9s fly on a single day", 28, 33)
    by = para(d, x0, hy + 4, half,
              "SpaceX launches MDA's CHORUS radar satellites from Cape "
              "Canaveral at dawn, then flies the classified NROL-132 mission "
              "from Vandenberg in the afternoon.",
              font(SERIF, 15), 20)
    left_bottom = by
    # China space weapon, right
    rx = x0 + half + 20
    draw_satellite(d, rx + 24, row2_y + 34)
    ky = kicker(d, rx + 80, row2_y + 6, "SPACE  •  ORBITAL WEAPONS")
    hy = headline(d, rx, row2_y + 72, half, "Pentagon: China tested a weapon in orbit", 28, 33)
    by = para(d, rx, hy + 4, half,
              "China tested a kinetic space weapon in low orbit in late "
              "October, the Pentagon confirmed this week, after Reuters first "
              "reported the test. Beijing has not confirmed it.",
              font(SERIF, 15), 20)
    row2_bottom = max(left_bottom, by) + 10
    rule(d, x0, x1, row2_bottom, 1)

    # ---- third row: three stories ---------------------------------
    row3_y = row2_bottom + 12
    third = 300
    gap = 22
    # Tusk / Pegasus
    cx = x0
    ky = kicker(d, cx, row3_y, "POLAND  •  PEGASUS")
    hy = headline(d, cx, ky, third, "Tusk: my calls were tapped", 24, 29)
    b1 = para(d, cx, hy + 4, third,
              "Poland's PM says the previous PiS government wiretapped him, "
              "his family and his lawyer — even while he led the European "
              "Council. Prosecutors say 578 people were monitored.",
              font(SERIF, 15), 20)
    # Chess
    cx = x0 + third + gap
    ky = kicker(d, cx, row3_y, "CHESS  •  GENEVA")
    draw_chessboard(d, cx, ky + 4, sq=12)
    hy = headline(d, cx, ky + 4 + 48 + 6, third, "Sindarov still two clear", 24, 29)
    b2 = para(d, cx, hy + 4, third,
              "Game 8 in Geneva ended in a 41-move draw, leaving challenger "
              "Javokhir Sindarov 5–3 up on champion D. Gukesh. Game 9 is today.",
              font(SERIF, 15), 20)
    # Russian fuel
    cx = x0 + 2 * (third + gap)
    ky = kicker(d, cx, row3_y, "ENERGY  •  RUSSIA")
    hy = headline(d, cx, ky, third, "Russia runs low on petrol", 24, 29)
    b3 = para(d, cx, hy + 4, third,
              "Refining has fallen to its lowest in over 20 years after "
              "Ukrainian drone strikes, with petrol output down about a "
              "quarter in November. Pumps ration fuel.",
              font(SERIF, 15), 20)
    row3_bottom = max(b1, b2, b3) + 8
    rule(d, x0, x1, row3_bottom, 1)

    # ---- bottom strip: also today ---------------------------------
    y = row3_bottom + 10
    y = kicker(d, x0, y, "ALSO TODAY")
    y = para(d, x0, y, x1 - x0,
             "Kim Jong Un ends his state visit to China, the first by a North "
             "Korean leader in 44 years.  •  The UAE quits the Quad group on "
             "Sudan.  •  The UN seeks $2.8bn to fight hunger in the Horn of Africa.",
             font(SERIF, 15), 20)
    rule(d, x0, x1, H - 46, 1)
    foot = ("THE WORLD TODAY  •  Friday 4 December 2026  •  Sources: AP, Reuters, "
            "Chess.com, Florida Today, Rigzone, CNN")
    ff = font(SANS, 12)
    d.text(((W - ff.getlength(foot)) / 2, H - 36), foot, font=ff, fill=GREY)
    return img


def main():
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.png")
    out.parent.mkdir(parents=True, exist_ok=True)
    img = build()
    img.save(out, format="PNG")
    out.chmod(0o644)
    print(f"drew {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
