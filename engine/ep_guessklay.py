"""Guess the NBA Player from 3 stats: Klay Thompson — charcoal + neon splash cyan, ripple backdrop, right-side silhouette, stat graphics, silent."""
import os, json as _json
import ss2
import ep_fake3 as fk
from cutouts import load_cut, nice_sticker as _ns

HERE = os.path.dirname(os.path.abspath(__file__))
CHAR1 = (28, 31, 36); CHAR2 = (7, 9, 12); NEON = (0, 214, 255); WHITE = (255, 255, 255)
INK = (12, 12, 14); SOFT = (170, 172, 182); PANEL = (40, 45, 54)
ss2.TH.clear()
ss2.set_theme(style="dark", dots=(0, 0, 0), logo=NEON, card=PANEL, neg=NEON, music="beat", bg1=CHAR1, bg2=CHAR2,
              acc=NEON, white=WHITE, ink=INK, grey=SOFT, bar=NEON, handle=WHITE, src=(140, 142, 152),
              credit_size=18, jersey_alpha=0, music_level=0.35, sfx_level=0.3,
              font_head=f"{HERE}/fonts/Anton.ttf", font_body=f"{HERE}/fonts/Montserrat.ttf")
from ss2 import *
from PIL import Image, ImageDraw, ImageFilter

NAME = "guessklay"
DATE = ""
JERSEY = ""
SOURCE = "Stats: NBA.com · ESPN · StatMuse · Sky Sports · CBS Sports"
fk.FOCUS.update({"k_gsw": (0.5, 0.25)})
GAP = {}


def nice_sticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return _ns(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); _ns(c, layer, x, y, shadow); img.paste(c, (0, 0), c)


SCENES = [
    ("hook", "", "Guess the NBA player from 3 stats."),
    ("c1", "", "Stat 1: 60 points... in just 3 quarters. He sat out the 4th."),
    ("c2", "", "Stat 2: 37 points in ONE quarter. 13 for 13. Still the NBA record."),
    ("c3", "", "Stat 3: 14 threes in one game. Still the NBA record."),
    ("count", "", "Lock it in..."),
    ("reveal", "", "It's Klay Thompson!"),
    ("take", "", "The take: Curry is the greatest shooter. Klay is the greatest heat check ever."),
    ("outro", "", "Which stat gave it away? Comment 1, 2 or 3."),
]
DUR = {"hook": 3.6, "c1": 6.4, "c2": 6.4, "c3": 6.4, "count": 3.2, "reveal": 5.0, "take": 8.4, "outro": 4.8}
CLUE_T = 4.8

CUES = [("hook", "boom", 0.1), ("hook", "whoosh", 1.0)]
for c in ("c1", "c2", "c3"):
    CUES += [(c, "whoosh", 0.05), (c, "boom", 0.55)] + [(c, "tick", 1.0 + i) for i in range(5)]
CUES += [("c3", "crowd", 2.6)]
CUES += [("count", "tick", 0.1), ("count", "tick", 1.1), ("count", "tick", 2.1), ("count", "riser", 1.6)]
CUES += [("reveal", "boom", 0.05), ("reveal", "crowd", 0.25), ("take", "whoosh", 0.1), ("outro", "tick", 0.4)]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["k_rio"], "c1": ["k_rio"], "c2": ["k_rio"], "c3": ["k_rio"], "count": ["k_rio"],
                "reveal": ["k_rio"], "take": ["k_gsw"]}
SIL_CX = W - 250


def credit_line(sid): return ""


