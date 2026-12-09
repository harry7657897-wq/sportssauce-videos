"""Guess the NFL Player from 3 stats: Emmitt Smith — charcoal + electric Cowboys blue, yard-line backdrop, silhouette, countdown bars, silent."""
import os, json as _json
import ss2
import ep_fake3 as fk
from cutouts import load_cut, nice_sticker as _ns

HERE = os.path.dirname(os.path.abspath(__file__))
CHAR1 = (34, 35, 40); CHAR2 = (14, 14, 17); NEON = (30, 144, 255); WHITE = (255, 255, 255)
INK = (12, 12, 14); SOFT = (170, 172, 182); PANEL = (46, 47, 54)
ss2.TH.clear()
ss2.set_theme(style="dark", dots=(0, 0, 0), logo=NEON, card=PANEL, neg=NEON, music="beat", bg1=CHAR1, bg2=CHAR2,
              acc=NEON, white=WHITE, ink=INK, grey=SOFT, bar=NEON, handle=WHITE, src=(140, 142, 152),
              credit_size=18, jersey_alpha=0, music_level=0.35, sfx_level=0.3,
              font_head=f"{HERE}/fonts/Anton.ttf", font_body=f"{HERE}/fonts/Montserrat.ttf")
from ss2 import *
from PIL import Image, ImageDraw, ImageFilter

NAME = "guessemmitt"
DATE = ""
JERSEY = ""
SOURCE = "Stats: NFL.com · Pro Football HOF · DallasCowboys.com · StatMuse"
fk.FOCUS.update({"emmitt_a": (0.45, 0.3)})
GAP = {}


def nice_sticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return _ns(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); _ns(c, layer, x, y, shadow); img.paste(c, (0, 0), c)


SCENES = [
    ("hook", "", "Guess the NFL legend from 3 stats."),
    ("c1", "", "Stat 1: 4 NFL rushing titles in 5 seasons."),
    ("c2", "", "Stat 2: rushing title, NFL MVP and Super Bowl MVP in one season. Nobody else ever did it."),
    ("c3", "", "Stat 3: 18,355 career rushing yards. The most in NFL history."),
    ("count", "", "Lock it in..."),
    ("reveal", "", "It's Emmitt Smith!"),
    ("take", "", "The take: 1993 Emmitt is the greatest running back season ever."),
    ("outro", "", "Which stat gave it away? Comment 1, 2 or 3."),
]
DUR = {"hook": 3.6, "c1": 6.0, "c2": 6.0, "c3": 6.2, "count": 3.2, "reveal": 5.0, "take": 7.6, "outro": 4.6}
CLUE_T = 4.6  # countdown bar length per clue

CUES = [("hook", "boom", 0.1), ("hook", "whoosh", 1.0)]
for c in ("c1", "c2", "c3"):
    CUES += [(c, "whoosh", 0.05), (c, "boom", 0.55)] + [(c, "tick", 1.0 + i) for i in range(5)]
CUES += [("c2", "tick", 2.2), ("c3", "crowd", 2.4)]
CUES += [("count", "tick", 0.1), ("count", "tick", 1.1), ("count", "tick", 2.1), ("count", "riser", 1.6)]
CUES += [("reveal", "boom", 0.05), ("reveal", "crowd", 0.25), ("take", "whoosh", 0.1), ("outro", "tick", 0.4)]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["emmitt_b"], "c1": ["emmitt_b"], "c2": ["emmitt_b"], "c3": ["emmitt_b"], "count": ["emmitt_b"],
                "reveal": ["emmitt_b"], "take": ["emmitt_a"]}


def credit_line(sid): return ""


