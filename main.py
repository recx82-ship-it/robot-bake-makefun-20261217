#!/usr/bin/env python3
"""A tiny, earnest kitchen robot proudly presents a hilariously lopsided loaf.

Drawn entirely with Pillow shapes at 2x and downscaled for smooth edges.
Writes a 1024x1024 PNG to /output/entry.png (or ./entry.png locally).
"""
import math
import os
import random

from PIL import Image, ImageDraw, ImageFont

S = 2  # supersampling factor
W = 1024


def b(box):
    return [v * S for v in box]


def pts(seq):
    return [(x * S, y * S) for x, y in seq]


def font(size):
    for path in (
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    ):
        if os.path.exists(path):
            return ImageFont.truetype(path, size * S)
    return ImageFont.load_default(size=size * S)


img = Image.new("RGB", (W * S, W * S), (255, 232, 194))
d = ImageDraw.Draw(img, "RGBA")
rng = random.Random(7)

# ---- warm kitchen wall: soft vertical gradient + faint tiles -------------
for y in range(W):
    t = y / W
    col = (int(255 - 18 * t), int(236 - 42 * t), int(199 - 55 * t))
    d.line([(0, y * S), (W * S, y * S)], fill=col, width=S)
for x in range(0, W + 1, 128):
    d.line([(x * S, 0), (x * S, 800 * S)], fill=(255, 255, 255, 46), width=3 * S)
for y in range(0, 801, 128):
    d.line([(0, y * S), (W * S, y * S)], fill=(255, 255, 255, 46), width=3 * S)

# arched window, morning light (left)
d.rounded_rectangle(b([56, 92, 300, 470]), radius=110 * S, fill=(168, 216, 234))
d.rounded_rectangle(b([56, 92, 300, 470]), radius=110 * S, outline=(146, 96, 58), width=14 * S)
d.line(pts([(178, 100), (178, 462)]), fill=(146, 96, 58), width=10 * S)
d.line(pts([(64, 300), (292, 300)]), fill=(146, 96, 58), width=10 * S)
d.ellipse(b([92, 140, 168, 216]), fill=(255, 214, 92))          # sun
for cx, cy, r in ((225, 185, 34), (258, 172, 26), (120, 385, 30), (152, 372, 22)):
    d.ellipse(b([cx - r, cy - r * 0.55, cx + r, cy + r * 0.55]), fill=(255, 255, 255, 220))
d.polygon(pts([(56, 470), (300, 470), (560, 800), (180, 800)]), fill=(255, 240, 190, 60))

# shelf with jars (right)
d.rounded_rectangle(b([742, 300, 982, 326]), radius=10 * S, fill=(146, 96, 58))
for jx, jw, jh, col in ((762, 58, 92, (232, 122, 90)), (838, 48, 70, (96, 170, 160)),
                        (902, 62, 104, (244, 190, 84))):
    d.rounded_rectangle(b([jx, 300 - jh, jx + jw, 300]), radius=12 * S, fill=col)
    d.rounded_rectangle(b([jx + 4, 300 - jh - 16, jx + jw - 4, 300 - jh + 4]),
                        radius=6 * S, fill=(90, 62, 40))
    d.ellipse(b([jx + 12, 300 - jh + 22, jx + 30, 300 - jh + 52]), fill=(255, 255, 255, 90))

# bunting across the top
cols = [(232, 122, 90), (96, 170, 160), (244, 190, 84), (214, 96, 120)]
for i in range(9):
    x = 330 + i * 74
    y = 58 + int(26 * math.sin(i / 8 * math.pi))
    d.polygon(pts([(x, y), (x + 56, y + 4), (x + 28, y + 62)]), fill=cols[i % 4])

# ---- wooden counter -------------------------------------------------------
d.rectangle(b([0, 800, W, W]), fill=(176, 116, 70))
d.rectangle(b([0, 800, W, 838]), fill=(205, 145, 92))
for y in (872, 928, 982):
    d.line(pts([(0, y), (W, y)]), fill=(146, 92, 52), width=4 * S)
d.ellipse(b([250, 884, 790, 952]), fill=(120, 70, 38, 110))      # robot shadow

