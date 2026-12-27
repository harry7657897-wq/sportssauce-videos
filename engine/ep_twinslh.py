"""Statistical Twins: LeBron James 2008-09 (Cavaliers, MVP) vs James Harden 2015-16 (Rockets, not All-NBA).
Split screen Cavs wine w/ gold horizontal pinstripes (left) vs Rockets steel-grey w/ red diagonal hatching (right),
STEPPED (staircase) teal seam, electric TEAL accent, chamfered clipped-corner cards, slot-machine number hook,
tug bars for the difference, award ledger, PLOT TWIST cards, silent."""
import os, json as _json, math
import ss2
HERE = os.path.dirname(os.path.abspath(__file__))
CLE = (111, 38, 61); CLE_D = (28, 8, 16); GOLD = (253, 187, 48)
HOU = (78, 84, 94); HOU_D = (16, 18, 22); RED = (206, 17, 65)
TEAL = (0, 222, 204); WHITE = (255, 255, 255); INK = (10, 12, 16); SOFT = (214, 220, 226)

from ss2 import *
from PIL import Image, ImageDraw
import ep_fake3 as fk
from cutouts import load_cut, nice_sticker
ss2.TH.clear()
ss2.set_theme(style="dark", dots=(0,0,0), logo=TEAL, card=WHITE, neg=TEAL, music="beat", bg1=(18, 20, 28), bg2=(6, 6, 10), acc=TEAL, white=WHITE, ink=INK, grey=SOFT, bar=TEAL,
              handle=WHITE, src=(205, 210, 220), credit_size=18, jersey_alpha=0, music_level=0.35, sfx_level=0.3,
              font_head=f"{HERE}/fonts/BarlowCondensed-Bold.ttf", font_body=f"{HERE}/fonts/BarlowCondensed-SemiBold.ttf")

NAME = "twinslh"
DATE = ""
JERSEY = ""
SOURCE = "Stats: Basketball-Reference · ESPN · NBA.com · StatMuse · StatsCrew · NBC Sports · CBS Sports"
fk.FOCUS.update({"lbj_c": (0.68, 0.35), "harden_hou": (0.72, 0.28)})

SCENES = [
    ("hook", "", "28.4 vs 29.0 points a game. One was MVP. One wasn't even All-NBA."),
    ("stats", "", "Per game, regular season. Player A vs Player B."),
    ("gap", "", "The real difference: efficiency, defense, wins."),
    ("twist", "", "Player A: MVP. Player B: 9th in voting, no All-NBA team."),
    ("count", "", "Lock in your guess..."),
    ("revA", "", "Player A: LeBron James, 2008-09 Cavaliers."),
    ("revB", "", "Player B: James Harden, 2015-16 Rockets."),
    ("plot", "", "Plot twist: today Harden plays in Cleveland."),
    ("take", "", "The take: Harden deserved All-NBA in 2016."),
    ("outro", "", "Snub or fair? Comment below and follow Sports Sauce."),
]
DUR = {"hook": 5.0, "stats": 7.8, "gap": 6.8, "twist": 6.4, "count": 3.4, "revA": 4.6, "revB": 4.8,
       "plot": 6.4, "take": 8.0, "outro": 4.4}

ROWS = [("PTS", "28.4", "29.0"), ("REB", "7.6", "6.1"), ("AST", "7.2", "7.5"), ("STL", "1.7", "1.7"),
        ("MIN", "37.7", "38.1"), ("GAMES", "81", "82")]

