#!/usr/bin/env python3
"""Draw the 2026-12-06 news image in a Famicom/NES RPG style.

Layout: a central retro game screen for the top story (two A.I.
robots, USA vs China, with a nervous globe between them), four
corner boxes for the other stories, and an RPG message window
along the bottom carrying the No.1 headline and summary.
All text is English. Output is a 1024x1024 PNG next to this script.
"""

import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
OUT = Path(__file__).resolve().parent / "entry.png"

# NES-ish palette
BLACK = (12, 12, 24)
INK = (24, 24, 48)
WHITE = (248, 248, 240)
CREAM = (255, 236, 180)
YELLOW = (252, 200, 40)
ORANGE = (248, 120, 32)
RED = (216, 40, 48)
BLUE = (32, 80, 200)
SKY = (92, 180, 252)
NAVY = (16, 32, 96)
TEAL = (0, 168, 160)
GREEN = (64, 184, 72)
GRAY = (160, 168, 184)
DGRAY = (88, 96, 120)
GOLD = (252, 216, 96)
PINK = (252, 160, 176)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
F_TITLE = ImageFont.truetype(f"{FONT_DIR}/DejaVuSans-Bold.ttf", 40)
F_DATE = ImageFont.truetype(f"{FONT_DIR}/DejaVuSans-Bold.ttf", 22)
F_HEAD = ImageFont.truetype(f"{FONT_DIR}/DejaVuSans-Bold.ttf", 23)
F_BODY = ImageFont.truetype(f"{FONT_DIR}/DejaVuSans.ttf", 19)
F_MSG_HEAD = ImageFont.truetype(f"{FONT_DIR}/DejaVuSans-Bold.ttf", 30)
F_MSG_BODY = ImageFont.truetype(f"{FONT_DIR}/DejaVuSans.ttf", 25)
F_LABEL = ImageFont.truetype(f"{FONT_DIR}/DejaVuSans-Bold.ttf", 30)
F_SMALL = ImageFont.truetype(f"{FONT_DIR}/DejaVuSans-Bold.ttf", 19)
F_VS = ImageFont.truetype(f"{FONT_DIR}/DejaVuSans-Bold.ttf", 54)


def px(d, x, y, w, h, color):
    """Blocky rectangle for a pixel-art feel."""
    d.rectangle([x, y, x + w - 1, y + h - 1], fill=color)


def rpg_box(d, box, fill=BLACK, edge=WHITE, inner=DGRAY):
    x0, y0, x1, y1 = box
    d.rectangle([x0, y0, x1, y1], fill=edge)
    d.rectangle([x0 + 4, y0 + 4, x1 - 4, y1 - 4], fill=BLACK)
    d.rectangle([x0 + 8, y0 + 8, x1 - 8, y1 - 8], fill=inner)
    d.rectangle([x0 + 12, y0 + 12, x1 - 12, y1 - 12], fill=fill)
    for cx, cy in [(x0 + 4, y0 + 4), (x1 - 12, y0 + 4),
                   (x0 + 4, y1 - 12), (x1 - 12, y1 - 12)]:
        px(d, cx, cy, 8, 8, edge)


def wrap(draw, text, font, max_w):
    lines = []
    for para in text.split("\n"):
        words, cur = para.split(), ""
        for word in words:
            trial = f"{cur} {word}".strip()
            if draw.textlength(trial, font=font) <= max_w or not cur:
                cur = trial
            else:
                lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
    return lines


def text_block(d, x, y, text, font, color, max_w, leading):
    for line in wrap(d, text, font, max_w):
        d.text((x, y), line, font=font, fill=color)
        y += leading
    return y


def centered(d, cx, y, text, font, color, shadow=None):
    w = d.textlength(text, font=font)
    if shadow:
        d.text((cx - w / 2 + 3, y + 3), text, font=font, fill=shadow)
    d.text((cx - w / 2, y), text, font=font, fill=color)


