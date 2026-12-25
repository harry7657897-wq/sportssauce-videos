"""Texans 17, Eagles 13 (TNF Wk 16, Christmas Eve, rain in Philly) — news reaction.
Look: pale rain-grey 'window' bg with slanted rain streaks, Texans deep steel blue + battle red,
Eagles midnight green as the opponent, Poppins ExtraBold heads + Anton numbers, passing-yard 'gauge'
that crawls then jumps, punt tally of 17 footballs, 13-10 → 13-17 flip scoreboard, 0-6 → 1-6 history
ledger, Stroud polaroid (2023 Combine), steel-blue THE TAKE card with red tab."""
import os, json as _json
import ss2
import ep_fake3 as fk
from PIL import ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
BG = (234, 238, 243); INK = (12, 22, 34); HOU = (3, 32, 47); RED = (167, 25, 48); PHI = (0, 76, 84)
SILVER = (165, 172, 175); WHITE = (255, 255, 255); GREY = (96, 106, 120); LIGHT = (214, 221, 230)
ss2.set_theme(style="light", bg1=BG, bg2=BG, dots=(222, 228, 236), card=WHITE, acc=RED,
              neg=RED, white=WHITE, grey=GREY, ink=INK, logo=RED, bar=RED, handle=HOU,
              src=(116, 124, 138), credit_size=17, font_head=f"{HERE}/fonts/Poppins-ExtraBold.ttf",
              font_body=f"{HERE}/fonts/Montserrat.ttf", jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.22)
from ss2 import *

NAME = "texphi"
DATE = ""
JERSEY = ""
SPEED = 1.15
SOURCE = "Sources: ESPN · AP · NBC Sports/PFT · Fox Sports · NBC Philadelphia"
fk.FOCUS.update({"stroud_a": (0.5, 0.4)})
polaroid, stamp = fk.polaroid, fk.stamp
GAP = {"hook": 0.3, "setup": 0.25, "ugly": 0.25, "late": 0.3, "drive": 0.3, "history": 0.3, "take": 0.35}
_af = {}
def N(size):  # Anton numbers
    if size not in _af: _af[size] = ImageFont.truetype(f"{HERE}/fonts/Anton.ttf", size)
    return _af[size]

