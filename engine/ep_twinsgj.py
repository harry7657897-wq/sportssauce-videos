"""Statistical Twins: Giannis Antetokounmpo 2020-21 (Bucks, champion + Finals MVP) vs Nikola Jokic 2020-21 (Nuggets, MVP).
Split screen Bucks green w/ cream diamond lattice (left) vs Nuggets navy w/ gold concentric arcs (right),
straight seam with a HALF-COURT centre circle, SUNS-ORANGE accent (the team that decided both seasons),
TABBED folder cards, split-flap number hook, tug bars, 'same opponent' bracket, silent."""
import os, json as _json, math
import ss2
HERE = os.path.dirname(os.path.abspath(__file__))
MIL = (0, 71, 27); MIL_D = (4, 22, 10); CREAM = (238, 225, 198)
DEN = (13, 34, 64); DEN_D = (5, 10, 22); GOLD = (255, 198, 39)
ORANGE = (240, 104, 36); PURPLE = (72, 46, 140)
WHITE = (255, 255, 255); INK = (12, 12, 16); SOFT = (220, 222, 226)

from ss2 import *
from PIL import Image, ImageDraw
import ep_fake3 as fk
from cutouts import load_cut, nice_sticker
ss2.TH.clear()
ss2.set_theme(style="dark", dots=(0,0,0), logo=ORANGE, card=WHITE, neg=ORANGE, music="beat", bg1=(14, 20, 24), bg2=(6, 6, 10), acc=ORANGE, white=WHITE, ink=INK, grey=SOFT, bar=ORANGE,
              handle=WHITE, src=(205, 210, 220), credit_size=18, jersey_alpha=0, music_level=0.35, sfx_level=0.3,
              font_head=f"{HERE}/fonts/BarlowCondensed-Bold.ttf", font_body=f"{HERE}/fonts/BarlowCondensed-SemiBold.ttf")

NAME = "twinsgj"
DATE = ""
JERSEY = ""
SOURCE = "Stats: NBA.com · ESPN · StatMuse · RealGM · CBS Sports · Sky Sports · theScore"
fk.FOCUS.update({"giannis_a": (0.45, 0.3), "giannis_b": (0.5, 0.3), "jokic_ft": (0.5, 0.3), "jokic_b": (0.5, 0.45)})

SCENES = [
    ("hook", "", "Same season. 28.1 vs 26.4 points. 11.0 vs 10.8 rebounds."),
    ("stats", "", "2020-21, per game. Player A vs Player B."),
    ("gap", "", "Where they differ: games, assists, blocks."),
    ("twist", "", "Player A won the ring. Player B won MVP. Same team decided both."),
    ("count", "", "Lock in your guess..."),
    ("revA", "", "Player A: Giannis Antetokounmpo, 2020-21 Bucks."),
    ("revB", "", "Player B: Nikola Jokic, 2020-21 Nuggets."),
    ("suns", "", "The Suns: swept Jokic, then lost the Finals to Giannis."),
    ("take", "", "The take: Giannis had the better 2021."),
    ("outro", "", "MVP or ring? Comment below and follow Sports Sauce."),
]
DUR = {"hook": 5.4, "stats": 7.8, "gap": 6.6, "twist": 7.0, "count": 3.4, "revA": 4.6, "revB": 4.8,
       "suns": 7.0, "take": 8.0, "outro": 4.4}

ROWS = [("PTS", "28.1", "26.4"), ("REB", "11.0", "10.8"), ("FG%", "56.9", "56.6"), ("STL", "1.2", "1.3"),
        ("MIN", "33.0", "34.6"), ("AST", "5.9", "8.3")]

