"""Celtics' perfect December (Wed Dec 30 2026, BOS 115-100 at CHI, 13th straight) — news reaction.
Look: frosty pale-mint paper w/ a faint drifting wall-calendar grid, Celtics green + old gold + marker red,
Barlow Condensed Bold heads with torn green 'tape' tabs, Anton numbers, big DECEMBER calendar page that fills with
green W stamps, 1959 'Eisenhower' flashback card, 6-of-7 November slump dots, streak ruler 13 → 16 → 17 → 19,
tatum_a cut-out + tatum_b / parade polaroids, green chalkboard THE TAKE card. AI voice."""
import os, json as _json
import ss2
import ep_fake3 as fk
HERE = os.path.dirname(os.path.abspath(__file__))
BG = (236, 244, 238); INK = (16, 38, 28); GREEN = (0, 122, 51); GOLD = (186, 150, 83); WHITE = (255, 255, 255)
GREY = (104, 120, 110); GRID = (222, 234, 226); DIM = (206, 220, 210); RED = (200, 38, 44); MINT = (170, 214, 186)
DARK = (10, 64, 34)
ss2.set_theme(style="light", bg1=BG, bg2=BG, dots=GRID, card=WHITE, acc=GREEN,
              neg=RED, white=WHITE, grey=GREY, ink=INK, logo=GREEN, bar=GOLD, handle=GREEN,
              src=(110, 124, 114), credit_size=17, font_head=f"{HERE}/fonts/Anton.ttf",
              font_body=f"{HERE}/fonts/Montserrat.ttf", jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.24)
from ss2 import *
from PIL import ImageFont
from cutouts import load_cut, nice_sticker as _ns


def nice_sticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return _ns(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); _ns(c, layer, x, y, shadow); img.paste(c, (0, 0), c)


NAME = "celticsdec"
DATE = ""
JERSEY = ""
SPEED = 1.34
SOURCE = "Sources: AP (Fox Sports · Yahoo) · Boston.com · NBA.com · IBTimes"
fk.FOCUS.update({"tatum_b": (0.5, 0.25), "tatum_parade": (0.5, 0.35)})
polaroid, stamp, count = fk.polaroid, fk.stamp, fk.count
_bf = {}


def B(size):
    if size not in _bf: _bf[size] = ImageFont.truetype(f"{HERE}/fonts/BarlowCondensed-Bold.ttf", size)
    return _bf[size]