CUES = [("hook", "riser", 0.1), ("hook", "boom", 1.2), ("hook", "tick", 2.0), ("hook", "whoosh", 3.0)]
CUES += [("stats", "tick", 0.4 + i * 0.85) for i in range(len(ROWS))]
CUES += [("gap", "tick", 0.7), ("gap", "tick", 2.0), ("gap", "tick", 3.3), ("gap", "whoosh", 4.6)]
CUES += [("twist", "whoosh", 0.4), ("twist", "boom", 1.8), ("twist", "boom", 3.6)]
CUES += [("count", "tick", 0.2), ("count", "tick", 1.2), ("count", "tick", 2.2), ("count", "riser", 1.8)]
CUES += [("revA", "boom", 0.05), ("revB", "boom", 0.05), ("revB", "crowd", 0.3)]
CUES += [("plot", "whoosh", 0.1), ("plot", "boom", 1.4), ("plot", "tick", 3.2)]
CUES += [("take", "whoosh", 0.1), ("take", "tick", 2.4), ("take", "tick", 2.9), ("take", "tick", 3.4), ("outro", "tick", 0.4)]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"revA": ["lbj_c"], "revB": ["lbj_c", "harden_hou"], "plot": ["allstar", "harden_bkn"],
                "take": ["harden_hou", "harden_bkn"], "outro": ["lbj_c", "harden_hou"]}
def credit_line(sid): return ""


def B(size): return A(size)


def fit(d, s, size, maxw):
    while size > 20 and tw(d, s, B(size)) > maxw: size -= 2
    return B(size)


STEP = 160
def seam_x(y):
    # staircase seam: alternates +-28 px every STEP pixels
    return W // 2 + (28 if (y // STEP) % 2 else -28)


