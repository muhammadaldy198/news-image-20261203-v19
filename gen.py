#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news front page (1024x1024)."""
from PIL import Image, ImageDraw, ImageFont
import math, os

W = H = 1024
NAVY = (16, 32, 54); CREAM = (247, 242, 231); RED = (190, 38, 34)
TEAL = (18, 110, 110); GOLD = (216, 154, 32); INK = (24, 28, 36)
GREY = (92, 98, 108); SKY = (168, 200, 222); SEA = (28, 92, 128)
FD = "/usr/share/fonts/truetype/"
def F(name, size): return ImageFont.truetype(FD + name, size)
SERIF_B = "noto/NotoSerif-Bold.ttf"; SANS_B = "noto/NotoSans-Bold.ttf"
SANS = "noto/NotoSans-Regular.ttf"

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)

def wrap(text, font, width):
    lines, cur = [], ""
    for word in text.split():
        t = (cur + " " + word).strip()
        if d.textlength(t, font=font) <= width: cur = t
        else: lines.append(cur); cur = word
    if cur: lines.append(cur)
    return lines

def text(x, y, s, font, fill=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)

# ---------- masthead ----------
d.rectangle([0, 0, W, 82], fill=NAVY)
d.rectangle([0, 82, W, 88], fill=RED)
text(28, 14, "THURSDAY 3 DECEMBER 2026", F(SERIF_B, 42), CREAM)
text(996, 18, "THE WORLD", F(SANS_B, 25), GOLD, "ra")
text(996, 48, "47 stories · 12 regions", F(SANS, 19), CREAM, "ra")

# ---------- scene painters (flat editorial shapes) ----------
def skyline(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(52, 66, 92))
    d.ellipse([x + w * .62, y + 8, x + w * .62 + 44, y + 52], fill=(226, 214, 190))
    heights = [.55, .8, .45, .95, .62, .85, .5, .75, .58]
    bw = w / len(heights)
    for i, f in enumerate(heights):
        bx, bh = x + i * bw, h * f
        col = (24, 32, 48) if i % 2 else (34, 44, 64)
        d.rectangle([bx + 2, y + h - bh, bx + bw - 2, y + h], fill=col)
        for r in range(4):
            for c in range(2):
                if (i + r + c) % 3:
                    wx = bx + 8 + c * (bw / 2.4); wy = y + h - bh + 10 + r * 22
                    if wy < y + h - 12:
                        d.rectangle([wx, wy, wx + 7, wy + 10], fill=(240, 196, 92))
    # missile arc + burst + smoke
    pts = [(x + w * .06 + t * w * .5, y + h * .78 - math.sin(t * math.pi) * h * .62)
           for t in [i / 40 for i in range(41)]]
    d.line(pts, fill=(245, 170, 60), width=5)
    cx, cy = x + w * .56, y + h * .78
    for a in range(0, 360, 30):
        d.line([cx, cy, cx + 46 * math.cos(math.radians(a)),
                cy + 34 * math.sin(math.radians(a))], fill=(238, 110, 40), width=6)
    d.ellipse([cx - 20, cy - 16, cx + 20, cy + 16], fill=(250, 205, 90))
    for i, r in enumerate([26, 34, 44]):
        d.ellipse([cx + 18 + i * 30, cy - 58 - i * 22,
                   cx + 18 + i * 30 + r * 2, cy - 58 - i * 22 + r * 1.4],
                  fill=(120, 126, 138))

def boat(x, y, w, h):
    d.rectangle([x, y, x + w, y + h * .55], fill=(232, 196, 150))
    d.ellipse([x + w * .68, y + 10, x + w * .68 + 40, y + 50], fill=(240, 150, 60))
    d.rectangle([x, y + h * .55, x + w, y + h], fill=SEA)
    for r in range(3):
        wy = y + h * (.66 + r * .12)
        pts = [(x + t, wy + 6 * math.sin(t / 22 + r)) for t in range(0, int(w), 8)]
        d.line(pts, fill=(150, 205, 228), width=4)
    bx, by = x + w * .30, y + h * .52
    d.polygon([(bx, by), (bx + w * .42, by), (bx + w * .34, by + 26),
               (bx + w * .07, by + 26)], fill=(120, 62, 34))
    d.line([bx + w * .2, by, bx + w * .2, by - h * .34], fill=(70, 44, 26), width=6)
    d.polygon([(bx + w * .2, by - h * .34), (bx + w * .2, by - 4),
               (bx + w * .38, by - 4)], fill=(250, 246, 236))
    for i in range(5):
        px = bx + 14 + i * w * .075
        d.ellipse([px, by - 16, px + 11, by - 5], fill=INK)

