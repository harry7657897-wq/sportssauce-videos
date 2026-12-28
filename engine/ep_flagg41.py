"""Cooper Flagg 41 pts / 15 ast, youngest ever 40-15 (Sat Dec 26 2026, DAL 117-109 PHX) — news reaction.
Look: pale silver-white bg w/ drifting dashed 'passing lane' arcs, Mavericks royal blue/navy + silver, Suns orange
for the opponent, Poppins ExtraBold heads w/ thick royal underline swoosh, Anton numbers, birthday-candle '20' badge,
assist-arrow graphics, back-to-back game ticket cards, '3-man club' ledger, Luka polaroid, navy THE TAKE card. AI voice.
Typography-only for Flagg (not in photo bank)."""
import os, math, json as _json
import ss2
import ep_fake3 as fk
HERE = os.path.dirname(os.path.abspath(__file__))
BG = (241, 244, 248); INK = (10, 28, 58); ROYAL = (0, 83, 188); NAVY = (0, 43, 94); SILVER = (184, 196, 202)
WHITE = (255, 255, 255); GREY = (104, 118, 138); LINE = (222, 229, 238); SUNS = (229, 95, 32); DIM = (205, 214, 226)
SKY = (120, 170, 235)
ss2.set_theme(style="light", bg1=BG, bg2=BG, dots=(232, 237, 244), card=WHITE, acc=ROYAL,
              neg=SUNS, white=WHITE, grey=GREY, ink=INK, logo=ROYAL, bar=ROYAL, handle=ROYAL,
              src=(120, 132, 150), credit_size=17, font_head=f"{HERE}/fonts/Anton.ttf",
              font_body=f"{HERE}/fonts/Montserrat.ttf", jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.24)
from ss2 import *
from PIL import ImageFont

NAME = "flagg41"
DATE = ""
JERSEY = ""
SPEED = 1.3
SOURCE = "Sources: Bleacher Report · AOL/NBA · SI · Yardbarker · D210 Sports"
fk.FOCUS.update({"l_lak": (0.5, 0.25)})
polaroid, stamp, count = fk.polaroid, fk.stamp, fk.count
_pf = {}


def P(size):
    k = size
    if k not in _pf: _pf[k] = ImageFont.truetype(f"{HERE}/fonts/Poppins-ExtraBold.ttf", size)
    return _pf[k]


SCENES = [
    ("hook",
     "He turned twenty on Monday. By Saturday, he'd done something no one that young had ever done in the N B A.",
     "He turned 20 on Monday. By Saturday, he'd done something no one that young had ever done in the NBA."),
    ("game",
     "Cooper Flagg dropped forty-one points and fifteen assists, as Dallas beat Phoenix, one seventeen to one oh nine.",
     "Cooper Flagg dropped 41 points and 15 assists, as Dallas beat Phoenix, 117 to 109."),
    ("shots",
     "Thirteen of twenty-three from the field, fifteen of sixteen at the line, and zero threes. He didn't need one.",
     "13 of 23 from the field, 15 of 16 at the line, and zero threes. He didn't need one."),
    ("young",
     "That makes him the youngest player in N B A history with forty points and fifteen assists in a game.",
     "That makes him the youngest player in NBA history with 40 points and 15 assists in a game."),
    ("b2b",
     "And three nights earlier in Sacramento, he had thirty-nine and fifteen.",
     "And three nights earlier in Sacramento, he had 39 and 15."),
    ("club",
     "Back-to-back games of thirty-five and fifteen? Only Oscar Robertson and Nate Archibald had done that. Archibald did it fifty-four years ago.",
     "Back-to-back games of 35 and 15? Only Oscar Robertson and Nate Archibald had done that. Archibald did it 54 years ago."),
    ("luka",
     "The only other Maverick with a forty and fifteen game? Luka Doncic.",
     "The only other Maverick with a 40 and 15 game? Luka Dončić."),
    ("team",
     "Dallas is nineteen and eleven, has won four straight, and seven of its last eight.",
     "Dallas is 19 and 11, has won four straight, and seven of its last eight."),
    ("take",
     "The take: Dallas traded one superstar passer, and already has the next. His first nine December games: thirty-two point nine points, ten point six assists.",
     "The take: Dallas traded one superstar passer, and already has the next. His first nine December games: 32.9 points, 10.6 assists."),
    ("outro",
     "Is Cooper Flagg already a top ten player? Comment below, and follow Sports Sauce.",
     "Is Cooper Flagg already a top-10 player? Comment below, and follow Sports Sauce."),
]
GAP = {s[0]: 0.28 for s in SCENES}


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


