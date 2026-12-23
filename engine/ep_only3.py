"""3 things only ONE NBA player has ever done (Luka 60-21-10, Jordan 6 FMVPs, Wilt 100). Cream editorial, deep teal + coral + gold."""
import os, json as _json
import ss2
import ep_rodman2 as ed
HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = (246, 240, 226); INK = (18, 28, 30); RED = (0, 110, 112); GOLD = (232, 168, 38); WINE = (226, 88, 64)
GREY = (104, 108, 118); WHITE = (255, 255, 255); ROSE = (220, 240, 236); SLATE = (150, 150, 156)
ss2.set_theme(style="light", bg1=PAPER, bg2=PAPER, dots=(226, 214, 192), card=WHITE, acc=RED,
              neg=RED, white=WHITE, grey=GREY, ink=INK, logo=GOLD, bar=INK, handle=INK,
              src=(140, 132, 120), credit_size=17, jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.2,
              font_head=f"{HERE}/fonts/Poppins-ExtraBold.ttf", font_body=f"{HERE}/fonts/Poppins-SemiBold.ttf")
from ss2 import *
from PIL import ImageFilter
from cutouts import load_cut, nice_sticker

NAME = "only3"
DATE = ""
JERSEY = ""
SPEED = 1.18
SOURCE = "Sources: NBA.com · CBS Sports · Yahoo · SI · NPR · theScore · The Analyst"
title, card = ed.title, ed.card
GAP = {"hook": 0.3, "one": 0.35, "two": 0.35, "three": 0.35, "take": 0.35}