def thermometer(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(250, 226, 196))
    d.ellipse([x + w * .66, y + 6, x + w * .66 + 62, y + 68], fill=(238, 128, 36))
    for a in range(0, 360, 45):
        cx, cy = x + w * .66 + 31, y + 37
        d.line([cx + 40 * math.cos(math.radians(a)), cy + 40 * math.sin(math.radians(a)),
                cx + 54 * math.cos(math.radians(a)), cy + 54 * math.sin(math.radians(a))],
               fill=(238, 128, 36), width=6)
    tx = x + w * .30
    d.rounded_rectangle([tx - 13, y + 14, tx + 13, y + h - 44], 13, fill=(252, 250, 244),
                        outline=INK, width=3)
    d.rounded_rectangle([tx - 7, y + 30, tx + 7, y + h - 40], 7, fill=RED)
    d.ellipse([tx - 26, y + h - 72, tx + 26, y + h - 20], fill=RED, outline=INK, width=3)
    for i in range(5):
        ty = y + 26 + i * (h - 110) / 4
        d.line([tx + 16, ty, tx + 34, ty], fill=INK, width=3)
    text(x + w * .47, y + h * .52, "+2.05°C", F(SANS_B, 29), RED)

def train(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(196, 216, 228))
    # pagoda roof skyline
    for i, fx in enumerate([.06, .34, .64]):
        px, pw = x + w * fx, w * .3
        d.rectangle([px + pw * .2, y + h * .34, px + pw * .8, y + h * .72], fill=(96, 110, 128))
        d.polygon([(px, y + h * .36), (px + pw, y + h * .36),
                   (px + pw * .5, y + h * .16)], fill=(150, 44, 38))
    d.rectangle([x, y + h * .72, x + w, y + h], fill=(70, 78, 88))
    ty = y + h * .60
    d.rounded_rectangle([x + w * .08, ty, x + w * .92, ty + h * .20], 10, fill=(28, 84, 66))
    d.rectangle([x + w * .08, ty + h * .13, x + w * .92, ty + h * .20], fill=GOLD)
    for i in range(6):
        wx = x + w * (.14 + i * .13)
        d.rounded_rectangle([wx, ty + 7, wx + w * .09, ty + h * .11], 4, fill=(220, 238, 246))
    for fx in [.2, .5, .8]:
        d.ellipse([x + w * fx - 11, ty + h * .19, x + w * fx + 11, ty + h * .19 + 22], fill=INK)

def clipper(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(10, 18, 38))
    for i in range(26):
        sx = x + (i * 67) % int(w); sy = y + (i * 41) % int(h * .8)
        d.ellipse([sx, sy, sx + 3, sy + 3], fill=(230, 238, 250))
    ex, ey, er = x + w * .34, y + h * .86, w * .34
    d.ellipse([ex - er, ey - er, ex + er, ey + er], fill=(44, 112, 178))
    d.ellipse([ex - er * .5, ey - er * .75, ex + er * .1, ey - er * .25], fill=(74, 160, 110))
    d.ellipse([ex + er * .05, ey - er * .45, ex + er * .62, ey + er * .05], fill=(74, 160, 110))
    pts = [(x + w * .08 + t * w * .84, y + h * .18 + math.sin(t * math.pi) * h * .34)
           for t in [i / 40 for i in range(41)]]
    d.line(pts, fill=(245, 196, 92), width=4)
    cx, cy = x + w * .78, y + h * .40
    d.rectangle([cx - 8, cy - 26, cx + 8, cy + 26], fill=(226, 230, 236))
    d.polygon([(cx - 8, cy - 8), (cx - 52, cy - 30), (cx - 52, cy + 2), (cx - 8, cy + 10)],
              fill=(70, 120, 190))
    d.polygon([(cx + 8, cy - 8), (cx + 52, cy - 30), (cx + 52, cy + 2), (cx + 8, cy + 10)],
              fill=(70, 120, 190))