CUES = [("hook", "tick", at("hook", "Monday.")), ("hook", "boom", at("hook", "Saturday,")), ("hook", "riser", at("hook", "ever")),
        ("game", "whoosh", 0.0), ("game", "boom", at("game", "41")), ("game", "tick", at("game", "15")), ("game", "boom", at("game", "117")),
        ("shots", "whoosh", 0.0), ("shots", "tick", at("shots", "13")), ("shots", "tick", at("shots", "15")), ("shots", "boom", at("shots", "zero")),
        ("young", "whoosh", 0.0), ("young", "boom", at("young", "youngest")),
        ("b2b", "whoosh", 0.0), ("b2b", "tick", at("b2b", "39")),
        ("club", "whoosh", 0.0), ("club", "tick", at("club", "Oscar")), ("club", "tick", at("club", "Archibald")), ("club", "boom", at("club", "54")),
        ("luka", "whoosh", 0.0), ("luka", "boom", at("luka", "Luka")),
        ("team", "whoosh", 0.0), ("team", "tick", at("team", "19")), ("team", "boom", at("team", "seven")),
        ("take", "boom", 0.15), ("take", "tick", at("take", "32.9")), ("take", "tick", at("take", "10.6")),
        ("outro", "tick", at("outro", "top-10"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"luka": ["l_lak"]}


def draw_credits(d, sid):
    names = []
    for s in SCENE_PHOTOS.get(sid, []):
        c = PHOTO_CREDITS.get(s)
        if c and c not in names: names.append(c)
    if not names: return
    text(d, (W // 2, H - 100), "Photo: " + " · ".join(names) + ", via Wikimedia Commons", M(17, 600), ss2.TH["src"], "mm")


def lanes(d, t):
    """Faint dashed passing-lane arcs drifting slowly — the backdrop of this video."""
    for k, (cx, cy, r) in enumerate([(-200, 1500, 900), (1300, 300, 700), (540, 2300, 1100)]):
        off = (t * 6 + k * 40) % 360
        for a0 in range(0, 360, 14):
            a1 = a0 + 7
            d.arc((cx - r, cy - r, cx + r, cy + r), a0 + off, a1 + off, fill=LINE, width=5)


def title(d, y, lines, size, a=1.0, dy=0, x0=80, swoosh=True):
    """Poppins ExtraBold title; ('word', 'u') parts get a thick royal underline swoosh."""
    f = P(size)
    for line in lines:
        x = x0
        for s, kind in line:
            w = tw(d, s, f)
            if kind == "u":
                k = ease(a)
                yy = y + dy + int(size * 1.12)
                d.rounded_rectangle((x - 4, yy, x - 4 + int((w + 8) * k), yy + int(size * 0.16)), 8, fill=ROYAL)
                text(d, (x, y + dy), s, f, NAVY); x += w + int(size * 0.28)
            elif kind == "o":
                text(d, (x, y + dy), s, f, SUNS); x += w + int(size * 0.28)
            else:
                text(d, (x, y + dy), s, f, INK if kind == "ink" else kind); x += w + int(size * 0.28)
        y += int(size * 1.32)
    return y


def card(d, box, r=26, fill=WHITE, outline=NAVY, width=5, shadow=True):
    if shadow: d.rounded_rectangle((box[0] + 10, box[1] + 12, box[2] + 10, box[3] + 12), r, fill=DIM)
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def arrow(d, p0, p1, k, col, w=10):
    """Curved assist arrow from p0 to p1, drawn to fraction k."""
    if k <= 0: return
    mx, my = (p0[0] + p1[0]) / 2, min(p0[1], p1[1]) - 160
    pts = []
    n = max(2, int(30 * k))
    for i in range(n + 1):
        t = k * i / n
        x = (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * mx + t * t * p1[0]
        y = (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * my + t * t * p1[1]
        pts.append((x, y))
    for i in range(0, len(pts) - 1, 2):
        d.line((pts[i], pts[i + 1]), fill=col, width=w)
    if k >= 0.98:
        (x1, y1), (x2, y2) = pts[-2], pts[-1]
        ang = math.atan2(y2 - y1, x2 - x1)
        for s in (2.6, -2.6):
            d.line(((x2, y2), (x2 + 34 * math.cos(ang + s), y2 + 34 * math.sin(ang + s))), fill=col, width=w)


def dots(d, x0, y0, n, made, lt, start, col, r=30, per=8, gap=16):
    for i in range(n):
        st = start + i * 0.05
        if lt < st: continue
        cx = x0 + (i % per) * (2 * r + gap) + r; cy = y0 + (i // per) * (2 * r + gap) + r
        k = back((lt - st) / 0.2); rr = int(r * (0.4 + 0.6 * k))
        if i < made:
            d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=col, outline=NAVY, width=3)
        else:
            d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=WHITE, outline=DIM, width=6)


def candle_badge(d, cx, cy, lt, st):
    if lt < st: return
    k = back((lt - st) / 0.35); r = int(200 * k)
    d.ellipse((cx - r - 14, cy - r - 14, cx + r + 14, cy + r + 14), fill=SILVER)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=ROYAL)
    if k > 0.7:
        text(d, (cx, cy + 10), "20", A(int(230 * k)), WHITE, "mm")
        # candles on top
        for i, x in enumerate((cx - 60, cx, cx + 60)):
            d.rounded_rectangle((x - 11, cy - r - 95, x + 11, cy - r - 12), 6, fill=WHITE, outline=NAVY, width=3)
            fl = 1 + 0.15 * math.sin(lt * 14 + i)
            d.ellipse((x - 12 * fl, cy - r - 140 * fl + 10, x + 12 * fl, cy - r - 96), fill=(255, 176, 40))


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)
    S0 = {x["id"]: x["start"] for x in v.timing}[sid]
    lanes(d, S0 + lt)

    if sid == "hook":
        title(d, 210, [[("YOUNGEST", "ink")], [("EVER.", "u")]], 150, a, dy)
        candle_badge(d, 300, 1000, lt, 0.2)
        S = at("hook", "Monday.") - 0.3
        if lt > 0.4:
            text(d, (300, 1260), "YEARS OLD", M(36, 900), NAVY, "mm")
        T = at("hook", "Saturday,") - 0.3
        if lt > T:
            xx = 580 + slide(lt, T, -500)
            card(d, (xx, 740, xx + 430, 1270), fill=NAVY, outline=NAVY)
            text(d, (xx + 215, 800), "ONE GAME", M(32, 900), SKY, "mm")
            punch(d, (xx + 215, 930), "40+", 160, lt, T, WHITE)
            text(d, (xx + 215, 1025), "POINTS", M(30, 900), SILVER, "mm")
            punch(d, (xx + 215, 1140), "15+", 160, lt, T + 0.25, WHITE)
            text(d, (xx + 215, 1230), "ASSISTS", M(30, 900), SILVER, "mm")
        U = at("hook", "ever") - 0.2
        if lt > U:
            stamp(img, "NBA FIRST", 760, 1390, lt, U, ROYAL, 74, -5, fill=WHITE)

    elif sid == "game":
        title(d, 210, [[("COOPER", "ink"), ("FLAGG", "u")]], 120, a, dy)
        S = at("game", "41") - 0.3; T = at("game", "15") - 0.3
        tiles = [("PTS", "41", ROYAL, S), ("AST", "15", NAVY, T)]
        for i, (lab, val, col, st) in enumerate(tiles):
            if lt < st: continue
            x = 70 + i * 480; y = 450 + slide(lt, st, 300)
            card(d, (x, y, x + 450, y + 380), fill=col, outline=col)
            punch(d, (x + 225, y + 170), val, 230, lt, st, WHITE)
            text(d, (x + 225, y + 320), lab, M(44, 900), SILVER, "mm")
        U = at("game", "117") - 0.3
        if lt > U:
            y = 940 + slide(lt, U, 300)
            card(d, (70, y, W - 70, y + 380), fill=WHITE, outline=NAVY, width=6)
            text(d, (W // 2, y + 50), "FINAL · SATURDAY IN DALLAS", M(28, 900), GREY, "mm")
            text(d, (290, y + 120), "MAVERICKS", M(38, 900), ROYAL, "mm")
            text(d, (W - 290, y + 120), "SUNS", M(38, 900), SUNS, "mm")
            punch(d, (290, y + 250), "117", 170, lt, U, ROYAL)
            text(d, (W // 2, y + 250), "–", A(120), GREY, "mm")
            punch(d, (W - 290, y + 250), "109", 170, lt, U + 0.12, SUNS)

    elif sid == "shots":
        title(d, 210, [[("HOW HE", "ink"), ("GOT 41", "u")]], 120, a, dy)
        S = at("shots", "13") - 0.3
        if lt > S:
            text(d, (80, 470), "FIELD GOALS", M(32, 900), GREY, "lm")
            text(d, (W - 80, 470), "13 / 23", A(64), ROYAL, "rm")
            dots(d, 80, 510, 23, 13, lt, S, ROYAL)
        T = at("shots", "15") - 0.3
        if lt > T:
            text(d, (80, 800), "FREE THROWS", M(32, 900), GREY, "lm")
            text(d, (W - 80, 800), "15 / 16", A(64), NAVY, "rm")
            dots(d, 80, 840, 16, 15, lt, T, NAVY)
        U = at("shots", "zero") - 0.3
        if lt > U:
            text(d, (80, 1060), "THREES", M(32, 900), GREY, "lm")
            text(d, (W - 80, 1060), "0 / 4", A(64), SUNS, "rm")
            dots(d, 80, 1100, 4, 0, lt, U, SUNS, r=30)
            stamp(img, "DIDN'T NEED ONE", 700, 1150, lt, U + 0.5, SUNS, 52, -4, fill=WHITE)

    elif sid == "young":
        title(d, 210, [[("YOUNGEST", "ink")], [("IN NBA HISTORY", "u")]], 110, a, dy)
        y = 560 + slide(lt, 0.1, -200)
        card(d, (70, y, W - 70, y + 330), fill=NAVY, outline=NAVY)
        text(d, (W // 2, y + 60), "40 POINTS + 15 ASSISTS IN A GAME", M(34, 900), SKY, "mm")
        text(d, (W // 2, y + 160), "COOPER FLAGG", P(86), WHITE, "mm")
        text(d, (W // 2, y + 265), "5 DAYS AFTER HIS 20TH BIRTHDAY", M(32, 900), SILVER, "mm")
        S = at("young", "youngest") - 0.2
        if lt > S:
            # age ruler 19 -> 21, marker at 20 + 5 days
            x0, x1, yy = 120, W - 120, 1150
            d.rounded_rectangle((x0, yy - 10, x1, yy + 10), 10, fill=DIM)
            k = ease((lt - S) / 0.6); mx = x0 + int((x1 - x0) * 0.5 * k + 6 * k)
            d.rounded_rectangle((x0, yy - 10, mx, yy + 10), 10, fill=ROYAL)
            for i, lab in enumerate(("AGE 19", "AGE 20", "AGE 21")):
                xx = x0 + (x1 - x0) * i // 2
                d.line((xx, yy - 30, xx, yy + 30), fill=NAVY, width=5)
                text(d, (xx, yy + 70), lab, M(28, 900), GREY, "mm")
            d.ellipse((mx - 26, yy - 26, mx + 26, yy + 26), fill=WHITE, outline=ROYAL, width=8)
            if lt > S + 0.7:
                pill(d, mx, yy - 130, "FLAGG", 34, fg=WHITE, bgc=ROYAL, anchor="m")

    elif sid == "b2b":
        title(d, 210, [[("BACK", "ink"), ("TO", "ink"), ("BACK", "u")]], 120, a, dy)
        games = [("WED · AT SACRAMENTO", "39", "15", "W 117-111", 0.15), ("SAT · VS PHOENIX", "41", "15", "W 117-109", at("b2b", "39") - 0.1)]
        for i, (lab, p_, a_, res, st) in enumerate(games):
            if lt < st: continue
            y = 470 + i * 470; xx = 70 + slide(lt, st, -600 if i == 0 else 600)
            card(d, (xx, y, xx + W - 140, y + 400), fill=WHITE, outline=ROYAL if i else NAVY, width=7)
            # ticket notches
            for nx in (xx, xx + W - 140):
                d.ellipse((nx - 30, y + 170, nx + 30, y + 230), fill=BG)
            text(d, (xx + 40, y + 55), lab, M(32, 900), GREY, "lm")
            text(d, (xx + W - 180, y + 55), res, M(32, 900), ROYAL, "rm")
            punch(d, (xx + 230, y + 220), p_, 190, lt, st + 0.1, NAVY)
            text(d, (xx + 230, y + 340), "PTS", M(34, 900), GREY, "mm")
            punch(d, (xx + W - 370, y + 220), a_, 190, lt, st + 0.25, ROYAL)
            text(d, (xx + W - 370, y + 340), "AST", M(34, 900), GREY, "mm")
            arrow(d, (xx + 330, y + 180), (xx + W - 470, y + 180), ease((lt - st - 0.3) / 0.5), SKY, 8)

    elif sid == "club":
        title(d, 210, [[("THE 35 + 15", "ink")], [("BACK-TO-BACK CLUB", "u")]], 84, a, dy)
        rows = [("OSCAR ROBERTSON", "1964-65", at("club", "Oscar") - 0.2, NAVY),
                ("NATE ARCHIBALD", "1972", at("club", "Archibald") - 0.2, NAVY),
                ("COOPER FLAGG", "2026", 0.3, ROYAL)]
        for i, (nm, yr, st, col) in enumerate(rows):
            if lt < st: continue
            y = 500 + i * 210; xx = 70 + slide(lt, st, 600)
            card(d, (xx, y, xx + W - 140, y + 170), fill=col if i == 2 else WHITE, outline=col, width=6)
            text(d, (xx + 50, y + 85), f"{i + 1}", A(90), WHITE if i == 2 else ROYAL, "mm")
            text(d, (xx + 110, y + 85), nm, M(42, 900), WHITE if i == 2 else INK, "lm")
            text(d, (xx + W - 180, y + 85), yr, A(64), SILVER if i == 2 else GREY, "rm")
        S = at("club", "54") - 0.35
        if lt > S:
            y = 1150 + slide(lt, S, 300)
            card(d, (220, y, W - 220, y + 260), fill=NAVY, outline=NAVY)
            punch(d, (W // 2, y + 110), str(count(lt, S, 0.6, 54)), 160, lt, S, WHITE)
            text(d, (W // 2, y + 215), "YEARS SINCE THE LAST ONE", M(28, 900), SKY, "mm")

    elif sid == "luka":
        title(d, 210, [[("40 + 15", "ink")], [("AS A MAVERICK", "u")]], 110, a, dy)
        polaroid(img, v, "l_lak", 790, 880, 380, 470, 6, prog, back((lt - 0.4) / 0.35)); d = ImageDraw.Draw(img)
        rows = [("LUKA DONČIĆ", "NOW A LAKER", at("luka", "Luka") - 0.3), ("COOPER FLAGG", "SATURDAY", 0.2)]
        for i, (nm, sub, st) in enumerate(rows):
            if lt < st: continue
            y = 560 + i * 300; xx = 70 - slide(lt, st, 500)
            card(d, (xx, y, xx + 480, y + 240), fill=ROYAL if i else WHITE, outline=ROYAL, width=6)
            text(d, (xx + 240, y + 95), nm, M(40, 900), WHITE if i else INK, "mm")
            text(d, (xx + 240, y + 170), sub, M(30, 900), SILVER if i else GREY, "mm")
        if lt > 0.2:
            stamp(img, "ONLY 2 EVER", 330, 1250, lt, max(0.2, at("luka", "Luka")), ROYAL, 64, -4, fill=WHITE)

    elif sid == "team":
        title(d, 210, [[("MAVS ARE", "ink"), ("ROLLING", "u")]], 96, a, dy)
        S = at("team", "19") - 0.3
        if lt > S:
            y = 460 + slide(lt, S, 300)
            card(d, (70, y, 530, y + 320), fill=NAVY, outline=NAVY)
            text(d, (300, y + 55), "RECORD", M(30, 900), SKY, "mm")
            punch(d, (300, y + 190), "19-11", 150, lt, S, WHITE)
            card(d, (W - 530, y, W - 70, y + 320), fill=WHITE, outline=ROYAL, width=6)
            text(d, (W - 300, y + 55), "WIN STREAK", M(30, 900), GREY, "mm")
            punch(d, (W - 300, y + 190), "4", 170, lt, S + 0.5, ROYAL)
        T = at("team", "seven") - 0.3
        if lt > T:
            text(d, (W // 2, 900), "LAST 8 GAMES", M(34, 900), GREY, "mm")
            for i in range(8):
                st = T + i * 0.08
                if lt < st: continue
                k = back((lt - st) / 0.2); x = 95 + i * 115; y = 960
                s = int(50 * k)
                col = ROYAL if i < 7 else WHITE
                d.rounded_rectangle((x + 50 - s, y + 50 - s, x + 50 + s, y + 50 + s), 16, fill=col, outline=NAVY if i < 7 else SUNS, width=5)
                if k > 0.8: text(d, (x + 50, y + 52), "W" if i < 7 else "L", A(58), WHITE if i < 7 else SUNS, "mm")
            if lt > T + 0.9:
                text(d, (W // 2, 1140), "7 WINS · 1 LOSS", M(24, 800), GREY, "mm")
                stamp(img, "7 OF 8", W // 2, 1290, lt, T + 0.9, ROYAL, 70, 4, fill=WHITE)

    elif sid == "take":
        y = 200 + dy
        card(d, (60, y, W - 60, y + 600), fill=NAVY, outline=NAVY, shadow=True)
        d.rounded_rectangle((60, y, W - 60, y + 26), 12, fill=ROYAL)
        text(d, (110, y + 110), "THE TAKE:", A(110), SKY, "lm")
        for i, ln in enumerate(["DALLAS TRADED ONE", "SUPERSTAR PASSER…", "AND ALREADY HAS", "THE NEXT ONE."]):
            text(d, (110, y + 225 + i * 90), ln, P(62), WHITE, "lm")
        tiles = [("32.9", "PTS / GAME", at("take", "32.9") - 0.4), ("10.6", "AST / GAME", at("take", "10.6") - 0.4)]
        if lt > at("take", "first") - 0.2:
            text(d, (W // 2, 880), "FLAGG · FIRST 9 DECEMBER GAMES", M(30, 900), GREY, "mm")
        for i, (v_, lab, st) in enumerate(tiles):
            if lt < st: continue
            x = 70 + i * 480; yy = 930 + slide(lt, st, 300)
            card(d, (x, yy, x + 450, yy + 300), fill=WHITE, outline=ROYAL, width=7)
            punch(d, (x + 225, yy + 130), v_, 150, lt, st, ROYAL)
            text(d, (x + 225, yy + 245), lab, M(32, 900), GREY, "mm")

    elif sid == "outro":
        title(d, 210, [[("TOP 10", "ink")], [("ALREADY?", "u")]], 150, a, dy)
        if lt > 0.5:
            pill(d, 300, 1240, "YES, ALREADY", 46, fg=WHITE, bgc=ROYAL, anchor="m")
            pill(d, 780, 1240, "NOT YET", 46, fg=WHITE, bgc=SUNS, anchor="m")
        if lt > 0.8:
            candle_badge(d, W // 2, 960, lt, 0.8)
        if lt > at("outro", "Comment") - 0.2:
            text(d, (W // 2, 1440), "Comment below · Follow @sportssauce", M(32, 800), GREY, "mm")

    draw_credits(ImageDraw.Draw(img), sid)
