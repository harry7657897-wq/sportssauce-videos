"""Guess the NBA Player from 3 stats: Kawhi Leonard — charcoal + neon MAGENTA with silver accents,
'case file' theme: drifting topographic contour backdrop, EVIDENCE n/3 tag cards pinned top-left,
RIGHT-low silhouette (_kawhi_a_cut2), burning FUSE timer (spark runs along a wire), left-bottom evidence chips,
silent."""
import os, json as _json
import ss2
import ep_fake3 as fk
from cutouts import load_cut, nice_sticker as _ns

HERE = os.path.dirname(os.path.abspath(__file__))
BG1 = (26, 22, 30); BG2 = (10, 9, 12); NEON = (255, 50, 172); SILVER = (206, 210, 222); WHITE = (255, 255, 255)
INK = (14, 10, 16); SOFT = (176, 170, 184); PANEL = (22, 19, 26); SPARK = (255, 214, 120)
ss2.TH.clear()
ss2.set_theme(style="dark", dots=(0, 0, 0), logo=NEON, card=PANEL, neg=NEON, music="beat", bg1=BG1, bg2=BG2,
              acc=NEON, white=WHITE, ink=INK, grey=SOFT, bar=NEON, handle=WHITE, src=(150, 144, 158),
              credit_size=18, jersey_alpha=0, music_level=0.35, sfx_level=0.3,
              font_head=f"{HERE}/fonts/Anton.ttf", font_body=f"{HERE}/fonts/Montserrat.ttf")
from ss2 import *
from PIL import Image, ImageDraw, ImageFilter

NAME = "guesskawhi"
DATE = ""
JERSEY = ""
SOURCE = "Stats: NBA.com · ESPN · CBC · ABC7 · Rotowire"
fk.FOCUS.update({"kawhi_b": (0.68, 0.3), "kawhi_a": (0.5, 0.3)})


def nice_sticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return _ns(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); _ns(c, layer, x, y, shadow); img.paste(c, (0, 0), c)


SCENES = [
    ("hook", "", "Three clues. One NBA legend. Can you name him?"),
    ("c1", "", "Clue 1: Defensive Player of the Year in back-to-back seasons, 2015 and 2016."),
    ("c2", "", "Clue 2: hit the FIRST Game 7 buzzer-beater in NBA history. 41 points, won 92-90."),
    ("c3", "", "Clue 3: Finals MVP with TWO franchises. Only Kareem and LeBron had done that before."),
    ("count", "", "Lock it in."),
    ("reveal", "", "It's Kawhi Leonard!"),
    ("take", "", "The take: healthy Kawhi is the best two-way closer of his era."),
    ("outro", "", "Which clue gave it away? Comment 1, 2 or 3."),
]
DUR = {"hook": 3.8, "c1": 6.4, "c2": 6.6, "c3": 6.6, "count": 3.2, "reveal": 5.0, "take": 8.4, "outro": 4.6}
CLUE_T = 5.0

CUES = [("hook", "boom", 0.1), ("hook", "whoosh", 1.2)]
for c in ("c1", "c2", "c3"):
    CUES += [(c, "whoosh", 0.05), (c, "boom", 0.6)] + [(c, "tick", 1.0 + i) for i in range(5)]
CUES += [("c1", "riser", 1.0), ("c2", "crowd", 2.0), ("c3", "boom", 2.6)]
CUES += [("count", "tick", 0.1), ("count", "tick", 1.1), ("count", "tick", 2.1), ("count", "riser", 1.6)]
CUES += [("reveal", "boom", 0.05), ("reveal", "crowd", 0.25), ("take", "whoosh", 0.1), ("take", "boom", 1.8),
         ("take", "tick", 3.2), ("outro", "tick", 0.4)]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["kawhi_a"], "c1": ["kawhi_a"], "c2": ["kawhi_a"], "c3": ["kawhi_a"],
                "count": ["kawhi_a"], "reveal": ["kawhi_a"], "take": ["kawhi_b"]}


def credit_line(sid): return ""


