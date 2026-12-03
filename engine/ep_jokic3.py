"""3 Nikola Jokic stats that sound fake (but are 100% real) — light editorial style."""
import os, math, json as _json
import ss2
import ep_rodman2 as ed
HERE = os.path.dirname(os.path.abspath(__file__))
CREAM = (241, 237, 228); INK = (20, 20, 22); PINK = (158, 32, 48); NAVY = (13, 34, 64)
GOLD = (254, 197, 36); GREY = (120, 114, 104); WHITE = (255, 255, 255); ORANGE = (232, 112, 36)
ss2.set_theme(style="light", bg1=CREAM, bg2=CREAM, dots=(219, 213, 200), card=WHITE, acc=PINK,
              neg=PINK, white=WHITE, grey=GREY, ink=INK, logo=GOLD, bar=INK, handle=INK,
              src=(140, 134, 122), credit_size=17, jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.2,
              font_head=f"{HERE}/fonts/Poppins-ExtraBold.ttf", font_body=f"{HERE}/fonts/Poppins-SemiBold.ttf")
from ss2 import *
from PIL import ImageFilter

NAME = "jokic3"
DATE = ""
JERSEY = ""
SPEED = 1.04
SOURCE = "Sources: NBA.com · ESPN · CBS Sports · Sports Illustrated"
title, card = ed.title, ed.card
from cutouts import load_cut, nice_sticker
GAP = {"hook": 0.3, "one": 0.15, "mvp": 0.35, "two": 0.35, "three": 0.35}

