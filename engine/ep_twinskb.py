"""Statistical Twins: Kawhi Leonard 2018-19 vs Jaylen Brown 2022-23 — split screen (Raptors red/black vs Celtics green), violet accent, Barlow Condensed, silent."""
import os, json as _json
import ss2
HERE = os.path.dirname(os.path.abspath(__file__))
GSW = (206, 17, 65); GSW_D = (20, 6, 10); GSW_GOLD = (255, 255, 255)   # Raptors red -> black (left)
OKC = (0, 122, 51); OKC_D = (4, 34, 18); OKC_BLUE = (0, 122, 51)        # Celtics green (right)
CEL_GOLD = (187, 151, 83)
AQUA = (178, 120, 255); WHITE = (255, 255, 255); INK = (14, 10, 22); SOFT = (228, 224, 240)
RAP = (206, 17, 65)

from ss2 import *
from PIL import Image, ImageDraw
import ep_fake3 as fk
from cutouts import load_cut, nice_sticker
ss2.TH.clear()
ss2.set_theme(style="dark", dots=(0,0,0), logo=AQUA, card=WHITE, neg=RAP, music="beat", bg1=(18, 14, 26), bg2=(6, 6, 12), acc=AQUA, white=WHITE, ink=INK, grey=SOFT, bar=AQUA,
              handle=WHITE, src=(205, 200, 220), credit_size=18, jersey_alpha=0, music_level=0.35, sfx_level=0.3,
              font_head=f"{HERE}/fonts/BarlowCondensed-Bold.ttf", font_body=f"{HERE}/fonts/BarlowCondensed-SemiBold.ttf")

NAME = "twinskb"
DATE = ""
JERSEY = ""
SOURCE = "Stats: StatMuse · ESPN · NBA.com · CBS Sports · Sky Sports"
fk.FOCUS.update({"kawhi_b": (0.55, 0.3), "kawhi_a": (0.5, 0.3), "jbrown": (0.5, 0.25)})

SCENES = [
    ("hook", "", "Same 26.6 points a game. Two wings. Name both."),
    ("stats", "", "Per game, regular season. Player A vs Player B."),
    ("twist", "", "One won the title that June. The other went home without a ring."),
    ("count", "", "Lock in your guess..."),
    ("revA", "", "Player A: Kawhi Leonard, 2018-19 Raptors."),
    ("revB", "", "Player B: Jaylen Brown, 2022-23 Celtics."),
    ("fmvp", "", "One year later, Brown got his ring too."),
    ("take", "", "The take: Kawhi's season was better."),
    ("outro", "", "Whose season was better? Comment A or B and follow Sports Sauce."),
]
DUR = {"hook": 4.0, "stats": 8.4, "twist": 6.6, "count": 3.4, "revA": 4.6, "revB": 4.6,
       "fmvp": 6.6, "take": 7.2, "outro": 4.4}

ROWS = [("PTS", "26.6", "26.6"), ("REB", "7.3", "6.9"), ("AST", "3.3", "3.5"),
        ("BLK", "0.4", "0.4"), ("FG%", "49.6", "49.1"), ("MIN", "34.0", "35.9")]

CUES = [("hook", "boom", 0.1), ("hook", "whoosh", 1.2)]
CUES += [("stats", "tick", 0.4 + i * 0.95) for i in range(len(ROWS))]
CUES += [("twist", "whoosh", 0.4), ("twist", "boom", 2.2)]
CUES += [("count", "tick", 0.2), ("count", "tick", 1.2), ("count", "tick", 2.2), ("count", "riser", 1.8)]
CUES += [("revA", "boom", 0.05), ("revB", "boom", 0.05), ("revB", "crowd", 0.3)]
CUES += [("fmvp", "tick", 0.8 + i * 0.7) for i in range(3)] + [("take", "whoosh", 0.1), ("outro", "tick", 0.4)]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"revA": ["kawhi_b"], "revB": ["kawhi_b", "jbrown"], "fmvp": [], "take": ["kawhi_a", "jbrown"], "outro": ["kawhi_b", "jbrown"]}
def credit_line(sid): return ""


def B(size): return A(size)


def fit(d, s, size, maxw):
    while size > 20 and tw(d, s, B(size)) > maxw: size -= 2
    return B(size)


