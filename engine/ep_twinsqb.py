"""Statistical Twins (NFL): Peyton Manning 2004 Colts vs Tom Brady 2007 Patriots — split screen, Barlow Condensed, silent.
Look differs from ep_twinsmj: Colts blue / Patriots red split with yard-line stripes, ice-blue accent,
comparison bars per stat row, cut-out sticker reveals (not polaroids), record-chain scene."""
import os, json as _json
import ss2
HERE = os.path.dirname(os.path.abspath(__file__))
BLUE = (0, 83, 155); BLUE_D = (0, 34, 74); RED = (190, 14, 46); RED_D = (70, 4, 18)
ICE = (150, 215, 255); WHITE = (255, 255, 255); INK = (10, 14, 24); SOFT = (220, 228, 240); NAVY = (0, 34, 68)

from ss2 import *
from PIL import Image, ImageDraw
import ep_fake3 as fk
from cutouts import load_cut, nice_sticker
ss2.TH.clear()
ss2.set_theme(style="dark", dots=(0, 0, 0), logo=ICE, card=WHITE, neg=RED, music="beat", bg1=(14, 18, 30), bg2=(6, 8, 14), acc=ICE,
              white=WHITE, ink=INK, grey=SOFT, bar=ICE, handle=WHITE, src=(200, 208, 222), credit_size=18, jersey_alpha=0,
              music_level=0.35, sfx_level=0.3,
              font_head=f"{HERE}/fonts/BarlowCondensed-Bold.ttf", font_body=f"{HERE}/fonts/BarlowCondensed-SemiBold.ttf")

NAME = "twinsqb"
DATE = ""
JERSEY = ""
SOURCE = "Stats: StatMuse · NFL.com · Colts.com · Fox Sports · Deseret News · Bleacher Report"
GAP = {}

SCENES = [
    ("hook", "", "Two MVP quarterback seasons. One touchdown apart. Can you name both?"),
    ("stats", "", "Regular season, 16 games each. Player A vs Player B."),
    ("clue", "", "Clue: each one set a new NFL record for touchdown passes in a season."),
    ("count", "", "Lock in your guess..."),
    ("revA", "", "Player A: Peyton Manning, 2004 Colts."),
    ("revB", "", "Player B: Tom Brady, 2007 Patriots."),
    ("diff", "", "The difference: Peyton threw 81 fewer passes. Brady went 16-0."),
    ("chain", "", "The record chain: Marino 48, Manning 49, Brady 50... then Manning 55 in 2013."),
    ("take", "", "The take: Peyton's 2004 was the better QB season. Same TDs, 81 fewer throws, higher rating."),
    ("outro", "", "Whose season was better? Comment A or B and follow Sports Sauce."),
]
DUR = {"hook": 4.0, "stats": 8.4, "clue": 5.2, "count": 3.4, "revA": 4.2, "revB": 4.4,
       "diff": 6.6, "chain": 6.6, "take": 6.6, "outro": 4.4}

# (label, A text, B text, A value, B value, higher_is_better)
ROWS = [("GAMES", "16", "16", 16, 16, True), ("PASS YDS", "4,557", "4,806", 4557, 4806, True),
        ("PASS TD", "49", "50", 49, 50, True), ("INT", "10", "8", 10, 8, False),
        ("COMP %", "67.6", "68.9", 67.6, 68.9, True), ("RATING", "121.1", "117.2", 121.1, 117.2, True)]
CLUES = ["NEW SINGLE-SEASON TD RECORD", "LEAGUE MVP", "NO SUPER BOWL RING THAT SEASON"]

CUES = [("hook", "boom", 0.1), ("hook", "whoosh", 1.0)]
CUES += [("stats", "tick", 0.5 + i * 0.9) for i in range(len(ROWS))]
CUES += [("clue", "tick", 0.5 + i * 0.95) for i in range(len(CLUES))] + [("clue", "boom", 0.5 + 3 * 0.95)]
CUES += [("count", "tick", 0.2), ("count", "tick", 1.2), ("count", "tick", 2.2), ("count", "riser", 1.8)]
CUES += [("revA", "boom", 0.05), ("revB", "boom", 0.05), ("revB", "crowd", 0.3)]
CUES += [("diff", "whoosh", 0.3), ("diff", "tick", 2.2), ("diff", "tick", 3.8)]
CUES += [("chain", "tick", 0.6 + i * 0.95) for i in range(4)] + [("chain", "boom", 0.6 + 3 * 0.95)]
CUES += [("take", "whoosh", 0.1), ("outro", "tick", 0.4)]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"revA": ["peyton_c"], "revB": ["peyton_c", "brady_b"], "take": ["peyton_c", "brady_b"],
                "outro": ["peyton_c", "brady_b"]}
