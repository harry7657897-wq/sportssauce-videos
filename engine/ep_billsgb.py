"""Bills 40, Packers 37 (SNF Wk 14) — news reaction: light ivory-snow bg, Bills RED lead accent + royal blue, Packers green/gold
for Green Bay numbers, Anton + Montserrat, margin step-chart comeback graphic, game-clock 0:21 card, 12-tile streak grid, THE TAKE card."""
import os, json as _json
import ss2
import ep_fake3 as fk
HERE = os.path.dirname(os.path.abspath(__file__))
BG = (250, 247, 238); INK = (16, 20, 34); RED = (198, 12, 48); BLUE = (0, 51, 141); WHITE = (255, 255, 255)
GREY = (108, 106, 100); GB = (24, 48, 40); GOLD = (255, 184, 28); GBG = (32, 92, 62); SOFT = (238, 230, 214)
ss2.set_theme(style="light", bg1=BG, bg2=BG, dots=(232, 224, 206), card=WHITE, acc=RED,
              neg=GBG, white=WHITE, grey=GREY, ink=INK, logo=RED, bar=RED, handle=RED,
              src=(120, 116, 108), credit_size=17, font_head=f"{HERE}/fonts/Anton.ttf", font_body=f"{HERE}/fonts/Montserrat.ttf", jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.22)
from ss2 import *
from cutouts import load_cut, nice_sticker as _ns
def nice_sticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return _ns(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); _ns(c, layer, x, y, shadow); img.paste(c, (0, 0), c)

NAME = "billsgb"
DATE = ""
JERSEY = ""
SPEED = 1.2
SOURCE = "Sources: ESPN · BuffaloBills.com · Packers.com · SI · WGR 550 · WSAW"
fk.FOCUS.update({"allen_a": (0.5, 0.3), "allen_b": (0.5, 0.25), "allen_c": (0.5, 0.2), "parsons_a": (0.5, 0.3)})
polaroid, stamp = fk.polaroid, fk.stamp
GAP = {"hook": 0.3, "score": 0.25, "run": 0.3, "allen": 0.3, "clock": 0.3, "cook": 0.3, "stand": 0.3, "take": 0.35}