CUES = [("hook", "riser", 0.1), ("hook", "tick", 0.9), ("hook", "tick", 1.6), ("hook", "boom", 2.8), ("hook", "whoosh", 3.8)]
CUES += [("stats", "tick", 0.4 + i * 0.85) for i in range(len(ROWS))]
CUES += [("gap", "tick", 0.7), ("gap", "tick", 2.0), ("gap", "tick", 3.3), ("gap", "whoosh", 4.6)]
CUES += [("twist", "whoosh", 0.4), ("twist", "boom", 1.8), ("twist", "boom", 4.2)]
CUES += [("count", "tick", 0.2), ("count", "tick", 1.2), ("count", "tick", 2.2), ("count", "riser", 1.8)]
CUES += [("revA", "boom", 0.05), ("revB", "boom", 0.05), ("revB", "crowd", 0.3)]
CUES += [("suns", "whoosh", 0.1), ("suns", "boom", 1.5), ("suns", "boom", 3.3)]
CUES += [("take", "whoosh", 0.1), ("take", "tick", 2.4), ("take", "tick", 2.9), ("take", "tick", 3.4), ("outro", "tick", 0.4)]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"revA": ["giannis_a"], "revB": ["giannis_a", "jokic_ft"], "suns": ["giannis_b", "jokic_b"],
                "take": ["giannis_b"], "outro": ["giannis_a", "jokic_ft"]}
def credit_line(sid): return ""


def B(size): return A(size)


def fit(d, s, size, maxw):
    while size > 20 and tw(d, s, B(size)) > maxw: size -= 2
    return B(size)


CC_Y = 1520  # half-court circle centre


