#!/usr/bin/env python3
"""Draw THE WORLD TODAY front page for Friday 4 December 2026.

1024x1024 newspaper front page, drawn entirely with PIL. All stories are
real news verified against reporting published 3-4 December 2026:
- Ukraine peace talks move to Miami (Reuters/Al Jazeera live blog)
- SpaceX Falcon 9 MDA CHORUS launch, booster B1090 flight 15 (Florida Today)
- Pentagon confirms China's anti-satellite weapon test (TheQRD/Standard Topic)
- World Chess Championship Game 9, Sindarov leads 4.5-2.5 (Chess.com)
- Tusk alleges Pegasus wiretapping by former Polish government (TheQRD)
- Russian petrol output down 24% in November (Reuters via The Silk Paradox)
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 229)
INK = (17, 17, 17)
RED = (163, 22, 33)
NAVY = (28, 48, 84)
GREY = (90, 86, 76)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def F(path, size):
    return ImageFont.truetype(path, size)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def wrap(text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def para(text, font, x, y, width, leading, color=INK):
    for line in wrap(text, font, width):
        d.text((x, y), line, font=font, fill=color)
        y += leading
    return y

def rule(y, x0=36, x1=988, width=2):
    d.line([(x0, y), (x1, y)], fill=INK, width=width)

def kicker(text, x, y, size=20):
    f = F(SANS_B, size)
    d.text((x, y), text, font=f, fill=RED)
    return y + size + 7

MX, MX2 = 36, 988

# ---------- top dateline ----------
f_date = F(SANS_B, 20)
d.text((MX, 18), "FRIDAY, 4 DECEMBER 2026", font=f_date, fill=INK)
right = "PRICE: ONE DOLLAR  •  No. 338"
d.text((MX2 - d.textlength(right, font=f_date), 18), right, font=f_date, fill=INK)
rule(48, width=3)

# ---------- masthead (font sized to fit) ----------
title = "THE WORLD TODAY"
size = 96
while size > 40:
    f_mast = F(SERIF_B, size)
    if d.textlength(title, font=f_mast) <= 940:
        break
    size -= 2
d.text(((W - d.textlength(title, font=f_mast)) / 2, 54), title, font=f_mast, fill=INK)
f_tag = F(SERIF, 22)
tag = "The world, in one page."
d.text(((W - d.textlength(tag, font=f_tag)) / 2, 54 + size + 12), tag, font=f_tag, fill=GREY)
rule(54 + size + 46, width=2)
d.line([(MX, 54 + size + 50), (MX2, 54 + size + 50)], fill=INK, width=1)

# ---------- lead story: Ukraine / Miami talks ----------
lead_top = 54 + size + 62
lx, lw = MX, 610
y = lead_top
y = kicker("UKRAINE  •  PEACE TALKS", lx, y)
f_lead = F(SERIF_B, 46)
for ln in ["MIAMI TALKS", "AFTER KREMLIN", "DEADLOCK"]:
    d.text((lx, y), ln, font=f_lead, fill=INK)
    y += 52
y += 8
y = para(
    "Trump's envoys Witkoff and Kushner meet Ukrainian officials in "
    "Florida on Thursday, after hours at the Kremlin produced no "
    "breakthrough. 91 nations at the UN demand Russia return Ukraine's "
    "deported children.",
    F(SERIF, 20), lx, y, lw, 26)
lead_bottom = y
# globe illustration panel (right of lead)
px0, py0, px1 = 676, lead_top, 988
py1 = lead_bottom - 6
d.rectangle([px0, py0, px1, py1], fill=NAVY, outline=INK, width=2)
cx = (px0 + px1) // 2
cy = (py0 + py1) // 2 - 14
r = min((px1 - px0) // 2 - 42, (py1 - py0) // 2 - 46)
d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(246, 241, 229), width=3)
d.ellipse([cx - r // 2, cy - r, cx + r // 2, cy + r], outline=(246, 241, 229), width=2)
d.line([(cx - r, cy), (cx + r, cy)], fill=(246, 241, 229), width=2)
d.line([(cx - r + 16, cy - r // 2 - 8), (cx + r - 16, cy - r // 2 - 8)],
       fill=(246, 241, 229), width=2)
d.line([(cx - r + 16, cy + r // 2 + 8), (cx + r - 16, cy + r // 2 + 8)],
       fill=(246, 241, 229), width=2)
d.text((cx + 6, cy + r // 2), "\u2605", font=F(SANS_B, 24), fill=(255, 205, 60))
f_cap = F(SANS_B, 18)
cap = "MIAMI  •  THURSDAY"
d.text(((px0 + px1 - d.textlength(cap, font=f_cap)) / 2, py1 - 30), cap,
       font=f_cap, fill=(246, 241, 229))

div2 = lead_bottom + 10
rule(div2, width=2)

# ---------- row 2: SpaceX | China ASAT ----------
y = div2 + 12
f_h2 = F(SERIF_B, 30)
# SpaceX (left)
x, w = MX, 452
y2 = kicker("SPACE", x, y)
for ln in wrap("FALCON FLIES FOR THE 15TH TIME", f_h2, w):
    d.text((x, y2), ln, font=f_h2, fill=INK)
    y2 += 36
y2 += 4
end_left = para(
    "A Falcon 9 lifts off from Cape Canaveral at 7:55 a.m. Friday "
    "carrying MDA's CHORUS radar satellites. Booster B1090 makes its "
    "15th flight and lands back at the Cape.",
    F(SERIF, 19), x, y2, w, 25)
# ASAT (right)
x, w = 536, 452
y2 = kicker("SPACE  •  DEFENCE", x, y)
for ln in wrap("PENTAGON: CHINA TESTED SPACE WEAPON", f_h2, w):
    d.text((x, y2), ln, font=f_h2, fill=INK)
    y2 += 36
y2 += 4
end_right = para(
    "The Pentagon confirms China tested an anti-satellite weapon in "
    "low-Earth orbit, a test Washington says threatens US national "
    "security.",
    F(SERIF, 19), x, y2, w, 25)

div3 = max(end_left, end_right) + 10
rule(div3, width=2)

# ---------- row 3: chess | Poland | Russia petrol ----------
y = div3 + 10
col_w = 296
gap = 20
cols = [MX, MX + col_w + gap, MX + 2 * (col_w + gap)]
f_h3 = F(SERIF_B, 24)
f_b3 = F(SERIF, 17)
ends = []

x = cols[0]
y3 = kicker("CHESS  •  GENEVA", x, y, size=18)
for ln in wrap("GAME 9: SINDAROV, TWO UP, HAS WHITE", f_h3, col_w):
    d.text((x, y3), ln, font=f_h3, fill=INK)
    y3 += 29
y3 += 4
ends.append(para(
    "The challenger leads champion Gukesh 4\u00bd\u20132\u00bd after seven "
    "games in Geneva. Game 9 is played on Friday; Gukesh needs wins to "
    "keep his crown.",
    f_b3, x, y3, col_w, 23))

x = cols[1]
y3 = kicker("POLAND", x, y, size=18)
for ln in wrap("TUSK: OLD REGIME TAPPED MY PHONE", f_h3, col_w):
    d.text((x, y3), ln, font=f_h3, fill=INK)
    y3 += 29
y3 += 4
ends.append(para(
    "PM Donald Tusk alleges the previous Law and Justice government "
    "intercepted his calls with Pegasus spyware and exposed data to an "
    "Israeli vendor.",
    f_b3, x, y3, col_w, 23))

x = cols[2]
y3 = kicker("RUSSIA  •  ENERGY", x, y, size=18)
for ln in wrap("PETROL OUTPUT DOWN A QUARTER", f_h3, col_w):
    d.text((x, y3), ln, font=f_h3, fill=INK)
    y3 += 29
y3 += 4
ends.append(para(
    "Russian petrol output fell 24% in November from October, Reuters "
    "reports, as Ukrainian drones hit 16 large refineries in under a "
    "month.",
    f_b3, x, y3, col_w, 23))

foot_rule = max(ends) + 14
rule(foot_rule, width=1)
f_foot = F(SANS, 15)
foot = ("Compiled from reporting by Reuters, Florida Today, Chess.com and others"
        "  •  Friday 4 December 2026")
d.text(((W - d.textlength(foot, font=f_foot)) / 2, foot_rule + 6), foot,
       font=f_foot, fill=GREY)

print("lead_bottom", lead_bottom, "div2", div2, "div3", div3,
      "row3 ends", ends, "foot_rule", foot_rule)
img.save("entry.png", optimize=True)
print("saved entry.png")
