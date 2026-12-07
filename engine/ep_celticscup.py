"""Celtics 117, Pistons 103 (NBA Cup QF) — news reaction: light mint bg in Celtics green + gold, Anton + Montserrat, THE TAKE card."""
import os, math, json as _json
import ss2
import ep_fake3 as fk
HERE = os.path.dirname(os.path.abspath(__file__))
BG = (236, 246, 239); INK = (14, 26, 20); RED = (0, 122, 51); GOLD = (186, 150, 83); WHITE = (255, 255, 255)
GREY = (92, 112, 100); RAMS = (200, 16, 46); SOFT = (214, 236, 221)
GREEN = RED; DET = RAMS
ss2.set_theme(style="light", bg1=BG, bg2=BG, dots=(206, 228, 212), card=WHITE, acc=RED,
              neg=RED, white=WHITE, grey=GREY, ink=INK, logo=GOLD, bar=RED, handle=RED,
              src=(96, 120, 104), credit_size=17, font_head=f"{HERE}/fonts/Anton.ttf", font_body=f"{HERE}/fonts/Montserrat.ttf", jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.22)
from ss2 import *
from cutouts import load_cut, nice_sticker as _ns
def nice_sticker(img, layer, x, y, shadow):
    if x + layer.width <= 40 or x >= img.width - 40: return
    if img.mode == "RGBA": return _ns(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); _ns(c, layer, x, y, shadow); img.paste(c, (0, 0), c)

NAME = "celticscup"
DATE = ""
JERSEY = ""
SPEED = 1.2
SOURCE = "Sources: NBA.com · Boston Globe · AP via Yahoo Sports"
fk.FOCUS.update({"tatum_a": (0.5, 0.25), "tatum_b": (0.55, 0.3)})
polaroid, stamp, count = fk.polaroid, fk.stamp, fk.count
GAP = {"hook": 0.3, "score": 0.3, "comeback": 0.3, "tatum": 0.3, "pritchard": 0.25, "next": 0.3, "take": 0.35}

