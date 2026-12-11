"""Statistical Twins (NFL): Patrick Mahomes 2022 Chiefs vs Joe Burrow 2024 Bengals — silent.
Look differs from ep_twinsqb / ep_twinslbj: DIAGONAL split (Chiefs red / Bengals black with orange tiger stripes),
lime accent, Barlow Condensed, scoreboard rows with a GAP chip per stat, "two endings" trophy-vs-X cards,
cut-out reveals rising from the diagonal, 'first team ever' trio scene, THE TAKE panel."""
import os, json as _json, math
import ss2
HERE = os.path.dirname(os.path.abspath(__file__))
RED = (200, 16, 46); RED_D = (92, 6, 20); GOLD = (255, 184, 28)
ORANGE = (251, 79, 20); BLACK = (16, 16, 18); LIME = (198, 255, 64)
WHITE = (255, 255, 255); INK = (12, 12, 16); SOFT = (225, 228, 235)

from ss2 import *
from PIL import Image, ImageDraw
import ep_fake3 as fk
from cutouts import load_cut, nice_sticker
ss2.TH.clear()
ss2.set_theme(style="dark", dots=(0, 0, 0), logo=LIME, card=WHITE, neg=RED, music="beat", bg1=(16, 16, 18), bg2=(6, 6, 8), acc=LIME,
              white=WHITE, ink=INK, grey=SOFT, bar=LIME, handle=WHITE, src=(205, 208, 215), credit_size=18, jersey_alpha=0,
              music_level=0.35, sfx_level=0.3,
              font_head=f"{HERE}/fonts/BarlowCondensed-Bold.ttf", font_body=f"{HERE}/fonts/BarlowCondensed-SemiBold.ttf")

NAME = "twinsmb"
DATE = ""
JERSEY = ""
SOURCE = "Stats: Pro-Football-Reference · StatMuse · ESPN · NFL.com · Bengals.com · SI · CBS Sports · Yahoo"
GAP = {}

SCENES = [
    ("hook", "", "Almost the same stat line. One won it all. One stayed home in January."),
    ("stats", "", "Regular season, 17 games each. Player A vs Player B."),
    ("led", "", "Both led the NFL in passing yards AND touchdown passes."),
    ("endings", "", "Player A: 14-3, MVP, Super Bowl. Player B: 9-8, no playoffs."),
    ("count", "", "Lock in your guess..."),
    ("revA", "", "Player A: Patrick Mahomes, 2022 Chiefs."),
    ("revB", "", "Player B: Joe Burrow, 2024 Bengals."),
    ("history", "", "The 2024 Bengals: first team ever to miss the playoffs with the NFL's passing, receiving and sack leaders."),
    ("take", "", "The take: Burrow's 2024 was the better QB season. Football just isn't a one-man sport."),
    ("outro", "", "Whose season was better? Comment A or B and follow Sports Sauce."),
]
DUR = {"hook": 4.4, "stats": 8.6, "led": 4.6, "endings": 6.4, "count": 3.4, "revA": 4.2, "revB": 4.4,
       "history": 7.0, "take": 7.0, "outro": 4.4}

# (label, A text, B text, gap text)
ROWS = [("ATTEMPTS", "648", "652", "4 APART"), ("PASS YDS", "5,250", "4,918", "332 APART"),
        ("PASS TD", "41", "43", "2 APART"), ("INT", "12", "9", "3 APART"),
        ("RATING", "105.2", "108.5", "3.3 APART")]

CUES = [("hook", "boom", 0.1), ("hook", "whoosh", 1.2), ("hook", "tick", 2.6)]
CUES += [("stats", "tick", 0.5 + i * 1.0) for i in range(len(ROWS))]
CUES += [("led", "tick", 0.6), ("led", "tick", 1.4), ("led", "boom", 2.2)]
CUES += [("endings", "whoosh", 0.3), ("endings", "boom", 1.4), ("endings", "whoosh", 2.8), ("endings", "boom", 3.9)]
CUES += [("count", "tick", 0.2), ("count", "tick", 1.2), ("count", "tick", 2.2), ("count", "riser", 1.8)]
CUES += [("revA", "boom", 0.05), ("revB", "boom", 0.05), ("revB", "crowd", 0.3)]
CUES += [("history", "whoosh", 0.2)] + [("history", "tick", 1.4 + i * 0.9) for i in range(3)] + [("history", "boom", 4.4)]
CUES += [("take", "whoosh", 0.1), ("outro", "tick", 0.4)]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"revA": ["mahomes_c"], "revB": ["mahomes_c", "burrow_a"], "take": ["burrow_a"],
                "outro": ["mahomes_c", "burrow_a"]}
