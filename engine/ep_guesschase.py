"""Guess the NFL Player from 3 stats: Ja'Marr Chase — charcoal + neon ice-cyan, drifting tiger-stripe backdrop, LEFT silhouette, ring-timer countdown, silent."""
import os, json as _json
import ss2
import ep_fake3 as fk
from cutouts import load_cut, nice_sticker as _ns

HERE = os.path.dirname(os.path.abspath(__file__))
CHAR1 = (30, 32, 38); CHAR2 = (10, 11, 15); NEON = (0, 226, 255); WHITE = (255, 255, 255)
INK = (8, 12, 16); SOFT = (168, 176, 188); PANEL = (40, 44, 54)
ss2.TH.clear()
ss2.set_theme(style="dark", dots=(0, 0, 0), logo=NEON, card=PANEL, neg=NEON, music="beat", bg1=CHAR1, bg2=CHAR2,
              acc=NEON, white=WHITE, ink=INK, grey=SOFT, bar=NEON, handle=WHITE, src=(140, 146, 158),
              credit_size=18, jersey_alpha=0, music_level=0.35, sfx_level=0.3,
              font_head=f"{HERE}/fonts/Anton.ttf", font_body=f"{HERE}/fonts/Montserrat.ttf")
from ss2 import *
from PIL import Image, ImageDraw, ImageFilter

NAME = "guesschase"
DATE = ""
JERSEY = ""
SOURCE = "Stats: NFL.com · SI · LSUsports.net · NBC Sports · Bengals.com"
fk.FOCUS.update({"chase_a": (0.45, 0.25)})
GAP = {}


def nice_sticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return _ns(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); _ns(c, layer, x, y, shadow); img.paste(c, (0, 0), c)


SCENES = [
    ("hook", "", "Only real NFL fans get this one in 3 stats."),
    ("c1", "", "Stat 1: 1,780 receiving yards and 20 TDs in one college season. National champion."),
    ("c2", "", "Stat 2: 266 receiving yards in one game. As a rookie. The NFL rookie record."),
    ("c3", "", "Stat 3: led the NFL in catches, yards AND touchdowns. The triple crown."),
    ("count", "", "Final answer?"),
    ("reveal", "", "It's Ja'Marr Chase!"),
    ("take", "", "The take: he's the best receiver in football right now."),
    ("outro", "", "Which clue gave it away? Comment 1, 2 or 3."),
]
DUR = {"hook": 3.6, "c1": 6.2, "c2": 6.2, "c3": 6.2, "count": 3.2, "reveal": 5.0, "take": 8.4, "outro": 4.6}
CLUE_T = 4.6

CUES = [("hook", "boom", 0.1), ("hook", "whoosh", 1.0)]
for c in ("c1", "c2", "c3"):
    CUES += [(c, "whoosh", 0.05), (c, "boom", 0.55)] + [(c, "tick", 1.0 + i) for i in range(5)]
CUES += [("c2", "crowd", 2.4)]
CUES += [("count", "tick", 0.1), ("count", "tick", 1.1), ("count", "tick", 2.1), ("count", "riser", 1.6)]
CUES += [("reveal", "boom", 0.05), ("reveal", "crowd", 0.25), ("take", "whoosh", 0.1), ("outro", "tick", 0.4)]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {k: ["chase_a"] for k in ("hook", "c1", "c2", "c3", "count", "reveal", "take")}


def credit_line(sid): return ""