SCENES = [
    ("hook",
     "The last time the Celtics went a whole month without a loss, Eisenhower was president. It was December, nineteen fifty-nine.",
     "The last time the Celtics went a whole month without a loss, Eisenhower was president. It was December 1959."),
    ("game",
     "Until now. Boston won in Chicago Wednesday, one fifteen to one hundred. Payton Pritchard had twenty-seven off the bench, Paul George twenty-five, and Jayson Tatum twenty-four, with eighteen in the third quarter.",
     "Until now. Boston won in Chicago Wednesday, 115 to 100. Payton Pritchard had 27 off the bench, Paul George 25, and Jayson Tatum 24, with 18 in the third quarter."),
    ("month",
     "That made Boston twelve and oh in December. Thirteen and oh, if you count the NBA Cup final win over the Spurs.",
     "That made Boston 12 and 0 in December. 13 and 0, if you count the NBA Cup final win over the Spurs."),
    ("turn",
     "And right before this, they had lost six of seven. Now it's thirteen straight wins, their longest streak since twenty seventeen, eighteen. Boston is twenty-five and eight, best in the East.",
     "And right before this, they had lost 6 of 7. Now it's 13 straight wins, their longest streak since 2017-18. Boston is 25 and 8, best in the East."),
    ("history",
     "That nineteen fifty-nine team, with Bill Russell and Bob Cousy, won seventeen straight. The franchise record is nineteen, set in two thousand eight. Boston needs six more to tie it.",
     "That 1959 team, with Bill Russell and Bob Cousy, won 17 straight. The franchise record is 19, set in 2008. Boston needs 6 more to tie it."),
    ("take",
     "The take: trading Jaylen Brown for Paul George looked like a step back. It wasn't. George just dropped twenty-five, and Boston hasn't lost in a month. This is the team to beat in the East.",
     "The take: trading Jaylen Brown for Paul George looked like a step back. It wasn't. George just dropped 25, and Boston hasn't lost in a month. This is the team to beat in the East."),
    ("outro",
     "Do the Celtics reach nineteen straight? Comment below, and follow Sports Sauce.",
     "Do the Celtics reach 19 straight? Comment below, and follow Sports Sauce."),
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


CUES = [("hook", "tick", at("hook", "month")), ("hook", "riser", at("hook", "Eisenhower")), ("hook", "boom", at("hook", "1959.")),
        ("game", "whoosh", 0.0), ("game", "boom", at("game", "115")), ("game", "tick", at("game", "27")), ("game", "tick", at("game", "25,")),
        ("game", "tick", at("game", "24,")), ("game", "boom", at("game", "18")),
        ("month", "whoosh", 0.0), ("month", "boom", at("month", "12")), ("month", "boom", at("month", "13")),
        ("turn", "whoosh", 0.0), ("turn", "tick", at("turn", "6")), ("turn", "boom", at("turn", "13")), ("turn", "tick", at("turn", "25")),
        ("history", "whoosh", 0.0), ("history", "tick", at("history", "17")), ("history", "boom", at("history", "19,")), ("history", "boom", at("history", "6")),
        ("take", "boom", 0.15), ("take", "tick", at("take", "wasn't.")), ("take", "boom", at("take", "team")),
        ("outro", "tick", at("outro", "19"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"game": ["tatum_a"], "month": [], "turn": ["tatum_b"], "take": [], "outro": ["tatum_a"],
                "history": ["tatum_parade"]}


def draw_credits(d, sid):
    names = []
    for s in SCENE_PHOTOS.get(sid, []):
        c = PHOTO_CREDITS.get(s)
        if c and c not in names: names.append(c)
    if not names: return
    text(d, (W // 2, H - 100), "Photo: " + " · ".join(names) + ", via Wikimedia Commons", M(17, 600), ss2.TH["src"], "mm")


def calgrid(d, t):
    """Faint wall-calendar grid drifting slowly upward — this video's backdrop."""
    off = int(t * 10) % 150
    for k in range(-1, 15):
        y = k * 150 - off
        d.line((0, y, W, y), fill=GRID, width=3)
    for k in range(0, 8):
        x = 40 + k * 150
        d.line((x, 0, x, H), fill=GRID, width=3)


def title(d, y, lines, size, a=1.0, dy=0, x0=80):
    """Barlow Condensed Bold; ('word','g') parts sit on a torn green tape tab (white text)."""
    f = B(size)
    for line in lines:
        x = x0
        for s, kind in line:
            w = tw(d, s, f)
            if kind == "g":
                k = ease(a); pad = int(size * 0.16)
                x1 = x - pad + int((w + 2 * pad) * k)
                top = y + dy + int(size * 0.1); bot = y + dy + int(size * 1.12)
                pts = [(x - pad, top)]
                n = 8
                for i in range(n + 1):
                    pts.append((x - pad + (x1 - x + pad) * i // n, top + (6 if i % 2 else 0)))
                for i in range(n, -1, -1):
                    pts.append((x - pad + (x1 - x + pad) * i // n, bot - (7 if i % 2 else 0)))
                d.polygon(pts, fill=GREEN)
                text(d, (x, y + dy), s, f, WHITE)
            elif kind == "r":
                text(d, (x, y + dy), s, f, RED)
            else:
                text(d, (x, y + dy), s, f, INK)
            x += w + int(size * 0.25)
        y += int(size * 1.2)
    return y


def card(d, box, r=22, fill=WHITE, outline=GREEN, width=5, shadow=True):
    if shadow: d.rounded_rectangle((box[0] + 10, box[1] + 12, box[2] + 10, box[3] + 12), r, fill=DIM)
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def cut(slot, h):
    return load_cut(f"{HERE}/photos_{NAME}/_{slot}_cut.png", h)


def wmark(d, cx, cy, r, col=GREEN, txt="W", fg=WHITE, k=1.0):
    rr = int(r * k)
    if rr <= 2: return
    d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=col)
    if k > 0.8: text(d, (cx, cy + 2), txt, A(int(r * 1.1)), fg, "mm")


def calendar(d, x0, y0, lt, S, nW, cup_on, pw=940):
    """December tally board: 12 regular-season W stamps + 1 gold CUP stamp (no game dates implied)."""
    card(d, (x0, y0, x0 + pw, y0 + 820), fill=WHITE, outline=INK, width=6)
    d.rounded_rectangle((x0, y0, x0 + pw, y0 + 110), 22, fill=GREEN)
    d.rectangle((x0, y0 + 80, x0 + pw, y0 + 110), fill=GREEN)
    text(d, (x0 + pw // 2, y0 + 56), "DECEMBER", B(76), WHITE, "mm")
    text(d, (x0 + pw // 2, y0 + 150), "EVERY GAME · EVERY WIN", M(22, 900), GREY, "mm")
    cw = pw // 4
    for j in range(nW):
        cx = x0 + cw * (j % 4) + cw // 2; cy = y0 + 260 + (j // 4) * 150
        st = S + j * 0.12
        d.ellipse((cx - 56, cy - 56, cx + 56, cy + 56), outline=DIM, width=4)
        if lt > st: wmark(d, cx, cy, 56, GREEN, "W", WHITE, back((lt - st) / 0.22))
    if cup_on is not None and lt > cup_on:
        cx = x0 + pw // 2; cy = y0 + 720
        k = back((lt - cup_on) / 0.22)
        w = int(300 * k)
        if w > 10:
            d.rounded_rectangle((cx - w // 2, cy - 44, cx + w // 2, cy + 44), 44, fill=GOLD)
            if k > 0.8: text(d, (cx, cy + 2), "+ CUP FINAL W", B(50), WHITE, "mm")


def draw(v, img, d, sid, lt, dur, a, dy):
    S0 = {x["id"]: x["start"] for x in v.timing}[sid]
    calgrid(d, S0 + lt)

    if sid == "hook":
        title(d, 190, [[("A WHOLE MONTH.", "ink")], [("ZERO LOSSES.", "g")]], 150, a, dy)
        S = at("hook", "Eisenhower") - 0.3
        if lt > S:
            y = 620 + slide(lt, S, 500)
            card(d, (90, y, W - 90, y + 560), fill=(246, 240, 224), outline=GOLD, width=8)
            text(d, (W // 2, y + 70), "LAST TIME IT HAPPENED", M(30, 900), GREY, "mm")
            text(d, (W // 2, y + 160), "PRESIDENT EISENHOWER", B(80), INK, "mm")
            d.line((170, y + 230, W - 170, y + 230), fill=GOLD, width=4)
            U = at("hook", "1959.") - 0.5
            if lt > U:
                text(d, (W // 2, y + 300), "DECEMBER", B(60), GREY, "mm")
                punch(d, (W // 2, y + 430), "1959", 210, lt, U, GREEN)
        T = at("hook", "1959.") + 0.2
        if lt > T:
            stamp(img, "UNTIL NOW", W // 2, 1340, lt, T, RED, 90, -6)

    elif sid == "game":
        title(d, 190, [[("115-100", "ink"), ("AT CHICAGO", "g")]], 120, a, dy)
        m = cut("tatum_a", 1000)
        nice_sticker(img, m, W - m.width - 30 + slide(lt, 0.05, 600), 1500 - m.height, GREEN); d = ImageDraw.Draw(img)
        rows = [("PRITCHARD", "27", "OFF THE BENCH", "27"), ("GEORGE", "25", "POINTS", "25,"),
                ("TATUM", "24", "+ 10 ASSISTS", "24,")]
        for i, (nm, val, sub, w_) in enumerate(rows):
            st = at("game", w_) - 0.3
            if lt < st: continue
            x = 60 + slide(lt, st, -500); y = 440 + i * 235
            card(d, (x, y, x + 520, y + 205), fill=WHITE if i < 2 else GREEN, outline=GREEN, width=6)
            punch(d, (x + 110, y + 102), val, 130, lt, st, GREEN if i < 2 else WHITE)
            text(d, (x + 220, y + 75), nm, B(58), INK if i < 2 else WHITE, "lm")
            text(d, (x + 220, y + 140), sub, M(24, 900), GREY if i < 2 else MINT, "lm")
        U = at("game", "18") - 0.3
        if lt > U:
            y = 1160 + slide(lt, U, 300)
            card(d, (60, y, 580, y + 230), fill=INK, outline=INK)
            punch(d, (170, y + 115), "18", 130, lt, U, GOLD)
            text(d, (270, y + 85), "IN THE 3RD", B(54), WHITE, "lm")
            text(d, (270, y + 150), "QUARTER ALONE", M(24, 900), MINT, "lm")

    elif sid == "month":
        title(d, 190, [[("A PERFECT", "ink"), ("DECEMBER", "g")]], 120, a, dy)
        S = at("month", "12") - 0.6
        calendar(d, 70, 400, lt, S, 12, at("month", "13") + 0.2)
        T = at("month", "12") + 0.9
        if lt > T:
            pill(d, 70, 1250, "12-0 REGULAR SEASON", 38, fg=WHITE, bgc=GREEN, anchor="l")
        U = at("month", "13") + 0.3
        if lt > U:
            pill(d, W - 70, 1370, "13-0 WITH THE CUP FINAL", 34, fg=INK, bgc=GOLD, anchor="r")

    elif sid == "turn":
        title(d, 190, [[("FROM SLUMP", "ink")], [("TO STREAK", "g")]], 130, a, dy)
        S = at("turn", "6") - 0.3
        if lt > S:
            text(d, (80, 540), "NOVEMBER, JUST BEFORE THE RUN", M(26, 900), GREY, "lm")
            res = ["L", "L", "L", "L", "L", "L", "W"]
            for i, r in enumerate(res):
                st = S + i * 0.08
                if lt < st: continue
                wmark(d, 130 + i * 118, 640, 48, RED if r == "L" else GREEN, r, WHITE, back((lt - st) / 0.2))
            text(d, (80, 740), "LOST 6 OF 7", M(24, 800), GREY, "lm")
        T = at("turn", "13") - 0.3
        if lt > T:
            y = 800 + slide(lt, T, 300)
            card(d, (60, y, 620, y + 290), fill=GREEN, outline=GREEN)
            punch(d, (200, y + 145), "13", 190, lt, T, WHITE)
            text(d, (330, y + 105), "STRAIGHT", B(62), WHITE, "lm")
            text(d, (330, y + 165), "WINS", B(62), WHITE, "lm")
            text(d, (330, y + 225), "MOST SINCE 2017-18", M(20, 900), MINT, "lm")
        U = at("turn", "25") - 0.3
        if lt > U:
            y = 1130 + slide(lt, U, 300)
            card(d, (60, y, 620, y + 250), fill=WHITE, outline=GOLD, width=7)
            punch(d, (340, y + 105), "25-8", 130, lt, U, GREEN)
            text(d, (340, y + 205), "BEST IN THE EAST", M(28, 900), INK, "mm")
        polaroid(img, v, "tatum_b", 820, 1040, 360, 470, 5, lt / max(dur, 0.1), min(1.0, lt / 0.4))
        d = ImageDraw.Draw(img)

    elif sid == "history":
        title(d, 190, [[("CHASING", "ink"), ("HISTORY", "g")]], 130, a, dy)
        # streak ruler 0..20
        x0, x1, y = 90, W - 90, 640
        d.rounded_rectangle((x0, y - 26, x1, y + 26), 26, fill=WHITE, outline=INK, width=5)
        def X(n): return x0 + (x1 - x0) * n / 20
        k = ease(min(1.0, lt / 0.9))
        d.rounded_rectangle((x0, y - 26, int(X(13 * k)), y + 26), 26, fill=GREEN)
        for n in (0, 5, 10, 15, 20):
            text(d, (X(n), y + 60), str(n), M(24, 900), GREY, "mm")
        text(d, (X(13), y - 70), "NOW: 13", B(52), GREEN, "mm")
        marks = [(16, "2017-18", GREY, 0.3), (17, "1959", GOLD, at("history", "17") - 0.3),
                 (19, "RECORD · 2008-09", RED, at("history", "19,") - 0.3)]
        for i, (n, lab, col, st) in enumerate(marks):
            if lt < st: continue
            yy = y + 120 + i * 0
            d.line((X(n), y - 30, X(n), y + 30), fill=col, width=8)
        rows = [("17", "STRAIGHT · 1959", "RUSSELL & COUSY ERA", GOLD, at("history", "17") - 0.3),
                ("19", "FRANCHISE RECORD", "2008-09", RED, at("history", "19,") - 0.3)]
        for i, (val, l1, l2, col, st) in enumerate(rows):
            if lt < st: continue
            yy = 790 + i * 250 + slide(lt, st, 300)
            card(d, (60, yy, 640, yy + 220), fill=WHITE, outline=col, width=7)
            punch(d, (170, yy + 110), val, 140, lt, st, col)
            text(d, (280, yy + 85), l1, B(50), INK, "lm")
            text(d, (280, yy + 150), l2, M(22, 900), GREY, "lm")
        U = at("history", "6") - 0.3
        if lt > U:
            stamp(img, "6 TO TIE", 350, 1370, lt, U, GREEN, 96, -6, fill=WHITE)
        polaroid(img, v, "tatum_parade", 860, 1010, 330, 420, -5, lt / max(dur, 0.1), min(1.0, lt / 0.4))
        d = ImageDraw.Draw(img)
        text(d, (860, 1290), "2024 TITLE PARADE", M(20, 900), GREY, "mm")

    elif sid == "take":
        y = 180 + dy
        card(d, (60, y, W - 60, y + 620), fill=DARK, outline=DARK)
        d.rectangle((60, y + 20, 84, y + 600), fill=GOLD)
        text(d, (120, y + 105), "THE TAKE:", A(110), GOLD, "lm")
        for i, ln in enumerate(["LOSING JAYLEN BROWN", "WASN'T A STEP BACK.", "THE TEAM TO BEAT."]):
            text(d, (120, y + 250 + i * 110), ln, B(84), WHITE, "lm")
        S = at("take", "wasn't.") - 0.3
        if lt > S:
            y2 = 880 + slide(lt, S, 300)
            card(d, (60, y2, W - 60, y2 + 230), fill=WHITE, outline=GREEN, width=6)
            text(d, (120, y2 + 70), "THE TRADE WITH PHILLY · JULY 2026", M(26, 900), GREY, "lm")
            text(d, (120, y2 + 150), "OUT: BROWN", B(64), RED, "lm")
            text(d, (W - 120, y2 + 150), "IN: GEORGE", B(64), GREEN, "rm")
        T = at("take", "25,") - 0.3
        if lt > T:
            y3 = 1160 + slide(lt, T, 300)
            for j, (val, lab) in enumerate([("25", "GEORGE VS CHI"), ("13", "STRAIGHT WINS")]):
                x = 60 + j * 490
                card(d, (x, y3, x + 450, y3 + 240), fill=GREEN if j else WHITE, outline=GREEN, width=6)
                punch(d, (x + 225, y3 + 100), val, 130, lt, T + j * 0.2, WHITE if j else GREEN)
                text(d, (x + 225, y3 + 195), lab, M(26, 900), MINT if j else GREY, "mm")

    elif sid == "outro":
        title(d, 190, [[("19 STRAIGHT?", "ink")], [("YOUR CALL", "g")]], 140, a, dy)
        m = cut("tatum_a", 900)
        nice_sticker(img, m, W - m.width - 40, 1500 - m.height, GREEN); d = ImageDraw.Draw(img)
        if lt > 0.4:
            pill(d, 80, 700, "YES, RECORD FALLS", 42, fg=WHITE, bgc=GREEN, anchor="l")
            pill(d, 80, 840, "NO, IT ENDS SOON", 42, fg=WHITE, bgc=RED, anchor="l")
        if lt > at("outro", "Comment") - 0.2:
            text(d, (80, 1060), "Next: Friday at Utah", M(34, 800), INK, "lm")
            text(d, (80, 1180), "Comment below", M(36, 800), INK, "lm")
            text(d, (80, 1235), "Follow @sportssauce", M(32, 800), GREY, "lm")

    draw_credits(ImageDraw.Draw(img), sid)