def credit_line(sid): return ""


def B(size): return A(size)


def fit(d, s, size, maxw):
    while size > 20 and tw(d, s, B(size)) > maxw: size -= 2
    return B(size)


def split_bg(img, lt):
    """Diagonal split: Chiefs red (top-left) / Bengals black with orange tiger stripes (bottom-right)."""
    if not hasattr(split_bg, "cache"):
        im = Image.new("RGB", (W, H), BLACK); d = ImageDraw.Draw(im)
        # black side gradient
        for y in range(H):
            k = y / H
            c = tuple(int(30 * (1 - k) + 8 * k) for _ in range(3))
            d.line((0, y, W, y), fill=c)
        st = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
        for i in range(-4, 16):
            x = i * 150
            sd.polygon([(x, H), (x + 60, H), (x + 420, 0), (x + 380, 0)], fill=ORANGE + (34,))
        im = Image.alpha_composite(im.convert("RGBA"), st)
        # red triangle (top-left) with gradient
        red = Image.new("RGB", (W, H)); rd = ImageDraw.Draw(red)
        for y in range(H):
            k = y / H
            rd.line((0, y, W, y), fill=tuple(int(RED[i] * (1 - k) + RED_D[i] * k) for i in range(3)))
        mask = Image.new("L", (W, H), 0); md = ImageDraw.Draw(mask)
        md.polygon([(0, 0), (W, 0), (W, 520), (0, 1400)], fill=255)
        im.paste(red, (0, 0), mask)
        d = ImageDraw.Draw(im)
        d.line((0, 1400, W, 520), fill=LIME, width=10)
        split_bg.cache = im.convert("RGB")
    img.paste(split_bg.cache)


def dim(img, a=190):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(ov).rectangle((0, 0, W, H), fill=(6, 6, 8, a))
    img.paste(ov, (0, 0), ov)
    return ImageDraw.Draw(img)


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def badge(d, cx, cy, lab, col, lt, st, r=150):
    """Round mystery badge with a big letter and '?' ring."""
    if lt < st: return
    k = min(1.12, back((lt - st) / 0.35)); rr = int(r * k)
    if rr < 12: return
    d.ellipse((cx - rr - 10, cy - rr - 10, cx + rr + 10, cy + rr + 10), fill=LIME)
    d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=col)
    text(d, (cx, cy - int(rr * 0.12)), lab, B(int(rr * 1.15)), WHITE, "mm")
    text(d, (cx, cy + int(rr * 0.62)), "???", B(int(rr * 0.32)), LIME, "mm")


def check(d, cx, cy, s, col=INK, w=12):
    d.line((cx - s, cy, cx - s * 0.3, cy + s * 0.7, cx + s, cy - s * 0.8), fill=col, width=w, joint="curve")


def xmark(d, cx, cy, s, col=WHITE, w=14):
    d.line((cx - s, cy - s, cx + s, cy + s), fill=col, width=w); d.line((cx - s, cy + s, cx + s, cy - s), fill=col, width=w)


def trophy(d, cx, cy, s, col):
    d.pieslice((cx - s, cy - s * 1.1, cx + s, cy + s * 0.7), 0, 180, fill=col)
    d.rectangle((cx - s, cy - s * 0.25, cx + s, cy - s * 0.2), fill=col)
    d.rectangle((cx - s * 0.12, cy + s * 0.6, cx + s * 0.12, cy + s * 0.95), fill=col)
    d.rounded_rectangle((cx - s * 0.55, cy + s * 0.9, cx + s * 0.55, cy + s * 1.15), 6, fill=col)
    d.arc((cx - s * 1.45, cy - s * 0.6, cx - s * 0.6, cy + s * 0.35), 90, 270, fill=col, width=int(s * 0.16))
    d.arc((cx + s * 0.6, cy - s * 0.6, cx + s * 1.45, cy + s * 0.35), 270, 90, fill=col, width=int(s * 0.16))


