"""Guess the NBA Player from 3 stats: Wilt Chamberlain — charcoal + neon chartreuse, retro film-strip backdrop, RIGHT-side silhouette, left-side stat graphics, silent."""
import os, json as _json
import ss2
import ep_fake3 as fk
from cutouts import load_cut, nice_sticker as _ns

HERE = os.path.dirname(os.path.abspath(__file__))
CHAR1 = (32, 31, 36); CHAR2 = (10, 9, 13); NEON = (200, 255, 50); WHITE = (255, 255, 255)
INK = (12, 12, 14); SOFT = (172, 170, 182); PANEL = (44, 43, 52)
ss2.TH.clear()
ss2.set_theme(style="dark", dots=(0, 0, 0), logo=NEON, card=PANEL, neg=NEON, music="beat", bg1=CHAR1, bg2=CHAR2,
              acc=NEON, white=WHITE, ink=INK, grey=SOFT, bar=NEON, handle=WHITE, src=(140, 142, 152),
              credit_size=18, jersey_alpha=0, music_level=0.35, sfx_level=0.3,
              font_head=f"{HERE}/fonts/Anton.ttf", font_body=f"{HERE}/fonts/Montserrat.ttf")
from ss2 import *
from PIL import Image, ImageDraw, ImageFilter

NAME = "guesswilt"
DATE = ""
JERSEY = ""
SOURCE = "Stats: NBA.com · Basketball-Reference · StatMuse · Sportskeeda"
GAP = {}


def nice_sticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return _ns(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); _ns(c, layer, x, y, shadow); img.paste(c, (0, 0), c)


SCENES = [
    ("hook", "", "Name this NBA legend from 3 stats."),
    ("c1", "", "Stat 1: Fouled out of zero NBA games. Not one, in 14 seasons."),
    ("c2", "", "Stat 2: Averaged 48.5 minutes a game for a whole season. A game is 48 minutes."),
    ("c3", "", "Stat 3: Scored 100 points in one NBA game."),
    ("count", "", "Lock it in..."),
    ("reveal", "", "It's Wilt Chamberlain!"),
    ("take", "", "The take: his 50.4 points a game is the most unbreakable record in sports."),
    ("outro", "", "Which Wilt record is safest? Comment below."),
]
DUR = {"hook": 3.6, "c1": 6.4, "c2": 6.4, "c3": 6.4, "count": 3.2, "reveal": 5.0, "take": 9.0, "outro": 4.8}
CLUE_T = 4.8

CUES = [("hook", "boom", 0.1), ("hook", "whoosh", 1.0)]
for c in ("c1", "c2", "c3"):
    CUES += [(c, "whoosh", 0.05), (c, "boom", 0.55)] + [(c, "tick", 1.0 + i) for i in range(5)]
CUES += [("c3", "crowd", 2.6)]
CUES += [("count", "tick", 0.1), ("count", "tick", 1.1), ("count", "tick", 2.1), ("count", "riser", 1.6)]
CUES += [("reveal", "boom", 0.05), ("reveal", "crowd", 0.25), ("take", "whoosh", 0.1), ("outro", "tick", 0.4)]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {k: ["wilt"] for k in ("hook", "c1", "c2", "c3", "count", "reveal", "take")}
SIL_CX = W - 290


def credit_line(sid): return ""


