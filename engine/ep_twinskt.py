"""Statistical Twins: Kevin Durant 2016-17 vs Jayson Tatum 2023-24 — two title seasons.
Split screen Warriors gold->navy vs Celtics green->black, silver 'trophy' accent, Barlow Condensed, silent."""
import os, json as _json
import ss2
HERE = os.path.dirname(os.path.abspath(__file__))
GS_GOLD = (253, 185, 39); GS_NAVY = (14, 22, 48)
CEL = (0, 122, 51); CEL_D = (2, 20, 12)
SILVER = (226, 232, 240); WHITE = (255, 255, 255); INK = (12, 14, 20); SOFT = (214, 220, 230)
GS_BLUE = (29, 66, 138)

from ss2 import *
from PIL import Image, ImageDraw
import ep_fake3 as fk
from cutouts import load_cut, nice_sticker
ss2.TH.clear()
ss2.set_theme(style="dark", dots=(0,0,0), logo=SILVER, card=WHITE, neg=CEL, music="beat", bg1=(18, 20, 28), bg2=(6, 6, 10), acc=SILVER, white=WHITE, ink=INK, grey=SOFT, bar=SILVER,
              handle=WHITE, src=(205, 210, 220), credit_size=18, jersey_alpha=0, music_level=0.35, sfx_level=0.3,
              font_head=f"{HERE}/fonts/BarlowCondensed-Bold.ttf", font_body=f"{HERE}/fonts/BarlowCondensed-SemiBold.ttf")

NAME = "twinskt"
DATE = ""
JERSEY = ""
SOURCE = "Stats: ESPN · RealGM · StatMuse · NBA.com · CBS Sports"
fk.FOCUS.update({"kd": (0.45, 0.35), "tatum_a": (0.5, 0.22)})

SCENES = [
    ("hook", "", "Two champions. Almost the same stat line. Name both."),
    ("stats", "", "Per game, regular season. Player A vs Player B."),
    ("twist", "", "Both won the title that June. Only one won Finals MVP."),
    ("count", "", "Lock in your guess..."),
    ("revA", "", "Player A: Kevin Durant, 2016-17 Warriors."),
    ("revB", "", "Player B: Jayson Tatum, 2023-24 Celtics."),
    ("gap", "", "The one big gap: efficiency."),
    ("take", "", "The take: KD's title season was better."),
    ("outro", "", "Whose title season was better? Comment A or B and follow Sports Sauce."),
]
DUR = {"hook": 4.2, "stats": 8.4, "twist": 6.4, "count": 3.4, "revA": 4.6, "revB": 4.6,
       "gap": 6.4, "take": 7.2, "outro": 4.4}

ROWS = [("PTS", "25.1", "26.9"), ("REB", "8.3", "8.1"), ("AST", "4.8", "4.9"),
        ("STL", "1.1", "1.0"), ("3P%", "37.5", "37.6"), ("MIN", "33.4", "35.7")]

