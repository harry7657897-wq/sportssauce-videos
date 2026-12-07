"""Patriots 26, Bills 24 — news reaction: light sky bg in Bills royal blue/red, Anton + Montserrat, THE TAKE card."""
import os, json as _json
import ss2
import ep_fake3 as fk
HERE = os.path.dirname(os.path.abspath(__file__))
BG = (238, 244, 255); INK = (12, 20, 40); BLUE = (0, 51, 141); RED = (198, 12, 48); WHITE = (255, 255, 255)
GREY = (96, 108, 130); NAVY = (0, 34, 68); SOFT = (214, 228, 252); SILVER = (176, 183, 188)
ss2.set_theme(style="light", bg1=BG, bg2=BG, dots=(210, 222, 245), card=WHITE, acc=BLUE,
              neg=RED, white=WHITE, grey=GREY, ink=INK, logo=RED, bar=BLUE, handle=BLUE,
              src=(110, 120, 140), credit_size=17, font_head=f"{HERE}/fonts/Anton.ttf", font_body=f"{HERE}/fonts/Montserrat.ttf", jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.22)
from ss2 import *
from cutouts import load_cut, nice_sticker as _ns
def nice_sticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return _ns(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); _ns(c, layer, x, y, shadow); img.paste(c, (0, 0), c)

NAME = "billspats"
DATE = ""
JERSEY = ""
SPEED = 1.2
SOURCE = "Sources: ESPN · SI · Athlon · Boston Globe · CBS Sports"
fk.FOCUS.update({"allen_a": (0.5, 0.3), "allen_b": (0.5, 0.25), "allen_c": (0.5, 0.2)})
polaroid, stamp, count = fk.polaroid, fk.stamp, fk.count
GAP = {"hook": 0.3, "score": 0.25, "third": 0.25, "fourth": 0.3, "coach": 0.3, "sweep": 0.3, "take": 0.35}