def draw_credits(d, sid):
    names = [PHOTO_CREDITS[s] for s in SCENE_PHOTOS.get(sid, [])]
    if names:
        text(d, (W // 2, 1690), "Photo: " + " · ".join(names) + ", via Wikimedia Commons", M(24, 600), SOFT, "mm")


CUT = f"{HERE}/photos_{NAME}/_kawhi_a_cut2.png"
_sil = {}


def silhouette(height):
    if height not in _sil:
        c = load_cut(CUT, height)
        a = c.split()[3]
        pad = 40
        L = Image.new("RGBA", (c.width + pad * 2, c.height + pad), (0, 0, 0, 0))
        g = Image.new("RGBA", L.size, NEON + (0,)); ga = Image.new("L", L.size, 0); ga.paste(a, (pad, pad))
        ga = ga.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(18))
        g.putalpha(ga); L = Image.alpha_composite(L, g)
        s = Image.new("RGBA", c.size, (24, 18, 26, 255)); s.putalpha(a)
        L.alpha_composite(s, (pad, pad))
        _sil[height] = L
    return _sil[height]


def floor_fade(img, h=360, top=None):
    fade = Image.new("RGBA", (W, h), (0, 0, 0, 0)); fd = ImageDraw.Draw(fade)
    for i in range(h):
        fd.line((0, i, W, i), fill=BG2 + (int(255 * min(1, i / (h * 0.7))),))
    img.paste(fade, (0, (H - 230 - h + 80) if top is None else top), fade)


def mystery(img, height, lt, cx=W // 2, bottom=H - 330):
    s = silhouette(height)
    x = cx - s.width // 2; y = bottom - s.height
    img.paste(s, (x, y), s)
    floor_fade(img, top=bottom - 260)
    d = ImageDraw.Draw(img)
    pulse = 1 + 0.06 * math.sin(lt * 5)
    text(d, (cx, y + int(s.height * 0.38)), "?", A(int(170 * pulse)), NEON, "mm", stroke=6, sfill=INK)
    return d


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def contours(img, lt):
    """Drifting topographic contour lines (case-file map)."""
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    for k in range(14):
        base = -80 + k * 150
        pts = []
        for x in range(-20, W + 40, 30):
            y = base + 46 * math.sin(x / 170 + k * 0.9 + lt * 0.35) + 22 * math.sin(x / 61 - k + lt * 0.6)
            pts.append((x, y))
        col = (255, 50, 172, 34) if k % 4 == 0 else (200, 200, 220, 16)
        od.line(pts, fill=col, width=3 if k % 4 == 0 else 2)
    img.paste(ov, (0, 0), ov)
    return ImageDraw.Draw(img)


def fuse(d, lt, st, x0=90, x1=W - 90, y=900):
    """Burning fuse timer: unburnt wire ahead of a spark, burnt ash behind."""
    k = max(0.0, min(1.0, (lt - st) / CLUE_T))
    xs = int(x0 + (x1 - x0) * k)
    secs = max(0, int(math.ceil(CLUE_T * (1 - k))))
    pts = [(x, y + 6 * math.sin(x / 22)) for x in range(x0, x1 + 1, 8)]
    d.line(pts, fill=(64, 58, 70), width=10)
    burnt = [p for p in pts if p[0] <= xs]
    if len(burnt) > 1: d.line(burnt, fill=(40, 34, 40), width=6)
    live = [p for p in pts if p[0] >= xs]
    if len(live) > 1: d.line(live, fill=SILVER, width=8)
    sy = y + 6 * math.sin(xs / 22)
    fl = 1 + 0.3 * math.sin(lt * 40)
    for r, col in ((int(30 * fl), (255, 90, 60)), (int(18 * fl), SPARK), (8, WHITE)):
        d.ellipse((xs - r, sy - r, xs + r, sy + r), fill=col)
    for i in range(6):
        ang = lt * 9 + i * 1.05
        rr = 34 + 10 * math.sin(lt * 23 + i)
        d.line((xs, sy, xs + rr * math.cos(ang), sy + rr * math.sin(ang)), fill=SPARK, width=3)
    # bomb-style counter at the end
    d.ellipse((x1 - 50, y - 52, x1 + 50, y + 48), fill=PANEL, outline=NEON if secs > 2 else SPARK, width=6)
    text(d, (x1, y), f"{secs}", A(64), NEON if secs > 2 else SPARK, "mm")


RAIL = [("1", "BACK-TO-BACK DPOY"), ("2", "GAME 7 BUZZER-BEATER"), ("3", "FMVP FOR 2 TEAMS")]


def evidence_chips(d, upto):
    for i in range(upto):
        y = 990 + i * 84
        d.polygon([(70, y), (520, y), (556, y + 33), (520, y + 66), (70, y + 66)], fill=(32, 26, 36), outline=NEON)
        d.ellipse((92, y + 23, 112, y + 43), fill=BG2, outline=SILVER, width=3)
        text(d, (148, y + 34), RAIL[i][0], A(40), NEON, "mm")
        text(d, (182, y + 34), RAIL[i][1], M(24, 800), WHITE, "lm")


def tag_card(img, lt, n, label):
    x0 = slide(lt, 0.2, -1000)
    d = ImageDraw.Draw(img)
    # card with a clipped corner + punched hole, like an evidence tag
    pts = [(60 + x0, 170), (W - 150 + x0, 170), (W - 60 + x0, 260), (W - 60 + x0, 840), (60 + x0, 840)]
    d.polygon(pts, fill=PANEL, outline=NEON)
    d.line(pts + [pts[0]], fill=NEON, width=5)
    d.ellipse((W - 150 + x0, 205, W - 120 + x0, 235), fill=BG2, outline=SILVER, width=4)
    d.line((W - 135 + x0, 205, W - 60 + x0, 120), fill=SILVER, width=3)
    d.rectangle((100 + x0, 205, 470 + x0, 285), fill=NEON)
    text(d, (285 + x0, 247), f"EVIDENCE {n}/3", A(54), INK, "mm")
    text(d, (500 + x0, 247), label, M(28, 800), SOFT, "lm")
    return d, x0


def trophy(d, cx, cy, s, col):
    d.pieslice((cx - 60 * s, cy - 70 * s, cx + 60 * s, cy + 50 * s), 0, 180, fill=col)
    d.rectangle((cx - 60 * s, cy - 70 * s, cx + 60 * s, cy - 10 * s), fill=col)
    d.arc((cx - 92 * s, cy - 66 * s, cx - 40 * s, cy - 6 * s), 90, 270, fill=col, width=int(10 * s))
    d.arc((cx + 40 * s, cy - 66 * s, cx + 92 * s, cy - 6 * s), 270, 90, fill=col, width=int(10 * s))
    d.rectangle((cx - 12 * s, cy + 50 * s, cx + 12 * s, cy + 86 * s), fill=col)
    d.rectangle((cx - 46 * s, cy + 86 * s, cx + 46 * s, cy + 108 * s), fill=col)


def shield(d, cx, cy, s, col, txt):
    pts = [(cx - 80 * s, cy - 90 * s), (cx + 80 * s, cy - 90 * s), (cx + 80 * s, cy + 10 * s), (cx, cy + 100 * s),
           (cx - 80 * s, cy + 10 * s)]
    d.polygon(pts, fill=(10, 8, 12), outline=col)
    d.line(pts + [pts[0]], fill=col, width=int(8 * s))
    text(d, (cx, cy - 32 * s), "DPOY", M(int(30 * s), 900), SOFT, "mm")
    text(d, (cx, cy + 24 * s), txt, A(int(62 * s)), col, "mm")


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)
    d = contours(img, lt)

    if sid == "hook":
        d = mystery(img, 900, lt, cx=W - 330, bottom=H - 320)
        k = min(1.0, back(lt / 0.4))
        for i, (w_, col) in enumerate((("3 CLUES.", WHITE), ("1 LEGEND.", NEON), ("NAME HIM.", WHITE))):
            st = 0.1 + i * 0.35
            if lt < st: continue
            x0 = slide(lt, st, -800)
            text(d, (90 + x0, 300 + i * 160), w_, A(150), col, "lm")
        if lt > 1.4:
            pill(d, 90, 820, "BEFORE EACH FUSE BURNS OUT", 40, fg=INK, bgc=SILVER, anchor="l")

    elif sid in ("c1", "c2", "c3"):
        n = int(sid[1])
        d = mystery(img, 640, lt, cx=W - 250, bottom=H - 330)
        evidence_chips(d, n - 1)
        if sid == "c1":
            d, x0 = tag_card(img, lt, 1, "DEFENSE")
            for i, (yr, st) in enumerate((("2015", 0.6), ("2016", 1.1))):
                if lt < st: continue
                sc = min(1.0, back((lt - st) / 0.3))
                shield(d, 250 + i * 300 + x0, 480, 1.25 * sc, NEON if i else SILVER, yr)
            if lt > 1.7:
                text(d, (760 + x0, 420), "BACK", A(80), WHITE, "lm")
                text(d, (760 + x0, 500), "TO", A(80), NEON, "lm")
                text(d, (760 + x0, 580), "BACK", A(80), WHITE, "lm")
            if lt > 2.3:
                pill(d, 100 + x0, 750, "DEFENSIVE PLAYER OF THE YEAR · 2 IN A ROW", 32, fg=INK, bgc=SILVER, anchor="l")
        elif sid == "c2":
            d, x0 = tag_card(img, lt, 2, "GAME 7 · AT THE BUZZER")
            # scoreboard
            d.rectangle((100 + x0, 330, 980 + x0, 640), fill=(6, 5, 8), outline=(90, 88, 98), width=5)
            text(d, (300 + x0, 375), "HOME", M(30, 900), SOFT, "mm")
            text(d, (780 + x0, 375), "AWAY", M(30, 900), SOFT, "mm")
            home = 92 if lt > 1.6 else 90
            punch(d, (300 + x0, 510), str(home), 170, lt, 1.6 if home == 92 else 0.4, NEON if home == 92 else WHITE)
            punch(d, (780 + x0, 510), "90", 170, lt, 0.4, WHITE)
            clk = "0.0" if lt > 1.6 else f"{max(0.0, 4.2 - (lt - 0.4) * 3.5):.1f}"
            d.rectangle((470 + x0, 450, 610 + x0, 540), fill=(30, 10, 22))
            text(d, (540 + x0, 495), clk, A(56), SPARK, "mm")
            if lt > 1.9:
                text(d, (100 + x0, 700), "the FIRST Game 7 buzzer-beater ever", M(38, 800), WHITE, "lm")
            if lt > 2.4:
                pill(d, 100 + x0, 780, "41 POINTS THAT NIGHT", 34, fg=INK, bgc=SILVER, anchor="l")
        else:
            d, x0 = tag_card(img, lt, 3, "FINALS MVP")
            for i, (lab, st) in enumerate((("TEAM A", 0.6), ("TEAM B", 1.1))):
                if lt < st: continue
                sc = min(1.0, back((lt - st) / 0.3))
                cx = 230 + i * 280 + x0
                trophy(d, cx, 430, 1.15 * sc, SPARK if i else SILVER)
                text(d, (cx, 590), lab, M(30, 900), WHITE, "mm")
            if lt > 1.7:
                text(d, (720 + x0, 400), "2", A(200), NEON, "mm")
                text(d, (720 + x0, 530), "FRANCHISES", M(32, 900), WHITE, "mm")
            if lt > 2.4:
                for j, nm in enumerate(("KAREEM", "LeBRON", "???")):
                    x = 100 + j * 300 + x0
                    d.rectangle((x, 660, x + 270, 730), fill=NEON if j == 2 else (36, 30, 40), outline=NEON, width=3)
                    text(d, (x + 135, 696), nm, A(44), INK if j == 2 else WHITE, "mm")
                text(d, (100 + x0, 790), "Only 3 players ever have done it", M(30, 800), SOFT, "lm")
        fuse(d, lt, 0.6)

    elif sid == "count":
        d = mystery(img, 880, lt, cx=W - 320, bottom=H - 320)
        text(d, (90, 260 + dy), "LOCK IT", A(150), WHITE, "lm")
        text(d, (90, 410 + dy), "IN.", A(150), NEON, "lm")
        nn = max(1, 3 - int(lt))
        kk = back((lt % 1.0) / 0.3)
        cx, cy = 260, 720
        d.ellipse((cx - 160, cy - 160, cx + 160, cy + 160), fill=PANEL, outline=NEON, width=12)
        text(d, (cx, cy + 6), str(nn), A(int(220 * min(1.1, 0.5 + 0.5 * kk))), NEON, "mm")

    elif sid == "reveal":
        c = load_cut(CUT, 1060)
        nice_sticker(img, c, W - c.width + 40, H - 300 - c.height, NEON)
        floor_fade(img, 300, top=H - 520)
        d = ImageDraw.Draw(img)
        fk.stamp(img, "KAWHI LEONARD!", W // 2, 250, lt, 0.05, NEON, 104, 4, fill=INK)
        d = ImageDraw.Draw(img)
        if lt > 0.9:
            pill(d, 70, 430, "2x FINALS MVP · 2x DPOY", 40, fg=INK, bgc=WHITE, anchor="l")
        if lt > 1.6:
            pill(d, 70, 520, "PHOTO: 2019 RAPTORS TITLE RUN", 30, fg=INK, bgc=SILVER, anchor="l")

    elif sid == "take":
        fk.polaroid(img, v, "kawhi_b", W - 280, 1120, 330, 390, -5, prog, back((lt - 0.2) / 0.35))
        d = ImageDraw.Draw(img)
        if lt > 0.6:
            pill(d, 80, 1180, "TORONTO, 2019", 32, fg=INK, bgc=SILVER, anchor="l")
        x0 = slide(lt, 0.1, -1100)
        pts = [(60 + x0, 160), (W - 150 + x0, 160), (W - 60 + x0, 250), (W - 60 + x0, 900), (60 + x0, 900)]
        d.polygon(pts, fill=PANEL)
        d.line(pts + [pts[0]], fill=NEON, width=5)
        d.rectangle((100 + x0, 200, 420 + x0, 290), fill=NEON)
        text(d, (260 + x0, 245), "THE TAKE:", A(62), INK, "mm")
        text(d, (100 + x0, 370), "HEALTHY KAWHI IS THE", A(70), WHITE, "lm")
        text(d, (100 + x0, 455), "BEST TWO-WAY CLOSER", A(70), NEON, "lm")
        text(d, (100 + x0, 540), "OF HIS ERA.", A(70), WHITE, "lm")
        cards = (("DEFENSIVE PLAYER OF YEAR", "2x", NEON), ("FINALS MVP", "2x", SPARK))
        for k, (lab, val, col) in enumerate(cards):
            if lt < 1.6 + k * 0.6: continue
            cx = 100 + k * 450
            d.rectangle((cx, 610, cx + 420, 780), fill=(8, 6, 10), outline=col, width=4)
            text(d, (cx + 24, 645), lab, M(24, 800), SOFT, "lm")
            text(d, (cx + 24, 725), val, A(90), col, "lm")
        if lt > 3.2:
            text(d, (100 + x0, 830), "Stops your best player, then takes the last shot.", M(30, 700), SOFT, "lm")

    elif sid == "outro":
        text(d, (90, 250 + dy), "WHICH CLUE", A(130), WHITE, "lm")
        text(d, (90, 380 + dy), "GAVE IT AWAY?", A(130), NEON, "lm")
        rows = [("1", "Back-to-back DPOY"), ("2", "First Game 7 buzzer-beater"), ("3", "Finals MVP for 2 teams")]
        for i, (nn, s_) in enumerate(rows):
            st = 0.2 + i * 0.25
            if lt < st: continue
            y = 500 + i * 150; x0 = slide(lt, st, 900)
            d.polygon([(90 + x0, y), (W - 140 + x0, y), (W - 90 + x0, y + 62), (W - 140 + x0, y + 124), (90 + x0, y + 124)],
                      fill=PANEL, outline=NEON)
            d.ellipse((120 + x0, y + 22, 200 + x0, y + 102), fill=NEON)
            text(d, (160 + x0, y + 64), nn, A(60), INK, "mm")
            text(d, (240 + x0, y + 62), s_, M(42, 800), WHITE, "lm")
        if lt > 1.2:
            pill(d, W // 2, 1040, "Comment 1, 2 or 3 · Follow @sportssauce", 38, fg=INK, bgc=SILVER, anchor="m")

    draw_credits(ImageDraw.Draw(img), sid)
