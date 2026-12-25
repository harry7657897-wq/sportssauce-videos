"""Statistical Twins: Ray Allen 1999-00 (Bucks) vs Klay Thompson 2015-16 (Warriors) — same 22.1 PPG, same ~42% from three.
Split screen Bucks forest green w/ cream pinstripes (left) vs Warriors royal blue w/ gold halftone dots (right),
sine-wave orange 'ball seam' divider, ORANGE accent, rounded TICKET cards with round side notches, count-up hook,
volume 'bucket' graphics (made threes as stacked balls), silent."""
import os, json as _json, math
import ss2
HERE = os.path.dirname(os.path.abspath(__file__))
MIL = (0, 71, 27); MIL_D = (2, 20, 10); CREAM = (240, 232, 210)
GSW = (29, 66, 138); GSW_D = (6, 14, 36); GOLD = (255, 199, 44)
ORG = (255, 122, 26); WHITE = (255, 255, 255); INK = (12, 14, 18); SOFT = (214, 220, 226)

from ss2 import *
from PIL import Image, ImageDraw
import ep_fake3 as fk
from cutouts import load_cut, nice_sticker
ss2.TH.clear()
ss2.set_theme(style="dark", dots=(0,0,0), logo=ORG, card=WHITE, neg=ORG, music="beat", bg1=(18, 20, 28), bg2=(6, 6, 10), acc=ORG, white=WHITE, ink=INK, grey=SOFT, bar=ORG,
              handle=WHITE, src=(205, 210, 220), credit_size=18, jersey_alpha=0, music_level=0.35, sfx_level=0.3,
              font_head=f"{HERE}/fonts/BarlowCondensed-Bold.ttf", font_body=f"{HERE}/fonts/BarlowCondensed-SemiBold.ttf")

NAME = "twinsrk"
DATE = ""
JERSEY = ""
SOURCE = "Stats: StatsCrew · ESPN · StatMuse · Sportskeeda · Wikipedia · NBC Sports"
fk.FOCUS.update({"ray_bos": (0.5, 0.25), "k_gsw": (0.5, 0.25)})

SCENES = [
    ("hook", "", "22.1 points a game. 42% from three. Two shooters. Name both."),
    ("stats", "", "Per game, regular season. Player A vs Player B."),
    ("gap", "", "The difference: volume."),
    ("twist", "", "One went 42-40. One went 73-9."),
    ("count", "", "Lock in your guess..."),
    ("revA", "", "Player A: Ray Allen, 1999-00 Bucks."),
    ("revB", "", "Player B: Klay Thompson, 2015-16 Warriors."),
    ("take", "", "The take: Klay's season was better."),
    ("outro", "", "Whose season was better? Comment A or B and follow Sports Sauce."),
]
DUR = {"hook": 4.8, "stats": 7.4, "gap": 6.8, "twist": 6.6, "count": 3.4, "revA": 4.6, "revB": 4.8,
       "take": 7.8, "outro": 4.4}

ROWS = [("PTS", "22.1", "22.1"), ("3P%", "42.3", "42.5"), ("FT%", "88.7", "87.3"), ("FG%", "45.5", "47.0"), ("REB", "4.4", "3.8")]

CUES = [("hook", "riser", 0.1), ("hook", "boom", 1.1), ("hook", "tick", 1.8), ("hook", "whoosh", 2.6)]
CUES += [("stats", "tick", 0.4 + i * 1.0) for i in range(len(ROWS))]
CUES += [("gap", "tick", 0.7), ("gap", "tick", 2.0), ("gap", "boom", 3.3), ("gap", "whoosh", 4.4)]
CUES += [("twist", "whoosh", 0.4), ("twist", "boom", 1.8), ("twist", "boom", 3.4)]
CUES += [("count", "tick", 0.2), ("count", "tick", 1.2), ("count", "tick", 2.2), ("count", "riser", 1.8)]
CUES += [("revA", "boom", 0.05), ("revB", "boom", 0.05), ("revB", "crowd", 0.3)]
CUES += [("take", "whoosh", 0.1), ("take", "tick", 2.4), ("take", "tick", 2.9), ("take", "tick", 3.4), ("outro", "tick", 0.4)]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"revA": ["ray_bos"], "revB": ["ray_bos", "k_gsw"], "take": ["ray_bos", "k_rio"], "outro": ["ray_bos", "k_rio"]}
def credit_line(sid): return ""


