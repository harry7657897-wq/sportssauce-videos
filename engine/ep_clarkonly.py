"""Caitlin Clark — 4 things only she has done in WNBA history. Cream editorial 'record book' look,
Fever red + navy + gold. Format: only player ever (AI voice)."""
import os, json as _json
import ss2
import ep_rodman2 as ed
HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = (250, 245, 236); INK = (12, 30, 62); RED = (200, 16, 46); GOLD = (244, 190, 20); NAVY = (0, 45, 98)
GREY = (108, 110, 120); WHITE = (255, 255, 255); BLUSH = (252, 232, 232); SLATE = (176, 176, 184); RULE = (214, 222, 236)
ss2.set_theme(style="light", bg1=PAPER, bg2=PAPER, dots=(232, 222, 204), card=WHITE, acc=RED,
              neg=RED, white=WHITE, grey=GREY, ink=INK, logo=GOLD, bar=RED, handle=NAVY,
              src=(140, 132, 120), credit_size=17, jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.2,
              font_head=f"{HERE}/fonts/Poppins-ExtraBold.ttf", font_body=f"{HERE}/fonts/Poppins-SemiBold.ttf")
from ss2 import *
from PIL import ImageFilter
from cutouts import load_cut, nice_sticker

NAME = "clarkonly"
DATE = ""
JERSEY = ""
SPEED = 1.34
SOURCE = "Sources: ESPN · Sports Illustrated · Bleacher Report · OutKick · EssentiallySports"
title, card = ed.title, ed.card
GAP = {"hook": 0.3, "one": 0.35, "two": 0.35, "three": 0.35, "four": 0.35, "take": 0.35}

