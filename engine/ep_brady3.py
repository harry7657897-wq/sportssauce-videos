"""3 Tom Brady stats that sound fake (but are 100% real) — light editorial style."""
import os, math, json as _json
import ss2
import ep_rodman2 as ed
HERE = os.path.dirname(os.path.abspath(__file__))
CREAM = (241, 237, 228); INK = (20, 20, 22); PINK = (198, 12, 48); NAVY = (0, 34, 68)
GOLD = (253, 185, 39); GREY = (120, 114, 104); WHITE = (255, 255, 255); ORANGE = (232, 112, 36)
ss2.set_theme(style="light", bg1=CREAM, bg2=CREAM, dots=(219, 213, 200), card=WHITE, acc=PINK,
              neg=PINK, white=WHITE, grey=GREY, ink=INK, logo=GOLD, bar=INK, handle=INK,
              src=(140, 134, 122), credit_size=17, jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.2,
              font_head=f"{HERE}/fonts/Poppins-ExtraBold.ttf", font_body=f"{HERE}/fonts/Poppins-SemiBold.ttf")
from ss2 import *
from PIL import ImageFilter

NAME = "brady3"
DATE = ""
JERSEY = ""
SPEED = 1.04
SOURCE = "Sources: NFL.com · NPR · CBS Sports · Bleacher Report"
title, card = ed.title, ed.card
from cutouts import load_cut, nice_sticker
GAP = {"hook": 0.3, "one": 0.15, "rings": 0.35, "two": 0.35, "three": 0.35}

