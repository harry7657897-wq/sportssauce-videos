"""Guess the NBA Player from 3 stats: Luka Doncic — charcoal + neon violet, hardwood court-line backdrop, full-body silhouette, countdown bars, silent."""
import os, math, json as _json
import ss2
import ep_fake3 as fk
from cutouts import load_cut, nice_sticker as _ns

HERE = os.path.dirname(os.path.abspath(__file__))
CHAR1 = (33, 31, 40); CHAR2 = (13, 12, 17); NEON = (176, 92, 255); WHITE = (255, 255, 255)
INK = (12, 11, 16); SOFT = (172, 168, 186); PANEL = (45, 42, 56)
ss2.TH.clear()
ss2.set_theme(style="dark", dots=(0, 0, 0), logo=NEON, card=PANEL, neg=NEON, music="beat", bg1=CHAR1, bg2=CHAR2,
              acc=NEON, white=WHITE, ink=INK, grey=SOFT, bar=NEON, handle=WHITE, src=(140, 138, 156),
              credit_size=18, jersey_alpha=0, music_level=0.35, sfx_level=0.3,
              font_head=f"{HERE}/fonts/Anton.ttf", font_body=f"{HERE}/fonts/Montserrat.ttf")
from ss2 import *
from PIL import Image, ImageDraw, ImageFilter

NAME = "guessluka"
DATE = ""
JERSEY = ""
SOURCE = "Stats: Basketball-Reference · NBA.com · ESPN · CBS Sports"
fk.NAME = NAME
fk.FOCUS.update({"l_smile": (0.5, 0.3), "l_lak": (0.5, 0.25)})
GAP = {}


def nice_sticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return _ns(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); _ns(c, layer, x, y, shadow); img.paste(c, (0, 0), c)


SCENES = [
    ("hook", "", "Can you name this NBA superstar from 3 stats?"),
    ("c1", "", "Stat 1: EuroLeague MVP at 19. The youngest ever."),
    ("c2", "", "Stat 2: 60 points, 21 rebounds, 10 assists. The first 60-20-10 game in NBA history."),
    ("c3", "", "Stat 3: 33.5 points per game in 2025-26. His 2nd scoring title."),
    ("count", "", "Final answer?"),
    ("reveal", "", "It's Luka Doncic!"),
    ("take", "", "The take: trading Luka is the worst trade in NBA history."),
    ("outro", "", "Which stat gave it away? Comment 1, 2 or 3."),
]
DUR = {"hook": 3.6, "c1": 6.0, "c2": 6.6, "c3": 6.2, "count": 3.2, "reveal": 5.0, "take": 8.0, "outro": 4.6}
CLUE_T = 4.6

CUES = [("hook", "boom", 0.1), ("hook", "whoosh", 1.0)]
for c in ("c1", "c2", "c3"):
    CUES += [(c, "whoosh", 0.05), (c, "boom", 0.55)] + [(c, "tick", 1.0 + i) for i in range(5)]
CUES += [("c2", "crowd", 2.3)]
CUES += [("count", "tick", 0.1), ("count", "tick", 1.1), ("count", "tick", 2.1), ("count", "riser", 1.6)]
CUES += [("reveal", "boom", 0.05), ("reveal", "crowd", 0.25), ("take", "whoosh", 0.1), ("take", "boom", 1.7), ("outro", "tick", 0.4)]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["l_b"], "c1": ["l_b"], "c2": ["l_b"], "c3": ["l_b"], "count": ["l_b"],
                "reveal": ["l_lak"], "take": ["l_smile"]}


def credit_line(sid): return ""