SCENES = [
    ("hook",
     "Three Nikola Yokitch stats that sound fake, but are one hundred percent real.",
     "3 Nikola Jokić stats that sound fake, but are 100% real."),
    ("one",
     "Number one. Yokitch was drafted forty-first overall, and ESPN was showing a Taco Bell commercial when his pick came in.",
     "Number 1. Jokić was drafted 41st overall, and ESPN was showing a Taco Bell commercial when his pick came in."),
    ("mvp",
     "He went on to win three MVPs. The lowest draft pick to ever win the award.",
     "He went on to win three MVPs. The lowest draft pick to ever win the award."),
    ("two",
     "Number two. Thirty-one points, twenty-one rebounds, twenty-two assists, in one game. The first thirty, twenty, twenty game in NBA history.",
     "Number 2. 31 points, 21 rebounds, 22 assists, in one game. The first 30-20-20 game in NBA history."),
    ("three",
     "Number three. Last season, a center led the NBA in assists. He led it in rebounds too. Nobody had ever led both in the same season.",
     "Number 3. Last season, a center led the NBA in assists. He led it in rebounds too. Nobody had ever led both in the same season."),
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
        ("one", "tick", at("one", "41st")), ("one", "boom", at("one", "Taco")),
        ("mvp", "boom", at("mvp", "three")), ("mvp", "boom", at("mvp", "lowest")),
        ("two", "tick", at("two", "31")), ("two", "tick", at("two", "21")), ("two", "tick", at("two", "22")),
        ("two", "boom", at("two", "first")), ("two", "crowd", at("two", "first") + 0.4),
        ("three", "riser", 0.0), ("three", "boom", at("three", "assists")), ("three", "boom", at("three", "Nobody")),
        ("outro", "tick", at("outro", "1,")), ("outro", "tick", at("outro", "2,")), ("outro", "tick", at("outro", "3?"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["jokic_ft", "jokic_b"], "one": ["jokic_ft"], "mvp": ["jokic_b"],
                "two": ["jokic_ft"], "three": ["jokic_b"], "outro": ["jokic_ft", "jokic_b"]}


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


FOCUS = {"jokic_ft": (0.5, 0.3), "jokic_b": (0.6, 0.45)}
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


def stat_card(d, x0, y, label, val, col, sub=None, w=440, h=230):
    card(d, (x0, y, x0 + w, y + h))
    text(d, (x0 + 30, y + 46), label, M(26, 700), GREY, "lm")
    text(d, (x0 + 30, y + 135), val, A(96), col, "lm")
    if sub: text(d, (x0 + 30, y + 200), sub, M(24, 700), GREY, "lm")


def slide(lt, st, dist=500):
    return int((1 - min(1.0, back((lt - st) / 0.3))) * dist)


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        title(d, 230, [[("3 Nikola Jokić stats", "ink")], [("that sound ", "ink"), ("FAKE.", ("box", PINK))]], 88, a, dy)
        for i, (slot, cx, cy, rot) in enumerate([("jokic_b", 320, 860, -7), ("jokic_ft", 760, 840, 6)]):
            polaroid(img, v, slot, cx, cy, 400, 500, rot, prog, back((lt - 0.15 - i * 0.3) / 0.35))
        stamp(img, "100% REAL", W // 2, 1230, lt, at("hook", "real") - 0.15, PINK, 96, -7, fill=WHITE)

    elif sid == "one":
        num_title(d, 1, a, dy, "The steal of all time")
        b = cut("jokic_ft", 900)
        k = min(1.0, back(lt / 0.4)); x = int(W - b.width + 120 + (1 - k) * 500)
        nsticker(img, b, x, 1450 - b.height, NAVY); d = ImageDraw.Draw(img)
        st = at("one", "41st") - 0.5
        if lt > st:
            x0 = 60 - slide(lt, st)
            card(d, (x0, 560, x0 + 460, 840))
            text(d, (x0 + 30, 608), "DRAFT PICK", M(26, 700), GREY, "lm")
            text(d, (x0 + 30, 720), f"No. {count(lt, st, 0.9, 41)}", A(110), PINK, "lm")
            text(d, (x0 + 30, 800), "Round 2 · 2014 draft", M(26, 700), GREY, "lm")
        s2 = at("one", "ESPN") - 0.3
        if lt > s2:
            x0 = 60 - slide(lt, s2)
            card(d, (x0, 880, x0 + 480, 1130), fill=(255, 247, 222))
            text(d, (x0 + 30, 928), "ON TV DURING HIS PICK:", M(26, 700), GREY, "lm")
            text(d, (x0 + 30, 1010), "A TACO BELL", A(56), NAVY, "lm")
            text(d, (x0 + 30, 1080), "COMMERCIAL", A(56), NAVY, "lm")

    elif sid == "mvp":
        title(d, 230, [[("3", ("box", GOLD)), (" MVPs.", "ink")]], 110, a, dy)
        polaroid(img, v, "jokic_b", 300, 800, 400, 520, -5, prog, back(lt / 0.35)); d = ImageDraw.Draw(img)
        st = at("mvp", "three") - 0.3
        for j, yr in enumerate(["2021", "2022", "2024"]):
            s = st + j * 0.18
            if lt < s: continue
            y = 520 + j * 170; x0 = 590 + slide(lt, s, 400)
            card(d, (x0, y, x0 + 430, y + 140), fill=WHITE)
            d.ellipse((x0 + 24, y + 30, x0 + 104, y + 110), fill=GOLD)
            text(d, (x0 + 64, y + 72), "MVP", M(24, 800), INK, "mm")
            text(d, (x0 + 130, y + 72), yr, A(72), NAVY, "lm")
        s2 = at("mvp", "lowest") - 0.2
        if lt > s2:
            x0 = 60 - slide(lt, s2)
            card(d, (x0, 1150, W - 60, 1370), fill=(255, 247, 222))
            text(d, (x0 + 36, 1205), "LOWEST DRAFT PICK EVER TO WIN MVP", M(32, 800), PINK, "lm")
            text(d, (x0 + 36, 1290), "No. 41", A(80), NAVY, "lm")
            text(d, (x0 + 290, 1290), "Next lowest: No. 15", M(30, 700), GREY, "lm")
            text(d, (x0 + 290, 1335), "(Steve Nash, Giannis)", M(26, 600), GREY, "lm")

    elif sid == "two":
        num_title(d, 2, a, dy, "One single game")
        b = cut("jokic_ft", 860)
        k = min(1.0, back(lt / 0.4)); x = int(-150 - (1 - k) * 500)
        nsticker(img, b, x, 1450 - b.height, GOLD); d = ImageDraw.Draw(img)
        for j, (w_, n, lab, col) in enumerate([("31", 31, "POINTS", PINK), ("21", 21, "REBOUNDS", NAVY), ("22", 22, "ASSISTS", PINK)]):
            s = at("two", w_) - 0.25
            if lt < s: continue
            y = 520 + j * 220; x0 = W - 440 + slide(lt, s, 400)
            card(d, (x0, y, x0 + 380, y + 190))
            text(d, (x0 + 30, y + 95), str(count(lt, s, 0.5, n)), A(120), col, "lm")
            text(d, (x0 + 200, y + 95), lab, M(30, 800), GREY, "lm")
        stamp(img, "FIRST EVER", 640, 1250, lt, at("two", "first") - 0.1, PINK, 84, -7, fill=WHITE)

    elif sid == "three":
        num_title(d, 3, a, dy, "No. 1 in both")
        polaroid(img, v, "jokic_b", 780, 1010, 360, 470, 6, prog, back(lt / 0.35)); d = ImageDraw.Draw(img)
        s1 = at("three", "assists") - 0.3
        if lt > s1:
            x0 = 60 - slide(lt, s1)
            card(d, (x0, 540, x0 + 500, 780))
            text(d, (x0 + 30, 588), "ASSISTS PER GAME", M(26, 700), GREY, "lm")
            text(d, (x0 + 30, 690), "10.7", A(100), PINK, "lm")
            pill(d, x0 + 270, 670, "No. 1", 40, fg=INK, bgc=GOLD)
        s2 = at("three", "rebounds") - 0.3
        if lt > s2:
            x0 = 60 - slide(lt, s2)
            card(d, (x0, 820, x0 + 500, 1060))
            text(d, (x0 + 30, 868), "REBOUNDS PER GAME", M(26, 700), GREY, "lm")
            text(d, (x0 + 30, 970), "12.9", A(100), NAVY, "lm")
            pill(d, x0 + 270, 950, "No. 1", 40, fg=INK, bgc=GOLD)
        if lt > s1:
            text(d, (310, 1110), "2025-26 season", M(26, 700), GREY, "mm")
        stamp(img, "NEVER DONE BEFORE", W // 2, 1300, lt, at("three", "Nobody") - 0.1, PINK, 70, -6, fill=WHITE)

    elif sid == "outro":
        title(d, 230, [[("Which is the", "ink")], [("craziest?", ("box", PINK))]], 100, a, dy)
        rows = [("jokic_ft", "Picked 41st, won 3 MVPs", GOLD), ("jokic_b", "First 30-20-20 game ever", NAVY),
                ("jokic_ft", "No. 1 in rebounds AND assists", PINK)]
        for i, (slot, s, col) in enumerate(rows):
            st = 0.2 + i * 0.25
            if lt < st: continue
            y = 520 + i * 250
            x0 = 60 + slide(lt, st, 400)
            hi = lt > at("outro", f"{i + 1}" + ("?" if i == 2 else ","), 1) - 0.1 and lt < at("outro", "Comment")
            card(d, (x0, y, W - 60, y + 220), fill=(255, 247, 222) if hi else WHITE)
            ph = v.photos.ken(slot, (180, 180), prog, focus=FOCUS[slot] if slot == "jokic_b" else (0.5, 0.15), zoom=(1.0, 1.05))
            img.paste(ph, (x0 + 20, y + 20)); d = ImageDraw.Draw(img)
            d.ellipse((x0 + 150, y + 140, x0 + 220, y + 210), fill=col, outline=WHITE, width=5)
            text(d, (x0 + 185, y + 176), str(i + 1), A(40), INK if col == GOLD else WHITE, "mm")
            text(d, (x0 + 240, y + 110), s, A(36), INK, "lm")
        if lt > at("outro", "follow") - 0.2:
            text(d, (W // 2, 1340), "Comment 1, 2 or 3 · Follow @sportssauce", M(32, 700), GREY, "mm")

    draw_credits(ImageDraw.Draw(img), sid)
