"""Bengals 37, Ravens 30 (OT) — TNF Week 17, Thu Dec 31 2026, Cincinnati. News reaction.
Look: pale cool stone-white bg with faint drifting triple 'claw-slash' marks, Bengals orange/black lead + Ravens purple,
Poppins ExtraBold heads on black slabs with an orange under-bar, Anton numbers, overtime clock ring,
'30-30 with 3:00 left' tie card, 25,000-yard progress bar, AFC North crown card, black THE TAKE card with orange tab."""
import os, math, json as _json
import ss2
import ep_fake3 as fk
from PIL import ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
BG = (242, 241, 239); INK = (16, 16, 18); OR = (251, 79, 20); BLACK = (18, 18, 20); PUR = (36, 23, 115)
WHITE = (255, 255, 255); GREY = (100, 98, 96); SOFT = (255, 222, 204); LAV = (196, 188, 236); GOLD = (222, 170, 40)
ss2.set_theme(style="light", bg1=BG, bg2=BG, dots=(232, 230, 227), card=WHITE, acc=OR,
              neg=PUR, white=WHITE, grey=GREY, ink=INK, logo=OR, bar=OR, handle=OR,
              src=(120, 116, 112), credit_size=17, font_head=f"{HERE}/fonts/Poppins-ExtraBold.ttf",
              font_body=f"{HERE}/fonts/Montserrat.ttf", jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.22)
from ss2 import *
from cutouts import load_cut, nice_sticker as _ns
def nice_sticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return _ns(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); _ns(c, layer, x, y, shadow); img.paste(c, (0, 0), c)

NAME = "cinbal"
DATE = ""
JERSEY = ""
SPEED = 1.3
SOURCE = "Sources: ESPN · Bengals.com · Field Level Media · CBS Sports · Sky Sports · theScore"
fk.FOCUS.update({"burrow_a": (0.5, 0.22), "burrow_c": (0.5, 0.25), "chase_a": (0.5, 0.25)})
polaroid, stamp = fk.polaroid, fk.stamp
GAP = {"hook": 0.3, "score": 0.25, "burrow": 0.25, "chase": 0.25, "ot": 0.3, "mile": 0.3, "henry": 0.25, "champs": 0.3, "take": 0.35}
_af = {}
def N(size):
    if size not in _af: _af[size] = ImageFont.truetype(f"{HERE}/fonts/Anton.ttf", size)
    return _af[size]

