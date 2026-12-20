"""Statistical Twins: Kevin Durant 2013-14 vs Michael Jordan 1992-93 — two scoring champs, one MVP, one ring.
Split screen Thunder blue->navy vs Bulls red->black, mint accent, rounded cards, tug-of-war stat bars, ring gauges, silent."""
import os, json as _json
import ss2
HERE = os.path.dirname(os.path.abspath(__file__))
OKC = (0, 125, 195); OKC_D = (6, 22, 48); OKC_OR = (239, 59, 36)
CHI = (206, 17, 65); CHI_D = (14, 6, 8)
MINT = (120, 244, 196); WHITE = (255, 255, 255); INK = (12, 14, 20); SOFT = (214, 220, 230)

from ss2 import *
from PIL import Image, ImageDraw
import ep_fake3 as fk
from cutouts import load_cut, nice_sticker
ss2.TH.clear()
ss2.set_theme(style="dark", dots=(0,0,0), logo=MINT, card=WHITE, neg=CHI, music="beat", bg1=(18, 20, 28), bg2=(6, 6, 10), acc=MINT, white=WHITE, ink=INK, grey=SOFT, bar=MINT,
              handle=WHITE, src=(205, 210, 220), credit_size=18, jersey_alpha=0, music_level=0.35, sfx_level=0.3,
              font_head=f"{HERE}/fonts/BarlowCondensed-Bold.ttf", font_body=f"{HERE}/fonts/BarlowCondensed-SemiBold.ttf")

NAME = "twinskm"
DATE = ""
JERSEY = ""
SOURCE = "Stats: Basketball-Reference · RealGM · NBA.com · theScore · StatMuse"
fk.FOCUS.update({"kd": (0.55, 0.4), "mj_97": (0.5, 0.2)})

SCENES = [
    ("hook", "", "Two scoring champs. Almost the same season. Name both."),
    ("stats", "", "Per game, regular season. Player A vs Player B."),
    ("gap", "", "One clear edge: Player A shot better."),
    ("twist", "", "One won MVP. The other won the ring."),
    ("count", "", "Lock in your guess..."),
    ("revA", "", "Player A: Kevin Durant, 2013-14 Thunder."),
    ("revB", "", "Player B: Michael Jordan, 1992-93 Bulls."),
    ("take", "", "The take: Jordan's year was better."),
    ("outro", "", "Whose season was better? Comment A or B and follow Sports Sauce."),
]
DUR = {"hook": 4.4, "stats": 7.6, "gap": 6.0, "twist": 6.6, "count": 3.4, "revA": 4.6, "revB": 4.8,
       "take": 7.6, "outro": 4.4}

ROWS = [("PTS", "32.0", "32.6"), ("REB", "7.4", "6.7"), ("AST", "5.5", "5.5"),
        ("FG%", "50.3", "49.5"), ("GAMES", "81", "78")]

CUES = [("hook", "boom", 0.1), ("hook", "whoosh", 1.4)]
CUES += [("stats", "tick", 0.4 + i * 1.1) for i in range(len(ROWS))]
CUES += [("gap", "tick", 0.7), ("gap", "tick", 1.9), ("gap", "whoosh", 3.4)]
CUES += [("twist", "whoosh", 0.4), ("twist", "boom", 1.8), ("twist", "boom", 3.2)]
CUES += [("count", "tick", 0.2), ("count", "tick", 1.2), ("count", "tick", 2.2), ("count", "riser", 1.8)]
CUES += [("revA", "boom", 0.05), ("revB", "boom", 0.05), ("revB", "crowd", 0.3)]
CUES += [("take", "whoosh", 0.1), ("take", "tick", 2.4), ("take", "tick", 2.9), ("take", "tick", 3.4), ("outro", "tick", 0.4)]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"revA": ["kd"], "revB": ["kd", "mj_97"], "take": ["kd", "mj_97"], "outro": ["kd", "mj_97"]}
def credit_line(sid): return ""


def B(size): return A(size)


