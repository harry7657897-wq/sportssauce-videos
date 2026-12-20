"""Guess the NBA Player from 3 stats: Ray Allen — charcoal + neon emerald, net-mesh backdrop, LEFT-side silhouette, right-side stat graphics, silent."""
import os, json as _json
import ss2
import ep_fake3 as fk
from cutouts import load_cut, nice_sticker as _ns

HERE = os.path.dirname(os.path.abspath(__file__))
CHAR1 = (30, 33, 31); CHAR2 = (8, 11, 10); NEON = (40, 235, 140); WHITE = (255, 255, 255)
INK = (12, 12, 14); SOFT = (170, 172, 182); PANEL = (40, 45, 54)
ss2.TH.clear()
ss2.set_theme(style="dark", dots=(0, 0, 0), logo=NEON, card=PANEL, neg=NEON, music="beat", bg1=CHAR1, bg2=CHAR2,
              acc=NEON, white=WHITE, ink=INK, grey=SOFT, bar=NEON, handle=WHITE, src=(140, 142, 152),
              credit_size=18, jersey_alpha=0, music_level=0.35, sfx_level=0.3,
              font_head=f"{HERE}/fonts/Anton.ttf", font_body=f"{HERE}/fonts/Montserrat.ttf")
from ss2 import *
from PIL import Image, ImageDraw, ImageFilter

NAME = "guessray"
DATE = ""
JERSEY = ""
SOURCE = "Stats: NBA.com · AP · StatMuse · CBS Sports · Wikipedia"
fk.FOCUS.update({"ray_heat": (0.5, 0.3)})
GAP = {}


def nice_sticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return _ns(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); _ns(c, layer, x, y, shadow); img.paste(c, (0, 0), c)


SCENES = [
    ("hook", "", "Name this NBA legend from 3 stats."),
    ("c1", "", "Stat 1: 89.4% from the free-throw line for his career. 10-time All-Star."),
    ("c2", "", "Stat 2: Held the NBA record for career threes for over 10 years. 2,973 of them."),
    ("c3", "", "Stat 3: Down 3 in the NBA Finals. 5.2 seconds left. Corner three. Tie game."),
    ("count", "", "Lock it in..."),
    ("reveal", "", "It's Ray Allen!"),
    ("take", "", "The take: that corner three is the biggest shot in NBA history."),
    ("outro", "", "If not this one, which shot is bigger? Comment below."),
]
DUR = {"hook": 3.6, "c1": 6.4, "c2": 6.4, "c3": 6.4, "count": 3.2, "reveal": 5.0, "take": 8.6, "outro": 4.8}
CLUE_T = 4.8

CUES = [("hook", "boom", 0.1), ("hook", "whoosh", 1.0)]
for c in ("c1", "c2", "c3"):
    CUES += [(c, "whoosh", 0.05), (c, "boom", 0.55)] + [(c, "tick", 1.0 + i) for i in range(5)]
CUES += [("c3", "crowd", 2.8)]
CUES += [("count", "tick", 0.1), ("count", "tick", 1.1), ("count", "tick", 2.1), ("count", "riser", 1.6)]
CUES += [("reveal", "boom", 0.05), ("reveal", "crowd", 0.25), ("take", "whoosh", 0.1), ("outro", "tick", 0.4)]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["ray_bos"], "c1": ["ray_bos"], "c2": ["ray_bos"], "c3": ["ray_bos"], "count": ["ray_bos"],
                "reveal": ["ray_bos"], "take": ["ray_heat"]}
SIL_CX = 270


def credit_line(sid): return ""