SCENES = [
    ("hook",
     "Down seventeen at Lambeau. Josh Allen didn't care.",
     "Down 17 at Lambeau. Josh Allen didn't care."),
    ("score",
     "Sunday night, the Packers led thirty to thirteen in the third quarter. The Bills won, forty to thirty-seven.",
     "Sunday night, the Packers led 30 to 13 in the third quarter. The Bills won, 40 to 37."),
    ("run",
     "From thirty to thirteen, Buffalo outscored Green Bay twenty-seven to seven.",
     "From 30 to 13, Buffalo outscored Green Bay 27 to 7."),
    ("allen",
     "Allen went twenty-eight of thirty-four, for two hundred fifty-six yards and four touchdown passes. That's eighty-two percent.",
     "Allen went 28 of 34, for 256 yards and 4 touchdown passes. That's 82 percent."),
    ("clock",
     "On the final drive, Micah Parsons dropped him for a loss. Allen kept going, and sneaked in from the one with twenty-one seconds left.",
     "On the final drive, Micah Parsons dropped him for a loss. Allen kept going, and sneaked in from the 1 with 21 seconds left."),
    ("cook",
     "James Cook ran for a touchdown in a twelfth straight game, tying Tomlinson and Riggins for the single-season record.",
     "James Cook ran for a touchdown in a 12th straight game, tying Tomlinson and Riggins for the single-season record."),
    ("stand",
     "The Bills are eleven and two. The Packers fall to seven and six, outside the playoff spots.",
     "The Bills are 11-2. The Packers fall to 7-6, outside the playoff spots."),
    ("take",
     "The take: when Josh Allen is down seventeen, it's not over. Buffalo is the team to beat in the AFC.",
     "The take: when Josh Allen is down 17, it's not over. Buffalo is the team to beat in the AFC."),
    ("outro",
     "Can anyone stop the Bills in January? Comment below, and follow Sports Sauce.",
     "Can anyone stop the Bills in January? Comment below, and follow Sports Sauce."),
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


CUES = [("hook", "tick", at("hook", "17")), ("hook", "boom", at("hook", "Allen")),
        ("score", "whoosh", 0.0), ("score", "tick", at("score", "30")), ("score", "boom", at("score", "40")),
        ("run", "riser", 0.0), ("run", "boom", at("run", "27")),
        ("allen", "whoosh", 0.0), ("allen", "tick", at("allen", "28")), ("allen", "tick", at("allen", "256")), ("allen", "boom", at("allen", "4")), ("allen", "boom", at("allen", "82")),
        ("clock", "tick", at("clock", "Parsons")), ("clock", "riser", at("clock", "kept")), ("clock", "boom", at("clock", "sneaked")), ("clock", "boom", at("clock", "21")),
        ("cook", "whoosh", 0.0), ("cook", "boom", at("cook", "12")), ("cook", "tick", at("cook", "Tomlinson")),
        ("stand", "tick", at("stand", "11-2")), ("stand", "tick", at("stand", "7-6")),
        ("take", "boom", 0.15), ("take", "boom", at("take", "Buffalo")),
        ("outro", "tick", at("outro", "Comment"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["allen_b"], "score": [], "run": [], "allen": ["allen_a"], "clock": ["parsons_a"],
                "cook": [], "stand": [], "take": ["allen_c"], "outro": ["allen_b"]}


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


def title(d, y, lines, size, a=1.0, dy=0, x0=80):
    f = A(size)
    for line in lines:
        x = x0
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
    d.rounded_rectangle((box[0] + 10, box[1] + 12, box[2] + 10, box[3] + 12), r, fill=SOFT)
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def stripe(d, box):
    """Bills-style red/blue double stripe along the bottom of a card."""
    x0, y0, x1, y1 = box
    d.rectangle((x0 + 4, y1 - 46, x1 - 4, y1 - 30), fill=RED)
    d.rectangle((x0 + 4, y1 - 26, x1 - 4, y1 - 12), fill=BLUE)


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        title(d, 190, [[("DOWN", "ink")]], 150, a, dy)
        if lt > at("hook", "17") - 0.25:
            punch(d, (300, 560), "17", 300, lt, at("hook", "17") - 0.25, RED)
        title(d, 720, [[("AT LAMBEAU.", GBG)]], 110, a, dy)
        m = cut("allen_b", 1000)
        nice_sticker(img, m, W - m.width + 30 + slide(lt, 0.05, 500), H - m.height - 170, BLUE); d = ImageDraw.Draw(img)
        if lt > at("hook", "Allen") - 0.2:
            stamp(img, "DIDN'T CARE.", 330, 1020, lt, at("hook", "care") - 0.3, RED, 64, -6, fill=WHITE); d = ImageDraw.Draw(img)
            pill(d, 70, 1180, "Josh Allen · Bills", 38, fg=WHITE, bgc=BLUE)

    elif sid == "score":
        title(d, 200, [[("SUNDAY NIGHT ", "ink"), ("at Lambeau", ("box", GBG))]], 92, a, dy)
        S = at("score", "30") - 0.3
        if lt > S:
            y = 420 + slide(lt, S, -200)
            card(d, (60, y, W - 60, y + 300), fill=WHITE, outline=GBG)
            text(d, (W // 2, y + 45), "EARLY 3RD QUARTER", M(26, 800), GREY, "mm")
            text(d, (250, y + 105), "PACKERS", M(36, 900), GBG, "mm"); text(d, (W - 250, y + 105), "BILLS", M(36, 900), BLUE, "mm")
            text(d, (250, y + 205), "30", A(130), GBG, "mm"); text(d, (W - 250, y + 205), "13", A(130), (170, 166, 158), "mm")
            text(d, (W // 2, y + 205), "–", A(100), (170, 166, 158), "mm")
        F = at("score", "won") - 0.3
        if lt > F:
            y = 800 + slide(lt, F, 300)
            card(d, (60, y, W - 60, y + 380), fill=INK, outline=INK)
            stripe(d, (60, y, W - 60, y + 380))
            text(d, (W // 2, y + 50), "FINAL", M(28, 900), GOLD, "mm")
            text(d, (250, y + 110), "BILLS", M(40, 900), (130, 170, 255), "mm"); text(d, (W - 250, y + 110), "PACKERS", M(40, 900), (120, 200, 150), "mm")
            if lt > at("score", "40") - 0.2:
                punch(d, (250, y + 225), "40", 150, lt, at("score", "40") - 0.2, WHITE)
                punch(d, (W - 250, y + 225), "37", 150, lt, at("score", "40"), (170, 166, 158))
                text(d, (W // 2, y + 225), "–", A(110), (130, 130, 130), "mm")

    elif sid == "run":
        title(d, 200, [[("THE ", "ink"), ("COMEBACK", ("box", RED))]], 120, a, dy)
        # Bills margin after each score from 30-13 on
        pts = [("30-13", -17), ("30-20", -10), ("30-27", -3), ("37-27", -10), ("37-34", -3), ("40-37", 3)]
        x0, x1, ymid, scale = 120, W - 80, 900, 22
        d.line((x0 - 20, ymid, x1, ymid), fill=INK, width=4)
        text(d, (x0 - 30, ymid - 30), "TIED", M(22, 800), GREY, "lm")
        step = (x1 - x0) // len(pts)
        for i, (sc, mg) in enumerate(pts):
            st = 0.15 + i * (max(dur - 1.2, 1.5) / len(pts))
            if lt < st: continue
            k = min(1.0, back((lt - st) / 0.3))
            x = x0 + i * step + 10; w = step - 26
            h = int(abs(mg) * scale * k)
            col = RED if mg > 0 else (GBG if mg <= -10 else (120, 150, 130))
            if mg < 0: d.rounded_rectangle((x, ymid, x + w, ymid + h), 10, fill=col)
            else: d.rounded_rectangle((x, ymid - h, x + w, ymid), 10, fill=RED)
            lab = ("+" if mg > 0 else "") + str(mg)
            ly = ymid + h + 40 if mg < 0 else ymid - h - 40
            text(d, (x + w // 2, ly), lab, A(48), RED if mg > 0 else INK, "mm")
            text(d, (x + w // 2, 1470), sc, M(24, 800), GREY, "mm")
        text(d, (W // 2, 1420), "Bills' margin after each score (score: GB–BUF)", M(24, 700), GREY, "mm")
        R = at("run", "27") - 0.25
        if lt > R:
            card(d, (140, 520, W - 140, 760), fill=WHITE, outline=RED)
            text(d, (W // 2, 570), "AFTER 30-13", M(28, 900), GREY, "mm")
            punch(d, (W // 2, 680), "BUF 27 · GB 7", 100, lt, R, RED)

    elif sid == "allen":
        title(d, 200, [[("ALLEN ", "ink"), ("COOKED", ("box", BLUE))]], 120, a, dy)
        m = cut("allen_a", 900)
        nice_sticker(img, m, -60 - slide(lt, 0.05, 500), H - m.height - 160, RED); d = ImageDraw.Draw(img)
        rows = [("COMP", "28/34", "28"), ("YARDS", "256", "256"), ("PASS TD", "4", "4")]
        for j, (lab, val, w) in enumerate(rows):
            st = at("allen", w) - 0.25
            if lt < st: continue
            y = 430 + j * 190
            x = 560 + slide(lt, st, 500)
            card(d, (x, y, x + 460, y + 160), fill=WHITE, outline=BLUE)
            text(d, (x + 30, y + 80), lab, M(28, 800), GREY, "lm")
            text(d, (x + 430, y + 80), val, A(90), BLUE if lab != "PASS TD" else RED, "rm")
        P = at("allen", "82") - 0.25
        if lt > P:
            y = 1020
            card(d, (560, y, W - 60, y + 220), fill=RED, outline=RED)
            punch(d, (560 + 230, y + 100), "82%", 130, lt, P, WHITE)
            text(d, (560 + 230, y + 185), "completions", M(26, 800), WHITE, "mm")

    elif sid == "clock":
        title(d, 200, [[("FINAL ", "ink"), ("DRIVE", ("box", RED))]], 120, a, dy)
        P = at("clock", "Parsons") - 0.3
        if lt > P:
            polaroid(img, v, "parsons_a", 300, 620, 340, 380, -5, prog, back((lt - P) / 0.35)); d = ImageDraw.Draw(img)
            pill(d, 520, 520, "Micah Parsons · Packers", 32, fg=WHITE, bgc=GBG)
            stamp(img, "LOSS ON THE PLAY", 750, 650, lt, P + 0.5, GBG, 44, 4, fill=WHITE); d = ImageDraw.Draw(img)
        K = at("clock", "kept") - 0.3
        if lt > K:
            y = 880 + slide(lt, K, 300)
            card(d, (100, y, W - 100, y + 330), fill=INK, outline=INK)
            text(d, (W // 2, y + 50), "4TH QUARTER · GAME CLOCK", M(26, 800), (200, 200, 200), "mm")
            T = at("clock", "21") - 0.25
            if lt < T:
                secs = max(21, int(325 - (325 - 21) * min(1.0, (lt - K) / max(T - K, 0.3))))
                text(d, (W // 2, y + 190), f"{secs // 60}:{secs % 60:02d}", A(170), GOLD, "mm")
            else:
                punch(d, (W // 2, y + 190), "0:21", 170, lt, T, RED)
            stripe(d, (100, y, W - 100, y + 330))
        Q = at("clock", "sneaked") - 0.2
        if lt > Q:
            stamp(img, "1-YARD SNEAK · TD", W // 2, 1340, lt, Q, RED, 62, -4, fill=WHITE); d = ImageDraw.Draw(img)

    elif sid == "cook":
        title(d, 200, [[("JAMES COOK", "ink")], [("RECORD TIED", ("box", BLUE))]], 104, a, dy)
        for i in range(12):
            st = 0.4 + i * 0.12
            if lt < st: continue
            c, r = i % 4, i // 4
            x = 90 + c * 235; y = 520 + r * 190 + slide(lt, st, -80, 0.2)
            last = i == 11
            card(d, (x, y, x + 210, y + 160), 22, fill=RED if last else WHITE, outline=RED if last else BLUE, width=4)
            text(d, (x + 105, y + 62), str(i + 1), A(72), WHITE if last else BLUE, "mm")
            text(d, (x + 105, y + 125), "RUSH TD", M(20, 800), WHITE if last else GREY, "mm")
        T = at("cook", "Tomlinson") - 0.3
        if lt > T:
            text(d, (W // 2, 1150), "12 STRAIGHT GAMES · ONE SEASON", A(58), INK, "mm")
            for k, (nm, yr) in enumerate((("TOMLINSON", "2004"), ("RIGGINS", "1983"), ("COOK", "2026"))):
                x = 70 + k * 320 + 0
                if lt < T + k * 0.25: continue
                card(d, (x, 1220, x + 290, 1360), 20, fill=BLUE if k == 2 else WHITE, outline=BLUE, width=4)
                text(d, (x + 145, 1265), nm, M(28, 900), WHITE if k == 2 else INK, "mm")
                text(d, (x + 145, 1320), yr, A(44), GOLD if k == 2 else GREY, "mm")

    elif sid == "stand":
        title(d, 200, [[("WHERE IT ", "ink"), ("LEAVES THEM", ("box", INK))]], 100, a, dy)
        for i, (tm, rec, col, w, note) in enumerate((("BILLS", "11-2", BLUE, "11-2", "AFC's best record"),
                                                    ("PACKERS", "7-6", GBG, "7-6", "outside the playoff spots"))):
            st = at("stand", w) - 0.35
            if lt < st: continue
            y = 460 + i * 430 + slide(lt, st, -150)
            card(d, (80, y, W - 80, y + 360), fill=WHITE, outline=col, width=6)
            text(d, (130, y + 70), tm, M(40, 900), col, "lm")
            text(d, (W // 2, y + 200), rec, A(170), col, "mm")
            text(d, (W // 2, y + 315), note, M(30, 800), GREY, "mm")

    elif sid == "take":
        y = 200 + dy
        card(d, (60, y, W - 60, y + 620), fill=INK, outline=INK)
        stripe(d, (60, y, W - 60, y + 620))
        text(d, (110, y + 80), "THE TAKE:", A(96), GOLD, "lm")
        f = A(64)
        lines = [("DOWN 17 WITH ALLEN?", WHITE, at("take", "when")), ("IT'S NOT OVER.", WHITE, at("take", "over")),
                 ("BUFFALO = THE TEAM", (140, 175, 255), at("take", "Buffalo")), ("TO BEAT IN THE AFC.", (255, 110, 130), at("take", "AFC"))]
        for i, (ln, col, st) in enumerate(lines):
            if lt > st - 0.25:
                text(d, (110, y + 195 + i * 90), ln, f, col, "lm")
        m = cut("allen_c", 760)
        nice_sticker(img, m, W - m.width + 40 + slide(lt, 0.1, 500), H - m.height - 170, RED); d = ImageDraw.Draw(img)
        if lt > at("take", "Buffalo") - 0.3:
            pill(d, 70, 1000, "11-2 · AFC's best", 40, fg=WHITE, bgc=RED)
            pill(d, 70, 1080, "27-7 run from down 17", 36, fg=WHITE, bgc=BLUE)

    elif sid == "outro":
        title(d, 200, [[("Who stops", "ink")], [("the Bills?", ("box", RED))]], 120, a, dy)
        polaroid(img, v, "allen_b", W // 2, 860, 480, 540, -4, prog, back((lt - 0.1) / 0.35)); d = ImageDraw.Draw(img)
        if lt > at("outro", "Comment") - 0.2:
            text(d, (W // 2, 1250), "Comment below · Follow @sportssauce", M(32, 800), GREY, "mm")

    draw_credits(ImageDraw.Draw(img), sid)