SCENES = [
    ("hook",
     "Three things only ONE player in NBA history has ever done. Number three hasn't been touched in sixty-four years.",
     "3 things only ONE player in NBA history has ever done. Number 3 hasn't been touched in 64 years."),
    ("one",
     "Number one. Sixty points, twenty-one rebounds, ten assists. Luka Donchich did it for Dallas in twenty twenty-two, in an overtime win over the Knicks. The first sixty, twenty, ten game ever. Nobody has done it since.",
     "Number 1. 60 points, 21 rebounds, 10 assists. Luka Dončić did it for Dallas in 2022, in an overtime win over the Knicks. The first 60-20-10 game ever. Nobody has done it since."),
    ("two",
     "Number two. Six Finals MVPs. Michael Jordan won it in nineteen ninety-one, ninety-two, ninety-three, ninety-six, ninety-seven and ninety-eight. LeBron James is next, with four.",
     "Number 2. 6 Finals MVPs. Michael Jordan won it in 1991, '92, '93, '96, '97 and '98. LeBron James is next, with 4."),
    ("three",
     "Number three. One hundred points in one game. Wilt Chamberlain, March second, nineteen sixty-two. In March twenty twenty-six, Bam Adebayo dropped eighty-three, the second most ever. Still seventeen short.",
     "Number 3. 100 points in one game. Wilt Chamberlain, March 2, 1962. In March 2026, Bam Adebayo dropped 83, the second most ever. Still 17 short."),
    ("take",
     "The take: Luka's line gets matched first. Jordan's six is safer. But Wilt's hundred never falls. If eighty-three couldn't reach it, nothing will.",
     "The take: Luka's line gets matched first. Jordan's 6 is safer. But Wilt's 100 never falls. If 83 couldn't reach it, nothing will."),
    ("outro",
     "Which one falls first? One, two, or three? Comment below, and follow Sports Sauce.",
     "Which one falls first? 1, 2, or 3? Comment below, and follow Sports Sauce."),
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


CUES = [("hook", "tick", at("hook", "3")), ("hook", "boom", at("hook", "ONE")), ("hook", "whoosh", at("hook", "64")),
        ("one", "riser", 0.0), ("one", "boom", at("one", "60")), ("one", "tick", at("one", "21")), ("one", "tick", at("one", "10")), ("one", "boom", at("one", "first")), ("one", "whoosh", at("one", "Nobody")),
        ("two", "boom", at("two", "6")), ("two", "tick", at("two", "1991,")), ("two", "tick", at("two", "'93,")), ("two", "tick", at("two", "'96,")), ("two", "tick", at("two", "'98.")), ("two", "whoosh", at("two", "LeBron")),
        ("three", "riser", 0.0), ("three", "boom", at("three", "100")), ("three", "tick", at("three", "1962.")), ("three", "boom", at("three", "83,")), ("three", "crowd", at("three", "short.")),
        ("take", "boom", at("take", "take:")), ("take", "tick", at("take", "Jordan's")), ("take", "boom", at("take", "never")),
        ("outro", "tick", at("outro", "falls"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["l_lak", "mj_97", "wilt"], "one": ["l_lak"], "two": ["mj_97", "mj_84"], "three": ["wilt"],
                "take": ["wilt"], "outro": ["l_lak", "mj_97", "wilt"]}


def credit_line(sid):
    return ""


def draw_credits(d, sid):
    names = [PHOTO_CREDITS[s] for s in SCENE_PHOTOS.get(sid, []) if s in PHOTO_CREDITS]
    if not names: return
    line = "Photo: " + " · ".join(names) + ", via Wikimedia Commons"
    text(d, (W // 2, H - 100), line, M(18 if len(names) < 3 else 14, 600), ss2.TH["src"], "mm")


_CUTS = {}
def cut(slot, h):
    k = (slot, h)
    if k not in _CUTS:
        fn = {"luka": "_l_lak_cut2.png", "mj": "_mj_97_cut.png", "wilt": "_wilt_cut.png"}[slot]
        _CUTS[k] = load_cut(f"{HERE}/photos_{NAME}/{fn}", h)
    return _CUTS[k]


def nsticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return nice_sticker(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); nice_sticker(c, layer, x, y, shadow); img.paste(c, (0, 0), c)


FOCUS = {"mj_84": (0.5, 0.35), "wilt": (0.5, 0.3), "l_smile": (0.5, 0.3)}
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
    text(d, (x + 106, y + 36), f"ONLY 1 · {n}/3", M(28, 800), WHITE, "mm")


def onebadge(d, cx, cy, r, a=1.0):
    d.ellipse((cx - r - 8, cy - r - 8, cx + r + 8, cy + r + 8), fill=GOLD)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=RED)
    text(d, (cx, cy - r * 0.18), "1", A(int(r * 1.05)), WHITE, "mm")
    text(d, (cx, cy + r * 0.58), "ONLY", M(max(16, r // 4), 800), WHITE, "mm")


def statbox(d, x, y, w, h, big, lab, col, lt, s, target=None):
    if lt < s: return
    x0 = x - slide(lt, s)
    card(d, (x0, y, x0 + w, y + h), fill=WHITE)
    d.rectangle((x0, y + h - 14, x0 + w, y + h), fill=col)
    val = str(int(count(lt, s, 0.45, target))) if target else big
    text(d, (x0 + w // 2, y + h * 0.42), val, A(int(h * 0.5)), col, "mm")
    text(d, (x0 + w // 2, y + h * 0.78), lab, M(26, 800), GREY, "mm")


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        title(d, 210, [[("Only ", "ink"), ("ONE", ("box", RED)), (" player", "ink")], [("has ever", "ink")], [("done these.", "ink")]], 96, a, dy)
        for j, (slot, h, xr) in enumerate([("luka", 620, 0.02), ("wilt", 660, 0.36), ("mj", 700, 0.66)]):
            st = 0.15 + j * 0.18
            if lt < st: continue
            b = cut(slot, h)
            k = min(1.0, back((lt - st) / 0.4)); x = int(W * xr - 60); y = 1560 - b.height + int((1 - k) * 600)
            nsticker(img, b, x, y, RED if j != 1 else WINE)
        d = ImageDraw.Draw(img)
        s = at("hook", "64") - 0.3
        if lt > s:
            pill(d, 70 - slide(lt, s), 640, "No. 3: untouched for 64 years", 36, fg=WHITE, bgc=WINE)

    elif sid == "one":
        title(d, 215, [[("60-20-10", ("box", RED))]], 92, a, dy)
        b = cut("luka", 820)
        k = min(1.0, back((lt - 0.1) / 0.4)); x = int(W - b.width * 0.72 + (1 - k) * 500)
        nsticker(img, b, x, 1560 - b.height, RED); d = ImageDraw.Draw(img)
        for j, (lab, key, tg) in enumerate([("POINTS", "60", 60), ("REBOUNDS", "21", 21), ("ASSISTS", "10", 10)]):
            statbox(d, 60, 420 + j * 205, 380, 185, None, lab, RED if j != 1 else WINE, lt, at("one", key) - 0.3, tg)
        s = at("one", "overtime") - 0.3
        if lt > s:
            pill(d, 60 - slide(lt, s), 1060, "2022 · Dallas · OT win vs Knicks", 32, fg=WHITE, bgc=INK)
        stamp(img, "FIRST EVER", 300, 1240, lt, at("one", "first") - 0.1, RED, 64, -6, fill=WHITE)
        stamp(img, "0 SINCE", 300, 1400, lt, at("one", "Nobody") - 0.1, WINE, 56, 5, fill=WHITE)

    elif sid == "two":
        title(d, 215, [[("6 Finals MVPs", ("box", RED))]], 80, a, dy)
        b = cut("mj", 860)
        k = min(1.0, back((lt - 0.1) / 0.4)); x = int(W - b.width * 0.70 + (1 - k) * 500)
        nsticker(img, b, x, 1560 - b.height, RED); d = ImageDraw.Draw(img)
        yrs = [("1991", "1991,"), ("1992", "'92,"), ("1993", "'93,"), ("1996", "'96,"), ("1997", "'97"), ("1998", "'98.")]
        for j, (yr, key) in enumerate(yrs):
            s = at("two", key) - 0.25
            if lt < s: continue
            r_, c_ = divmod(j, 2)
            x0 = 60 + c_ * 250 - slide(lt, s, 300); y0 = 430 + r_ * 170
            card(d, (x0, y0, x0 + 230, y0 + 150), fill=WHITE)
            d.ellipse((x0 + 20, y0 + 45, x0 + 80, y0 + 105), fill=GOLD)
            text(d, (x0 + 50, y0 + 76), str(j + 1), M(30, 800), INK, "mm")
            text(d, (x0 + 155, y0 + 75), yr, A(56), RED, "mm")
        s = at("two", "LeBron") - 0.3
        if lt > s:
            x0 = 60 - slide(lt, s)
            card(d, (x0, 970, x0 + 540, 1130), fill=INK, outline=INK)
            text(d, (x0 + 30, 1020), "NEXT BEST", M(28, 800), GOLD, "lm")
            text(d, (x0 + 30, 1085), "LeBron James: 4", A(54), WHITE, "lm")
        polaroid(img, v, "mj_84", 250, 1330, 260, 200, -5, prog, back((lt - 0.6) / 0.35) if lt > 0.6 else 0); d = ImageDraw.Draw(img)

    elif sid == "three":
        title(d, 215, [[("100 points", ("box", WINE))]], 88, a, dy)
        polaroid(img, v, "wilt", 830, 1180, 330, 420, 5, prog, back((lt - 0.2) / 0.35) if lt > 0.2 else 0); d = ImageDraw.Draw(img)
        s = at("three", "1962.") - 0.3
        if lt > s:
            pill(d, 60 - slide(lt, s), 410, "March 2, 1962", 38, fg=WHITE, bgc=INK)
        # ladder bars
        s1 = at("three", "100") - 0.2; s2 = at("three", "83,") - 0.3
        maxw = 560
        if lt > s1:
            w1 = int(maxw * ease(min(1, (lt - s1) / 0.6)))
            d.rounded_rectangle((60, 520, 60 + max(w1, 30), 640), 16, fill=WINE)
            text(d, (80, 580), "WILT  100", A(58), WHITE, "lm")
        if lt > s2:
            w2 = int(maxw * 0.83 * ease(min(1, (lt - s2) / 0.6)))
            d.rounded_rectangle((60, 670, 60 + max(w2, 30), 790), 16, fill=RED)
            text(d, (80, 730), "BAM  83", A(58), WHITE, "lm")
            text(d, (60, 830), "2nd most ever · 2026", M(30, 800), GREY, "lm")
        s3 = at("three", "short.") - 0.3
        if lt > s3:
            gx = 60 + int(maxw * 0.83)
            d.line((gx, 660, gx, 960), fill=INK, width=4); d.line((60 + maxw, 500, 60 + maxw, 960), fill=INK, width=4)
            d.line((gx, 930, 60 + maxw, 930), fill=INK, width=4)
            text(d, ((gx + 60 + maxw) // 2, 900), "17", A(54), WINE, "mm")
        stamp(img, "17 SHORT", 300, 1150, lt, at("three", "short.") - 0.05, WINE, 72, -6, fill=WHITE)

    elif sid == "take":
        d.rounded_rectangle((60, 190 + dy, W - 60, 320 + dy), 20, fill=RED)
        text(d, (100, 255 + dy), "THE TAKE:", A(72), GOLD, "lm")
        rows = [("FALLS FIRST", "Luka's 60-20-10", "Luka's", GREY), ("SAFER", "Jordan's 6 FMVPs", "Jordan's", INK), ("NEVER FALLS", "Wilt's 100", "never", WINE)]
        for j, (tag, lab, key, col) in enumerate(rows):
            s = at("take", key) - 0.3
            if lt < s: continue
            y = 390 + j * 210; x0 = 60 - slide(lt, s)
            card(d, (x0, y, x0 + 620, y + 180), fill=WHITE if j < 2 else ROSE, outline=col if j == 2 else None)
            text(d, (x0 + 30, y + 55), tag, M(28, 800), col, "lm")
            text(d, (x0 + 30, y + 120), lab, A(56), INK, "lm")
        polaroid(img, v, "wilt", 870, 1000, 260, 340, 6, prog, back((lt - at("take", "never") + 0.3) / 0.35) if lt > at("take", "never") - 0.3 else 0); d = ImageDraw.Draw(img)
        s = at("take", "83") - 0.3
        if lt > s:
            pill(d, 60 - slide(lt, s), 1050, "83 couldn't reach it", 38, fg=WHITE, bgc=INK)

    elif sid == "outro":
        title(d, 210, [[("Which one", "ink")], [("falls ", "ink"), ("first?", ("box", RED))]], 100, a, dy)
        for j, lab in enumerate(["60-20-10 (Luka)", "6 Finals MVPs (MJ)", "100 points (Wilt)"]):
            s = 0.3 + j * 0.2
            if lt < s: continue
            y = 520 + j * 150; x0 = 60 - slide(lt, s)
            card(d, (x0, y, x0 + 640, y + 120), fill=WHITE)
            text(d, (x0 + 30, y + 60), f"{j + 1}. {lab}", M(38, 800), INK, "lm")
        for j, (slot, h, xr) in enumerate([("luka", 420, 0.05), ("wilt", 450, 0.36), ("mj", 470, 0.66)]):
            b = cut(slot, h); x = int(W * xr - 20)
            nsticker(img, b, x, 1560 - b.height, RED)
        d = ImageDraw.Draw(img)
        if lt > at("outro", "follow") - 0.2:
            text(d, (W // 2, 1000), "Comment below · Follow @sportssauce", M(32, 800), GREY, "mm")

    if sid in ("one", "two", "three"):
        onebadge(ImageDraw.Draw(img), W - 140, 270 + dy, 78)
    draw_credits(ImageDraw.Draw(img), sid)
