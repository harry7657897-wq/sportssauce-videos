"""Guess the NFL Player from 3 stats: Myles Garrett — charcoal + neon orange, radar-sweep backdrop, right-of-centre silhouette, top countdown bar, silent."""
import os, json as _json
import ss2
import ep_fake3 as fk
from cutouts import load_cut, nice_sticker as _ns

HERE = os.path.dirname(os.path.abspath(__file__))
CHAR1 = (34, 34, 38); CHAR2 = (12, 12, 15); NEON = (255, 106, 26); WHITE = (255, 255, 255)
INK = (12, 12, 14); SOFT = (170, 172, 182); PANEL = (46, 47, 54)
ss2.TH.clear()
ss2.set_theme(style="dark", dots=(0, 0, 0), logo=NEON, card=PANEL, neg=NEON, music="beat", bg1=CHAR1, bg2=CHAR2,
              acc=NEON, white=WHITE, ink=INK, grey=SOFT, bar=NEON, handle=WHITE, src=(140, 142, 152),
              credit_size=18, jersey_alpha=0, music_level=0.35, sfx_level=0.3,
              font_head=f"{HERE}/fonts/Anton.ttf", font_body=f"{HERE}/fonts/Montserrat.ttf")
from ss2 import *
from PIL import Image, ImageDraw, ImageFilter

NAME = "guessgarrett"
DATE = ""
JERSEY = ""
SOURCE = "Stats: NFL.com · CBS Sports · ESPN · NBC Sports"
fk.FOCUS.update({"garrett_a": (0.45, 0.3)})
GAP = {}


def nice_sticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return _ns(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); _ns(c, layer, x, y, shadow); img.paste(c, (0, 0), c)


SCENES = [
    ("hook", "", "Can you name this NFL sack king in 3 stats?"),
    ("c1", "", "Stat 1: the No. 1 overall pick in the 2017 draft."),
    ("c2", "", "Stat 2: 2 Defensive Player of the Year awards. The second one was unanimous."),
    ("c3", "", "Stat 3: 23 sacks in one season. The NFL record."),
    ("count", "", "Lock it in..."),
    ("reveal", "", "It's Myles Garrett!"),
    ("take", "", "The take: nobody touches 23 sacks this decade."),
    ("outro", "", "Which clue gave it away? Comment 1, 2 or 3."),
]
DUR = {"hook": 3.6, "c1": 6.0, "c2": 6.0, "c3": 6.2, "count": 3.2, "reveal": 5.0, "take": 8.0, "outro": 4.6}
CLUE_T = 4.6  # countdown bar length per clue

CUES = [("hook", "boom", 0.1), ("hook", "whoosh", 1.0)]
for c in ("c1", "c2", "c3"):
    CUES += [(c, "whoosh", 0.05), (c, "boom", 0.55)] + [(c, "tick", 1.0 + i) for i in range(5)]
CUES += [("c2", "tick", 2.2), ("c3", "crowd", 2.4)]
CUES += [("count", "tick", 0.1), ("count", "tick", 1.1), ("count", "tick", 2.1), ("count", "riser", 1.6)]
CUES += [("reveal", "boom", 0.05), ("reveal", "crowd", 0.25), ("take", "whoosh", 0.1), ("outro", "tick", 0.4)]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["garrett_e"], "c1": ["garrett_e"], "c2": ["garrett_e"], "c3": ["garrett_e"], "count": ["garrett_e"],
                "reveal": ["garrett_e"], "take": ["garrett_a"]}


def credit_line(sid): return ""