def courthouse(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(222, 226, 232))
    d.polygon([(x + w * .08, y + h * .30), (x + w * .92, y + h * .30),
               (x + w * .5, y + h * .08)], fill=NAVY)
    d.ellipse([x + w * .5 - 13, y + h * .16, x + w * .5 + 13, y + h * .16 + 26], fill=GOLD)
    for i in range(5):
        cx = x + w * (.16 + i * .17)
        d.rectangle([cx, y + h * .34, cx + w * .07, y + h * .80], fill=(252, 250, 244),
                    outline=GREY, width=2)
    d.rectangle([x + w * .06, y + h * .80, x + w * .94, y + h * .88], fill=NAVY)
    # gavel
    gx, gy = x + w * .66, y + h * .62
    d.line([gx, gy, gx + 44, gy + 40], fill=(120, 72, 34), width=10)
    d.rounded_rectangle([gx - 34, gy - 22, gx + 30, gy + 8], 8, fill=(150, 92, 44))

def tower(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(244, 214, 168))
    d.ellipse([x + w * .06, y + 8, x + w * .06 + 42, y + 50], fill=(240, 150, 60))
    tx = x + w * .42
    d.polygon([(tx, y + h), (tx + w * .10, y + h * .12), (tx + w * .20, y + h * .12),
               (tx + w * .30, y + h)], fill=(58, 74, 96))
    d.polygon([(tx + w * .10, y + h * .12), (tx + w * .15, y + h * .02),
               (tx + w * .20, y + h * .12)], fill=RED)
    for r in range(6):
        wy = y + h * (.22 + r * .12)
        d.line([tx + w * .06, wy, tx + w * .24, wy], fill=(190, 214, 232), width=5)
    for i in range(7):  # debris streaks
        sx = x + w * (.55 + (i % 3) * .14); sy = y + h * (.10 + i * .09)
        d.line([sx, sy, sx - 34, sy + 26], fill=(200, 84, 40), width=5)
        d.ellipse([sx - 40, sy + 24, sx - 28, sy + 36], fill=(90, 70, 60))

# ---------- cards ----------
def card(x, y, w, h, painter, tag, head, sub, head_size=25):
    d.rectangle([x, y, x + w, y + h], fill=(255, 253, 247), outline=(196, 188, 168), width=2)
    ph = int(h * .52)
    painter(x + 3, y + 3, w - 6, ph)
    d.rectangle([x + 3, y + 3 + ph, x + w - 3, y + h - 3], fill=(255, 253, 247))
    d.rectangle([x + 3, y + 3, x + 3 + d.textlength(tag, font=F(SANS_B, 15)) + 16, y + 30],
                fill=RED)
    text(x + 11, y + 6, tag, F(SANS_B, 15), (255, 255, 255))
    ty = y + ph + 10
    for line in wrap(head, F(SERIF_B, head_size), w - 20):
        text(x + 10, ty, line, F(SERIF_B, head_size)); ty += head_size + 4
    sf = 18 if head_size > 20 else 16
    for line in wrap(sub, F(SANS, sf), w - 20)[:2]:
        text(x + 10, ty + 2, line, F(SANS, sf), GREY); ty += sf + 4

M, G = 24, 12
# hero row
card(M, 100, 472, 264, skyline, "UKRAINE · EUROPE", "Kyiv counts 24 dead",
     "Russian strikes hit a mall; the toll rises across Ukraine", 31)
card(M + 484, 100, 240, 264, boat, "MAURITANIA · AFRICA", "224 feared dead at sea",
     "Migrant boat lost off the coast", 25)
card(M + 736, 100, 240, 264, thermometer, "CLIMATE · GLOBAL",
     "November first month above 2°C", "Record heat; strongest El Niño since the 1950s", 25)
