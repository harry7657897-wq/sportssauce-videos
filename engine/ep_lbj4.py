"""LeBron James — 4 things no other NBA player has ever done. Cream editorial, 76ers royal blue + gold + wine accent."""
import os, json as _json
import ss2
import ep_rodman2 as ed
HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = (248, 243, 232); INK = (14, 22, 40); RED = (0, 92, 175); GOLD = (236, 172, 32); WINE = (134, 38, 51)
GREY = (104, 108, 118); WHITE = (255, 255, 255); ROSE = (226, 238, 252); SLATE = (150, 150, 156)
ss2.set_theme(style="light", bg1=PAPER, bg2=PAPER, dots=(228, 218, 198), card=WHITE, acc=RED,
              neg=RED, white=WHITE, grey=GREY, ink=INK, logo=GOLD, bar=INK, handle=INK,
              src=(140, 132, 120), credit_size=17, jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.2,
              font_head=f"{HERE}/fonts/Poppins-ExtraBold.ttf", font_body=f"{HERE}/fonts/Poppins-SemiBold.ttf")
from ss2 import *
from PIL import ImageFilter
from cutouts import load_cut, nice_sticker

NAME = "lbj4"
DATE = ""
JERSEY = ""
SPEED = 1.28
SOURCE = "Sources: NBA.com · ESPN · CBS Sports · AP · ABS-CBN"
title, card = ed.title, ed.card
GAP = {"hook": 0.3, "one": 0.35, "two": 0.35, "three": 0.35, "four": 0.35, "take": 0.35}

SCENES = [
    ("hook",
     "Four things LeBron James has done that no other NBA player, ever, has done. The last one might never be touched.",
     "4 things LeBron James has done that no other NBA player, ever, has done. The last one might never be touched."),
    ("one",
     "Number one. Forty thousand points. He became the first player ever to reach it, on March second, twenty twenty-four, against Denver. He's still the only one.",
     "Number 1. 40,000 points. He became the first player ever to reach it, on March 2, 2024, against Denver. He's still the only one."),
    ("two",
     "Number two. Ten thousand points, ten thousand rebounds, and ten thousand assists. Nobody else is in that club.",
     "Number 2. 10,000 points, 10,000 rebounds, and 10,000 assists. Nobody else is in that club."),
    ("three",
     "Number three. Finals MVP with three different teams: Miami, Cleveland, and the Lakers. The first player ever to do it.",
     "Number 3. Finals MVP with three different teams: Miami, Cleveland, and the Lakers. The first player ever to do it."),
    ("four",
     "Number four. Twenty-four seasons. At forty-one, he's playing a record twenty-fourth, now with the seventy-sixers. Nobody else has played that many.",
     "Number 4. 24 seasons. At 41, he's playing a record 24th, now with the 76ers. Nobody else has played that many."),
    ("take",
     "The take: Jordan had the higher peak. But the most accomplished career in NBA history? That's LeBron, and it isn't close. Four records nobody else owns.",
     "The take: Jordan had the higher peak. But the most accomplished career in NBA history? That's LeBron, and it isn't close. 4 records nobody else owns."),
    ("outro",
     "Which one falls first? Comment below, and follow Sports Sauce.",
     "Which one falls first? Comment below, and follow Sports Sauce."),
]


def at(sid, word, nth=1):
    p = os.path.join(HERE, f"{NAME}_timing.json")
    if not os.path.exists(p): return 1.0
    tm = {x["id"]: x for x in _json.load(open(p))}
    cap = {s: c for s, _, c in SCENES}[sid]
    ws = cap.split(); tot = sum(len(w) + 2 for w in ws); acc = 0; seen = 0
    for w in ws:
        if word.lower() in w.lower():
            seen += 1
            if seen == nth: return (tm[sid]["end"] - tm[sid]["start"]) * acc / tot
        acc += len(w) + 2
    return 1.0


