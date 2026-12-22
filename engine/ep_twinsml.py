"""Statistical Twins: Luka Doncic 2022-23 vs Michael Jordan 1988-89 — the two 32-8-8 seasons.
Split screen Mavs royal blue (left, with faint hardwood chevrons) vs Bulls red (right, faint diagonal hatching),
lightning-zigzag seam, hot-yellow accent, square-cut cards with corner notches, horizontal 'scale' bars, silent."""
import os, json as _json
import ss2
HERE = os.path.dirname(os.path.abspath(__file__))
DAL = (0, 83, 188); DAL_D = (4, 16, 44); DAL_S = (184, 196, 202)
CHI = (206, 17, 65); CHI_D = (18, 4, 8)
YEL = (255, 214, 10); WHITE = (255, 255, 255); INK = (10, 12, 18); SOFT = (214, 220, 230)

from ss2 import *
from PIL import Image, ImageDraw
import ep_fake3 as fk
from cutouts import load_cut, nice_sticker
ss2.TH.clear()
ss2.set_theme(style="dark", dots=(0,0,0), logo=YEL, card=WHITE, neg=CHI, music="beat", bg1=(18, 20, 28), bg2=(6, 6, 10), acc=YEL, white=WHITE, ink=INK, grey=SOFT, bar=YEL,
              handle=WHITE, src=(205, 210, 220), credit_size=18, jersey_alpha=0, music_level=0.35, sfx_level=0.3,
              font_head=f"{HERE}/fonts/BarlowCondensed-Bold.ttf", font_body=f"{HERE}/fonts/BarlowCondensed-SemiBold.ttf")

NAME = "twinsml"
DATE = ""
JERSEY = ""
SOURCE = "Stats: RealGM · StatsCrew · StatMuse · NBA.com · SI"
fk.FOCUS.update({"l_smile": (0.5, 0.45), "mj_97": (0.5, 0.2)})

SCENES = [
    ("hook", "", "32 points. 8 rebounds. 8 assists. Two players did it. Name both."),
    ("stats", "", "Per game, regular season. Player A vs Player B."),
    ("gap", "", "The difference: Player B was far more efficient."),
    ("twist", "", "One reached the conference finals. One missed the play-in."),
    ("count", "", "Lock in your guess..."),
    ("revA", "", "Player A: Luka Doncic, 2022-23 Mavericks."),
    ("revB", "", "Player B: Michael Jordan, 1988-89 Bulls."),
    ("take", "", "The take: same box score, not the same season."),
    ("outro", "", "Whose season was better? Comment A or B and follow Sports Sauce."),
]
DUR = {"hook": 4.6, "stats": 6.8, "gap": 6.4, "twist": 6.6, "count": 3.4, "revA": 4.6, "revB": 4.8,
       "take": 7.8, "outro": 4.4}

ROWS = [("PTS", "32.4", "32.5"), ("REB", "8.6", "8.0"), ("AST", "8.0", "8.0"), ("BLK", "0.5", "0.8")]

CUES = [("hook", "boom", 0.1), ("hook", "tick", 0.9), ("hook", "tick", 1.5), ("hook", "whoosh", 2.4)]
CUES += [("stats", "tick", 0.4 + i * 1.1) for i in range(len(ROWS))]
CUES += [("gap", "tick", 0.7), ("gap", "tick", 1.8), ("gap", "tick", 2.9), ("gap", "whoosh", 4.0)]
CUES += [("twist", "whoosh", 0.4), ("twist", "boom", 1.8), ("twist", "boom", 3.4)]
CUES += [("count", "tick", 0.2), ("count", "tick", 1.2), ("count", "tick", 2.2), ("count", "riser", 1.8)]
CUES += [("revA", "boom", 0.05), ("revB", "boom", 0.05), ("revB", "crowd", 0.3)]
CUES += [("take", "whoosh", 0.1), ("take", "tick", 2.4), ("take", "tick", 2.9), ("take", "tick", 3.4), ("outro", "tick", 0.4)]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"revA": ["l_smile"], "revB": ["l_smile", "mj_97"], "take": ["l_smile", "mj_97"], "outro": ["l_smile", "mj_97"]}
def credit_line(sid): return ""


def B(size): return A(size)


def fit(d, s, size, maxw):
    while size > 20 and tw(d, s, B(size)) > maxw: size -= 2
    return B(size)


