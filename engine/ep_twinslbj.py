"""Statistical Twins (NBA): LeBron James 2017-18 Cavaliers vs Luka Doncic 2021-22 Mavericks — split screen, Barlow Condensed, silent.
Look differs from ep_twinsmj / ep_twinsqb: Cavs wine / Mavs royal-blue split with court arcs, gold accent,
round mystery badges, 'gap' chips on each stat row (no bars), timeline 'link' scene instead of a record chain."""
import os, json as _json
import ss2
HERE = os.path.dirname(os.path.abspath(__file__))
WINE = (134, 0, 56); WINE_D = (52, 0, 22); ROYAL = (0, 83, 188); ROYAL_D = (0, 30, 72)
GOLD = (253, 187, 48); WHITE = (255, 255, 255); INK = (14, 12, 20); SOFT = (232, 226, 236); PURP = (85, 37, 130)

from ss2 import *
from PIL import Image, ImageDraw
import ep_fake3 as fk
from cutouts import load_cut, nice_sticker
ss2.TH.clear()
ss2.set_theme(style="dark", dots=(0, 0, 0), logo=GOLD, card=WHITE, neg=WINE, music="beat", bg1=(20, 14, 26), bg2=(8, 6, 12), acc=GOLD,
              white=WHITE, ink=INK, grey=SOFT, bar=GOLD, handle=WHITE, src=(214, 206, 222), credit_size=18, jersey_alpha=0,
              music_level=0.35, sfx_level=0.3,
              font_head=f"{HERE}/fonts/BarlowCondensed-Bold.ttf", font_body=f"{HERE}/fonts/BarlowCondensed-SemiBold.ttf")

NAME = "twinslbj"
DATE = ""
JERSEY = ""
SOURCE = "Stats: Basketball-Reference · StatMuse · NBA.com · CBS Sports · NPR · ESPN"
GAP = {}

SCENES = [
    ("hook", "", "Same numbers. Two different superstars. Can you name both?"),
    ("stats", "", "Regular season, per game. Player A vs Player B."),
    ("clue", "", "Clue: both seasons had a lot in common..."),
    ("count", "", "Lock in your guess..."),
    ("revA", "", "Player A: LeBron James, 2017-18 Cavaliers."),
    ("revB", "", "Player B: Luka Dončić, 2021-22 Mavericks."),
    ("diff", "", "The difference: LeBron played all 82 games, shot 54.2%... at age 33."),
    ("link", "", "Then the twins became teammates in LA... until LeBron left for Philly."),
    ("take", "", "The take: LeBron's season was better. Same box score, 17 more games, way better shooting."),
    ("outro", "", "Whose season was better? Comment A or B and follow Sports Sauce."),
]
DUR = {"hook": 3.8, "stats": 8.0, "clue": 4.8, "count": 3.4, "revA": 3.8, "revB": 4.2,
       "diff": 6.4, "link": 6.2, "take": 6.0, "outro": 4.2}

# (label, A text, B text, A value, B value)
ROWS = [("POINTS", "27.5", "28.4", 27.5, 28.4), ("REBOUNDS", "8.6", "9.1", 8.6, 9.1),
        ("ASSISTS", "9.1", "8.7", 9.1, 8.7), ("STEALS", "1.4", "1.2", 1.4, 1.2),
        ("3PT %", "36.7", "35.3", 36.7, 35.3), ("MINUTES", "36.9", "35.4", 36.9, 35.4)]
CLUES = ["ALL-NBA FIRST TEAM", "SEASON ENDED VS. THE WARRIORS", "BOTH LATER WORE A LAKERS JERSEY"]

CUES = [("hook", "boom", 0.1), ("hook", "whoosh", 1.0)]
CUES += [("stats", "tick", 0.5 + i * 0.9) for i in range(len(ROWS))]
CUES += [("clue", "tick", 0.5 + i * 0.95) for i in range(len(CLUES))] + [("clue", "boom", 0.5 + 3 * 0.95)]
CUES += [("count", "tick", 0.2), ("count", "tick", 1.2), ("count", "tick", 2.2), ("count", "riser", 1.8)]
CUES += [("revA", "boom", 0.05), ("revB", "boom", 0.05), ("revB", "crowd", 0.3)]
CUES += [("diff", "whoosh", 0.3), ("diff", "tick", 2.2), ("diff", "tick", 3.9)]
CUES += [("link", "tick", 0.6 + i * 1.3) for i in range(3)] + [("link", "boom", 0.6 + 2 * 1.3)]
CUES += [("take", "whoosh", 0.1), ("outro", "tick", 0.4)]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"revA": ["lbj_b"], "revB": ["lbj_b", "l_b"], "link": ["lbj_b", "l_b"], "take": ["lbj_b", "l_b"],
                "outro": ["lbj_b", "l_b"]}