SCENES = [
    ("hook",
     "Before Caitlin Clark, no WNBA player had ever done any of these four things. Not one.",
     "Before Caitlin Clark, no WNBA player had ever done any of these 4 things. Not one."),
    ("one",
     "One. Twenty points and eight assists a game, for a whole season. Nobody in WNBA history had done it. Clark averaged twenty two point three and eight point three.",
     "1. 20 points and 8 assists a game, for a whole season. Nobody in WNBA history had done it. Clark averaged 22.3 and 8.3."),
    ("two",
     "Two. Eight hundred points and three hundred assists in one season. Another first. She finished with eight hundred ninety one and three hundred thirty three.",
     "2. 800 points and 300 assists in one season. Another first. She finished with 891 and 333."),
    ("three",
     "Three. Forty five points and ten assists, against Seattle in July. The first forty point, ten assist game in league history.",
     "3. 45 points and 10 assists, against Seattle in July. The first 40-point, 10-assist game in league history."),
    ("four",
     "Four. Thirty points and ten assists in a game. Clark has done it five times. Every other player in WNBA history, combined? Four.",
     "4. 30 points and 10 assists in a game. Clark has done it 5 times. Every other player in WNBA history, combined? 4."),
    ("take",
     "The take: she's already the best scoring passer the WNBA has ever seen. Four records, all hers alone, and she's played just three seasons.",
     "The take: she's already the best scoring passer the WNBA has ever seen. 4 records, all hers alone, and she's played just 3 seasons."),
    ("outro",
     "Which one is the most impressive? Comment below, and follow Sports Sauce.",
     "Which one is the most impressive? Comment below, and follow Sports Sauce."),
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


CUES = [("hook", "tick", at("hook", "4")), ("hook", "boom", at("hook", "Not")),
        ("one", "tick", at("one", "20")), ("one", "tick", at("one", "8", 2)), ("one", "whoosh", at("one", "Nobody")), ("one", "boom", at("one", "22.3")),
        ("two", "riser", 0.0), ("two", "boom", at("two", "first.")), ("two", "tick", at("two", "891")), ("two", "tick", at("two", "333")),
        ("three", "boom", at("three", "45")), ("three", "tick", at("three", "Seattle")), ("three", "crowd", at("three", "first") + 0.2),
        ("four", "tick", at("four", "5")), ("four", "whoosh", at("four", "Every")), ("four", "boom", at("four", "4.", 2)),
        ("take", "boom", at("take", "take:")), ("take", "tick", at("take", "records,")),
        ("outro", "tick", at("outro", "impressive?"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["clark_b"], "one": ["clark_b"], "two": ["clark_b"], "three": ["clark_c"],
                "four": ["clark_a"], "take": ["clark_b"], "outro": ["clark_b"]}


def credit_line(sid):
    return ""


def draw_credits(d, sid):
    names = [PHOTO_CREDITS[s] for s in SCENE_PHOTOS.get(sid, []) if s in PHOTO_CREDITS]
    if not names: return
    text(d, (W // 2, H - 100), "Photo: " + " · ".join(names) + ", via Wikimedia Commons", M(18, 600), ss2.TH["src"], "mm")


_CUTS = {}
def cut(h):
    if h not in _CUTS: _CUTS[h] = load_cut(f"{HERE}/photos_{NAME}/_clark_b_cut.png", h)
    return _CUTS[h]


def nsticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return nice_sticker(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); nice_sticker(c, layer, x, y, shadow); img.paste(c, (0, 0), c)


FOCUS = {"clark_a": (0.45, 0.3), "clark_c": (0.55, 0.3)}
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


def seal(img, cx, cy, lt, start, top="FIRST", bot="EVER", r=120, rot=-12):
    """Round red wax-seal style stamp."""
    if lt < start: return
    b = ease((lt - start) / 0.22)
    S = r * 2 + 40
    st = Image.new("RGBA", (S, S), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
    c = S // 2
    n = 28
    pts = []
    for i in range(n * 2):
        ang = math.pi * i / n; rr = r + 14 if i % 2 == 0 else r + 2
        pts.append((c + rr * math.cos(ang), c + rr * math.sin(ang)))
    sd.polygon(pts, fill=RED)
    sd.ellipse((c - r + 14, c - r + 14, c + r - 14, c + r - 14), outline=WHITE, width=5)
    sd.text((c, c - 26), top, font=A(int(r * 0.42)), fill=WHITE, anchor="mm")
    sd.text((c, c + 38), bot, font=M(int(r * 0.24), 800), fill=GOLD, anchor="mm")
    sc = 1.7 - 0.7 * b
    st = st.resize((int(S * sc), int(S * sc))).rotate(rot, expand=True, resample=Image.BICUBIC)
    img.paste(st, (cx - st.width // 2, cy - st.height // 2), st)


def slide(lt, st, dist=500):
    return int((1 - min(1.0, back((lt - st) / 0.3))) * dist)


def count(lt, start, dur, target):
    if lt < start: return 0
    return target * ease((lt - start) / dur)


def tab(d, y, n, dy=0):
    """Record-book index tab on the left edge: red tab with 'ONLY HER' + n/4."""
    d.rounded_rectangle((-20, y + dy, 330, y + 86 + dy), 18, fill=RED)
    text(d, (30, y + 43 + dy), "ONLY HER", M(34, 800), WHITE, "lm")
    d.rounded_rectangle((220, y + 14 + dy, 312, y + 72 + dy), 12, fill=WHITE)
    text(d, (266, y + 44 + dy), f"{n}/4", M(30, 800), RED, "mm")
    for i in range(4):
        cx = 380 + i * 40
        d.ellipse((cx - 11, y + 32 + dy, cx + 11, y + 54 + dy), fill=RED if i < n else (226, 214, 196))


def book(d, box, label):
    """White 'record book' page with red spine, navy label strip and faint ruled lines."""
    x0, y0, x1, y1 = box
    d.rounded_rectangle((x0 + 10, y0 + 12, x1 + 10, y1 + 12), 18, fill=(226, 216, 198))
    d.rounded_rectangle(box, 18, fill=WHITE, outline=INK, width=4)
    d.rectangle((x0 + 2, y0 + 2, x0 + 26, y1 - 2), fill=RED)
    for yy in range(y0 + 130, y1 - 20, 62):
        d.line((x0 + 50, yy, x1 - 30, yy), fill=RULE, width=2)
    text(d, (x0 + 56, y0 + 52), label, M(28, 800), NAVY, "lm")
    d.line((x0 + 56, y0 + 88, x1 - 30, y0 + 88), fill=INK, width=3)


def meter(d, x, y, w, val, vmax, thr, lab, lt, s):
    """Horizontal bar that fills to val with a dashed threshold line at thr."""
    if lt < s: return
    h = 70
    d.rounded_rectangle((x, y, x + w, y + h), 14, fill=(240, 236, 228))
    k = ease((lt - s) / 0.9)
    fw = int(w * val / vmax * k)
    if fw > 20: d.rounded_rectangle((x, y, x + fw, y + h), 14, fill=RED)
    tx = x + int(w * thr / vmax)
    for yy in range(y - 24, y + h + 24, 16):
        d.line((tx, yy, tx, yy + 8), fill=INK, width=4)
    text(d, (tx, y - 40), f"{thr:g}", M(28, 800), INK, "mm")
    cur = val * k
    text(d, (x + 20, y + h // 2), lab, M(28, 800), WHITE if fw > 160 else INK, "lm")
    text(d, (x + w + 24, y + h // 2), f"{cur:.1f}", A(70), RED, "lm")


def balls(d, x0, y0, n, col, r=42, gap=22):
    for i in range(n):
        cx = x0 + r + i * (2 * r + gap); cy = y0 + r
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col)
        d.arc((cx - r, cy - r, cx + r, cy + r), 0, 360, fill=INK, width=3)
        d.line((cx - r, cy, cx + r, cy), fill=INK, width=3)
        d.line((cx, cy - r, cx, cy + r), fill=INK, width=3)
        d.arc((cx - r * 1.6, cy - r, cx - r * 0.4, cy + r), -60, 60, fill=INK, width=3)
        d.arc((cx + r * 0.4, cy - r, cx + r * 1.6, cy + r), 120, 240, fill=INK, width=3)


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        title(d, 230, [[("Only", "ink")], [("Caitlin Clark", ("box", RED))], [("has done these", "ink")]], 100, a, dy)
        b = cut(880)
        k = min(1.0, back((lt - 0.1) / 0.4)); x = int(W - b.width + 20 + (1 - k) * 500)
        nsticker(img, b, x, 1540 - b.height, NAVY); d = ImageDraw.Draw(img)
        s = at("hook", "4") - 0.3
        if lt > s:
            x0 = 60 - slide(lt, s)
            book(d, (x0, 700, x0 + 470, 1240), "WNBA RECORD BOOK")
            for j, lab in enumerate(["20 & 8 season", "800 & 300 season", "40 & 10 game", "Most 30 & 10 games"]):
                if lt < s + 0.2 + j * 0.18: continue
                yy = 860 + j * 92
                text(d, (x0 + 56, yy), f"{j + 1}.", M(34, 800), RED, "lm")
                text(d, (x0 + 110, yy), lab, M(30, 700), INK, "lm")
        seal(img, 190, 1360, lt, at("hook", "Not") - 0.1, "ONLY", "ONE PLAYER", 92, -10)

    elif sid == "one":
        tab(d, 200, 1, dy)
        title(d, 310, [[("20 & 8", ("box", RED)), (" a game", "ink")]], 96, a, dy)
        book(d, (60, 500, W - 60, 1000), "FULL-SEASON AVERAGES")
        s = at("one", "20") - 0.2
        sc = at("one", "Clark") - 0.2
        meter(d, 110, 650, 640, 22.3, 26, 20, "POINTS", lt, sc)
        meter(d, 110, 830, 640, 8.3, 10, 8, "ASSISTS", lt, sc + 0.35)
        s2 = at("one", "Nobody") - 0.3
        if lt > s2 and lt < sc:
            text(d, (W // 2, 760), "Players ever: 0", A(84), SLATE, "mm")
        b = cut(560)
        k = min(1.0, back((lt - 0.2) / 0.4)); x = int(W - b.width + 20 + (1 - k) * 400)
        nsticker(img, b, x, 1540 - b.height, NAVY); d = ImageDraw.Draw(img)
        seal(img, 280, 1250, lt, at("one", "8.3") - 0.1, "FIRST", "EVER · 2026", 115, -10)

    elif sid == "two":
        tab(d, 200, 2, dy)
        title(d, 310, [[("800", ("box", RED)), (" + ", "ink"), ("300", ("box", NAVY))]], 96, a, dy)
        book(d, (60, 500, W - 60, 1010), "ONE SEASON · POINTS + ASSISTS")
        rows = [("POINTS", 891, 800, "891", RED), ("ASSISTS", 333, 300, "333", NAVY)]
        for j, (lab, val, thr, key, col) in enumerate(rows):
            s = at("two", "She") - 0.2 + j * 0.35
            y = 640 + j * 180
            text(d, (110, y + 50), lab, M(34, 800), GREY, "lm")
            text(d, (110, y + 110), f"needed {thr}", M(26, 700), SLATE, "lm")
            if lt > s:
                text(d, (W - 250, y + 75), f"{int(count(lt, s, 0.8, val))}", A(120), col, "rm")
                if lt > s + 0.8:
                    cx, cy, r = W - 160, y + 75, 44
                    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=GOLD)
                    d.line((cx - r * 0.45, cy, cx - r * 0.1, cy + r * 0.38, cx + r * 0.5, cy - r * 0.4), fill=INK, width=9)
        s2 = at("two", "first.") - 0.3
        if lt > s2:
            x0 = 60 - slide(lt, s2)
            d.rounded_rectangle((x0, 1060, x0 + 560, 1170), 16, fill=INK)
            text(d, (x0 + 280, 1115), "Before her: nobody", M(36, 800), WHITE, "mm")
        b = cut(520)
        k = min(1.0, back((lt - 0.2) / 0.4)); x = int(W - b.width + 20 + (1 - k) * 400)
        nsticker(img, b, x, 1540 - b.height, RED); d = ImageDraw.Draw(img)

    elif sid == "three":
        tab(d, 200, 3, dy)
        title(d, 310, [[("45", ("box", RED)), (" & ", "ink"), ("10", ("box", NAVY))]], 96, a, dy)
        s = at("three", "45") - 0.3
        if lt > s:
            x0 = 60 - slide(lt, s)
            book(d, (x0, 500, x0 + 560, 940), "ONE GAME · vs SEATTLE")
            text(d, (x0 + 190, 700), f"{int(count(lt, s, 0.7, 45))}", A(170), RED, "mm")
            text(d, (x0 + 190, 820), "POINTS", M(30, 800), GREY, "mm")
            text(d, (x0 + 430, 700), f"{int(count(lt, s + 0.2, 0.6, 10))}", A(170), NAVY, "mm")
            text(d, (x0 + 430, 820), "ASSISTS", M(30, 800), GREY, "mm")
        st = at("three", "Seattle") - 0.3
        polaroid(img, v, "clark_c", 840, 820, 300, 400, 5, prog, back((lt - st) / 0.35) if lt > st else 0); d = ImageDraw.Draw(img)
        s2 = at("three", "first") - 0.3
        if lt > s2:
            x0 = 60 - slide(lt, s2)
            d.rounded_rectangle((x0, 1000, x0 + 620, 1190), 18, fill=BLUSH, outline=RED, width=4)
            text(d, (x0 + 30, 1055), "40-point, 10-assist games", M(32, 800), INK, "lm")
            text(d, (x0 + 30, 1135), "before July 2026: 0", M(36, 800), RED, "lm")
        seal(img, 830, 1250, lt, at("three", "history.") - 0.1, "FIRST", "IN HISTORY", 100, 10)

    elif sid == "four":
        tab(d, 200, 4, dy)
        title(d, 310, [[("30 & 10", ("box", RED)), (" games", "ink")]], 96, a, dy)
        book(d, (60, 500, W - 60, 1060), "CAREER 30-POINT, 10-ASSIST GAMES")
        s = at("four", "5") - 0.3
        if lt > s:
            text(d, (110, 660), "CLARK", M(36, 800), RED, "lm")
            n = min(5, int(count(lt, s, 0.8, 5.99)))
            balls(d, 110, 700, n, (242, 120, 40))
            if lt > s + 0.8: text(d, (W - 110, 742), "5", A(110), RED, "rm")
        s2 = at("four", "Every") - 0.3
        if lt > s2:
            text(d, (110, 880), "EVERY OTHER PLAYER, COMBINED", M(30, 800), GREY, "lm")
            s3 = at("four", "4.", 2) - 0.4
            if lt > s3:
                n = min(4, int(count(lt, s3, 0.6, 4.99)))
                balls(d, 110, 920, n, SLATE)
                if lt > s3 + 0.6: text(d, (W - 110, 962), "4", A(110), SLATE, "rm")
        st = at("four", "Clark") - 0.3
        polaroid(img, v, "clark_a", 770, 1310, 300, 330, -5, prog, back((lt - st) / 0.35) if lt > st else 0); d = ImageDraw.Draw(img)
        if lt > at("four", "4.", 2) + 0.5:
            x0 = 60 - slide(lt, at("four", "4.", 2) + 0.5)
            d.rounded_rectangle((x0, 1140, x0 + 480, 1240), 16, fill=INK)
            text(d, (x0 + 240, 1190), "5 > 4 = everyone", M(36, 800), GOLD, "mm")

    elif sid == "take":
        d.rounded_rectangle((60, 190 + dy, W - 60, 320 + dy), 20, fill=RED)
        text(d, (100, 255 + dy), "THE TAKE:", A(72), WHITE, "lm")
        b = cut(760)
        k = min(1.0, back(lt / 0.4)); x = int(W - b.width + 20 + (1 - k) * 500)
        nsticker(img, b, x, 1540 - b.height, NAVY); d = ImageDraw.Draw(img)
        s = at("take", "best") - 0.3
        if lt > s:
            x0 = 60 - slide(lt, s)
            card(d, (x0, 390, x0 + 600, 760), fill=WHITE, outline=INK)
            for i, (w_, c_) in enumerate([("BEST", RED), ("SCORING PASSER", INK), ("EVER IN WNBA", INK)]):
                text(d, (x0 + 30, 460 + i * 105), w_, A(62), c_, "lm")
        s2 = at("take", "records,") - 0.3
        if lt > s2:
            pill(d, 70 - slide(lt, s2), 810, "4 records · 0 shared", 40, fg=WHITE, bgc=NAVY)
        s3 = at("take", "seasons.") - 0.6
        if lt > s3:
            x0 = 70 - slide(lt, s3)
            for i in range(3):
                d.rounded_rectangle((x0 + i * 120, 930, x0 + i * 120 + 100, 1030), 14, fill=GOLD)
                text(d, (x0 + i * 120 + 50, 980), str(2024 + i)[2:], A(44), INK, "mm")
            text(d, (x0, 1070), "seasons played", M(28, 800), GREY, "lm")

    elif sid == "outro":
        title(d, 210, [[("Most", "ink")], [("impressive?", ("box", RED))]], 100, a, dy)
        b = cut(760)
        k = min(1.0, back(lt / 0.4)); x = int(W - b.width + 20 + (1 - k) * 500)
        nsticker(img, b, x, 1540 - b.height, NAVY); d = ImageDraw.Draw(img)
        for j, lab in enumerate(["20 & 8 season", "891 pts + 333 ast", "45 & 10 game", "Five 30 & 10 games"]):
            s = 0.3 + j * 0.2
            if lt < s: continue
            y = 500 + j * 140; x0 = 60 - slide(lt, s)
            card(d, (x0, y, x0 + 540, y + 115), fill=WHITE, outline=INK)
            d.rectangle((x0 + 3, y + 3, x0 + 18, y + 112), fill=RED)
            text(d, (x0 + 40, y + 58), f"{j + 1}. {lab}", M(34, 800), INK, "lm")
        if lt > at("outro", "follow") - 0.2:
            text(d, (70, 1110), "Comment below", M(30, 800), GREY, "lm"); text(d, (70, 1155), "Follow @sportssauce", M(30, 800), GREY, "lm")

    draw_credits(ImageDraw.Draw(img), sid)