CUES = [("hook", "boom", 0.1), ("hook", "whoosh", 1.2)]
CUES += [("stats", "tick", 0.4 + i * 0.95) for i in range(len(ROWS))]
CUES += [("twist", "whoosh", 0.4), ("twist", "boom", 2.2)]
CUES += [("count", "tick", 0.2), ("count", "tick", 1.2), ("count", "tick", 2.2), ("count", "riser", 1.8)]
CUES += [("revA", "boom", 0.05), ("revB", "boom", 0.05), ("revB", "crowd", 0.3)]
CUES += [("gap", "tick", 0.8 + i * 0.8) for i in range(3)] + [("take", "whoosh", 0.1), ("outro", "tick", 0.4)]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"revA": ["kd"], "revB": ["kd", "tatum_a"], "gap": [], "take": ["kd", "tatum_a"], "outro": ["kd", "tatum_a"]}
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
            kk = min(1, k * 1.5)
            l = tuple(int(GS_GOLD[i] * (1 - kk) ** 1.3 + GS_NAVY[i] * (1 - (1 - kk) ** 1.3)) for i in range(3))
            r = tuple(int(CEL[i] * (1 - k) ** 1.4 + CEL_D[i] * (1 - (1 - k) ** 1.4)) for i in range(3))
            d.line((0, y, W // 2, y), fill=l); d.line((W // 2, y, W, y), fill=r)
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
        for x in range(-H, W, 70):  # faint diagonal pinstripes
            od.line((x, 0, x + H, H), fill=(255, 255, 255, 6), width=3)
        # faint trophy outline watermark low on the seam
        cx, ty = W // 2, 1420
        od.ellipse((cx - 150, ty, cx + 150, ty + 260), outline=(255, 255, 255, 18), width=8)
        od.rectangle((cx - 22, ty + 250, cx + 22, ty + 360), outline=(255, 255, 255, 18), width=8)
        od.rectangle((cx - 110, ty + 360, cx + 110, ty + 410), outline=(255, 255, 255, 18), width=8)
        im = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")
        d = ImageDraw.Draw(im); d.rectangle((W // 2 - 4, 0, W // 2 + 4, H), fill=SILVER)
        split_bg.cache = im
    img.paste(split_bg.cache)


def eq(d, y, r=56, sym="≈"):
    d.rectangle((W // 2 - r, y - r, W // 2 + r, y + r), fill=INK, outline=SILVER, width=6)
    text(d, (W // 2, y + 2), sym, B(int(r * 1.3)), SILVER, "mm")


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def headers(d, y=240):
    for cx, lab, fg, bg in ((W // 4, "PLAYER A", INK, GS_GOLD), (3 * W // 4, "PLAYER B", WHITE, CEL)):
        d.rectangle((cx - 200, y - 50, cx + 200, y + 50), fill=INK)
        d.rectangle((cx - 200, y + 40, cx + 200, y + 50), fill=bg)
        text(d, (cx, y), lab, B(76), WHITE, "mm")


def qcard(d, cx, y0, lt, st):
    if lt < st: return
    k = back((lt - st) / 0.35); w = int(360 * (0.7 + 0.3 * min(1.2, k))); h = int(w * 1.25)
    d.rectangle((cx - w // 2, y0, cx + w // 2, y0 + h), fill=INK, outline=SILVER, width=8)
    text(d, (cx, y0 + h // 2), "?", B(int(w * 0.75)), SILVER, "mm")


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
    d.rectangle((cx - 250, y, cx + 250, y + 200), fill=WHITE)
    d.rectangle((cx - 250, y, cx - 236, y + 200), fill=col)
    text(d, (cx, y + 40), first, B(52), INK, "mm")
    text(d, (cx, y + 102), last, fit(d, last, 92, 470), col, "mm")
    text(d, (cx, y + 160), sub, B(38), INK, "mm")


def draw(v, img, d, sid, lt, dur, a, dy):
    split_bg(img, lt); d = ImageDraw.Draw(img)
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        k = min(1, 0.6 + 0.4 * back(lt / 0.4))
        text(d, (W // 2, 290 + dy), "TWO CHAMPIONS.", fit(d, "TWO CHAMPIONS.", int(150 * k), W - 100), WHITE, "mm", stroke=6, sfill=INK)
        text(d, (W // 2, 430 + dy), "ONE STAT LINE.", fit(d, "ONE STAT LINE.", int(140 * k), W - 100), SILVER, "mm", stroke=6, sfill=INK)
        qcard(d, W // 4, 600, lt, 0.5); qcard(d, 3 * W // 4, 600, lt, 0.75)
        if lt > 0.75: eq(d, 825)
        if lt > 1.6:
            for i, s in enumerate(["8.3 REB ≈ 8.1 REB", "4.8 AST ≈ 4.9 AST", "37.5 3P% ≈ 37.6 3P%"]):
                if lt > 1.6 + i * 0.35:
                    pill(d, W // 2, 1070 + i * 78, s, 42, fg=INK, bgc=SILVER if i != 2 else GS_GOLD, anchor="m")
        if lt > 2.9:
            text(d, (W // 2, 1350), "NAME BOTH", B(100), WHITE, "mm", stroke=5, sfill=INK)

    elif sid == "stats":
        headers(d)
        y0 = 340; rh = 152
        for i, (lab, va, vb) in enumerate(ROWS):
            st = 0.3 + i * 0.95
            if lt < st: continue
            y = y0 + i * rh
            ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
            od.rectangle((40, y, W - 40, y + rh - 14), fill=(0, 0, 0, 95))
            img.paste(ov, (0, 0), ov); d = ImageDraw.Draw(img)
            punch(d, (W // 4, y + 68), va, 118, lt, st, WHITE)
            punch(d, (3 * W // 4, y + 68), vb, 118, lt, st + 0.12, WHITE)
            d.rectangle((W // 2 - 66, y + 10, W // 2 + 66, y + 54), fill=SILVER)
            text(d, (W // 2, y + 32), lab, B(38), INK, "mm")
            gap = abs(float(va) - float(vb))
            chip = "SAME" if gap < 0.05 else f"±{gap:.1f}"
            d.rectangle((W // 2 - 56, y + 74, W // 2 + 56, y + 116), fill=INK)
            text(d, (W // 2, y + 95), chip, B(32), GS_GOLD if gap <= 0.15 else WHITE, "mm")
        if lt > 6.4:
            pill(d, W // 2, 1300, "Per game · regular season", 38, fg=INK, bgc=WHITE, anchor="m")

    elif sid == "twist":
        text(d, (W // 2, 250 + dy), "BOTH WON", B(130), WHITE, "mm", stroke=6, sfill=INK)
        text(d, (W // 2, 375 + dy), "THE TITLE.", B(130), SILVER, "mm", stroke=6, sfill=INK)
        cards = [(W // 4, "A", ["FINALS", "MVP"], "Champion", "+ Finals MVP", GS_GOLD, 0.4),
                 (3 * W // 4, "B", ["NO FINALS", "MVP"], "Champion, but his", "teammate won it", WHITE, 1.6)]
        for cx, lab, big, s1, s2, col, st in cards:
            if lt < st: continue
            y0 = 500 + slide(lt, st, 700)
            d.rectangle((cx - 230, y0, cx + 230, y0 + 620), fill=INK, outline=col, width=6)
            d.rectangle((cx - 60, y0 + 40, cx + 60, y0 + 160), fill=col)
            text(d, (cx, y0 + 100), lab, B(90), INK, "mm")
            for j, s in enumerate(big):
                text(d, (cx, y0 + 250 + j * 105), s, fit(d, s, 100, 420), col, "mm")
            text(d, (cx, y0 + 490), s1, fit(d, s1, 52, 420), WHITE, "mm")
            text(d, (cx, y0 + 555), s2, fit(d, s2, 46, 420), SOFT, "mm")
        if lt > 2.4:
            fk.stamp(img, "WHO ARE THEY?", W // 2, 1280, lt, 2.4, SILVER, 76, -4, fill=INK)

    elif sid == "count":
        text(d, (W // 2, 330 + dy), "WHO ARE", B(170), WHITE, "mm", stroke=6, sfill=INK)
        text(d, (W // 2, 480 + dy), "A AND B?", B(150), SILVER, "mm", stroke=6, sfill=INK)
        n = max(1, 3 - int(lt))
        k = back((lt % 1.0) / 0.3)
        d.rectangle((W // 2 - 200, 650, W // 2 + 200, 1050), fill=INK, outline=SILVER, width=12)
        text(d, (W // 2, 850), str(n), B(int(320 * min(1.1, 0.5 + 0.5 * k))), GS_GOLD, "mm")
        bw = int((W - 200) * min(1, lt / 3.0))
        d.rectangle((100, 1140, W - 100, 1180), fill=(0, 0, 0))
        if bw > 20: d.rectangle((100, 1140, 100 + bw, 1180), fill=SILVER)

    elif sid in ("revA", "revB"):
        headers(d, 220)
        fk.polaroid(img, v, "kd", W // 4, 620, 400, 500, -4, prog if sid == "revA" else 1.0,
                    back((lt - 0.05) / 0.35) if sid == "revA" else 1.0)
        if sid == "revA":
            fk.stamp(img, "KD!", W // 4, 870, lt, 0.4, GS_GOLD, 90, -8, fill=INK)
            d = ImageDraw.Draw(img)
            qcard(d, 3 * W // 4, 400, lt, 0.0)
        else:
            fk.polaroid(img, v, "tatum_a", 3 * W // 4, 620, 400, 500, 4, prog, back((lt - 0.05) / 0.35))
            fk.stamp(img, "TATUM!", 3 * W // 4, 870, lt, 0.4, SILVER, 80, 8, fill=INK)
            d = ImageDraw.Draw(img)
        if sid == "revB" or lt > 0.8:
            namecard(d, W // 4, 990, "KEVIN", "DURANT", "2016-17 · WARRIORS", GS_BLUE)
        if sid == "revB" or lt > 1.6:
            pill(d, W // 4, 1250, "2017 champ + FMVP", 38, fg=INK, bgc=GS_GOLD, anchor="m")
        if sid == "revB":
            if lt > 0.8: namecard(d, 3 * W // 4, 990, "JAYSON", "TATUM", "2023-24 · CELTICS", CEL)
            if lt > 1.6: pill(d, 3 * W // 4, 1250, "2024 champ", 38, fg=WHITE, bgc=INK, anchor="m")

    elif sid == "gap":
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
        od.rectangle((0, 0, W, H), fill=(8, 10, 16, 210)); img.paste(ov, (0, 0), ov); d = ImageDraw.Draw(img)
        text(d, (W // 2, 250 + dy), "THE ONE BIG GAP:", fit(d, "THE ONE BIG GAP:", 110, W - 120), WHITE, "mm")
        text(d, (W // 2, 370 + dy), "EFFICIENCY", B(150), GS_GOLD, "mm")
        bars = [("FG%", 53.7, 47.1, 60.0), ("FT%", 87.5, 83.3, 100.0), ("BLK", 1.6, 0.6, 2.0)]
        for i, (lab, va, vb, mx) in enumerate(bars):
            st = 0.8 + i * 0.8
            if lt < st: continue
            k = min(1.0, (lt - st) / 0.5)
            y = 520 + i * 250
            text(d, (80, y), lab, B(60), SILVER, "lm")
            for j, (val, col, nm) in enumerate(((va, GS_GOLD, "KD"), (vb, CEL, "TATUM"))):
                yy = y + 50 + j * 80
                bw = int((W - 420) * val / mx * k)
                d.rectangle((200, yy, 200 + max(bw, 4), yy + 60), fill=col)
                text(d, (190, yy + 30), nm, B(40), WHITE, "rm")
                vs = f"{val:.1f}" + ("%" if lab != "BLK" else "")
                text(d, (215 + max(bw, 4), yy + 30), vs, B(48), WHITE, "lm")
        if lt > 3.4:
            pill(d, W // 2, 1340, "KD did it in 2.3 fewer minutes a game", 42, fg=INK, bgc=SILVER, anchor="m")

    elif sid == "take":
        sticker(img, "tatum_a", W - 270, 1560, 640, (0, 0, 0), lt, 0.5)
        d = ImageDraw.Draw(img)
        fk.polaroid(img, v, "kd", 280, 1250, 330, 400, -5, prog, back((lt - 0.3) / 0.35))
        d = ImageDraw.Draw(img)
        x0 = slide(lt, 0.1, 900)
        d.rectangle((60 + x0, 180, W - 60 + x0, 930), fill=WHITE)
        d.rectangle((60 + x0, 180, 76 + x0, 930), fill=GS_GOLD)
        d.rectangle((110 + x0, 220, 430 + x0, 320), fill=INK)
        text(d, (270 + x0, 272), "THE TAKE:", B(72), SILVER, "mm")
        lines = ["KD'S TITLE SEASON", "WAS BETTER."]
        for i, s in enumerate(lines):
            text(d, (110 + x0, 400 + i * 95), s, fit(d, lines[0], 110, W - 240), INK, "lm")
        if lt > 1.6:
            text(d, (110 + x0, 610), "Same box score, cleaner shots, + Finals MVP:", M(38, 700), INK, "lm")
        if lt > 2.4:
            for j, (big, small) in enumerate([("53.7%", "FG (47.1)"), ("1.6", "BLK (0.6)"), ("FMVP", "2017")]):
                cx = 240 + j * 300 + x0
                d.rectangle((cx - 135, 670, cx + 135, 890), fill=GS_BLUE if j < 2 else GS_GOLD)
                text(d, (cx, 755), big, fit(d, big, 100, 240), WHITE if j < 2 else INK, "mm")
                text(d, (cx, 850), small, B(40), WHITE if j < 2 else INK, "mm")

    elif sid == "outro":
        text(d, (W // 2, 280 + dy), "WHOSE TITLE SEASON", fit(d, "WHOSE TITLE SEASON", 150, W - 120), WHITE, "mm", stroke=6, sfill=INK)
        text(d, (W // 2, 420 + dy), "WAS BETTER?", B(150), SILVER, "mm", stroke=6, sfill=INK)
        fk.polaroid(img, v, "kd", W // 4, 820, 360, 440, -4, prog, back((lt - 0.1) / 0.35))
        fk.polaroid(img, v, "tatum_a", 3 * W // 4, 820, 360, 440, 4, prog, back((lt - 0.25) / 0.35))
        d = ImageDraw.Draw(img)
        pill(d, W // 4, 1110, "A · KD 2017", 44, fg=INK, bgc=GS_GOLD, anchor="m")
        pill(d, 3 * W // 4, 1110, "B · TATUM 2024", 44, fg=WHITE, bgc=INK, anchor="m")
        eq(d, 820, 50, "?")
        if lt > 0.8:
            pill(d, W // 2, 1250, "Comment A or B · Follow @sportssauce", 36, fg=INK, bgc=SILVER, anchor="m")

    draw_credits(ImageDraw.Draw(img), sid)