def split_bg(img, lt):
    """Left Raptors red->black, right Celtics green, violet seam."""
    if not hasattr(split_bg, "cache"):
        im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
        for y in range(H):
            k = y / H
            l = tuple(int(GSW[i] * (1 - k) + GSW_D[i] * k) for i in range(3))
            r = tuple(int(OKC[i] * (1 - k) ** 1.6 + OKC_D[i] * (1 - (1 - k) ** 1.6)) for i in range(3))
            d.line((0, y, W // 2, y), fill=l); d.line((W // 2, y, W, y), fill=r)
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
        for y in range(0, H, 90):  # subtle horizontal court lines
            od.line((0, y, W, y), fill=(255, 255, 255, 7), width=2)
        im = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")
        d = ImageDraw.Draw(im); d.rectangle((W // 2 - 3, 0, W // 2 + 3, H), fill=AQUA)
        split_bg.cache = im
    img.paste(split_bg.cache)


def eq(d, y, r=56, sym="="):
    d.ellipse((W // 2 - r, y - r, W // 2 + r, y + r), fill=INK, outline=AQUA, width=6)
    text(d, (W // 2, y + 2), sym, B(int(r * 1.3)), AQUA, "mm")


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def headers(d, y=240):
    for cx, lab, col in ((W // 4, "PLAYER A", WHITE), (3 * W // 4, "PLAYER B", CEL_GOLD)):
        d.rounded_rectangle((cx - 190, y - 52, cx + 190, y + 52), 52, fill=INK)
        text(d, (cx, y + 2), lab, B(76), col, "mm")


def qcard(d, cx, y0, lt, st):
    if lt < st: return
    k = back((lt - st) / 0.35); w = int(360 * (0.7 + 0.3 * min(1.2, k))); h = int(w * 1.25)
    d.rounded_rectangle((cx - w // 2, y0, cx + w // 2, y0 + h), 40, fill=(0, 0, 0), outline=AQUA, width=8)
    text(d, (cx, y0 + h // 2), "?", B(int(w * 0.75)), AQUA, "mm")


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
    d.rounded_rectangle((cx - 250, y, cx + 250, y + 200), 18, fill=WHITE)
    d.rectangle((cx - 250, y + 186, cx + 250, y + 200), fill=col)
    text(d, (cx, y + 40), first, B(52), INK, "mm")
    text(d, (cx, y + 102), last, fit(d, last, 92, 470), col, "mm")
    text(d, (cx, y + 160), sub, B(38), INK, "mm")


def draw(v, img, d, sid, lt, dur, a, dy):
    split_bg(img, lt); d = ImageDraw.Draw(img)
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        k = min(1, 0.6 + 0.4 * back(lt / 0.4))
        text(d, (W // 2, 290 + dy), "26.6 PPG.", B(int(170 * k)), WHITE, "mm", stroke=6, sfill=INK)
        text(d, (W // 2, 430 + dy), "TWO WINGS.", B(int(140 * k)), AQUA, "mm", stroke=6, sfill=INK)
        qcard(d, W // 4, 600, lt, 0.5); qcard(d, 3 * W // 4, 600, lt, 0.75)
        if lt > 0.75: eq(d, 825)
        if lt > 1.6:
            for i, s in enumerate(["26.6 PTS = 26.6 PTS", "0.4 BLK = 0.4 BLK", "49.6 FG% ≈ 49.1 FG%"]):
                if lt > 1.6 + i * 0.35:
                    pill(d, W // 2, 1140 + i * 80, s, 42, fg=INK, bgc=WHITE if i else AQUA, anchor="m")
        if lt > 2.9:
            text(d, (W // 2, 1420), "NAME BOTH", B(110), WHITE, "mm", stroke=5, sfill=INK)

    elif sid == "stats":
        headers(d)
        y0 = 340; rh = 152
        for i, (lab, va, vb) in enumerate(ROWS):
            st = 0.3 + i * 0.95
            if lt < st: continue
            y = y0 + i * rh
            ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
            od.rectangle((0, y, W, y + rh - 14), fill=(0, 0, 0, 80))
            img.paste(ov, (0, 0), ov); d = ImageDraw.Draw(img)
            punch(d, (W // 4, y + 68), va, 118, lt, st, WHITE)
            punch(d, (3 * W // 4, y + 68), vb, 118, lt, st + 0.12, WHITE)
            d.rounded_rectangle((W // 2 - 66, y + 10, W // 2 + 66, y + 54), 22, fill=AQUA)
            text(d, (W // 2, y + 32), lab, B(38), INK, "mm")
            gap = abs(float(va) - float(vb))
            chip = "SAME" if gap < 0.05 else f"±{gap:.1f}"
            d.rounded_rectangle((W // 2 - 56, y + 74, W // 2 + 56, y + 116), 21, fill=INK)
            text(d, (W // 2, y + 95), chip, B(32), AQUA if gap < 0.05 else WHITE, "mm")
        if lt > 6.4:
            pill(d, W // 2, 1300, "Per game · regular season", 38, fg=INK, bgc=WHITE, anchor="m")

    elif sid == "twist":
        text(d, (W // 2, 250 + dy), "SAME LINE.", B(130), WHITE, "mm", stroke=6, sfill=INK)
        text(d, (W // 2, 375 + dy), "DIFFERENT JUNE.", B(130), AQUA, "mm", stroke=6, sfill=INK)
        cards = [(W // 4, "A", ["WON THE", "TITLE"], "+ Finals MVP", "that same June", WHITE, 0.4),
                 (3 * W // 4, "B", ["NO RING", "THAT YEAR"], "Then signed", "a record $304M deal", CEL_GOLD, 1.6)]
        for cx, lab, big, s1, s2, col, st in cards:
            if lt < st: continue
            y0 = 500 + slide(lt, st, 700)
            d.rounded_rectangle((cx - 230, y0, cx + 230, y0 + 620), 30, fill=INK, outline=col, width=6)
            d.ellipse((cx - 60, y0 + 40, cx + 60, y0 + 160), fill=col)
            text(d, (cx, y0 + 102), lab, B(90), INK, "mm")
            for j, s in enumerate(big):
                text(d, (cx, y0 + 250 + j * 105), s, fit(d, s, 100, 420), col, "mm")
            text(d, (cx, y0 + 490), s1, fit(d, s1, 56, 420), WHITE, "mm")
            text(d, (cx, y0 + 555), s2, fit(d, s2, 46, 420), SOFT, "mm")
        if lt > 2.4:
            fk.stamp(img, "WHO ARE THEY?", W // 2, 1280, lt, 2.4, AQUA, 76, -4, fill=INK)

    elif sid == "count":
        text(d, (W // 2, 330 + dy), "WHO ARE", B(170), WHITE, "mm", stroke=6, sfill=INK)
        text(d, (W // 2, 480 + dy), "A AND B?", B(150), AQUA, "mm", stroke=6, sfill=INK)
        n = max(1, 3 - int(lt))
        k = back((lt % 1.0) / 0.3)
        d.rounded_rectangle((W // 2 - 200, 650, W // 2 + 200, 1050), 60, fill=INK, outline=AQUA, width=12)
        text(d, (W // 2, 850), str(n), B(int(320 * min(1.1, 0.5 + 0.5 * k))), AQUA, "mm")
        bw = int((W - 200) * min(1, lt / 3.0))
        d.rounded_rectangle((100, 1140, W - 100, 1180), 20, fill=(0, 0, 0))
        if bw > 20: d.rounded_rectangle((100, 1140, 100 + bw, 1180), 20, fill=AQUA)

    elif sid in ("revA", "revB"):
        headers(d, 220)
        fk.polaroid(img, v, "kawhi_b", W // 4, 620, 400, 500, -4, prog if sid == "revA" else 1.0,
                    back((lt - 0.05) / 0.35) if sid == "revA" else 1.0)
        if sid == "revA":
            fk.stamp(img, "KAWHI!", W // 4, 870, lt, 0.4, AQUA, 80, -8, fill=INK)
            d = ImageDraw.Draw(img)
            qcard(d, 3 * W // 4, 400, lt, 0.0)
        else:
            fk.polaroid(img, v, "jbrown", 3 * W // 4, 620, 400, 500, 4, prog, back((lt - 0.05) / 0.35))
            fk.stamp(img, "JAYLEN!", 3 * W // 4, 870, lt, 0.4, AQUA, 80, 8, fill=INK)
            d = ImageDraw.Draw(img)
        if sid == "revB" or lt > 0.8:
            namecard(d, W // 4, 990, "KAWHI", "LEONARD", "2018-19 · RAPTORS", RAP)
        if sid == "revB" or lt > 1.6:
            pill(d, W // 4, 1250, "2019 champion", 38, fg=INK, bgc=WHITE, anchor="m")
        if sid == "revB":
            if lt > 0.8: namecard(d, 3 * W // 4, 990, "JAYLEN", "BROWN", "2022-23 · CELTICS", OKC)
            if lt > 1.6: pill(d, 3 * W // 4, 1250, "No ring in 2023", 38, fg=WHITE, bgc=INK, anchor="m")

    elif sid == "fmvp":
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
        od.rectangle((0, 0, W, H), fill=(8, 6, 14, 205)); img.paste(ov, (0, 0), ov); d = ImageDraw.Draw(img)
        text(d, (W // 2, 260 + dy), "ONE YEAR LATER,", fit(d, "ONE YEAR LATER,", 110, W - 120), WHITE, "mm")
        text(d, (W // 2, 380 + dy), "BROWN GOT HIS", fit(d, "BROWN GOT HIS", 140, W - 120), AQUA, "mm")
        yrs = [("KAWHI", "2014", "Spurs", (120, 120, 130)), ("KAWHI", "2019", "Raptors", RAP), ("BROWN", "2024", "Celtics", OKC)]
        for i, (nm, yr, tm, col) in enumerate(yrs):
            st = 0.8 + i * 0.7
            if lt < st: continue
            cx = 210 + i * 330; y = 540 + slide(lt, st, 500)
            d.rounded_rectangle((cx - 145, y, cx + 145, y + 380), 24, fill=col)
            text(d, (cx, y + 60), "FINALS MVP", B(52), WHITE, "mm")
            text(d, (cx, y + 170), yr, B(120), WHITE, "mm")
            text(d, (cx, y + 270), nm, B(64), WHITE, "mm")
            text(d, (cx, y + 335), tm, B(40), SOFT, "mm")
        if lt > 3.2:
            pill(d, W // 2, 1060, "Both: champion + Finals MVP", 48, fg=INK, bgc=AQUA, anchor="m")
        if lt > 4.2:
            text(d, (W // 2, 1170), "Today: Kawhi is back in Toronto.", M(42, 700), WHITE, "mm")
            text(d, (W // 2, 1235), "Brown is a 76er.", M(42, 700), WHITE, "mm")

    elif sid == "take":
        sticker(img, "kawhi_a", 290, 1430, 470, (0, 0, 0), lt, 0.3)
        d = ImageDraw.Draw(img)
        fk.polaroid(img, v, "jbrown", W - 260, 1190, 300, 360, 5, prog, back((lt - 0.5) / 0.35))
        d = ImageDraw.Draw(img)
        x0 = slide(lt, 0.1, 900)
        d.rounded_rectangle((60 + x0, 200, W - 60 + x0, 960), 30, fill=WHITE)
        d.rounded_rectangle((100 + x0, 240, 420 + x0, 340), 18, fill=INK)
        text(d, (260 + x0, 292), "THE TAKE:", B(72), AQUA, "mm")
        lines = ["KAWHI'S SEASON", "WAS BETTER."]
        for i, s in enumerate(lines):
            text(d, (100 + x0, 420 + i * 95), s, fit(d, lines[0], 110, W - 220), INK, "lm")
        if lt > 1.6:
            text(d, (100 + x0, 640), "Same scoring, but sharper everywhere else:", M(40, 700), INK, "lm")
        if lt > 2.4:
            for j, (big, small) in enumerate([("37.1%", "3PT (33.5)"), ("85.4%", "FT (76.5)"), ("1.8", "STL (1.1)")]):
                cx = 230 + j * 310 + x0
                d.rounded_rectangle((cx - 140, 700, cx + 140, 920), 20, fill=RAP)
                text(d, (cx, 785), big, fit(d, big, 100, 250), WHITE, "mm")
                text(d, (cx, 875), small, B(40), WHITE, "mm")

    elif sid == "outro":
        text(d, (W // 2, 280 + dy), "WHOSE SEASON", fit(d, "WHOSE SEASON", 160, W - 120), WHITE, "mm", stroke=6, sfill=INK)
        text(d, (W // 2, 420 + dy), "WAS BETTER?", B(150), AQUA, "mm", stroke=6, sfill=INK)
        fk.polaroid(img, v, "kawhi_b", W // 4, 820, 360, 440, -4, prog, back((lt - 0.1) / 0.35))
        fk.polaroid(img, v, "jbrown", 3 * W // 4, 820, 360, 440, 4, prog, back((lt - 0.25) / 0.35))
        d = ImageDraw.Draw(img)
        pill(d, W // 4, 1110, "A · KAWHI 2019", 44, fg=INK, bgc=WHITE, anchor="m")
        pill(d, 3 * W // 4, 1110, "B · BROWN 2023", 44, fg=WHITE, bgc=INK, anchor="m")
        eq(d, 820, 50, "?")
        if lt > 0.8:
            pill(d, W // 2, 1250, "Comment A or B · Follow @sportssauce", 36, fg=INK, bgc=AQUA, anchor="m")

    draw_credits(ImageDraw.Draw(img), sid)