def star(d, cx, cy, r, color):
    d.polygon([(cx, cy - r), (cx + r // 3, cy - r // 3),
               (cx + r, cy - r // 4), (cx + r // 2, cy + r // 4),
               (cx + r * 2 // 3, cy + r), (cx, cy + r // 2),
               (cx - r * 2 // 3, cy + r), (cx - r // 2, cy + r // 4),
               (cx - r, cy - r // 4), (cx - r // 3, cy - r // 3)], fill=color)


# ---------- corner icons (simple, non-graphic) ----------

def icon_courthouse(d, cx, cy):
    # pediment, columns and steps: a courthouse / prison gate motif
    d.polygon([(cx - 52, cy - 26), (cx, cy - 52), (cx + 52, cy - 26)], fill=CREAM)
    px(d, cx - 56, cy - 22, 112, 10, GRAY)
    for i in range(5):
        px(d, cx - 46 + i * 22, cy - 8, 10, 44, WHITE)
    px(d, cx - 56, cy + 38, 112, 10, GRAY)
    px(d, cx - 64, cy + 50, 128, 8, DGRAY)
    px(d, cx - 6, cy - 44, 12, 12, YELLOW)


def icon_mic(d, cx, cy):
    # microphone with a speech bubble
    px(d, cx - 34, cy - 52, 30, 52, DGRAY)
    px(d, cx - 34, cy - 52, 30, 12, SKY)
    for i in range(3):
        px(d, cx - 30, cy - 34 + i * 12, 22, 4, BLACK)
    d.arc([cx - 46, cy - 34, cx + 8, cy + 22], 20, 160, fill=WHITE, width=6)
    px(d, cx - 22, cy + 14, 6, 26, WHITE)
    px(d, cx - 40, cy + 40, 42, 8, WHITE)
    d.rounded_rectangle([cx + 12, cy - 56, cx + 68, cy - 16], 10, fill=WHITE)
    d.polygon([(cx + 22, cy - 16), (cx + 14, cy + 2), (cx + 38, cy - 16)], fill=WHITE)
    for i in range(3):
        px(d, cx + 24 + i * 16, cy - 40, 9, 9, RED)


def icon_podium(d, cx, cy):
    # White House silhouette behind a press podium
    px(d, cx - 58, cy - 18, 116, 44, WHITE)
    px(d, cx - 24, cy - 40, 48, 24, WHITE)
    d.polygon([(cx - 30, cy - 40), (cx, cy - 58), (cx + 30, cy - 40)], fill=GRAY)
    for i in range(6):
        px(d, cx - 48 + i * 18, cy - 8, 8, 26, SKY)
    px(d, cx - 64, cy + 26, 128, 8, GRAY)
    d.polygon([(cx - 26, cy + 34), (cx + 26, cy + 34),
               (cx + 18, cy + 58), (cx - 18, cy + 58)], fill=NAVY)
    px(d, cx - 30, cy + 28, 60, 8, BLUE)
    star(d, cx, cy + 46, 7, GOLD)


def icon_capitol(d, cx, cy):
    # Capitol dome split by a crack
    d.pieslice([cx - 34, cy - 54, cx + 34, cy + 14], 180, 360, fill=WHITE)
    px(d, cx - 4, cy - 64, 8, 14, WHITE)
    px(d, cx - 44, cy - 22, 88, 10, GRAY)
    for i in range(6):
        px(d, cx - 40 + i * 15, cy - 8, 7, 34, WHITE)
    px(d, cx - 52, cy + 28, 104, 10, GRAY)
    px(d, cx - 60, cy + 40, 120, 8, DGRAY)
    pts = [(cx + 2, cy - 52), (cx - 8, cy - 34), (cx + 6, cy - 16),
           (cx - 6, cy + 4), (cx + 4, cy + 26)]
    d.line(pts, fill=RED, width=5)


# ---------- central scene ----------

def robot(d, cx, cy, body, accent, flip=False):
    """Chunky pixel robot facing the centre. cy is the head top."""
    s = -1 if flip else 1
    px(d, cx - 4, cy - 26, 8, 26, GRAY)          # antenna
    px(d, cx - 10, cy - 40, 20, 16, accent)
    px(d, cx - 52, cy, 104, 84, body)            # head
    px(d, cx - 52, cy, 104, 12, accent)
    px(d, cx - 64, cy + 28, 12, 32, DGRAY)       # ears
    px(d, cx + 52, cy + 28, 12, 32, DGRAY)
    ex = cx + s * 18                              # determined eyes
    px(d, ex - 26, cy + 34, 20, 14, YELLOW)
    px(d, ex + 8, cy + 34, 20, 14, YELLOW)
    px(d, ex - 18, cy + 38, 8, 8, BLACK)
    px(d, ex + 16, cy + 38, 8, 8, BLACK)
    d.line([ex - 28, cy + 28, ex - 4, cy + 36], fill=BLACK, width=6)
    d.line([ex + 30, cy + 28, ex + 6, cy + 36], fill=BLACK, width=6)
    for i in range(4):                            # mouth grille
        px(d, cx - 24 + i * 14, cy + 62, 8, 12, BLACK)
    px(d, cx - 16, cy + 84, 32, 12, DGRAY)       # neck
    px(d, cx - 60, cy + 96, 120, 92, body)       # torso
    px(d, cx - 60, cy + 96, 120, 14, accent)
    px(d, cx - 22, cy + 122, 44, 44, BLACK)      # chest core
    px(d, cx - 14, cy + 130, 28, 28, accent)
    px(d, cx - 6, cy + 138, 12, 12, WHITE)
    px(d, cx - s * 84 - 12, cy + 104, 24, 76, DGRAY)   # outer arm
    px(d, cx - s * 84 - 14, cy + 180, 28, 24, body)
    ax = cx + s * 60                              # inner arm, raised
    px(d, min(ax, ax + s * 44), cy + 84, 44, 24, DGRAY)
    px(d, ax + s * 44 - 14, cy + 72, 28, 36, body)
    px(d, cx - 44, cy + 188, 28, 40, DGRAY)      # legs and feet
    px(d, cx + 16, cy + 188, 28, 40, DGRAY)
    px(d, cx - 52, cy + 228, 40, 14, BLACK)
    px(d, cx + 12, cy + 228, 40, 14, BLACK)


def flag_usa(d, x, y):
    px(d, x, y, 4, 92, GRAY)
    for i in range(7):
        px(d, x + 4, y + i * 8, 76, 8, RED if i % 2 == 0 else WHITE)
    px(d, x + 4, y, 34, 32, NAVY)
    for r in range(3):
        for c in range(4):
            px(d, x + 9 + c * 8, y + 5 + r * 9, 4, 4, WHITE)


def flag_china(d, x, y):
    px(d, x + 76, y, 4, 92, GRAY)
    px(d, x, y, 76, 56, RED)
    star(d, x + 18, y + 18, 13, YELLOW)
    for sx, sy in [(42, 8), (50, 20), (50, 34), (42, 44)]:
        star(d, x + sx, y + sy, 6, YELLOW)


def chip(d, cx, cy):
    for i in range(-2, 3):
        px(d, cx + i * 18 - 4, cy - 52, 8, 18, GOLD)
        px(d, cx + i * 18 - 4, cy + 34, 8, 18, GOLD)
        px(d, cx - 52, cy + i * 18 - 4, 18, 8, GOLD)
        px(d, cx + 34, cy + i * 18 - 4, 18, 8, GOLD)
    px(d, cx - 36, cy - 36, 72, 72, INK)
    px(d, cx - 36, cy - 36, 72, 8, TEAL)
    px(d, cx - 20, cy - 20, 40, 40, TEAL)
    px(d, cx - 10, cy - 10, 20, 20, WHITE)


def globe(d, cx, cy, r):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=SKY)
    for (gx, gy, gw, gh) in [(-46, -30, 40, 24), (-36, 2, 24, 34),
                             (4, -36, 46, 26), (16, 0, 26, 22),
                             (38, 24, 20, 14), (-8, -12, 18, 14)]:
        px(d, cx + gx, cy + gy, gw, gh, GREEN)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=NAVY, width=4)
    px(d, cx - 28, cy - 6, 11, 15, BLACK)        # worried face
    px(d, cx + 17, cy - 6, 11, 15, BLACK)
    d.arc([cx - 22, cy + 20, cx + 22, cy + 52], 200, 340, fill=BLACK, width=6)
    for sx, sy in [(-r - 8, -26), (r - 2, -40), (r + 4, 4)]:  # sweat
        d.polygon([(cx + sx, cy + sy - 16), (cx + sx - 9, cy + sy + 8),
                   (cx + sx + 9, cy + sy + 8)], fill=SKY)
        d.ellipse([cx + sx - 9, cy + sy, cx + sx + 9, cy + sy + 16], fill=SKY)


def hp_bar(d, x, y, w, frac, color):
    px(d, x, y, w, 16, BLACK)
    px(d, x + 3, y + 3, int((w - 6) * frac), 10, color)
    d.rectangle([x, y, x + w - 1, y + 15], outline=WHITE, width=3)


def central_scene(d, box):
    x0, y0, x1, y1 = box
    cx = (x0 + x1) // 2
    d.rectangle([x0, y0, cx, y1], fill=(18, 42, 110))   # split sky
    d.rectangle([cx, y0, x1, y1], fill=(110, 18, 30))
    for yy in range(y0, y1, 32):                          # scanlines
        d.line([x0, yy, x1, yy], fill=(0, 0, 0), width=2)
    for i in range(46):                                   # pixel sparks
        sx = x0 + 14 + (i * 97) % (x1 - x0 - 28)
        sy = y0 + 12 + (i * 61) % 300
        px(d, sx, sy, 5, 5, WHITE if i % 3 else YELLOW)
    gy = y1 - 96                                          # ground
    d.rectangle([x0, gy, x1, y1], fill=(24, 24, 40))
    for i in range(12):
        px(d, x0 + 10 + i * 40, gy + 14 + (i % 3) * 22, 24, 6, DGRAY)
    d.line([x0, gy, x1, gy], fill=YELLOW, width=5)

    flag_usa(d, x0 + 26, y0 + 66)
    flag_china(d, x1 - 106, y0 + 66)
    centered(d, x0 + 96, y0 + 16, "USA", F_LABEL, SKY, BLACK)
    centered(d, x1 - 96, y0 + 16, "CHINA", F_LABEL, PINK, BLACK)
    chip(d, cx, y0 + 74)                                  # the prize
    centered(d, cx, y0 + 136, "VS", F_VS, YELLOW, BLACK)
    d.text((x0 + 26, y0 + 140), "A.I. Lv.99", font=F_SMALL, fill=WHITE)
    tw = d.textlength("A.I. Lv.99", font=F_SMALL)
    d.text((x1 - 26 - tw, y0 + 140), "A.I. Lv.99", font=F_SMALL, fill=WHITE)
    hp_bar(d, x0 + 26, y0 + 166, 140, 0.92, GREEN)
    hp_bar(d, x1 - 166, y0 + 166, 140, 0.88, GREEN)

    robot(d, x0 + 118, y0 + 252, BLUE, SKY, flip=False)
    robot(d, x1 - 118, y0 + 252, RED, GOLD, flip=True)

    bolt = [(cx + 14, y0 + 216), (cx - 26, y0 + 326), (cx + 2, y0 + 326),
            (cx - 18, y0 + 436), (cx + 34, y0 + 306), (cx + 4, y0 + 306)]
    d.polygon(bolt, fill=YELLOW, outline=ORANGE, width=4)
    globe(d, cx, gy - 84, 54)                             # nervous world
    centered(d, cx, gy + 16, "A.I. SUPREMACY", F_SMALL, GOLD, BLACK)


def corner_box(d, box, accent, icon, headline, body):
    x0, y0, x1, y1 = box
    rpg_box(d, box, fill=INK, inner=accent)
    cx = (x0 + x1) // 2
    icon(d, cx, y0 + 72)
    y = y0 + 140
    for line in wrap(d, headline, F_HEAD, x1 - x0 - 44):
        centered(d, cx, y, line, F_HEAD, YELLOW)
        y += 27
    y += 6
    text_block(d, x0 + 24, y, body, F_BODY, WHITE, x1 - x0 - 48, 24)


def main():
    img = Image.new("RGB", (W, H), BLACK)
    d = ImageDraw.Draw(img)
    for yy in range(0, H, 32):                            # checker backdrop
        for xx in range(0, W, 32):
            if (xx // 32 + yy // 32) % 2 == 0:
                px(d, xx, yy, 32, 32, (18, 18, 36))

    rpg_box(d, (16, 14, 1008, 70), fill=NAVY, inner=BLUE)  # title bar
    d.text((40, 22), "DAILY NEWS QUEST", font=F_TITLE, fill=YELLOW)
    star(d, 496, 42, 14, GOLD)
    date = "SUN  DEC 6, 2026"
    d.text((1008 - 40 - d.textlength(date, font=F_DATE), 32),
           date, font=F_DATE, fill=WHITE)

    rpg_box(d, (268, 78, 756, 758), fill=BLACK, inner=YELLOW)
    central_scene(d, (280, 86, 744, 750))

    corner_box(d, (16, 78, 256, 414), RED, icon_courthouse,
               "FORT HOOD SHOOTER EXECUTED",
               "Nidal Hasan was put to death by firing squad after "
               "a long legal fight.")
    corner_box(d, (768, 78, 1008, 414), TEAL, icon_mic,
               "HUANG: \"I DO NOT RECALL\"",
               "Nvidia's Jensen Huang said it 138 times to Congress "
               "behind closed doors.")
    corner_box(d, (16, 422, 256, 758), BLUE, icon_podium,
               "WALTZ NAMED PRESS SECRETARY",
               "Trump picks Michael Waltz as White House press "
               "secretary.")
    corner_box(d, (768, 422, 1008, 758), ORANGE, icon_capitol,
               "GOP FIGHT OVER TRUMP",
               "A leadership battle exposes the party's Trump "
               "conundrum.")

    rpg_box(d, (16, 766, 1008, 1008), fill=BLACK, inner=WHITE)
    d.polygon([(44, 798), (44, 828), (68, 813)], fill=YELLOW)
    d.text((84, 794), "No.1  U.S.-CHINA A.I. RACE LEAVES WORLD NERVOUS",
           font=F_MSG_HEAD, fill=YELLOW)
    text_block(d, 84, 848,
               "Washington and Beijing sprint for A.I. supremacy while "
               "allies and rivals alike fear being left behind - or "
               "caught in between.",
               F_MSG_BODY, WHITE, 880, 34)
    d.polygon([(948, 962), (978, 962), (963, 984)], fill=WHITE)
    d.text((84, 958), "PRESS START", font=F_SMALL, fill=SKY)

    img.save(OUT, "PNG", optimize=True)
    print(f"wrote {OUT} {img.size[0]}x{img.size[1]} {OUT.stat().st_size} bytes")


if __name__ == "__main__":
    main()
