#!/usr/bin/env python3
# Penguin on the Night Shift — validated 1024x1024 PNG entry.
"""Penguin lighthouse keeper: bold flat procedural illustration, no text.

Writes one 1024x1024 PNG to (MAKEFUN_OUTPUT_DIR or /output)/entry.png.
Drawn at 2x and downscaled for clean edges; deterministic (seeded stars).
"""
import os
import random
from PIL import Image, ImageDraw

S = 2  # supersample factor
W = H = 1024 * S


def sc(*vals):
    return tuple(v * S for v in vals)


def box(x0, y0, x1, y1):
    return [x0 * S, y0 * S, x1 * S, y1 * S]


def pts(coords):
    return [(x * S, y * S) for x, y in coords]


# Palette: deep night against warm lamp yellows and one red accent.
NAVY_TOP = (13, 27, 64)
NAVY_BOT = (38, 74, 122)
SEA = (16, 92, 110)
SEA_DARK = (10, 64, 84)
FOAM = (168, 225, 230)
INK = (18, 24, 44)
CREAM = (255, 244, 214)
RED = (224, 62, 62)
RED_DARK = (176, 38, 48)
YELLOW = (255, 205, 66)
GLOW = (255, 226, 130)
ORANGE = (245, 140, 32)
ROCK = (64, 78, 102)
ROCK_DARK = (42, 54, 76)
MOON = (250, 240, 200)