def draw_credits(d, sid):
    names = [PHOTO_CREDITS[s] for s in SCENE_PHOTOS.get(sid, [])]
    if names:
        text(d, (W // 2, 1690), "Photo: " + " · ".join(names) + ", via Wikimedia Commons", M(24, 600), SOFT, "mm")


CUT = f"{HERE}/photos_{NAME}/_k_rio_cut2.png"
_sil = {}


def silhouette(height, glow=True):
    key = (height, glow)
    if key not in _sil:
        c = load_cut(CUT, height)
        a = c.split()[3]
        pad = 40
        L = Image.new("RGBA", (c.width + pad * 2, c.height + pad), (0, 0, 0, 0))
        if glow:
            g = Image.new("RGBA", L.size, NEON + (0,)); ga = Image.new("L", L.size, 0); ga.paste(a, (pad, pad))
            ga = ga.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(14))
            g.putalpha(ga); L = Image.alpha_composite(L, g)
        s = Image.new("RGBA", c.size, (20, 20, 24, 255)); s.putalpha(a)
        L.alpha_composite(s, (pad, pad))
        _sil[key] = L
    return _sil[key]


def mystery(img, height, cx, lt):
    s = silhouette(height)
    x = cx - s.width // 2; y = H - 230 - s.height  # bottom cropped side sits behind the caption band
    img.paste(s, (x, y), s)
    d = ImageDraw.Draw(img)
    pulse = 1 + 0.05 * math.sin(lt * 6)
    text(d, (cx, y + int(s.height * 0.32)), "?", A(int(230 * pulse)), NEON, "mm", stroke=6, sfill=INK)
    # fade the bottom into the background
    fade = Image.new("RGBA", (W, 420), (0, 0, 0, 0)); fd = ImageDraw.Draw(fade)
    for i in range(420):
        fd.line((0, i, W, i), fill=CHAR2 + (int(255 * min(1, i / 300)),))
    img.paste(fade, (0, H - 230 - 300), fade)
    return ImageDraw.Draw(img)


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def glow_rect(img, box, r=26, col=NEON, width=6):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    od.rounded_rectangle(box, r, outline=col + (150,), width=width + 10)
    ov = ov.filter(ImageFilter.GaussianBlur(9))
    img.paste(ov, (0, 0), ov)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle(box, r, fill=PANEL, outline=col, width=width)
    return d


def countdown(d, lt, st, y=1330):
    k = max(0.0, min(1.0, (lt - st) / CLUE_T))
    d.rounded_rectangle((90, y, W - 90, y + 26), 13, fill=(60, 61, 70))
    w = int((W - 180) * (1 - k))
    if w > 26: d.rounded_rectangle((90, y, 90 + w, y + 26), 13, fill=NEON)
    secs = max(0, int(math.ceil(CLUE_T * (1 - k))))
    text(d, (W - 90, y - 26), f"{secs}s", M(30, 800), SOFT, "rs")
    text(d, (90, y - 26), "GUESS NOW", M(30, 800), SOFT, "ls")


def stat_head(d, n, a, dy):
    text(d, (W // 2, 250 + dy), f"STAT {n}", A(120), WHITE, "mm")
    for i in range(3):
        cx = W // 2 - 70 + i * 70
        d.ellipse((cx - 16, 340 - 16, cx + 16, 340 + 16), fill=NEON if i < n else (70, 71, 80))


def clue_card(img, lt, label, big, sub, tag=None, tag_at=1.6):
    x0 = slide(lt, 0.3, 900)
    d = glow_rect(img, (70 + x0, 410, W - 70 + x0, 840))
    text(d, (W // 2 + x0, 470), label, M(34, 800), SOFT, "mm")
    punch(d, (W // 2 + x0, 620), big, 190, lt, 0.5, NEON)
    text(d, (W // 2 + x0, 770), sub, M(42, 800), WHITE, "mm")
    if tag and lt > tag_at:
        pill(d, W // 2, 900, tag, 40, fg=INK, bgc=WHITE, anchor="m")
    return ImageDraw.Draw(img)



def ripples(img, lt, cx=W - 250, cy=1180):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    for k in range(7):
        r = (lt * 120 + k * 190) % 1330
        a = int(26 * (1 - r / 1330))
        od.ellipse((cx - r, cy - r * 0.55, cx + r, cy + r * 0.55), outline=NEON + (a,), width=5)
    img.paste(ov, (0, 0), ov)
    return ImageDraw.Draw(img)


def side_mystery(img, lt, height=760):
    s = silhouette(height)
    x = SIL_CX - s.width // 2; y = H - 230 - s.height
    img.paste(s, (x, y), s)
    d = ImageDraw.Draw(img)
    pulse = 1 + 0.05 * math.sin(lt * 6)
    text(d, (SIL_CX, y + int(s.height * 0.3)), "?", A(int(170 * pulse)), NEON, "mm", stroke=6, sfill=INK)
    fade = Image.new("RGBA", (W, 300), (0, 0, 0, 0)); fd = ImageDraw.Draw(fade)
    for i in range(300): fd.line((0, i, W, i), fill=CHAR2 + (int(255 * min(1, i / 220)),))
    img.paste(fade, (0, H - 230 - 220), fade)
    return ImageDraw.Draw(img)


def shot_head(d, n, dy):
    pill(d, 90, 250 + dy, f"SHOT {n}/3", 52, fg=INK, bgc=NEON, anchor="l")
    for i in range(3):
        cx = W - 300 + i * 80
        if i < n:
            d.ellipse((cx - 26, 250 - 26, cx + 26, 250 + 26), fill=(238, 120, 40), outline=INK, width=3)
            d.line((cx - 26, 250, cx + 26, 250), fill=INK, width=3); d.line((cx, 224, cx, 276), fill=INK, width=3)
        else:
            d.ellipse((cx - 26, 250 - 26, cx + 26, 250 + 26), outline=(80, 86, 98), width=5)


def card(img, lt, label, big, sub):
    x0 = slide(lt, 0.3, 900)
    d = glow_rect(img, (70 + x0, 340, W - 70 + x0, 760), 26)
    text(d, (W // 2 + x0, 398), label, M(34, 800), SOFT, "mm")
    punch(d, (W // 2 + x0, 548), big, 180, lt, 0.5, NEON)
    text(d, (W // 2 + x0, 696), sub, M(40, 800), WHITE, "mm")
    return ImageDraw.Draw(img)


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)
    d = ripples(img, lt)

    if sid == "hook":
        k = min(1.0, back(lt / 0.4))
        text(d, (90, 300 + dy), "GUESS THE", A(int(120 * (0.6 + 0.4 * k))), WHITE, "lm")
        text(d, (90, 450 + dy), "SHOOTER", A(int(170 * (0.6 + 0.4 * k))), NEON, "lm")
        d = side_mystery(img, lt, 1000)
        if lt > 1.0:
            x0 = slide(lt, 1.0, -600)
            pill(d, 90 + x0, 600, "3 STATS · 1 PLAYER", 44, fg=INK, bgc=WHITE, anchor="l")
            text(d, (90 + x0, 700), "No Googling.", M(40, 700), SOFT, "lm")

    elif sid in ("c1", "c2", "c3"):
        n = int(sid[1])
        d = side_mystery(img, lt)
        shot_head(d, n, dy)
        gx, gy = 90, 840
        if sid == "c1":
            d = card(img, lt, "POINTS IN ONE GAME", "60", "...in only 3 quarters (29 min)")
            qs = (("Q1", 17), ("Q2", 23), ("Q3", 20), ("Q4", None))
            for i, (q, p) in enumerate(qs):
                st = 1.2 + i * 0.35
                if lt < st: continue
                y = gy + i * 92
                text(d, (gx, y + 36), q, A(50), SOFT, "lm")
                if p is None:
                    d.rounded_rectangle((gx + 90, y + 8, gx + 520, y + 66), 14, outline=(90, 96, 108), width=4)
                    text(d, (gx + 305, y + 38), "ON THE BENCH", M(32, 800), SOFT, "mm")
                else:
                    w = int(17 * p * min(1, (lt - st) / 0.4))
                    d.rounded_rectangle((gx + 90, y + 8, gx + 90 + max(w, 30), y + 66), 14, fill=NEON)
                    text(d, (gx + 110 + max(w, 30), y + 38), str(p), A(48), WHITE, "lm")
        elif sid == "c2":
            d = card(img, lt, "POINTS IN ONE QUARTER", "37", "NBA record · Jan 23, 2015")
            text(d, (gx, gy + 10), "FG 13/13", A(52), WHITE, "lm")
            text(d, (gx, gy + 190), "3PT 9/9", A(52), WHITE, "lm")
            for i in range(13):
                if lt < 1.2 + i * 0.08: continue
                cx = gx + 28 + (i % 7) * 70; cy = gy + 80 + (i // 7) * 0 + (i // 7) * 0
                cx = gx + 28 + (i % 7) * 68; cy = gy + 75 if i < 7 else gy + 135
                d.ellipse((cx - 24, cy - 24, cx + 24, cy + 24), fill=NEON)
            for i in range(9):
                if lt < 2.4 + i * 0.08: continue
                cx = gx + 28 + (i % 7) * 68; cy = gy + 255 if i < 7 else gy + 315
                d.ellipse((cx - 24, cy - 24, cx + 24, cy + 24), fill=(238, 120, 40))
        else:
            d = card(img, lt, "THREES IN ONE GAME", "14", "NBA record · Oct 29, 2018")
            text(d, (gx, gy + 10), "14 MADE / 24 TRIES", A(52), WHITE, "lm")
            for i in range(24):
                st = 1.2 + i * 0.07
                if lt < st: continue
                cx = gx + 28 + (i % 8) * 64; cy = gy + 85 + (i // 8) * 64
                if i < 14: d.ellipse((cx - 24, cy - 24, cx + 24, cy + 24), fill=NEON)
                else: d.ellipse((cx - 22, cy - 22, cx + 22, cy + 22), outline=(90, 96, 108), width=4)
        countdown(d, lt, 0.6, y=1300)

    elif sid == "count":
        d = side_mystery(img, lt)
        text(d, (90, 300 + dy), "LOCK IT", A(150), WHITE, "lm")
        text(d, (90, 450 + dy), "IN...", A(150), NEON, "lm")
        nn = max(1, 3 - int(lt))
        kk = back((lt % 1.0) / 0.3)
        d.ellipse((90, 600, 470, 980), fill=PANEL, outline=NEON, width=12)
        text(d, (280, 790), str(nn), A(int(260 * min(1.1, 0.5 + 0.5 * kk))), NEON, "mm")

    elif sid == "reveal":
        c = load_cut(CUT, 1120)
        nice_sticker(img, c, (W - c.width) // 2 + 30, H - 230 - c.height + 60, NEON)
        fade = Image.new("RGBA", (W, 300), (0, 0, 0, 0)); fd = ImageDraw.Draw(fade)
        for i in range(300): fd.line((0, i, W, i), fill=CHAR2 + (int(255 * min(1, i / 220)),))
        img.paste(fade, (0, H - 230 - 220), fade)
        d = ImageDraw.Draw(img)
        fk.stamp(img, "KLAY THOMPSON!", W // 2, 290, lt, 0.05, NEON, 104, -4, fill=INK)
        d = ImageDraw.Draw(img)
        if lt > 0.9: pill(d, 70, 560, "4x NBA CHAMPION", 40, fg=INK, bgc=WHITE, anchor="l")
        if lt > 1.6: pill(d, 70, 650, "SPLASH BROTHER", 40, fg=INK, bgc=NEON, anchor="l")

    elif sid == "take":
        fk.polaroid(img, v, "k_gsw", W // 2 + 190, 1170, 380, 440, 4, prog, back((lt - 0.2) / 0.35))
        x0 = slide(lt, 0.1, 900)
        d = glow_rect(img, (60 + x0, 200, W - 60 + x0, 880), 30)
        d.rounded_rectangle((100 + x0, 240, 430 + x0, 335), 16, fill=NEON)
        text(d, (265 + x0, 288), "THE TAKE:", A(66), INK, "mm")
        text(d, (100 + x0, 400), "CURRY = GREATEST SHOOTER.", A(62), WHITE, "lm")
        text(d, (100 + x0, 485), "KLAY = GREATEST", A(84), NEON, "lm")
        text(d, (100 + x0, 580), "HEAT CHECK EVER.", A(84), NEON, "lm")
        rows = (("PTS IN A QUARTER", "37 · RECORD"), ("3s IN A GAME", "14 · RECORD"))
        for k, (lab, val) in enumerate(rows):
            if lt < 1.8 + k * 0.7: continue
            cx = 100 + x0 + k * 450
            d.rounded_rectangle((cx, 650, cx + 410, 770), 18, fill=(14, 16, 20), outline=NEON, width=4)
            text(d, (cx + 24, 682), lab, M(28, 800), SOFT, "lm")
            text(d, (cx + 24, 734), val, A(56), NEON, "lm")
        if lt > 3.6:
            text(d, (100 + x0, 830), "Nobody gets hotter, faster. Both records still stand.", M(32, 700), SOFT, "lm")

    elif sid == "outro":
        text(d, (W // 2, 260 + dy), "WHICH STAT", A(130), WHITE, "mm")
        text(d, (W // 2, 390 + dy), "GAVE IT AWAY?", A(130), NEON, "mm")
        rows = [("1", "60 points in 3 quarters"), ("2", "37 in one quarter"), ("3", "14 threes in one game")]
        for i, (nn, s) in enumerate(rows):
            st = 0.2 + i * 0.25
            if lt < st: continue
            y = 500 + i * 150; x0 = slide(lt, st, -700)
            d.rounded_rectangle((90 + x0, y, W - 90 + x0, y + 124), 24, fill=PANEL)
            d.ellipse((120 + x0, y + 22, 200 + x0, y + 102), fill=NEON)
            text(d, (160 + x0, y + 64), nn, A(52), INK, "mm")
            text(d, (240 + x0, y + 62), s, M(46, 800), WHITE, "lm")
        if lt > 1.2:
            pill(d, W // 2, 1040, "Comment 1, 2 or 3 · Follow @sportssauce", 38, fg=INK, bgc=WHITE, anchor="m")

    draw_credits(ImageDraw.Draw(img), sid)
