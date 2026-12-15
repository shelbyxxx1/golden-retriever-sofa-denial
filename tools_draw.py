"""Compose the editorial cartoon asset locally with PIL (supersampled)."""
import math, random
from PIL import Image, ImageDraw

S = 2  # supersample factor; final 1024x1024
W = 1024 * S
img = Image.new("RGB", (W, W), (238, 232, 218))
d = ImageDraw.Draw(img, "RGBA")
random.seed(7)

def sc(v): return v * S
def box(x0, y0, x1, y1): return [sc(x0), sc(y0), sc(x1), sc(y1)]
def pts(p): return [(sc(x), sc(y)) for x, y in p]

# wall + floor
d.rectangle(box(0, 0, 1024, 700), fill=(240, 234, 220))
d.rectangle(box(0, 700, 1024, 1024), fill=(196, 164, 128))
for i in range(6):
    y = 730 + i * 52
    d.line([sc(0), sc(y), sc(1024), sc(y)], fill=(178, 146, 110), width=sc(3))
# rug
d.ellipse(box(90, 790, 934, 990), fill=(176, 84, 72))
d.ellipse(box(140, 815, 884, 968), outline=(226, 190, 150), width=sc(6))

TEAL, TEAL_D, TEAL_L = (38, 110, 116), (26, 82, 90), (62, 138, 142)
# sofa back + arms + base
d.rounded_rectangle(box(120, 330, 904, 760), radius=sc(70), fill=TEAL)
d.rounded_rectangle(box(150, 360, 874, 560), radius=sc(55), fill=TEAL_L)
d.rounded_rectangle(box(70, 520, 250, 820), radius=sc(60), fill=TEAL_D)
d.rounded_rectangle(box(774, 520, 954, 820), radius=sc(60), fill=TEAL_D)
d.rounded_rectangle(box(110, 700, 914, 850), radius=sc(45), fill=TEAL_D)
# side cushions intact
d.rounded_rectangle(box(180, 585, 400, 745), radius=sc(38), fill=TEAL_L, outline=TEAL_D, width=sc(5))
d.rounded_rectangle(box(624, 585, 844, 745), radius=sc(38), fill=TEAL_L, outline=TEAL_D, width=sc(5))
# exploded centre cushion: torn shell
shell = [(330, 760), (300, 620), (380, 560), (450, 640), (512, 545), (580, 645),
         (650, 555), (725, 625), (700, 760), (600, 800), (430, 800)]
d.polygon(pts(shell), fill=(232, 222, 198), outline=(150, 130, 95))
# torn flaps flying
for flap in [[(300, 600), (215, 520), (320, 505)], [(725, 600), (815, 505), (705, 490)],
             [(430, 560), (395, 450), (490, 500)], [(600, 555), (650, 445), (545, 495)]]:
    d.polygon(pts(flap), fill=TEAL_L, outline=TEAL_D)

def fluff(cx, cy, r, n=7):
    for _ in range(n):
        a, rr = random.uniform(0, 6.28), random.uniform(0, r * 0.55)
        x, y, rad = cx + rr * math.cos(a), cy + rr * math.sin(a) * 0.7, r * random.uniform(0.35, 0.6)
        d.ellipse(box(x - rad, y - rad * 0.75, x + rad, y + rad * 0.75), fill=(255, 255, 252),
                  outline=(214, 210, 198))
# fluff drifts on sofa + floor + air
for cx, cy, r in [(330, 720, 95), (700, 725, 95), (512, 790, 120), (250, 850, 80),
                  (790, 855, 85), (512, 880, 95), (170, 640, 55), (865, 630, 55),
                  (300, 430, 48), (730, 420, 52), (512, 350, 42), (150, 800, 60), (890, 800, 60)]:
    fluff(cx, cy, r)
for _ in range(46):  # airborne puffs
    x, y, r = random.uniform(90, 934), random.uniform(180, 640), random.uniform(9, 26)
    if 380 < x < 650 and 300 < y < 620:
        continue
    d.ellipse(box(x - r, y - r * 0.7, x + r, y + r * 0.7), fill=(255, 255, 252), outline=(218, 214, 202))

GOLD, GOLD_D, CREAM = (222, 168, 92), (186, 130, 62), (246, 226, 188)
# tail wagging out to the right
d.polygon(pts([(610, 770), (745, 700), (770, 735), (640, 820)]), fill=GOLD_D)
d.ellipse(box(720, 690, 790, 760), fill=CREAM)
# haunches + body sitting proud
d.ellipse(box(360, 640, 520, 860), fill=GOLD)
d.ellipse(box(505, 640, 665, 860), fill=GOLD)
d.ellipse(box(395, 520, 630, 845), fill=GOLD)
d.ellipse(box(448, 590, 580, 845), fill=CREAM)  # chest
# front legs straight, paws planted in fluff
for x in (452, 535):
    d.rounded_rectangle(box(x, 680, x + 42, 862), radius=sc(20), fill=GOLD)
    d.ellipse(box(x - 8, 838, x + 52, 882), fill=CREAM, outline=GOLD_D, width=sc(3))
# head, tilted, innocent
d.ellipse(box(408, 300, 622, 545), fill=GOLD)
# floppy ears
d.polygon(pts([(428, 330), (352, 400), (372, 545), (450, 500)]), fill=GOLD_D)
d.polygon(pts([(602, 330), (678, 400), (658, 545), (580, 500)]), fill=GOLD_D)
d.ellipse(box(350, 385, 455, 555), fill=GOLD_D)
d.ellipse(box(575, 385, 680, 555), fill=GOLD_D)
# muzzle
d.ellipse(box(452, 430, 582, 545), fill=CREAM)
d.ellipse(box(488, 438, 548, 482), fill=(40, 34, 32))  # nose
d.arc(box(478, 465, 560, 530), start=15, end=165, fill=(90, 60, 45), width=sc(6))  # smug smile
d.line([sc(518), sc(482), sc(518), sc(505)], fill=(90, 60, 45), width=sc(5))
# side-eye innocence: eyes looking away left, brows up
for cx in (465, 565):
    d.ellipse(box(cx - 26, 378, cx + 26, 424), fill=(255, 255, 255))
    d.ellipse(box(cx - 24, 386, cx + 2, 418), fill=(35, 30, 28))
    d.ellipse(box(cx - 18, 390, cx - 8, 400), fill=(255, 255, 255))
    d.arc(box(cx - 34, 345, cx + 34, 390), start=200, end=335, fill=GOLD_D, width=sc(8))
# fluff stuck on head + ear: the giveaway
fluff(520, 305, 42, 6)
fluff(640, 470, 34, 5)
fluff(430, 800, 55, 6)
fluff(610, 815, 55, 6)

img = img.resize((1024, 1024), Image.LANCZOS)
img.save("asset.png", optimize=True)
print("saved")