SCENES = [
    ("hook",
     "Down double digits, on the road, with a trip to the semis on the line. The Celtics didn't blink.",
     "Down double digits, on the road, with a trip to the semis on the line. The Celtics didn't blink."),
    ("score",
     "Boston beat Detroit one hundred seventeen to one hundred three, and is into the NBA Cup semifinals for the first time in franchise history.",
     "Boston beat Detroit 117 to 103, and is into the NBA Cup semifinals for the first time in franchise history."),
    ("comeback",
     "The Pistons led by double digits in the first half and were still ahead at the break. Then Boston flipped it in the third quarter.",
     "The Pistons led by double digits in the first half and were still ahead at the break. Then Boston flipped it in the third quarter."),
    ("tatum",
     "Jayson Tatum did everything: twenty-seven points, six rebounds, six assists and three blocks.",
     "Jayson Tatum did everything: 27 points, 6 rebounds, 6 assists and 3 blocks."),
    ("pritchard",
     "And Payton Pritchard added twenty-three points on eleven of eighteen shooting.",
     "And Payton Pritchard added 23 points on 11-of-18 shooting."),
    ("next",
     "Next up: the Hawks, in Atlanta, with a spot in the Cup final on the line.",
     "Next up: the Hawks, in Atlanta, with a spot in the Cup final on the line."),
    ("take",
     "The take: when Tatum defends like this, Boston is the scariest team left in this bracket.",
     "The take: when Tatum defends like this, Boston is the scariest team left in this bracket."),
    ("outro",
     "So, are the Celtics winning the NBA Cup? Comment below, and follow Sports Sauce.",
     "So, are the Celtics winning the NBA Cup? Comment below, and follow Sports Sauce."),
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


CUES = [("hook", "tick", at("hook", "road")), ("hook", "boom", at("hook", "blink")),
        ("score", "whoosh", 0.0), ("score", "boom", at("score", "117")), ("score", "crowd", at("score", "first") - 0.1),
        ("comeback", "tick", at("comeback", "double")), ("comeback", "riser", at("comeback", "Then") - 0.4), ("comeback", "boom", at("comeback", "flipped")),
        ("tatum", "tick", at("tatum", "27")), ("tatum", "tick", at("tatum", "6")), ("tatum", "tick", at("tatum", "6", 2)), ("tatum", "boom", at("tatum", "3")),
        ("pritchard", "whoosh", 0.0), ("pritchard", "boom", at("pritchard", "23")),
        ("next", "whoosh", 0.0), ("next", "tick", at("next", "Hawks")),
        ("take", "boom", 0.15), ("take", "tick", 1.0), ("take", "tick", 1.6), ("take", "tick", 2.2),
        ("outro", "tick", at("outro", "Celtics"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["tatum_a"], "score": [], "comeback": [], "tatum": ["tatum_a"], "pritchard": [], "next": ["tatum_b"], "take": ["tatum_a"], "outro": ["tatum_b"]}


def credit_line(sid): return ""


def draw_credits(d, sid):
    names = []
    for s in SCENE_PHOTOS.get(sid, []):
        c = PHOTO_CREDITS.get(s)
        if c and c not in names: names.append(c)
    if not names: return
    text(d, (W // 2, H - 100), "Photos: " + " · ".join(names) + ", via Wikimedia Commons", M(17, 600), ss2.TH["src"], "mm")


def cut(slot, height):
    return load_cut(f"{HERE}/photos_{NAME}/_{slot}_cut.png", height)


def title(d, y, lines, size, a=1.0, dy=0):
    f = A(size)
    for line in lines:
        x = 80
        for s, kind in line:
            w = tw(d, s, f)
            if isinstance(kind, tuple) and kind[0] == "box":
                d.rectangle((x - 8, y + dy + int(size * 0.1), x + w + 16, y + dy + int(size * 1.22)), fill=kind[1])
                text(d, (x + 4, y + dy), s, f, WHITE); x += w + 30
            else:
                text(d, (x, y + dy), s, f, INK if kind == "ink" else kind); x += w
        y += int(size * 1.2)
    return y


def card(d, box, r=26, fill=WHITE, outline=INK, width=5):
    d.rounded_rectangle((box[0] + 10, box[1] + 12, box[2] + 10, box[3] + 12), r, fill=(190, 216, 198))
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


SCENE_PHOTOS.update({})


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        title(d, 220, [[("DOWN ", "ink"), ("10+.", ("box", DET))]], 150, a, dy)
        S = at("hook", "blink") - 0.25
        m = cut("tatum_a", 1060)
        nice_sticker(img, m, W - m.width + 30 + slide(lt, 0.05, 500), 1500 - m.height, GREEN); d = ImageDraw.Draw(img)
        if lt > at("hook", "road") - 0.2:
            pill(d, 70, 440, "ON THE ROAD", 40, fg=WHITE, bgc=INK)
        if lt > S:
            title(d, 560, [[("NO ", "ink")], [("BLINK.", ("box", GREEN))]], 140, 1.0, 0)
        if lt > 0.4:
            pill(d, 70, 1380, "Jayson Tatum", 38, fg=WHITE, bgc=GREEN)

    elif sid == "score":
        title(d, 220, [[("FINAL ", "ink"), ("in Detroit", ("box", GREEN))]], 106, a, dy)
        y = 480 + slide(lt, 0.1, -200)
        card(d, (60, y, W - 60, y + 380), fill=INK, outline=INK)
        text(d, (W // 2, y + 50), "NBA CUP QUARTERFINAL · FINAL", M(26, 800), (180, 200, 188), "mm")
        S = at("score", "117") - 0.2
        text(d, (250, y + 130), "CELTICS", M(40, 900), (120, 220, 150), "mm"); text(d, (W - 250, y + 130), "PISTONS", M(40, 900), (240, 150, 160), "mm")
        if lt > S:
            punch(d, (250, y + 260), "117", 160, lt, S, WHITE)
            punch(d, (W - 250, y + 260), "103", 160, lt, S + 0.15, (170, 170, 170))
            text(d, (W // 2, y + 260), "–", A(120), (120, 120, 120), "mm")
        F = at("score", "first") - 0.25
        if lt > F:
            y2 = 960 + slide(lt, F, 300)
            card(d, (60, y2, W - 60, y2 + 330), fill=WHITE, outline=GOLD, width=8)
            text(d, (W // 2, y2 + 60), "CELTICS IN THE NBA CUP SEMIS", M(34, 900), GREY, "mm")
            punch(d, (W // 2, y2 + 180), "1ST TIME", 130, lt, F, GREEN)
            text(d, (W // 2, y2 + 285), "in franchise history", M(34, 800), INK, "mm")

    elif sid == "comeback":
        title(d, 220, [[("The ", "ink"), ("flip.", ("box", GREEN))]], 120, a, dy)
        # simple lead-swing chart (illustrative, no exact margins)
        x0, y0, x1, y1 = 100, 520, W - 100, 1120
        card(d, (60, 470, W - 60, 1180), fill=WHITE, outline=INK)
        mid = (y0 + y1) // 2 + 20
        d.line((x0, mid, x1, mid), fill=(180, 190, 184), width=4)
        text(d, (x0, y0 + 10), "PISTONS AHEAD", M(26, 800), DET, "lm")
        text(d, (x0, y1 - 10), "CELTICS AHEAD", M(26, 800), GREEN, "lm")
        for i, q in enumerate(["Q1", "Q2", "HALF", "Q3", "FINAL"]):
            qx = x0 + 60 + i * (x1 - x0 - 120) // 4
            text(d, (qx, y1 + 30), q, M(24, 800), GREY, "mm")
        pts = [(0, 0.0), (0.1, -0.12), (0.25, 0.15), (0.45, 0.85), (0.5, 0.55), (0.62, -0.05), (0.75, -0.55), (1.0, -0.95)]
        reveal = min(1.0, lt / max(0.1, at("comeback", "flipped") + 0.6))
        xy = []
        for fx, fy in pts:
            if fx > reveal: break
            xy.append((x0 + 60 + fx * (x1 - x0 - 120), mid - fy * (mid - y0 - 70), fy))
        for p, q in zip(xy, xy[1:]):
            col = GREEN if (p[2] + q[2]) / 2 < 0 else DET
            d.line(((p[0], p[1]), (q[0], q[1])), fill=col, width=12)
        if lt > at("comeback", "double") - 0.2:
            pill(d, 560, 600, "DOWN 10+", 40, fg=WHITE, bgc=DET)
        stamp(img, "FLIPPED", W // 2, 1340, lt, at("comeback", "flipped") - 0.1, GREEN, 70, -6, fill=WHITE)

    elif sid == "tatum":
        title(d, 220, [[("Tatum did ", "ink")], [("everything.", ("box", GREEN))]], 110, a, dy)
        m = cut("tatum_a", 920)
        nice_sticker(img, m, -60 - slide(lt, 0.05, 500), 1520 - m.height, GOLD); d = ImageDraw.Draw(img)
        rows = [("POINTS", "27", GREEN, at("tatum", "27") - 0.3), ("REBOUNDS", "6", INK, at("tatum", "6") - 0.3),
                ("ASSISTS", "6", INK, at("tatum", "6", 2) - 0.3), ("BLOCKS", "3", GOLD, at("tatum", "3") - 0.3)]
        for i, (lab, val, col, st) in enumerate(rows):
            if lt < st: continue
            y = 520 + i * 215; xx = W - 440 + slide(lt, st, 500)
            card(d, (xx, y, xx + 380, y + 185), outline=col)
            text(d, (xx + 30, y + 45), lab, M(26, 800), GREY, "lm")
            punch(d, (xx + 30, y + 120), val, 100, lt, st, col, anchor="lm")

    elif sid == "pritchard":
        title(d, 220, [[("Plus: ", "ink"), ("Pritchard.", ("box", GOLD))]], 110, a, dy)
        y = 480 + slide(lt, 0.1, -200)
        card(d, (60, y, W - 60, y + 600), fill=WHITE, outline=GREEN, width=8)
        text(d, (W // 2, y + 80), "PAYTON PRITCHARD", A(84), INK, "mm")
        F = at("pritchard", "23") - 0.25
        if lt > F:
            punch(d, (W // 2, y + 290), "23", 230, lt, F, GREEN)
            text(d, (W // 2, y + 440), "POINTS", M(42, 900), INK, "mm")
        G = at("pritchard", "11-of-18") - 0.25
        if lt > G:
            pill(d, W // 2, y + 530, "11-of-18 FG", 44, fg=WHITE, bgc=INK, anchor="m")
        if lt > 0.3:
            for j in range(11):
                cx = 140 + (j % 6) * 160; cy = 1210 + (j // 6) * 120
                if lt > G + j * 0.05:
                    d.ellipse((cx - 40, cy - 40, cx + 40, cy + 40), fill=(232, 120, 40), outline=INK, width=4)
                    d.line((cx - 40, cy, cx + 40, cy), fill=INK, width=3); d.line((cx, cy - 40, cx, cy + 40), fill=INK, width=3)

    elif sid == "next":
        title(d, 220, [[("Next ", "ink"), ("up:", ("box", INK))]], 120, a, dy)
        y = 500 + slide(lt, 0.1, -200)
        card(d, (60, y, W - 60, y + 420), fill=WHITE, outline=INK)
        text(d, (W // 2, y + 60), "NBA CUP SEMIFINAL", M(30, 900), GREY, "mm")
        text(d, (W // 2 - 220, y + 210), "BOS", A(150), GREEN, "mm")
        text(d, (W // 2, y + 210), "@", A(90), GREY, "mm")
        if lt > at("next", "Hawks") - 0.25:
            punch(d, (W // 2 + 220, y + 210), "ATL", 150, lt, at("next", "Hawks") - 0.25, (200, 16, 46))
        if lt > at("next", "final") - 0.3:
            text(d, (W // 2, y + 350), "Winner → the Cup final", M(38, 900), INK, "mm")
        polaroid(img, v, "tatum_b", W // 2, 1170, 400, 360, 4, prog, back((lt - 0.3) / 0.35)); d = ImageDraw.Draw(img)

    elif sid == "take":
        m = cut("tatum_a", 800)
        nice_sticker(img, m, W - m.width + 70, 1500 - m.height, GOLD); d = ImageDraw.Draw(img)
        y = 220 + dy
        card(d, (60, y, W - 60, y + 560), fill=GREEN, outline=GREEN)
        text(d, (110, y + 80), "THE TAKE:", A(96), (255, 222, 150), "lm")
        f = A(70)
        for i, ln in enumerate(["WHEN TATUM DEFENDS", "LIKE THIS, BOSTON", "IS THE SCARIEST", "TEAM LEFT."]):
            text(d, (110, y + 195 + i * 90), ln, f, WHITE, "lm")
        rows = [("27 PTS", 0.9), ("6 REB · 6 AST", 1.5), ("3 BLOCKS", 2.1)]
        for i, (s, t0) in enumerate(rows):
            if lt < t0: continue
            pill(d, 70 - slide(lt, t0, 300), 860 + i * 120, s, 44, fg=INK if i < 2 else WHITE, bgc=(255, 222, 150) if i < 2 else INK)

    elif sid == "outro":
        title(d, 220, [[("Cup ", "ink"), ("champs?", ("box", GREEN))]], 120, a, dy)
        polaroid(img, v, "tatum_b", W // 2, 820, 520, 560, -4, prog, back((lt - 0.1) / 0.35)); d = ImageDraw.Draw(img)
        if lt > 0.6:
            pill(d, 300, 1200, "YES", 48, fg=WHITE, bgc=GREEN, anchor="m")
            pill(d, 780, 1200, "NO WAY", 48, fg=INK, bgc=(255, 222, 150), anchor="m")
        if lt > at("outro", "Comment") - 0.2:
            text(d, (W // 2, 1340), "Comment below · Follow @sportssauce", M(32, 800), GREY, "mm")

    draw_credits(ImageDraw.Draw(img), sid)