def draw_credits(d, sid):
    names = [PHOTO_CREDITS[s] for s in SCENE_PHOTOS.get(sid, [])]
    if names:
        uniq = []
        for n in names:
            if n not in uniq: uniq.append(n)
        text(d, (W // 2, 1700), "Photos: " + " · ".join(uniq) + ", via Wikimedia Commons", M(25, 600), SOFT, "mm",
             stroke=2, sfill=INK)


def cutimg(slot, h): return load_cut(f"{HERE}/photos_{NAME}/_{slot}_cut.png", h)


def sticker(img, slot, cx, ybot, h, shadow, lt, st):
    if lt < st: return
    c = cutimg(slot, h)
    rise = int((1 - min(1.0, back((lt - st) / 0.4))) * 500)
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    nice_sticker(layer, c, cx - c.width // 2, ybot - c.height + rise, shadow)
    img.paste(layer, (0, 0), layer)


def namecard(d, cx, y, first, last, sub, col):
    d.rounded_rectangle((cx - 250, y, cx + 250, y + 200), 18, fill=WHITE)
    d.rectangle((cx - 250, y, cx - 236, y + 200), fill=col)
    text(d, (cx + 7, y + 40), first, B(52), INK, "mm")
    text(d, (cx + 7, y + 104), last, fit(d, last, 96, 460), col, "mm")
    d.rounded_rectangle((cx - 190, y + 146, cx + 204, y + 188), 21, fill=INK)
    text(d, (cx + 7, y + 168), sub, B(36), LIME, "mm")


def col_heads(d, y, xa=410, xb=710):
    for cx, s, col in ((xa, "A", RED), (xb, "B", ORANGE)):
        d.ellipse((cx - 60, y - 60, cx + 60, y + 60), fill=col, outline=WHITE, width=6)
        text(d, (cx, y + 2), s, B(86), WHITE, "mm")


def draw(v, img, d, sid, lt, dur, a, dy):
    split_bg(img, lt); d = ImageDraw.Draw(img)

    if sid == "hook":
        k = min(1.0, 0.6 + 0.4 * back(lt / 0.4))
        d.rounded_rectangle((W // 2 - 300, 190, W // 2 + 300, 270), 14, fill=INK)
        text(d, (W // 2, 232), "NFL · QB SEASONS", B(58), LIME, "mm")
        text(d, (W // 2, 370 + dy), "STATISTICAL TWINS", fit(d, "STATISTICAL TWINS", int(150 * k), W - 90), WHITE, "mm", stroke=6, sfill=INK)
        badge(d, W // 2 - 240, 760, "A", RED, lt, 0.5)
        badge(d, W // 2 + 240, 1020, "B", ORANGE, lt, 0.8)
        if lt > 2.0:
            d.rounded_rectangle((60, 1200, W - 60, 1300), 16, fill=WHITE)
            text(d, (W // 2, 1252), "SAME NUMBERS.", B(84), INK, "mm")
        if lt > 2.7:
            d.rounded_rectangle((60, 1310, W - 60, 1410), 16, fill=LIME)
            text(d, (W // 2, 1362), "OPPOSITE ENDINGS.", B(84), INK, "mm")

    elif sid == "stats":
        d = dim(img, 120)
        col_heads(d, 250)
        y0 = 350; rh = 175
        for i, (lab, ta, tb, gap) in enumerate(ROWS):
            st = 0.4 + i * 1.0
            if lt < st: continue
            y = y0 + i * rh; x0 = slide(lt, st, -900 if i % 2 == 0 else 900)
            d.rounded_rectangle((40 + x0, y, W - 40 + x0, y + rh - 20), 18, fill=WHITE)
            text(d, (70 + x0, y + 78), lab, fit(d, lab, 50, 200), (90, 92, 100), "lm")
            d.rounded_rectangle((290 + x0, y + 18, 530 + x0, y + rh - 38), 14, fill=RED)
            d.rounded_rectangle((590 + x0, y + 18, 830 + x0, y + rh - 38), 14, fill=ORANGE)
            punch(d, (410 + x0, y + 78), ta, 100, lt, st + 0.1, WHITE)
            punch(d, (710 + x0, y + 78), tb, 100, lt, st + 0.22, WHITE)
            text(d, (560 + x0, y + 78), "≈" if i != 1 else "~", M(50, 900), INK, "mm")
            if lt > st + 0.5:
                d.rounded_rectangle((850 + x0, y + 50, W - 60 + x0, y + 106), 28, fill=INK)
                text(d, ((850 + W - 60) // 2 + x0, y + 78), gap, fit(d, gap, 36, 150), LIME, "mm")
        if lt > 5.6:
            d.rounded_rectangle((W // 2 - 340, 1250, W // 2 + 340, 1320), 35, fill=LIME)
            text(d, (W // 2, 1286), "REGULAR SEASON · 17 GAMES EACH", B(44), INK, "mm")

    elif sid == "led":
        d = dim(img, 150)
        text(d, (W // 2, 260 + dy), "BOTH LED THE NFL IN...", fit(d, "BOTH LED THE NFL IN...", 110, W - 100), WHITE, "mm", stroke=5, sfill=INK)
        for i, (lab, st) in enumerate((("PASSING YARDS", 0.6), ("TOUCHDOWN PASSES", 1.4))):
            if lt < st: continue
            y = 430 + i * 300; x0 = slide(lt, st, 900)
            d.rounded_rectangle((60 + x0, y, W - 60 + x0, y + 240), 24, fill=WHITE)
            text(d, (W // 2 + x0, y + 70), lab, fit(d, lab, 92, W - 200), INK, "mm")
            for cx, col, s in ((W // 2 - 200, RED, "A"), (W // 2 + 200, ORANGE, "B")):
                d.rounded_rectangle((cx - 150 + x0, y + 130, cx + 150 + x0, y + 210), 40, fill=col)
                text(d, (cx - 50 + x0, y + 170), s, B(64), WHITE, "mm")
                check(d, cx + 50 + x0, y + 168, 22, WHITE, 10)
        if lt > 2.2:
            fk.stamp(img, "NO. 1 IN BOTH", W // 2, 1150, lt, 2.2, LIME, 72, -4, fill=INK)

    elif sid == "endings":
        d = dim(img, 170)
        text(d, (W // 2, 250 + dy), "BUT THEN... THE ENDINGS", fit(d, "BUT THEN... THE ENDINGS", 104, W - 100), LIME, "mm")
        # A card
        if lt > 0.3:
            x0 = slide(lt, 0.3, -900)
            d.rounded_rectangle((50 + x0, 360, W - 50 + x0, 760), 26, fill=RED)
            text(d, (110 + x0, 420), "PLAYER A", B(58), GOLD, "lm")
            trophy(d, W - 190 + x0, 520, 70, GOLD)
            for j, s in enumerate(["14-3 RECORD", "LEAGUE MVP", "WON THE SUPER BOWL"]):
                if lt > 0.6 + j * 0.4:
                    text(d, (110 + x0, 510 + j * 75), s, B(68), WHITE, "lm")
            if lt > 1.4: fk.stamp(img, "CHAMPION", W - 240 + x0, 690, lt, 1.4, GOLD, 48, -6, fill=RED_D)
        if lt > 2.8:
            d = ImageDraw.Draw(img); x0 = slide(lt, 2.8, 900)
            d.rounded_rectangle((50 + x0, 800, W - 50 + x0, 1200), 26, fill=BLACK, outline=ORANGE, width=8)
            text(d, (110 + x0, 860), "PLAYER B", B(58), ORANGE, "lm")
            d.ellipse((W - 260 + x0, 880, W - 120 + x0, 1020), fill=ORANGE); xmark(d, W - 190 + x0, 950, 34)
            for j, s in enumerate(["9-8 RECORD", "MISSED THE PLAYOFFS", "SEASON OVER IN WEEK 18"]):
                if lt > 3.1 + j * 0.4:
                    text(d, (110 + x0, 950 + j * 75), s, B(68), WHITE, "lm")
            if lt > 3.9: fk.stamp(img, "HOME IN JANUARY", W - 300 + x0, 1168, lt, 3.9, ORANGE, 44, 5, fill=INK)

    elif sid == "count":
        d = dim(img, 120)
        n = max(1, 3 - int(lt)); k = back((lt % 1.0) / 0.3)
        text(d, (W // 2, 300 + dy), "NAME BOTH QBs", fit(d, "NAME BOTH QBs", 150, W - 100), WHITE, "mm", stroke=6, sfill=INK)
        d.ellipse((W // 2 - 240, 520, W // 2 + 240, 1000), fill=INK, outline=LIME, width=14)
        text(d, (W // 2, 770), str(n), B(int(330 * min(1.1, 0.5 + 0.5 * k))), LIME, "mm")
        bw = int((W - 200) * min(1, lt / 3.0))
        d.rounded_rectangle((100, 1100, W - 100, 1140), 20, fill=(0, 0, 0))
        if bw > 20: d.rounded_rectangle((100, 1100, 100 + bw, 1140), 20, fill=LIME)
        d.rounded_rectangle((W // 2 - 360, 1195, W // 2 + 360, 1265), 35, fill=INK)
        text(d, (W // 2, 1230), "Comment your guess before the reveal", M(40, 600), SOFT, "mm")

    elif sid in ("revA", "revB"):
        col_heads(d, 230, W // 4 + 10, 3 * W // 4 - 10)
        yb = 1010
        sticker(img, "mahomes_c", W // 4 + 10, yb + 30, 680, RED_D, lt if sid == "revA" else 9, 0.05)
        if sid == "revB": sticker(img, "burrow_a", 3 * W // 4 - 10, yb + 30, 680, (90, 30, 6), lt, 0.05)
        d = ImageDraw.Draw(img)
        if sid == "revA": badge(d, 3 * W // 4, 700, "B", ORANGE, 9, 0, 150)
        if sid == "revA":
            if lt > 0.6: namecard(d, W // 4 + 10, yb, "PATRICK", "MAHOMES", "2022 · CHIEFS", RED)
        else:
            namecard(d, W // 4 + 10, yb, "PATRICK", "MAHOMES", "2022 · CHIEFS", RED)
            if lt > 0.6: namecard(d, 3 * W // 4 - 10, yb, "JOE", "BURROW", "2024 · BENGALS", ORANGE)
        if lt > 1.4:
            if sid == "revA": fk.stamp(img, "MAHOMES!", W // 4 + 10, 1320, lt, 1.4, LIME, 66, -6, fill=INK)
            else: fk.stamp(img, "BURROW!", 3 * W // 4 - 10, 1320, lt, 1.4, LIME, 66, 6, fill=INK)

    elif sid == "history":
        d = dim(img, 200)
        d.rounded_rectangle((W // 2 - 250, 190, W // 2 + 250, 262), 14, fill=ORANGE)
        text(d, (W // 2, 227), "2024 BENGALS", B(58), WHITE, "mm")
        text(d, (W // 2, 340 + dy), "FIRST TEAM EVER TO MISS", fit(d, "FIRST TEAM EVER TO MISS", 96, W - 90), WHITE, "mm")
        text(d, (W // 2, 430 + dy), "THE PLAYOFFS WITH THE NFL'S...", fit(d, "THE PLAYOFFS WITH THE NFL'S...", 96, W - 90), LIME, "mm")
        rows = [("PASSING YARDS LEADER", "JOE BURROW", "4,918 YDS"), ("RECEIVING YARDS LEADER", "JA'MARR CHASE", "1,708 YDS"),
                ("SACK LEADER", "TREY HENDRICKSON", "NO. 1")]
        for i, (lab, nm, val) in enumerate(rows):
            st = 1.4 + i * 0.9
            if lt < st: continue
            y = 530 + i * 230; x0 = slide(lt, st, -900)
            d.rounded_rectangle((60 + x0, y, W - 60 + x0, y + 190), 22, fill=WHITE)
            d.rectangle((60 + x0, y, 80 + x0, y + 190), fill=ORANGE)
            text(d, (115 + x0, y + 52), lab, B(46), (110, 112, 120), "lm")
            text(d, (115 + x0, y + 125), nm, fit(d, nm, 80, 600), INK, "lm")
            d.rounded_rectangle((W - 330 + x0, y + 92, W - 90 + x0, y + 158), 33, fill=INK)
            text(d, (W - 210 + x0, y + 125), val, fit(d, val, 46, 220), LIME, "mm")
        if lt > 4.4:
            fk.stamp(img, "AND STILL 9-8", W // 2, 1300, lt, 4.4, ORANGE, 70, -4, fill=INK)

    elif sid == "take":
        x0 = slide(lt, 0.1, 900)
        d.rounded_rectangle((50 + x0, 190, W - 50 + x0, 960), 28, fill=WHITE)
        d.rounded_rectangle((90 + x0, 230, 410 + x0, 326), 16, fill=INK)
        text(d, (250 + x0, 279), "THE TAKE:", B(72), LIME, "mm")
        lines = ["BURROW'S 2024 WAS THE", "BETTER QB SEASON."]
        f = fit(d, lines[0], 100, W - 200)
        for i, s in enumerate(lines): text(d, (90 + x0, 405 + i * 92), s, f, ORANGE if i else INK, "lm")
        if lt > 1.6:
            chips = [("MORE TDs", "43 vs 41"), ("FEWER INTs", "9 vs 12"), ("COMP %", "70.6 vs 67.1")]
            for j, (a1, b1) in enumerate(chips):
                cx = 90 + x0 + j * 305
                d.rounded_rectangle((cx, 560, cx + 285, 700), 18, fill=BLACK)
                text(d, (cx + 142, 600), a1, B(40), LIME, "mm")
                text(d, (cx + 142, 657), b1, fit(d, b1, 52, 260), WHITE, "mm")
        if lt > 3.2:
            d.rounded_rectangle((90 + x0, 740, W - 90 + x0, 920), 18, fill=RED)
            text(d, (W // 2 + x0, 790), "Mahomes had the better TEAM.", fit(d, "Mahomes had the better TEAM.", 58, W - 240), WHITE, "mm")
            text(d, (W // 2 + x0, 865), "QB stats don't win rings alone.", fit(d, "QB stats don't win rings alone.", 50, W - 240), GOLD, "mm")
        if lt > 0.6:
            sticker(img, "burrow_a", W // 2, 1460, 470, (90, 30, 6), lt, 0.6)

    elif sid == "outro":
        text(d, (W // 2, 250 + dy), "WHOSE SEASON", fit(d, "WHOSE SEASON", 150, W - 120), WHITE, "mm", stroke=6, sfill=INK)
        text(d, (W // 2, 390 + dy), "WAS BETTER?", B(150), LIME, "mm", stroke=6, sfill=INK)
        sticker(img, "mahomes_c", W // 4 + 10, 1180, 640, RED_D, lt, 0.1)
        sticker(img, "burrow_a", 3 * W // 4 - 10, 1180, 640, (90, 30, 6), lt, 0.25)
        d = ImageDraw.Draw(img)
        for cx, s, col in ((W // 4 + 10, "A · MAHOMES '22", RED), (3 * W // 4 - 10, "B · BURROW '24", ORANGE)):
            d.rounded_rectangle((cx - 240, 1150, cx + 240, 1240), 20, fill=col, outline=WHITE, width=4)
            text(d, (cx, 1196), s, B(58), WHITE, "mm")
        if lt > 0.8:
            d.rounded_rectangle((W // 2 - 380, 1290, W // 2 + 380, 1370), 40, fill=LIME)
            text(d, (W // 2, 1331), "Comment A or B · Follow @sportssauce", B(46), INK, "mm")

    draw_credits(ImageDraw.Draw(img), sid)