def draw_credits(d, sid):
    names = [PHOTO_CREDITS[s] for s in SCENE_PHOTOS.get(sid, [])]
    if names:
        text(d, (W // 2, 1690), "Photo: " + " · ".join(names) + ", via Wikimedia Commons", M(24, 600), SOFT, "mm")


CUT = f"{HERE}/photos_{NAME}/_emmitt_b_cut.png"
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


def yard_lines(img, lt):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    off = int(lt * 18) % 160
    for k in range(-1, 14):
        y = 120 + k * 160 + off
        od.line((0, y, W, y), fill=(255, 255, 255, 14), width=4)
        for xx in (150, W - 150):
            od.line((xx - 18, y + 80, xx + 18, y + 80), fill=(255, 255, 255, 12), width=3)
    img.paste(ov, (0, 0), ov)
    return ImageDraw.Draw(img)


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)
    d = yard_lines(img, lt)

    if sid == "hook":
        k = min(1.0, back(lt / 0.4))
        text(d, (W // 2, 260 + dy), "GUESS THE", A(int(110 * (0.6 + 0.4 * k))), WHITE, "mm")
        text(d, (W // 2, 410 + dy), "NFL LEGEND", A(int(150 * (0.6 + 0.4 * k))), NEON, "mm")
        d = mystery(img, 1000, W // 2, lt)
        if lt > 1.0:
            x0 = slide(lt, 1.0, 600)
            pill(d, W // 2 + x0, 540, "3 STATS · 1 PLAYER", 46, fg=INK, bgc=WHITE, anchor="m")

    elif sid in ("c1", "c2", "c3"):
        n = int(sid[1])
        d = mystery(img, 760, W // 2, lt)
        stat_head(d, n, a, dy)
        if sid == "c1":
            d = clue_card(img, lt, "RUSHING TITLES", "4 IN 5", "seasons as the NFL's top rusher", "1991 · 1992 · 1993 · 1995", 2.2)
        elif sid == "c2":
            d = clue_card(img, lt, "ONE SEASON · 1993", "3 IN 1", "rushing title + MVP + SB MVP", "THE ONLY PLAYER EVER", 2.0)
        else:
            d = clue_card(img, lt, "CAREER RUSHING YARDS", "18,355", "the most in NFL history", "STILL THE NFL RECORD", 2.2)
        countdown(d, lt, 0.6)

    elif sid == "count":
        d = mystery(img, 760, W // 2, lt)
        text(d, (W // 2, 260 + dy), "LOCK IT IN", A(140), WHITE, "mm")
        nn = max(1, 3 - int(lt))
        kk = back((lt % 1.0) / 0.3)
        d.ellipse((W // 2 - 190, 400, W // 2 + 190, 780), fill=PANEL, outline=NEON, width=12)
        text(d, (W // 2, 590), str(nn), A(int(260 * min(1.1, 0.5 + 0.5 * kk))), NEON, "mm")

    elif sid == "reveal":
        c = load_cut(CUT, 1000)
        nice_sticker(img, c, (W - c.width) // 2, H - 230 - c.height + 60, NEON)
        fade = Image.new("RGBA", (W, 300), (0, 0, 0, 0)); fd = ImageDraw.Draw(fade)
        for i in range(300): fd.line((0, i, W, i), fill=CHAR2 + (int(255 * min(1, i / 220)),))
        img.paste(fade, (0, H - 230 - 220), fade)
        d = ImageDraw.Draw(img)
        fk.stamp(img, "EMMITT SMITH!", W // 2, 300, lt, 0.05, NEON, 104, -4, fill=INK)
        d = ImageDraw.Draw(img)
        if lt > 0.9:
            pill(d, W // 2, 470, "COWBOYS LEGEND · No. 22", 42, fg=INK, bgc=WHITE, anchor="m")
        if lt > 1.6:
            pill(d, W // 2, 550, "1993 NFL MVP", 36, fg=WHITE, bgc=NEON, anchor="m")

    elif sid == "take":
        fk.polaroid(img, v, "emmitt_a", W // 2 + 160, 1130, 380, 460, 4, prog, back((lt - 0.2) / 0.35))
        x0 = slide(lt, 0.1, 900)
        d = glow_rect(img, (60 + x0, 210, W - 60 + x0, 830), 30)
        d.rounded_rectangle((100 + x0, 250, 430 + x0, 345), 16, fill=NEON)
        text(d, (265 + x0, 298), "THE TAKE:", A(66), INK, "mm")
        text(d, (100 + x0, 420), "1993 EMMITT IS THE BEST", A(74), WHITE, "lm")
        text(d, (100 + x0, 510), "RB SEASON EVER.", A(96), NEON, "lm")
        if lt > 1.6:
            # record chips: without him vs with him
            for k, (lab, rec, col) in enumerate((("WITHOUT HIM", "0-2", (255, 88, 88)), ("WITH HIM", "12-2", NEON))):
                if lt < 1.6 + k * 0.7: continue
                cx = 100 + x0 + k * 450
                d.rounded_rectangle((cx, 580, cx + 410, 700), 18, fill=(30, 31, 36), outline=col, width=4)
                text(d, (cx + 24, 612), lab, M(28, 800), SOFT, "lm")
                text(d, (cx + 24, 664), rec, A(64), col, "lm")
        if lt > 3.4:
            text(d, (100 + x0, 765), "Held out 2 games. Then won it all.", M(38, 700), SOFT, "lm")
        if lt > 4.6:
            pill(d, 330, 1060, "SUPER BOWL XXVIII MVP", 34, fg=INK, bgc=WHITE, anchor="m")

    elif sid == "outro":
        text(d, (W // 2, 260 + dy), "WHICH STAT", A(130), WHITE, "mm")
        text(d, (W // 2, 390 + dy), "GAVE IT AWAY?", A(130), NEON, "mm")
        rows = [("1", "4 rushing titles in 5 years"), ("2", "Title + MVP + SB MVP"), ("3", "18,355 rushing yards")]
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