def credit_line(sid): return ""


def B(size): return A(size)


def fit(d, s, size, maxw):
    while size > 20 and tw(d, s, B(size)) > maxw: size -= 2
    return B(size)


def split_bg(img, lt):
    """Left Cavs wine, right Mavs royal blue, faint court arcs, gold divider."""
    if not hasattr(split_bg, "cache"):
        im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
        for y in range(H):
            k = y / H
            l = tuple(int(WINE[i] * (1 - k) + WINE_D[i] * k) for i in range(3))
            r = tuple(int(ROYAL[i] * (1 - k) + ROYAL_D[i] * k) for i in range(3))
            d.line((0, y, W // 2, y), fill=l); d.line((W // 2, y, W, y), fill=r)
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
        for r in (180, 520, 900):
            od.ellipse((W // 2 - r, H // 2 - r, W // 2 + r, H // 2 + r), outline=(255, 255, 255, 18), width=5)
        od.arc((-700, -300, 300, 700), -90, 90, fill=(255, 255, 255, 14), width=5)
        od.arc((W - 300, H - 700, W + 700, H + 300), 90, 270, fill=(255, 255, 255, 14), width=5)
        im = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")
        d = ImageDraw.Draw(im); d.rectangle((W // 2 - 4, 0, W // 2 + 4, H), fill=GOLD)
        split_bg.cache = im
    img.paste(split_bg.cache)


def vs(d, y, r=56):
    d.ellipse((W // 2 - r - 6, y - r - 6, W // 2 + r + 6, y + r + 6), fill=GOLD, outline=INK, width=4)
    text(d, (W // 2, y + 3), "VS", B(int(r * 1.05)), INK, "mm")


def check(d, cx, cy, s, col=WHITE, w=11):
    d.line((cx - s, cy, cx - s * 0.3, cy + s * 0.7, cx + s, cy - s * 0.8), fill=col, width=w, joint="curve")


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def headers(d, y=230):
    for cx, s, col in ((W // 4, "PLAYER A", WINE_D), (3 * W // 4, "PLAYER B", ROYAL_D)):
        d.rounded_rectangle((cx - 190, y - 50, cx + 190, y + 50), 50, fill=GOLD)
        text(d, (cx, y + 3), s, B(80), INK, "mm")


def mystery(d, cx, cy, lt, st, s=1.0):
    """Round mystery badge with a question mark."""
    if lt < st: return
    k = min(1.15, back((lt - st) / 0.35)); r = int(170 * s * (0.7 + 0.3 * k))
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=INK, outline=GOLD, width=10)
    d.ellipse((cx - r + 26, cy - r + 26, cx + r - 26, cy + r - 26), outline=(80, 70, 90), width=4)
    text(d, (cx, cy + 6), "?", B(int(r * 1.5)), GOLD, "mm")


def draw_credits(d, sid):
    names = [PHOTO_CREDITS[s] for s in SCENE_PHOTOS.get(sid, [])]
    if names:
        text(d, (W // 2, 1700), "Photos: " + " · ".join(dict.fromkeys(names)) + ", via Wikimedia Commons", M(25, 600), SOFT, "mm",
             stroke=2, sfill=INK)


def cutimg(slot, h): return load_cut(f"{HERE}/photos_{NAME}/_{slot}_cut.png", h)


def sticker(img, slot, cx, ybot, h, shadow, lt, st):
    """Cut-out rising from behind a card; its cropped bottom edge sits behind the card."""
    if lt < st: return
    c = cutimg(slot, h)
    rise = int((1 - min(1.0, back((lt - st) / 0.4))) * 500)
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    nice_sticker(layer, c, cx - c.width // 2, ybot - c.height + rise, shadow)
    img.paste(layer, (0, 0), layer)


def namecard(d, cx, y, first, last, sub, col):
    d.rounded_rectangle((cx - 255, y - 10, cx + 255, y + 210), 22, fill=WHITE)
    text(d, (cx, y + 30), first, B(50), INK, "mm")
    text(d, (cx, y + 108), last, fit(d, last, 88, 470), col, "mm")
    d.rounded_rectangle((cx - 210, y + 150, cx + 210, y + 196), 23, fill=INK)
    text(d, (cx, y + 174), sub, fit(d, sub, 38, 400), GOLD, "mm")


def dim(img, a=190):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(ov).rectangle((0, 0, W, H), fill=(10, 6, 14, a))
    img.paste(ov, (0, 0), ov)


def draw(v, img, d, sid, lt, dur, a, dy):
    split_bg(img, lt); d = ImageDraw.Draw(img)

    if sid == "hook":
        k = min(1.0, 0.6 + 0.4 * back(lt / 0.4))
        text(d, (W // 2, 240 + dy), "SAME PLAYER?", fit(d, "SAME PLAYER?", int(170 * k), W - 100), WHITE, "mm", stroke=6, sfill=INK)
        if lt > 0.4:
            d.rounded_rectangle((W // 2 - 340, 340, W // 2 + 340, 436), 48, fill=GOLD)
            text(d, (W // 2, 390), "STATISTICAL TWINS · NBA", fit(d, "STATISTICAL TWINS · NBA", 70, 620), INK, "mm")
        mystery(d, W // 4, 770, lt, 0.6); mystery(d, 3 * W // 4, 770, lt, 0.85)
        if lt > 0.85: vs(d, 770)
        if lt > 1.8:
            text(d, (W // 2, 1080), "NOPE. TWO SUPERSTARS.", fit(d, "NOPE. TWO SUPERSTARS.", 96, W - 100), WHITE, "mm", stroke=4, sfill=INK)
        if lt > 2.5:
            text(d, (W // 2, 1185), "CAN YOU NAME BOTH?", B(96), GOLD, "mm", stroke=4, sfill=INK)

    elif sid == "stats":
        headers(d)
        y0 = 320; rh = 160
        for i, (lab, ta, tb, va, vb) in enumerate(ROWS):
            st = 0.4 + i * 0.9
            if lt < st: continue
            y = y0 + i * rh
            ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
            od.rounded_rectangle((36, y, W - 36, y + rh - 18), 26, fill=(0, 0, 0, 90))
            img.paste(ov, (0, 0), ov); d = ImageDraw.Draw(img)
            punch(d, (W // 4 - 30, y + 72), ta, 112, lt, st, WHITE)
            punch(d, (3 * W // 4 + 30, y + 72), tb, 112, lt, st + 0.12, WHITE)
            d.rounded_rectangle((W // 2 - 100, y + 14, W // 2 + 100, y + 70), 28, fill=GOLD)
            text(d, (W // 2, y + 43), lab, fit(d, lab, 42, 180), INK, "mm")
            if lt > st + 0.4:
                gap = f"GAP {abs(va - vb):.1f}"
                d.rounded_rectangle((W // 2 - 70, y + 84, W // 2 + 70, y + 126), 21, fill=INK)
                text(d, (W // 2, y + 106), gap, B(34), GOLD, "mm")
        if lt > 5.9:
            d.rounded_rectangle((W // 2 - 340, 1290, W // 2 + 340, 1360), 35, fill=WHITE)
            text(d, (W // 2, 1326), "REGULAR SEASON · PER GAME", B(44), INK, "mm")

    elif sid == "clue":
        text(d, (W // 2, 250 + dy), "CLUES: BOTH PLAYERS...", fit(d, "CLUES: BOTH PLAYERS...", 110, W - 120), WHITE, "mm", stroke=5, sfill=INK)
        for i, lab in enumerate(CLUES):
            st = 0.5 + i * 0.95
            if lt < st: continue
            y = 400 + i * 220; x0 = slide(lt, st, 900)
            d.rounded_rectangle((50 + x0, y, W - 50 + x0, y + 180), 90, fill=WHITE)
            text(d, (W // 2 + x0, y + 92), lab, fit(d, lab, 64, W - 400), INK, "mm")
            for cx, col in ((140, WINE), (W - 140, ROYAL)):
                d.ellipse((cx - 52 + x0, y + 38, cx + 52 + x0, y + 142), fill=col)
                check(d, cx + x0, y + 92, 24)
        if lt > 0.5 + 3 * 0.95:
            fk.stamp(img, "SAME STORY, DIFFERENT ERA", W // 2, 1180, lt, 0.5 + 3 * 0.95, GOLD, 60, -3, fill=INK)

    elif sid == "count":
        n = max(1, 3 - int(lt)); k = back((lt % 1.0) / 0.3)
        text(d, (W // 2, 300 + dy), "WHO ARE THEY?", B(150), WHITE, "mm", stroke=6, sfill=INK)
        d.ellipse((W // 2 - 230, 760 - 230, W // 2 + 230, 760 + 230), fill=INK, outline=GOLD, width=12)
        # countdown ring
        d.arc((W // 2 - 200, 560, W // 2 + 200, 960), -90, -90 + int(360 * min(1, lt / 3.0)), fill=GOLD, width=16)
        text(d, (W // 2, 770), str(n), B(int(300 * min(1.1, 0.5 + 0.5 * k))), GOLD, "mm")
        bw = int((W - 200) * min(1, lt / 3.0))
        d.rounded_rectangle((100, 1100, W - 100, 1140), 20, fill=(0, 0, 0))
        if bw > 20: d.rounded_rectangle((100, 1100, 100 + bw, 1140), 20, fill=GOLD)
        d.rounded_rectangle((W // 2 - 360, 1195, W // 2 + 360, 1265), 35, fill=INK)
        text(d, (W // 2, 1230), "Comment your guess before the reveal", M(40, 600), SOFT, "mm")

    elif sid in ("revA", "revB"):
        headers(d)
        yb = 1000
        sticker(img, "lbj_b", W // 4, yb + 40, 620, WINE_D, lt if sid == "revA" else 9, 0.05)
        if sid == "revB": sticker(img, "l_b", 3 * W // 4, yb + 40, 660, ROYAL_D, lt, 0.05)
        d = ImageDraw.Draw(img)
        if sid == "revA": mystery(d, 3 * W // 4, 700, 9, 0, 0.95)
        if sid == "revA":
            if lt > 0.6: namecard(d, W // 4, yb, "LEBRON", "JAMES", "2017-18 · CAVALIERS", WINE)
        else:
            namecard(d, W // 4, yb, "LEBRON", "JAMES", "2017-18 · CAVALIERS", WINE)
            if lt > 0.6: namecard(d, 3 * W // 4, yb, "LUKA", "DONČIĆ", "2021-22 · MAVERICKS", ROYAL)
        vs(d, 1100, 48)
        if lt > 1.4:
            if sid == "revA": fk.stamp(img, "LEBRON!", W // 4, 1330, lt, 1.4, GOLD, 70, -6, fill=INK)
            else: fk.stamp(img, "LUKA!", 3 * W // 4, 1330, lt, 1.4, GOLD, 70, 6, fill=INK)

    elif sid == "diff":
        dim(img); d = ImageDraw.Draw(img)
        text(d, (W // 2, 250 + dy), "SO WHAT'S DIFFERENT?", fit(d, "SO WHAT'S DIFFERENT?", 110, W - 100), WHITE, "mm")
        blocks = [(0.3, "GAMES PLAYED", "82", "65", "LEBRON NEVER MISSED A GAME"),
                  (2.2, "FIELD GOAL %", "54.2", "45.7", "8.5 POINTS BETTER FOR LEBRON"),
                  (3.9, "AGE THAT SEASON", "33", "22", "LUKA WAS 11 YEARS YOUNGER")]
        for i, (st, lab, ta, tb, note) in enumerate(blocks):
            if lt < st: continue
            y = 370 + i * 330; x0 = slide(lt, st, -900)
            d.rounded_rectangle((50 + x0, y, W // 2 - 8 + x0, y + 290), 22, fill=WINE)
            d.rounded_rectangle((W // 2 + 8 + x0, y, W - 50 + x0, y + 290), 22, fill=ROYAL)
            d.rounded_rectangle((W // 2 - 220 + x0, y - 28, W // 2 + 220 + x0, y + 30), 29, fill=GOLD)
            text(d, (W // 2 + x0, y + 1), lab, fit(d, lab, 48, 420), INK, "mm")
            text(d, (W // 4 + 20 + x0, y + 130), ta, B(140), WHITE, "mm")
            text(d, (3 * W // 4 - 20 + x0, y + 130), tb, B(140), WHITE, "mm")
            text(d, (W // 2 + x0, y + 245), note, fit(d, note, 46, W - 180), GOLD, "mm", stroke=3, sfill=INK)
        text(d, (W // 4, 1400), "A · LEBRON", B(48), SOFT, "mm"); text(d, (3 * W // 4, 1400), "B · LUKA", B(48), SOFT, "mm")

    elif sid == "link":
        dim(img, 205); d = ImageDraw.Draw(img)
        text(d, (W // 2, 240 + dy), "THE TWINS' PLOT TWIST", fit(d, "THE TWINS' PLOT TWIST", 104, W - 100), GOLD, "mm")
        rows = [("FEB 2025", "LUKA TRADED TO THE LAKERS", PURP),
                ("2025 & 2026", "TEAMMATES WITH LEBRON IN LA", (120, 70, 170)),
                ("JULY 2026", "LEBRON LEAVES FOR THE 76ERS", (0, 107, 182))]
        for i, (yr, nm, col) in enumerate(rows):
            st = 0.6 + i * 1.3
            if lt < st: continue
            y = 400 + i * 230; x0 = slide(lt, st, 900)
            if i: d.line((140 + x0, y - 60, 140 + x0, y), fill=GOLD, width=8)
            d.rounded_rectangle((60 + x0, y, W - 60 + x0, y + 170), 24, fill=col)
            d.ellipse((110 + x0, y + 55, 170 + x0, y + 115), fill=GOLD)
            text(d, (200 + x0, y + 52), yr, B(54), GOLD, "lm")
            text(d, (200 + x0, y + 118), nm, fit(d, nm, 66, W - 320), WHITE, "lm")
        if lt > 0.6 + 2 * 1.3 + 0.5:
            sticker(img, "lbj_b", 300, 1360, 300, WINE_D, lt, 0.6 + 2 * 1.3 + 0.5)
            sticker(img, "l_b", W - 300, 1360, 320, ROYAL_D, lt, 0.6 + 2 * 1.3 + 0.7)
            d = ImageDraw.Draw(img)
            d.rounded_rectangle((W // 2 - 330, 1320, W // 2 + 330, 1400), 40, fill=GOLD)
            text(d, (W // 2, 1361), "TWINS · TEAMMATES · RIVALS", B(48), INK, "mm")

    elif sid == "take":
        x0 = slide(lt, 0.1, -900)
        d.rounded_rectangle((50 + x0, 200, W - 50 + x0, 900), 28, fill=WHITE)
        d.rounded_rectangle((90 + x0, 240, 420 + x0, 340), 50, fill=GOLD)
        text(d, (255 + x0, 292), "THE TAKE:", B(74), INK, "mm")
        lines = ["LEBRON'S 2017-18 WAS", "THE BETTER SEASON."]
        f = fit(d, lines[0], 100, W - 200)
        for i, s in enumerate(lines): text(d, (90 + x0, 420 + i * 92), s, f, WINE, "lm")
        if lt > 1.6:
            for i, s in enumerate(["Same box score, but 17 more games", "and 54.2% vs 45.7% from the field."]):
                text(d, (90 + x0, 640 + i * 58), s, M(42, 700), INK, "lm")
        if lt > 3.0:
            d.rounded_rectangle((90 + x0, 780, W - 90 + x0, 864), 16, fill=ROYAL)
            s = "But Luka did it at 22. Scary."
            text(d, (W // 2 + x0, 822), s, fit(d, s, 52, W - 240), WHITE, "mm")
        if lt > 0.6:
            sticker(img, "lbj_b", 300, 1400, 480, WINE_D, lt, 0.6)
            sticker(img, "l_b", W - 300, 1400, 520, ROYAL_D, lt, 0.9)
            d = ImageDraw.Draw(img)
            d.rounded_rectangle((60, 1360, W - 60, 1430), 35, fill=GOLD)
            text(d, (W // 4 + 10, 1396), "A · LEBRON '18", B(46), INK, "mm")
            text(d, (3 * W // 4 - 10, 1396), "B · LUKA '22", B(46), INK, "mm")

    elif sid == "outro":
        text(d, (W // 2, 250 + dy), "WHOSE SEASON", fit(d, "WHOSE SEASON", 150, W - 120), WHITE, "mm", stroke=6, sfill=INK)
        text(d, (W // 2, 390 + dy), "WAS BETTER?", B(150), GOLD, "mm", stroke=6, sfill=INK)
        sticker(img, "lbj_b", W // 4, 1180, 600, WINE_D, lt, 0.1)
        sticker(img, "l_b", 3 * W // 4, 1180, 640, ROYAL_D, lt, 0.25)
        d = ImageDraw.Draw(img)
        for cx, s in ((W // 4, "A · LEBRON '18"), (3 * W // 4, "B · LUKA '22")):
            d.rounded_rectangle((cx - 230, 1150, cx + 230, 1240), 45, fill=INK)
            text(d, (cx, 1196), s, B(60), WHITE, "mm")
        vs(d, 880, 48)
        if lt > 0.8:
            d.rounded_rectangle((W // 2 - 380, 1300, W // 2 + 380, 1380), 40, fill=GOLD)
            text(d, (W // 2, 1341), "Comment A or B · Follow @sportssauce", B(46), INK, "mm")

    draw_credits(ImageDraw.Draw(img), sid)