def draw_credits(d, sid):
    names = [PHOTO_CREDITS[s] for s in SCENE_PHOTOS.get(sid, [])]
    if names:
        text(d, (W // 2, 1690), "Photo: " + " · ".join(names) + ", via Wikimedia Commons", M(24, 600), SOFT, "mm")


SIL = f"{HERE}/photos_{NAME}/_l_b_cut.png"
REV = f"{HERE}/photos_{NAME}/_l_lak_cut.png"
_sil = {}


def silhouette(height):
    if height not in _sil:
        c = load_cut(SIL, height)
        a = c.split()[3]
        pad = 44
        L = Image.new("RGBA", (c.width + pad * 2, c.height + pad * 2), (0, 0, 0, 0))
        g = Image.new("RGBA", L.size, NEON + (0,)); ga = Image.new("L", L.size, 0); ga.paste(a, (pad, pad))
        ga = ga.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(15))
        g.putalpha(ga); L = Image.alpha_composite(L, g)
        s = Image.new("RGBA", c.size, (19, 18, 24, 255)); s.putalpha(a)
        L.alpha_composite(s, (pad, pad))
        _sil[height] = L
    return _sil[height]


def mystery(img, height, cx, top, lt):
    s = silhouette(height)
    x = cx - s.width // 2; y = top
    img.paste(s, (x, y), s)
    d = ImageDraw.Draw(img)
    pulse = 1 + 0.05 * math.sin(lt * 6)
    text(d, (cx, y + int(s.height * 0.40)), "?", A(int(200 * pulse)), NEON, "mm", stroke=6, sfill=INK)
    return d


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


def court(img, lt):
    """faint hardwood planks + a slowly drifting three-point arc and key."""
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    for k in range(0, W, 90):
        od.line((k, 0, k, H), fill=(255, 255, 255, 7), width=2)
    off = int(18 * math.sin(lt * 0.6))
    cx, base = W // 2, H - 120 + off
    od.arc((cx - 760, base - 760, cx + 760, base + 760), 180, 360, fill=NEON + (34,), width=6)
    od.rectangle((cx - 250, base - 640, cx + 250, base), outline=(255, 255, 255, 20), width=5)
    od.ellipse((cx - 190, base - 830, cx + 190, base - 450), outline=(255, 255, 255, 20), width=5)
    img.paste(ov, (0, 0), ov)
    return ImageDraw.Draw(img)


def countdown(d, lt, st, y):
    k = max(0.0, min(1.0, (lt - st) / CLUE_T))
    d.rounded_rectangle((110, y, W - 110, y + 22), 11, fill=(62, 58, 76))
    w = int((W - 220) * (1 - k))
    if w > 22: d.rounded_rectangle((110, y, 110 + w, y + 22), 11, fill=NEON)
    secs = max(0, int(math.ceil(CLUE_T * (1 - k))))
    text(d, (W - 110, y + 60), f"{secs}s", A(44), NEON, "rm")
    text(d, (110, y + 60), "THINK FAST", M(30, 800), SOFT, "lm")


def clue_head(d, n, dy):
    # left-aligned clue chip + 3 progress pips on the right
    d.rounded_rectangle((90, 190 + dy, 400, 290 + dy), 20, fill=NEON)
    text(d, (245, 242 + dy), f"CLUE {n}/3", A(64), INK, "mm")
    for i in range(3):
        x = W - 300 + i * 80
        d.rounded_rectangle((x, 226 + dy, x + 56, 256 + dy), 15, fill=NEON if i < n else (72, 68, 86))


def clue_card(img, lt, label, big, sub, tag=None, tag_at=1.6, big_size=170):
    x0 = slide(lt, 0.3, 900)
    d = glow_rect(img, (70 + x0, 330, W - 70 + x0, 760))
    d.rounded_rectangle((70 + x0, 330, 96 + x0, 760), 0, fill=NEON)
    text(d, (W // 2 + 13 + x0, 392), label, M(34, 800), SOFT, "mm")
    punch(d, (W // 2 + 13 + x0, 545), big, big_size, lt, 0.5, NEON)
    text(d, (W // 2 + 13 + x0, 690), sub, M(40, 800), WHITE, "mm")
    if tag and lt > tag_at:
        pill(d, W // 2, 815, tag, 38, fg=INK, bgc=WHITE, anchor="m")
    return ImageDraw.Draw(img)


def stamp2(img, s, cx, cy, lt, start, col, size=90, rot=4):
    """like fk.stamp but taller box so the carons on DONČIĆ clear the border."""
    if lt < start: return
    b = ease((lt - start) / 0.22)
    f = A(size); dd = ImageDraw.Draw(Image.new("RGB", (5, 5)))
    w = tw(dd, s, f) + 70; h = int(size * 1.9)
    st = Image.new("RGBA", (w, h), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
    sd.rounded_rectangle((6, 6, w - 7, h - 7), 18, fill=INK)
    sd.rounded_rectangle((6, 6, w - 7, h - 7), 18, outline=col, width=10)
    sd.text((w // 2, h // 2 + int(size * 0.12)), s, font=f, fill=col, anchor="mm")
    sc = 1.6 - 0.6 * b
    st = st.resize((int(w * sc), int(h * sc))).rotate(rot, expand=True, resample=Image.BICUBIC)
    img.paste(st, (cx - st.width // 2, cy - st.height // 2), st)


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)
    d = court(img, lt)

    if sid == "hook":
        k = min(1.0, back(lt / 0.4))
        text(d, (W // 2, 250 + dy), "NAME THIS", A(int(120 * (0.6 + 0.4 * k))), WHITE, "mm")
        text(d, (W // 2, 400 + dy), "NBA SUPERSTAR", A(int(140 * (0.6 + 0.4 * k))), NEON, "mm")
        d = mystery(img, 1000, W // 2, 600, lt)
        if lt > 1.0:
            x0 = slide(lt, 1.0, 600)
            pill(d, W // 2 + x0, 530, "3 CLUES · 5 SECONDS EACH", 44, fg=INK, bgc=WHITE, anchor="m")

    elif sid in ("c1", "c2", "c3"):
        n = int(sid[1])
        d = mystery(img, 640, W // 2, 900, lt)
        clue_head(d, n, dy)
        if sid == "c1":
            d = clue_card(img, lt, "EUROPE, 2018", "MVP AT 19", "EuroLeague MVP + Final Four MVP", "YOUNGEST EUROLEAGUE MVP EVER", 2.0, 150)
        elif sid == "c2":
            d = clue_card(img, lt, "ONE NBA GAME", "60·21·10", "points · rebounds · assists", "FIRST 60-20-10 IN NBA HISTORY", 2.0)
        else:
            d = clue_card(img, lt, "2025-26 SEASON", "33.5 PPG", "led the whole NBA in scoring", "HIS 2nd SCORING TITLE", 2.2)
        countdown(d, lt, 0.6, 880)

    elif sid == "count":
        d = mystery(img, 640, W // 2, 900, lt)
        text(d, (W // 2, 250 + dy), "FINAL ANSWER?", A(130), WHITE, "mm")
        nn = max(1, 3 - int(lt))
        kk = back((lt % 1.0) / 0.3)
        d.ellipse((W // 2 - 170, 380, W // 2 + 170, 720), fill=PANEL, outline=NEON, width=12)
        text(d, (W // 2, 550), str(nn), A(int(240 * min(1.1, 0.5 + 0.5 * kk))), NEON, "mm")

    elif sid == "reveal":
        c = load_cut(REV, 1050)
        nice_sticker(img, c, (W - c.width) // 2, H - 230 - c.height + 80, NEON)
        fade = Image.new("RGBA", (W, 300), (0, 0, 0, 0)); fd = ImageDraw.Draw(fade)
        for i in range(300): fd.line((0, i, W, i), fill=CHAR2 + (int(255 * min(1, i / 220)),))
        img.paste(fade, (0, H - 230 - 220), fade)
        d = ImageDraw.Draw(img)
        stamp2(img, "LUKA DONČIĆ!", W // 2, 300, lt, 0.05, NEON, 96, 4)
        d = ImageDraw.Draw(img)
        if lt > 0.9:
            pill(d, W // 2, 470, "LAKERS · No. 77", 42, fg=INK, bgc=WHITE, anchor="m")
        if lt > 1.6:
            pill(d, W // 2, 550, "2x NBA SCORING CHAMP", 36, fg=WHITE, bgc=NEON, anchor="m")

    elif sid == "take":
        fk.polaroid(img, v, "l_smile", W - 270, 1110, 330, 420, -5, prog, back((lt - 0.2) / 0.35))
        x0 = slide(lt, 0.1, 900)
        d = glow_rect(img, (60 + x0, 200, W - 60 + x0, 860), 30)
        d.rounded_rectangle((100 + x0, 240, 430 + x0, 335), 16, fill=NEON)
        text(d, (265 + x0, 288), "THE TAKE:", A(66), INK, "mm")
        text(d, (100 + x0, 410), "TRADING LUKA = THE WORST", A(70), WHITE, "lm")
        text(d, (100 + x0, 500), "TRADE IN NBA HISTORY.", A(90), NEON, "lm")
        if lt > 1.6:
            d.rounded_rectangle((100 + x0, 570, W - 100 + x0, 690), 18, fill=(30, 28, 38), outline=(255, 96, 96), width=4)
            text(d, (124 + x0, 604), "DALLAS GOT (FEB 2025)", M(28, 800), SOFT, "lm")
            text(d, (124 + x0, 654), "ANTHONY DAVIS + MAX CHRISTIE + 2029 1ST", M(34, 800), WHITE, "lm")
        if lt > 3.0:
            d.rounded_rectangle((100 + x0, 710, W - 100 + x0, 830), 18, fill=(30, 28, 38), outline=NEON, width=4)
            text(d, (124 + x0, 744), "LUKA SINCE THEN", M(28, 800), SOFT, "lm")
            text(d, (124 + x0, 794), "33.5 PPG SCORING TITLE IN L.A.", M(34, 800), NEON, "lm")
        if lt > 4.6:
            pill(d, 300, 1060, "Agree or disagree?", 34, fg=INK, bgc=WHITE, anchor="m")

    elif sid == "outro":
        text(d, (W // 2, 250 + dy), "WHICH CLUE", A(130), WHITE, "mm")
        text(d, (W // 2, 380 + dy), "GAVE IT AWAY?", A(130), NEON, "mm")
        rows = [("1", "EuroLeague MVP at 19"), ("2", "60 · 21 · 10 game"), ("3", "33.5 PPG scoring title")]
        for i, (nn, s) in enumerate(rows):
            st = 0.2 + i * 0.25
            if lt < st: continue
            y = 490 + i * 150; x0 = slide(lt, st, 700)
            d.rounded_rectangle((90 + x0, y, W - 90 + x0, y + 124), 24, fill=PANEL)
            d.rounded_rectangle((90 + x0, y, 210 + x0, y + 124), 24, fill=NEON)
            text(d, (150 + x0, y + 64), nn, A(60), INK, "mm")
            text(d, (250 + x0, y + 62), s, M(46, 800), WHITE, "lm")
        if lt > 1.2:
            pill(d, W // 2, 1030, "Comment 1, 2 or 3 · Follow @sportssauce", 38, fg=INK, bgc=WHITE, anchor="m")

    draw_credits(ImageDraw.Draw(img), sid)
