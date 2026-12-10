"""Derrick Henry is 207 rushing yards from passing Curtis Martin for No. 6 all-time — milestone countdown.
Look: dark Ravens purple gradient + metallic gold, Anton counters, rank ladder, yard-line field meter.
Typography only (no Henry photo in the bank)."""
import os, json as _json
import ss2
HERE = os.path.dirname(os.path.abspath(__file__))
PUR1 = (52, 30, 110); PUR2 = (10, 5, 26); GOLD = (236, 192, 70); WHITE = (248, 248, 245)
GREY = (172, 160, 206); CARD = (64, 42, 130); LAV = (190, 165, 255); INK = (14, 8, 28)
TURF = (34, 92, 52)
ss2.set_theme(bg1=PUR1, bg2=PUR2, card=CARD, acc=GOLD, neg=LAV, white=WHITE, grey=GREY, ink=INK,
              bar=GOLD, handle=GOLD, src=(150, 135, 190), credit_size=17, jersey_alpha=12,
              music="lofi", music_level=0.13, sfx_level=0.22)
from ss2 import *

NAME = "henry6"
DATE = ""
JERSEY = "22"
SPEED = 1.22
SOURCE = "Sources: NFL.com · ESPN · Bleacher Report · Ravens.com"
GAP = {"hook": 0.3, "ladder": 0.3, "season": 0.3, "math": 0.3, "next": 0.3, "take": 0.3}

SCENES = [
    ("hook",
     "Two hundred seven yards. That's the gap between Derrick Henry and the top six on the NFL's all-time rushing list.",
     "207 yards. That's the gap between Derrick Henry and the top six on the NFL's all-time rushing list."),
    ("ladder",
     "Right now he's seventh, with thirteen thousand, eight hundred ninety-four. Curtis Martin is sixth, at fourteen thousand, one hundred one.",
     "Right now he's seventh, with 13,894. Curtis Martin is sixth, at 14,101."),
    ("season",
     "This season, Henry has eight hundred seventy-six yards in twelve games. That's seventy-three a game, even with Baltimore at four and eight.",
     "This season, Henry has 876 yards in 12 games. That's 73 a game, even with Baltimore at 4-8."),
    ("math",
     "At that pace, he passes Martin in about three games. And the Ravens have five left.",
     "At that pace, he passes Martin in about 3 games. And the Ravens have 5 left."),
    ("next",
     "One hundred twenty-four more gives him an eighth thousand-yard season. Then comes Adrian Peterson, one thousand twenty-four yards away.",
     "124 more gives him an eighth 1,000-yard season. Then comes Adrian Peterson, 1,024 yards away."),
    ("take",
     "The take: Martin falls this year, and Peterson falls next year. One thousand yards is just a normal Henry season.",
     "The take: Martin falls this year, and Peterson falls next year. 1,000 yards is just a normal Henry season."),
    ("outro",
     "Does Henry finish top five? Yes or no? Comment, and follow Sports Sauce.",
     "Does Henry finish top 5? Yes or no? Comment, and follow Sports Sauce."),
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


CUES = [("hook", "boom", 0.1), ("hook", "riser", max(0.0, at("hook", "six") - 1.2)), ("hook", "boom", at("hook", "six")),
        ("ladder", "tick", at("ladder", "seventh")), ("ladder", "boom", at("ladder", "Martin")),
        ("season", "tick", at("season", "876")), ("season", "tick", at("season", "12")),
        ("season", "boom", at("season", "73")),
        ("math", "whoosh", at("math", "passes") - 0.2), ("math", "boom", at("math", "3")),
        ("math", "boom", at("math", "5")),
        ("next", "tick", at("next", "124")), ("next", "whoosh", at("next", "Peterson") - 0.2),
        ("next", "boom", at("next", "1,024")),
        ("take", "boom", 0.2), ("take", "crowd", at("take", "normal") - 0.2),
        ("outro", "tick", at("outro", "Yes"))]


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def mix(c, a):
    return tuple(int(v * a + PUR1[i] * (1 - a)) for i, v in enumerate(c))


def big_title(d, y, lines, size, a, dy, x=80):
    f = A(size)
    for line in lines:
        xx = x
        for s, c in line:
            text(d, (xx, y + dy), s, f, mix(c, a)); xx += tw(d, s, f)
        y += int(size * 1.05)
    return y


def dcard(d, box, fill=CARD, outline=None, r=22):
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=5 if outline else 0)