CUES = [("hook", "tick", at("hook", "4")), ("hook", "boom", at("hook", "never")),
        ("one", "riser", 0.0), ("one", "boom", at("one", "40,000")), ("one", "tick", at("one", "March")), ("one", "crowd", at("one", "only") + 0.2),
        ("two", "tick", at("two", "points,")), ("two", "tick", at("two", "rebounds,")), ("two", "boom", at("two", "assists.")), ("two", "whoosh", at("two", "Nobody")),
        ("three", "tick", at("three", "Miami")), ("three", "tick", at("three", "Cleveland")), ("three", "tick", at("three", "Lakers")), ("three", "boom", at("three", "first")),
        ("four", "riser", 0.0), ("four", "boom", at("four", "24", 2)), ("four", "tick", at("four", "76ers")), ("four", "crowd", at("four", "Nobody") + 0.3),
        ("take", "boom", at("take", "take:")), ("take", "tick", at("take", "Jordan")), ("take", "boom", at("take", "LeBron,")),
        ("outro", "tick", at("outro", "falls"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["lbj_b"], "one": ["lbj_b"], "two": ["lbj_a"], "three": ["lbj_c"],
                "four": ["allstar"], "take": ["lbj_b"], "outro": ["allstar"]}


def credit_line(sid):
    return ""


def draw_credits(d, sid):
    names = [PHOTO_CREDITS[s] for s in SCENE_PHOTOS.get(sid, []) if s in PHOTO_CREDITS]
    if not names: return
    text(d, (W // 2, H - 100), "Photo: " + " · ".join(names) + ", via Wikimedia Commons", M(18, 600), ss2.TH["src"], "mm")


_CUTS = {}
def cut(slot, h):
    k = (slot, h)
    if k not in _CUTS:
        fn = {"lbj_b": "_lbj_b_cut.png", "allstar": "_allstar_cut.png"}[slot]
        _CUTS[k] = load_cut(f"{HERE}/photos_{NAME}/{fn}", h)
    return _CUTS[k]


def nsticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return nice_sticker(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); nice_sticker(c, layer, x, y, shadow); img.paste(c, (0, 0), c)


FOCUS = {"lbj_a": (0.3, 0.3), "lbj_c": (0.55, 0.35), "lbj_b": (0.5, 0.3)}
def polaroid(img, v, slot, cx, cy, w, h, rot, prog, appear=1.0, gray=False):
    if appear <= 0: return
    ph = v.photos.ken(slot, (w, h), prog, focus=FOCUS.get(slot, (0.5, 0.4)), zoom=(1.0, 1.08))
    if gray: ph = ph.convert("L").convert("RGBA")
    pad, bot = 20, 60
    fr = Image.new("RGBA", (w + pad * 2, h + pad + bot), (255, 255, 255, 255))
    fr.paste(ph, (pad, pad))
    tape = Image.new("RGBA", (130, 40), (236, 222, 180, 210)).rotate(-8, expand=True)
    fr.alpha_composite(tape, ((fr.width - tape.width) // 2, 0))
    sc = 0.85 + 0.15 * min(1.0, appear)
    fr = fr.resize((int(fr.width * sc), int(fr.height * sc)))
    fr = fr.rotate(rot, expand=True, resample=Image.BICUBIC)
    sh = Image.new("RGBA", fr.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 70), (0, 0), fr.split()[3])
    sh = sh.filter(ImageFilter.GaussianBlur(10))
    x, y = cx - fr.width // 2, cy - fr.height // 2
    img.paste(sh, (x + 10, y + 14), sh); img.paste(fr, (x, y), fr)


def stamp(img, s, cx, cy, lt, start, col, size=90, rot=-8, fill=None):
    if lt < start: return
    b = ease((lt - start) / 0.22)
    f = A(size); dd = ImageDraw.Draw(Image.new("RGB", (5, 5)))
    w = tw(dd, s, f) + 70; h = int(size * 1.55)
    st = Image.new("RGBA", (w, h), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
    if fill: sd.rounded_rectangle((6, 6, w - 7, h - 7), 18, fill=fill)
    sd.rounded_rectangle((6, 6, w - 7, h - 7), 18, outline=col, width=10)
    sd.text((w // 2, h // 2 + 4), s, font=f, fill=col, anchor="mm")
    sc = 1.6 - 0.6 * b
    st = st.resize((int(w * sc), int(h * sc))).rotate(rot, expand=True, resample=Image.BICUBIC)
    img.paste(st, (cx - st.width // 2, cy - st.height // 2), st)


def slide(lt, st, dist=500):
    return int((1 - min(1.0, back((lt - st) / 0.3))) * dist)


def count(lt, start, dur, target):
    if lt < start: return 0
    return target * ease((lt - start) / dur)


def check(d, cx, cy, r, col=RED):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col)
    d.line((cx - r * 0.45, cy, cx - r * 0.1, cy + r * 0.38, cx + r * 0.5, cy - r * 0.4), fill=WHITE, width=max(4, r // 4))


def cross(d, cx, cy, r):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=SLATE, width=5)
    k = r * 0.42
    d.line((cx - k, cy - k, cx + k, cy + k), fill=SLATE, width=6); d.line((cx - k, cy + k, cx + k, cy - k), fill=SLATE, width=6)


def medal(d, cx, cy, r, lab, sub, col):
    d.ellipse((cx - r - 10, cy - r - 10, cx + r + 10, cy + r + 10), fill=GOLD)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col)
    text(d, (cx, cy - 12), lab, A(r // 2 + 18), WHITE, "mm")
    text(d, (cx, cy + r // 2 + 4), sub, M(22, 800), WHITE, "mm")


def season_chip(d, x, y, s="1987-88"):
    f = M(30, 800); w = tw(d, s, f) + 50
    d.rounded_rectangle((x, y, x + w, y + 58), 10, fill=INK)
    d.rectangle((x, y, x + 12, y + 58), fill=RED)
    text(d, (x + w // 2 + 6, y + 30), s, f, WHITE, "mm")



def blocks(d, x0, y0, n, lit, cols=8, sz=100, gap=14, col=RED):
    for i in range(n):
        r, c = divmod(i, cols)
        x = x0 + c * (sz + gap); y = y0 + r * (sz + gap)
        if i < lit:
            d.rounded_rectangle((x, y, x + sz, y + sz), 14, fill=GOLD if i == n - 1 else col)
            text(d, (x + sz // 2, y + sz // 2), str(i + 1), M(34, 800), INK if i == n - 1 else WHITE, "mm")
        else:
            d.rounded_rectangle((x, y, x + sz, y + sz), 14, outline=(210, 200, 182), width=4)


def num_chip(d, x, y, n):
    d.rounded_rectangle((x, y, x + 200, y + 70), 12, fill=INK)
    d.rectangle((x, y, x + 12, y + 70), fill=GOLD)
    text(d, (x + 106, y + 36), f"No. {n}/4", M(32, 800), WHITE, "mm")


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        title(d, 220, [[("4 things", "ink")], [("nobody else", ("box", RED))], [("has done.", "ink")]], 104, a, dy)
        b = cut("lbj_b", 900)
        k = min(1.0, back((lt - 0.1) / 0.4)); x = int(W - b.width * 0.78 + (1 - k) * 500)
        nsticker(img, b, x, 1540 - b.height, RED); d = ImageDraw.Draw(img)
        s = at("hook", "never") - 0.3
        if lt > s:
            x0 = 60 - slide(lt, s)
            card(d, (x0, 1010, x0 + 470, 1260), fill=WHITE)
            text(d, (x0 + 235, 1100), "NO. 4", A(110), WINE, "mm")
            text(d, (x0 + 235, 1210), "MIGHT NEVER FALL", M(28, 800), GREY, "mm")

    elif sid == "one":
        num_chip(d, 80, 190 + dy, 1)
        title(d, 290, [[("Only ", "ink"), ("one", ("box", RED))]], 100, a, dy)
        b = cut("lbj_b", 760)
        k = min(1.0, back((lt - 0.1) / 0.4)); x = int(W - b.width * 0.66 + (1 - k) * 500)
        nsticker(img, b, x, 1540 - b.height, RED); d = ImageDraw.Draw(img)
        s = at("one", "40,000") - 0.3
        if lt > s:
            x0 = 60 - slide(lt, s)
            card(d, (x0, 480, x0 + 640, 760), fill=WHITE)
            text(d, (x0 + 320, 590), f"{int(count(lt, s, 1.0, 40000)):,}", A(150), RED, "mm")
            text(d, (x0 + 320, 710), "CAREER POINTS", M(30, 800), GREY, "mm")
        s2 = at("one", "March") - 0.3
        if lt > s2:
            x0 = 60 - slide(lt, s2)
            pill(d, x0, 810, "March 2, 2024 · vs Denver", 36, fg=WHITE, bgc=INK)
        stamp(img, "STILL THE ONLY ONE", 360, 1080, lt, at("one", "only") - 0.1, WINE, 50, -5, fill=WHITE)

    elif sid == "two":
        num_chip(d, 80, 190 + dy, 2)
        title(d, 290, [[("The ", "ink"), ("10K", ("box", RED)), (" club", "ink")]], 100, a, dy)
        rows = [("POINTS", "points,"), ("REBOUNDS", "rebounds,"), ("ASSISTS", "assists.")]
        for j, (lab, key) in enumerate(rows):
            s = at("two", key) - 0.35
            if lt < s: continue
            y = 470 + j * 175; x0 = 60 - slide(lt, s)
            card(d, (x0, y, x0 + W - 120, y + 150), fill=WHITE)
            text(d, (x0 + 40, y + 75), f"{int(count(lt, s, 0.5, 10000)):,}+", A(84), RED, "lm")
            text(d, (x0 + 470, y + 75), lab, M(40, 800), INK, "lm")
            if lt > s + 0.5: check(d, x0 + W - 200, y + 75, 40, GOLD)
        polaroid(img, v, "lbj_a", 300, 1180, 330, 260, -4, prog, back((lt - at("two", "Nobody") + 0.3) / 0.35) if lt > at("two", "Nobody") - 0.3 else 0); d = ImageDraw.Draw(img)
        s = at("two", "Nobody") - 0.2
        if lt > s:
            x0 = 560 + slide(lt, s, 400)
            card(d, (x0, 1060, x0 + 440, 1300), fill=INK, outline=INK)
            text(d, (x0 + 220, 1130), "MEMBERS", M(30, 800), GOLD, "mm")
            text(d, (x0 + 220, 1225), "1", A(130), WHITE, "mm")

    elif sid == "three":
        num_chip(d, 80, 190 + dy, 3)
        title(d, 290, [[("Finals MVP", "ink")], [("3 teams", ("box", RED))]], 96, a, dy)
        tiles = [("MIAMI", "2012 · 2013", "Miami", (152, 0, 46)), ("CLEVELAND", "2016", "Cleveland", WINE),
                 ("LAKERS", "2020", "Lakers", (85, 37, 130))]
        for j, (nm, yr, key, col) in enumerate(tiles):
            s = at("three", key) - 0.3
            if lt < s: continue
            y = 560 + j * 200; x0 = 60 - slide(lt, s)
            card(d, (x0, y, x0 + 600, y + 175), fill=WHITE)
            d.rounded_rectangle((x0, y, x0 + 30, y + 175), 12, fill=col)
            text(d, (x0 + 60, y + 62), nm, A(62), col, "lm")
            text(d, (x0 + 60, y + 132), "Finals MVP · " + yr, M(30, 700), GREY, "lm")
        polaroid(img, v, "lbj_c", 850, 1010, 300, 380, 5, prog, back((lt - at("three", "Cleveland") + 0.3) / 0.35) if lt > at("three", "Cleveland") - 0.3 else 0); d = ImageDraw.Draw(img)
        stamp(img, "FIRST EVER", W // 2, 1340, lt, at("three", "first") - 0.1, RED, 70, -5, fill=WHITE)

    elif sid == "four":
        num_chip(d, 80, 190 + dy, 4)
        title(d, 290, [[("24", ("box", WINE)), (" seasons", "ink")]], 100, a, dy)
        s = at("four", "24") - 0.3
        lit = int(count(lt, s, 1.6, 24)) if lt > s else 0
        blocks(d, 70, 470, 24, lit, cols=6, sz=82, gap=12)
        b = cut("allstar", 980)
        k = min(1.0, back((lt - 0.2) / 0.4)); x = int(W - b.width + 10 + (1 - k) * 400)
        nsticker(img, b, x, 1560 - b.height, RED); d = ImageDraw.Draw(img)
        s2 = at("four", "41,") - 0.3
        if lt > s2:
            x0 = 70 - slide(lt, s2)
            card(d, (x0, 1060, x0 + 520, 1220), fill=WHITE)
            text(d, (x0 + 30, 1110), "AGE 41", A(60), RED, "lm")
            text(d, (x0 + 30, 1180), "now with the 76ers", M(30, 700), GREY, "lm")
        stamp(img, "RECORD", 330, 1350, lt, at("four", "Nobody") - 0.1, WINE, 70, -6, fill=WHITE)

    elif sid == "take":
        d.rounded_rectangle((60, 190 + dy, W - 60, 320 + dy), 20, fill=INK)
        text(d, (100, 255 + dy), "THE TAKE:", A(72), GOLD, "lm")
        b = cut("lbj_b", 760)
        k = min(1.0, back(lt / 0.4)); x = int(W - b.width * 0.62 + (1 - k) * 500)
        nsticker(img, b, x, 1540 - b.height, RED); d = ImageDraw.Draw(img)
        s = at("take", "Jordan") - 0.3
        if lt > s:
            x0 = 60 - slide(lt, s)
            card(d, (x0, 380, x0 + 560, 500), fill=WHITE)
            text(d, (x0 + 30, 440), "Higher peak: Jordan", M(36, 800), GREY, "lm")
        s2 = at("take", "most") - 0.3
        if lt > s2:
            x0 = 60 - slide(lt, s2)
            card(d, (x0, 540, x0 + 600, 900), fill=ROSE, outline=RED)
            for i, (w_, c_) in enumerate([("MOST", RED), ("ACCOMPLISHED", INK), ("CAREER: LEBRON", INK)]):
                text(d, (x0 + 30, 610 + i * 100), w_, A(66), c_, "lm")
        s3 = at("take", "records") - 0.3
        if lt > s3:
            pill(d, 70 - slide(lt, s3), 960, "4 records · 0 shared", 40, fg=WHITE, bgc=WINE)

    elif sid == "outro":
        title(d, 210, [[("Which one", "ink")], [("falls ", "ink"), ("first?", ("box", RED))]], 100, a, dy)
        b = cut("allstar", 980)
        k = min(1.0, back(lt / 0.4)); x = int(W - b.width + 10 + (1 - k) * 500)
        nsticker(img, b, x, 1560 - b.height, RED); d = ImageDraw.Draw(img)
        for j, lab in enumerate(["40,000 points", "10K / 10K / 10K", "FMVP with 3 teams", "24 seasons"]):
            s = 0.3 + j * 0.2
            if lt < s: continue
            y = 500 + j * 140; x0 = 60 - slide(lt, s)
            card(d, (x0, y, x0 + 560, y + 115), fill=WHITE)
            text(d, (x0 + 30, y + 58), f"{j + 1}. {lab}", M(36, 800), INK, "lm")
        if lt > at("outro", "follow") - 0.2:
            text(d, (70, 1110), "Comment below", M(30, 800), GREY, "lm"); text(d, (70, 1155), "Follow @sportssauce", M(30, 800), GREY, "lm")

    draw_credits(ImageDraw.Draw(img), sid)
