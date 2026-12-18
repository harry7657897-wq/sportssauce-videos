"""Luka Doncic 31-point first quarter, Lakers record (Wed Dec 16 2026, LAL 121-118 at MIN) — news reaction.
Look: pale lavender court-line background, Lakers purple ink + gold, Barlow Condensed heads, quarter-strip scoreboard,
shot dot grids, record ladder, Klay polaroid, gold THE TAKE slab. AI voice."""
import os, json as _json
import ss2
import ep_fake3 as fk
HERE = os.path.dirname(os.path.abspath(__file__))
BG = (244, 240, 251); INK = (36, 18, 66); PURPLE = (85, 37, 130); GOLD = (253, 185, 39); WHITE = (255, 255, 255)
GREY = (118, 106, 140); LINE = (226, 218, 242); WOLF = (35, 97, 146); DIM = (214, 206, 230); RED = (214, 64, 72)
ss2.set_theme(style="light", bg1=BG, bg2=BG, dots=LINE, card=WHITE, acc=PURPLE,
              neg=RED, white=WHITE, grey=GREY, ink=INK, logo=PURPLE, bar=GOLD, handle=PURPLE,
              src=(128, 116, 146), credit_size=17, font_head=f"{HERE}/fonts/BarlowCondensed-Bold.ttf",
              font_body=f"{HERE}/fonts/Montserrat.ttf", jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.24)
from ss2 import *
from cutouts import load_cut, nice_sticker as _ns


def nice_sticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return _ns(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); _ns(c, layer, x, y, shadow); img.paste(c, (0, 0), c)


NAME = "luka31"
DATE = ""
JERSEY = ""
SPEED = 1.24
SOURCE = "Sources: ESPN · Yahoo Sports · ABC7/AP · CBS Sports · StatMuse"
fk.FOCUS.update({"l_lak": (0.5, 0.25), "k_gsw": (0.5, 0.25)})
polaroid, stamp, count = fk.polaroid, fk.stamp, fk.count