def main():
    img = Image.new("RGB", (W, H), NAVY_TOP)
    d = ImageDraw.Draw(img, "RGBA")

    # --- Night sky gradient ---
    for y in range(0, 720 * S, 4 * S):
        t = y / (720 * S)
        col = tuple(int(NAVY_TOP[i] + (NAVY_BOT[i] - NAVY_TOP[i]) * t) for i in range(3))
        d.rectangle([0, y, W, y + 4 * S], fill=col)

    # --- Stars (seeded, plus a few sparkle crosses) ---
    rng = random.Random(20261227)
    for _ in range(150):
        x, y = rng.uniform(8, 1016), rng.uniform(8, 640)
        r = rng.choice([2, 2, 3, 3, 4])
        a = rng.randint(110, 255)
        d.ellipse(box(x - r, y - r, x + r, y + r), fill=(255, 248, 220, a))
    for x, y, r in [(120, 90, 13), (880, 300, 11), (470, 80, 10), (700, 150, 9)]:
        d.polygon(pts([(x, y - r), (x + r * .28, y - r * .28), (x + r, y),
                       (x + r * .28, y + r * .28), (x, y + r),
                       (x - r * .28, y + r * .28), (x - r, y),
                       (x - r * .28, y - r * .28)]), fill=(255, 246, 205, 235))

    # --- Moon, top right, sleepy crescent shadow ---
    d.ellipse(box(842, 52, 968, 178), fill=MOON)
    d.ellipse(box(886, 38, 992, 160), fill=(20, 40, 84, 255))
    d.arc(box(862, 96, 902, 130), start=15, end=165, fill=INK, width=5 * S)

    # --- Sea ---
    d.rectangle(box(0, 712, 1024, 1024), fill=SEA)
    d.rectangle(box(0, 712, 1024, 738), fill=(28, 116, 134))
    # Moon/lamp shimmer path on the water
    for i, (x, y, w) in enumerate([(700, 760, 90), (760, 800, 130), (690, 845, 80),
                                   (800, 895, 150), (720, 950, 110), (860, 985, 90)]):
        d.rounded_rectangle(box(x, y, x + w, y + 13), radius=6 * S,
                            fill=(255, 220, 130, 90 if i % 2 else 140))

    # --- Lighthouse beam (under the penguin, over sky and sea) ---
    beam = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    bd = ImageDraw.Draw(beam)
    bd.polygon(pts([(238, 158), (1024, 470), (1024, 800), (238, 196)]),
               fill=(255, 214, 92, 74))
    bd.polygon(pts([(238, 166), (1024, 560), (1024, 720), (238, 188)]),
               fill=(255, 228, 140, 70))
    img.paste(Image.alpha_composite(img.convert("RGBA"), beam).convert("RGB"), (0, 0))
    d = ImageDraw.Draw(img, "RGBA")

    # --- Rocky island ---
    d.polygon(pts([(0, 1024), (0, 880), (90, 812), (250, 782), (430, 800),
                   (560, 856), (610, 940), (600, 1024)]), fill=ROCK)
    d.polygon(pts([(0, 1024), (0, 940), (180, 888), (400, 896), (600, 960),
                   (600, 1024)]), fill=ROCK_DARK)
    for x, y, w in [(70, 872, 90), (300, 846, 110), (450, 892, 80)]:
        d.rounded_rectangle(box(x, y, x + w, y + 16), radius=8 * S, fill=(96, 112, 140))

    # --- Lighthouse tower: tapered red/cream stripes ---
    top_y, bot_y = 232, 806
    def tower_x(y):
        t = (y - top_y) / (bot_y - top_y)
        return 158 - 34 * t, 306 + 34 * t  # left, right edges widen downward
    bands = [(232, 330, CREAM), (330, 428, RED), (428, 526, CREAM),
             (526, 624, RED), (624, 722, CREAM), (722, 806, RED_DARK)]
    for y0, y1, col in bands:
        lx0, rx0 = tower_x(y0)
        lx1, rx1 = tower_x(y1)
        d.polygon(pts([(lx0, y0), (rx0, y0), (rx1, y1), (lx1, y1)]), fill=col)
    lx, rx = tower_x(top_y)
    lx1, rx1 = tower_x(bot_y)
    d.line(pts([(lx, top_y), (lx1, bot_y)]), fill=INK, width=7 * S)
    d.line(pts([(rx, top_y), (rx1, bot_y)]), fill=INK, width=7 * S)
    # Little lit window + arched door
    d.rounded_rectangle(box(208, 556, 258, 624), radius=24 * S, fill=YELLOW,
                        outline=INK, width=6 * S)
    d.line(pts([(233, 558), (233, 622)]), fill=INK, width=5 * S)
    d.rounded_rectangle(box(196, 690, 272, 806), radius=36 * S, fill=(52, 44, 74),
                        outline=INK, width=6 * S)
    d.ellipse(box(248, 748, 264, 764), fill=YELLOW)

    # --- Lamp room: gallery, glowing lamp, red roof ---
    d.rounded_rectangle(box(128, 208, 338, 238), radius=12 * S, fill=INK)
    for x in range(142, 330, 26):  # railing posts
        d.line(pts([(x, 208), (x, 178)]), fill=INK, width=6 * S)
    d.line(pts([(134, 180), (332, 180)]), fill=INK, width=7 * S)
    # Glow halo
    for r, a in [(150, 36), (112, 55), (80, 80)]:
        d.ellipse(box(233 - r, 150 - r, 233 + r, 150 + r), fill=(255, 216, 100, a))
    d.rounded_rectangle(box(168, 104, 298, 212), radius=16 * S, fill=GLOW,
                        outline=INK, width=8 * S)
    d.ellipse(box(198, 118, 268, 198), fill=(255, 244, 190))
    d.ellipse(box(216, 136, 250, 180), fill=YELLOW)
    d.line(pts([(233, 106), (233, 210)]), fill=INK, width=6 * S)
    d.polygon(pts([(138, 112), (233, 34), (328, 112)]), fill=RED, outline=INK, width=7 * S)
    d.ellipse(box(220, 18, 246, 44), fill=YELLOW, outline=INK, width=5 * S)

    # --- Sleepy little boat, bottom right, following the beam home ---
    # Droopy sail with a closed sleepy eye (arc only, no letters)
    d.line(pts([(872, 742), (872, 908)]), fill=INK, width=9 * S)
    d.polygon(pts([(880, 750), (880, 884), (972, 884)]), fill=CREAM, outline=INK, width=6 * S)
    d.polygon(pts([(864, 770), (864, 884), (792, 884)]), fill=(255, 214, 150),
              outline=INK, width=6 * S)
    d.arc(box(896, 796, 944, 830), start=10, end=170, fill=INK, width=7 * S)  # closed eye
    d.ellipse(box(902, 838, 938, 856), fill=(255, 170, 150))  # blush
    # Hull
    d.polygon(pts([(748, 892), (1004, 892), (962, 960), (792, 960)]), fill=RED,
              outline=INK, width=7 * S)
    d.rounded_rectangle(box(736, 872, 1012, 900), radius=12 * S, fill=(120, 66, 40),
                        outline=INK, width=6 * S)
    for x in (820, 876, 932):
        d.ellipse(box(x - 13, 912, x + 13, 938), fill=YELLOW, outline=INK, width=5 * S)
    # Small flag, drooping with sleep
    d.polygon(pts([(872, 742), (922, 758), (872, 778)]), fill=RED, outline=INK, width=5 * S)

    # --- Waves around island and boat ---
    for x, y, w in [(596, 936, 120), (640, 984, 150), (700, 900, 90),
                    (60, 992, 140), (880, 982, 120)]:
        d.arc(box(x, y, x + w, y + 44), start=180, end=360, fill=FOAM, width=8 * S)

    # ================= Penguin keeper (hero, centre) =================
    # Feet first, planted on the rock
    d.ellipse(box(452, 884, 548, 928), fill=ORANGE, outline=INK, width=6 * S)
    d.ellipse(box(566, 884, 662, 928), fill=ORANGE, outline=INK, width=6 * S)

    # Raised right flipper reaching to the lantern (behind body edge)
    d.line(pts([(648, 560), (764, 486)]), fill=INK, width=64 * S)
    d.ellipse(box(736, 452, 800, 516), fill=INK)  # flipper tip gripping handle

    # Body: one big friendly egg
    d.ellipse(box(404, 330, 700, 912), fill=(30, 38, 62), outline=INK, width=8 * S)
    # Belly
    d.ellipse(box(462, 520, 642, 884), fill=CREAM)
    # Face patch
    d.ellipse(box(458, 368, 646, 570), fill=CREAM)

    # Left flipper resting on belly, proud and tired
    d.polygon(pts([(424, 560), (496, 700), (528, 796), (478, 812), (420, 690),
                   (404, 596)]), fill=(30, 38, 62), outline=INK, width=6 * S)

    # Sleepy-but-determined eyes: heavy lids, looking toward the boat
    for cx in (512, 592):
        d.ellipse(box(cx - 27, 446, cx + 27, 504), fill=(255, 255, 255),
                  outline=INK, width=5 * S)
        d.ellipse(box(cx + 2, 464, cx + 30, 492), fill=INK)  # pupil glancing right
        d.ellipse(box(cx + 16, 468, cx + 26, 478), fill=(255, 255, 255))
        d.chord(box(cx - 30, 438, cx + 30, 492), start=180, end=360, fill=(30, 38, 62))
        d.arc(box(cx - 30, 438, cx + 30, 492), start=180, end=360, fill=INK, width=6 * S)
    # Raised brows: staying awake on purpose
    d.arc(box(478, 404, 544, 448), start=200, end=330, fill=INK, width=8 * S)
    d.arc(box(560, 404, 626, 448), start=210, end=340, fill=INK, width=8 * S)
    # Beak: small brave smile
    d.polygon(pts([(522, 512), (582, 512), (552, 548)]), fill=ORANGE, outline=INK, width=5 * S)
    d.arc(box(516, 520, 588, 566), start=20, end=160, fill=INK, width=6 * S)
    # Blush
    d.ellipse(box(462, 510, 506, 536), fill=(255, 170, 150))
    d.ellipse(box(600, 510, 644, 536), fill=(255, 170, 150))

    # Keeper cap: navy with yellow band and badge, tilted with effort
    d.chord(box(446, 286, 660, 448), start=180, end=360, fill=(24, 52, 96))
    d.arc(box(446, 286, 660, 448), start=180, end=360, fill=INK, width=7 * S)
    d.rounded_rectangle(box(440, 388, 666, 430), radius=20 * S, fill=YELLOW,
                        outline=INK, width=6 * S)
    d.ellipse(box(530, 320, 576, 366), fill=YELLOW, outline=INK, width=5 * S)
    d.ellipse(box(545, 333, 561, 353), fill=(255, 250, 220))  # tiny lamp badge

    # Red scarf: wrap + tail flying in the sea wind (over body, under chin)
    d.polygon(pts([(646, 560), (764, 520), (800, 566), (700, 624), (648, 612)]),
              fill=RED, outline=INK, width=6 * S)
    for x in (742, 764, 786):  # fringe
        d.line(pts([(x, 548 + (x - 742) // 2), (x + 16, 574 + (x - 742) // 2)]),
               fill=RED_DARK, width=7 * S)
    d.rounded_rectangle(box(446, 548, 662, 622), radius=36 * S, fill=RED,
                        outline=INK, width=7 * S)
    for x in (500, 554, 608):  # scarf stripes
        d.line(pts([(x, 554), (x, 616)]), fill=CREAM, width=12 * S)
    d.ellipse(box(618, 566, 672, 620), fill=RED_DARK, outline=INK, width=6 * S)  # knot

    # --- Lantern in the raised flipper, guiding the boat ---
    for r, a in [(128, 34), (94, 52), (64, 76)]:
        d.ellipse(box(800 - r, 540 - r, 800 + r, 540 + r), fill=(255, 216, 100, a))
    d.arc(box(766, 452, 834, 524), start=180, end=360, fill=INK, width=9 * S)  # handle
    d.polygon(pts([(758, 512), (842, 512), (826, 482), (774, 482)]), fill=RED,
              outline=INK, width=6 * S)  # lantern cap
    d.rounded_rectangle(box(756, 510, 844, 606), radius=18 * S, fill=GLOW,
                        outline=INK, width=8 * S)
    d.ellipse(box(778, 526, 822, 592), fill=(255, 246, 196))
    d.ellipse(box(790, 542, 810, 578), fill=YELLOW)
    d.line(pts([(800, 512), (800, 604)]), fill=INK, width=5 * S)
    d.rounded_rectangle(box(750, 600, 850, 628), radius=10 * S, fill=INK)

    # A couple of foreground foam curls to seat everything in the sea
    for x, y, w in [(120, 958, 130), (430, 972, 150)]:
        d.arc(box(x, y, x + w, y + 40), start=180, end=360, fill=FOAM, width=8 * S)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    final = img.resize((1024, 1024), Image.LANCZOS)
    final.save(os.path.join(out_dir, "entry.png"), optimize=True)


if __name__ == "__main__":
    main()
