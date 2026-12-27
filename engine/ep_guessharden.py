"""Guess the NBA Player from 3 stats: James Harden — near-black + neon SCARLET with amber LED accents,
LED-scoreboard dot-matrix backdrop with a slow scanning light bar, LEFT-low silhouette (_harden_bkn_cut2),
top 'scoreboard panel' clue cards with blinking bulb border, 2-digit LED SHOT CLOCK timer (5 -> 0), silent."""
import os, json as _json
import ss2
import ep_fake3 as fk
from cutouts import load_cut, nice_sticker as _ns

HERE = os.path.dirname(os.path.abspath(__file__))
BG1 = (24, 14, 18); BG2 = (8, 6, 8); NEON = (255, 52, 72); AMBER = (255, 176, 40); WHITE = (255, 255, 255)
INK = (12, 8, 10); SOFT = (186, 170, 176); PANEL = (20, 16, 18); DIM = (70, 40, 46)
ss2.TH.clear()
ss2.set_theme(style="dark", dots=(0, 0, 0), logo=NEON, card=PANEL, neg=NEON, music="beat", bg1=BG1, bg2=BG2,
              acc=NEON, white=WHITE, ink=INK, grey=SOFT, bar=NEON, handle=WHITE, src=(150, 136, 142),
              credit_size=18, jersey_alpha=0, music_level=0.35, sfx_level=0.3,
              font_head=f"{HERE}/fonts/Anton.ttf", font_body=f"{HERE}/fonts/Montserrat.ttf")
from ss2 import *
from PIL import Image, ImageDraw, ImageFilter

NAME = "guessharden"
DATE = ""
JERSEY = ""
SOURCE = "Stats: NBA.com · ESPN · CBS Sports · SI · StatMuse"
fk.FOCUS.update({"harden_hou": (0.78, 0.3), "harden_bkn": (0.5, 0.3)})


def nice_sticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return _ns(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); _ns(c, layer, x, y, shadow); img.paste(c, (0, 0), c)


SCENES = [
    ("hook", "", "Can you name this NBA scorer in 3 clues?"),
    ("c1", "", "Clue 1: scored 30+ in 32 straight games. Only Wilt Chamberlain (65) has a longer streak."),
    ("c2", "", "Clue 2: the FIRST player ever with a 60-point triple-double: 60 pts, 10 reb, 11 ast."),
    ("c3", "", "Clue 3: averaged 36.1 points a game for a season, the most since Michael Jordan's 37.1."),
    ("count", "", "Final answer?"),
    ("reveal", "", "It's James Harden!"),
    ("take", "", "The take: the best pure scorer of his generation."),
    ("outro", "", "Which clue gave it away? Comment 1, 2 or 3."),
]
DUR = {"hook": 3.6, "c1": 6.4, "c2": 6.4, "c3": 6.4, "count": 3.2, "reveal": 5.0, "take": 8.6, "outro": 4.6}
CLUE_T = 5.0

CUES = [("hook", "boom", 0.1), ("hook", "whoosh", 1.0)]
for c in ("c1", "c2", "c3"):
    CUES += [(c, "whoosh", 0.05), (c, "boom", 0.55)] + [(c, "tick", 1.0 + i) for i in range(5)]
CUES += [("c1", "riser", 1.0), ("c2", "crowd", 2.2), ("c3", "boom", 2.4)]
CUES += [("count", "tick", 0.1), ("count", "tick", 1.1), ("count", "tick", 2.1), ("count", "riser", 1.6)]
CUES += [("reveal", "boom", 0.05), ("reveal", "crowd", 0.25), ("take", "whoosh", 0.1), ("take", "boom", 2.0),
         ("take", "tick", 3.4), ("outro", "tick", 0.4)]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["harden_bkn"], "c1": ["harden_bkn"], "c2": ["harden_bkn"], "c3": ["harden_bkn"],
                "count": ["harden_bkn"], "reveal": ["harden_bkn"], "take": ["harden_hou"]}