def draw_credits(d, sid):
    names = [PHOTO_CREDITS[s] for s in SCENE_PHOTOS.get(sid, [])]
    if names:
        text(d, (W // 2, 1690), "Photo: " + " · ".join(names) + ", via Wikimedia Commons", M(24, 600), SOFT, "mm")


CUT = f"{HERE}/photos_{NAME}/_chase_a_cut.png"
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
        s = Image.new("RGBA", c.size, (18, 20, 26, 255)); s.putalpha(a)
        L.alpha_composite(s, (pad, pad))
        _sil[key] = L
    return _sil[key]


def mystery(img, height, cx, lt):
    s = silhouette(height)
    x = cx - s.width // 2; y = H - 230 - s.height
    img.paste(s, (x, y), s)
    d = ImageDraw.Draw(img)
    pulse = 1 + 0.05 * math.sin(lt * 6)
    text(d, (cx + 10, y + int(s.height * 0.2)), "?", A(int(220 * pulse)), NEON, "mm", stroke=6, sfill=INK)
    fade = Image.new("RGBA", (W, 420), (0, 0, 0, 0)); fd = ImageDraw.Draw(fade)
    for i in range(420):
        fd.line((0, i, W, i), fill=CHAR2 + (int(255 * min(1, i / 300)),))
    img.paste(fade, (0, H - 230 - 300), fade)
    return ImageDraw.Draw(img)


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def ring_timer(d, lt, st, cx=W - 150, cy=1120, r=95):
    k = max(0.0, min(1.0, (lt - st) / CLUE_T))
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=PANEL)
    d.arc((cx - r, cy - r, cx + r, cy + r), 0, 360, fill=(62, 66, 78), width=16)
    if k < 1:
        d.arc((cx - r, cy - r, cx + r, cy + r), -90 + 360 * k, 270, fill=NEON, width=16)
    secs = max(0, int(math.ceil(CLUE_T * (1 - k))))
    text(d, (cx, cy - 6), str(secs), A(92), WHITE if secs > 1 else NEON, "mm")
    text(d, (cx, cy + r + 34), "SECONDS", M(26, 800), SOFT, "mm")


def stat_head(d, n, dy):
    text(d, (W - 80, 285 + dy), f"STAT {n}", A(112), WHITE, "rm")
    for i in range(3):
        x = 80 + i * 70
        d.ellipse((x, 260 + dy, x + 48, 308 + dy), fill=NEON if i < n else (62, 66, 78))


def clue_card(img, lt, label, big, sub, tag=None, tag_at=1.6, bigsize=180):
    x0 = slide(lt, 0.3, 900)
    d = ImageDraw.Draw(img)
    # right-aligned slab with a neon right edge and cut corner
    d.polygon([(60 + x0, 420), (W - 60 + x0, 420), (W - 60 + x0, 850), (130 + x0, 850), (60 + x0, 780)], fill=PANEL)
    d.rectangle((W - 84 + x0, 420, W - 60 + x0, 850), fill=NEON)
    text(d, (W - 120 + x0, 475), label, M(34, 800), SOFT, "rm")
    punch(d, (W - 120 + x0, 630), big, bigsize, lt, 0.5, NEON, anchor="rm")
    text(d, (W - 120 + x0, 790), sub, M(38, 800), WHITE, "rm")
    if tag and lt > tag_at:
        pill(d, W - 80, 915, tag, 36, fg=INK, bgc=WHITE, anchor="r")
    return ImageDraw.Draw(img)


def stripes(img, lt):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    off = (lt * 40) % 260
    for k in range(-4, 14):
        x = k * 260 + off
        pts = [(x, 0), (x + 70, 0), (x - 320, H), (x - 420, H)]
        od.polygon(pts, fill=(0, 226, 255, 10))
        od.polygon([(x + 130, 0), (x + 150, 0), (x - 230, H), (x - 260, H)], fill=(0, 226, 255, 7))
    img.paste(ov, (0, 0), ov)
    return ImageDraw.Draw(img)


SIL_X = W // 2 - 170


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)
    d = stripes(img, lt)

    if sid == "hook":
        k = min(1.0, back(lt / 0.4))
        text(d, (W - 80, 250 + dy), "GUESS THE", A(int(120 * (0.6 + 0.4 * k))), WHITE, "rm")
        text(d, (W - 80, 400 + dy), "RECEIVER", A(int(170 * (0.6 + 0.4 * k))), NEON, "rm")
        d = mystery(img, 1000, SIL_X, lt)
        if lt > 1.0:
            x0 = slide(lt, 1.0, 700)
            pill(d, W - 80 + x0, 540, "3 STATS · 5 SECONDS EACH", 44, fg=INK, bgc=WHITE, anchor="r")

    elif sid in ("c1", "c2", "c3"):
        n = int(sid[1])
        d = mystery(img, 680, SIL_X, lt)
        stat_head(d, n, dy)
        if sid == "c1":
            d = clue_card(img, lt, "ONE COLLEGE SEASON (2019)", "1,780", "receiving yards · 20 TDs · national title", "BILETNIKOFF AWARD WINNER", 2.2)
        elif sid == "c2":
            d = clue_card(img, lt, "ONE GAME AS A ROOKIE (2021)", "266", "receiving yards = NFL rookie record", "OLD RECORD: 255 (1979)", 2.0)
        else:
            d = clue_card(img, lt, "2024: LED THE NFL IN ALL THREE", "127·1,708·17", "catches · yards · touchdowns", "RECEIVING TRIPLE CROWN", 2.2, bigsize=128)
        ring_timer(d, lt, 0.6)

    elif sid == "count":
        d = mystery(img, 760, SIL_X, lt)
        text(d, (W - 80, 270 + dy), "FINAL ANSWER?", A(120), WHITE, "rm")
        nn = max(1, 3 - int(lt))
        kk = back((lt % 1.0) / 0.3)
        cx, cy, r = W - 260, 600, 180
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=PANEL, outline=NEON, width=12)
        text(d, (cx, cy - 10), str(nn), A(int(240 * min(1.1, 0.5 + 0.5 * kk))), NEON, "mm")

    elif sid == "reveal":
        c = load_cut(CUT, 1060)
        nice_sticker(img, c, W // 2 - c.width // 2, H - 230 - c.height + 80, NEON)
        fade = Image.new("RGBA", (W, 300), (0, 0, 0, 0)); fd = ImageDraw.Draw(fade)
        for i in range(300): fd.line((0, i, W, i), fill=CHAR2 + (int(255 * min(1, i / 220)),))
        img.paste(fade, (0, H - 230 - 220), fade)
        d = ImageDraw.Draw(img)
        fk.stamp(img, "JA'MARR CHASE!", W // 2, 290, lt, 0.05, NEON, 104, 3, fill=INK)
        d = ImageDraw.Draw(img)
        if lt > 0.9:
            pill(d, W - 70, 520, "BENGALS WR · LSU 2019 CHAMP", 38, fg=INK, bgc=WHITE, anchor="r")

    elif sid == "take":
        fk.polaroid(img, v, "chase_a", W // 2 - 200, 1170, 400, 480, 4, prog, back((lt - 0.2) / 0.35))
        x0 = slide(lt, 0.1, 900)
        d = ImageDraw.Draw(img)
        d.rectangle((60 + x0, 200, W - 60 + x0, 880), fill=PANEL)
        d.rectangle((60 + x0, 866, W - 60 + x0, 880), fill=NEON)
        d.rectangle((100 + x0, 245, 430 + x0, 340), fill=NEON)
        text(d, (265 + x0, 293), "THE TAKE:", A(66), INK, "mm")
        text(d, (100 + x0, 415), "BEST RECEIVER", A(96), WHITE, "lm")
        text(d, (100 + x0, 520), "IN FOOTBALL. NOW.", A(96), NEON, "lm")
        rows = (("EACH OF FIRST 5 SEASONS", "80+ · 1,000+ · 7+", "CATCHES · YARDS · TDs", NEON),
                ("FIRST-TEAM ALL-PRO", "2024 + 2025", "BACK-TO-BACK", WHITE))
        for k, (lab, val, sub, col) in enumerate(rows):
            if lt < 1.6 + k * 0.8: continue
            y = 590 + k * 0
            cx = 100 + x0 + k * 450
            d.rectangle((cx, 590, cx + 420, 760), fill=(20, 22, 28), outline=col, width=4)
            text(d, (cx + 22, 622), lab, M(26, 800), SOFT, "lm")
            text(d, (cx + 22, 676), val, A(46), col, "lm")
            text(d, (cx + 22, 730), sub, M(26, 800), WHITE, "lm")
        if lt > 3.6:
            text(d, (100 + x0, 815), "Nobody in NFL history had started a career like that.", M(30, 700), SOFT, "lm")

    elif sid == "outro":
        text(d, (W - 80, 260 + dy), "WHEN DID", A(130), WHITE, "rm")
        text(d, (W - 80, 390 + dy), "YOU KNOW?", A(130), NEON, "rm")
        rows = [("1", "1,780 yards at LSU"), ("2", "266-yard rookie game"), ("3", "2024 triple crown")]
        for i, (nn, s_) in enumerate(rows):
            st = 0.2 + i * 0.25
            if lt < st: continue
            y = 500 + i * 150; x0 = slide(lt, st, -700)
            d.rectangle((90 + x0, y, W - 90 + x0, y + 124), fill=PANEL)
            d.rectangle((W - 200 + x0, y, W - 90 + x0, y + 124), fill=NEON)
            text(d, (W - 145 + x0, y + 64), nn, A(60), INK, "mm")
            text(d, (130 + x0, y + 62), s_, M(46, 800), WHITE, "lm")
        if lt > 1.2:
            pill(d, W // 2, 1040, "Comment 1, 2 or 3 · Follow @sportssauce", 38, fg=INK, bgc=WHITE, anchor="m")

    draw_credits(ImageDraw.Draw(img), sid)