def seam_x(y):
    # zig-zag seam around the centre line
    p = (y % 240) / 240
    off = (p * 2 if p < 0.5 else (1 - p) * 2) * 36 - 18
    return int(W // 2 + off)


def split_bg(img, lt):
    if not hasattr(split_bg, "cache"):
        im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
        for y in range(H):
            k = y / H
            l = tuple(int(DAL[i] * (1 - k) ** 1.3 + DAL_D[i] * (1 - (1 - k) ** 1.3)) for i in range(3))
            r = tuple(int(CHI[i] * (1 - k) ** 1.5 + CHI_D[i] * (1 - (1 - k) ** 1.5)) for i in range(3))
            sx = seam_x(y)
            d.line((0, y, sx, y), fill=l); d.line((sx, y, W, y), fill=r)
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
        # Mavs side: faint chevrons; Bulls side: faint diagonal hatching
        for y in range(-100, H, 110):
            od.line((0, y + 60, 130, y, 260, y + 60, 390, y, 520, y + 60), fill=DAL_S + (20,), width=6)
        for x in range(W // 2 - 400, W + 400, 46):
            od.line((x, 0, x - 400, H // 4), fill=(0, 0, 0, 26), width=3)
            od.line((x, H // 4, x - 400, H // 2), fill=(0, 0, 0, 20), width=3)
            od.line((x, H // 2, x - 400, 3 * H // 4), fill=(0, 0, 0, 16), width=3)
            od.line((x, 3 * H // 4, x - 400, H), fill=(0, 0, 0, 12), width=3)
        im = Image.alpha_composite(im.convert("RGBA"), ov)
        # re-paint so the hatching stays on the Bulls half only
        base = Image.new("RGB", (W, H)); bd = ImageDraw.Draw(base)
        for y in range(H):
            k = y / H
            l = tuple(int(DAL[i] * (1 - k) ** 1.3 + DAL_D[i] * (1 - (1 - k) ** 1.3)) for i in range(3))
            bd.line((0, y, seam_x(y), y), fill=l)
        mask = Image.new("L", (W, H), 0); md = ImageDraw.Draw(mask)
        for y in range(H): md.line((0, y, seam_x(y), y), fill=255)
        chev = Image.new("RGBA", (W, H), (0, 0, 0, 0)); cd = ImageDraw.Draw(chev)
        for y in range(-100, H, 110):
            for x0 in range(-130, W // 2 + 130, 260):
                cd.line((x0, y + 60, x0 + 130, y, x0 + 260, y + 60), fill=DAL_S + (22,), width=6)
        base = Image.alpha_composite(base.convert("RGBA"), chev)
        im.paste(base, (0, 0), mask)
        im = im.convert("RGB"); d = ImageDraw.Draw(im)
        pts = [(seam_x(y), y) for y in range(0, H + 1, 4)]
        d.line(pts, fill=YEL, width=7)
        split_bg.cache = im
    img.paste(split_bg.cache)


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def dim(img, a=110):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    od.rectangle((0, 0, W, H), fill=(6, 8, 12, a)); img.paste(ov, (0, 0), ov)


def notch_card(d, box, fill, outline=None, width=0, n=28):
    x0, y0, x1, y1 = box
    pts = [(x0 + n, y0), (x1, y0), (x1, y1 - n), (x1 - n, y1), (x0, y1), (x0, y0 + n)]
    d.polygon(pts, fill=fill)
    if outline: d.line(pts + [pts[0]], fill=outline, width=width)


def headers(d, y=230):
    for cx, lab, col in ((W // 4, "PLAYER A", DAL), (3 * W // 4, "PLAYER B", CHI)):
        notch_card(d, (cx - 190, y - 48, cx + 190, y + 48), INK, col, 6, 22)
        text(d, (cx, y), lab, B(72), WHITE, "mm")


def mystery(d, cx, cy, lt, st, col):
    if lt < st: return
    k = max(0.2, min(1.15, back((lt - st) / 0.35))); r = int(150 * k)
    notch_card(d, (cx - r, cy - r, cx + r, cy + r), INK, col, 10, int(r * 0.25))
    text(d, (cx, cy + 4), "?", B(int(r * 1.4)), YEL, "mm")


def draw_credits(d, sid):
    names = []
    for s in SCENE_PHOTOS.get(sid, []):
        if PHOTO_CREDITS[s] not in names: names.append(PHOTO_CREDITS[s])
    if names:
        text(d, (W // 2, 1700), "Photos: " + " · ".join(names) + ", via Wikimedia Commons", M(25, 600), SOFT, "mm",
             stroke=2, sfill=INK)


def sticker(img, slot, cx, ybot, h, shadow, lt, st):
    if lt < st: return
    c = load_cut(f"{HERE}/photos_{NAME}/_{slot}_cut.png", h)
    rise = int((1 - min(1.0, back((lt - st) / 0.4))) * 500)
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    nice_sticker(layer, c, cx - c.width // 2, ybot - c.height + rise, shadow)
    img.paste(layer, (0, 0), layer)


def namecard(d, cx, y, first, last, sub, col):
    notch_card(d, (cx - 250, y, cx + 250, y + 200), WHITE, None, 0, 26)
    d.rectangle((cx - 250, y + 182, cx + 224, y + 200), fill=col)
    text(d, (cx, y + 40), first, B(52), INK, "mm")
    text(d, (cx, y + 100), last, fit(d, last, 92, 470), col, "mm")
    text(d, (cx, y + 152), sub, B(36), INK, "mm")


def hbar(d, x0, y, wmax, val, mx, k, col, label):
    w = int(wmax * val / mx * k)
    d.rectangle((x0, y, x0 + wmax, y + 70), fill=(30, 34, 44))
    d.rectangle((x0, y, x0 + max(w, 6), y + 70), fill=col)
    text(d, (x0 + 18, y + 35), label, B(44), WHITE, "lm")
    text(d, (x0 + wmax + 20, y + 35), f"{val * k:.1f}%", B(60), WHITE, "lm")


def draw(v, img, d, sid, lt, dur, a, dy):
    split_bg(img, lt); d = ImageDraw.Draw(img)
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        # three numbers slam in one by one
        for i, (num, lab) in enumerate((("32", "POINTS"), ("8", "REBOUNDS"), ("8", "ASSISTS"))):
            st = 0.1 + i * 0.6
            if lt < st: continue
            k = min(1.15, 0.4 + 0.6 * back((lt - st) / 0.3))
            y = 300 + i * 250
            notch_card(d, (120, y - 105, W - 120, y + 105), INK, YEL, 6, 34)
            text(d, (330, y), num, B(int(210 * k)), YEL, "mm")
            text(d, (540, y), lab, fit(d, lab, int(100 * min(1, k)), W - 180 - 540), WHITE, "lm")
        if lt > 2.2:
            pill(d, W // 2, 1040, "A game. For a whole season.", 46, fg=INK, bgc=WHITE, anchor="m")
        if lt > 2.9:
            text(d, (W // 2, 1190), "TWO PLAYERS DID IT.", fit(d, "TWO PLAYERS DID IT.", 120, W - 100), WHITE, "mm", stroke=6, sfill=INK)
            text(d, (W // 2, 1320), "NAME BOTH", B(120), YEL, "mm", stroke=6, sfill=INK)

    elif sid == "stats":
        headers(d)
        y0 = 360; rh = 220
        for i, (lab, va, vb) in enumerate(ROWS):
            st = 0.3 + i * 1.1
            if lt < st: continue
            y = y0 + i * rh
            ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
            od.rectangle((40, y, W - 40, y + rh - 26), fill=(0, 0, 0, 120))
            img.paste(ov, (0, 0), ov); d = ImageDraw.Draw(img)
            punch(d, (W // 4 - 20, y + 74), va, 118, lt, st, WHITE)
            punch(d, (3 * W // 4 + 20, y + 74), vb, 118, lt, st + 0.12, WHITE)
            notch_card(d, (W // 2 - 80, y + 14, W // 2 + 80, y + 62), YEL, None, 0, 12)
            text(d, (W // 2, y + 38), lab, B(40), INK, "mm")
            fa, fb = float(va), float(vb)
            gap = abs(fa - fb)
            chip = "SAME" if gap < 0.05 else f"±{gap:.1f}"
            notch_card(d, (W // 2 - 64, y + 78, W // 2 + 64, y + 124), INK, None, 0, 12)
            text(d, (W // 2, y + 101), chip, B(34), YEL if gap <= 0.15 else WHITE, "mm")
            # small balance-scale dots under each number
            kk = min(1.0, (lt - st) / 0.5)
            for cx, val, col in ((W // 4 - 20, fa, DAL), (3 * W // 4 + 20, fb, CHI)):
                wbar = int(300 * val / max(fa, fb) * kk)
                d.rectangle((cx - 150, y + 150, cx - 150 + max(wbar, 6), y + 168), fill=YEL if col == DAL else WHITE)
        if lt > 4.9:
            pill(d, W // 2, 1300, "Per game · regular season", 40, fg=INK, bgc=WHITE, anchor="m")

    elif sid == "gap":
        dim(img, 160); d = ImageDraw.Draw(img)
        text(d, (W // 2, 240 + dy), "THE DIFFERENCE:", fit(d, "THE DIFFERENCE:", 110, W - 120), WHITE, "mm")
        text(d, (W // 2, 360 + dy), "B WAS MORE EFFICIENT", fit(d, "B WAS MORE EFFICIENT", 120, W - 80), YEL, "mm")
        rows = (("FG%", 49.6, 53.8), ("FT%", 74.2, 85.0))
        for i, (lab, va, vb) in enumerate(rows):
            st = 0.6 + i * 1.1
            if lt < st: continue
            k = min(1.0, (lt - st) / 0.7)
            y = 520 + i * 280
            text(d, (100, y), lab, B(66), SOFT, "lm")
            hbar(d, 100, y + 55, 700, va, 100, k, DAL, "A")
            hbar(d, 100, y + 145, 700, vb, 100, k, CHI, "B")
        if lt > 2.9:
            notch_card(d, (100, 1100, W - 100, 1220), INK, YEL, 5, 24)
            text(d, (W // 2, 1160), "B: 2.9 steals a game · A: 1.4", B(58), WHITE, "mm")
        if lt > 4.0:
            pill(d, W // 2, 1300, "A hit more of his threes: 34.2% to 27.6%", 38, fg=INK, bgc=WHITE, anchor="m")

    elif sid == "twist":
        text(d, (W // 2, 240 + dy), "SAME NUMBERS.", B(130), WHITE, "mm", stroke=6, sfill=INK)
        text(d, (W // 2, 365 + dy), "DIFFERENT SPRING.", fit(d, "DIFFERENT SPRING.", 120, W - 100), YEL, "mm", stroke=6, sfill=INK)
        cards = [(W // 4, "A", DAL, 0.4, "38-44", "Missed the", "play-in"),
                 (3 * W // 4, "B", CHI, 1.8, "47-35", "Reached the", "conf. finals")]
        for cx, lab, col, st, rec, f1, f2 in cards:
            if lt < st: continue
            y0 = 500 + slide(lt, st, 700)
            notch_card(d, (cx - 235, y0, cx + 235, y0 + 640), INK, col, 7, 40)
            d.rectangle((cx - 60, y0 + 30, cx + 60, y0 + 150), fill=col)
            text(d, (cx, y0 + 92), lab, B(90), WHITE, "mm")
            text(d, (cx, y0 + 270), rec, B(130), WHITE, "mm")
            text(d, (cx, y0 + 360), "RECORD", B(40), SOFT, "mm")
            text(d, (cx, y0 + 470), f1, B(54), YEL if lab == "B" else WHITE, "mm")
            text(d, (cx, y0 + 535), f2, B(54), YEL if lab == "B" else WHITE, "mm")
        if lt > 3.4:
            fk.stamp(img, "WHO ARE THEY?", W // 2, 1300, lt, 3.4, YEL, 76, -4, fill=INK)

    elif sid == "count":
        text(d, (W // 2, 330 + dy), "WHO ARE", B(170), WHITE, "mm", stroke=6, sfill=INK)
        text(d, (W // 2, 480 + dy), "A AND B?", B(150), YEL, "mm", stroke=6, sfill=INK)
        n = max(1, 3 - int(lt))
        k = back((lt % 1.0) / 0.3)
        notch_card(d, (W // 2 - 210, 640, W // 2 + 210, 1060), INK, YEL, 12, 60)
        frac = max(0.0, min(1, lt / 3.0))
        d.rectangle((W // 2 - 210, 1100, W // 2 - 210 + int(420 * frac), 1130), fill=WHITE)
        text(d, (W // 2, 850), str(n), B(int(300 * min(1.1, 0.5 + 0.5 * k))), WHITE, "mm")

    elif sid in ("revA", "revB"):
        headers(d, 220)
        fk.polaroid(img, v, "l_smile", W // 4, 620, 400, 500, -4, prog if sid == "revA" else 1.0,
                    back((lt - 0.05) / 0.35) if sid == "revA" else 1.0)
        if sid == "revA":
            fk.stamp(img, "LUKA!", W // 4, 870, lt, 0.4, YEL, 90, -8, fill=INK)
            d = ImageDraw.Draw(img)
            mystery(d, 3 * W // 4, 620, lt, 0.0, CHI)
        else:
            sticker(img, "mj_97", 3 * W // 4 + 20, 1015, 660, (0, 0, 0), lt, 0.0)
            fk.stamp(img, "MJ!", 3 * W // 4, 870, lt, 0.4, YEL, 90, 8, fill=INK)
            d = ImageDraw.Draw(img)
        if sid == "revB" or lt > 0.8:
            namecard(d, W // 4, 1000, "LUKA", "DONČIĆ", "2022-23 · MAVERICKS", DAL)
        if sid == "revB" or lt > 1.6:
            pill(d, W // 4, 1265, "All-NBA 1st Team", 38, fg=INK, bgc=YEL, anchor="m")
        if sid == "revB":
            if lt > 0.8: namecard(d, 3 * W // 4, 1000, "MICHAEL", "JORDAN", "1988-89 · BULLS", CHI)
            if lt > 1.6: pill(d, 3 * W // 4, 1265, "Scoring title", 38, fg=INK, bgc=WHITE, anchor="m")

    elif sid == "take":
        sticker(img, "mj_97", W - 270, 1380, 450, (0, 0, 0), lt, 0.5)
        d = ImageDraw.Draw(img)
        fk.polaroid(img, v, "l_smile", 290, 1180, 300, 340, -5, prog, back((lt - 0.3) / 0.35))
        d = ImageDraw.Draw(img)
        if lt > 0.5:
            pill(d, 290, 1385, "LUKA 2023", 40, fg=WHITE, bgc=DAL, anchor="m")
            pill(d, W - 270, 1385, "MJ 1989", 40, fg=WHITE, bgc=CHI, anchor="m")
        x0 = slide(lt, 0.1, 900)
        notch_card(d, (60 + x0, 180, W - 60 + x0, 960), WHITE, None, 0, 44)
        d.rectangle((104 + x0, 180, W - 60 + x0, 198), fill=YEL)
        notch_card(d, (110 + x0, 230, 430 + x0, 326), INK, None, 0, 20)
        text(d, (270 + x0, 278), "THE TAKE:", B(70), YEL, "mm")
        lines = ["SAME BOX SCORE.", "NOT THE SAME SEASON."]
        for i, s in enumerate(lines):
            text(d, (110 + x0, 405 + i * 95), s, fit(d, lines[1], 116, W - 240), INK, "lm")
        if lt > 1.6:
            text(d, (110 + x0, 615), "Jordan did it cleaner and won more:", M(40, 700), INK, "lm")
        if lt > 2.4:
            tiles = [("53.8", "FG%", "vs 49.6"), ("2.9", "steals", "vs 1.4"), ("81", "games", "vs 66")]
            for j, (big, s1, s2) in enumerate(tiles):
                if lt < 2.4 + j * 0.5: continue
                cx = 240 + j * 300 + x0
                notch_card(d, (cx - 135, 670, cx + 135, 920), CHI if j != 1 else INK, None, 0, 24)
                text(d, (cx, 750), big, fit(d, big, 110, 240), WHITE, "mm")
                text(d, (cx, 835), s1, B(40), WHITE, "mm")
                text(d, (cx, 878), s2, B(36), YEL, "mm")

    elif sid == "outro":
        text(d, (W // 2, 280 + dy), "WHOSE SEASON", fit(d, "WHOSE SEASON", 160, W - 120), WHITE, "mm", stroke=6, sfill=INK)
        text(d, (W // 2, 420 + dy), "WAS BETTER?", B(150), YEL, "mm", stroke=6, sfill=INK)
        fk.polaroid(img, v, "l_smile", W // 4, 800, 360, 440, -4, prog, back((lt - 0.1) / 0.35))
        sticker(img, "mj_97", 3 * W // 4, 1135, 560, (0, 0, 0), lt, 0.2)
        d = ImageDraw.Draw(img)
        pill(d, W // 4, 1110, "A · LUKA 2023", 44, fg=WHITE, bgc=DAL, anchor="m")
        pill(d, 3 * W // 4, 1110, "B · MJ 1989", 44, fg=WHITE, bgc=CHI, anchor="m")
        if lt > 0.8:
            pill(d, W // 2, 1260, "Comment A or B · Follow @sportssauce", 36, fg=INK, bgc=YEL, anchor="m")

    draw_credits(ImageDraw.Draw(img), sid)