SCENES = [
    ("hook",
     "Down seven late in the fourth, the Bengals stole the AFC North.",
     "Down 7 late in the fourth, the Bengals stole the AFC North."),
    ("score",
     "Final, in overtime: Bengals thirty-seven, Ravens thirty.",
     "Final, in overtime: Bengals 37, Ravens 30."),
    ("burrow",
     "Joe Burrow went thirty-six of fifty-nine for four hundred ten yards and four touchdowns.",
     "Joe Burrow went 36 of 59 for 410 yards and 4 touchdowns."),
    ("chase",
     "Ja'Marr Chase: twelve catches, one hundred eighty-five yards, three touchdowns. His third tied it at thirty with three minutes left.",
     "Ja'Marr Chase: 12 catches, 185 yards, 3 touchdowns. His third tied it at 30 with 3 minutes left."),
    ("ot",
     "Baltimore fumbled a snap with fifty-three seconds left. In overtime, Burrow hit Andrei Iosivas from eight yards out.",
     "Baltimore fumbled a snap with 53 seconds left. In overtime, Burrow hit Andrei Iosivas from 8 yards out."),
    ("mile",
     "Burrow also passed twenty-five thousand career yards in his ninety-third game. Only three quarterbacks got there faster.",
     "Burrow also passed 25,000 career yards in his 93rd game. Only 3 quarterbacks got there faster."),
    ("henry",
     "Derrick Henry had one hundred nine yards and two scores, but Baltimore falls to five, ten and one, out of the race.",
     "Derrick Henry had 109 yards and 2 scores, but Baltimore falls to 5-10-1, out of the race."),
    ("champs",
     "Cincinnati is eleven and five, AFC North champion, and back in the playoffs for the first time since twenty twenty-two.",
     "Cincinnati is 11-5, AFC North champion, and back in the playoffs for the first time since 2022."),
    ("take",
     "The take: giving up thirty is a worry. But with Burrow and Chase playing like this, nobody wants the Bengals in January.",
     "The take: giving up 30 is a worry. But with Burrow and Chase playing like this, nobody wants the Bengals in January."),
    ("outro",
     "Are the Bengals a real Super Bowl threat? Comment, and follow Sports Sauce.",
     "Are the Bengals a real Super Bowl threat? Comment, and follow Sports Sauce."),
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


CUES = [("hook", "boom", 0.1), ("hook", "boom", at("hook", "stole")), ("hook", "tick", at("hook", "North.")),
        ("score", "whoosh", 0.0), ("score", "boom", at("score", "37,")), ("score", "tick", at("score", "30.")),
        ("burrow", "whoosh", 0.0), ("burrow", "tick", at("burrow", "36")), ("burrow", "boom", at("burrow", "410")),
        ("burrow", "boom", at("burrow", "4")),
        ("chase", "whoosh", 0.0), ("chase", "tick", at("chase", "12")), ("chase", "boom", at("chase", "185")),
        ("chase", "boom", at("chase", "3")), ("chase", "riser", at("chase", "tied") - 0.4), ("chase", "boom", at("chase", "tied")),
        ("ot", "whoosh", 0.0), ("ot", "tick", at("ot", "53")), ("ot", "riser", at("ot", "overtime,") - 0.3),
        ("ot", "boom", at("ot", "Iosivas")), ("ot", "boom", at("ot", "out.")),
        ("mile", "whoosh", 0.0), ("mile", "riser", at("mile", "25,000") - 0.4), ("mile", "boom", at("mile", "25,000")),
        ("mile", "tick", at("mile", "93rd")), ("mile", "boom", at("mile", "Only")),
        ("henry", "whoosh", 0.0), ("henry", "tick", at("henry", "109")), ("henry", "boom", at("henry", "5-10-1,")),
        ("champs", "whoosh", 0.0), ("champs", "boom", at("champs", "11-5,")), ("champs", "boom", at("champs", "champion,")),
        ("champs", "tick", at("champs", "2022.")),
        ("take", "boom", 0.15), ("take", "tick", at("take", "worry.")), ("take", "boom", at("take", "nobody")),
        ("outro", "tick", at("outro", "threat?"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {s: [] for s, _, _ in SCENES}
SCENE_PHOTOS.update({"hook": ["burrow_a"], "burrow": ["burrow_c"], "chase": ["chase_a"], "mile": ["burrow_a"],
                     "take": ["burrow_c", "chase_a"], "outro": ["chase_a"]})


def credit_line(sid): return ""


def draw_credits(d, sid):
    names = []
    for s in SCENE_PHOTOS.get(sid, []):
        c = PHOTO_CREDITS.get(s)
        if c and c not in names: names.append(c)
    if not names: return
    text(d, (W // 2, H - 100), "Photo: " + " · ".join(names) + ", via Wikimedia Commons", M(17, 600), ss2.TH["src"], "mm")


def cut(slot, height):
    return load_cut(f"{HERE}/photos_{NAME}/_{slot}_cut.png", height)


def claws(d, lt):
    """Faint triple claw-slash marks drifting slowly upward."""
    off = int(lt * 22)
    for k, (bx, by) in enumerate(((140, 300), (820, 620), (300, 1050), (900, 1300), (520, 1650), (60, 1900))):
        y0 = (by - off) % (H + 400) - 200
        for j in range(3):
            x = bx + j * 46
            d.polygon([(x, y0), (x + 14, y0 - 6), (x + 64, y0 + 230), (x + 52, y0 + 238)], fill=(233, 229, 225))


def title(d, y, lines, size, a=1.0, dy=0, x0=80):
    f = A(size)
    for line in lines:
        x = x0
        for s, kind in line:
            w = tw(d, s, f)
            if isinstance(kind, tuple) and kind[0] == "box":
                yy0 = y + dy + int(size * 0.18); yy1 = y + dy + int(size * 1.22)
                d.rectangle((x - 18, yy0, x + w + 18, yy1), fill=kind[1])
                d.rectangle((x - 18, yy1 - 14, x + w + 18, yy1), fill=kind[2] if len(kind) > 2 else OR)
                text(d, (x, y + dy), s, f, WHITE); x += w + 40
            else:
                text(d, (x, y + dy), s, f, INK if kind == "ink" else kind); x += w + 22
        y += int(size * 1.22)
    return y


def card(d, box, r=22, fill=WHITE, edge=None):
    if box[2] - box[0] < 2 * r + 2 or box[3] - box[1] < 2 * r + 2: return
    d.rounded_rectangle((box[0] + 8, box[1] + 10, box[2] + 8, box[3] + 10), r, fill=(218, 214, 210))
    d.rounded_rectangle(box, r, fill=fill)
    if edge: d.rounded_rectangle((box[0], box[1], box[2], box[1] + 16), 8, fill=edge)


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)
    claws(d, lt)

    if sid == "hook":
        title(d, 190, [[("DOWN 7", "ink")], [("LATE.", "ink")]], 120, a, dy)
        title(d, 490, [[("THEN THEY", "ink")]], 96, a, dy)
        title(d, 620, [[("STOLE IT.", ("box", BLACK))]], 120, a, dy)
        m = cut("burrow_a", 900)
        nice_sticker(img, m, W - m.width + 80 + slide(lt, 0.05, 500), H - m.height - 160, OR); d = ImageDraw.Draw(img)
        S = at("hook", "North.") - 0.3
        if lt > S:
            pill(d, 70, 900, "AFC NORTH", 52, fg=WHITE, bgc=OR)
            pill(d, 70, 990, "Joe Burrow · Bengals", 34, fg=WHITE, bgc=BLACK)

    elif sid == "score":
        title(d, 190, [[("FINAL /", "ink"), ("OT", ("box", OR, BLACK))]], 120, a, dy)
        y = 470 + slide(lt, 0.05, 500)
        card(d, (60, y, W - 60, y + 560), fill=WHITE)
        d.rectangle((60, y + 40, 80, y + 520), fill=OR); d.rectangle((W - 80, y + 40, W - 60, y + 520), fill=PUR)
        text(d, (300, y + 90), "BENGALS", N(70), OR, "mm"); text(d, (W - 300, y + 90), "RAVENS", N(70), PUR, "mm")
        punch(d, (300, y + 310), "37", 300, lt, at("score", "37,") - 0.15, BLACK)
        punch(d, (W - 300, y + 310), "30", 300, lt, at("score", "30.") - 0.15, PUR)
        text(d, (W // 2, y + 300), "–", N(140), GREY, "mm")
        text(d, (W // 2, y + 495), "THURSDAY NIGHT · CINCINNATI", M(28, 900), GREY, "mm")
        # overtime clock ring
        cx, cy, R = W // 2, 1230, 120
        d.ellipse((cx - R, cy - R, cx + R, cy + R), outline=(222, 218, 214), width=26)
        k = ease(min(1.0, lt / max(dur, 0.5)))
        d.arc((cx - R, cy - R, cx + R, cy + R), -90, -90 + 360 * k, fill=OR, width=26)
        text(d, (cx, cy), "OT", N(90), BLACK, "mm")

    elif sid == "burrow":
        title(d, 190, [[("BURROW", ("box", BLACK))], [("DEALT.", "ink")]], 116, a, dy)
        m = cut("burrow_c", 1060)
        nice_sticker(img, m, W - m.width - 30 + slide(lt, 0.05, 500), 470, OR); d = ImageDraw.Draw(img)
        rows = (("COMP / ATT", "36/59", "36"), ("PASS YARDS", "410", "410"), ("TOUCHDOWNS", "4", "4"))
        for i, (lab, val, w0) in enumerate(rows):
            st = at("burrow", w0) - 0.3
            if lt > st:
                y = 480 + i * 300
                x = 60 - slide(lt, st, 600)
                card(d, (x, y, x + 520, y + 260), fill=WHITE if i != 1 else BLACK)
                d.rectangle((x, y + 30, x + 14, y + 230), fill=OR)
                text(d, (x + 50, y + 55), lab, M(28, 900), GREY if i != 1 else SOFT, "lm")
                punch(d, (x + 50, y + 165), val, 130, lt, st, BLACK if i != 1 else OR, "lm")

    elif sid == "chase":
        title(d, 190, [[("CHASE x3", ("box", OR, BLACK))]], 116, a, dy)
        m = cut("chase_a", 900)
        nice_sticker(img, m, -140 - slide(lt, 0.05, 500), H - m.height - 160, BLACK); d = ImageDraw.Draw(img)
        for i, (lab, val, w0) in enumerate((("CATCHES", "12", "12"), ("YARDS", "185", "185"), ("TDs", "3", "3"))):
            st = at("chase", w0) - 0.3
            if lt > st:
                y = 420 + i * 230
                x = W - 470 + slide(lt, st, 500); xr = x + 410
                card(d, (x, y, xr, y + 200), fill=WHITE, edge=OR)
                text(d, (x + 40, y + 110), lab, M(28, 900), GREY, "lm")
                punch(d, (xr - 40, y + 110), val, 110, lt, st, OR if i == 2 else BLACK, "rm")
        T = at("chase", "tied") - 0.3
        if lt > T:
            x = W - 700 + slide(lt, T, 600)
            xr = x + 640
            card(d, (x, 1130, xr, 1400), fill=BLACK)
            text(d, (x + 40, 1180), "TD #3 TIED IT", M(28, 900), SOFT, "lm")
            punch(d, (x + 40, 1290), "30-30", 110, lt, T, OR, "lm")
            text(d, (xr - 40, 1260), "3 MIN", M(34, 900), WHITE, "rm"); text(d, (xr - 40, 1310), "LEFT", M(34, 900), WHITE, "rm")

    elif sid == "ot":
        title(d, 190, [[("THE FINISH", "ink")]], 116, a, dy)
        F = at("ot", "53") - 0.3
        if lt > F:
            y = 380 + slide(lt, F, 500)
            card(d, (60, y, W - 60, y + 280), fill=WHITE, edge=PUR)
            text(d, (110, y + 80), "RAVENS · END OF REGULATION", M(28, 900), GREY, "lm")
            text(d, (110, y + 185), "FUMBLED SNAP", N(84), PUR, "lm")
            punch(d, (W - 110, y + 180), "0:53", 100, lt, F, BLACK, "rm")
        O = at("ot", "overtime,") - 0.3
        if lt > O:
            y = 720 + slide(lt, O, 500)
            card(d, (60, y, W - 60, y + 330), fill=BLACK)
            text(d, (110, y + 70), "OT · FIRST DRIVE", M(30, 900), SOFT, "lm")
            text(d, (110, y + 190), "BURROW → IOSIVAS", N(84), WHITE, "lm")
            text(d, (110, y + 280), "8-YARD TOUCHDOWN", M(32, 900), OR, "lm")
        S = at("ot", "out.") + 0.1
        if lt > S:
            stamp(img, "BALLGAME", W // 2, 1250, lt, S, OR, 96, -6, fill=WHITE); d = ImageDraw.Draw(img)

    elif sid == "mile":
        title(d, 190, [[("25,000", ("box", BLACK))], [("CAREER YARDS", "ink")]], 110, a, dy)
        m = cut("burrow_a", 760)
        nice_sticker(img, m, W - m.width + 90 + slide(lt, 0.05, 500), H - m.height - 160, OR); d = ImageDraw.Draw(img)
        S = at("mile", "25,000") - 0.5
        x0, x1, y = 80, W - 80, 560
        d.rounded_rectangle((x0, y, x1, y + 70), 35, fill=(224, 220, 216))
        if lt > S:
            k = ease((lt - S) / 1.0)
            d.rounded_rectangle((x0, y, x0 + max(70, int((x1 - x0) * k)), y + 70), 35, fill=OR)
            text(d, (x0 + 30, y + 35), f"{int(25000 * k):,}", N(44), WHITE, "lm")
        G = at("mile", "93rd") - 0.3
        if lt > G:
            x = 60 - slide(lt, G, 600)
            card(d, (x, 700, x + 560, 960), fill=WHITE, edge=OR)
            text(d, (x + 40, 770), "REACHED IT IN GAME", M(28, 900), GREY, "lm")
            punch(d, (x + 40, 880), "93", 130, lt, G, BLACK, "lm")
        O = at("mile", "Only") - 0.3
        if lt > O:
            x = 60 - slide(lt, O, 600)
            card(d, (x, 1010, x + 560, 1270), fill=BLACK)
            text(d, (x + 40, 1080), "FASTEST TO 25,000", M(28, 900), SOFT, "lm")
            punch(d, (x + 40, 1190), "4TH EVER", 100, lt, O, OR, "lm")

    elif sid == "henry":
        title(d, 190, [[("HENRY WAS", "ink")], [("NOT ENOUGH", ("box", PUR, BLACK))]], 104, a, dy)
        for i, (lab, val, w0) in enumerate((("RUSH YARDS", "109", "109"), ("RUSH TDs", "2", "2"))):
            st = at("henry", w0) - 0.3
            if lt > st:
                x = 60 + i * 500
                card(d, (x, 480, x + 460, 740), fill=WHITE, edge=PUR)
                text(d, (x + 230, 550), lab, M(28, 900), GREY, "mm")
                punch(d, (x + 230, 660), val, 130, lt, st, PUR)
        R = at("henry", "5-10-1,") - 0.3
        if lt > R:
            y = 800 + slide(lt, R, 600)
            card(d, (60, y, W - 60, y + 330), fill=PUR)
            text(d, (110, y + 70), "RAVENS", M(32, 900), LAV, "lm")
            punch(d, (110, y + 190), "5-10-1", 130, lt, R, WHITE, "lm")
        E = at("henry", "out") - 0.1
        if lt > E:
            stamp(img, "ELIMINATED", W // 2, 1290, lt, E, PUR, 84, -5, fill=WHITE); d = ImageDraw.Draw(img)

    elif sid == "champs":
        title(d, 190, [[("AFC NORTH", "ink")], [("CHAMPS", ("box", OR, BLACK))]], 116, a, dy)
        R = at("champs", "11-5,") - 0.3
        if lt > R:
            y = 490 + slide(lt, R, 500)
            card(d, (60, y, W - 60, y + 420), fill=BLACK)
            # crown
            cx = W // 2; cyy = y + 90
            d.polygon([(cx - 90, cyy + 50), (cx - 90, cyy - 30), (cx - 45, cyy + 10), (cx, cyy - 50),
                       (cx + 45, cyy + 10), (cx + 90, cyy - 30), (cx + 90, cyy + 50)], fill=GOLD)
            punch(d, (W // 2, y + 250), "11-5", 170, lt, R, OR)
            text(d, (W // 2, y + 370), "CINCINNATI BENGALS", M(30, 900), SOFT, "mm")
        P = at("champs", "playoffs") - 0.3
        if lt > P:
            x = 60 - slide(lt, P, 600)
            card(d, (x, 990, x + W - 120, 1250), fill=WHITE, edge=OR)
            text(d, (x + 50, 1060), "FIRST PLAYOFF TRIP SINCE", M(30, 900), GREY, "lm")
            punch(d, (x + 50, 1170), "2022", 120, lt, P + 0.3, BLACK, "lm")

    elif sid == "take":
        y = 180 + dy
        card(d, (60, y, W - 60, y + 800), fill=BLACK)
        d.rounded_rectangle((60, y, 440, y + 120), 22, fill=OR)
        text(d, (250, y + 60), "THE TAKE", N(70), WHITE, "mm")
        lines = [("GIVING UP 30:", SOFT, at("take", "giving")),
                 ("A REAL WORRY.", SOFT, at("take", "worry.")),
                 ("BUT BURROW + CHASE", WHITE, at("take", "Burrow")),
                 ("LIKE THIS? NOBODY", WHITE, at("take", "nobody")),
                 ("WANTS CINCY IN JAN.", OR, at("take", "January."))]
        for i, (ln, col, st) in enumerate(lines):
            if lt > st - 0.25:
                text(d, (110, y + 230 + i * 110), ln, N(74), col, "lm")
        Q = at("take", "Burrow") - 0.2
        if lt > Q:
            polaroid(img, v, "burrow_c", 300, 1200, 300, 300, -5, prog, back((lt - Q) / 0.35))
            polaroid(img, v, "chase_a", W - 300, 1200, 300, 300, 5, prog, back((lt - Q - 0.2) / 0.35)); d = ImageDraw.Draw(img)

    elif sid == "outro":
        title(d, 190, [[("SUPER BOWL", "ink")], [("THREAT?", ("box", BLACK))]], 116, a, dy)
        if lt > 0.3:
            polaroid(img, v, "chase_a", W // 2, 860, 420, 440, -3, prog, back((lt - 0.3) / 0.35)); d = ImageDraw.Draw(img)
        if lt > 0.7:
            pill(d, 250, 1200, "YES", 64, fg=WHITE, bgc=OR, anchor="m")
            pill(d, W - 250, 1200, "NO", 64, fg=WHITE, bgc=PUR, anchor="m")
        if lt > at("outro", "Comment") - 0.2:
            text(d, (W // 2, 1330), "Comment below · Follow @sportssauce", M(32, 800), GREY, "mm")

    draw_credits(ImageDraw.Draw(img), sid)