# scene row
cw = (W - 2 * M - 3 * G) // 4
scenes = [
    (train, "NORTH KOREA · ASIA", "Kim heads home from Beijing",
     "44-year-first visit ends"),
    (clipper, "SPACE", "Clipper skims Earth tonight",
     "Europa flyby at 20:14 UTC"),
    (courthouse, "SOUTH KOREA · ASIA", "Kim Keon Hee: 5 years upheld",
     "Seoul keeps her jailed"),
    (tower, "SAUDI ARABIA · MIDEAST", "Houthi debris hits Riyadh",
     "Missile downed over capital"),
]
for i, (p, tag, head, sub) in enumerate(scenes):
    card(M + i * (cw + G), 376, cw, 196, p, tag, head, sub, 20)

# ---------- ledger: 40 more stories, 4 columns ----------
ledger = [
    ("EUROPE", RED, ["Estonia shuts border", "Spain: PP–Vox talks advance",
                     "Le Pen: revoke Palestine recognition",
                     "Denmark–France sign nuclear pact",
                     "France returns six 'human zoo' remains",
                     "Nobel chair ousted, first in 125 years",
                     "Ukraine hits refinery 1,000 km away",
                     "Meta breached DSA: deepfake ads",
                     "Gukesh must win Game 8",
                     "Turkey M5.5 quake hits Çorum"]),
    ("MIDEAST · AFRICA", TEAL, ["UN: war-crimes charges, Lebanon",
                     "Storm floods 20,000 Gaza tents",
                     "Iran inflation hits 85.8%",
                     "Saudi–Qatar sign defence pact",
                     "UAE quits US-led Sudan Quad",
                     "Sudan famine 'red alert', UN warns",
                     "Rwanda rolls out lenacapavir HIV jab",
                     "Hakimi keeps African Player award",
                     "Tanker hits mine in Hormuz strait",
                     "Eisenkot plots to oust Netanyahu"]),
    ("ASIA · OCEANIA", GOLD, ["India backs 850-seat parliament",
                     "Nepal declares 3,915 missing dead",
                     "Thai mall shooting kills pregnant woman",
                     "UOB breach hits ~85,000 clients",
                     "Ressa testifies at Duterte hearing",
                     "China patrols East China Sea",
                     "Punjab T20: record 582-run aggregate",
                     "Heatwave grips eastern Australia",
                     "M5.3 quake shakes Mackay",
                     "PNG rejects Bougainville bid 81–25"]),
    ("AMERICAS · MONEY", NAVY, ["Epstein bill on Trump's desk",
                     "Brazil GDP -0.4%, first fall since 2021",
                     "Buffett dies at 96; tributes pour in",
                     "Bitcoin -13%; Brent tops $96",
                     "Huang faces Senate on China chips",
                     "California sues Kalshi over betting",
                     "Nidal Hasan execution suspended",
                     "Ohio: 2,500 ballots flip a seat",
                     "Mercosur summit opens, Montevideo",
                     "Jamaica stuns USA 1–0, first ever"]),
]
ly = 584
d.rectangle([M, ly, W - M, ly + 30], fill=NAVY)
text(M + 12, ly + 4, "THE REST OF THE DAY — 40 MORE STORIES, EVERY ONE DATED 3 DECEMBER 2026",
     F(SANS_B, 19), CREAM)
colw = (W - 2 * M - 3 * G) // 4
for ci, (name, col, items) in enumerate(ledger):
    x = M + ci * (colw + G)
    text(x, ly + 40, name, F(SANS_B, 17), col if col != GOLD else (160, 110, 10))
    d.rectangle([x, ly + 64, x + colw, ly + 67], fill=col)
    yy = ly + 74
    for it in items:
        lines = wrap(it, F(SANS, 15), colw - 16)
        d.ellipse([x, yy + 6, x + 7, yy + 13], fill=col)
        for j, line in enumerate(lines[:2]):
            text(x + 14, yy + j * 17, line, F(SANS, 15))
        yy += 17 * min(len(lines), 2) + 4

text(M, 996, "All 47 stories happened or were first reported on Thursday 3 December 2026.",
     F(SANS, 16), GREY)
text(W - M, 996, "one image · one day", F(SANS_B, 16), RED, "ra")

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, optimize=True)
print(out, os.path.getsize(out))