SCENES = [
    ("hook",
     "Luka Doncic just outscored an entire NBA team. By himself. In one quarter.",
     "Luka Dončić just outscored an entire NBA team. By himself. In one quarter."),
    ("q1",
     "Wednesday in Minnesota, Luka scored thirty-one points in the first quarter. The Timberwolves scored thirty.",
     "Wednesday in Minnesota, Luka scored 31 points in the first quarter. The Timberwolves scored 30."),
    ("record",
     "The most by a Laker in any quarter, ever. Kobe Bryant's old record was thirty, and he did it twice.",
     "The most by a Laker in any quarter, ever. Kobe Bryant's old record was 30, and he did it twice."),
    ("shots",
     "He made eleven of fifteen shots, including seven of ten from three.",
     "He made 11 of 15 shots, including 7 of 10 from three."),
    ("lead",
     "His step-back three with four point seven seconds left made it forty-nine to thirty.",
     "His step-back three with 4.7 seconds left made it 49 to 30."),
    ("twist",
     "Then the strange part. He missed all five shots in the second quarter, and still had thirty-four at halftime.",
     "Then the strange part. He missed all five shots in the second quarter, and still had 34 at halftime."),
    ("final",
     "Luka finished with forty-two, Austin Reaves added thirty-five, and the Lakers won, one twenty-one to one eighteen.",
     "Luka finished with 42, Austin Reaves added 35, and the Lakers won, 121 to 118."),
    ("nba",
     "The N B A record is still Klay Thompson's thirty-seven, from twenty fifteen.",
     "The NBA record is still Klay Thompson's 37, from 2015."),
    ("take",
     "The take: that record is in danger. Luka leads the league in scoring, and this was his fourth twenty-point quarter this season, the most in the N B A.",
     "The take: that record is in danger. Luka leads the league in scoring, and this was his fourth 20-point quarter this season, the most in the NBA."),
    ("outro",
     "Will Luka ever score thirty-seven in a quarter? Comment below, and follow Sports Sauce.",
     "Will Luka ever score 37 in a quarter? Comment below, and follow Sports Sauce."),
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


CUES = [("hook", "tick", at("hook", "entire")), ("hook", "boom", at("hook", "By")), ("hook", "tick", at("hook", "one")),
        ("q1", "whoosh", 0.0), ("q1", "boom", at("q1", "31")), ("q1", "tick", at("q1", "30")),
        ("record", "whoosh", 0.0), ("record", "boom", at("record", "ever.")), ("record", "tick", at("record", "Kobe")),
        ("shots", "whoosh", 0.0), ("shots", "tick", at("shots", "11")), ("shots", "tick", at("shots", "7")),
        ("lead", "riser", 0.0), ("lead", "boom", at("lead", "49")),
        ("twist", "whoosh", 0.0), ("twist", "tick", at("twist", "five")), ("twist", "boom", at("twist", "34")),
        ("final", "whoosh", 0.0), ("final", "tick", at("final", "42")), ("final", "tick", at("final", "35")), ("final", "boom", at("final", "121")),
        ("nba", "whoosh", 0.0), ("nba", "boom", at("nba", "37")),
        ("take", "boom", 0.15), ("take", "tick", at("take", "fourth")), ("take", "boom", at("take", "most")),
        ("outro", "tick", at("outro", "37"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["l_b"], "q1": [], "record": ["l_lak"], "shots": ["l_lak"], "lead": [], "twist": [],
                "final": ["reaves_a"], "nba": ["k_gsw"], "take": ["l_b"], "outro": ["l_lak"]}


def draw_credits(d, sid):
    names = []
    for s in SCENE_PHOTOS.get(sid, []):
        c = PHOTO_CREDITS.get(s)
        if c and c not in names: names.append(c)
    if not names: return
    text(d, (W // 2, H - 100), "Photos: " + " · ".join(names) + ", via Wikimedia Commons", M(17, 600), ss2.TH["src"], "mm")


def cut(slot, height, n=""):
    return load_cut(f"{HERE}/photos_{NAME}/_{slot}_cut{n}.png", height)


def court(d):
    # faint half-court lines behind content (key + arc), unique to this video
    d.rectangle((340, 1180, 740, 1480), outline=LINE, width=6)
    d.arc((340, 1030, 740, 1330), 180, 360, fill=LINE, width=6)
    d.arc((90, 760, 990, 1660), 180, 360, fill=LINE, width=6)


def title(d, y, lines, size, a=1.0, dy=0, x0=80):
    f = A(size)
    for line in lines:
        x = x0
        for s, kind in line:
            w = tw(d, s, f)
            if isinstance(kind, tuple) and kind[0] == "box":
                d.rectangle((x - 10, y + dy + int(size * 0.12), x + w + 14, y + dy + int(size * 1.08)), fill=kind[1])
                text(d, (x + 2, y + dy), s, f, kind[2] if len(kind) > 2 else WHITE); x += w + 30
            else:
                text(d, (x, y + dy), s, f, INK if kind == "ink" else kind); x += w
        y += int(size * 1.05)
    return y


def card(d, box, r=22, fill=WHITE, outline=INK, width=5):
    d.rounded_rectangle((box[0] + 9, box[1] + 11, box[2] + 9, box[3] + 11), r, fill=DIM)
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def qstrip(d, y, lt, vals, hi, start, labels=("Q1", "Q2", "Q3", "Q4")):
    """Quarter-by-quarter strip of boxes."""
    bw = 220; gap = 20; x0 = (W - (4 * bw + 3 * gap)) // 2
    for i, lab in enumerate(labels):
        st = start + i * 0.18
        if lt < st: continue
        x = x0 + i * (bw + gap); yy = y + slide(lt, st, 160)
        col = vals[i][1]
        d.rounded_rectangle((x, yy, x + bw, yy + 240), 20, fill=col if i in hi else WHITE, outline=INK, width=4)
        text(d, (x + bw // 2, yy + 45), lab, M(30, 900), WHITE if i in hi else GREY, "mm")
        text(d, (x + bw // 2, yy + 150), vals[i][0], A(110), WHITE if i in hi else INK, "mm")


def dots(d, x0, y0, n, made, lt, start, col, r=34, per=5, gap=22):
    for i in range(n):
        st = start + i * 0.06
        if lt < st: continue
        cx = x0 + (i % per) * (2 * r + gap) + r; cy = y0 + (i // per) * (2 * r + gap) + r
        k = back((lt - st) / 0.2); rr = int(r * (0.4 + 0.6 * k))
        if i < made:
            d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=col, outline=INK, width=3)
        else:
            d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=WHITE, outline=DIM, width=6)
            d.line((cx - rr * 0.45, cy - rr * 0.45, cx + rr * 0.45, cy + rr * 0.45), fill=DIM, width=6)
            d.line((cx - rr * 0.45, cy + rr * 0.45, cx + rr * 0.45, cy - rr * 0.45), fill=DIM, width=6)


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)
    court(d)

    if sid == "hook":
        title(d, 210, [[("ONE PLAYER.", "ink")], [("ONE QUARTER.", ("box", PURPLE))]], 132, a, dy)
        m = cut("l_b", 1140)
        nice_sticker(img, m, W - m.width - 10 + slide(lt, 0.05, 600), 1520 - m.height, GOLD); d = ImageDraw.Draw(img)
        S = at("hook", "By") - 0.3
        if lt > S:
            xx = 70 - slide(lt, S, 500)
            card(d, (xx, 640, xx + 470, 1000), fill=INK, outline=INK)
            text(d, (xx + 235, 690), "LUKA", M(34, 900), GOLD, "mm")
            punch(d, (xx + 235, 850), "31", 230, lt, S, WHITE)
            T = S + 0.4
            if lt > T:
                xx2 = 70 - slide(lt, T, 500)
                card(d, (xx2, 1060, xx2 + 470, 1380), fill=WHITE, outline=WOLF)
                text(d, (xx2 + 235, 1105), "WHOLE WOLVES TEAM", M(28, 900), WOLF, "mm")
                punch(d, (xx2 + 235, 1250), "30", 200, lt, T, WOLF)

    elif sid == "q1":
        title(d, 210, [[("1ST QUARTER", "ink")], [("SCOREBOARD", ("box", GOLD, INK))]], 120, a, dy)
        y = 560 + slide(lt, 0.05, -200)
        card(d, (60, y, W - 60, y + 520), fill=WHITE, outline=INK, width=6)
        text(d, (W // 2, y + 55), "END OF 1ST · IN MINNESOTA", M(28, 800), GREY, "mm")
        S = at("q1", "31") - 0.3; T = at("q1", "Timberwolves") - 0.1
        rows = [("LUKA DONČIĆ", 31, PURPLE, S), ("TIMBERWOLVES", 30, WOLF, T)]
        for i, (lab, val, col, st) in enumerate(rows):
            yy = y + 130 + i * 190
            text(d, (100, yy + 20), lab, M(34, 900), INK, "lm")
            if lt > st:
                k = ease((lt - st) / 0.4); bwid = int(560 * val / 31 * k)
                d.rounded_rectangle((100, yy + 60, 100 + max(20, bwid), yy + 140), 16, fill=col)
                punch(d, (W - 140, yy + 95), str(count(lt, st, 0.4, val)), 120, lt, st, col)
        if lt > T + 0.7:
            stamp(img, "1 PLAYER > 1 TEAM", W // 2, 1250, lt, T + 0.7, PURPLE, 70, -4, fill=WHITE)

    elif sid == "record":
        title(d, 210, [[("LAKERS RECORD", "ink")], [("ANY QUARTER", ("box", PURPLE))]], 120, a, dy)
        polaroid(img, v, "l_lak", 800, 1000, 340, 420, 6, prog, back((lt - 0.1) / 0.35)); d = ImageDraw.Draw(img)
        S = at("record", "ever.") - 0.4
        bars = [("LUKA · 2026", 31, PURPLE, S), ("KOBE", 30, (150, 130, 180), at("record", "Kobe") - 0.2),
                ("KOBE", 30, (150, 130, 180), at("record", "twice") - 0.3)]
        for i, (lab, val, col, st) in enumerate(bars):
            if lt < st: continue
            yy = 600 + i * 210; k = ease((lt - st) / 0.5)
            text(d, (80, yy), lab, M(32, 900), INK, "lm")
            d.rounded_rectangle((80, yy + 35, 80 + int(470 * val / 31 * k), yy + 135), 16, fill=col)
            text(d, (80 + int(470 * val / 31 * k) - 20, yy + 85), str(val), A(80), WHITE, "rm")
        if lt > S + 0.3:
            stamp(img, "NEW RECORD", 330, 1320, lt, S + 0.3, PURPLE, 72, -6, fill=GOLD)

    elif sid == "shots":
        title(d, 210, [[("11 OF 15.", "ink")], [("7 OF 10 FROM 3.", ("box", PURPLE))]], 120, a, dy)
        m = cut("l_lak", 700)
        nice_sticker(img, m, W - m.width + 230 + slide(lt, 0.05, 500), 1500 - m.height, GOLD); d = ImageDraw.Draw(img)
        S = at("shots", "11") - 0.3
        if lt > S:
            text(d, (80, 560), "FIELD GOALS · 1ST QTR", M(30, 900), GREY, "lm")
            dots(d, 80, 600, 15, 11, lt, S, PURPLE)
        T = at("shots", "7") - 0.3
        if lt > T:
            text(d, (80, 1000), "THREES · 1ST QTR", M(30, 900), GREY, "lm")
            dots(d, 80, 1040, 10, 7, lt, T, GOLD)

    elif sid == "lead":
        title(d, 210, [[("AND THE", "ink")], [("DAGGER.", ("box", GOLD, INK))]], 132, a, dy)
        y = 560 + slide(lt, 0.05, -200)
        card(d, (60, y, W - 60, y + 300), fill=INK, outline=INK)
        text(d, (W // 2, y + 70), "STEP-BACK 3 WITH", M(34, 900), (205, 195, 225), "mm")
        punch(d, (W // 2, y + 190), "0:04.7", 150, lt, 0.4, GOLD)
        S = at("lead", "49") - 0.3
        if lt > S:
            y2 = 960 + slide(lt, S, 300)
            card(d, (60, y2, W - 60, y2 + 380), fill=WHITE, outline=PURPLE, width=8)
            text(d, (W // 2, y2 + 55), "AFTER 1 QUARTER", M(32, 900), GREY, "mm")
            text(d, (270, y2 + 120), "LAKERS", M(36, 900), PURPLE, "mm"); text(d, (W - 270, y2 + 120), "WOLVES", M(36, 900), WOLF, "mm")
            punch(d, (270, y2 + 250), "49", 190, lt, S, PURPLE)
            text(d, (W // 2, y2 + 250), "–", A(130), GREY, "mm")
            punch(d, (W - 270, y2 + 250), "30", 190, lt, S + 0.12, WOLF)

    elif sid == "twist":
        title(d, 210, [[("THEN THE", "ink")], [("STRANGE PART.", ("box", RED))]], 120, a, dy)
        S = at("twist", "five") - 0.3
        if lt > S:
            text(d, (80, 560), "2ND QUARTER FIELD GOALS", M(30, 900), GREY, "lm")
            dots(d, 80, 600, 5, 0, lt, S, PURPLE, r=48, gap=28)
            stamp(img, "0 FOR 5", 830, 660, lt, S + 0.5, RED, 64, 6, fill=WHITE)
        T = at("twist", "34") - 0.35
        if lt > T:
            y = 880 + slide(lt, T, 300)
            card(d, (60, y, W - 60, y + 460), fill=WHITE, outline=INK, width=6)
            text(d, (W // 2, y + 60), "LUKA AT HALFTIME", M(34, 900), GREY, "mm")
            punch(d, (W // 2, y + 230), "34", 260, lt, T, PURPLE)
            text(d, (W // 2, y + 400), "31 IN THE 1ST + 3 FREE THROWS", M(30, 900), INK, "mm")

    elif sid == "final":
        title(d, 210, [[("LAKERS ", "ink"), ("HOLD ON.", ("box", PURPLE))]], 120, a, dy)
        m = cut("reaves_a", 960)
        nice_sticker(img, m, W - m.width + 200 + slide(lt, 0.05, 500), 1500 - m.height, GOLD); d = ImageDraw.Draw(img)
        rows = [("DONČIĆ PTS", "42", PURPLE, at("final", "42") - 0.3), ("REAVES PTS / REB", "35/10", INK, at("final", "35") - 0.3)]
        for i, (lab, val, col, st) in enumerate(rows):
            if lt < st: continue
            yy = 420 + i * 260; xx = 70 - slide(lt, st, 500)
            card(d, (xx, yy, xx + 470, yy + 220), outline=col)
            text(d, (xx + 30, yy + 45), lab, M(28, 900), GREY, "lm")
            punch(d, (xx + 30, yy + 145), val, 120, lt, st, col, anchor="lm")
        S = at("final", "121") - 0.3
        if lt > S:
            yy = 960 + slide(lt, S, 300)
            card(d, (70, yy, 560, yy + 300), fill=INK, outline=INK)
            text(d, (315, yy + 50), "FINAL", M(30, 900), GOLD, "mm")
            punch(d, (315, yy + 170), "121-118", 130, lt, S, WHITE)
            text(d, (315, yy + 260), "LAKERS 20-6", M(28, 900), (205, 195, 225), "mm")

    elif sid == "nba":
        title(d, 210, [[("THE NBA RECORD:", "ink")], [("STILL KLAY.", ("box", GOLD, INK))]], 120, a, dy)
        polaroid(img, v, "k_gsw", 760, 900, 400, 500, 5, prog, back((lt - 0.1) / 0.35)); d = ImageDraw.Draw(img)
        S = at("nba", "37") - 0.35
        if lt > S:
            xx = 70 - slide(lt, S, 500)
            card(d, (xx, 640, xx + 420, 1020), fill=INK, outline=INK)
            text(d, (xx + 210, 690), "PTS IN A QUARTER", M(26, 900), GOLD, "mm")
            punch(d, (xx + 210, 860), "37", 230, lt, S, WHITE)
            text(d, (xx + 210, 980), "KLAY · JAN 2015", M(26, 900), (205, 195, 225), "mm")
            if lt > S + 0.5:
                xx2 = 70 - slide(lt, S + 0.5, 500)
                card(d, (xx2, 1080, xx2 + 420, 1330), fill=WHITE, outline=PURPLE)
                text(d, (xx2 + 210, 1125), "LUKA WEDNESDAY", M(26, 900), PURPLE, "mm")
                text(d, (xx2 + 210, 1240), "31", A(150), PURPLE, "mm")

    elif sid == "take":
        m = cut("l_b", 760)
        nice_sticker(img, m, W - m.width - 20, 1500 - m.height, PURPLE); d = ImageDraw.Draw(img)
        y = 200 + dy
        d.rectangle((60, y, W - 60, y + 560), fill=GOLD)
        d.rectangle((60, y, 80, y + 560), fill=PURPLE)
        text(d, (120, y + 85), "THE TAKE:", A(110), PURPLE, "lm")
        for i, ln in enumerate(["KLAY'S 37 IS IN DANGER.", "IF ANYONE GETS THERE,", "IT'S LUKA."]):
            text(d, (120, y + 220 + i * 100), ln, A(80), INK, "lm")
        rows = [("NO. 1 IN THE NBA IN SCORING", at("take", "leads") - 0.2), ("4 QUARTERS OF 20+ THIS SEASON", at("take", "fourth") - 0.2),
                ("MOST IN THE NBA", at("take", "most") - 0.2)]
        for i, (s, t0) in enumerate(rows):
            if lt < t0: continue
            pill(d, 70 - slide(lt, t0, 300), 860 + i * 120, s, 36, fg=WHITE if i != 2 else INK, bgc=PURPLE if i != 2 else GOLD)

    elif sid == "outro":
        title(d, 210, [[("37 IN ONE", "ink")], [("QUARTER?", ("box", PURPLE))]], 132, a, dy)
        polaroid(img, v, "l_lak", W // 2, 850, 460, 520, -4, prog, back((lt - 0.1) / 0.35)); d = ImageDraw.Draw(img)
        if lt > 0.6:
            pill(d, 300, 1250, "HE'LL DO IT", 46, fg=INK, bgc=GOLD, anchor="m")
            pill(d, 780, 1250, "NO CHANCE", 46, fg=WHITE, bgc=PURPLE, anchor="m")
        if lt > at("outro", "Comment") - 0.2:
            text(d, (W // 2, 1380), "Comment below · Follow @sportssauce", M(32, 800), GREY, "mm")

    draw_credits(ImageDraw.Draw(img), sid)