def draw_credits(d, sid):
    names = [PHOTO_CREDITS[s] for s in SCENE_PHOTOS.get(sid, [])]
    if names:
        text(d, (W // 2, 1690), "Photo: " + " · ".join(names) + ", via Wikimedia Commons", M(24, 600), SOFT, "mm")


CUT = f"{HERE}/photos_{NAME}/_wilt_full_cut.png"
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


def filmstrip(img, lt):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    off = (lt * 40) % 90
    for x0 in (0, W - 56):
        od.rectangle((x0, 0, x0 + 56, H), fill=(0, 0, 0, 120))
        for k in range(-1, 24):
            y = k * 90 + off
            od.rounded_rectangle((x0 + 14, y, x0 + 42, y + 50), 6, fill=NEON + (34,))
    for k in range(9):  # faint scan lines drifting down
        y = int((k * 240 + lt * 60) % H)
        od.line((56, y, W - 56, y), fill=WHITE + (10,), width=2)
    img.paste(ov, (0, 0), ov)
    return ImageDraw.Draw(img)


def reel_head(d, n, dy):
    pill(d, 90, 250 + dy, f"REEL {n}/3", 52, fg=INK, bgc=NEON, anchor="l")
    for i in range(3):
        x = W - 330 + i * 80
        d.rounded_rectangle((x, 222, x + 60, 278), 8, fill=NEON if i < n else None, outline=NEON if i < n else (80, 82, 92), width=5)
        d.rectangle((x + 8, 230, x + 18, 240), fill=INK if i < n else (80, 82, 92))
        d.rectangle((x + 42, 230, x + 52, 240), fill=INK if i < n else (80, 82, 92))


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)
    d = filmstrip(img, lt)
    LX = 90; RXE = 560  # left column for graphics

    if sid == "hook":
        k = min(1.0, back(lt / 0.4))
        text(d, (LX, 300 + dy), "NAME THIS", A(int(120 * (0.6 + 0.4 * k))), WHITE, "lm")
        text(d, (LX, 450 + dy), "LEGEND", A(int(170 * (0.6 + 0.4 * k))), NEON, "lm")
        d = side_mystery(img, lt, 1000)
        if lt > 1.0:
            x0 = -slide(lt, 1.0, 600)
            pill(d, LX + x0, 600, "3 STATS · 1 PLAYER", 44, fg=INK, bgc=WHITE, anchor="l")
            text(d, (LX + x0, 700), "Retired. Hall of Famer.", M(40, 700), SOFT, "lm")

    elif sid in ("c1", "c2", "c3"):
        n = int(sid[1])
        d = side_mystery(img, lt)
        reel_head(d, n, dy)
        gy = 840
        if sid == "c1":
            d = card(img, lt, "GAMES FOULED OUT · 14 NBA SEASONS", "0", "Not one. Ever.")
            text(d, (LX, gy + 20), "6 FOULS = YOU'RE OUT", M(30, 800), SOFT, "lm")
            for i in range(6):
                st = 1.2 + i * 0.25
                if lt < st: continue
                x = LX + i * 74; y = gy + 70
                last = i == 5
                d.rounded_rectangle((x, y, x + 62, y + 90), 12, fill=None if last else NEON, outline=NEON if not last else (110, 112, 120), width=4)
                text(d, (x + 31, y + 45), str(i + 1), A(48), INK if not last else (110, 112, 120), "mm")
            if lt > 3.0:
                fk.stamp(img, "6TH FOUL: NEVER", LX + 215, gy + 240, lt, 3.0, NEON, 44, -6, fill=INK)
                d = ImageDraw.Draw(img)
        elif sid == "c2":
            d = card(img, lt, "MINUTES PER GAME · ONE SEASON", "48.5", "A game is only 48 minutes")
            k = max(0.0, min(1.0, (lt - 1.2) / 1.4))
            for j, (lab, val, col) in enumerate((("FULL GAME", 48.0, (120, 122, 132)), ("HIM", 48.5, NEON))):
                y = gy + 40 + j * 130
                text(d, (LX, y), lab, M(30, 800), SOFT, "lm")
                full = RXE - LX - 20
                w = int(full * (val / 48.5) * k)
                d.rounded_rectangle((LX, y + 30, LX + max(w, 20), y + 80), 12, fill=col)
                if k >= 1: text(d, (LX + w - 12, y + 55), f"{val:.1f}", A(40), INK, "rm")
            if lt > 2.9: text(d, (LX, gy + 330), "Overtimes included.", M(32, 800), WHITE, "lm")
        else:
            d = card(img, lt, "POINTS IN ONE NBA GAME", "100", "Still the NBA record")
            k = max(0.0, min(1.0, (lt - 1.0) / 2.2))
            lit = int(100 * k)
            for i in range(100):
                cx = LX + 18 + (i % 10) * 42; cy = gy + 20 + (i // 10) * 40
                d.ellipse((cx - 15, cy - 15, cx + 15, cy + 15), fill=NEON if i < lit else (66, 66, 76))
        countdown(d, lt, 0.6, y=1300)

    elif sid == "count":
        d = side_mystery(img, lt)
        text(d, (LX, 300 + dy), "LOCK IT", A(150), WHITE, "lm")
        text(d, (LX, 450 + dy), "IN...", A(150), NEON, "lm")
        nn = max(1, 3 - int(lt))
        kk = back((lt % 1.0) / 0.3)
        d.ellipse((LX, 600, LX + 380, 980), fill=PANEL, outline=NEON, width=12)
        text(d, (LX + 190, 790), str(nn), A(int(260 * min(1.1, 0.5 + 0.5 * kk))), NEON, "mm")

    elif sid == "reveal":
        c = load_cut(CUT, 1180)
        nice_sticker(img, c, (W - c.width) // 2, H - 230 - c.height + 80, NEON)
        fade = Image.new("RGBA", (W, 300), (0, 0, 0, 0)); fd = ImageDraw.Draw(fade)
        for i in range(300): fd.line((0, i, W, i), fill=CHAR2 + (int(255 * min(1, i / 220)),))
        img.paste(fade, (0, H - 230 - 220), fade)
        d = ImageDraw.Draw(img)
        fk.stamp(img, "WILT CHAMBERLAIN!", W // 2, 270, lt, 0.05, NEON, 96, 4, fill=INK)
        d = ImageDraw.Draw(img)
        if lt > 0.9: rpill(d, W - 80, 450, "100 PTS · MARCH 2, 1962", 38, fg=INK, bgc=WHITE)
        if lt > 1.6: rpill(d, W - 80, 540, "50.4 PPG · 1961-62", 38, fg=INK, bgc=NEON)

    elif sid == "take":
        fk.polaroid(img, v, "wilt", W // 2 - 180, 1180, 360, 430, -4, prog, back((lt - 0.2) / 0.35))
        x0 = slide(lt, 0.1, 900)
        d = glow_rect(img, (60 + x0, 180, W - 60 + x0, 940), 30)
        d.rounded_rectangle((100 + x0, 220, 430 + x0, 315), 16, fill=NEON)
        text(d, (265 + x0, 268), "THE TAKE:", A(66), INK, "mm")
        text(d, (100 + x0, 375), "50.4 POINTS A GAME =", A(58), WHITE, "lm")
        text(d, (100 + x0, 455), "THE MOST UNBREAKABLE", A(74), NEON, "lm")
        text(d, (100 + x0, 540), "RECORD IN SPORTS.", A(74), NEON, "lm")
        rows = (("WILT · 1961-62", 50.4, NEON), ("JORDAN · 1986-87 (best since)", 37.1, WHITE), ("LUKA · THIS SEASON", 36.4, (150, 152, 166)))
        full = W - 220 - 100
        for j, (lab, val, col) in enumerate(rows):
            st = 1.6 + j * 0.6
            if lt < st: continue
            k = min(1.0, (lt - st) / 0.5)
            y = 610 + j * 100
            text(d, (100 + x0, y), lab, M(28, 800), SOFT, "lm")
            w = int(full * val / 50.4 * k)
            d.rounded_rectangle((100 + x0, y + 22, 100 + x0 + max(w, 20), y + 66), 10, fill=col)
            text(d, (100 + x0 + max(w, 20) + 14, y + 44), f"{val}", A(40), WHITE, "lm")

    elif sid == "outro":
        text(d, (W // 2, 260 + dy), "SAFEST WILT", A(130), WHITE, "mm")
        text(d, (W // 2, 390 + dy), "RECORD?", A(150), NEON, "mm")
        rows = [("A", "100 points in one game"), ("B", "50.4 PPG for a season"), ("C", "Never fouled out")]
        for i, (nn, s) in enumerate(rows):
            st = 0.2 + i * 0.3
            if lt < st: continue
            y = 520 + i * 160; x0 = slide(lt, st, 700)
            d.rounded_rectangle((90 + x0, y, W - 90 + x0, y + 130), 24, fill=PANEL)
            d.rounded_rectangle((120 + x0, y + 25, 230 + x0, y + 105), 18, fill=NEON if i == 1 else WHITE)
            text(d, (175 + x0, y + 65), nn, A(52), INK, "mm")
            text(d, (260 + x0, y + 63), s, M(44, 800), WHITE, "lm")
        if lt > 1.2:
            pill(d, W // 2, 1060, "Comment below · Follow @sportssauce", 38, fg=INK, bgc=WHITE, anchor="m")

    draw_credits(ImageDraw.Draw(img), sid)