# flour sack (bottom left) and bowl of eggs (bottom right)
d.rounded_rectangle(b([64, 806, 238, 986]), radius=34 * S, fill=(243, 231, 205))
d.rounded_rectangle(b([64, 806, 238, 986]), radius=34 * S, outline=(190, 160, 118), width=6 * S)
d.polygon(pts([(84, 812), (218, 812), (196, 762), (106, 762)]), fill=(252, 248, 238))
d.ellipse(b([96, 748, 206, 792]), fill=(255, 255, 255))
d.text((151 * S, 896 * S), "FLOUR", font=font(34), fill=(150, 104, 60), anchor="mm")
d.pieslice(b([786, 830, 972, 960]), 0, 180, fill=(96, 170, 160))
d.ellipse(b([786, 830, 972, 892]), fill=(70, 140, 132))
for ex, ey in ((838, 848), (884, 838), (924, 850)):
    d.ellipse(b([ex - 24, ey - 30, ex + 24, ey + 30]), fill=(255, 248, 232),
              outline=(220, 196, 160), width=3 * S)
# rolling pin
d.line(pts([(742, 972), (946, 940)]), fill=(222, 178, 122), width=34 * S)
d.line(pts([(706, 978), (742, 972)]), fill=(146, 96, 58), width=16 * S)
d.line(pts([(946, 940), (984, 934)]), fill=(146, 96, 58), width=16 * S)

# ---- robot legs and feet --------------------------------------------------
for fx in (428, 560):
    d.rounded_rectangle(b([fx, 812, fx + 44, 884]), radius=18 * S, fill=(70, 120, 128))
    d.rounded_rectangle(b([fx - 26, 872, fx + 78, 916]), radius=20 * S, fill=(232, 122, 90))
    d.ellipse(b([fx - 6, 880, fx + 34, 898]), fill=(255, 255, 255, 120))  # flour on shoe