def B(size): return A(size)


def fit(d, s, size, maxw):
    while size > 20 and tw(d, s, B(size)) > maxw: size -= 2
    return B(size)


def seam_x(y):
    return int(W // 2 + 26 * math.sin(y / 170.0))


def split_bg(img, lt):
    if not hasattr(split_bg, "cache"):
        im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
        for y in range(H):
            k = y / H
            l = tuple(int(MIL[i] * (1 - k) ** 1.4 + MIL_D[i] * (1 - (1 - k) ** 1.4)) for i in range(3))
            r = tuple(int(GSW[i] * (1 - k) ** 1.3 + GSW_D[i] * (1 - (1 - k) ** 1.3)) for i in range(3))
            sx = seam_x(y)
            d.line((0, y, sx, y), fill=l); d.line((sx, y, W, y), fill=r)
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
        for x in range(30, W // 2 - 20, 54):  # cream pinstripes (Bucks side)
            od.line((x, 0, x, H), fill=CREAM + (16,), width=3)
        for yy in range(20, H, 46):  # gold halftone (Warriors side), fading down
            a = int(34 * (1 - yy / H)) + 6
            for xx in range(W // 2 + 50 + (23 if (yy // 46) % 2 else 0), W, 46):
                rr = 5 + int(4 * (1 - yy / H))
                od.ellipse((xx - rr, yy - rr, xx + rr, yy + rr), fill=GOLD + (a,))
        im = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")
        d = ImageDraw.Draw(im)
        # clean the seam edge so stripes/dots never cross
        pts = [(seam_x(y), y) for y in range(0, H + 1, 4)]
        d.line(pts, fill=INK, width=16)
        d.line(pts, fill=ORG, width=8)
        split_bg.cache = im
    img.paste(split_bg.cache)


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def dim(img, a=110):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    od.rectangle((0, 0, W, H), fill=(6, 8, 12, a)); img.paste(ov, (0, 0), ov)


def ticket(d, box, fill, outline=None, width=0, r=30, notch=22, bg=None):
    """Rounded card with round 'ticket' notches cut in the middle of both sides."""
    x0, y0, x1, y1 = box
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)
    cy = (y0 + y1) // 2
    nb = bg if bg is not None else INK
    for cx in (x0, x1):
        d.ellipse((cx - notch, cy - notch, cx + notch, cy + notch), fill=nb)
        if outline: d.arc((cx - notch, cy - notch, cx + notch, cy + notch), 0, 360, fill=outline, width=max(2, width // 2))


def headers(d, y=230):
    for cx, lab, col in ((W // 4, "PLAYER A", MIL), (3 * W // 4, "PLAYER B", GSW)):
        d.rounded_rectangle((cx - 190, y - 48, cx + 190, y + 48), 48, fill=col, outline=ORG, width=5)
        text(d, (cx, y), lab, B(72), WHITE, "mm")


def mystery(d, cx, cy, lt, st, col):
    if lt < st: return
    k = max(0.2, min(1.15, back((lt - st) / 0.35))); r = int(150 * k)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=INK, outline=col, width=10)
    text(d, (cx, cy + 4), "?", B(int(r * 1.4)), ORG, "mm")


def draw_credits(d, sid):
    names = []
    for s in SCENE_PHOTOS.get(sid, []):
        if PHOTO_CREDITS[s] not in names: names.append(PHOTO_CREDITS[s])
    if names:
        text(d, (W // 2, 1700), "Photos: " + " · ".join(names) + ", via Wikimedia Commons", M(25, 600), SOFT, "mm",
             stroke=2, sfill=INK)


def sticker(img, slot, cx, ybot, h, shadow, lt, st, file=None):
    if lt < st: return
    c = load_cut(f"{HERE}/photos_{NAME}/{file or '_' + slot + '_cut.png'}", h)
    rise = int((1 - min(1.0, back((lt - st) / 0.4))) * 500)
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    nice_sticker(layer, c, cx - c.width // 2, ybot - c.height + rise, shadow)
    img.paste(layer, (0, 0), layer)


def namecard(d, cx, y, first, last, sub, col):
    ticket(d, (cx - 250, y, cx + 250, y + 200), CREAM, None, 0, 26, 18, bg=col)
    d.rounded_rectangle((cx - 200, y + 176, cx + 200, y + 192), 8, fill=col)
    text(d, (cx, y + 40), first, B(52), INK, "mm")
    text(d, (cx, y + 100), last, fit(d, last, 92, 420), col, "mm")
    text(d, (cx, y + 150), sub, B(34), INK, "mm")


def ball(d, cx, cy, r):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=ORG, outline=INK, width=max(2, r // 6))
    if r >= 9:
        d.line((cx - r, cy, cx + r, cy), fill=INK, width=2)
        d.line((cx, cy - r, cx, cy + r), fill=INK, width=2)


def draw(v, img, d, sid, lt, dur, a, dy):
    split_bg(img, lt); d = ImageDraw.Draw(img)
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        # 22.1 counts up, then 42% stamps in
        k = min(1.0, lt / 1.1)
        val = 22.1 * (1 - (1 - k) ** 3)
        ticket(d, (90, 190, W - 90, 560), INK, ORG, 6, 40, 30, bg=INK)
        text(d, (W // 2, 340), f"{val:.1f}", B(260), ORG, "mm")
        text(d, (W // 2, 500), "POINTS PER GAME", B(64), WHITE, "mm")
        if lt > 1.1:
            kk = min(1.15, 0.4 + 0.6 * back((lt - 1.1) / 0.3))
            ticket(d, (90, 610, W - 90, 880), CREAM, None, 0, 40, 30, bg=INK)
            text(d, (W // 2, 720), "42%", B(int(190 * kk)), INK, "mm")
            text(d, (W // 2, 838), "FROM THREE", B(58), MIL, "mm")
        if lt > 1.8:
            pill(d, W // 2, 935, "Two shooters. Same season line.", 46, fg=INK, bgc=WHITE, anchor="m")
        if lt > 2.6:
            text(d, (W // 2, 1085), "ONE WAS IN 2000.", fit(d, "ONE WAS IN 2000.", 120, W - 100), WHITE, "mm", stroke=6, sfill=INK)
            text(d, (W // 2, 1205), "ONE WAS IN 2016.", fit(d, "ONE WAS IN 2016.", 120, W - 100), WHITE, "mm", stroke=6, sfill=INK)
        if lt > 3.4:
            text(d, (W // 2, 1330), "NAME BOTH", B(130), ORG, "mm", stroke=6, sfill=INK)

    elif sid == "stats":
        headers(d)
        y0 = 340; rh = 192
        for i, (lab, va, vb) in enumerate(ROWS):
            st = 0.3 + i * 1.0
            if lt < st: continue
            y = y0 + i * rh
            ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
            od.rounded_rectangle((40, y, W - 40, y + rh - 22), 34, fill=(0, 0, 0, 125))
            img.paste(ov, (0, 0), ov); d = ImageDraw.Draw(img)
            punch(d, (W // 4 - 20, y + 78), va, 112, lt, st, WHITE)
            punch(d, (3 * W // 4 + 20, y + 78), vb, 112, lt, st + 0.12, WHITE)
            d.rounded_rectangle((W // 2 - 78, y + 14, W // 2 + 78, y + 60), 23, fill=ORG)
            text(d, (W // 2, y + 37), lab, B(40), INK, "mm")
            fa, fb = float(va), float(vb)
            gap = abs(fa - fb)
            chip = "SAME" if gap < 0.05 else f"±{gap:.1f}"
            d.rounded_rectangle((W // 2 - 64, y + 76, W // 2 + 64, y + 120), 22, fill=INK)
            text(d, (W // 2, y + 98), chip, B(34), ORG if gap <= 0.25 else WHITE, "mm")
        if lt > 5.4:
            pill(d, W // 2, 1340, "Per game · regular season", 40, fg=INK, bgc=WHITE, anchor="m")

    elif sid == "gap":
        dim(img, 165); d = ImageDraw.Draw(img)
        text(d, (W // 2, 230 + dy), "THE DIFFERENCE:", fit(d, "THE DIFFERENCE:", 110, W - 120), WHITE, "mm")
        text(d, (W // 2, 350 + dy), "VOLUME", B(150), ORG, "mm")
        # made threes as stacked ball grids: each ball = 4 threes
        for i, (lab, made, att, col) in enumerate((("A", 172, 407, MIL), ("B", 276, 650, GSW))):
            st = 0.6 + i * 1.3
            if lt < st: continue
            y = 480 + i * 330
            d.rounded_rectangle((70, y, W - 70, y + 290), 34, fill=col, outline=ORG if i else CREAM, width=4)
            text(d, (130, y + 60), lab, B(90), WHITE, "mm")
            n = int(round(made / 4))
            shown = int(n * min(1.0, (lt - st) / 0.9))
            for j in range(shown):
                cx = 205 + (j % 23) * 28; cy = y + 40 + (j // 23) * 30
                ball(d, cx, cy, 12)
            num = int(made * min(1.0, (lt - st) / 0.9))
            text(d, (W - 110, y + 225), f"{num}", B(110), WHITE, "rm")
            text(d, (200, y + 250), f"threes made · on {att} tries", B(40), CREAM if not i else GOLD, "lm")
        if lt > 3.3:
            fk.stamp(img, "+104 THREES", W // 2, 1200, lt, 3.3, ORG, 80, -4, fill=INK)
            d = ImageDraw.Draw(img)
        if lt > 4.4:
            pill(d, W // 2, 1340, "1 ball = 4 threes · A played 4 more minutes a game", 34, fg=INK, bgc=WHITE, anchor="m")

    elif sid == "twist":
        text(d, (W // 2, 240 + dy), "SAME NUMBERS.", B(130), WHITE, "mm", stroke=6, sfill=INK)
        text(d, (W // 2, 365 + dy), "DIFFERENT TEAMS.", fit(d, "DIFFERENT TEAMS.", 120, W - 100), ORG, "mm", stroke=6, sfill=INK)
        cards = [(W // 4, "A", MIL, 0.4, "42-40", "Out in the", "first round"),
                 (3 * W // 4, "B", GSW, 1.8, "73-9", "NBA-record", "wins")]
        for cx, lab, col, st, rec, f1, f2 in cards:
            if lt < st: continue
            y0 = 500 + slide(lt, st, 700)
            ticket(d, (cx - 235, y0, cx + 235, y0 + 640), INK, col, 7, 44, 26, bg=col)
            d.ellipse((cx - 62, y0 + 30, cx + 62, y0 + 154), fill=col, outline=ORG, width=4)
            text(d, (cx, y0 + 94), lab, B(90), WHITE, "mm")
            text(d, (cx, y0 + 270), rec, B(130), WHITE, "mm")
            text(d, (cx, y0 + 360), "RECORD", B(40), SOFT, "mm")
            text(d, (cx, y0 + 470), f1, B(54), ORG if lab == "B" else WHITE, "mm")
            text(d, (cx, y0 + 535), f2, B(54), ORG if lab == "B" else WHITE, "mm")
        if lt > 3.4:
            pill(d, W // 2, 1200, "...and B's team still lost the Finals in 7", 40, fg=INK, bgc=WHITE, anchor="m")
        if lt > 4.2:
            fk.stamp(img, "WHO ARE THEY?", W // 2, 1340, lt, 4.2, ORG, 76, -4, fill=INK)

    elif sid == "count":
        text(d, (W // 2, 330 + dy), "WHO ARE", B(170), WHITE, "mm", stroke=6, sfill=INK)
        text(d, (W // 2, 480 + dy), "A AND B?", B(150), ORG, "mm", stroke=6, sfill=INK)
        n = max(1, 3 - int(lt))
        k = back((lt % 1.0) / 0.3)
        d.ellipse((W // 2 - 220, 640, W // 2 + 220, 1080), fill=INK, outline=ORG, width=12)
        frac = max(0.0, min(1, lt / 3.0))
        d.arc((W // 2 - 250, 610, W // 2 + 250, 1110), -90, -90 + int(360 * frac), fill=WHITE, width=14)
        text(d, (W // 2, 860), str(n), B(int(300 * min(1.1, 0.5 + 0.5 * k))), WHITE, "mm")

    elif sid in ("revA", "revB"):
        headers(d, 220)
        sticker(img, "ray_bos", W // 4, 960, 640, (0, 0, 0), lt if sid == "revA" else 9, 0.0, "_ray_bos_cut2.png")
        d = ImageDraw.Draw(img)
        if sid == "revA":
            fk.stamp(img, "RAY!", W // 4, 820, lt, 0.4, ORG, 90, -8, fill=INK)
            d = ImageDraw.Draw(img)
            mystery(d, 3 * W // 4, 620, lt, 0.0, GSW)
        else:
            fk.polaroid(img, v, "k_gsw", 3 * W // 4, 620, 380, 470, 4, prog, back((lt - 0.05) / 0.35))
            fk.stamp(img, "KLAY!", 3 * W // 4, 860, lt, 0.4, ORG, 90, 8, fill=INK)
            d = ImageDraw.Draw(img)
        if sid == "revB" or lt > 0.8:
            namecard(d, W // 4, 1000, "RAY", "ALLEN", "1999-00 · BUCKS", MIL)
        if sid == "revB" or lt > 1.6:
            pill(d, W // 4, 1265, "Photo: later with Boston", 32, fg=INK, bgc=CREAM, anchor="m")
        if sid == "revB":
            if lt > 0.8: namecard(d, 3 * W // 4, 1000, "KLAY", "THOMPSON", "2015-16 · WARRIORS", GSW)
            if lt > 1.6: pill(d, 3 * W // 4, 1265, "The 73-9 Warriors", 36, fg=INK, bgc=GOLD, anchor="m")

    elif sid == "take":
        sticker(img, "k_rio", W - 270, 1320, 350, (0, 0, 0), lt, 0.5, "_k_rio_cut2.png")
        d = ImageDraw.Draw(img)
        fk.polaroid(img, v, "ray_bos", 290, 1160, 260, 270, -5, prog, back((lt - 0.3) / 0.35))
        d = ImageDraw.Draw(img)
        if lt > 0.5:
            pill(d, 290, 1355, "RAY 2000", 40, fg=WHITE, bgc=MIL, anchor="m")
            pill(d, W - 270, 1355, "KLAY 2016", 40, fg=WHITE, bgc=GSW, anchor="m")
        x0 = slide(lt, 0.1, 900)
        ticket(d, (60 + x0, 180, W - 60 + x0, 960), CREAM, None, 0, 44, 30, bg=(20, 40, 50))
        d.rounded_rectangle((110 + x0, 230, 430 + x0, 326), 48, fill=INK)
        text(d, (270 + x0, 278), "THE TAKE:", B(70), ORG, "mm")
        lines = ["KLAY'S SEASON", "WAS BETTER."]
        for i, s in enumerate(lines):
            text(d, (110 + x0, 405 + i * 95), s, fit(d, lines[0], 116, W - 240), INK, "lm")
        if lt > 1.6:
            text(d, (110 + x0, 615), "Same points, less time, way more threes:", M(38, 700), INK, "lm")
        if lt > 2.4:
            tiles = [("276", "threes", "vs 172"), ("33.3", "minutes", "vs 37.4"), ("47.0", "FG%", "vs 45.5")]
            for j, (big, s1, s2) in enumerate(tiles):
                if lt < 2.4 + j * 0.5: continue
                cx = 240 + j * 300 + x0
                d.rounded_rectangle((cx - 135, 670, cx + 135, 920), 30, fill=GSW if j != 1 else INK)
                text(d, (cx, 750), big, fit(d, big, 110, 240), WHITE, "mm")
                text(d, (cx, 835), s1, B(40), WHITE, "mm")
                text(d, (cx, 878), s2, B(36), ORG, "mm")

    elif sid == "outro":
        text(d, (W // 2, 280 + dy), "WHOSE SEASON", fit(d, "WHOSE SEASON", 160, W - 120), WHITE, "mm", stroke=6, sfill=INK)
        text(d, (W // 2, 420 + dy), "WAS BETTER?", B(150), ORG, "mm", stroke=6, sfill=INK)
        fk.polaroid(img, v, "ray_bos", W // 4, 800, 360, 440, -4, prog, back((lt - 0.1) / 0.35))
        sticker(img, "k_rio", 3 * W // 4, 1060, 520, (0, 0, 0), lt, 0.2, "_k_rio_cut2.png")
        d = ImageDraw.Draw(img)
        pill(d, W // 4, 1110, "A · RAY 2000", 44, fg=WHITE, bgc=MIL, anchor="m")
        pill(d, 3 * W // 4, 1110, "B · KLAY 2016", 44, fg=WHITE, bgc=GSW, anchor="m")
        if lt > 0.8:
            pill(d, W // 2, 1260, "Comment A or B · Follow @sportssauce", 36, fg=INK, bgc=ORG, anchor="m")

    draw_credits(ImageDraw.Draw(img), sid)
