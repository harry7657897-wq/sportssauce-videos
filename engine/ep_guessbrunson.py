"""Guess the NBA Player from 3 stats: Jalen Brunson — charcoal + neon Knicks orange, hardwood court-line backdrop, bottom-anchored silhouette, countdown bars, silent."""
import os, math, json as _json
import ss2
import ep_fake3 as fk
from cutouts import load_cut, nice_sticker as _ns

HERE = os.path.dirname(os.path.abspath(__file__))
CHAR1 = (30, 32, 40); CHAR2 = (11, 12, 18); NEON = (255, 132, 32); WHITE = (255, 255, 255)
INK = (12, 11, 16); SOFT = (172, 168, 186); PANEL = (40, 43, 58)
ss2.TH.clear()
ss2.set_theme(style="dark", dots=(0, 0, 0), logo=NEON, card=PANEL, neg=NEON, music="beat", bg1=CHAR1, bg2=CHAR2,
              acc=NEON, white=WHITE, ink=INK, grey=SOFT, bar=NEON, handle=WHITE, src=(140, 138, 156),
              credit_size=18, jersey_alpha=0, music_level=0.35, sfx_level=0.3,
              font_head=f"{HERE}/fonts/Anton.ttf", font_body=f"{HERE}/fonts/Montserrat.ttf")
from ss2 import *
from PIL import Image, ImageDraw, ImageFilter

NAME = "guessbrunson"
DATE = ""
JERSEY = ""
SOURCE = "Stats: NBA.com · ESPN · AP · NCAA.com · CBS Sports · StatMuse"
fk.NAME = NAME
fk.FOCUS.update({"brunson_a": (0.45, 0.28)})
GAP = {}


def nice_sticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return _ns(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); _ns(c, layer, x, y, shadow); img.paste(c, (0, 0), c)


SCENES = [
    ("hook", "", "Can you name this NBA star from 3 stats?"),
    ("c1", "", "Stat 1: 2 NCAA titles in college, plus National Player of the Year."),
    ("c2", "", "Stat 2: Drafted 33rd overall. A 2nd-round pick."),
    ("c3", "", "Stat 3: 45 points in a title-clinching Finals Game 5. Unanimous Finals MVP."),
    ("count", "", "Final answer?"),
    ("reveal", "", "It's Jalen Brunson!"),
    ("take", "", "The take: Brunson is already a bigger Knicks legend than Ewing."),
    ("outro", "", "Which stat gave it away? Comment 1, 2 or 3."),
]
DUR = {"hook": 3.6, "c1": 6.2, "c2": 6.0, "c3": 6.6, "count": 3.2, "reveal": 5.0, "take": 8.4, "outro": 4.6}
CLUE_T = 4.6

CUES = [("hook", "boom", 0.1), ("hook", "whoosh", 1.0)]
for c in ("c1", "c2", "c3"):
    CUES += [(c, "whoosh", 0.05), (c, "boom", 0.55)] + [(c, "tick", 1.0 + i) for i in range(5)]
CUES += [("c2", "crowd", 2.3)]
CUES += [("count", "tick", 0.1), ("count", "tick", 1.1), ("count", "tick", 2.1), ("count", "riser", 1.6)]
CUES += [("reveal", "boom", 0.05), ("reveal", "crowd", 0.25), ("take", "whoosh", 0.1), ("take", "boom", 1.7), ("outro", "tick", 0.4)]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["brunson_a"], "c1": ["brunson_a"], "c2": ["brunson_a"], "c3": ["brunson_a"], "count": ["brunson_a"],
                "reveal": ["brunson_a"], "take": ["brunson_a"]}


def credit_line(sid): return ""