def fit(d, s, size, maxw):
    while size > 20 and tw(d, s, B(size)) > maxw: size -= 2
    return B(size)


def split_bg(img, lt):
    if not hasattr(split_bg, "cache"):
        im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
        for y in range(H):
            k = y / H
            l = tuple(int(OKC[i] * (1 - k) ** 1.2 + OKC_D[i] * (1 - (1 - k) ** 1.2)) for i in range(3))
            r = tuple(int(CHI[i] * (1 - k) ** 1.5 + CHI_D[i] * (1 - (1 - k) ** 1.5)) for i in range(3))
            d.line((0, y, W // 2, y), fill=l); d.line((W // 2, y, W, y), fill=r)
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
        # Thunder side: faint sunset stripe; Bulls side: faint horizontal scan lines
        for j in range(4):
            od.rectangle((0, 1500 + j * 34, W // 2, 1512 + j * 34), fill=OKC_OR + (28 - j * 6,))
        for y in range(0, H, 22):
            od.line((W // 2, y, W, y), fill=(0, 0, 0, 22), width=2)
        # big faint "≈" watermark on the seam
        im = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")
        d = ImageDraw.Draw(im)
        d.rectangle((W // 2 - 3, 0, W // 2 + 3, H), fill=MINT)
        split_bg.cache = im
    img.paste(split_bg.cache)


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def dim(img, a=110):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    od.rectangle((0, 0, W, H), fill=(6, 8, 12, a)); img.paste(ov, (0, 0), ov)


def headers(d, y=230):
    for cx, lab, col in ((W // 4, "PLAYER A", OKC), (3 * W // 4, "PLAYER B", CHI)):
        d.rounded_rectangle((cx - 190, y - 48, cx + 190, y + 48), 48, fill=INK, outline=col, width=6)
        text(d, (cx, y), lab, B(72), WHITE, "mm")


def mystery(d, cx, cy, lt, st, col):
    if lt < st: return
    k = max(0.2, min(1.15, back((lt - st) / 0.35))); r = int(150 * k)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=INK, outline=col, width=10)
    text(d, (cx, cy + 4), "?", B(int(r * 1.4)), MINT, "mm")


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
    d.rounded_rectangle((cx - 250, y, cx + 250, y + 200), 26, fill=WHITE)
    d.rounded_rectangle((cx - 250, y + 180, cx + 250, y + 200), 10, fill=col)
    text(d, (cx, y + 40), first, B(52), INK, "mm")
    text(d, (cx, y + 100), last, fit(d, last, 92, 470), col, "mm")
    text(d, (cx, y + 152), sub, B(36), INK, "mm")


def ring(d, cx, cy, r, pct, k, col, label, val):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(40, 44, 56), width=30)
    if k > 0:
        d.arc((cx - r, cy - r, cx + r, cy + r), -90, -90 + 360 * pct / 100 * k, fill=col, width=30)
    text(d, (cx, cy - 10), val, B(int(r * 0.62)), WHITE, "mm")
    text(d, (cx, cy + r * 0.45), label, B(int(r * 0.26)), SOFT, "mm")


def draw(v, img, d, sid, lt, dur, a, dy):
    split_bg(img, lt); d = ImageDraw.Draw(img)
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        k = min(1, 0.6 + 0.4 * back(lt / 0.4))
        text(d, (W // 2, 250 + dy), "TWO SCORING CHAMPS.", fit(d, "TWO SCORING CHAMPS.", int(130 * k), W - 100), WHITE, "mm", stroke=6, sfill=INK)
        text(d, (W // 2, 380 + dy), "ONE SEASON?", fit(d, "ONE SEASON?", int(140 * k), W - 100), MINT, "mm", stroke=6, sfill=INK)
        for cx, tgt, col, st in ((W // 4, 32.0, OKC, 0.5), (3 * W // 4, 32.6, CHI, 0.8)):
            if lt < st: continue
            kk = min(1.0, (lt - st) / 0.9)
            val = tgt * (1 - (1 - kk) ** 3)
            d.rounded_rectangle((cx - 230, 520, cx + 230, 900), 40, fill=INK, outline=col, width=8)
            text(d, (cx, 680), f"{val:.1f}", B(200), WHITE, "mm")
            text(d, (cx, 830), "POINTS A GAME", B(46), SOFT, "mm")
        if lt > 1.4:
            d.ellipse((W // 2 - 60, 650, W // 2 + 60, 770), fill=MINT)
            text(d, (W // 2, 708), "≈", B(100), INK, "mm")
        if lt > 2.0:
            pill(d, W // 2, 1010, "Same 5.5 assists. Both led the NBA in scoring.", 40, fg=INK, bgc=WHITE, anchor="m")
        if lt > 3.0:
            text(d, (W // 2, 1250), "NAME BOTH", B(120), WHITE, "mm", stroke=6, sfill=INK)

    elif sid == "stats":
        headers(d)
        y0 = 340; rh = 190
        for i, (lab, va, vb) in enumerate(ROWS):
            st = 0.3 + i * 1.1
            if lt < st: continue
            y = y0 + i * rh
            ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
            od.rounded_rectangle((40, y, W - 40, y + rh - 20), 30, fill=(0, 0, 0, 120))
            img.paste(ov, (0, 0), ov); d = ImageDraw.Draw(img)
            punch(d, (W // 4 - 20, y + 62), va, 104, lt, st, WHITE)
            punch(d, (3 * W // 4 + 20, y + 62), vb, 104, lt, st + 0.12, WHITE)
            d.rounded_rectangle((W // 2 - 80, y + 14, W // 2 + 80, y + 60), 23, fill=MINT)
            text(d, (W // 2, y + 37), lab, B(38), INK, "mm")
            # tug-of-war bars from the seam outward
            fa, fb = float(va), float(vb); mx = max(fa, fb)
            kk = min(1.0, (lt - st) / 0.5)
            full = W // 2 - 90
            la = int(full * fa / mx * kk); lb = int(full * fb / mx * kk)
            by = y + 124
            d.rounded_rectangle((W // 2 - 6 - max(la, 8), by, W // 2 - 6, by + 22), 11, fill=OKC)
            d.rounded_rectangle((W // 2 + 6, by, W // 2 + 6 + max(lb, 8), by + 22), 11, fill=CHI)
            gap = abs(fa - fb)
            chip = "SAME" if gap < 0.05 else f"±{gap:.1f}" if lab != "GAMES" else f"±{int(gap)}"
            d.rounded_rectangle((W // 2 - 60, y + 70, W // 2 + 60, y + 112), 21, fill=INK)
            text(d, (W // 2, y + 91), chip, B(32), MINT if gap <= 0.15 else WHITE, "mm")
        if lt > 5.9:
            pill(d, W // 2, 1340, "Per game · regular season", 38, fg=INK, bgc=WHITE, anchor="m")

    elif sid == "gap":
        dim(img, 150); d = ImageDraw.Draw(img)
        text(d, (W // 2, 240 + dy), "ONE CLEAR EDGE:", fit(d, "ONE CLEAR EDGE:", 110, W - 120), WHITE, "mm")
        text(d, (W // 2, 360 + dy), "A SHOT BETTER", B(140), MINT, "mm")
        for i, (lab, va, vb) in enumerate((("3P%", 39.1, 35.2), ("FT%", 87.3, 83.7))):
            st = 0.6 + i * 1.2
            if lt < st: continue
            k = min(1.0, (lt - st) / 0.7)
            y = 680 + i * 390
            text(d, (W // 2, y - 170), lab, B(64), SOFT, "mm")
            ring(d, W // 4, y + 30, 140, va, k, OKC, "PLAYER A", f"{va * k:.1f}")
            ring(d, 3 * W // 4, y + 30, 140, vb, k, CHI, "PLAYER B", f"{vb * k:.1f}")
        if lt > 3.4:
            pill(d, W // 2, 1330, "But B averaged 2.8 steals to A's 1.3", 42, fg=INK, bgc=WHITE, anchor="m")

    elif sid == "twist":
        text(d, (W // 2, 240 + dy), "SAME NUMBERS.", B(130), WHITE, "mm", stroke=6, sfill=INK)
        text(d, (W // 2, 365 + dy), "OPPOSITE ENDINGS.", fit(d, "OPPOSITE ENDINGS.", 120, W - 100), MINT, "mm", stroke=6, sfill=INK)
        cards = [(W // 4, "A", OKC, 0.4, [("MVP", True), ("RING", False)], "Lost in the West Finals"),
                 (3 * W // 4, "B", CHI, 1.8, [("MVP", False), ("RING", True)], "3rd in MVP voting")]
        for cx, lab, col, st, items, foot in cards:
            if lt < st: continue
            y0 = 500 + slide(lt, st, 700)
            d.rounded_rectangle((cx - 235, y0, cx + 235, y0 + 640), 36, fill=INK, outline=col, width=7)
            d.ellipse((cx - 60, y0 + 30, cx + 60, y0 + 150), fill=col)
            text(d, (cx, y0 + 92), lab, B(90), WHITE, "mm")
            for j, (nm, ok) in enumerate(items):
                yy = y0 + 200 + j * 150
                d.rounded_rectangle((cx - 190, yy, cx + 190, yy + 120), 24, fill=(28, 32, 42))
                text(d, (cx - 160, yy + 60), nm, B(76), WHITE, "lm")
                bx = cx + 120
                if ok:
                    d.ellipse((bx - 44, yy + 16, bx + 44, yy + 104), fill=MINT)
                    d.line((bx - 22, yy + 62, bx - 4, yy + 80, bx + 24, yy + 40), fill=INK, width=12)
                else:
                    d.ellipse((bx - 44, yy + 16, bx + 44, yy + 104), fill=(90, 30, 36))
                    d.line((bx - 20, yy + 40, bx + 20, yy + 80), fill=WHITE, width=11)
                    d.line((bx - 20, yy + 80, bx + 20, yy + 40), fill=WHITE, width=11)
            text(d, (cx, y0 + 560), foot, fit(d, foot, 46, 430), SOFT, "mm")
        if lt > 3.4:
            fk.stamp(img, "WHO ARE THEY?", W // 2, 1300, lt, 3.4, MINT, 76, -4, fill=INK)

    elif sid == "count":
        text(d, (W // 2, 330 + dy), "WHO ARE", B(170), WHITE, "mm", stroke=6, sfill=INK)
        text(d, (W // 2, 480 + dy), "A AND B?", B(150), MINT, "mm", stroke=6, sfill=INK)
        n = max(1, 3 - int(lt))
        k = back((lt % 1.0) / 0.3)
        d.ellipse((W // 2 - 210, 640, W // 2 + 210, 1060), fill=INK, outline=MINT, width=12)
        d.arc((W // 2 - 240, 610, W // 2 + 240, 1090), -90, -90 + 360 * min(1, lt / 3.0), fill=WHITE, width=14)
        text(d, (W // 2, 850), str(n), B(int(300 * min(1.1, 0.5 + 0.5 * k))), WHITE, "mm")

    elif sid in ("revA", "revB"):
        headers(d, 220)
        fk.polaroid(img, v, "kd", W // 4, 620, 400, 500, -4, prog if sid == "revA" else 1.0,
                    back((lt - 0.05) / 0.35) if sid == "revA" else 1.0)
        if sid == "revA":
            fk.stamp(img, "KD!", W // 4, 870, lt, 0.4, MINT, 90, -8, fill=INK)
            d = ImageDraw.Draw(img)
            mystery(d, 3 * W // 4, 620, lt, 0.0, CHI)
        else:
            sticker(img, "mj_97", 3 * W // 4 + 20, 1015, 660, (0, 0, 0), lt, 0.0)
            fk.stamp(img, "MJ!", 3 * W // 4, 870, lt, 0.4, MINT, 90, 8, fill=INK)
            d = ImageDraw.Draw(img)
        if sid == "revB" or lt > 0.8:
            namecard(d, W // 4, 1000, "KEVIN", "DURANT", "2013-14 · THUNDER", OKC)
        if sid == "revB" or lt > 1.6:
            pill(d, W // 4, 1265, "MVP · no ring", 38, fg=INK, bgc=MINT, anchor="m")
        if sid == "revB":
            if lt > 0.8: namecard(d, 3 * W // 4, 1000, "MICHAEL", "JORDAN", "1992-93 · BULLS", CHI)
            if lt > 1.6: pill(d, 3 * W // 4, 1265, "Ring + Finals MVP", 38, fg=INK, bgc=WHITE, anchor="m")

    elif sid == "take":
        sticker(img, "mj_97", W - 270, 1360, 470, (0, 0, 0), lt, 0.5)
        d = ImageDraw.Draw(img)
        fk.polaroid(img, v, "kd", 290, 1140, 300, 340, -5, prog, back((lt - 0.3) / 0.35))
        d = ImageDraw.Draw(img)
        if lt > 0.5:
            pill(d, 290, 1345, "KD 2014", 40, fg=WHITE, bgc=OKC, anchor="m")
            pill(d, W - 270, 1345, "MJ 1993", 40, fg=WHITE, bgc=CHI, anchor="m")
        x0 = slide(lt, 0.1, 900)
        d.rounded_rectangle((60 + x0, 180, W - 60 + x0, 960), 40, fill=WHITE)
        d.rounded_rectangle((60 + x0, 180, W - 60 + x0, 200), 10, fill=CHI)
        d.rounded_rectangle((110 + x0, 230, 430 + x0, 326), 48, fill=INK)
        text(d, (270 + x0, 278), "THE TAKE:", B(70), MINT, "mm")
        lines = ["JORDAN'S YEAR", "WAS BETTER."]
        for i, s in enumerate(lines):
            text(d, (110 + x0, 405 + i * 95), s, fit(d, lines[0], 116, W - 240), INK, "lm")
        if lt > 1.6:
            text(d, (110 + x0, 615), "KD shot better. MJ owned June:", M(40, 700), INK, "lm")
        if lt > 2.4:
            tiles = [("41.0", "Finals PPG", "record"), ("3", "titles in", "a row"), ("2.8", "steals a", "game")]
            for j, (big, s1, s2) in enumerate(tiles):
                if lt < 2.4 + j * 0.5: continue
                cx = 240 + j * 300 + x0
                d.rounded_rectangle((cx - 135, 670, cx + 135, 920), 28, fill=CHI if j != 1 else INK)
                text(d, (cx, 750), big, fit(d, big, 110, 240), WHITE, "mm")
                text(d, (cx, 835), s1, B(38), WHITE, "mm")
                text(d, (cx, 878), s2, B(38), WHITE, "mm")

    elif sid == "outro":
        text(d, (W // 2, 280 + dy), "WHOSE SEASON", fit(d, "WHOSE SEASON", 160, W - 120), WHITE, "mm", stroke=6, sfill=INK)
        text(d, (W // 2, 420 + dy), "WAS BETTER?", B(150), MINT, "mm", stroke=6, sfill=INK)
        fk.polaroid(img, v, "kd", W // 4, 800, 360, 440, -4, prog, back((lt - 0.1) / 0.35))
        sticker(img, "mj_97", 3 * W // 4, 1135, 560, (0, 0, 0), lt, 0.2)
        d = ImageDraw.Draw(img)
        pill(d, W // 4, 1110, "A · KD 2014", 44, fg=WHITE, bgc=OKC, anchor="m")
        pill(d, 3 * W // 4, 1110, "B · MJ 1993", 44, fg=WHITE, bgc=CHI, anchor="m")
        if lt > 0.8:
            pill(d, W // 2, 1260, "Comment A or B · Follow @sportssauce", 36, fg=INK, bgc=MINT, anchor="m")

    draw_credits(ImageDraw.Draw(img), sid)