def draw_credits(d, sid):
    names = [PHOTO_CREDITS[s] for s in SCENE_PHOTOS.get(sid, [])]
    if names:
        text(d, (W // 2, 1690), "Photo: " + " · ".join(names) + ", via Wikimedia Commons", M(24, 600), SOFT, "mm")


CUT = f"{HERE}/photos_{NAME}/_garrett_e_cut.png"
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
    x = cx - s.width // 2; y = H - 230 - s.height
    img.paste(s, (x, y), s)
    d = ImageDraw.Draw(img)
    pulse = 1 + 0.05 * math.sin(lt * 6)
    text(d, (cx - 20, y + int(s.height * 0.22)), "?", A(int(220 * pulse)), NEON, "mm", stroke=6, sfill=INK)
    fade = Image.new("RGBA", (W, 420), (0, 0, 0, 0)); fd = ImageDraw.Draw(fade)
    for i in range(420):
        fd.line((0, i, W, i), fill=CHAR2 + (int(255 * min(1, i / 300)),))
    img.paste(fade, (0, H - 230 - 300), fade)
    return ImageDraw.Draw(img)


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def countdown(d, lt, st, y=362):
    # segmented bar (10 blocks) under the clue header
    k = max(0.0, min(1.0, (lt - st) / CLUE_T))
    n = 10; gap = 10; x1 = W - 170; bw = (x1 - 80 - gap * (n - 1)) / n
    left = int(round(n * (1 - k)))
    for i in range(n):
        x = 80 + i * (bw + gap)
        d.rectangle((x, y, x + bw, y + 20), fill=NEON if i < left else (62, 62, 70))
    secs = max(0, int(math.ceil(CLUE_T * (1 - k))))
    text(d, (W - 80, y + 10), f"{secs}s", A(48), WHITE, "rm")


def stat_head(d, n, a, dy):
    d.rectangle((70, 230 + dy, 70 + 14, 330 + dy), fill=NEON)
    text(d, (110, 280 + dy), f"CLUE {n}", A(112), WHITE, "lm")
    text(d, (W - 80, 280 + dy), f"{n}/3", A(80), NEON, "rm")


def clue_card(img, lt, label, big, sub, tag=None, tag_at=1.6):
    x0 = slide(lt, 0.3, -900)
    d = ImageDraw.Draw(img)
    # left-aligned slab with a thick neon left edge
    d.rectangle((60 + x0, 420, W - 60 + x0, 850), fill=PANEL)
    d.rectangle((60 + x0, 420, 84 + x0, 850), fill=NEON)
    text(d, (120 + x0, 475), label, M(34, 800), SOFT, "lm")
    punch(d, (120 + x0, 630), big, 180, lt, 0.5, NEON, anchor="lm")
    text(d, (120 + x0, 790), sub, M(40, 800), WHITE, "lm")
    if tag and lt > tag_at:
        pill(d, 80, 915, tag, 38, fg=INK, bgc=WHITE, anchor="l")
    return ImageDraw.Draw(img)


def radar(img, lt):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    cx, cy = W - 120, H - 420
    for r in range(160, 2200, 170):
        od.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(255, 106, 26, 16), width=3)
    ang = (lt * 70) % 360
    for k in range(18):
        a0 = math.radians(ang - k * 2)
        x1 = cx + 2300 * math.cos(a0); y1 = cy + 2300 * math.sin(a0)
        od.line((cx, cy, x1, y1), fill=(255, 106, 26, max(0, 30 - k * 2)), width=8)
    img.paste(ov, (0, 0), ov)
    return ImageDraw.Draw(img)


SIL_X = W // 2 + 150


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)
    d = radar(img, lt)

    if sid == "hook":
        k = min(1.0, back(lt / 0.4))
        text(d, (80, 250 + dy), "NAME THIS", A(int(120 * (0.6 + 0.4 * k))), WHITE, "lm")
        text(d, (80, 400 + dy), "SACK KING", A(int(170 * (0.6 + 0.4 * k))), NEON, "lm")
        d = mystery(img, 1000, SIL_X, lt)
        if lt > 1.0:
            x0 = slide(lt, 1.0, -700)
            pill(d, 80 + x0, 540, "3 CLUES · 5 SECONDS EACH", 44, fg=INK, bgc=WHITE, anchor="l")

    elif sid in ("c1", "c2", "c3"):
        n = int(sid[1])
        d = mystery(img, 680, SIL_X, lt)
        stat_head(d, n, a, dy)
        if sid == "c1":
            d = clue_card(img, lt, "DRAFT POSITION", "No. 1", "overall pick, 2017 NFL Draft", "EASY? KEEP GOING", 2.2)
        elif sid == "c2":
            d = clue_card(img, lt, "DEFENSIVE PLAYER OF THE YEAR", "2x", "2023 + 2025", "2025 VOTE: UNANIMOUS", 2.0)
        else:
            d = clue_card(img, lt, "SACKS IN ONE SEASON (2025)", "23", "the NFL single-season record", "OLD RECORD: 22.5 (STRAHAN, WATT)", 2.2)
        countdown(d, lt, 0.6)

    elif sid == "count":
        d = mystery(img, 760, SIL_X, lt)
        text(d, (80, 270 + dy), "LOCK IT IN", A(140), WHITE, "lm")
        nn = max(1, 3 - int(lt))
        kk = back((lt % 1.0) / 0.3)
        d.rectangle((80, 400, 460, 780), fill=PANEL, outline=NEON, width=12)
        text(d, (270, 590), str(nn), A(int(260 * min(1.1, 0.5 + 0.5 * kk))), NEON, "mm")

    elif sid == "reveal":
        c = load_cut(CUT, 1060)
        nice_sticker(img, c, SIL_X - c.width // 2 - 40, H - 230 - c.height + 80, NEON)
        fade = Image.new("RGBA", (W, 300), (0, 0, 0, 0)); fd = ImageDraw.Draw(fade)
        for i in range(300): fd.line((0, i, W, i), fill=CHAR2 + (int(255 * min(1, i / 220)),))
        img.paste(fade, (0, H - 230 - 220), fade)
        d = ImageDraw.Draw(img)
        fk.stamp(img, "MYLES GARRETT!", W // 2, 290, lt, 0.05, NEON, 104, -3, fill=INK)
        d = ImageDraw.Draw(img)
        if lt > 0.9:
            pill(d, 70, 520, "NOW WITH THE RAMS", 40, fg=INK, bgc=WHITE, anchor="l")
        if lt > 1.6:
            pill(d, 70, 610, "RECORD SET WITH THE BROWNS", 36, fg=INK, bgc=NEON, anchor="l")

    elif sid == "take":
        fk.polaroid(img, v, "garrett_a", W // 2 + 190, 1160, 400, 480, -4, prog, back((lt - 0.2) / 0.35))
        x0 = slide(lt, 0.1, -900)
        d = ImageDraw.Draw(img)
        d.rectangle((60 + x0, 200, W - 60 + x0, 870), fill=PANEL)
        d.rectangle((60 + x0, 200, W - 60 + x0, 214), fill=NEON)
        d.rectangle((100 + x0, 250, 430 + x0, 345), fill=NEON)
        text(d, (265 + x0, 298), "THE TAKE:", A(66), INK, "mm")
        text(d, (100 + x0, 420), "NOBODY TOUCHES 23", A(84), WHITE, "lm")
        text(d, (100 + x0, 520), "THIS DECADE.", A(108), NEON, "lm")
        rows = (("BEFORE 2025", "22.5 = THE MAX", WHITE), ("2026 LEADER", "13.5 SO FAR", NEON))
        for k, (lab, val, col) in enumerate(rows):
            if lt < 1.6 + k * 0.7: continue
            cx = 100 + x0 + k * 450
            d.rectangle((cx, 590, cx + 410, 710), fill=(22, 22, 26), outline=col, width=4)
            text(d, (cx + 24, 622), lab, M(28, 800), SOFT, "lm")
            text(d, (cx + 24, 674), val, A(56), col, "lm")
        if lt > 3.4:
            text(d, (100 + x0, 770), "Sacks have been official since 1982.", M(36, 700), SOFT, "lm")
            text(d, (100 + x0, 820), "Only Strahan and Watt had even hit 22.5.", M(36, 700), SOFT, "lm")

    elif sid == "outro":
        text(d, (80, 260 + dy), "WHEN DID", A(130), WHITE, "lm")
        text(d, (80, 390 + dy), "YOU GET IT?", A(130), NEON, "lm")
        rows = [("1", "No. 1 overall pick"), ("2", "2x DPOY"), ("3", "23-sack season")]
        for i, (nn, s_) in enumerate(rows):
            st = 0.2 + i * 0.25
            if lt < st: continue
            y = 500 + i * 150; x0 = slide(lt, st, 700)
            d.rectangle((90 + x0, y, W - 90 + x0, y + 124), fill=PANEL)
            d.rectangle((90 + x0, y, 200 + x0, y + 124), fill=NEON)
            text(d, (145 + x0, y + 64), nn, A(60), INK, "mm")
            text(d, (240 + x0, y + 62), s_, M(46, 800), WHITE, "lm")
        if lt > 1.2:
            pill(d, W // 2, 1040, "Comment 1, 2 or 3 · Follow @sportssauce", 38, fg=INK, bgc=WHITE, anchor="m")

    draw_credits(ImageDraw.Draw(img), sid)