def credit_line(sid): return ""


def draw_credits(d, sid):
    names = [PHOTO_CREDITS[s] for s in SCENE_PHOTOS.get(sid, [])]
    if names:
        text(d, (W // 2, 1690), "Photo: " + " · ".join(names) + ", via Wikimedia Commons", M(24, 600), SOFT, "mm")


CUT = f"{HERE}/photos_{NAME}/_harden_bkn_cut2.png"
_sil = {}


def silhouette(height):
    if height not in _sil:
        c = load_cut(CUT, height)
        a = c.split()[3]
        pad = 40
        L = Image.new("RGBA", (c.width + pad * 2, c.height + pad), (0, 0, 0, 0))
        g = Image.new("RGBA", L.size, NEON + (0,)); ga = Image.new("L", L.size, 0); ga.paste(a, (pad, pad))
        ga = ga.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(16))
        g.putalpha(ga); L = Image.alpha_composite(L, g)
        s = Image.new("RGBA", c.size, (22, 14, 18, 255)); s.putalpha(a)
        L.alpha_composite(s, (pad, pad))
        _sil[height] = L
    return _sil[height]


def floor_fade(img, h=380, top=None):
    fade = Image.new("RGBA", (W, h), (0, 0, 0, 0)); fd = ImageDraw.Draw(fade)
    for i in range(h):
        fd.line((0, i, W, i), fill=BG2 + (int(255 * min(1, i / (h * 0.75))),))
    img.paste(fade, (0, (H - 230 - h + 80) if top is None else top), fade)


def mystery(img, height, lt, cx=W // 2):
    s = silhouette(height)
    x = cx - s.width // 2; y = H - 150 - s.height
    img.paste(s, (x, y), s)
    floor_fade(img)
    d = ImageDraw.Draw(img)
    pulse = 1 + 0.06 * math.sin(lt * 5)
    text(d, (cx - int(s.width * 0.08), y + int(s.height * 0.42)), "?", A(int(190 * pulse)), NEON, "mm", stroke=6, sfill=INK)
    return d


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


_led_base = {}


def led_board(img, lt):
    """Dot-matrix scoreboard wall: a static grid of dim LEDs plus a slow scanning bright band."""
    if "g" not in _led_base:
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
        for gy in range(30, H, 34):
            for gx in range(17 + (gy // 34 % 2) * 17, W, 34):
                od.ellipse((gx - 4, gy - 4, gx + 4, gy + 4), fill=(90, 30, 40, 70))
        _led_base["g"] = ov
    img.paste(_led_base["g"], (0, 0), _led_base["g"])
    band = Image.new("RGBA", (W, H), (0, 0, 0, 0)); bd = ImageDraw.Draw(band)
    cy = int((lt * 260) % (H + 400)) - 200
    for gy in range(30, H, 34):
        k = max(0.0, 1 - abs(gy - cy) / 170)
        if k <= 0: continue
        for gx in range(17 + (gy // 34 % 2) * 17, W, 34):
            bd.ellipse((gx - 4, gy - 4, gx + 4, gy + 4), fill=NEON + (int(110 * k),))
    img.paste(band, (0, 0), band)
    return ImageDraw.Draw(img)


def bulbs(d, x0, y0, x1, y1, lt, step=36):
    """Blinking marquee bulbs around a panel."""
    pts = []
    x = x0
    while x <= x1: pts.append((x, y0)); x += step
    y = y0 + step
    while y <= y1: pts.append((x1, y)); y += step
    x = x1 - step
    while x >= x0: pts.append((x, y1)); x -= step
    y = y1 - step
    while y > y0: pts.append((x0, y)); y -= step
    ph = int(lt * 8)
    for i, (px, py) in enumerate(pts):
        on = (i + ph) % 3 == 0
        col = AMBER if on else (90, 60, 30)
        d.ellipse((px - 6, py - 6, px + 6, py + 6), fill=col)


def shot_clock(d, lt, st, cx=W - 170, cy=1010):
    k = max(0.0, min(1.0, (lt - st) / CLUE_T))
    secs = max(0, int(math.ceil(CLUE_T * (1 - k))))
    d.rounded_rectangle((cx - 120, cy - 105, cx + 120, cy + 105), 22, fill=(6, 4, 6), outline=(90, 90, 96), width=6)
    text(d, (cx, cy - 74), "SHOT CLOCK", M(22, 800), SOFT, "mm")
    col = NEON if secs > 2 else AMBER
    text(d, (cx, cy + 18), f"{secs:02d}", A(130), col, "mm")
    # segment bar
    for i in range(5):
        on = i < secs
        d.rectangle((cx - 100 + i * 42, cy + 112, cx - 66 + i * 42, cy + 126), fill=col if on else (60, 40, 44))


RAIL = [("1", "32 STRAIGHT 30-PT GAMES"), ("2", "60-PT TRIPLE-DOUBLE"), ("3", "36.1 PPG SEASON")]


def clue_rail(d, upto):
    for i in range(upto):
        y = 950 + i * 74
        x1 = 640
        d.rounded_rectangle((W - x1 - 60 + 0, y, W - 330, y + 58), 10, fill=(26, 18, 22), outline=NEON, width=3)
        text(d, (W - x1 - 30, y + 30), RAIL[i][0], A(34), AMBER, "mm")
        text(d, (W - x1 + 0, y + 30), RAIL[i][1], M(22, 800), WHITE, "lm")


def panel(img, lt, n, label):
    y0 = slide(lt, 0.25, -760)
    d = ImageDraw.Draw(img)
    d.rectangle((50, 160 + y0, W - 50, 850 + y0), fill=PANEL, outline=(60, 44, 48), width=4)
    bulbs(d, 50, 160 + y0, W - 50, 850 + y0, lt)
    d.rectangle((90, 200 + y0, 360, 290 + y0), fill=NEON)
    text(d, (225, 246 + y0), f"CLUE {n}/3", A(64), INK, "mm")
    text(d, (390, 246 + y0), label, M(30, 800), SOFT, "lm")
    return d, y0


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)
    d = led_board(img, lt)

    if sid == "hook":
        d = mystery(img, 1100, lt, cx=W // 2 - 60)
        k = min(1.0, back(lt / 0.4))
        d.rectangle((70, 170 + dy, W - 70, 520 + dy), fill=(10, 6, 8))
        bulbs(d, 70, 170 + dy, W - 70, 520 + dy, lt)
        text(d, (W // 2, 270 + dy), "GUESS THE", A(int(110 * (0.6 + 0.4 * k))), WHITE, "mm")
        text(d, (W // 2, 410 + dy), "BUCKET-GETTER", A(int(150 * (0.6 + 0.4 * k))), NEON, "mm")
        if lt > 1.0:
            x0 = slide(lt, 1.0, 700)
            pill(d, W // 2 + x0, 600, "3 CLUES · 5-SECOND SHOT CLOCK", 42, fg=INK, bgc=AMBER, anchor="m")

    elif sid in ("c1", "c2", "c3"):
        n = int(sid[1])
        d = mystery(img, 820, lt, cx=300)
        clue_rail(d, n - 1)
        if sid == "c1":
            d, y0 = panel(img, lt, 1, "ONE SEASON · ONE STREAK")
            punch(d, (90, 420 + y0), "32", 190, lt, 0.5, WHITE, anchor="lm")
            text(d, (330, 385 + y0), "STRAIGHT GAMES", A(66), NEON, "lm")
            text(d, (330, 455 + y0), "WITH 30+ POINTS", M(36, 800), WHITE, "lm")
            # 32 tiles lighting up
            lit = int(max(0, min(32, (lt - 0.8) / 1.4 * 32)))
            for i in range(32):
                r_, c_ = divmod(i, 16)
                x = 92 + c_ * 56; y = 560 + r_ * 70 + y0
                on = i < lit
                d.rounded_rectangle((x, y, x + 48, y + 56), 8, fill=NEON if on else (44, 30, 34))
                if on: text(d, (x + 24, y + 29), "30", M(20, 900), INK, "mm")
            if lt > 2.4:
                pill(d, 92, 780 + y0, "ONLY WILT CHAMBERLAIN (65) WENT LONGER", 32, fg=INK, bgc=AMBER, anchor="l")
        elif sid == "c2":
            d, y0 = panel(img, lt, 2, "ONE GAME · NEVER DONE BEFORE")
            boxes = (("PTS", "60"), ("REB", "10"), ("AST", "11"))
            for i, (lab, val) in enumerate(boxes):
                st = 0.5 + i * 0.35
                if lt < st: continue
                x = 92 + i * 312
                d.rectangle((x, 330 + y0, x + 280, 640 + y0), fill=(6, 4, 6), outline=(90, 90, 96), width=5)
                text(d, (x + 140, 375 + y0), lab, M(34, 900), SOFT, "mm")
                punch(d, (x + 140, 520 + y0), val, 190, lt, st, NEON if i == 0 else AMBER)
            if lt > 1.9:
                text(d, (92, 700 + y0), "the FIRST 60-point triple-double", M(40, 800), WHITE, "lm")
            if lt > 2.3:
                pill(d, 92, 780 + y0, "IN NBA HISTORY · 2018", 34, fg=INK, bgc=AMBER, anchor="l")
        else:
            d, y0 = panel(img, lt, 3, "FULL-SEASON SCORING AVERAGE")
            kk = max(0.0, min(1.0, (lt - 0.5) / 1.3))
            val = 20 + (36.1 - 20) * ease(kk)
            text(d, (92, 450 + y0), f"{val:.1f}", A(220), WHITE, "lm")
            text(d, (560, 400 + y0), "POINTS", A(76), NEON, "lm")
            text(d, (560, 480 + y0), "PER GAME", A(76), NEON, "lm")
            # comparison bars
            if lt > 2.0:
                for i, (who, v_, col) in enumerate((("JORDAN 1986-87", 37.1, SOFT), ("THIS GUY", 36.1, NEON))):
                    y = 610 + i * 70 + y0
                    wv = int((v_ / 37.1) * 520 * min(1.0, (lt - 2.0 - i * 0.2) / 0.5)) if lt > 2.0 + i * 0.2 else 0
                    text(d, (92, y + 24), who, M(26, 800), WHITE, "lm")
                    d.rectangle((370, y + 4, 370 + wv, y + 44), fill=col)
                    if wv > 40: text(d, (380 + wv, y + 24), f"{v_}", A(40), col, "lm")
            if lt > 2.8:
                pill(d, 92, 790 + y0, "MOST BY ANYONE SINCE JORDAN", 32, fg=INK, bgc=AMBER, anchor="l")
        shot_clock(d, lt, 0.6)

    elif sid == "count":
        d = mystery(img, 940, lt, cx=W // 2 - 40)
        text(d, (W // 2, 250 + dy), "FINAL ANSWER?", A(130), WHITE, "mm")
        nn = max(1, 3 - int(lt))
        kk = back((lt % 1.0) / 0.3)
        cx, cy = W // 2, 540
        d.rounded_rectangle((cx - 170, cy - 150, cx + 170, cy + 150), 28, fill=(6, 4, 6), outline=NEON, width=10)
        text(d, (cx, cy + 10), f"0{nn}", A(int(230 * min(1.1, 0.5 + 0.5 * kk))), NEON, "mm")

    elif sid == "reveal":
        c = load_cut(CUT, 1200)
        nice_sticker(img, c, W // 2 - c.width // 2 - 40, H - 150 - c.height + 60, NEON)
        floor_fade(img, 300)
        d = ImageDraw.Draw(img)
        fk.stamp(img, "JAMES HARDEN!", W // 2, 260, lt, 0.05, NEON, 110, -3, fill=INK)
        d = ImageDraw.Draw(img)
        if lt > 0.9:
            pill(d, W // 2, 420, "2018 NBA MVP", 42, fg=INK, bgc=WHITE, anchor="m")
        if lt > 1.6:
            pill(d, W // 2, 510, "No. 2 ALL-TIME IN 3s (ONLY CURRY HAS MORE)", 34, fg=INK, bgc=AMBER, anchor="m")

    elif sid == "take":
        fk.polaroid(img, v, "harden_hou", W - 270, 1170, 340, 380, 5, prog, back((lt - 0.2) / 0.35))
        d = ImageDraw.Draw(img)
        if lt > 0.6:
            pill(d, 300, 1120, "HOUSTON ERA (2018-19)", 30, fg=INK, bgc=AMBER, anchor="m")
        y0 = slide(lt, 0.1, -900)
        d.rectangle((50, 160 + y0, W - 50, 920 + y0), fill=PANEL, outline=(60, 44, 48), width=4)
        bulbs(d, 50, 160 + y0, W - 50, 920 + y0, lt)
        d.rectangle((92, 205 + y0, 420, 295 + y0), fill=NEON)
        text(d, (256, 250 + y0), "THE TAKE:", A(64), INK, "mm")
        text(d, (92, 380 + y0), "THE BEST PURE SCORER", A(84), WHITE, "lm")
        text(d, (92, 480 + y0), "OF HIS GENERATION.", A(84), NEON, "lm")
        cards = (("SEASON AVERAGE", "36.1", "most since MJ", NEON), ("STRAIGHT 30-PT GAMES", "32", "only Wilt more", AMBER))
        for k, (lab, val, who, col) in enumerate(cards):
            if lt < 1.6 + k * 0.6: continue
            cx = 92 + k * 460
            d.rectangle((cx, 570 + y0, cx + 430, 770 + y0), fill=(6, 4, 6), outline=col, width=4)
            text(d, (cx + 26, 605 + y0), lab, M(26, 800), SOFT, "lm")
            text(d, (cx + 26, 680 + y0), val, A(80), col, "lm")
            text(d, (cx + 26, 745 + y0), who, M(28, 800), WHITE, "lm")
        if lt > 3.4:
            text(d, (92, 830 + y0), "Nobody since Jordan has scored like", M(34, 700), SOFT, "lm")
            text(d, (92, 874 + y0), "2018-19 Harden. Not Kobe. Not anyone.", M(34, 700), SOFT, "lm")

    elif sid == "outro":
        text(d, (W // 2, 250 + dy), "WHICH CLUE", A(130), WHITE, "mm")
        text(d, (W // 2, 380 + dy), "GAVE IT AWAY?", A(130), NEON, "mm")
        rows = [("1", "32 straight 30-point games"), ("2", "First 60-pt triple-double"), ("3", "36.1 points per game")]
        for i, (nn, s_) in enumerate(rows):
            st = 0.2 + i * 0.25
            if lt < st: continue
            y = 500 + i * 150; x0 = slide(lt, st, -700)
            d.rectangle((90 + x0, y, W - 90 + x0, y + 124), fill=PANEL, outline=NEON, width=4)
            d.rectangle((90 + x0, y, 214 + x0, y + 124), fill=NEON)
            text(d, (152 + x0, y + 64), nn, A(70), INK, "mm")
            text(d, (250 + x0, y + 62), s_, M(42, 800), WHITE, "lm")
        if lt > 1.2:
            pill(d, W // 2, 1040, "Comment 1, 2 or 3 · Follow @sportssauce", 38, fg=INK, bgc=AMBER, anchor="m")

    draw_credits(ImageDraw.Draw(img), sid)
