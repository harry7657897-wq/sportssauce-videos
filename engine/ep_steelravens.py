"""Steelers 13, Ravens 13 (OT tie, Sun Wk 15) — news reaction: warm parchment bg with faint horizontal yard lines +
rivet dots, Steelers black/gold lead + Ravens purple, Anton + Montserrat, highlight-bar titles (no slanted tags),
balance-scale 13 = 13 scoreboard, late-kick clock cards, Watt sack stack + 0/13 third-down dot row,
23-tile non-losing streak wall, AFC North half-game ladder, black/gold THE TAKE slab."""
import os, json as _json
import ss2
import ep_fake3 as fk
HERE = os.path.dirname(os.path.abspath(__file__))
BG = (246, 240, 224); INK = (20, 18, 16); GOLD = (255, 182, 18); BLACK = (16, 16, 16); PURPLE = (36, 23, 115)
WHITE = (255, 255, 255); GREY = (110, 104, 92); SOFT = (226, 216, 190); RED = (196, 30, 40); LINE = (234, 226, 204)
ss2.set_theme(style="light", bg1=BG, bg2=BG, dots=(236, 228, 208), card=WHITE, acc=BLACK,
              neg=PURPLE, white=WHITE, grey=GREY, ink=INK, logo=BLACK, bar=GOLD, handle=BLACK,
              src=(120, 112, 98), credit_size=17, font_head=f"{HERE}/fonts/Anton.ttf", font_body=f"{HERE}/fonts/Montserrat.ttf", jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.22)
from ss2 import *
from cutouts import load_cut, nice_sticker as _ns
def nice_sticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return _ns(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); _ns(c, layer, x, y, shadow); img.paste(c, (0, 0), c)

NAME = "steelravens"
DATE = ""
JERSEY = ""
SPEED = 1.2
SOURCE = "Sources: NFL.com · BaltimoreRavens.com · AP · Yahoo Sports · Yardbarker"
fk.FOCUS.update({"watt_a": (0.5, 0.25), "watt_b": (0.5, 0.25), "watt_c": (0.5, 0.2)})
polaroid, stamp = fk.polaroid, fk.stamp
GAP = {"hook": 0.3, "score": 0.3, "late": 0.3, "watt": 0.3, "history": 0.3, "race": 0.3, "take": 0.35}