def draw_credits(d, sid):
    names = [PHOTO_CREDITS[s] for s in SCENE_PHOTOS.get(sid, [])]
    if names:
        text(d, (W // 2, 1690), "Photo: " + " · ".join(names) + ", via Wikimedia Commons", M(24, 600), SOFT, "mm")


CUT = f"{HERE}/photos_{NAME}/_ray_bos_cut2.png"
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



def mesh(img, lt):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    sp = 120; off = (lt * 18) % sp
    for k in range(-20, 30):
        x = k * sp + off
        od.line((x, 0, x + H * 0.45, H), fill=NEON + (16,), width=3)
        od.line((x + H * 0.45, 0, x, H), fill=NEON + (16,), width=3)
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
    rpill(d, W - 90, 250 + dy, f"STAT {n}/3", 52, fg=INK, bgc=NEON)
    for i in range(3):
        cx = 120 + i * 80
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


def rpill(d, x, y, s, size=40, fg=None, bgc=None):
    f = M(size, 900); w = tw(d, s, f)
    pill(d, int(x - w - size * 1.2), y, s, size, fg=fg, bgc=bgc, anchor="l")


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)
    d = mesh(img, lt)
    RX = 560  # right column for graphics

    if sid == "hook":
        k = min(1.0, back(lt / 0.4))
        text(d, (W - 90, 300 + dy), "NAME THIS", A(int(120 * (0.6 + 0.4 * k))), WHITE, "rm")
        text(d, (W - 90, 450 + dy), "LEGEND", A(int(170 * (0.6 + 0.4 * k))), NEON, "rm")
        d = side_mystery(img, lt, 1000)
        if lt > 1.0:
            x0 = slide(lt, 1.0, 600)
            rpill(d, W - 90 + x0, 600, "3 STATS · 1 PLAYER", 44, fg=INK, bgc=WHITE)
            text(d, (W - 90 + x0, 700), "Retired. Hall of Famer.", M(40, 700), SOFT, "rm")

    elif sid in ("c1", "c2", "c3"):
        n = int(sid[1])
        d = side_mystery(img, lt)
        shot_head(d, n, dy)
        gy = 840
        if sid == "c1":
            d = card(img, lt, "CAREER FREE-THROW %", "89.4%", "Regular season · 10x All-Star")
            text(d, (RX, gy + 20), "EVERY 10 FREE THROWS:", M(30, 800), SOFT, "lm")
            for i in range(10):
                st = 1.2 + i * 0.12
                if lt < st: continue
                cx = RX + 28 + (i % 5) * 84; cy = gy + 100 + (i // 5) * 84
                if i < 9: d.ellipse((cx - 30, cy - 30, cx + 30, cy + 30), fill=NEON)
                else:
                    d.pieslice((cx - 30, cy - 30, cx + 30, cy + 30), -90, -90 + int(360 * 0.4), fill=NEON)
                    d.ellipse((cx - 30, cy - 30, cx + 30, cy + 30), outline=(90, 100, 96), width=4)
            if lt > 2.6: text(d, (RX, gy + 290), "~9 makes", A(60), WHITE, "lm")
        elif sid == "c2":
            d = card(img, lt, "NBA'S CAREER 3-POINT LEADER FOR", "10 YEARS", "Feb 2011 → Dec 2021 · 2,973 threes")
            x1, x2, y = RX, W - 90, gy + 120
            d.line((x1, y, x2, y), fill=(80, 90, 86), width=8)
            k = max(0.0, min(1.0, (lt - 1.2) / 1.6))
            d.line((x1, y, x1 + int((x2 - x1) * k), y), fill=NEON, width=12)
            for j, yr in enumerate(range(2011, 2022)):
                x = x1 + int((x2 - x1) * j / 10)
                d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=NEON if k * 10 >= j else (80, 90, 86))
                if yr in (2011, 2016, 2021): text(d, (x, y + 50), str(yr), A(40), WHITE, "mm")
            if lt > 2.9:
                text(d, (RX, gy + 250), "passed Reggie Miller", M(32, 800), SOFT, "lm")
                text(d, (RX, gy + 300), "...until Steph Curry", M(32, 800), NEON, "lm")
        else:
            d = card(img, lt, "SECONDS LEFT · NBA FINALS GAME 6", "5.2", "Down 3 · corner three · tie game")
            rows = (("BEFORE", "92 - 95"), ("AFTER", "95 - 95"))
            for j, (lab, sc) in enumerate(rows):
                st = 1.2 + j * 0.9
                if lt < st: continue
                y = gy + j * 140
                d.rounded_rectangle((RX, y, W - 90, y + 116), 18, fill=(14, 18, 16), outline=NEON if j else (90, 100, 96), width=4)
                text(d, (RX + 24, y + 58), lab, M(30, 800), SOFT, "lm")
                text(d, (W - 114, y + 58), sc, A(70), NEON if j else WHITE, "rm")
            if lt > 3.2: text(d, (RX, gy + 320), "Title ropes were already out.", M(30, 800), WHITE, "lm")
        countdown(d, lt, 0.6, y=1300)

    elif sid == "count":
        d = side_mystery(img, lt)
        text(d, (W - 90, 300 + dy), "LOCK IT", A(150), WHITE, "rm")
        text(d, (W - 90, 450 + dy), "IN...", A(150), NEON, "rm")
        nn = max(1, 3 - int(lt))
        kk = back((lt % 1.0) / 0.3)
        d.ellipse((W - 470, 600, W - 90, 980), fill=PANEL, outline=NEON, width=12)
        text(d, (W - 280, 790), str(nn), A(int(260 * min(1.1, 0.5 + 0.5 * kk))), NEON, "mm")

    elif sid == "reveal":
        c = load_cut(CUT, 1120)
        nice_sticker(img, c, (W - c.width) // 2 - 20, H - 230 - c.height + 60, NEON)
        fade = Image.new("RGBA", (W, 300), (0, 0, 0, 0)); fd = ImageDraw.Draw(fade)
        for i in range(300): fd.line((0, i, W, i), fill=CHAR2 + (int(255 * min(1, i / 220)),))
        img.paste(fade, (0, H - 230 - 220), fade)
        d = ImageDraw.Draw(img)
        fk.stamp(img, "RAY ALLEN!", W // 2, 290, lt, 0.05, NEON, 120, 4, fill=INK)
        d = ImageDraw.Draw(img)
        if lt > 0.9: rpill(d, W - 70, 560, "2x NBA CHAMPION", 40, fg=INK, bgc=WHITE)
        if lt > 1.6: rpill(d, W - 70, 650, "HALL OF FAME 2018", 40, fg=INK, bgc=NEON)

    elif sid == "take":
        fk.polaroid(img, v, "ray_heat", W // 2 - 190, 1170, 380, 440, -4, prog, back((lt - 0.2) / 0.35))
        x0 = slide(lt, 0.1, 900)
        d = glow_rect(img, (60 + x0, 200, W - 60 + x0, 880), 30)
        d.rounded_rectangle((100 + x0, 240, 430 + x0, 335), 16, fill=NEON)
        text(d, (265 + x0, 288), "THE TAKE:", A(66), INK, "mm")
        text(d, (100 + x0, 400), "THAT CORNER THREE =", A(62), WHITE, "lm")
        text(d, (100 + x0, 485), "THE BIGGEST SHOT", A(84), NEON, "lm")
        text(d, (100 + x0, 580), "IN NBA HISTORY.", A(84), NEON, "lm")
        rows = (("GAME 6 (OT)", "HEAT 103-100"), ("GAME 7", "HEAT 95-88"))
        for k, (lab, val) in enumerate(rows):
            if lt < 1.8 + k * 0.7: continue
            cx = 100 + x0 + k * 450
            d.rounded_rectangle((cx, 650, cx + 410, 770), 18, fill=(14, 18, 16), outline=NEON, width=4)
            text(d, (cx + 24, 682), lab, M(28, 800), SOFT, "lm")
            text(d, (cx + 24, 734), val, A(56), NEON, "lm")
        if lt > 3.6:
            text(d, (100 + x0, 830), "5.2 seconds from losing the title. Champions 2 games later.", M(29, 700), SOFT, "lm")

    elif sid == "outro":
        text(d, (W // 2, 260 + dy), "BIGGEST SHOT", A(130), WHITE, "mm")
        text(d, (W // 2, 390 + dy), "EVER?", A(150), NEON, "mm")
        rows = [("YES", "Ray Allen, 2013 Finals"), ("NO", "Then name a bigger one")]
        for i, (nn, s) in enumerate(rows):
            st = 0.2 + i * 0.3
            if lt < st: continue
            y = 540 + i * 170; x0 = slide(lt, st, 700)
            d.rounded_rectangle((90 + x0, y, W - 90 + x0, y + 140), 24, fill=PANEL)
            d.rounded_rectangle((120 + x0, y + 28, 260 + x0, y + 112), 18, fill=NEON if i == 0 else WHITE)
            text(d, (190 + x0, y + 70), nn, A(52), INK, "mm")
            text(d, (290 + x0, y + 68), s, M(44, 800), WHITE, "lm")
        if lt > 1.2:
            pill(d, W // 2, 1040, "Comment below · Follow @sportssauce", 38, fg=INK, bgc=WHITE, anchor="m")

    draw_credits(ImageDraw.Draw(img), sid)
