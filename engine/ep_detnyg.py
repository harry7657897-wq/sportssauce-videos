"""Lions 17, Giants 10 (MNF Mon Dec 28 2026, Ford Field) — news reaction, typography only (no player photos).
Look: pale silver-ice bg with faint drifting diagonal 'mowed turf' stripes, Lions Honolulu blue/silver lead +
Giants royal blue/red, Poppins ExtraBold heads with rounded pill tags, Anton numbers, 20-TD tile wall,
LT 2006 -> GIBBS 2026 bridge card, goal-line card, Goff stat ring, NFC North 12-3 vs 12-3 showdown card,
silver THE TAKE card with blue tab."""
import os, math, json as _json
import ss2
import ep_fake3 as fk
from PIL import ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
BG = (234, 240, 245); INK = (12, 26, 40); LIONS = (0, 118, 182); SILVER = (176, 183, 188)
NYG = (1, 35, 82); RED = (163, 13, 45); WHITE = (255, 255, 255); GREY = (92, 104, 116); ICE = (200, 226, 242)
BEARS = (11, 22, 42); ORANGE = (200, 56, 3)
ss2.set_theme(style="light", bg1=BG, bg2=BG, dots=(222, 230, 237), card=WHITE, acc=LIONS,
              neg=RED, white=WHITE, grey=GREY, ink=INK, logo=LIONS, bar=LIONS, handle=NYG,
              src=(110, 120, 130), credit_size=17, font_head=f"{HERE}/fonts/Poppins-ExtraBold.ttf",
              font_body=f"{HERE}/fonts/Montserrat.ttf", jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.22)
from ss2 import *

NAME = "detnyg"
DATE = ""
JERSEY = ""
SPEED = 1.24
SOURCE = "Sources: DetroitLions.com · Yahoo Sports · NBC New York · Heavy · FOX Sports · Respect My Region"
stamp = fk.stamp
GAP = {"hook": 0.3, "gibbs": 0.25, "lt": 0.3, "goff": 0.25, "stand": 0.25, "chi": 0.3, "take": 0.35}
_af = {}
def N(size):
    if size not in _af: _af[size] = ImageFont.truetype(f"{HERE}/fonts/Anton.ttf", size)
    return _af[size]