SCENES = [
    ("hook",
     "Three Tom Brady stats that sound fake, but are one hundred percent real.",
     "3 Tom Brady stats that sound fake, but are 100% real."),
    ("one",
     "Number one. Tom Brady won more Super Bowls than any NFL franchise.",
     "Number 1. Tom Brady won more Super Bowls than any NFL franchise."),
    ("rings",
     "Brady has seven. The Patriots and the Steelers? Six each.",
     "Brady has seven. The Patriots and the Steelers? Six each."),
    ("two",
     "Number two. Six quarterbacks were drafted before him. Brady went one hundred ninety-ninth overall, in the sixth round.",
     "Number 2. Six quarterbacks were drafted before him. Brady went 199th overall, in the sixth round."),
    ("three",
     "Number three. Brady won five Super Bowl MVP awards. Still the most by any player, ever.",
     "Number 3. Brady won five Super Bowl MVP awards. Still the most by any player, ever."),
    ("outro",
     "So which one is the craziest? One, two, or three? Comment below, and follow Sports Sauce for more.",
     "So which one is the craziest? 1, 2, or 3? Comment below, and follow Sports Sauce for more."),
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


CUES = [("hook", "tick", at("hook", "fake")), ("hook", "boom", at("hook", "real")),
        ("one", "tick", at("one", "Brady")), ("one", "boom", at("one", "franchise")),
        ("rings", "boom", at("rings", "seven")), ("rings", "tick", at("rings", "Patriots")), ("rings", "tick", at("rings", "Steelers")),
        ("two", "tick", at("two", "Six")), ("two", "boom", at("two", "199th")), ("two", "crowd", at("two", "199th") + 0.4),
        ("three", "riser", 0.0), ("three", "boom", at("three", "five")), ("three", "boom", at("three", "most")),
        ("outro", "tick", at("outro", "1,")), ("outro", "tick", at("outro", "2,")), ("outro", "tick", at("outro", "3?"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["brady_a", "brady_b", "brady_c"], "one": ["brady_b"], "rings": [],
                "two": ["brady_a"], "three": ["brady_c"], "outro": ["brady_a", "brady_b", "brady_c"]}


def credit_line(sid):
    return ""          # drawn by draw_credits (wraps onto two lines when needed)


def draw_credits(d, sid):
    names = []
    for s in SCENE_PHOTOS.get(sid, []):
        c = PHOTO_CREDITS.get(s)
        if c and c not in names: names.append(c)
    if not names: return
    f = M(18, 600); col = ss2.TH["src"]
    full = "Photos: " + " · ".join(names) + ", via Wikimedia Commons"
    if tw(d, full, f) <= W - 80:
        text(d, (W // 2, H - 100), full, f, col, "mm"); return
    l1 = "Photos: " + " · ".join(names[:2]); l2 = " · ".join(names[2:]) + (", " if names[2:] else "") + "via Wikimedia Commons"
    text(d, (W // 2, H - 122), l1, f, col, "mm"); text(d, (W // 2, H - 98), l2, f, col, "mm")



_cut = {}
def cut(slot, height):
    k = (slot, height)
    if k not in _cut:
        c = Image.open(f"{HERE}/photos_{NAME}/" + CUTFILE.get(slot, f"_{slot}_cut.png")).convert("RGBA")
        c = c.crop(c.getbbox())
        _cut[k] = c.resize((int(c.width * height / c.height), height), Image.LANCZOS)
    return _cut[k]


FOCUS = {"brady_a": (0.5, 0.3), "brady_b": (0.5, 0.25), "brady_c": (0.5, 0.3)}
def polaroid(img, v, slot, cx, cy, w, h, rot, prog, appear=1.0):
    if appear <= 0: return
    ph = v.photos.ken(slot, (w, h), prog, focus=FOCUS.get(slot, (0.5, 0.4)), zoom=(1.0, 1.08))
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


def ring(d, cx, cy, r, on=True):
    col = GOLD if on else (222, 216, 204)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=col, width=max(6, r // 3))
    if on:
        d.polygon([(cx, cy - r - 16), (cx - 12, cy - r - 2), (cx + 12, cy - r - 2)], fill=(120, 200, 240))


def num_title(d, n, a, dy, sub=None):
    title(d, 230, [[("STAT ", "ink"), (f"#{n}", ("box", PINK))]] + ([[(sub, "ink")]] if sub else []), 96, a, dy)


def count(lt, start, dur, target):
    if lt < start: return 0
    return int(round(target * ease((lt - start) / dur)))



def cut(slot, h):
    return load_cut(f"{HERE}/photos_{NAME}/_{slot}_cut.png", h)


def nsticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return nice_sticker(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); nice_sticker(c, layer, x, y, shadow); img.paste(c, (0, 0), c)


def mini_qb(d, cx, cy, on):
    col = NAVY if on else (222, 216, 204)
    d.ellipse((cx - 18, cy - 44, cx + 18, cy - 8), fill=col)
    d.rounded_rectangle((cx - 28, cy - 4, cx + 28, cy + 44), 14, fill=col)


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        title(d, 230, [[("3 Tom Brady stats", "ink")], [("that sound ", "ink"), ("FAKE.", ("box", PINK))]], 88, a, dy)
        for i, (slot, cx, cy, rot) in enumerate([("brady_a", 250, 860, -8), ("brady_c", 830, 860, 7), ("brady_b", 540, 820, 0)]):
            polaroid(img, v, slot, cx, cy, 340, 420, rot, prog, back((lt - 0.15 - i * 0.25) / 0.35))
        R = at("hook", "real") - 0.15
        stamp(img, "100% REAL", W // 2, 1180, lt, R, PINK, 96, -7, fill=WHITE)

    elif sid == "one":
        num_title(d, 1, a, dy, "Rings vs. franchises")
        b = cut("brady_b", 900)
        k = min(1.0, back(lt / 0.4)); x = int(W - b.width + 40 + (1 - k) * 500)
        nsticker(img, b, x, 1450 - b.height, NAVY); d = ImageDraw.Draw(img)
        st = at("one", "Super") - 0.3
        if lt > st:
            kk = back((lt - st) / 0.3); x0 = 60 - int((1 - min(1, kk)) * 500)
            card(d, (x0, 600, x0 + 470, 900))
            text(d, (x0 + 34, 650), "SUPER BOWL WINS", M(28, 700), GREY, "lm")
            punch(d, (x0 + 34, 780), "7", 150, lt, st + 0.1, PINK, anchor="lm")
            for j in range(7):
                ring(d, x0 + 190 + (j % 4) * 72, 750 + (j // 4) * 80, 26, lt > st + 0.2 + j * 0.08)
        if lt > at("one", "franchise") - 0.2:
            pill(d, 60, 960, "More than ANY team", 40, fg=WHITE, bgc=PINK)

    elif sid == "rings":
        title(d, 230, [[("Seven ", ("box", GOLD)), ("vs. six.", "ink")]], 104, a, dy)
        rows = [("TOM BRADY", 7, PINK, at("rings", "seven") - 0.3), ("PATRIOTS", 6, NAVY, at("rings", "Patriots") - 0.3),
                ("STEELERS", 6, INK, at("rings", "Steelers") - 0.3)]
        for i, (nm, n, col, st) in enumerate(rows):
            y = 520 + i * 250
            if lt < st: continue
            k = back((lt - st) / 0.3); x0 = 60 + int((1 - min(1, k)) * 300)
            card(d, (x0, y, W - 60, y + 220), fill=(255, 247, 222) if i == 0 else WHITE)
            text(d, (x0 + 36, y + 62), nm, M(30, 700), GREY, "lm")
            text(d, (x0 + 36, y + 145), str(n), A(100), col, "lm")
            shown = min(n, int((lt - st) / 0.1))
            for j in range(7):
                ring(d, x0 + 230 + j * 102, y + 132, 34, j < shown and j < n)
        if lt > at("rings", "each") - 0.1:
            pill(d, 60, 1290, "Brady: 6 with New England + 1 with Tampa Bay", 34, fg=INK, bgc=GOLD)

    elif sid == "two":
        num_title(d, 2, a, dy, "The steal of all time")
        b = cut("brady_a", 880)
        k = min(1.0, back(lt / 0.4)); x = int(-60 - (1 - k) * 500)
        nsticker(img, b, x, 1450 - b.height, PINK); d = ImageDraw.Draw(img)
        st = at("two", "Six") - 0.3
        if lt > st:
            kk = back((lt - st) / 0.3); x0 = W - 500 + int((1 - min(1, kk)) * 500)
            card(d, (x0, 540, x0 + 440, 800))
            text(d, (x0 + 30, 588), "QBs TAKEN BEFORE HIM", M(26, 700), GREY, "lm")
            n = count(lt, st, 0.8, 6)
            text(d, (x0 + 30, 700), str(n), A(110), NAVY, "lm")
            for j in range(6):
                mini_qb(d, x0 + 190 + (j % 3) * 80, 670 + (j // 3) * 100, j < n)
        s2 = at("two", "199th") - 0.4
        if lt > s2:
            kk = back((lt - s2) / 0.3); x0 = W - 500 + int((1 - min(1, kk)) * 500)
            card(d, (x0, 840, x0 + 440, 1120))
            text(d, (x0 + 30, 888), "DRAFT PICK", M(26, 700), GREY, "lm")
            text(d, (x0 + 30, 1000), f"No. {count(lt, s2, 1.0, 199)}", A(110), PINK, "lm")
            text(d, (x0 + 30, 1080), "Round 6 · 2000 draft", M(26, 700), GREY, "lm")

    elif sid == "three":
        num_title(d, 3, a, dy, "Super Bowl MVPs")
        b = cut("brady_c", 820)
        nsticker(img, b, W - b.width + 30, 1450 - b.height, GOLD); d = ImageDraw.Draw(img)
        st = at("three", "five") - 0.3
        if lt > st:
            kk = back((lt - st) / 0.3); x0 = 60 - int((1 - min(1, kk)) * 500)
            card(d, (x0, 560, x0 + 430, 840))
            text(d, (x0 + 34, 608), "SUPER BOWL MVPs", M(26, 700), GREY, "lm")
            n = count(lt, st, 0.8, 5)
            text(d, (x0 + 34, 730), str(n), A(130), NAVY, "lm")
            for j in range(5):
                cx = x0 + 160 + j * 52; on = j < n; cy = 725
                pts = [(cx + (24 if k % 2 == 0 else 10) * math.cos(math.radians(-90 + k * 36)),
                        cy + (24 if k % 2 == 0 else 10) * math.sin(math.radians(-90 + k * 36))) for k in range(10)]
                d.polygon(pts, fill=GOLD if on else (222, 216, 204))
        stamp(img, "MOST EVER", 300, 1000, lt, at("three", "most") - 0.1, PINK, 80, -8, fill=WHITE)

    elif sid == "outro":
        title(d, 230, [[("Which is the", "ink")], [("craziest?", ("box", PINK))]], 100, a, dy)
        rows = [("brady_b", "7 rings > any NFL team", GOLD), ("brady_a", "Picked 199th, after 6 QBs", NAVY),
                ("brady_c", "5 Super Bowl MVPs", PINK)]
        for i, (slot, s, col) in enumerate(rows):
            st = 0.2 + i * 0.25
            if lt < st: continue
            y = 520 + i * 250
            kk = back((lt - st) / 0.3); x0 = 60 + int((1 - min(1, kk)) * 400)
            hi = lt > at("outro", f"{i + 1}" + ("?" if i == 2 else ","), 1) - 0.1 and lt < at("outro", "Comment")
            card(d, (x0, y, W - 60, y + 220), fill=(255, 247, 222) if hi else WHITE)
            ph = v.photos.ken(slot, (180, 180), prog, focus=(0.5, 0.2), zoom=(1.0, 1.05))
            img.paste(ph, (x0 + 20, y + 20)); d = ImageDraw.Draw(img)
            d.ellipse((x0 + 150, y + 140, x0 + 220, y + 210), fill=col, outline=WHITE, width=5)
            text(d, (x0 + 185, y + 176), str(i + 1), A(40), INK if col == GOLD else WHITE, "mm")
            text(d, (x0 + 240, y + 110), s, A(40), INK, "lm")
        if lt > at("outro", "follow") - 0.2:
            text(d, (W // 2, 1340), "Comment 1, 2 or 3 · Follow @sportssauce", M(32, 700), GREY, "mm")

    draw_credits(ImageDraw.Draw(img), sid)