SCENES = [
    ("hook",
     "Nobody won in Pittsburgh on Sunday. The Steelers still made NFL history.",
     "Nobody won in Pittsburgh on Sunday. The Steelers still made NFL history."),
    ("score",
     "Steelers and Ravens went to overtime, and nobody scored. Final: thirteen, thirteen. A tie.",
     "Steelers and Ravens went to overtime, and nobody scored. Final: 13-13. A tie."),
    ("late",
     "Pittsburgh kicked a go-ahead field goal late. Baltimore answered with a forty-three yarder, with fifteen seconds left.",
     "Pittsburgh kicked a go-ahead field goal late. Baltimore answered with a 43-yarder, with 15 seconds left."),
    ("watt",
     "T J Watt had three sacks, tying Derrick Thomas for twentieth all-time. The Ravens went oh for thirteen on third down.",
     "T.J. Watt had 3 sacks, tying Derrick Thomas for 20th all-time. The Ravens went 0-for-13 on third down."),
    ("history",
     "Here's the twist. At eight, five and one, Pittsburgh can't finish with a losing record. That's twenty-three straight non-losing seasons. An NFL record.",
     "Here's the twist. At 8-5-1, Pittsburgh can't finish with a losing record. That's 23 straight non-losing seasons. An NFL record."),
    ("race",
     "But a win would have meant first place. Cincinnati got crushed by Carolina, and the Steelers are still a half-game back.",
     "But a win would have meant first place. Cincinnati got crushed by Carolina, and the Steelers are still a half-game back."),
    ("take",
     "The take: this tie is a loss. The defense held Baltimore to two hundred thirty-five yards, and the offense still couldn't finish. It could cost Pittsburgh the division.",
     "The take: this tie is a loss. The defense held Baltimore to 235 yards, and the offense still couldn't finish. It could cost Pittsburgh the division."),
    ("outro",
     "Good tie or bad tie for Pittsburgh? Comment below, and follow Sports Sauce.",
     "Good tie or bad tie for Pittsburgh? Comment below, and follow Sports Sauce."),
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


CUES = [("hook", "whoosh", 0.0), ("hook", "boom", at("hook", "Nobody")), ("hook", "boom", at("hook", "history")),
        ("score", "riser", at("score", "overtime")), ("score", "boom", at("score", "13-13.")), ("score", "boom", at("score", "tie")),
        ("late", "whoosh", 0.0), ("late", "tick", at("late", "go-ahead")), ("late", "boom", at("late", "43-yarder")), ("late", "tick", at("late", "15")),
        ("watt", "whoosh", 0.0), ("watt", "boom", at("watt", "3")), ("watt", "tick", at("watt", "20th")), ("watt", "boom", at("watt", "0-for-13")),
        ("history", "riser", at("history", "twist.")), ("history", "tick", at("history", "8-5-1")), ("history", "boom", at("history", "23")), ("history", "boom", at("history", "record.")),
        ("race", "whoosh", 0.0), ("race", "tick", at("race", "first")), ("race", "boom", at("race", "crushed")), ("race", "tick", at("race", "half-game")),
        ("take", "boom", 0.15), ("take", "tick", at("take", "235")), ("take", "boom", at("take", "division.")),
        ("outro", "tick", at("outro", "Comment"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["watt_a"], "score": [], "late": [], "watt": ["watt_b"], "history": [],
                "race": [], "take": ["watt_c"], "outro": ["watt_a"]}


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


def backdrop(d):
    for y in range(120, H, 150):
        d.line((0, y, W, y), fill=LINE, width=3)
        for x in range(40, W, 160):
            d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=(228, 218, 192))


def title(d, y, lines, size, a=1.0, dy=0, x0=80):
    """Highlight-bar title: kind 'ink' plain, ('hl', colour) = word over a flat colour bar (lower 55%)."""
    f = A(size)
    for line in lines:
        x = x0
        for s, kind in line:
            w = tw(d, s, f)
            if isinstance(kind, tuple) and kind[0] == "hl":
                c = kind[1]; fg = kind[2] if len(kind) > 2 else INK
                d.rectangle((x - 8, y + dy + int(size * 0.55), x + w + 8, y + dy + int(size * 1.22)), fill=c)
                text(d, (x, y + dy), s, f, fg); x += w + 22
            else:
                text(d, (x, y + dy), s, f, INK if kind == "ink" else kind); x += w
        y += int(size * 1.2)
    return y


def card(d, box, r=10, fill=WHITE, outline=INK, width=5, top=None):
    d.rectangle((box[0] + 10, box[1] + 10, box[2] + 10, box[3] + 10), fill=SOFT)
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)
    if top:
        d.rectangle((box[0] + width, box[1] + width, box[2] - width, box[1] + 22), fill=top)


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)
    backdrop(d)

    if sid == "hook":
        title(d, 170, [[("NOBODY", "ink")], [("WON.", ("hl", GOLD))]], 150, a, dy)
        Hs = at("hook", "history") - 0.3
        m = cut("watt_a", 760)
        nice_sticker(img, m, W - m.width + 210 + slide(lt, 0.05, 500), H - m.height - 160, GOLD); d = ImageDraw.Draw(img)
        if lt > 0.5:
            y = 600 + slide(lt, 0.5, -120)
            card(d, (70, y, 560, y + 230), fill=BLACK, outline=BLACK, top=GOLD)
            text(d, (110, y + 85), "STEELERS 13", A(64), GOLD, "lm")
            text(d, (110, y + 170), "RAVENS 13", A(64), (190, 175, 255), "lm")
        if lt > Hs:
            stamp(img, "…AND MADE HISTORY", 330, 1000, lt, Hs, BLACK, 52, -5, fill=GOLD); d = ImageDraw.Draw(img)

    elif sid == "score":
        title(d, 180, [[("FINAL ", "ink"), ("(OT)", ("hl", SOFT))]], 130, a, dy)
        O = at("score", "overtime") - 0.3
        F = at("score", "13-13.") - 0.3
        T = at("score", "tie") - 0.25
        # balance-scale scoreboard
        cx, by = W // 2, 560
        tilt = 0.0
        if lt > O and lt < F:
            tilt = 40 * __import__("math").sin((lt - O) * 6) * max(0.0, 1 - (lt - O) / 2)
        d.polygon([(cx - 40, by + 520), (cx + 40, by + 520), (cx, by + 60)], fill=BLACK)
        d.ellipse((cx - 22, by + 40, cx + 22, by + 84), fill=GOLD)
        lx, ly, rx, ry = cx - 330, by + 62 + tilt, cx + 330, by + 62 - tilt
        d.line((lx, ly, rx, ry), fill=BLACK, width=14)
        for (px, py, name, col, tc) in ((lx, ly, "STEELERS", BLACK, GOLD), (rx, ry, "RAVENS", PURPLE, WHITE)):
            d.line((px, py, px - 120, py + 160), fill=GREY, width=4); d.line((px, py, px + 120, py + 160), fill=GREY, width=4)
            d.rounded_rectangle((px - 160, py + 160, px + 160, py + 400), 16, fill=col)
            text(d, (px, py + 205), name, M(30, 900), tc, "mm")
            if lt > F:
                punch(d, (px, py + 310), "13", 150, lt, F, WHITE)
            else:
                text(d, (px, py + 310), "?", A(150), (150, 150, 150), "mm")
        if lt > O:
            pill(d, 70, 420, "OVERTIME: 0 – 0", 40, fg=WHITE, bgc=PURPLE)
        if lt > T:
            stamp(img, "TIE", W // 2, 1250, lt, T, BLACK, 110, -6, fill=GOLD); d = ImageDraw.Draw(img)

    elif sid == "late":
        title(d, 180, [[("THE LAST", "ink")], [("THREE MINUTES", ("hl", GOLD))]], 116, a, dy)
        G = at("late", "go-ahead") - 0.3
        K = at("late", "43-yarder") - 0.3
        S = at("late", "15") - 0.3
        if lt > G:
            x = 70 - slide(lt, G, 600)
            card(d, (x, 470, x + W - 140, 720), fill=BLACK, outline=BLACK, top=GOLD)
            text(d, (x + 50, 540), "PITTSBURGH FIELD GOAL", M(30, 900), GOLD, "lm")
            text(d, (x + 50, 640), "PIT 13 · BAL 10", A(84), WHITE, "lm")
        if lt > K:
            x = 70 + slide(lt, K, 600)
            card(d, (x, 790, x + W - 140, 1040), fill=PURPLE, outline=PURPLE, top=(150, 130, 255))
            text(d, (x + 50, 860), "BALTIMORE FIELD GOAL · 43 YDS", M(30, 900), (200, 190, 255), "lm")
            text(d, (x + 50, 960), "PIT 13 · BAL 13", A(84), WHITE, "lm")
        if lt > S:
            # game clock
            y = 1110 + slide(lt, S, 200)
            d.rounded_rectangle((W // 2 - 230, y, W // 2 + 230, y + 200), 14, fill=BLACK)
            text(d, (W // 2, y + 40), "TIME LEFT", M(26, 900), GOLD, "mm")
            punch(d, (W // 2, y + 125), "0:15", 110, lt, S, (255, 80, 60))

    elif sid == "watt":
        title(d, 180, [[("T.J. WATT: ", "ink"), ("3 SACKS", ("hl", GOLD))]], 112, a, dy)
        m = cut("watt_b", 620)
        nice_sticker(img, m, W - m.width + 170 + slide(lt, 0.05, 500), H - m.height - 160, BLACK); d = ImageDraw.Draw(img)
        S3 = at("watt", "3") - 0.3
        for k in range(3):
            st = S3 + k * 0.18
            if lt < st: continue
            y = 420 + k * 120 + slide(lt, st, -80, 0.2)
            d.rounded_rectangle((70, y, 470, y + 100), 12, fill=BLACK)
            text(d, (110, y + 50), f"SACK {k + 1}", A(56), GOLD, "lm")
        R = at("watt", "20th") - 0.3
        if lt > R:
            x = 70 - slide(lt, R, 500)
            card(d, (x, 810, x + 470, 1010), fill=WHITE, outline=BLACK)
            text(d, (x + 30, 860), "CAREER SACKS LIST", M(24, 900), GREY, "lm")
            text(d, (x + 30, 950), "T-20th", A(80), BLACK, "lm")
            text(d, (x + 260, 950), "w/ D. Thomas", M(24, 800), GREY, "lm")
        Z = at("watt", "0-for-13") - 0.3
        if lt > Z:
            y = 1060
            text(d, (70, y), "RAVENS ON 3RD DOWN", M(28, 900), PURPLE, "lm")
            for i in range(13):
                st = Z + 0.05 * i
                if lt < st: continue
                cx = 92 + (i % 7) * 66; cy = y + 70 + (i // 7) * 66
                d.ellipse((cx - 26, cy - 26, cx + 26, cy + 26), fill=WHITE, outline=PURPLE, width=5)
                d.line((cx - 12, cy - 12, cx + 12, cy + 12), fill=RED, width=6); d.line((cx - 12, cy + 12, cx + 12, cy - 12), fill=RED, width=6)
            if lt > Z + 0.8:
                text(d, (70, y + 250), "0/13", A(80), RED, "lm")

    elif sid == "history":
        title(d, 170, [[("THE ", "ink"), ("TWIST", ("hl", GOLD))]], 130, a, dy)
        R = at("history", "8-5-1") - 0.3
        N = at("history", "23") - 0.3
        E = at("history", "record.") - 0.3
        if lt > R:
            card(d, (70, 360, W - 70, 520), fill=WHITE, outline=BLACK)
            text(d, (110, 410), "NOW 8-5-1 · 3 GAMES LEFT", M(28, 900), GREY, "lm")
            punch(d, (110, 470), "WORST CASE: 8-8-1", 64, lt, R, BLACK, anchor="lm")
        if lt > N:
            text(d, (W // 2, 580), "STRAIGHT NON-LOSING SEASONS", M(30, 900), INK, "mm")
            for i in range(23):
                st = N + 0.06 * i
                if lt < st: continue
                col, row = i % 6, i // 6
                x = 95 + col * 152; y = 630 + row * 112 + slide(lt, st, -50, 0.18)
                last = i == 22
                d.rounded_rectangle((x, y, x + 136, y + 96), 10, fill=GOLD if last else BLACK)
                text(d, (x + 68, y + 48), str(2004 + i), M(30, 900), BLACK if last else GOLD, "mm")
            if lt > N + 1.5:
                text(d, (95 + 5 * 152 + 68, 630 + 3 * 112 + 48), "= 23", A(64), BLACK, "mm")
        if lt > E:
            stamp(img, "NFL RECORD", W // 2, 1230, lt, E, BLACK, 90, -5, fill=GOLD); d = ImageDraw.Draw(img)

    elif sid == "race":
        title(d, 180, [[("AFC NORTH", "ink")], [("SO CLOSE", ("hl", GOLD))]], 120, a, dy)
        C = at("race", "crushed") - 0.3
        F = at("race", "first") - 0.3
        Hg = at("race", "half-game") - 0.3
        if lt > C:
            y = 470 + slide(lt, C, -200)
            card(d, (70, y, W - 70, y + 190), fill=WHITE, outline=RED)
            text(d, (110, y + 55), "SUNDAY · CAROLINA vs CINCINNATI", M(26, 900), GREY, "lm")
            text(d, (110, y + 130), "PANTHERS 45 · BENGALS 20", A(64), RED, "lm")
        rows = [("1", "BENGALS", "9-5", (251, 79, 20), "—"), ("2", "STEELERS", "8-5-1", BLACK, "½ GAME BACK"), ("3", "BROWNS", "8-6", (130, 72, 30), ""), ("4", "RAVENS", "4-9-1", PURPLE, "ELIMINATED")]
        if lt > C + 0.8:
            for j, (pos, team, rec, col, note) in enumerate(rows):
                st = C + 0.8 + j * 0.25
                if lt < st: continue
                y = 720 + j * 140; x = 70 + slide(lt, st, 600)
                d.rounded_rectangle((x, y, x + W - 140, y + 120), 12, fill=WHITE, outline=col, width=5)
                d.rectangle((x, y, x + 24, y + 120), fill=col)
                text(d, (x + 60, y + 60), team, A(56), col, "lm")
                text(d, (x + 460, y + 60), rec, A(56), INK, "lm")
                text(d, (x + W - 180, y + 60), note, M(24, 900), RED if note == "ELIMINATED" else GREY, "rm")
        elif lt > F:
            pill(d, 70, 760, "A win = 1st place", 44, fg=BLACK, bgc=GOLD)

    elif sid == "take":
        y = 180 + dy
        card(d, (60, y, W - 60, y + 660), r=8, fill=BLACK, outline=BLACK, top=GOLD)
        text(d, (110, y + 95), "THE TAKE:", A(100), GOLD, "lm")
        f = A(60)
        lines = [("THIS TIE IS A LOSS.", WHITE, 0.3),
                 ("DEFENSE: HELD BAL TO 235 YDS", GOLD, at("take", "235")),
                 ("OFFENSE: COULDN'T FINISH", (255, 120, 110), at("take", "couldn't")),
                 ("IT COULD COST THE DIVISION.", WHITE, at("take", "division."))]
        for i, (ln, col, st) in enumerate(lines):
            if lt > st - 0.25:
                text(d, (110, y + 225 + i * 100), ln, f, col, "lm")
        m = cut("watt_c", 640)
        nice_sticker(img, m, W - m.width - 40 + slide(lt, 0.1, 500), H - m.height - 170, GOLD); d = ImageDraw.Draw(img)
        if lt > at("take", "division.") - 0.3:
            pill(d, 70, 1020, "½ game behind CIN · 3 to play", 34, fg=WHITE, bgc=PURPLE)

    elif sid == "outro":
        title(d, 180, [[("Good tie or", "ink")], [("bad tie?", ("hl", GOLD))]], 120, a, dy)
        polaroid(img, v, "watt_a", W // 2, 820, 460, 500, -4, prog, back((lt - 0.1) / 0.35)); d = ImageDraw.Draw(img)
        pill(d, W // 2 - 220, 1130, "Next: Panthers at Steelers", 36, fg=GOLD, bgc=BLACK)
        if lt > at("outro", "Comment") - 0.2:
            text(d, (W // 2, 1260), "Comment below · Follow @sportssauce", M(32, 800), GREY, "mm")

    draw_credits(ImageDraw.Draw(img), sid)