SCENES = [
    ("hook",
     "Fourth and goal at the one. Josh Allen. Stopped.",
     "Fourth and goal at the 1. Josh Allen. Stopped."),
    ("score",
     "The Patriots beat the Bills twenty-six to twenty-four, snapping Buffalo's seven-game win streak, with backup Tommy DeVito starting for the injured Drake Maye.",
     "The Patriots beat the Bills 26 to 24, snapping Buffalo's seven-game win streak, with backup Tommy DeVito starting for the injured Drake Maye."),
    ("third",
     "Down two, with about two minutes left, Buffalo reached the one-yard line. Allen sneaked on third down. Stuffed.",
     "Down 2, with about 2 minutes left, Buffalo reached the 1-yard line. Allen sneaked on third down. Stuffed."),
    ("fourth",
     "So he sneaked again on fourth down. Stuffed again. A chip-shot field goal would have put Buffalo up twenty-seven to twenty-six.",
     "So he sneaked again on fourth down. Stuffed again. A chip-shot field goal would have put Buffalo up 27 to 26."),
    ("coach",
     "Head coach Joe Brady says he would make the same call again.",
     "Head coach Joe Brady says he would make the same call again."),
    ("sweep",
     "The Bills are now ten and two, and both losses came against New England.",
     "The Bills are now 10-2, and both losses came against New England."),
    ("take",
     "The take: going for it was the right call. Running the same sneak right after it got stuffed was not. Make them guess.",
     "The take: going for it was the right call. Running the same sneak right after it got stuffed was not. Make them guess."),
    ("outro",
     "Would you have kicked it, or gone for it? Comment below, and follow Sports Sauce.",
     "Would you have kicked it, or gone for it? Comment below, and follow Sports Sauce."),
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


CUES = [("hook", "tick", at("hook", "Allen")), ("hook", "boom", at("hook", "Stopped")),
        ("score", "whoosh", 0.0), ("score", "boom", at("score", "26")), ("score", "boom", at("score", "snapping")), ("score", "tick", at("score", "DeVito")),
        ("third", "riser", 0.0), ("third", "tick", at("third", "1-yard")), ("third", "boom", at("third", "Stuffed")),
        ("fourth", "tick", at("fourth", "again")), ("fourth", "boom", at("fourth", "Stuffed")), ("fourth", "tick", at("fourth", "27")),
        ("coach", "whoosh", 0.0), ("coach", "tick", at("coach", "same")),
        ("sweep", "boom", at("sweep", "10-2")), ("sweep", "tick", at("sweep", "both")),
        ("take", "boom", 0.15), ("take", "tick", at("take", "Running")), ("take", "boom", at("take", "guess")),
        ("outro", "tick", at("outro", "kicked"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["allen_b"], "score": [], "third": [], "fourth": ["allen_a"], "coach": [], "sweep": ["allen_c"],
                "take": ["allen_b"], "outro": ["allen_a"]}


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
    d.rounded_rectangle((box[0] + 10, box[1] + 12, box[2] + 10, box[3] + 12), r, fill=(196, 210, 236))
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def goal_line(d, y0, ball_x, lt, st, label_col):
    """Mini field: end zone on the left, yard lines, ball at the 1."""
    x0, x1 = 60, W - 60
    d.rounded_rectangle((x0, y0, x1, y0 + 300), 22, fill=(46, 125, 66))
    d.rectangle((x0 + 20, y0, x0 + 230, y0 + 300), fill=RED)
    text(d, (x0 + 125, y0 + 150), "END ZONE", M(30, 900), WHITE, "mm")
    for i in range(0, 6):
        x = x0 + 230 + i * 150
        d.line((x, y0, x, y0 + 300), fill=WHITE, width=6 if i == 0 else 3)
        if i > 0: text(d, (x, y0 + 270), str(i * 2 if i < 5 else 10), M(24, 800), WHITE, "mm")
    if lt > st:
        bx = x0 + 230 + ball_x + slide(lt, st, 400)
        d.ellipse((bx - 36, y0 + 128, bx + 36, y0 + 172), fill=(124, 62, 30), outline=WHITE, width=3)
        d.line((bx - 14, y0 + 150, bx + 14, y0 + 150), fill=WHITE, width=3)


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        title(d, 220, [[("4TH & GOAL", ("box", BLUE))]], 140, a, dy)
        title(d, 400, [[("AT THE ", "ink"), ("1.", ("box", RED))]], 140, a, dy)
        m = cut("allen_b", 1000)
        nice_sticker(img, m, W - m.width + 60 + slide(lt, 0.05, 500), H - m.height - 140, BLUE); d = ImageDraw.Draw(img)
        if lt > at("hook", "Allen") - 0.2:
            pill(d, 70, 1120, "Josh Allen · Bills", 38, fg=WHITE, bgc=INK)
        stamp(img, "STOPPED", 330, 1300, lt, at("hook", "Stopped") - 0.15, RED, 84, -8, fill=WHITE)

    elif sid == "score":
        title(d, 220, [[("FINAL ", "ink"), ("in Foxborough", ("box", BLUE))]], 100, a, dy)
        y = 480 + slide(lt, 0.1, -200)
        card(d, (60, y, W - 60, y + 380), fill=NAVY, outline=NAVY)
        text(d, (W // 2, y + 50), "WEEK 13 · FINAL", M(26, 800), (190, 200, 220), "mm")
        S = at("score", "26") - 0.2
        text(d, (230, y + 130), "PATRIOTS", M(40, 900), SILVER, "mm"); text(d, (W - 230, y + 130), "BILLS", M(40, 900), (150, 180, 240), "mm")
        if lt > S:
            punch(d, (230, y + 260), "26", 170, lt, S, WHITE)
            punch(d, (W - 230, y + 260), "24", 170, lt, S + 0.15, (150, 160, 180))
            text(d, (W // 2, y + 260), "–", A(120), (120, 130, 150), "mm")
        X = at("score", "snapping") - 0.1
        if lt > X:
            x = 60 - slide(lt, X, 500)
            card(d, (x, 960, x + 460, 1170), fill=WHITE, outline=BLUE)
            text(d, (x + 30, 1005), "BILLS' WIN STREAK", M(26, 800), GREY, "lm")
            text(d, (x + 30, 1095), "7 GAMES", A(84), BLUE, "lm")
            stamp(img, "SNAPPED", x + 260, 1210, lt, X + 0.25, RED, 56, -8, fill=WHITE); d = ImageDraw.Draw(img)
        Q = at("score", "DeVito") - 0.3
        if lt > Q:
            x = 560 + slide(lt, Q, 500)
            card(d, (x, 960, x + 460, 1170), fill=SOFT, outline=NAVY)
            text(d, (x + 30, 1005), "PATS' QB", M(26, 800), GREY, "lm")
            text(d, (x + 30, 1070), "TOMMY DEVITO", M(38, 900), NAVY, "lm")
            text(d, (x + 30, 1125), "backup · Maye injured", M(28, 700), RED, "lm")

    elif sid == "third":
        title(d, 220, [[("3RD DOWN.", ("box", BLUE))]], 120, a, dy)
        T = at("third", "Down") - 0.1
        if lt > T - 0.2:
            card(d, (60, 440, 500, 640), fill=WHITE, outline=RED)
            text(d, (90, 485), "SCORE", M(26, 800), GREY, "lm")
            text(d, (90, 570), "DOWN 2", A(80), RED, "lm")
            card(d, (580, 440, W - 60, 640), fill=WHITE, outline=INK)
            text(d, (610, 485), "TIME LEFT", M(26, 800), GREY, "lm")
            text(d, (610, 570), "~2:00", A(80), INK, "lm")
        goal_line(d, 760, 75, lt, at("third", "1-yard") - 0.3, WHITE)
        if lt > at("third", "1-yard"):
            pill(d, W // 2, 1110, "Ball at the 1-yard line", 40, fg=WHITE, bgc=INK, anchor="m")
        if lt > at("third", "sneaked") - 0.2:
            text(d, (W // 2, 1250), "QB SNEAK #1", A(90), BLUE, "mm")
        stamp(img, "STUFFED", W // 2, 1420, lt, at("third", "Stuffed") - 0.15, RED, 84, -6, fill=WHITE)

    elif sid == "fourth":
        title(d, 220, [[("4TH DOWN.", ("box", RED))]], 120, a, dy)
        m = cut("allen_a", 820)
        nice_sticker(img, m, -60 - slide(lt, 0.05, 500), H - m.height - 140, RED); d = ImageDraw.Draw(img)
        if lt > 0.3:
            text(d, (W - 80, 470), "SAME", A(110), INK, "rm")
            text(d, (W - 80, 590), "SNEAK.", A(110), BLUE, "rm")
        stamp(img, "STUFFED AGAIN", W - 330, 780, lt, at("fourth", "Stuffed") - 0.15, RED, 62, 6, fill=WHITE); d = ImageDraw.Draw(img)
        F = at("fourth", "chip-shot") - 0.2
        if lt > F:
            x = 560 + slide(lt, F, 500)
            card(d, (x, 900, x + 460, 1240), fill=SOFT, outline=BLUE)
            text(d, (x + 30, 950), "FIELD GOAL", M(28, 800), GREY, "lm")
            text(d, (x + 30, 995), "would have made it", M(26, 700), GREY, "lm")
            text(d, (x + 30, 1090), "BUF 27", A(80), BLUE, "lm")
            text(d, (x + 30, 1180), "NE 26", A(64), GREY, "lm")

    elif sid == "coach":
        title(d, 220, [[("The ", "ink"), ("coach:", ("box", BLUE))]], 120, a, dy)
        y = 520 + slide(lt, 0.1, -200)
        card(d, (60, y, W - 60, y + 560), fill=WHITE, outline=BLUE, width=8)
        text(d, (110, y + 110), "“", A(200), RED, "lm")
        for i, ln in enumerate(["SAME CALL.", "AGAIN."]):
            if lt > 0.4 + i * 0.5:
                text(d, (W // 2, y + 230 + i * 130), ln, A(110), INK, "mm")
        if lt > at("coach", "Joe") - 0.2:
            text(d, (W // 2, y + 480), "— Joe Brady, Bills head coach (paraphrased)", M(28, 700), GREY, "mm")

    elif sid == "sweep":
        title(d, 220, [[("Bills ", "ink"), ("10-2", ("box", BLUE))]], 120, a, dy)
        polaroid(img, v, "allen_c", 330, 850, 480, 560, -5, prog, back((lt - 0.1) / 0.35)); d = ImageDraw.Draw(img)
        B = at("sweep", "both") - 0.2
        if lt > B:
            for i in range(2):
                y = 560 + i * 250; x = 640 + slide(lt, B + i * 0.25, 500)
                if lt < B + i * 0.25: continue
                card(d, (x, y, x + 380, y + 200), fill=WHITE, outline=NAVY)
                text(d, (x + 30, y + 50), f"LOSS #{i + 1}", M(28, 800), GREY, "lm")
                text(d, (x + 30, y + 130), "vs NE", A(80), RED, "lm")
        if lt > at("sweep", "England") - 0.2:
            pill(d, W // 2, 1300, "Patriots swept the season series", 40, fg=WHITE, bgc=NAVY, anchor="m")

    elif sid == "take":
        polaroid(img, v, "allen_b", W - 300, 1100, 400, 460, 5, prog, back((lt - 0.1) / 0.35)); d = ImageDraw.Draw(img)
        y = 220 + dy
        card(d, (60, y, W - 60, y + 600), fill=BLUE, outline=BLUE)
        text(d, (110, y + 80), "THE TAKE:", A(96), (255, 210, 60), "lm")
        f = A(70)
        for i, ln in enumerate(["GOING FOR IT? RIGHT.", "SAME SNEAK TWICE?", "WRONG."]):
            if lt > at("take", "going") - 0.2 + (i > 0) * (at("take", "Running") - at("take", "going")):
                text(d, (110, y + 210 + i * 110), ln, f, WHITE if i < 2 else (255, 140, 150), "lm")
        if lt > at("take", "guess") - 0.3:
            pill(d, 70, 1000, "Make them guess.", 50, fg=WHITE, bgc=RED)

    elif sid == "outro":
        title(d, 220, [[("Kick it", "ink")], [("or go?", ("box", RED))]], 120, a, dy)
        polaroid(img, v, "allen_a", W // 2, 900, 480, 540, -4, prog, back((lt - 0.1) / 0.35)); d = ImageDraw.Draw(img)
        if lt > 0.6:
            pill(d, 290, 1260, "KICK", 50, fg=WHITE, bgc=BLUE, anchor="m")
            pill(d, W - 290, 1260, "GO FOR IT", 50, fg=WHITE, bgc=RED, anchor="m")
        if lt > at("outro", "Comment") - 0.2:
            text(d, (W // 2, 1400), "Comment below · Follow @sportssauce", M(32, 800), GREY, "mm")

    draw_credits(ImageDraw.Draw(img), sid)