def credit_line(sid): return ""


def B(size): return A(size)


def fit(d, s, size, maxw):
    while size > 20 and tw(d, s, B(size)) > maxw: size -= 2
    return B(size)


def split_bg(img, lt):
    """Left Colts blue, right Patriots red, with faint yard-line stripes and hash marks."""
    if not hasattr(split_bg, "cache"):
        im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
        for y in range(H):
            k = y / H
            l = tuple(int(BLUE[i] * (1 - k) + BLUE_D[i] * k) for i in range(3))
            r = tuple(int(RED[i] * (1 - k) + RED_D[i] * k) for i in range(3))
            d.line((0, y, W // 2, y), fill=l); d.line((W // 2, y, W, y), fill=r)
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
        for y in range(80, H, 160):
            od.line((0, y, W, y), fill=(255, 255, 255, 16), width=4)
            for x in (W // 2 - 220, W // 2 + 220):
                od.line((x - 20, y + 80, x + 20, y + 80), fill=(255, 255, 255, 14), width=4)
        im = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")
        d = ImageDraw.Draw(im); d.rectangle((W // 2 - 5, 0, W // 2 + 5, H), fill=ICE)
        split_bg.cache = im
    img.paste(split_bg.cache)


def vs(d, y, r=58):
    d.regular_polygon((W // 2, y, r + 6), 6, rotation=30, fill=ICE, outline=INK)
    text(d, (W // 2, y + 4), "VS", B(int(r * 1.1)), INK, "mm")


def check(d, cx, cy, s, col=WHITE, w=11):
    d.line((cx - s, cy, cx - s * 0.3, cy + s * 0.7, cx + s, cy - s * 0.8), fill=col, width=w, joint="curve")


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def headers(d, y=230):
    for cx, s in ((W // 4, "PLAYER A"), (3 * W // 4, "PLAYER B")):
        d.rounded_rectangle((cx - 190, y - 52, cx + 190, y + 52), 14, fill=INK)
        text(d, (cx, y + 3), s, B(82), ICE, "mm")


def helmet_q(d, cx, cy, lt, st, s=1.0):
    """Mystery card: rounded shield with a question mark."""
    if lt < st: return
    k = min(1.15, back((lt - st) / 0.35)); w = int(330 * s * (0.7 + 0.3 * k)); h = int(w * 1.25)
    d.rounded_rectangle((cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2), 40, fill=(0, 0, 0), outline=ICE, width=8)
    text(d, (cx, cy), "?", B(int(w * 0.8)), ICE, "mm")


def draw_credits(d, sid):
    names = [PHOTO_CREDITS[s] for s in SCENE_PHOTOS.get(sid, [])]
    if names:
        text(d, (W // 2, 1700), "Photos: " + " · ".join(names) + ", via Wikimedia Commons", M(25, 600), SOFT, "mm",
             stroke=2, sfill=INK)


def cutimg(slot, h): return load_cut(f"{HERE}/photos_{NAME}/_{slot}_cut.png", h)


def sticker(img, slot, cx, ybot, h, shadow, lt, st):
    """Cut-out rising from behind the name card; bottom (cropped) edge sits behind the card."""
    if lt < st: return
    c = cutimg(slot, h)
    rise = int((1 - min(1.0, back((lt - st) / 0.4))) * 500)
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    nice_sticker(layer, c, cx - c.width // 2, ybot - c.height + rise, shadow)
    img.paste(layer, (0, 0), layer)


def namecard(d, cx, y, first, last, sub):
    d.rounded_rectangle((cx - 255, y - 10, cx + 255, y + 210), 22, fill=WHITE)
    text(d, (cx, y + 38), first, B(54), INK, "mm")
    text(d, (cx, y + 105), last, fit(d, last, 96, 470), NAVY, "mm")
    d.rounded_rectangle((cx - 200, y + 150, cx + 200, y + 196), 23, fill=INK)
    text(d, (cx, y + 174), sub, B(38), ICE, "mm")


def draw(v, img, d, sid, lt, dur, a, dy):
    split_bg(img, lt); d = ImageDraw.Draw(img)
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        k = min(1.0, 0.6 + 0.4 * back(lt / 0.4))
        text(d, (W // 2, 250 + dy), "STATISTICAL TWINS", fit(d, "STATISTICAL TWINS", int(140 * k), W - 100), WHITE, "mm", stroke=6, sfill=INK)
        if lt > 0.4:
            d.rounded_rectangle((W // 2 - 330, 340, W // 2 + 330, 440), 16, fill=ICE)
            text(d, (W // 2, 392), "QB EDITION", B(84), INK, "mm")
        helmet_q(d, W // 4, 760, lt, 0.6); helmet_q(d, 3 * W // 4, 760, lt, 0.85)
        if lt > 0.85: vs(d, 760)
        if lt > 1.8:
            text(d, (W // 2, 1100), "TWO MVP SEASONS.", B(92), WHITE, "mm", stroke=4, sfill=INK)
        if lt > 2.5:
            text(d, (W // 2, 1200), "ONE TOUCHDOWN APART.", B(92), ICE, "mm", stroke=4, sfill=INK)

    elif sid == "stats":
        headers(d)
        y0 = 330; rh = 158
        for i, (lab, ta, tb, va, vb, hib) in enumerate(ROWS):
            st = 0.4 + i * 0.9
            if lt < st: continue
            y = y0 + i * rh
            ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
            od.rounded_rectangle((36, y, W - 36, y + rh - 16), 20, fill=(0, 0, 0, 80))
            # comparison bars from the centre outwards, scaled to the larger value
            g = min(1.0, ease((lt - st) / 0.5)); mx = max(va, vb)
            for val, sgn in ((va, -1), (vb, 1)):
                L = int(380 * (val / mx) * g)
                if sgn < 0: od.rectangle((W // 2 - 10 - L, y + rh - 34, W // 2 - 10, y + rh - 24), fill=ICE + (200,))
                else: od.rectangle((W // 2 + 10, y + rh - 34, W // 2 + 10 + L, y + rh - 24), fill=ICE + (200,))
            img.paste(ov, (0, 0), ov); d = ImageDraw.Draw(img)
            punch(d, (W // 4 - 20, y + 60), ta, 104, lt, st, WHITE)
            punch(d, (3 * W // 4 + 20, y + 60), tb, 104, lt, st + 0.12, WHITE)
            d.rounded_rectangle((W // 2 - 92, y + 30, W // 2 + 92, y + 90), 14, fill=WHITE)
            text(d, (W // 2, y + 61), lab, fit(d, lab, 44, 170), INK, "mm")
        if lt > 5.9:
            d.rounded_rectangle((W // 2 - 330, 1290, W // 2 + 330, 1360), 35, fill=ICE)
            text(d, (W // 2, 1326), "REGULAR SEASON · 16 GAMES EACH", B(42), INK, "mm")

    elif sid == "clue":
        text(d, (W // 2, 250 + dy), "CLUE: BOTH PLAYERS...", fit(d, "CLUE: BOTH PLAYERS...", 110, W - 120), WHITE, "mm", stroke=5, sfill=INK)
        for i, lab in enumerate(CLUES):
            st = 0.5 + i * 0.95
            if lt < st: continue
            y = 400 + i * 220; x0 = slide(lt, st, -900)
            d.rounded_rectangle((50 + x0, y, W - 50 + x0, y + 180), 24, fill=WHITE)
            text(d, (W // 2 + x0, y + 92), lab, fit(d, lab, 66, W - 440), INK, "mm")
            for cx, col in ((140, BLUE), (W - 140, RED)):
                d.ellipse((cx - 50 + x0, y + 40, cx + 50 + x0, y + 140), fill=col)
                check(d, cx + x0, y + 92, 24)
        if lt > 0.5 + 3 * 0.95:
            fk.stamp(img, "BACK-TO-BACK RECORDS", W // 2, 1180, lt, 0.5 + 3 * 0.95, ICE, 62, 3, fill=INK)

    elif sid == "count":
        n = max(1, 3 - int(lt)); k = back((lt % 1.0) / 0.3)
        text(d, (W // 2, 300 + dy), "WHO ARE THEY?", B(150), WHITE, "mm", stroke=6, sfill=INK)
        d.regular_polygon((W // 2, 760, 230), 6, rotation=30, fill=INK, outline=ICE, width=12)
        text(d, (W // 2, 770), str(n), B(int(330 * min(1.1, 0.5 + 0.5 * k))), ICE, "mm")
        bw = int((W - 200) * min(1, lt / 3.0))
        d.rounded_rectangle((100, 1100, W - 100, 1140), 20, fill=(0, 0, 0))
        if bw > 20: d.rounded_rectangle((100, 1100, 100 + bw, 1140), 20, fill=ICE)
        d.rounded_rectangle((W // 2 - 360, 1195, W // 2 + 360, 1265), 35, fill=INK)
        text(d, (W // 2, 1230), "Comment your guess before the reveal", M(40, 600), SOFT, "mm")

    elif sid in ("revA", "revB"):
        headers(d)
        yb = 1000  # namecards start here; stickers' bottoms tuck behind them
        sticker(img, "peyton_c", W // 4, yb + 40, 640, NAVY, lt if sid == "revA" else 9, 0.05)
        if sid == "revB": sticker(img, "brady_b", 3 * W // 4, yb + 40, 640, RED_D, lt, 0.05)
        d = ImageDraw.Draw(img)
        if sid == "revA": helmet_q(d, 3 * W // 4, 700, 9, 0, 0.9)
        if sid == "revA":
            if lt > 0.6: namecard(d, W // 4, yb, "PEYTON", "MANNING", "2004 · COLTS")
        else:
            namecard(d, W // 4, yb, "PEYTON", "MANNING", "2004 · COLTS")
            if lt > 0.6: namecard(d, 3 * W // 4, yb, "TOM", "BRADY", "2007 · PATRIOTS")
        vs(d, 1110, 50)
        if lt > 1.4:
            if sid == "revA": fk.stamp(img, "PEYTON!", W // 4, 1330, lt, 1.4, ICE, 70, -6, fill=INK)
            else: fk.stamp(img, "BRADY!", 3 * W // 4, 1330, lt, 1.4, ICE, 70, 6, fill=INK)

    elif sid == "diff":
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(ov).rectangle((0, 0, W, H), fill=(6, 8, 14, 190))
        img.paste(ov, (0, 0), ov); d = ImageDraw.Draw(img)
        text(d, (W // 2, 250 + dy), "SO WHAT'S THE DIFFERENCE?", fit(d, "SO WHAT'S THE DIFFERENCE?", 104, W - 100), WHITE, "mm")
        blocks = [(0.3, "PASS ATTEMPTS", "497", "578", "81 FEWER THROWS FOR PEYTON"),
                  (2.2, "YARDS PER ATTEMPT", "9.2", "8.3", "PEYTON MORE EFFICIENT"),
                  (3.8, "TEAM RECORD", "12-4", "16-0", "BRADY: PERFECT REG. SEASON")]
        for i, (st, lab, ta, tb, note) in enumerate(blocks):
            if lt < st: continue
            y = 370 + i * 330; x0 = slide(lt, st, 900)
            d.rounded_rectangle((50 + x0, y, W // 2 - 8 + x0, y + 290), 22, fill=BLUE)
            d.rounded_rectangle((W // 2 + 8 + x0, y, W - 50 + x0, y + 290), 22, fill=RED)
            d.rounded_rectangle((W // 2 - 220 + x0, y - 28, W // 2 + 220 + x0, y + 30), 16, fill=WHITE)
            text(d, (W // 2 + x0, y + 1), lab, fit(d, lab, 48, 420), INK, "mm")
            text(d, (W // 4 + 20 + x0, y + 130), ta, B(140), WHITE, "mm")
            text(d, (3 * W // 4 - 20 + x0, y + 130), tb, B(140), WHITE, "mm")
            text(d, (W // 2 + x0, y + 245), note, fit(d, note, 46, W - 180), ICE, "mm", stroke=3, sfill=INK)
        text(d, (W // 4, 1400), "A · MANNING", B(48), SOFT, "mm"); text(d, (3 * W // 4, 1400), "B · BRADY", B(48), SOFT, "mm")

    elif sid == "chain":
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(ov).rectangle((0, 0, W, H), fill=(6, 8, 14, 205))
        img.paste(ov, (0, 0), ov); d = ImageDraw.Draw(img)
        text(d, (W // 2, 240 + dy), "THE TD-PASS RECORD CHAIN", fit(d, "THE TD-PASS RECORD CHAIN", 100, W - 100), ICE, "mm")
        text(d, (W // 2, 330 + dy), "Most touchdown passes in one season", M(42, 600), WHITE, "mm")
        rows = [("1984", "DAN MARINO", "48", (0, 142, 151)), ("2004", "PEYTON MANNING", "49", BLUE),
                ("2007", "TOM BRADY", "50", RED), ("2013", "PEYTON MANNING", "55", (251, 79, 20))]
        for i, (yr, nm, n, col) in enumerate(rows):
            st = 0.6 + i * 0.95
            if lt < st: continue
            y = 420 + i * 215; x0 = slide(lt, st, -900)
            if i: d.line((150 + x0, y - 45, 150 + x0, y), fill=ICE, width=8)
            d.rounded_rectangle((60 + x0, y, W - 60 + x0, y + 170), 22, fill=col)
            text(d, (100 + x0, y + 58), yr, B(56), WHITE, "lm")
            text(d, (100 + x0, y + 122), nm, B(66), WHITE, "lm")
            text(d, (W - 110 + x0, y + 88), n, B(140), WHITE, "rm", stroke=3, sfill=INK)
        if lt > 0.6 + 3 * 0.95 + 0.3:
            d.rounded_rectangle((W // 2 - 360, 1300, W // 2 + 360, 1380), 40, fill=ICE)
            text(d, (W // 2, 1341), "55 IS STILL THE NFL RECORD", B(52), INK, "mm")

    elif sid == "take":
        x0 = slide(lt, 0.1, 900)
        d.rounded_rectangle((50 + x0, 200, W - 50 + x0, 900), 28, fill=WHITE)
        d.rounded_rectangle((90 + x0, 240, 420 + x0, 340), 16, fill=INK)
        text(d, (255 + x0, 292), "THE TAKE:", B(74), ICE, "mm")
        lines = ["PEYTON'S 2004 WAS THE", "BETTER QB SEASON."]
        f = fit(d, lines[0], 100, W - 200)
        for i, s in enumerate(lines): text(d, (90 + x0, 420 + i * 92), s, f, NAVY, "lm")
        if lt > 1.6:
            for i, s in enumerate(["Same TDs (49 vs 50) on 81 fewer throws,", "higher rating (121.1 vs 117.2)."]):
                text(d, (90 + x0, 640 + i * 58), s, M(42, 700), INK, "lm")
        if lt > 3.0:
            d.rounded_rectangle((90 + x0, 780, W - 90 + x0, 864), 16, fill=RED)
            s = "Brady's 16-0 was the better TEAM year"
            text(d, (W // 2 + x0, 822), s, fit(d, s, 52, W - 240), WHITE, "mm")
        if lt > 0.6:
            sticker(img, "peyton_c", 290, 1560, 560, NAVY, lt, 0.6)
            sticker(img, "brady_b", W - 290, 1560, 560, RED_D, lt, 0.9)

    elif sid == "outro":
        text(d, (W // 2, 250 + dy), "WHOSE SEASON", fit(d, "WHOSE SEASON", 150, W - 120), WHITE, "mm", stroke=6, sfill=INK)
        text(d, (W // 2, 390 + dy), "WAS BETTER?", B(150), ICE, "mm", stroke=6, sfill=INK)
        sticker(img, "peyton_c", W // 4, 1180, 620, NAVY, lt, 0.1)
        sticker(img, "brady_b", 3 * W // 4, 1180, 620, RED_D, lt, 0.25)
        d = ImageDraw.Draw(img)
        for cx, s in ((W // 4, "A · PEYTON '04"), (3 * W // 4, "B · BRADY '07")):
            d.rounded_rectangle((cx - 230, 1150, cx + 230, 1240), 20, fill=INK)
            text(d, (cx, 1196), s, B(60), WHITE, "mm")
        vs(d, 860, 50)
        if lt > 0.8:
            d.rounded_rectangle((W // 2 - 380, 1300, W // 2 + 380, 1380), 40, fill=ICE)
            text(d, (W // 2, 1341), "Comment A or B · Follow @sportssauce", B(46), INK, "mm")

    draw_credits(ImageDraw.Draw(img), sid)