SCENES = [
    ("hook",
     "Seventeen to ten. The Lions survived the Giants, and now the division comes down to one game.",
     "17 to 10. The Lions survived the Giants, and now the division comes down to one game."),
    ("gibbs",
     "Jahmyr Gibbs scored twice: a four-yard catch from Jared Goff, then a twenty-yard run.",
     "Jahmyr Gibbs scored twice: a 4-yard catch from Jared Goff, then a 20-yard run."),
    ("lt",
     "That was his twentieth rushing touchdown. The first player since LaDainian Tomlinson in two thousand six with fifteen hundred yards and twenty scores. At twenty-four, the youngest ever to twenty.",
     "That was his 20th rushing TD. The first player since LaDainian Tomlinson in 2006 with 1,500 yards and 20 scores. At 24, the youngest ever to 20."),
    ("goff",
     "Goff went twenty-four of thirty-two, two hundred seventy-five yards, no picks.",
     "Goff went 24 of 32, 275 yards, no picks."),
    ("stand",
     "The defense made a goal-line stand before the half, and stopped New York's last two drives.",
     "The defense made a goal-line stand before the half, and stopped New York's last 2 drives."),
    ("chi",
     "Detroit is twelve and three. Next: at the Bears, also twelve and three, on Sunday, for the North. Chicago won the first one, thirty-nine to thirty-five.",
     "Detroit is 12-3. Next: at the Bears, also 12-3, on Sunday, for the North. Chicago won the first one, 39-35."),
    ("take",
     "The take: Gibbs is the best weapon in this race, but his fumble gave New York its only touchdown. Do that in Chicago and the Bears take the North.",
     "The take: Gibbs is the best weapon in this race, but his fumble gave New York its only touchdown. Do that in Chicago and the Bears take the North."),
    ("outro",
     "Lions or Bears: who wins the North? Comment, and follow Sports Sauce.",
     "Lions or Bears: who wins the North? Comment, and follow Sports Sauce."),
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


CUES = [("hook", "boom", 0.1), ("hook", "boom", at("hook", "survived")), ("hook", "tick", at("hook", "one")),
        ("gibbs", "whoosh", 0.0), ("gibbs", "boom", at("gibbs", "4-yard")), ("gibbs", "boom", at("gibbs", "20-yard")),
        ("gibbs", "tick", at("gibbs", "run.")),
        ("lt", "whoosh", 0.0), ("lt", "riser", at("lt", "20th") - 0.4), ("lt", "boom", at("lt", "20th")),
        ("lt", "boom", at("lt", "2006")), ("lt", "tick", at("lt", "1,500")), ("lt", "boom", at("lt", "youngest")),
        ("goff", "whoosh", 0.0), ("goff", "tick", at("goff", "24")), ("goff", "boom", at("goff", "275")),
        ("goff", "tick", at("goff", "picks")),
        ("stand", "whoosh", 0.0), ("stand", "boom", at("stand", "goal-line")), ("stand", "tick", at("stand", "last")),
        ("stand", "boom", at("stand", "drives")),
        ("chi", "whoosh", 0.0), ("chi", "tick", at("chi", "12-3.")),
        ("chi", "riser", at("chi", "Bears,") - 0.3), ("chi", "boom", at("chi", "North.")), ("chi", "boom", at("chi", "39-35")),
        ("take", "boom", 0.15), ("take", "tick", at("take", "fumble")), ("take", "boom", at("take", "Chicago")),
        ("outro", "tick", at("outro", "Bears:"))]

PHOTO_CREDITS = {}
SCENE_PHOTOS = {s: [] for s, _, _ in SCENES}


def credit_line(sid): return ""


def turf(d, lt):
    """Faint diagonal mowed-turf stripes drifting slowly to the right."""
    off = int(lt * 30) % 240
    for k in range(-8, 14):
        x = k * 240 + off
        col = (226, 234, 241) if k % 2 == 0 else (238, 243, 247)
        d.polygon([(x, 0), (x + 120, 0), (x + 120 - 700, H), (x - 700, H)], fill=col)


def title(d, y, lines, size, a=1.0, dy=0, x0=80):
    f = A(size)
    for line in lines:
        x = x0
        for s, kind in line:
            w = tw(d, s, f)
            if isinstance(kind, tuple) and kind[0] == "box":
                yy0 = y + dy + int(size * 0.16); yy1 = y + dy + int(size * 1.24)
                d.rounded_rectangle((x - 22, yy0, x + w + 22, yy1), (yy1 - yy0) // 2, fill=kind[1])
                text(d, (x, y + dy), s, f, WHITE); x += w + 44
            else:
                text(d, (x, y + dy), s, f, INK if kind == "ink" else kind); x += w + 22
        y += int(size * 1.25)
    return y


def card(d, box, r=26, fill=WHITE, outline=None, width=0, edge=None):
    d.rounded_rectangle((box[0] + 6, box[1] + 10, box[2] + 6, box[3] + 10), r, fill=(206, 216, 226))
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)
    if edge: d.rounded_rectangle((box[0], box[1], box[0] + 18, box[3]), 9, fill=edge)


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def draw(v, img, d, sid, lt, dur, a, dy):
    turf(d, lt)

    if sid == "hook":
        title(d, 170, [[("SURVIVED.", "ink")], [("NOW: CHICAGO", ("box", LIONS))]], 100, a, dy)
        y = 560 + slide(lt, 0.1, 500)
        card(d, (60, y, W - 60, y + 520), fill=WHITE)
        d.rounded_rectangle((60, y, W // 2, y + 24), 12, fill=LIONS); d.rounded_rectangle((W // 2, y, W - 60, y + 24), 12, fill=NYG)
        text(d, (300, y + 100), "LIONS", N(76), LIONS, "mm"); text(d, (W - 300, y + 100), "GIANTS", N(76), NYG, "mm")
        punch(d, (300, y + 320), "17", 300, lt, 0.2, LIONS)
        punch(d, (W - 300, y + 320), "10", 300, lt, 0.45, NYG)
        text(d, (W // 2, y + 470), "MONDAY NIGHT · FORD FIELD", M(28, 900), GREY, "mm")
        E = at("hook", "one") - 0.3
        if lt > E:
            k = ease((lt - E) / 0.4)
            ww = int((W - 240) * k)
            d.rounded_rectangle((120, 1200, 120 + max(60, ww), 1330), 65, fill=INK)
            if k > 0.7: text(d, (W // 2, 1265), "1 GAME FOR THE DIVISION", M(40, 900), WHITE, "mm")

    elif sid == "gibbs":
        title(d, 170, [[("GIBBS,", "ink"), ("TWICE", ("box", LIONS))]], 110, a, dy)
        for i, (top, big, sub, w0) in enumerate((("TD #1", "4 YDS", "CATCH FROM GOFF", "4-yard"),
                                                  ("TD #2", "20 YDS", "RUSHING TD", "20-yard"))):
            st = at("gibbs", w0) - 0.3
            if lt > st:
                y = 450 + i * 380 + slide(lt, st, 500)
                card(d, (60, y, W - 60, y + 330), fill=LIONS if i else WHITE, edge=None if i else LIONS)
                c1 = ICE if i else GREY; c2 = WHITE if i else LIONS
                text(d, (120, y + 70), top, M(32, 900), c1, "lm")
                punch(d, (120, y + 190), big, 150, lt, st, c2, "lm")
                text(d, (W - 110, y + 190), sub, M(32, 900), c1, "rm")
        S = at("gibbs", "run.") + 0.1
        if lt > S:
            stamp(img, "14-0 LIONS", W // 2, 1360, lt, S, NYG, 92, -5, fill=WHITE); d = ImageDraw.Draw(img)

    elif sid == "lt":
        title(d, 170, [[("20 RUSHING TDs", "ink")], [("RARE AIR", ("box", LIONS))]], 100, a, dy)
        S = at("lt", "20th") - 0.6
        # wall of 20 tiles filling in
        if lt > S:
            shown = min(20, int((lt - S) / 0.05) + 1)
            for i in range(20):
                r, c = divmod(i, 10); x = 80 + c * 94; y = 470 + r * 94
                col = LIONS if i < shown else (220, 228, 236)
                if i == 19 and shown == 20: col = ORANGE
                d.rounded_rectangle((x, y, x + 80, y + 80), 14, fill=col)
                if i < shown: text(d, (x + 40, y + 40), str(i + 1), N(40), WHITE, "mm")
        T = at("lt", "2006") - 0.4
        if lt > T:
            y = 720 + slide(lt, T, 600)
            card(d, (60, y, W - 60, y + 330), fill=WHITE, edge=NYG)
            text(d, (110, y + 60), "1,500+ RUSH YDS + 20 RUSH TDs", M(30, 900), GREY, "lm")
            text(d, (110, y + 170), "TOMLINSON", N(84), NYG, "lm"); text(d, (110, y + 260), "2006", N(56), GREY, "lm")
            text(d, (W // 2 + 20, y + 190), "→", N(110), SILVER, "mm")
            text(d, (W - 110, y + 170), "GIBBS", N(84), LIONS, "rm"); text(d, (W - 110, y + 260), "2026", N(56), LIONS, "rm")
        Y = at("lt", "youngest") - 0.3
        if lt > Y:
            x = 60 - slide(lt, Y, 600)
            card(d, (x, 1110, x + W - 120, 1360), fill=INK)
            text(d, (x + 50, 1170), "YOUNGEST EVER TO 20 RUSH TDs", M(30, 900), ICE, "lm")
            punch(d, (x + 50, 1280), "AGE 24", 120, lt, Y, WHITE, "lm")

    elif sid == "goff":
        title(d, 170, [[("GOFF WAS", "ink")], [("SHARP", ("box", LIONS))]], 110, a, dy)
        S = at("goff", "24") - 0.3
        cx, cy, R = W // 2, 830, 230
        d.ellipse((cx - R, cy - R, cx + R, cy + R), outline=(214, 224, 234), width=44)
        if lt > S:
            k = ease((lt - S) / 0.9)
            d.arc((cx - R, cy - R, cx + R, cy + R), -90, -90 + 360 * 24 / 32 * k, fill=LIONS, width=44)
            text(d, (cx, cy - 30), f"{int(round(24 * k))}/32", N(120), INK, "mm")
            text(d, (cx, cy + 80), "COMPLETIONS", M(28, 900), GREY, "mm")
        for i, (lab, val, w0) in enumerate((("PASS YARDS", "275", "275"), ("INTERCEPTIONS", "0", "no"))):
            st = at("goff", w0) - 0.3
            if lt > st:
                x = 60 + i * 500
                card(d, (x, 1130, x + 460, 1400), fill=WHITE, edge=LIONS if i == 0 else NYG)
                text(d, (x + 240, 1190), lab, M(26, 900), GREY, "mm")
                punch(d, (x + 240, 1310), val, 130, lt, st, LIONS if i == 0 else NYG)

    elif sid == "stand":
        title(d, 170, [[("THE DEFENSE", "ink")], [("HELD", ("box", NYG))]], 110, a, dy)
        G = at("stand", "goal-line") - 0.3
        if lt > G:
            y = 460 + slide(lt, G, 500)
            card(d, (60, y, W - 60, y + 300), fill=WHITE, edge=LIONS)
            # mini end zone strip
            d.rectangle((W - 360, y + 40, W - 110, y + 260), fill=ICE)
            for k in range(5): d.line((W - 360 + k * 50, y + 40, W - 360 + k * 50, y + 260), fill=WHITE, width=4)
            text(d, (W - 235, y + 150), "END ZONE", M(24, 900), LIONS, "mm")
            text(d, (110, y + 80), "END OF 1ST HALF", M(28, 900), GREY, "lm")
            text(d, (110, y + 190), "GOAL-LINE STAND", N(78), INK, "lm")
        L = at("stand", "last") - 0.3
        if lt > L:
            x = 60 - slide(lt, L, 600)
            card(d, (x, 820, x + W - 120, 1080), fill=LIONS)
            text(d, (x + 50, 880), "GIANTS' LAST 2 DRIVES", M(30, 900), ICE, "lm")
            punch(d, (x + 50, 990), "STOPPED", 110, lt, L, WHITE, "lm")
        Hm = at("stand", "drives") + 0.2
        if lt > Hm:
            stamp(img, "GAME: LIONS", W // 2, 1270, lt, Hm, RED, 70, -4, fill=WHITE); d = ImageDraw.Draw(img)

    elif sid == "chi":
        title(d, 170, [[("NFC NORTH", "ink")], [("ON THE LINE", ("box", LIONS))]], 104, a, dy)
        for i, (team, rec, col, w0) in enumerate((("LIONS", "12-3", LIONS, "12-3."), ("GIANTS", "8-6-1", NYG, "12-3."))):
            st = at("chi", w0) - 0.3
            if lt > st:
                x = 60 + i * 500
                card(d, (x, 460, x + 460, 700), fill=WHITE, edge=col)
                text(d, (x + 240, 515), team, M(28, 900), GREY, "mm")
                punch(d, (x + 240, 620), rec, 110, lt, st, col)
        B = at("chi", "Bears,") - 0.3
        if lt > B:
            y = 760 + slide(lt, B, 600)
            card(d, (60, y, W - 60, y + 330), fill=INK)
            text(d, (W // 2, y + 60), "SUNDAY · SOLDIER FIELD", M(30, 900), ICE, "mm")
            text(d, (250, y + 175), "LIONS", N(80), (120, 190, 235), "mm"); text(d, (250, y + 265), "12-3", N(60), WHITE, "mm")
            text(d, (W // 2, y + 210), "AT", N(60), SILVER, "mm")
            text(d, (W - 250, y + 175), "BEARS", N(80), ORANGE, "mm"); text(d, (W - 250, y + 265), "12-3", N(60), WHITE, "mm")
        T = at("chi", "39-35") - 0.3
        if lt > T:
            x = 60 - slide(lt, T, 600)
            card(d, (x, 1160, x + W - 120, 1400), fill=WHITE, edge=ORANGE)
            text(d, (x + 50, 1215), "FIRST MEETING: BEARS WON", M(30, 900), GREY, "lm")
            punch(d, (x + 50, 1320), "39-35", 110, lt, T, BEARS, "lm")

    elif sid == "take":
        y = 170 + dy
        card(d, (60, y, W - 60, y + 860), fill=(222, 228, 234))
        d.rounded_rectangle((60, y, 420, y + 120), 26, fill=LIONS)
        text(d, (240, y + 60), "THE TAKE", N(70), WHITE, "mm")
        f = N(76)
        lines = [("GIBBS = BEST WEAPON", LIONS, at("take", "best")),
                 ("IN THIS RACE.", INK, at("take", "race,")),
                 ("HIS FUMBLE = NYG's", RED, at("take", "fumble")),
                 ("ONLY TOUCHDOWN.", RED, at("take", "only")),
                 ("REPEAT IT = BEARS' NORTH.", BEARS, at("take", "Chicago"))]
        for i, (ln, col, st) in enumerate(lines):
            if lt > st - 0.25:
                text(d, (110, y + 230 + i * 120), ln, N(76 if i < 4 else 64), col, "lm")
        Q = at("take", "Chicago") - 0.3
        if lt > Q:
            for i, (lab, val) in enumerate((("RUSH TDs", "20"), ("GIBBS TDs MNF", "2"), ("GIANTS TDs", "1"))):
                cx = 220 + i * 320
                card(d, (cx - 140, 1100, cx + 140, 1340), fill=WHITE, edge=LIONS)
                text(d, (cx + 10, 1160), lab, M(22, 900), GREY, "mm")
                punch(d, (cx + 10, 1260), val, 100, lt, Q + i * 0.12, LIONS if i < 2 else RED)

    elif sid == "outro":
        title(d, 170, [[("WHO WINS", "ink")], [("THE NORTH?", ("box", LIONS))]], 104, a, dy)
        if lt > 0.4:
            pill(d, 250, 720, "LIONS", 70, fg=WHITE, bgc=LIONS, anchor="m")
            pill(d, W - 250, 720, "BEARS", 70, fg=WHITE, bgc=ORANGE, anchor="m")
        if lt > 0.8:
            card(d, (140, 880, W - 140, 1180), fill=WHITE, edge=LIONS)
            text(d, (W // 2, 950), "SUNDAY · WINNER TAKES THE DIVISION", M(28, 900), GREY, "mm")
            text(d, (W // 2, 1070), "12-3 vs 12-3", N(100), INK, "mm")
        if lt > at("outro", "Comment") - 0.2:
            text(d, (W // 2, 1300), "Comment below · Follow @sportssauce", M(32, 800), GREY, "mm")