def split_bg(img, lt):
    if not hasattr(split_bg, "cache"):
        im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
        for y in range(H):
            k = y / H
            l = tuple(int(MIL[i] * (1 - k) ** 1.3 + MIL_D[i] * (1 - (1 - k) ** 1.3)) for i in range(3))
            r = tuple(int(DEN[i] * (1 - k) ** 1.1 + DEN_D[i] * (1 - (1 - k) ** 1.1)) for i in range(3))
            d.line((0, y, W // 2, y), fill=l); d.line((W // 2, y, W, y), fill=r)
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
        # cream diamond lattice (Bucks side)
        for xx in range(-H, W // 2, 70):
            od.line((xx, 0, xx + H, H), fill=CREAM + (16,), width=3)
            od.line((xx + H, 0, xx, H), fill=CREAM + (16,), width=3)
        lmask = Image.new("L", (W, H), 0); ImageDraw.Draw(lmask).rectangle((0, 0, W // 2 - 6, H), fill=255)
        lat = Image.new("RGBA", (W, H), (0, 0, 0, 0)); lat.paste(ov, (0, 0), lmask)
        # gold concentric arcs from the bottom-right corner (Nuggets side)
        ov2 = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od2 = ImageDraw.Draw(ov2)
        for r in range(120, 2400, 70):
            od2.ellipse((W - r, H - r, W + r, H + r), outline=GOLD + (18,), width=3)
        rmask = Image.new("L", (W, H), 0); ImageDraw.Draw(rmask).rectangle((W // 2 + 6, 0, W, H), fill=255)
        arcs = Image.new("RGBA", (W, H), (0, 0, 0, 0)); arcs.paste(ov2, (0, 0), rmask)
        im = Image.alpha_composite(im.convert("RGBA"), lat)
        im = Image.alpha_composite(im, arcs).convert("RGB")
        d = ImageDraw.Draw(im)
        d.rectangle((W // 2 - 7, 0, W // 2 + 7, H), fill=INK)
        d.rectangle((W // 2 - 3, 0, W // 2 + 3, H), fill=ORANGE)
        for r, c, w in ((190, INK, 14), (190, ORANGE, 6), (60, ORANGE, 5)):
            d.ellipse((W // 2 - r, CC_Y - r, W // 2 + r, CC_Y + r), outline=c, width=w)
        split_bg.cache = im
    img.paste(split_bg.cache)


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def dim(img, a=110):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    od.rectangle((0, 0, W, H), fill=(6, 8, 12, a)); img.paste(ov, (0, 0), ov)


def tabcard(d, box, fill, tab=None, tabcol=ORANGE, tabfg=INK, r=22, tabw=200):
    """folder card: rounded body + a tab sticking up on the top-left."""
    x0, y0, x1, y1 = box
    if tab is not None:
        d.rounded_rectangle((x0, y0 - 52, x0 + tabw, y0 + 20), 16, fill=tabcol)
        text(d, (x0 + tabw // 2, y0 - 18), tab, B(40), tabfg, "mm")
    d.rounded_rectangle(box, r, fill=fill)


def headers(d, y=230):
    for cx, lab, col in ((W // 4, "PLAYER A", MIL), (3 * W // 4, "PLAYER B", DEN)):
        d.rounded_rectangle((cx - 200, y - 50, cx + 200, y + 50), 18, fill=col, outline=ORANGE, width=5)
        text(d, (cx, y), lab, B(72), WHITE, "mm")


def mystery(d, cx, cy, lt, st, col):
    if lt < st: return
    k = max(0.2, min(1.15, back((lt - st) / 0.35))); r = int(150 * k)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=INK, outline=col, width=10)
    text(d, (cx, cy + 4), "?", B(int(r * 1.4)), ORANGE, "mm")


def draw_credits(d, sid):
    names = []
    for s in SCENE_PHOTOS.get(sid, []):
        if PHOTO_CREDITS[s] not in names: names.append(PHOTO_CREDITS[s])
    if names:
        text(d, (W // 2, 1700), "Photos: " + " · ".join(names) + ", via Wikimedia Commons", M(25, 600), SOFT, "mm",
             stroke=2, sfill=INK)


def sticker(img, file, cx, ybot, h, lt, st):
    if lt < st: return
    c = load_cut(f"{HERE}/photos_{NAME}/{file}", h)
    rise = int((1 - min(1.0, back((lt - st) / 0.4))) * 500)
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    nice_sticker(layer, c, cx - c.width // 2, ybot - c.height + rise, (0, 0, 0))
    img.paste(layer, (0, 0), layer)


def namecard(d, cx, y, first, last, sub, col):
    tabcard(d, (cx - 250, y, cx + 250, y + 200), WHITE, None)
    d.rectangle((cx - 250 + 26, y + 184, cx + 250 - 26, y + 200), fill=col)
    text(d, (cx, y + 40), first, B(50), INK, "mm")
    text(d, (cx, y + 102), last, fit(d, last, 92, 440), col, "mm")
    text(d, (cx, y + 154), sub, B(34), INK, "mm")


def flap(d, cx, cy, final, lt, st, dur, size, col, w=200, h=230):
    """split-flap tile: random digits flip, then settle."""
    if lt < st: return
    d.rounded_rectangle((cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2), 14, fill=(22, 24, 30))
    if lt - st < dur:
        r = int((lt - st) * 22)
        s = f"{(r * 7 + 3) % 10}{(r * 3 + 1) % 10}.{(r * 9) % 10}"
        text(d, (cx, cy), s, B(size), (150, 156, 166), "mm")
    else:
        text(d, (cx, cy), final, B(size), col, "mm")
    d.line((cx - w // 2, cy, cx + w // 2, cy), fill=INK, width=5)


def draw(v, img, d, sid, lt, dur, a, dy):
    split_bg(img, lt); d = ImageDraw.Draw(img)
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        pill(d, W // 2, 170, "SAME SEASON · 2020-21", 46, fg=INK, bgc=ORANGE, anchor="m")
        for row, (lab, va, vb, st) in enumerate((("PPG", "28.1", "26.4", 0.2), ("RPG", "11.0", "10.8", 0.9))):
            y = 390 + row * 300
            for cx, val, col, s2 in ((W // 4, va, CREAM, st), (3 * W // 4, vb, GOLD, st + 0.15)):
                tw_ = 150; gx = cx - 2 * tw_ // 2 - 10
                for j, ch in enumerate(val.split(".")[0] + "." + val.split(".")[1]):
                    pass
                flap(d, cx, y, val, lt, s2, 0.6, 150, col, w=380, h=220)
            if lt > st:
                text(d, (W // 2, y), lab, B(56), WHITE, "mm", stroke=6, sfill=INK)
        if lt > 2.8:
            text(d, (W // 2, 1000), "ONE WON MVP.", fit(d, "ONE WON MVP.", 130, W - 100), GOLD, "mm", stroke=6, sfill=INK)
        if lt > 3.4:
            text(d, (W // 2, 1130), "ONE WON THE RING.", fit(d, "ONE WON THE RING.", 130, W - 100), CREAM, "mm", stroke=6, sfill=INK)
        if lt > 4.2:
            pill(d, W // 2, 1290, "NAME BOTH", 64, fg=INK, bgc=ORANGE, anchor="m")

    elif sid == "stats":
        headers(d)
        y0 = 330; rh = 162
        for i, (lab, va, vb) in enumerate(ROWS):
            st = 0.3 + i * 0.85
            if lt < st: continue
            y = y0 + i * rh
            ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
            od.rounded_rectangle((40, y, W - 40, y + rh - 20), 22, fill=(0, 0, 0, 135))
            img.paste(ov, (0, 0), ov); d = ImageDraw.Draw(img)
            punch(d, (W // 4 - 20, y + 70), va, 100, lt, st, WHITE)
            punch(d, (3 * W // 4 + 20, y + 70), vb, 100, lt, st + 0.12, WHITE)
            d.rounded_rectangle((W // 2 - 82, y + 10, W // 2 + 82, y + 54), 12, fill=ORANGE)
            text(d, (W // 2, y + 32), lab, B(38), INK, "mm")
            gap = abs(float(va) - float(vb))
            chip = "SAME" if gap < 0.05 else f"±{gap:.1f}"
            d.rounded_rectangle((W // 2 - 62, y + 72, W // 2 + 62, y + 114), 10, fill=INK)
            text(d, (W // 2, y + 93), chip, B(34), ORANGE if gap <= 0.35 else WHITE, "mm")
        if lt > 5.6:
            pill(d, W // 2, 1340, "Per game · 2020-21 regular season", 40, fg=INK, bgc=WHITE, anchor="m")

    elif sid == "gap":
        dim(img, 165); d = ImageDraw.Draw(img)
        text(d, (W // 2, 230 + dy), "WHERE THEY DIFFER", fit(d, "WHERE THEY DIFFER", 110, W - 120), WHITE, "mm")
        bars = [("GAMES PLAYED", 61, 72, 82, 0.6), ("ASSISTS", 5.9, 8.3, 10.0, 1.9), ("BLOCKS", 1.2, 0.7, 1.6, 3.2)]
        for i, (lab, va, vb, mx, st) in enumerate(bars):
            if lt < st: continue
            y = 380 + i * 300
            k = min(1.0, (lt - st) / 0.7)
            text(d, (W // 2, y), lab, B(64), ORANGE, "mm")
            half = W // 2 - 110
            la = int(half * va / mx * k); lb = int(half * vb / mx * k)
            d.rounded_rectangle((W // 2 - 20 - la, y + 50, W // 2 - 20, y + 150), 14, fill=MIL)
            d.rounded_rectangle((W // 2 + 20, y + 50, W // 2 + 20 + lb, y + 150), 14, fill=DEN)
            d.rectangle((W // 2 - 20 - la, y + 50, W // 2 - 20 - la + 8, y + 150), fill=CREAM)
            d.rectangle((W // 2 + 12 + lb, y + 50, W // 2 + 20 + lb, y + 150), fill=GOLD)
            fa = f"{va:.1f}" if isinstance(va, float) else str(va); fb = f"{vb:.1f}" if isinstance(vb, float) else str(vb)
            text(d, (W // 2 - 50, y + 100), "A " + fa, B(62), WHITE, "rm")
            text(d, (W // 2 + 50, y + 100), fb + " B", B(62), WHITE, "lm")
            text(d, (W // 2, y + 100), "|", B(80), ORANGE, "mm")
        if lt > 4.6:
            pill(d, W // 2, 1320, "B never missed a game: 72 of 72", 40, fg=INK, bgc=WHITE, anchor="m")

    elif sid == "twist":
        text(d, (W // 2, 230 + dy), "SAME SEASON.", B(130), WHITE, "mm", stroke=6, sfill=INK)
        text(d, (W // 2, 355 + dy), "OPPOSITE ENDINGS.", fit(d, "OPPOSITE ENDINGS.", 120, W - 100), ORANGE, "mm", stroke=6, sfill=INK)
        cards = [(W // 4, "A", MIL, CREAM, 0.4, [("RING", "NBA champion", CREAM), ("FMVP", "Finals MVP", WHITE), ("4th", "in MVP voting", SOFT)]),
                 (3 * W // 4, "B", DEN, GOLD, 1.8, [("MVP", "regular season", GOLD), ("72/72", "games played", WHITE), ("0-4", "swept in Round 2", ORANGE)])]
        for cx, lab, col, tc, st, items in cards:
            if lt < st: continue
            y0 = 520 + slide(lt, st, 700)
            tabcard(d, (cx - 240, y0, cx + 240, y0 + 680), INK, "PLAYER " + lab, tabcol=tc, tabw=230)
            d.rounded_rectangle((cx - 240, y0, cx + 240, y0 + 680), 22, outline=col, width=7)
            for j, (big, small, c) in enumerate(items):
                yy = y0 + 120 + j * 190
                text(d, (cx, yy), big, fit(d, big, 112, 420), c, "mm")
                text(d, (cx, yy + 70), small, B(40), SOFT, "mm")
        if lt > 4.2:
            d.rounded_rectangle((90, 1250, W - 90, 1370), 24, fill=ORANGE)
            text(d, (W // 2, 1310), "BOTH SEASONS DECIDED BY ONE TEAM", fit(d, "BOTH SEASONS DECIDED BY ONE TEAM", 64, W - 240), INK, "mm")

    elif sid == "count":
        text(d, (W // 2, 330 + dy), "WHO ARE", B(170), WHITE, "mm", stroke=6, sfill=INK)
        text(d, (W // 2, 480 + dy), "A AND B?", B(150), ORANGE, "mm", stroke=6, sfill=INK)
        n = max(1, 3 - int(lt))
        k = back((lt % 1.0) / 0.3)
        # countdown ring that empties around the number
        cx, cy, r = W // 2, 830, 210
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=INK)
        frac = max(0.0, 1 - lt / 3.0)
        d.arc((cx - r, cy - r, cx + r, cy + r), -90, -90 + 360 * frac, fill=ORANGE, width=22)
        text(d, (cx, cy), str(n), B(int(300 * min(1.1, 0.5 + 0.5 * k))), WHITE, "mm")

    elif sid in ("revA", "revB"):
        headers(d, 220)
        fk.polaroid(img, v, "giannis_a", W // 4, 640, 380, 480, -4, prog, 1.0 if sid == "revB" else back((lt - 0.05) / 0.35))
        d = ImageDraw.Draw(img)
        if sid == "revA":
            fk.stamp(img, "GIANNIS!", W // 4, 880, lt, 0.4, ORANGE, 80, -8, fill=INK)
            d = ImageDraw.Draw(img)
            mystery(d, 3 * W // 4, 640, lt, 0.0, DEN)
        else:
            fk.polaroid(img, v, "jokic_ft", 3 * W // 4, 640, 380, 480, 4, prog, back((lt - 0.05) / 0.35))
            fk.stamp(img, "JOKIĆ!", 3 * W // 4, 880, lt, 0.4, ORANGE, 84, 8, fill=INK)
            d = ImageDraw.Draw(img)
        if sid == "revB" or lt > 0.8:
            namecard(d, W // 4, 1020, "GIANNIS", "ANTETOKOUNMPO", "2020-21 · BUCKS", MIL)
        if sid == "revB" or lt > 1.6:
            pill(d, W // 4, 1290, "Champion · Finals MVP", 36, fg=INK, bgc=CREAM, anchor="m")
        if sid == "revB":
            if lt > 0.8: namecard(d, 3 * W // 4, 1020, "NIKOLA", "JOKIĆ", "2020-21 · NUGGETS", DEN)
            if lt > 1.6: pill(d, 3 * W // 4, 1290, "MVP · 72 of 72 games", 36, fg=INK, bgc=GOLD, anchor="m")

    elif sid == "suns":
        dim(img, 130); d = ImageDraw.Draw(img)
        x0 = slide(lt, 0.05, 900)
        d.rounded_rectangle((W // 2 - 330 + x0, 170, W // 2 + 330 + x0, 300), 30, fill=PURPLE)
        text(d, (W // 2 + x0, 235), "THE SAME OPPONENT", fit(d, "THE SAME OPPONENT", 88, 620), ORANGE, "mm")
        if lt > 0.6:
            text(d, (W // 2, 380), "THE PHOENIX SUNS", B(84), WHITE, "mm", stroke=5, sfill=INK)
        # left: Jokic swept (June) ; right: Giannis title (July)
        items = [(1.5, 3 * W // 4, "jokic_b", 4, "ROUND 2", "SUNS 4-0", "swept Jokić's Nuggets", "Jokić ejected in Game 4", DEN, GOLD),
                 (3.3, W // 4, "giannis_b", -4, "THE FINALS", "BUCKS 4-2", "beat the Suns for the title", "Giannis: 50 pts in Game 6", MIL, CREAM)]
        for st, cx, slot, rot, tab, big, s1, s2, col, tc in items:
            if lt < st: continue
            fk.polaroid(img, v, slot, cx, 640, 360, 340, rot, prog, back((lt - st) / 0.35))
            d = ImageDraw.Draw(img)
            y0 = 900
            tabcard(d, (cx - 250, y0, cx + 250, y0 + 380), WHITE, tab, tabcol=tc, tabw=230)
            d.rectangle((cx - 224, y0 + 360, cx + 224, y0 + 380), fill=col)
            text(d, (cx, y0 + 90), big, fit(d, big, 110, 440), col if col != MIL else MIL, "mm")
            text(d, (cx, y0 + 190), s1, fit(d, s1, 40, 460), INK, "mm")
            text(d, (cx, y0 + 270), s2, fit(d, s2, 38, 460), ORANGE if col == DEN else MIL, "mm")
        if lt > 5.0:
            pill(d, W // 2, 1370, "Suns: beat Denver in June, lost to Milwaukee in July", 40, fg=INK, bgc=ORANGE, anchor="m")

    elif sid == "take":
        fk.polaroid(img, v, "giannis_b", 290, 1220, 330, 350, -5, prog, back((lt - 0.3) / 0.35))
        d = ImageDraw.Draw(img)
        x0 = slide(lt, 0.1, 900)
        tabcard(d, (60 + x0, 220, W - 60 + x0, 990), WHITE, "THE TAKE", tabcol=ORANGE, tabw=260)
        lines = ["GIANNIS HAD THE", "BETTER 2021."]
        for i, s in enumerate(lines):
            text(d, (110 + x0, 330 + i * 96), s, fit(d, lines[0], 112, W - 240), INK if i == 0 else MIL, "lm")
        if lt > 1.6:
            text(d, (110 + x0, 540), "Jokić earned the MVP. Giannis earned forever:", M(34, 700), INK, "lm")
        if lt > 2.4:
            tiles = [("50", "points", "in Game 6"), ("4-2", "over the Suns", "in the Finals"), ("1971", "Bucks' last title", "before 2021")]
            for j, (big, s1, s2) in enumerate(tiles):
                if lt < 2.4 + j * 0.5: continue
                cx = 240 + j * 300 + x0
                d.rounded_rectangle((cx - 135, 610, cx + 135, 940), 22, fill=MIL if j != 1 else INK)
                text(d, (cx, 720), big, fit(d, big, 110, 240), CREAM if j != 1 else ORANGE, "mm")
                text(d, (cx, 830), s1, fit(d, s1, 40, 250), WHITE, "mm")
                text(d, (cx, 880), s2, B(36), ORANGE if j != 1 else SOFT, "mm")
        if lt > 3.8:
            d.rounded_rectangle((520, 1100, W - 60, 1360), 24, fill=INK, outline=ORANGE, width=5)
            text(d, (790, 1170), "MVP = 72 games.", B(58), GOLD, "mm")
            text(d, (790, 1250), "RING = forever.", B(58), CREAM, "mm")
            text(d, (790, 1320), "Same opponent, opposite result", B(32), SOFT, "mm")

    elif sid == "outro":
        text(d, (W // 2, 280 + dy), "MVP OR RING?", fit(d, "MVP OR RING?", 160, W - 120), WHITE, "mm", stroke=6, sfill=INK)
        text(d, (W // 2, 420 + dy), "WHO HAD THE BETTER 2021?", fit(d, "WHO HAD THE BETTER 2021?", 100, W - 120), ORANGE, "mm", stroke=6, sfill=INK)
        fk.polaroid(img, v, "giannis_a", W // 4, 800, 360, 440, -4, prog, back((lt - 0.1) / 0.35))
        fk.polaroid(img, v, "jokic_ft", 3 * W // 4, 800, 360, 440, 4, prog, back((lt - 0.25) / 0.35))
        d = ImageDraw.Draw(img)
        pill(d, W // 4, 1110, "A · GIANNIS", 46, fg=CREAM, bgc=MIL, anchor="m")
        pill(d, 3 * W // 4, 1110, "B · JOKIĆ", 46, fg=GOLD, bgc=DEN, anchor="m")
        if lt > 0.8:
            pill(d, W // 2, 1260, "Comment MVP or RING · Follow @sportssauce", 36, fg=INK, bgc=ORANGE, anchor="m")

    draw_credits(ImageDraw.Draw(img), sid)