# ---- arms raised to the tray (behind body) --------------------------------
for sx, hx in ((392, 300), (632, 724)):
    d.line(pts([(sx, 640), ((sx + hx) // 2, 460), (hx, 292)]),
           fill=(70, 140, 148), width=52 * S, joint="curve")

# ---- body -----------------------------------------------------------------
d.rounded_rectangle(b([368, 540, 656, 852]), radius=86 * S, fill=(96, 178, 170))
d.rounded_rectangle(b([368, 540, 656, 852]), radius=86 * S, outline=(52, 110, 112), width=7 * S)
d.rounded_rectangle(b([428, 612, 596, 792]), radius=52 * S, fill=(255, 243, 219))  # apron belly
d.line(pts([(428, 612), (512, 668), (596, 612)]), fill=(232, 122, 90), width=9 * S)
d.ellipse(b([486, 690, 538, 742]), fill=(232, 122, 90))                     # heart-ish dial
d.polygon(pts([(512, 736), (494, 712), (512, 700), (530, 712)]), fill=(255, 243, 219))
for bx, col in ((462, (244, 190, 84)), (512, (214, 96, 120)), (562, (96, 170, 160))):
    d.ellipse(b([bx - 15, 762, bx + 15, 792]), fill=col, outline=(52, 110, 112), width=4 * S)
d.ellipse(b([392, 566, 452, 700]), fill=(255, 255, 255, 70))                # enamel shine

# ---- head -----------------------------------------------------------------
d.rounded_rectangle(b([336, 268, 688, 566]), radius=104 * S, fill=(255, 243, 219))
d.rounded_rectangle(b([336, 268, 688, 566]), radius=104 * S, outline=(52, 110, 112), width=7 * S)
for ex in (306, 688):                                                       # ear knobs
    d.ellipse(b([ex, 392, ex + 42, 462]), fill=(244, 190, 84), outline=(52, 110, 112), width=5 * S)
d.rounded_rectangle(b([372, 302, 652, 528]), radius=80 * S, fill=(34, 64, 72))   # face screen
# big earnest eyes, gazing up at the loaf
for ex in (452, 572):
    d.ellipse(b([ex - 44, 356, ex + 44, 452]), fill=(255, 255, 255))
    d.ellipse(b([ex - 20, 362, ex + 30, 420]), fill=(38, 42, 52))
    d.ellipse(b([ex - 12, 368, ex + 8, 390]), fill=(255, 255, 255))
    d.arc(b([ex - 48, 338, ex + 48, 420]), 200, 335, fill=(255, 243, 219), width=9 * S)  # brow
d.arc(b([462, 428, 562, 512]), 15, 165, fill=(255, 243, 219), width=11 * S)     # proud smile
for cx in (414, 610):                                                       # rosy cheeks
    d.ellipse(b([cx - 34, 446, cx + 34, 486]), fill=(244, 140, 130, 190))
# flour dusted across the face screen and head
for _ in range(46):
    x, y = rng.uniform(350, 676), rng.uniform(282, 552)
    r = rng.uniform(3, 11)
    d.ellipse(b([x - r, y - r, x + r, y + r]), fill=(255, 255, 255, rng.randint(90, 210)))
d.ellipse(b([560, 300, 646, 356]), fill=(255, 255, 255, 130))               # big flour smudge

# chef hat, knocked askew
hat = Image.new("RGBA", (420 * S, 300 * S), (0, 0, 0, 0))
hd = ImageDraw.Draw(hat)
for cx, cy, r in ((120, 150, 78), (210, 108, 92), (302, 150, 76), (210, 168, 88)):
    hd.ellipse(b([cx - r, cy - r, cx + r, cy + r]), fill=(255, 255, 255, 255))
hd.rounded_rectangle(b([92, 196, 330, 262]), radius=26 * S, fill=(250, 246, 238, 255))
hd.rounded_rectangle(b([92, 196, 330, 262]), radius=26 * S, outline=(205, 190, 168, 255), width=5 * S)
for _ in range(30):
    x, y = rng.uniform(60, 360), rng.uniform(40, 250)
    r = rng.uniform(3, 9)
    hd.ellipse(b([x - r, y - r, x + r, y + r]), fill=(238, 226, 205, 160))
# (the chef hat was knocked clean off by the loaf - flour everywhere instead)
d = ImageDraw.Draw(img, "RGBA")

# ---- the hilariously lopsided loaf, on a tray held high -------------------
loaf = Image.new("RGBA", (640 * S, 430 * S), (0, 0, 0, 0))
ld = ImageDraw.Draw(loaf)
# main body: tall on the left, sagging to a droop on the right
ld.polygon(pts([(70, 330), (66, 210), (120, 110), (250, 52), (400, 66),
                (520, 140), (586, 250), (560, 330)]), fill=(214, 146, 78, 255))
ld.ellipse(b([60, 60, 470, 300]), fill=(232, 168, 96, 255))                 # domed top
ld.ellipse(b([420, 170, 610, 370]), fill=(222, 154, 84, 255))               # sagging end
ld.polygon(pts([(70, 330), (560, 330), (540, 368), (96, 368)]), fill=(178, 112, 54, 255))
ld.ellipse(b([110, 84, 400, 210]), fill=(248, 196, 122, 255))               # golden highlight
for sx, sy in ((170, 150), (270, 122), (368, 132), (452, 190)):            # score slashes
    ld.line(pts([(sx - 42, sy + 26), (sx + 42, sy - 26)]), fill=(255, 236, 198, 255), width=17 * S)
    ld.line(pts([(sx - 42, sy + 34), (sx + 42, sy - 18)]), fill=(190, 122, 58, 255), width=6 * S)
for _ in range(70):                                                         # flour dusting
    x, y = rng.uniform(90, 560), rng.uniform(80, 320)
    r = rng.uniform(2, 7)
    ld.ellipse(b([x - r, y - r, x + r, y + r]), fill=(255, 250, 238, rng.randint(80, 200)))
loaf = loaf.resize((560 * S, 300 * S), Image.LANCZOS).rotate(-6, expand=True, resample=Image.BICUBIC)
img.paste(loaf, (228 * S, -6 * S), loaf)
d = ImageDraw.Draw(img, "RGBA")

# tray under the loaf, gripped by both hands
d.rounded_rectangle(b([206, 252, 818, 286]), radius=16 * S, fill=(150, 160, 168))
d.rounded_rectangle(b([206, 252, 818, 270]), radius=9 * S, fill=(198, 208, 214))
for hx in (300, 724):
    d.ellipse(b([hx - 32, 238, hx + 32, 294]), fill=(255, 209, 168))
    d.arc(b([hx - 32, 238, hx + 32, 294]), 300, 160, fill=(214, 160, 112), width=5 * S)

# the loaf's heavy end droops right over the tray edge: gloriously lopsided
d.ellipse(b([668, 196, 826, 322]), fill=(222, 154, 84))
d.ellipse(b([700, 262, 792, 356]), fill=(214, 146, 78))
d.ellipse(b([728, 330, 764, 386]), fill=(214, 146, 78))          # dough drip
d.line(pts([(700, 238), (772, 210)]), fill=(255, 236, 198), width=15 * S)
d.ellipse(b([690, 214, 760, 258]), fill=(248, 196, 122))
for _ in range(24):
    x, y = rng.uniform(684, 812), rng.uniform(210, 340)
    r = rng.uniform(2, 6)
    d.ellipse(b([x - r, y - r, x + r, y + r]), fill=(255, 250, 238, rng.randint(90, 200)))

# one slice escaping, with motion lines
sl = Image.new("RGBA", (190 * S, 190 * S), (0, 0, 0, 0))
sd = ImageDraw.Draw(sl)
sd.rounded_rectangle(b([28, 52, 162, 168]), radius=44 * S, fill=(255, 238, 204, 255))
sd.rounded_rectangle(b([28, 52, 162, 168]), radius=44 * S, outline=(214, 146, 78, 255), width=16 * S)
sl = sl.rotate(24, expand=True, resample=Image.BICUBIC)
img.paste(sl, (820 * S, 330 * S), sl)
d = ImageDraw.Draw(img, "RGBA")
for i, yy in enumerate((352, 400, 448)):
    d.line(pts([(806 - i * 8, yy), (856 - i * 8, yy - 14)]), fill=(150, 104, 60), width=7 * S)

# steam hearts and sparkles around the loaf
for hx, hy, hs in ((196, 120, 20), (512, 34, 24), (838, 150, 18)):
    d.ellipse(b([hx - hs, hy - hs * 0.7, hx, hy + hs * 0.5]), fill=(244, 140, 130, 200))
    d.ellipse(b([hx, hy - hs * 0.7, hx + hs, hy + hs * 0.5]), fill=(244, 140, 130, 200))
    d.polygon(pts([(hx - hs * 0.92, hy + hs * 0.28), (hx + hs * 0.92, hy + hs * 0.28),
                   (hx, hy + hs * 1.5)]), fill=(244, 140, 130, 200))
for sx, sy, sr in ((176, 250, 26), (872, 262, 26), (150, 420, 18)):
    d.polygon(pts([(sx, sy - sr), (sx + sr * 0.28, sy - sr * 0.28), (sx + sr, sy),
                   (sx + sr * 0.28, sy + sr * 0.28), (sx, sy + sr),
                   (sx - sr * 0.28, sy + sr * 0.28), (sx - sr, sy),
                   (sx - sr * 0.28, sy - sr * 0.28)]), fill=(255, 196, 64))

# speech bubble: the proud announcement
d.rounded_rectangle(b([724, 496, 970, 588]), radius=40 * S, fill=(255, 255, 255))
d.rounded_rectangle(b([724, 496, 970, 588]), radius=40 * S, outline=(52, 110, 112), width=6 * S)
d.polygon(pts([(740, 530), (682, 492), (752, 574)]), fill=(255, 255, 255))
d.text((847 * S, 542 * S), "TA-DA!", font=font(52), fill=(214, 96, 90), anchor="mm")

# flour footprints trailing across the counter
for i, (fx, fy) in enumerate(((300, 962), (368, 936), (640, 944), (706, 968))):
    d.ellipse(b([fx - 26, fy - 12, fx + 26, fy + 12]), fill=(255, 255, 255, 150))

out = img.resize((W, W), Image.LANCZOS)
os.makedirs("/output", exist_ok=True)
try:
    out.save("/output/entry.png", optimize=True)
except OSError:
    out.save("entry.png", optimize=True)
print("wrote entry.png", out.size)