def count(lt, st, dur, a0, a1):
    if lt < st: return a0
    return int(round(a0 + (a1 - a0) * ease((lt - st) / dur)))


def fmt(n): return f"{n:,}"


def field(d, x0, y0, x1, y1, frac, segs=0, seg_k=0.0):
    """Turf strip with yard lines; gold fill = frac. segs: game chunks overlay."""
    d.rounded_rectangle((x0, y0, x1, y1), 18, fill=TURF)
    n = 10
    for i in range(1, n):
        xx = x0 + (x1 - x0) * i // n
        d.line((xx, y0 + 8, xx, y1 - 8), fill=(220, 235, 220), width=3)
    if frac > 0:
        d.rounded_rectangle((x0, y0, x0 + max(36, int((x1 - x0) * frac)), y1), 18, fill=GOLD)
    if segs:
        per = 73 / 207
        for g in range(segs):
            k = max(0.0, min(1.0, seg_k * segs - g))
            if k <= 0: continue
            a = x0 + int((x1 - x0) * min(1, g * per)); b = x0 + int((x1 - x0) * min(1, (g + k) * per))
            d.rounded_rectangle((a + 4, y0 + 10, max(a + 20, b - 4), y1 - 10), 12, fill=GOLD if g % 2 == 0 else (255, 220, 120))
            if k >= 1:
                text(d, ((a + b) // 2, (y0 + y1) // 2), f"G{g + 1}", A(44), INK, "mm")


def draw(v, img, d, sid, lt, dur, a, dy):
    if sid == "hook":
        sc = back(min(1.0, lt / 0.35)); s = int(330 * (1.4 - 0.4 * sc))
        text(d, (W // 2, 560), "207", A(max(40, min(s, 380))), GOLD, "mm")
        text(d, (W // 2, 770), "RUSHING YARDS", M(40, 900), WHITE, "mm")
        field(d, 80, 860, W - 80, 990, 0.0)
        k = ease(lt / 1.6)
        d.rounded_rectangle((80, 860, 80 + max(36, int((W - 160) * k)), 990), 18, fill=GOLD)
        if lt > at("hook", "Henry") - 0.2:
            x0 = 60 - slide(lt, at("hook", "Henry") - 0.2, 600)
            text(d, (x0 + 20, 1150), "DERRICK HENRY", A(96), WHITE, "lm")
        if lt > at("hook", "six") - 0.2:
            x0 = 60 + slide(lt, at("hook", "six") - 0.2, 600)
            dcard(d, (x0, 1230, x0 + 760, 1340), fill=GOLD)
            text(d, (x0 + 380, 1285), "→ NFL ALL-TIME TOP 6", A(62), INK, "mm")

    elif sid == "ladder":
        big_title(d, 190, [[("ALL-TIME ", WHITE), ("RUSHING", GOLD)]], 110, a, dy)
        rows = [("5", "ADRIAN PETERSON", 14918, GREY, 0.15),
                ("6", "CURTIS MARTIN", 14101, LAV, at("ladder", "Martin") - 0.4),
                ("7", "DERRICK HENRY", 13894, GOLD, at("ladder", "seventh") - 0.3),
                ("8", "LADAINIAN TOMLINSON", 13684, GREY, 0.3)]
        for i, (rk, nm, val, col, st) in enumerate(rows):
            if lt < st: continue
            y = 400 + i * 190; x0 = 60 + slide(lt, st, 600)
            hi = rk == "7"
            dcard(d, (x0, y, W - 60, y + 160), fill=GOLD if hi else CARD, outline=LAV if rk == "6" else None)
            fg = INK if hi else col
            text(d, (x0 + 40, y + 80), rk, A(96), fg, "lm")
            text(d, (x0 + 140, y + 55), nm, M(34, 900), INK if hi else WHITE, "lm")
            num = fmt(count(lt, st, 0.8, val - 800, val)) if rk in "67" else fmt(val)
            text(d, (W - 100, y + 105), num, A(72), fg, "rm")
            text(d, (x0 + 140, y + 112), "ACTIVE · RAVENS" if hi else "RETIRED", M(24, 800), INK if hi else GREY, "lm")
        st = at("ladder", "14,101") - 0.1
        if lt > st:
            punch(d, (W // 2, 1250), "GAP: 207 YARDS", 86, lt, st, GOLD)
            if lt > st + 0.4:
                text(d, (W // 2, 1340), "208 to pass · 207 to tie", M(32, 800), LAV, "mm")

    elif sid == "season":
        big_title(d, 190, [[("2026 ", GOLD), ("SO FAR", WHITE)]], 120, a, dy)
        st = at("season", "876") - 0.3
        if lt > st:
            x0 = 60 - slide(lt, st, 600)
            dcard(d, (x0, 420, x0 + 465, 760))
            text(d, (x0 + 232, 480), "RUSH YARDS", M(30, 900), GREY, "mm")
            text(d, (x0 + 232, 630), str(count(lt, st, 0.7, 0, 876)), A(160), WHITE, "mm")
        st = at("season", "12") - 0.3
        if lt > st:
            x0 = W - 525 + slide(lt, st, 600)
            dcard(d, (x0, 420, x0 + 465, 760))
            text(d, (x0 + 232, 480), "GAMES", M(30, 900), GREY, "mm")
            text(d, (x0 + 232, 630), str(count(lt, st, 0.5, 0, 12)), A(160), WHITE, "mm")
        st = at("season", "73") - 0.3
        if lt > st:
            x0 = 60 + slide(lt, st, 700)
            dcard(d, (x0, 810, W - 60 + (x0 - 60), 1080), fill=GOLD)
            text(d, (x0 + 40, 870), "PER GAME", M(30, 900), INK, "lm")
            text(d, (x0 + 40, 990), str(count(lt, st, 0.5, 0, 73)), A(150), INK, "lm")
            text(d, (x0 + 300, 990), "876 ÷ 12", M(40, 800), INK, "lm")
        st = at("season", "Baltimore") - 0.2
        if lt > st:
            pill(d, W // 2, 1180, "RAVENS 4-8 · LOST 7 STRAIGHT", 36, fg=WHITE, bgc=CARD, anchor="m")

    elif sid == "math":
        big_title(d, 190, [[("THE ", WHITE), ("MATH.", GOLD)]], 120, a, dy)
        text(d, (80, 420), "207 YARDS  ÷  73 PER GAME", M(40, 900), LAV, "lm")
        st = at("math", "passes") - 0.3
        k = ease((lt - st) / 1.4) if lt > st else 0
        field(d, 80, 500, W - 80, 660, 0.0, segs=3, seg_k=k)
        text(d, (80, 700), "0", M(28, 900), GREY, "lm")
        text(d, (W - 80, 700), "207", M(28, 900), GOLD, "rm")
        st = at("math", "3") - 0.2
        if lt > st:
            x0 = 60 - slide(lt, st, 600)
            dcard(d, (x0, 780, x0 + 465, 1100), fill=GOLD)
            text(d, (x0 + 232, 840), "GAMES NEEDED", M(30, 900), INK, "mm")
            text(d, (x0 + 232, 990), "~3", A(170), INK, "mm")
        st = at("math", "5") - 0.2
        if lt > st:
            x0 = W - 525 + slide(lt, st, 600)
            dcard(d, (x0, 780, x0 + 465, 1100), outline=GOLD)
            text(d, (x0 + 232, 840), "GAMES LEFT", M(30, 900), GREY, "mm")
            text(d, (x0 + 232, 990), "5", A(170), WHITE, "mm")
        if lt > at("math", "5") + 0.5:
            pill(d, W // 2, 1200, "Next up: vs. Buccaneers", 36, fg=INK, bgc=LAV, anchor="m")

    elif sid == "next":
        big_title(d, 190, [[("WHAT'S ", WHITE), ("NEXT", GOLD)]], 120, a, dy)
        st = at("next", "124") - 0.3
        if lt > st:
            x0 = 60 - slide(lt, st, 600)
            dcard(d, (x0, 410, W - 60, 680))
            text(d, (x0 + 40, 460), "1,000-YARD SEASON No. 8", M(30, 900), LAV, "lm")
            text(d, (x0 + 40, 590), str(count(lt, st, 0.6, 0, 124)), A(140), GOLD, "lm")
            text(d, (x0 + 300, 590), "yards away (876 now)", M(38, 800), WHITE, "lm")
            # 8 seasons pips
            for j in range(8):
                cx = x0 + 600 + j * 44
                d.ellipse((cx, 445, cx + 30, 475), fill=GOLD if j < 7 else (110, 90, 170))
        st = at("next", "Peterson") - 0.3
        if lt > st:
            x0 = 60 + slide(lt, st, 600)
            dcard(d, (x0, 720, W - 60 + (x0 - 60), 1060), fill=GOLD)
            text(d, (x0 + 40, 775), "No. 5 · ADRIAN PETERSON · 14,918", M(30, 900), INK, "lm")
            text(d, (x0 + 40, 930), fmt(count(lt, st, 0.8, 0, 1024)), A(170), INK, "lm")
            text(d, (x0 + 470, 930), "yards away", M(44, 800), INK, "lm")
        if lt > at("next", "1,024") + 0.4:
            text(d, (W // 2, 1150), "14,918 − 13,894 = 1,024", M(34, 800), LAV, "mm")

    elif sid == "take":
        big_title(d, 190, [[("THE ", WHITE), ("TAKE:", GOLD)]], 130, a, dy)
        if lt > 0.3:
            text(d, (80, 440), "Martin falls this year.", M(56, 900), WHITE, "lm")
        if lt > at("take", "Peterson") - 0.2:
            text(d, (80, 520), "Peterson falls next year.", M(56, 900), GOLD, "lm")
        st = at("take", "1,000") - 0.3
        if lt > st:
            x0 = 60 - slide(lt, st, 600)
            dcard(d, (x0, 640, W - 60, 1150), outline=GOLD)
            text(d, (x0 + 40, 690), "HENRY'S 1,000-YARD SEASONS", M(30, 900), LAV, "lm")
            yrs = [("2018", 1059), ("2019", 1540), ("2020", 2027), ("2022", 1538),
                   ("2023", 1167), ("2024", 1921), ("2025", 1595)]
            for j, (yr, yd) in enumerate(yrs):
                if lt < st + 0.2 + j * 0.12: continue
                bx = x0 + 50 + j * 133; h = int(300 * yd / 2027)
                d.rounded_rectangle((bx, 1060 - h, bx + 95, 1060), 10, fill=GOLD)
                text(d, (bx + 47, 1090), yr, M(24, 800), WHITE, "mm")
                text(d, (bx + 47, 1040 - h), fmt(yd), M(22, 900), GOLD, "mm")
            y1k = 1060 - int(300 * 1000 / 2027)
            d.line((x0 + 40, y1k, W - 100, y1k), fill=LAV, width=3)

    elif sid == "outro":
        big_title(d, 190, [[("HENRY FINISHES", WHITE)], [("IN THE TOP 5?", GOLD)]], 120, a, dy)
        opts = [("YES", GOLD, INK), ("NO", CARD, WHITE)]
        for i, (s, bg, fg) in enumerate(opts):
            st = 0.4 + i * 0.25
            if lt < st: continue
            x0 = 80 + i * 480; y = 600 + slide(lt, st, 300)
            dcard(d, (x0, y, x0 + 440, y + 300), fill=bg, outline=GOLD if i else None)
            text(d, (x0 + 220, y + 150), s, A(140), fg, "mm")
        if lt > at("outro", "Comment") - 0.3:
            pill(d, W // 2, 1000, "Your call — and why?", 36, fg=INK, bgc=GOLD, anchor="m")
        if lt > 0.8:
            text(d, (W // 2, 1180), "No. 7  →  No. 6  →  No. 5?", A(80), LAV, "mm")