SCENES = [
    ("hook",
     "C.J. Stroud had just sixty passing yards, until the final drive. Then he threw for fifty-four on one march, and won the game.",
     "C.J. Stroud had just 60 passing yards… until the final drive. Then he threw for 54 on one march, and won the game."),
    ("setup",
     "Christmas Eve, pouring rain in Philadelphia. Both teams already out of the playoffs, and the Eagles down to third-string quarterback Tanner McKee.",
     "Christmas Eve, pouring rain in Philadelphia. Both teams already out of the playoffs, and the Eagles down to third-string QB Tanner McKee."),
    ("ugly",
     "It was ugly. Seventeen punts between the two teams.",
     "It was ugly. 17 punts between the two teams."),
    ("late",
     "Philly kicked a field goal to lead thirteen to ten, with about four minutes left.",
     "Philly kicked a field goal to lead 13 to 10, with about 4 minutes left."),
    ("drive",
     "Then Stroud found Marvin Harrison Junior, a Philadelphia native, for a twenty-nine yard touchdown, with forty-six seconds left. Texans seventeen, Eagles thirteen.",
     "Then Stroud found Marvin Harrison Jr., a Philadelphia native, for a 29-yard touchdown with 46 seconds left. Texans 17, Eagles 13."),
    ("history",
     "Houston had never beaten the Eagles. Zero and six all time, until Thursday night.",
     "Houston had never beaten the Eagles. 0 and 6 all-time… until Thursday night."),
    ("take",
     "The take: ignore the one hundred fourteen yards. When Houston finally needed one drive, Stroud and Harrison delivered it. That's the duo to build around.",
     "The take: ignore the 114 yards. When Houston finally needed one drive, Stroud and Harrison delivered it. That's the duo to build around."),
    ("outro",
     "Is Stroud still Houston's quarterback of the future? Comment, and follow Sports Sauce.",
     "Is Stroud still Houston's quarterback of the future? Comment, and follow Sports Sauce."),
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


CUES = [("hook", "boom", 0.1), ("hook", "tick", at("hook", "60")), ("hook", "riser", at("hook", "Then")),
        ("hook", "boom", at("hook", "54")), ("hook", "tick", at("hook", "won")),
        ("setup", "whoosh", 0.0), ("setup", "tick", at("setup", "rain")), ("setup", "tick", at("setup", "out")),
        ("setup", "boom", at("setup", "third-string")),
        ("ugly", "whoosh", 0.0), ("ugly", "boom", at("ugly", "17")),
        ("late", "whoosh", 0.0), ("late", "boom", at("late", "13")), ("late", "tick", at("late", "4")),
        ("drive", "riser", 0.0), ("drive", "tick", at("drive", "Harrison")), ("drive", "boom", at("drive", "29-yard")),
        ("drive", "tick", at("drive", "46")), ("drive", "boom", at("drive", "Texans")),
        ("history", "whoosh", 0.0), ("history", "boom", at("history", "never")), ("history", "tick", at("history", "0")),
        ("history", "boom", at("history", "until")),
        ("take", "boom", 0.15), ("take", "tick", at("take", "114")), ("take", "boom", at("take", "duo")),
        ("outro", "tick", at("outro", "future"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": [], "setup": [], "ugly": [], "late": [], "drive": ["stroud_a"], "history": [],
                "take": ["stroud_a"], "outro": ["stroud_a"]}


def credit_line(sid): return ""


def draw_credits(d, sid):
    names = []
    for s in SCENE_PHOTOS.get(sid, []):
        c = PHOTO_CREDITS.get(s)
        if c and c not in names: names.append(c)
    if not names: return
    text(d, (W // 2, H - 100), "Photo: " + " · ".join(names) + ", via Wikimedia Commons", M(17, 600), ss2.TH["src"], "mm")


def rain(d, lt):
    """Slanted rain streaks drifting down."""
    off = int(lt * 420) % 160
    for i in range(-2, 16):
        for j in range(-1, 14):
            x = (i * 83 + j * 37) % (W + 120) - 60
            y = j * 160 + off + (i * 53) % 160 - 160
            d.line((x, y, x - 14, y + 46), fill=(208, 216, 228), width=3)


def title(d, y, lines, size, a=1.0, dy=0, x0=80):
    f = A(size)
    for line in lines:
        x = x0
        for s, kind in line:
            w = tw(d, s, f)
            if isinstance(kind, tuple) and kind[0] == "box":
                d.rectangle((x - 12, y + dy + int(size * 0.18), x + w + 12, y + dy + int(size * 1.22)), fill=kind[1])
                text(d, (x, y + dy), s, f, WHITE); x += w + 28
            else:
                text(d, (x, y + dy), s, f, INK if kind == "ink" else kind); x += w
        y += int(size * 1.18)
    return y


def card(d, box, r=18, fill=WHITE, outline=None, width=0, edge=None):
    d.rounded_rectangle((box[0] + 6, box[1] + 12, box[2] + 6, box[3] + 12), r, fill=(206, 213, 224))
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)
    if edge: d.rounded_rectangle((box[0], box[1], box[2], box[1] + 16), 8, fill=edge)


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def football(d, cx, cy, s=1.0, col=(124, 62, 30)):
    d.ellipse((cx - 34 * s, cy - 21 * s, cx + 34 * s, cy + 21 * s), fill=col, outline=WHITE, width=3)
    d.line((cx - 13 * s, cy, cx + 13 * s, cy), fill=WHITE, width=3)
    for k in (-7, 0, 7):
        d.line((cx + k * s, cy - 5 * s, cx + k * s, cy + 5 * s), fill=WHITE, width=2)


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)
    rain(d, lt)

    if sid == "hook":
        title(d, 190, [[("C.J. STROUD", ("box", HOU))]], 96, a, dy)
        text(d, (80, 345), "PASSING YARDS, TEXANS AT EAGLES", M(30, 900), GREY, "la")
        # gauge: vertical tube that crawls to 60 then jumps to 114
        x0, x1, yb, yt = 110, 330, 1400, 470
        d.rounded_rectangle((x0, yt, x1, yb), 30, fill=LIGHT)
        T1 = at("hook", "60") - 0.3; T2 = at("hook", "54") - 0.3
        val = 0
        if lt > 0.2: val = 60 * ease((lt - 0.2) / max(0.4, T1 + 0.4 - 0.2))
        if lt > T2: val = 60 + 54 * ease((lt - T2) / 0.6)
        hh = int((yb - yt) * val / 114)
        lo = min(hh, int((yb - yt) * 60 / 114))
        d.rounded_rectangle((x0, yb - lo, x1, yb), 30, fill=SILVER)
        if hh > lo: d.rounded_rectangle((x0, yb - hh, x1, yb - lo + 20), 30, fill=RED)
        y60 = yb - int((yb - yt) * 60 / 114)
        d.line((x1 + 10, y60, x1 + 60, y60), fill=GREY, width=4)
        if lt > T1:
            text(d, (400, y60 - 10), "60", N(170), SILVER if lt > T2 else INK, "lm")
            text(d, (400, y60 + 90), "all game… before the last drive", M(30, 800), GREY, "lm")
        if lt > T2:
            punch(d, (400, yt + 70), "+54", 190, lt, T2, RED, "lm")
            text(d, (400, yt + 190), "on ONE drive", M(40, 900), RED, "lm")
        if lt > at("hook", "won") - 0.3:
            pill(d, 400, y60 + 200, "= game-winning drive", 38, fg=WHITE, bgc=HOU)

    elif sid == "setup":
        title(d, 190, [[("CHRISTMAS EVE", "ink")], [("IN THE ", "ink"), ("RAIN", ("box", PHI))]], 104, a, dy)
        y = 520 + slide(lt, 0.1, -200)
        card(d, (60, y, W - 60, y + 300), fill=WHITE, edge=SILVER)
        text(d, (W // 2, y + 60), "THURSDAY NIGHT FOOTBALL · PHILADELPHIA", M(26, 800), GREY, "mm")
        text(d, (290, y + 170), "TEXANS", A(64), HOU, "mm"); text(d, (W - 290, y + 170), "EAGLES", A(64), PHI, "mm")
        text(d, (W // 2, y + 170), "at", M(40, 800), GREY, "mm")
        O = at("setup", "out") - 0.3
        if lt > O:
            stamp(img, "BOTH ELIMINATED", W // 2, y + 340, lt, O, RED, 64, -4, fill=WHITE); d = ImageDraw.Draw(img)
        Q = at("setup", "third-string") - 0.4
        if lt > Q:
            x = 60 + slide(lt, Q, 700)
            card(d, (x, 1000, x + W - 120, 1330), fill=PHI)
            text(d, (x + 50, 1060), "EAGLES AT QUARTERBACK", M(28, 900), (170, 210, 214), "lm")
            text(d, (x + 50, 1150), "QB3: TANNER McKEE", A(66), WHITE, "lm")
            text(d, (x + 50, 1250), "Jalen Hurts & Joe Milton out", M(32, 800), (200, 226, 228), "lm")

    elif sid == "ugly":
        title(d, 190, [[("IT WAS ", "ink"), ("UGLY", ("box", RED))]], 120, a, dy)
        S = at("ugly", "17") - 0.5
        n = 0 if lt < S else min(17, int((lt - S) / 0.07) + 1)
        for i in range(n):
            r, c = divmod(i, 5)
            col = HOU if i < 9 else PHI
            football(d, 190 + c * 175, 560 + r * 150, 1.6, col)
        if lt > S:
            punch(d, (W // 2, 1200), f"{n} PUNTS", 170, lt, S, INK)
        if lt > S + 1.3:
            text(d, (W // 2, 1330), "Texans 9 · Eagles 8", M(36, 800), GREY, "mm")
        # legend
        d.rounded_rectangle((80, 430, 110, 460), 6, fill=HOU); text(d, (124, 445), "HOU", M(26, 900), HOU, "lm")
        d.rounded_rectangle((230, 430, 260, 460), 6, fill=PHI); text(d, (274, 445), "PHI", M(26, 900), PHI, "lm")

    elif sid == "late":
        title(d, 190, [[("LATE ", "ink"), ("LEAD", ("box", PHI))]], 120, a, dy)
        y = 470 + slide(lt, 0.05, -300)
        card(d, (60, y, W - 60, y + 460), fill=INK)
        text(d, (W // 2, y + 60), "4TH QUARTER", M(28, 900), SILVER, "mm")
        text(d, (280, y + 140), "TEXANS", A(56), (150, 180, 205), "mm"); text(d, (W - 280, y + 140), "EAGLES", A(56), (110, 200, 190), "mm")
        S = at("late", "13") - 0.3
        text(d, (280, y + 290), "10", N(210), WHITE, "mm")
        if lt > S: punch(d, (W - 280, y + 290), "13", 210, lt, S, (120, 230, 200))
        else: text(d, (W - 280, y + 290), "10", N(210), WHITE, "mm")
        T = at("late", "4") - 0.3
        if lt > T:
            card(d, (250, 1040, W - 250, 1290), fill=WHITE, edge=RED)
            text(d, (W // 2, 1100), "TIME LEFT", M(28, 900), GREY, "mm")
            punch(d, (W // 2, 1200), "≈ 4:00", 120, lt, T, RED)

    elif sid == "drive":
        title(d, 190, [[("THE ", "ink"), ("ANSWER", ("box", RED))]], 120, a, dy)
        polaroid(img, v, "stroud_a", 250, 560, 250, 250, -6, prog, back((lt - 0.05) / 0.35)); d = ImageDraw.Draw(img)
        text(d, (250, 740), "C.J. Stroud (2023 Combine)", M(20, 700), GREY, "mm")
        if lt > at("drive", "Harrison") - 0.3:
            x = 470 + slide(lt, at("drive", "Harrison") - 0.3, 600)
            card(d, (x, 430, x + 550, 700), fill=HOU)
            text(d, (x + 40, 480), "TARGET", M(26, 900), SILVER, "lm")
            text(d, (x + 40, 560), "MARVIN", A(56), WHITE, "lm")
            text(d, (x + 40, 630), "HARRISON JR.", A(56), WHITE, "lm")
            if lt > at("drive", "native") - 0.3:
                pill(d, x + 20, 720, "Philly native", 30, fg=WHITE, bgc=RED)
        # field strip
        y0 = 860; x0, x1 = 60, W - 60
        d.rounded_rectangle((x0, y0, x1, y0 + 220), 18, fill=(52, 110, 72))
        d.rectangle((x1 - 160, y0, x1 - 18, y0 + 220), fill=HOU)
        text(d, (x1 - 89, y0 + 110), "TD", A(56), WHITE, "mm")
        ypx = (x1 - 160 - x0 - 40) / 30
        for yd in (0, 10, 20, 29):
            xx = int(x1 - 160 - yd * ypx)
            d.line((xx, y0, xx, y0 + 220), fill=WHITE, width=5 if yd == 0 else 2)
        B = at("drive", "29-yard") - 0.5
        k = ease((lt - B) / 0.7) if lt > B else 0
        sx = int(x1 - 160 - 29 * ypx)
        bx = int(sx + (x1 - 89 - sx) * k); by = int(y0 + 110 - 70 * 4 * k * (1 - k))
        football(d, bx, by, 1.2)
        if k == 0: text(d, (sx + 10, y0 + 40), "29 YDS OUT", M(28, 900), WHITE, "la")
        C = at("drive", "46") - 0.3
        if lt > C:
            card(d, (60, 1140, 500, 1380), fill=WHITE, edge=RED)
            text(d, (280, 1195), "TIME LEFT", M(26, 900), GREY, "mm")
            punch(d, (280, 1295), "0:46", 120, lt, C, RED)
        F = at("drive", "Texans") - 0.3
        if lt > F:
            card(d, (560, 1140, W - 60, 1380), fill=HOU)
            text(d, (W - 270, 1195), "FINAL", M(26, 900), SILVER, "mm")
            punch(d, (W - 270, 1295), "17-13", 120, lt, F, WHITE)

    elif sid == "history":
        title(d, 190, [[("FRANCHISE", "ink")], [("FIRST", ("box", HOU))]], 120, a, dy)
        text(d, (80, 520), "TEXANS ALL-TIME VS EAGLES", M(32, 900), GREY, "la")
        N0 = at("history", "never") - 0.3
        for i in range(7):
            cx = 150 + i * 130; cy = 680
            if i < 6:
                if lt > N0 + i * 0.12:
                    d.rounded_rectangle((cx - 52, cy - 52, cx + 52, cy + 52), 14, fill=WHITE, outline=SILVER, width=4)
                    text(d, (cx, cy), "L", N(64), SILVER, "mm")
            else:
                U = at("history", "until") - 0.3
                if lt > U:
                    d.rounded_rectangle((cx - 58, cy - 58, cx + 58, cy + 58), 14, fill=RED)
                    punch(d, (cx, cy), "W", 76, lt, U, WHITE)
                elif lt > N0 + 0.8:
                    d.rounded_rectangle((cx - 52, cy - 52, cx + 52, cy + 52), 14, outline=RED, width=4)
                    text(d, (cx, cy), "?", N(64), RED, "mm")
        Z = at("history", "0") - 0.3
        if lt > Z:
            rec = "1-6" if lt > at("history", "until") - 0.3 else "0-6"
            card(d, (180, 860, W - 180, 1260), fill=WHITE, edge=HOU if rec == "1-6" else SILVER)
            text(d, (W // 2, 930), "ALL-TIME RECORD", M(28, 900), GREY, "mm")
            punch(d, (W // 2, 1090), rec, 230, lt, Z if rec == "0-6" else at("history", "until") - 0.3, HOU if rec == "1-6" else SILVER)
            if rec == "1-6": text(d, (W // 2, 1215), "first win ever over Philly", M(32, 800), RED, "mm")

    elif sid == "take":
        y = 190 + dy
        card(d, (60, y, W - 60, y + 760), fill=HOU)
        d.rounded_rectangle((60, y, 360, y + 120), 18, fill=RED)
        text(d, (210, y + 60), "THE TAKE", A(56), WHITE, "mm")
        f = A(64)
        lines = [("IGNORE THE 114 YARDS.", SILVER, at("take", "114")),
                 ("WHEN HOUSTON NEEDED", WHITE, at("take", "When")),
                 ("ONE DRIVE, STROUD +", WHITE, at("take", "Stroud")),
                 ("HARRISON DELIVERED.", WHITE, at("take", "delivered")),
                 ("BUILD AROUND THIS DUO.", (255, 120, 138), at("take", "duo"))]
        for i, (ln, col, st) in enumerate(lines):
            if lt > st - 0.25:
                text(d, (110, y + 200 + i * 100), ln, f, col, "lm")
        polaroid(img, v, "stroud_a", 300, 1200, 260, 260, -5, prog, back((lt - 0.2) / 0.35)); d = ImageDraw.Draw(img)
        if lt > at("take", "delivered") - 0.3:
            x = 520
            card(d, (x, 1060, W - 60, 1360), fill=WHITE, edge=RED)
            text(d, (x + 40, 1110), "FINAL DRIVE", M(26, 900), GREY, "lm")
            text(d, (x + 40, 1200), "54 PASS YDS", N(70), HOU, "lm")
            text(d, (x + 40, 1300), "+ 29-yd TD at 0:46", M(30, 800), RED, "lm")

    elif sid == "outro":
        title(d, 190, [[("QB OF THE", "ink")], [("FUTURE?", ("box", RED))]], 120, a, dy)
        polaroid(img, v, "stroud_a", W // 2, 800, 400, 400, -3, prog, back((lt - 0.1) / 0.35)); d = ImageDraw.Draw(img)
        text(d, (W // 2, 1080), "C.J. Stroud · photo from 2023 NFL Combine", M(24, 700), GREY, "mm")
        if lt > 0.6:
            pill(d, 250, 1150, "YES", 48, fg=WHITE, bgc=HOU, anchor="m")
            pill(d, W - 250, 1150, "NO", 48, fg=WHITE, bgc=RED, anchor="m")
        if lt > at("outro", "Comment") - 0.2:
            text(d, (W // 2, 1340), "Comment below · Follow @sportssauce", M(32, 800), GREY, "mm")

    draw_credits(ImageDraw.Draw(img), sid)