def draw_credits(d, sid):
    names = [PHOTO_CREDITS[s] for s in SCENE_PHOTOS.get(sid, [])]
    if names:
        text(d, (W // 2, 1700), "Photo: " + " · ".join(names) + ", via Wikimedia Commons", M(24, 600), SOFT, "mm")


SIL = f"{HERE}/photos_{NAME}/_brunson_a_cut.png"
REV = f"{HERE}/photos_{NAME}/_brunson_a_cut.png"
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
    text(d, (cx, y + int(s.height * 0.24)), "?", A(int(200 * pulse)), NEON, "mm", stroke=6, sfill=INK)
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
        d = mystery(img, 1240, W // 2, H - 1240 + 40, lt)
        text(d, (W // 2, 250 + dy), "NAME THIS", A(int(120 * (0.6 + 0.4 * k))), WHITE, "mm", stroke=4, sfill=INK)
        text(d, (W // 2, 400 + dy), "NBA STAR", A(int(150 * (0.6 + 0.4 * k))), NEON, "mm", stroke=4, sfill=INK)
        if lt > 1.0:
            x0 = slide(lt, 1.0, 600)
            pill(d, W // 2 + x0, 540, "3 CLUES · 5 SECONDS EACH", 44, fg=INK, bgc=WHITE, anchor="m")

    elif sid in ("c1", "c2", "c3"):
        n = int(sid[1])
        d = mystery(img, 900, W // 2, H - 900 + 40, lt)
        clue_head(d, n, dy)
        if sid == "c1":
            d = clue_card(img, lt, "COLLEGE · 2016 & 2018", "2 NCAA TITLES", "+ 2018 National Player of the Year", "WON THE WOODEN AWARD", 2.0, 140)
        elif sid == "c2":
            d = clue_card(img, lt, "2018 NBA DRAFT", "PICK No. 33", "a 2nd-round pick", "32 PLAYERS WENT BEFORE HIM", 2.0, 160)
        else:
            d = clue_card(img, lt, "NBA FINALS · GAME 5", "45 POINTS", "in the title-clinching win", "UNANIMOUS FINALS MVP · 11 OF 11", 2.2, 160)
        countdown(d, lt, 0.6, 880)

    elif sid == "count":
        d = mystery(img, 900, W // 2, H - 900 + 40, lt)
        text(d, (W // 2, 250 + dy), "FINAL ANSWER?", A(130), WHITE, "mm")
        nn = max(1, 3 - int(lt))
        kk = back((lt % 1.0) / 0.3)
        d.ellipse((W // 2 - 150, 390, W // 2 + 150, 690), fill=PANEL, outline=NEON, width=12)
        text(d, (W // 2, 545), str(nn), A(int(220 * min(1.1, 0.5 + 0.5 * kk))), NEON, "mm")

    elif sid == "reveal":
        c = load_cut(REV, 1180)
        nice_sticker(img, c, (W - c.width) // 2, H - c.height + 40, NEON)
        fade = Image.new("RGBA", (W, 380), (0, 0, 0, 0)); fd = ImageDraw.Draw(fade)
        for i in range(380): fd.line((0, i, W, i), fill=CHAR2 + (int(235 * min(1, i / 260)),))
        img.paste(fade, (0, H - 380), fade)
        d = ImageDraw.Draw(img)
        stamp2(img, "JALEN BRUNSON!", W // 2, 300, lt, 0.05, NEON, 92, 4)
        d = ImageDraw.Draw(img)
        if lt > 0.9:
            pill(d, W // 2, 480, "KNICKS · No. 11", 42, fg=INK, bgc=WHITE, anchor="m")
        if lt > 1.6:
            pill(d, W // 2, 560, "2026 FINALS MVP", 38, fg=INK, bgc=NEON, anchor="m")

    elif sid == "take":
        fk.polaroid(img, v, "brunson_a", W - 270, 1130, 300, 390, -5, prog, back((lt - 0.2) / 0.35))
        x0 = slide(lt, 0.1, 900)
        d = glow_rect(img, (60 + x0, 200, W - 60 + x0, 880), 30)
        d.rounded_rectangle((100 + x0, 240, 430 + x0, 335), 16, fill=NEON)
        text(d, (265 + x0, 288), "THE TAKE:", A(66), INK, "mm")
        text(d, (100 + x0, 410), "BRUNSON IS ALREADY A", A(74), WHITE, "lm")
        text(d, (100 + x0, 505), "BIGGER KNICKS LEGEND", A(84), NEON, "lm")
        text(d, (100 + x0, 595), "THAN PATRICK EWING.", A(84), NEON, "lm")
        if lt > 1.8:
            d.rounded_rectangle((100 + x0, 640, W - 100 + x0, 750), 18, fill=(26, 28, 38), outline=(120, 140, 190), width=4)
            text(d, (124 + x0, 672), "EWING IN NEW YORK", M(28, 800), SOFT, "lm")
            text(d, (124 + x0, 718), "0 TITLES", M(38, 800), WHITE, "lm")
        if lt > 3.2:
            d.rounded_rectangle((100 + x0, 762, W - 100 + x0, 862), 18, fill=(26, 28, 38), outline=NEON, width=4)
            text(d, (124 + x0, 792), "BRUNSON", M(28, 800), SOFT, "lm")
            text(d, (124 + x0, 836), "ENDED A 53-YEAR WAIT · 45 IN THE CLINCHER", M(32, 800), NEON, "lm")
        if lt > 4.8:
            pill(d, 300, 1080, "Agree or disagree?", 34, fg=INK, bgc=WHITE, anchor="m")

    elif sid == "outro":
        text(d, (W // 2, 250 + dy), "WHICH CLUE", A(130), WHITE, "mm")
        text(d, (W // 2, 380 + dy), "GAVE IT AWAY?", A(130), NEON, "mm")
        rows = [("1", "2 NCAA titles at Villanova"), ("2", "No. 33 pick in 2018"), ("3", "45 in the Finals clincher")]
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