def split_bg(img, lt):
    if not hasattr(split_bg, "cache"):
        im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
        for y in range(H):
            k = y / H
            l = tuple(int(CLE[i] * (1 - k) ** 1.3 + CLE_D[i] * (1 - (1 - k) ** 1.3)) for i in range(3))
            r = tuple(int(HOU[i] * (1 - k) ** 1.2 + HOU_D[i] * (1 - (1 - k) ** 1.2)) for i in range(3))
            sx = seam_x(y)
            d.line((0, y, sx, y), fill=l); d.line((sx, y, W, y), fill=r)
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
        for yy in range(24, H, 40):  # gold horizontal pinstripes (Cavs side)
            od.line((0, yy, W // 2 - 40, yy), fill=GOLD + (18,), width=3)
        for xx in range(W // 2 - H, W + H, 44):  # red diagonal hatching (Rockets side)
            od.line((xx, 0, xx + H, H), fill=RED + (20,), width=4)
        mask = Image.new("L", (W, H), 0); md = ImageDraw.Draw(mask)
        for y in range(0, H, STEP):
            md.rectangle((seam_x(y) + 40, y, W, y + STEP), fill=255)
        hatch = Image.new("RGBA", (W, H), (0, 0, 0, 0)); hatch.paste(ov, (0, 0), mask)
        ov2 = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od2 = ImageDraw.Draw(ov2)
        for yy in range(24, H, 40):
            od2.line((0, yy, W // 2 - 60, yy), fill=GOLD + (18,), width=3)
        im = Image.alpha_composite(im.convert("RGBA"), hatch)
        im = Image.alpha_composite(im, ov2).convert("RGB")
        d = ImageDraw.Draw(im)
        pts = []
        for y in range(0, H, STEP):
            x = seam_x(y); pts += [(x, y), (x, y + STEP)]
        d.line(pts, fill=INK, width=16, joint="curve")
        d.line(pts, fill=TEAL, width=7, joint="curve")
        split_bg.cache = im
    img.paste(split_bg.cache)


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def dim(img, a=110):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    od.rectangle((0, 0, W, H), fill=(6, 8, 12, a)); img.paste(ov, (0, 0), ov)


def chamfer(d, box, fill, outline=None, width=0, c=34):
    x0, y0, x1, y1 = box
    pts = [(x0 + c, y0), (x1 - c, y0), (x1, y0 + c), (x1, y1 - c), (x1 - c, y1), (x0 + c, y1), (x0, y1 - c), (x0, y0 + c)]
    d.polygon(pts, fill=fill)
    if outline: d.line(pts + [pts[0]], fill=outline, width=width, joint="curve")


def headers(d, y=230):
    for cx, lab, col in ((W // 4, "PLAYER A", CLE), (3 * W // 4, "PLAYER B", HOU)):
        chamfer(d, (cx - 200, y - 50, cx + 200, y + 50), col, TEAL, 5, 26)
        text(d, (cx, y), lab, B(72), WHITE, "mm")


def mystery(d, cx, cy, lt, st, col):
    if lt < st: return
    k = max(0.2, min(1.15, back((lt - st) / 0.35))); r = int(150 * k)
    chamfer(d, (cx - r, cy - r, cx + r, cy + r), INK, col, 10, int(r * 0.3))
    text(d, (cx, cy + 4), "?", B(int(r * 1.4)), TEAL, "mm")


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
    chamfer(d, (cx - 250, y, cx + 250, y + 200), WHITE, None, 0, 30)
    d.rectangle((cx - 250 + 30, y + 182, cx + 250 - 30, y + 200), fill=col)
    text(d, (cx, y + 40), first, B(52), INK, "mm")
    text(d, (cx, y + 100), last, fit(d, last, 92, 420), col, "mm")
    text(d, (cx, y + 152), sub, B(34), INK, "mm")


def slot_num(d, cx, cy, final, lt, st, dur, size, col):
    """slot-machine style: digits spin then lock."""
    if lt < st: return
    if lt - st < dur:
        r = int((lt - st) * 40)
        s = f"{(r * 7) % 10}{(r * 3) % 10}.{(r * 9) % 10}"
        text(d, (cx, cy), s, B(size), (120, 130, 140), "mm")
    else:
        k = min(1.15, 0.6 + 0.4 * back((lt - st - dur) / 0.25))
        text(d, (cx, cy), final, B(int(size * k)), col, "mm")


def draw(v, img, d, sid, lt, dur, a, dy):
    split_bg(img, lt); d = ImageDraw.Draw(img)
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        for cx, val, col, st in ((W // 4, "28.4", GOLD, 0.0), (3 * W // 4, "29.0", WHITE, 0.25)):
            chamfer(d, (cx - 235, 200, cx + 235, 560), INK, TEAL, 6, 40)
            slot_num(d, cx, 350, val, lt, st, 0.9, 190, col)
            text(d, (cx, 500), "PPG", B(60), SOFT, "mm")
        if lt > 1.2:
            text(d, (W // 2, 380), "≈", B(120), TEAL, "mm", stroke=5, sfill=INK)
        if lt > 2.0:
            pill(d, W // 2, 640, "Two superstars. Near-identical seasons.", 44, fg=INK, bgc=WHITE, anchor="m")
        if lt > 3.0:
            text(d, (W // 2, 790), "ONE WON MVP.", fit(d, "ONE WON MVP.", 130, W - 100), GOLD, "mm", stroke=6, sfill=INK)
        if lt > 3.6:
            text(d, (W // 2, 920), "ONE WASN'T EVEN", fit(d, "ONE WASN'T EVEN", 120, W - 100), WHITE, "mm", stroke=6, sfill=INK)
            text(d, (W // 2, 1040), "ALL-NBA.", B(130), TEAL, "mm", stroke=6, sfill=INK)
        if lt > 4.2:
            pill(d, W // 2, 1200, "NAME BOTH", 64, fg=INK, bgc=TEAL, anchor="m")

    elif sid == "stats":
        headers(d)
        y0 = 330; rh = 162
        for i, (lab, va, vb) in enumerate(ROWS):
            st = 0.3 + i * 0.85
            if lt < st: continue
            y = y0 + i * rh
            ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
            chamfer(od, (40, y, W - 40, y + rh - 20), (0, 0, 0, 130), None, 0, 26)
            img.paste(ov, (0, 0), ov); d = ImageDraw.Draw(img)
            punch(d, (W // 4 - 20, y + 70), va, 100, lt, st, WHITE)
            punch(d, (3 * W // 4 + 20, y + 70), vb, 100, lt, st + 0.12, WHITE)
            chamfer(d, (W // 2 - 82, y + 10, W // 2 + 82, y + 54), TEAL, None, 0, 12)
            text(d, (W // 2, y + 32), lab, B(38), INK, "mm")
            gap = abs(float(va) - float(vb))
            chip = "SAME" if gap < 0.05 else f"±{gap:.1f}" if lab != "GAMES" else f"±{int(gap)}"
            d.rectangle((W // 2 - 60, y + 72, W // 2 + 60, y + 114), fill=INK)
            text(d, (W // 2, y + 93), chip, B(34), TEAL if gap <= 0.65 else WHITE, "mm")
        if lt > 5.6:
            pill(d, W // 2, 1340, "Per game · regular season", 40, fg=INK, bgc=WHITE, anchor="m")

    elif sid == "gap":
        dim(img, 165); d = ImageDraw.Draw(img)
        text(d, (W // 2, 230 + dy), "THE REAL DIFFERENCE", fit(d, "THE REAL DIFFERENCE", 110, W - 120), WHITE, "mm")
        bars = [("FG%", 48.9, 43.9, 60.0, 0.6), ("BLOCKS", 1.1, 0.6, 1.4, 1.9), ("TEAM WINS", 66, 41, 82, 3.2)]
        for i, (lab, va, vb, mx, st) in enumerate(bars):
            if lt < st: continue
            y = 380 + i * 300
            k = min(1.0, (lt - st) / 0.7)
            text(d, (W // 2, y), lab, B(64), TEAL, "mm")
            half = W // 2 - 110
            la = int(half * va / mx * k); lb = int(half * vb / mx * k)
            d.rectangle((W // 2 - 20 - la, y + 50, W // 2 - 20, y + 150), fill=CLE)
            d.rectangle((W // 2 + 20, y + 50, W // 2 + 20 + lb, y + 150), fill=HOU)
            d.rectangle((W // 2 - 20 - la, y + 50, W // 2 - 20 - la + 8, y + 150), fill=GOLD)
            d.rectangle((W // 2 + 12 + lb, y + 50, W // 2 + 20 + lb, y + 150), fill=RED)
            fa = f"{va:.1f}" if isinstance(va, float) else str(va); fb = f"{vb:.1f}" if isinstance(vb, float) else str(vb)
            text(d, (W // 2 - 50, y + 100), "A " + fa, B(62), WHITE, "rm")
            text(d, (W // 2 + 50, y + 100), fb + " B", B(62), WHITE, "lm")
            text(d, (W // 2, y + 100), "|", B(80), TEAL, "mm")
        if lt > 4.6:
            pill(d, W // 2, 1320, "A shot 5 points better · B's team went .500", 38, fg=INK, bgc=WHITE, anchor="m")

    elif sid == "twist":
        text(d, (W // 2, 240 + dy), "SAME NUMBERS.", B(130), WHITE, "mm", stroke=6, sfill=INK)
        text(d, (W // 2, 365 + dy), "DIFFERENT ENDINGS.", fit(d, "DIFFERENT ENDINGS.", 120, W - 100), TEAL, "mm", stroke=6, sfill=INK)
        cards = [(W // 4, "A", CLE, 0.4, [("MVP", "1st in voting", GOLD), ("66-16", "best in NBA", WHITE), ("ALL-NBA", "1st team", WHITE)]),
                 (3 * W // 4, "B", HOU, 1.8, [("9th", "in MVP voting", WHITE), ("41-41", "8th seed", WHITE), ("ALL-NBA", "left off", RED)])]
        for cx, lab, col, st, items in cards:
            if lt < st: continue
            y0 = 480 + slide(lt, st, 700)
            chamfer(d, (cx - 240, y0, cx + 240, y0 + 700), INK, col, 7, 40)
            chamfer(d, (cx - 60, y0 + 24, cx + 60, y0 + 144), col, TEAL, 4, 20)
            text(d, (cx, y0 + 84), lab, B(90), WHITE, "mm")
            for j, (big, small, c) in enumerate(items):
                yy = y0 + 230 + j * 165
                text(d, (cx, yy), big, fit(d, big, 108, 420), c, "mm")
                text(d, (cx, yy + 66), small, B(40), SOFT, "mm")
            if lab == "B" and lt > 3.6:
                fk.stamp(img, "SNUBBED", cx, y0 + 560, lt, 3.6, RED, 64, 8, fill=INK)
                d = ImageDraw.Draw(img)
        if lt > 4.4:
            pill(d, W // 2, 1270, "WHO ARE THEY?", 54, fg=INK, bgc=TEAL, anchor="m")

    elif sid == "count":
        text(d, (W // 2, 330 + dy), "WHO ARE", B(170), WHITE, "mm", stroke=6, sfill=INK)
        text(d, (W // 2, 480 + dy), "A AND B?", B(150), TEAL, "mm", stroke=6, sfill=INK)
        n = max(1, 3 - int(lt))
        k = back((lt % 1.0) / 0.3)
        # three blocks fill as the count goes down
        for j in range(3):
            on = lt >= j * 1.0 + 0.1
            x = W // 2 - 270 + j * 190
            chamfer(d, (x, 1060, x + 160, 1140), TEAL if on else INK, TEAL, 4, 14)
        chamfer(d, (W // 2 - 210, 620, W // 2 + 210, 1010), INK, TEAL, 10, 60)
        text(d, (W // 2, 815), str(n), B(int(300 * min(1.1, 0.5 + 0.5 * k))), WHITE, "mm")

    elif sid in ("revA", "revB"):
        headers(d, 220)
        fk.polaroid(img, v, "lbj_c", W // 4, 620, 380, 470, -4, prog, 1.0 if sid == "revB" else back((lt - 0.05) / 0.35))
        d = ImageDraw.Draw(img)
        if sid == "revA":
            fk.stamp(img, "LEBRON!", W // 4, 860, lt, 0.4, TEAL, 84, -8, fill=INK)
            d = ImageDraw.Draw(img)
            mystery(d, 3 * W // 4, 620, lt, 0.0, HOU)
        else:
            fk.polaroid(img, v, "harden_hou", 3 * W // 4, 620, 380, 470, 4, prog, back((lt - 0.05) / 0.35))
            fk.stamp(img, "HARDEN!", 3 * W // 4, 860, lt, 0.4, TEAL, 84, 8, fill=INK)
            d = ImageDraw.Draw(img)
        if sid == "revB" or lt > 0.8:
            namecard(d, W // 4, 1000, "LEBRON", "JAMES", "2008-09 · CAVALIERS", CLE)
        if sid == "revB" or lt > 1.6:
            pill(d, W // 4, 1265, "1st MVP · 66-16", 36, fg=INK, bgc=GOLD, anchor="m")
        if sid == "revB":
            if lt > 0.8: namecard(d, 3 * W // 4, 1000, "JAMES", "HARDEN", "2015-16 · ROCKETS", HOU)
            if lt > 1.6: pill(d, 3 * W // 4, 1265, "No All-NBA team", 36, fg=WHITE, bgc=RED, anchor="m")

    elif sid == "plot":
        dim(img, 120); d = ImageDraw.Draw(img)
        x0 = slide(lt, 0.05, 900)
        chamfer(d, (W // 2 - 300 + x0, 180, W // 2 + 300 + x0, 300), TEAL, None, 0, 30)
        text(d, (W // 2 + x0, 240), "PLOT TWIST", B(96), INK, "mm")
        if lt > 0.6:
            text(d, (W // 2, 390), "NEXT SEASON (2016-17):", B(60), WHITE, "mm")
            text(d, (W // 2, 470), "BOTH ON ALL-NBA 1ST TEAM", fit(d, "BOTH ON ALL-NBA 1ST TEAM", 84, W - 100), GOLD, "mm")
        if lt > 1.4:
            fk.stamp(img, "TODAY:", W // 2, 590, lt, 1.4, TEAL, 70, -4, fill=INK)
            d = ImageDraw.Draw(img)
        # stickers sit on the cards' bottom edge
        sticker(img, "_allstar_cut.png", W // 4, 1130, 520, lt, 1.6)
        sticker(img, "_harden_bkn_cut2.png", 3 * W // 4 + 20, 1130, 480, lt, 2.0)
        d = ImageDraw.Draw(img)
        if lt > 1.6:
            chamfer(d, (W // 4 - 250, 1130, W // 4 + 250, 1370), WHITE, None, 0, 30)
            text(d, (W // 4, 1190), "LEBRON", B(56), INK, "mm")
            text(d, (W // 4, 1260), "PHILADELPHIA", fit(d, "PHILADELPHIA", 72, 460), (0, 80, 160), "mm")
            text(d, (W // 4, 1330), "76ers", B(36), INK, "mm")
        if lt > 2.0:
            chamfer(d, (3 * W // 4 - 250, 1130, 3 * W // 4 + 250, 1370), WHITE, None, 0, 30)
            text(d, (3 * W // 4, 1190), "HARDEN", B(56), INK, "mm")
            text(d, (3 * W // 4, 1260), "CLEVELAND", fit(d, "CLEVELAND", 72, 460), CLE, "mm")
            text(d, (3 * W // 4, 1330), "Cavaliers", B(36), INK, "mm")
        if lt > 3.2:
            pill(d, W // 2, 1560, "Harden now plays for LeBron's old team", 38, fg=INK, bgc=TEAL, anchor="m")
        if lt > 2.2:
            text(d, (W // 2, 1648), "Photos: All-Star Game / Nets era", M(24, 600), SOFT, "mm", stroke=2, sfill=INK)

    elif sid == "take":
        fk.polaroid(img, v, "harden_hou", 300, 1170, 300, 330, -5, prog, back((lt - 0.3) / 0.35))
        sticker(img, "_harden_bkn_cut.png", W - 250, 1420, 470, lt, 0.5)
        d = ImageDraw.Draw(img)
        if lt > 0.5:
            pill(d, 300, 1380, "HOUSTON 2016", 38, fg=WHITE, bgc=RED, anchor="m")
        x0 = slide(lt, 0.1, 900)
        chamfer(d, (60 + x0, 170, W - 60 + x0, 960), WHITE, TEAL, 6, 48)
        chamfer(d, (110 + x0, 220, 440 + x0, 316), INK, None, 0, 20)
        text(d, (275 + x0, 268), "THE TAKE:", B(70), TEAL, "mm")
        lines = ["HARDEN DESERVED", "ALL-NBA IN 2016."]
        for i, s in enumerate(lines):
            text(d, (110 + x0, 395 + i * 92), s, fit(d, lines[0], 112, W - 240), INK if i == 0 else RED, "lm")
        if lt > 1.6:
            text(d, (110 + x0, 600), "Not MVP-level — but he outscored everyone:", M(36, 700), INK, "lm")
        if lt > 2.4:
            tiles = [("2,376", "total points", "No. 1 in NBA"), ("2,375", "Steph Curry", "No. 2 · by 1"), ("7.5", "assists", "per game")]
            for j, (big, s1, s2) in enumerate(tiles):
                if lt < 2.4 + j * 0.5: continue
                cx = 240 + j * 300 + x0
                chamfer(d, (cx - 135, 660, cx + 135, 920), HOU if j != 1 else INK, None, 0, 24)
                text(d, (cx, 745), big, fit(d, big, 100, 240), WHITE, "mm")
                text(d, (cx, 830), s1, B(40), WHITE, "mm")
                text(d, (cx, 876), s2, B(36), TEAL, "mm")
        if lt > 4.6:
            pill(d, W - 250, 1570, "Photo: Nets era", 30, fg=INK, bgc=WHITE, anchor="m")

    elif sid == "outro":
        text(d, (W // 2, 280 + dy), "SNUB OR FAIR?", fit(d, "SNUB OR FAIR?", 160, W - 120), WHITE, "mm", stroke=6, sfill=INK)
        text(d, (W // 2, 420 + dy), "HARDEN 2016", B(130), TEAL, "mm", stroke=6, sfill=INK)
        fk.polaroid(img, v, "lbj_c", W // 4, 800, 360, 440, -4, prog, back((lt - 0.1) / 0.35))
        fk.polaroid(img, v, "harden_hou", 3 * W // 4, 800, 360, 440, 4, prog, back((lt - 0.25) / 0.35))
        d = ImageDraw.Draw(img)
        pill(d, W // 4, 1110, "A · LEBRON 2009", 44, fg=WHITE, bgc=CLE, anchor="m")
        pill(d, 3 * W // 4, 1110, "B · HARDEN 2016", 44, fg=WHITE, bgc=HOU, anchor="m")
        if lt > 0.8:
            pill(d, W // 2, 1260, "Comment SNUB or FAIR · Follow @sportssauce", 36, fg=INK, bgc=TEAL, anchor="m")

    draw_credits(ImageDraw.Draw(img), sid)
