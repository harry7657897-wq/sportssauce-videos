"""Seahawks 36, Cowboys 10 (MNF Wk 13) — news reaction: light silver bg, Cowboys navy + Seahawks action green,
penalty-flag counter, THE TAKE card. Anton + Montserrat."""
import os, json as _json
import ss2
import ep_fake3 as fk
HERE = os.path.dirname(os.path.abspath(__file__))
BG = (236, 239, 243); INK = (14, 22, 36); NAVY = (0, 34, 68); GREEN = (77, 160, 30); FLAG = (255, 206, 0)
WHITE = (255, 255, 255); GREY = (96, 104, 118); SILVER = (134, 147, 151); RED = (200, 40, 40); SEANAVY = (0, 21, 50)
ss2.set_theme(style="light", bg1=BG, bg2=BG, dots=(214, 220, 228), card=WHITE, acc=NAVY,
              neg=RED, white=WHITE, grey=GREY, ink=INK, logo=NAVY, bar=GREEN, handle=NAVY,
              src=(110, 118, 130), credit_size=17, font_head=f"{HERE}/fonts/Anton.ttf", font_body=f"{HERE}/fonts/Montserrat.ttf", jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.22)
from ss2 import *
from cutouts import load_cut, nice_sticker as _ns
def nice_sticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return _ns(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); _ns(c, layer, x, y, shadow); img.paste(c, (0, 0), c)

NAME = "seadal"
DATE = ""
JERSEY = ""
SPEED = 1.27
SOURCE = "Sources: ESPN via Yahoo Sports · DallasCowboys.com · SI"
fk.FOCUS.update({"lamb_a": (0.5, 0.3), "lamb_b": (0.55, 0.3)})
polaroid, stamp, count = fk.polaroid, fk.stamp, fk.count
GAP = {"hook": 0.3, "score": 0.25, "start": 0.25, "flags": 0.3, "record": 0.3, "run": 0.3, "dak": 0.3, "take": 0.35}

SCENES = [
    ("hook",
     "Seven offside flags. In one half. On Monday Night Football.",
     "7 offside flags. In ONE half. On Monday Night Football."),
    ("score",
     "The Seahawks crushed the Cowboys thirty-six to ten, and Dallas falls to five and eight.",
     "The Seahawks crushed the Cowboys 36 to 10, and Dallas falls to 5-8."),
    ("start",
     "And it started so well. On Dallas's third snap, Dak Prescott hit CeeDee Lamb for a sixty-seven-yard touchdown.",
     "And it started so well. On Dallas's third snap, Dak Prescott hit CeeDee Lamb for a 67-yard touchdown."),
    ("flags",
     "Then the flags came. Offside. Offside. Offside. Seven before halftime, one on fourth and goal.",
     "Then the flags came. Offside. Offside. Offside. 7 before halftime, one on fourth-and-goal."),
    ("record",
     "Per ESPN, that's the most offside penalties by any team in a half since at least two thousand one.",
     "Per ESPN, that's the most offside penalties by any team in a half since at least 2001."),
    ("run",
     "Seattle led thirty to ten at the half, ran for two hundred eight yards, and scored all four touchdowns on the ground.",
     "Seattle led 30 to 10 at the half, ran for 208 yards, and scored all 4 touchdowns on the ground."),
    ("dak",
     "Prescott added two interceptions and a lost fumble.",
     "Prescott added 2 interceptions and a lost fumble."),
    ("take",
     "The take: this one is on coaching. You can't teach speed, but you can teach a snap count. Seven offsides isn't a talent problem. It's discipline.",
     "The take: this one is on coaching. You can't teach speed, but you can teach a snap count. 7 offsides isn't a talent problem. It's discipline."),
    ("outro",
     "Who's more to blame, the coaches or the players? Comment below, and follow Sports Sauce.",
     "Who's more to blame, the coaches or the players? Comment below, and follow Sports Sauce."),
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


CUES = [("hook", "boom", 0.1), ("hook", "tick", at("hook", "ONE")), ("hook", "tick", at("hook", "Monday")),
        ("score", "whoosh", 0.0), ("score", "boom", at("score", "36")), ("score", "tick", at("score", "5-8")),
        ("start", "whoosh", 0.0), ("start", "riser", at("start", "Prescott") - 0.6), ("start", "boom", at("start", "67-yard")),
        ("flags", "tick", at("flags", "Offside.", 1)), ("flags", "tick", at("flags", "Offside.", 2)), ("flags", "tick", at("flags", "Offside.", 3)),
        ("flags", "boom", at("flags", "7")), ("flags", "tick", at("flags", "fourth-and-goal")),
        ("record", "riser", 0.0), ("record", "boom", at("record", "most")), ("record", "tick", at("record", "2001")),
        ("run", "whoosh", 0.0), ("run", "tick", at("run", "30")), ("run", "boom", at("run", "208")), ("run", "tick", at("run", "4")),
        ("dak", "tick", at("dak", "2")), ("dak", "boom", at("dak", "fumble")),
        ("take", "boom", 0.15), ("take", "tick", at("take", "teach", 2)), ("take", "boom", at("take", "discipline")),
        ("outro", "tick", at("outro", "coaches"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": [], "score": [], "start": ["lamb_b"], "flags": [], "record": [], "run": [], "dak": [],
                "take": [], "outro": ["lamb_a"]}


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
                fg = INK if kind[1] == FLAG else WHITE
                d.rectangle((x - 8, y + dy + int(size * 0.1), x + w + 16, y + dy + int(size * 1.22)), fill=kind[1])
                text(d, (x + 4, y + dy), s, f, fg); x += w + 30
            else:
                text(d, (x, y + dy), s, f, INK if kind == "ink" else kind); x += w
        y += int(size * 1.2)
    return y


def card(d, box, r=26, fill=WHITE, outline=INK, width=5):
    d.rounded_rectangle((box[0] + 10, box[1] + 12, box[2] + 10, box[3] + 12), r, fill=(200, 207, 216))
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def flag(img, cx, cy, lt, st, size=110, rot=0):
    """Yellow penalty flag dropping in from above."""
    if lt < st: return
    k = min(1.0, back((lt - st) / 0.3))
    fl = Image.new("RGBA", (size + 60, size + 60), (0, 0, 0, 0)); fd = ImageDraw.Draw(fl)
    c = (size + 60) // 2; r = size // 2
    # cloth: square with soft folds radiating from a knotted centre
    fd.polygon([(c - r, c - r + 10), (c - 6, c - r - 6), (c + r, c - r + 4), (c + r - 8, c + r - 6),
                (c + 4, c + r + 6), (c - r + 6, c + r - 4)], fill=FLAG, outline=(214, 168, 0))
    for ang in (-r + 14, 0, r - 14):
        fd.line((c, c, c + ang, c + r - 4), fill=(232, 182, 0), width=3)
        fd.line((c, c, c - r + 6, c + ang // 2), fill=(232, 182, 0), width=2)
    fd.ellipse((c - r // 3, c - r // 3, c + r // 3, c + r // 3), fill=(244, 196, 0), outline=(205, 158, 0), width=3)
    fd.ellipse((c - r // 6, c - r // 6, c + r // 8, c + r // 8), fill=(255, 226, 90))
    fl = fl.rotate(rot + (1 - k) * 40, expand=True, resample=Image.BICUBIC)
    y = int(cy - (1 - k) * 260)
    sh = Image.new("RGBA", fl.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 60), (0, 0), fl.split()[3])
    sh = sh.filter(ImageFilter.GaussianBlur(6))
    img.paste(sh, (cx - fl.width // 2 + 6, y - fl.height // 2 + 10), sh)
    img.paste(fl, (cx - fl.width // 2, y - fl.height // 2), fl)


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        y = 260 + dy
        punch(d, (W // 2, y + 180), "7", 420, lt, 0.05, NAVY)
        title(d, 640, [[("OFFSIDE ", "ink"), ("FLAGS", ("box", FLAG))]], 120, a, dy)
        title(d, 800, [[("IN ", "ink"), ("ONE HALF.", ("box", NAVY))]], 120, a, dy)
        O = at("hook", "ONE") - 0.2
        for i in range(7):
            flag(img, 120 + i * 140, 1130 + (i % 2) * 40, lt, O + i * 0.09, 100, (-15 + i * 9))
        d = ImageDraw.Draw(img)
        if lt > at("hook", "Monday") - 0.2:
            pill(d, W // 2, 1280, "Cowboys at Seahawks · MNF", 40, fg=WHITE, bgc=SEANAVY, anchor="m")

    elif sid == "score":
        title(d, 220, [[("FINAL ", "ink"), ("in Seattle", ("box", GREEN))]], 100, a, dy)
        y = 480 + slide(lt, 0.1, -200)
        card(d, (60, y, W - 60, y + 380), fill=SEANAVY, outline=SEANAVY)
        text(d, (W // 2, y + 50), "WEEK 13 · MONDAY NIGHT · FINAL", M(26, 800), (180, 195, 215), "mm")
        S = at("score", "36") - 0.2
        text(d, (230, y + 130), "SEAHAWKS", M(40, 900), (150, 220, 90), "mm"); text(d, (W - 230, y + 130), "COWBOYS", M(40, 900), (190, 200, 210), "mm")
        if lt > S:
            punch(d, (230, y + 260), "36", 170, lt, S, WHITE)
            punch(d, (W - 230, y + 260), "10", 170, lt, S + 0.15, (150, 160, 175))
            text(d, (W // 2, y + 260), "–", A(120), (120, 130, 150), "mm")
        R = at("score", "5-8") - 0.3
        if lt > R:
            x = 60 + slide(lt, R, -500)
            card(d, (x, 960, W - 60, 1180), fill=WHITE, outline=NAVY)
            text(d, (x + 40, 1010), "COWBOYS' RECORD", M(28, 800), GREY, "lm")
            text(d, (x + 40, 1105), "5-8", A(100), NAVY, "lm")
            stamp(img, "FALLING", W - 280, 1070, lt, R + 0.3, RED, 58, -6, fill=WHITE)

    elif sid == "start":
        title(d, 220, [[("It started ", "ink")], [("PERFECTLY.", ("box", NAVY))]], 110, a, dy)
        m = cut("lamb_b", 860)
        nice_sticker(img, m, W - m.width + 200 + slide(lt, 0.05, 500), H - m.height - 140, NAVY); d = ImageDraw.Draw(img)
        P = at("start", "Prescott") - 0.2
        if lt > P:
            x = 60 - slide(lt, P, 500)
            card(d, (x, 560, x + 470, 840), fill=WHITE, outline=NAVY)
            text(d, (x + 30, 610), "DALLAS'S SNAP #", M(26, 800), GREY, "lm")
            text(d, (x + 30, 730), "3", A(150), NAVY, "lm")
        T = at("start", "67-yard") - 0.2
        if lt > T:
            x = 60 - slide(lt, T, 500)
            card(d, (x, 890, x + 470, 1170), fill=NAVY, outline=NAVY)
            text(d, (x + 30, 940), "PRESCOTT TO LAMB", M(26, 800), (180, 195, 215), "lm")
            text(d, (x + 30, 1060), f"{count(lt, T, 0.6, 67)}-YD TD", A(110), WHITE, "lm")
        if lt > T + 0.4:
            pill(d, 70, 1230, "CeeDee Lamb · Cowboys", 36, fg=WHITE, bgc=INK)

    elif sid == "flags":
        title(d, 220, [[("Then the ", "ink"), ("FLAGS", ("box", FLAG))]], 120, a, dy)
        times = [at("flags", "Offside.", 1), at("flags", "Offside.", 2), at("flags", "Offside.", 3)]
        S7 = at("flags", "7") - 0.2
        pos = [(200, 560), (540, 540), (880, 560), (200, 800), (540, 780), (880, 800), (540, 1010)]
        starts = [times[0] - 0.15, times[1] - 0.15, times[2] - 0.15] + [S7 - 0.6 + i * 0.12 for i in range(4)]
        for i, ((x, y), st) in enumerate(zip(pos, starts)):
            flag(img, x, y, lt, st, 150, (-12 + i * 7))
        d = ImageDraw.Draw(img)
        if lt > times[0] - 0.1:
            n = sum(1 for s in starts if lt > s + 0.1)
            card(d, (W // 2 - 260, 1180, W // 2 + 260, 1380), fill=WHITE, outline=NAVY)
            text(d, (W // 2, 1225), "OFFSIDES · 1ST HALF", M(28, 800), GREY, "mm")
            text(d, (W // 2, 1315), str(n), A(110), RED if n == 7 else NAVY, "mm")
        F = at("flags", "fourth-and-goal") - 0.3
        if lt > F:
            pill(d, W // 2, 1405, "One came on 4th-and-goal", 40, fg=INK, bgc=FLAG, anchor="m")

    elif sid == "record":
        title(d, 220, [[("A ", "ink"), ("RECORD", ("box", RED))], [("nobody wants.", "ink")]], 110, a, dy)
        y = 560 + slide(lt, 0.1, -200)
        card(d, (60, y, W - 60, y + 560), fill=WHITE, outline=NAVY, width=8)
        M0 = at("record", "most") - 0.2
        if lt > M0:
            text(d, (W // 2, y + 90), "MOST OFFSIDE PENALTIES", M(40, 900), NAVY, "mm")
            text(d, (W // 2, y + 145), "BY A TEAM IN ONE HALF", M(40, 900), NAVY, "mm")
            punch(d, (W // 2, y + 310), "7", 260, lt, M0 + 0.1, RED)
        Y = at("record", "2001") - 0.3
        if lt > Y:
            text(d, (W // 2, y + 480), "since at least 2001 · per ESPN", M(34, 800), GREY, "mm")
        for i in range(3):
            flag(img, 160 + i * 380, 1320, lt, M0 + 0.3 + i * 0.12, 110, -20 + i * 18)

    elif sid == "run":
        title(d, 220, [[("SEATTLE ", "ink"), ("RAN", ("box", GREEN))], [("RIGHT THROUGH.", "ink")]], 110, a, dy)
        items = [("run", "30", "HALFTIME", "30-10"), ("run", "208", "RUSHING YARDS", "208"), ("run", "4", "RUSHING TDs", "4 of 4")]
        for i, (_, w, lab, val) in enumerate(items):
            st = at("run", w) - 0.25
            if lt < st: continue
            y = 560 + i * 260; x = 60 + slide(lt, st, -600)
            card(d, (x, y, W - 60, y + 220), fill=WHITE if i != 1 else SEANAVY, outline=SEANAVY)
            text(d, (x + 40, y + 110), lab, M(40, 900), GREY if i != 1 else (180, 195, 215), "lm")
            if i == 1:
                text(d, (W - 110, y + 110), str(count(lt, st, 0.7, 208)), A(130), (150, 220, 90), "rm")
            else:
                text(d, (W - 110, y + 110), val, A(120), GREEN if i == 2 else SEANAVY, "rm")
        if lt > at("run", "ground") - 0.2:
            pill(d, W // 2, 1380, "Every Seattle TD was a run", 40, fg=WHITE, bgc=GREEN, anchor="m")

    elif sid == "dak":
        title(d, 220, [[("And the ", "ink"), ("QB?", ("box", NAVY))]], 120, a, dy)
        I = at("dak", "2") - 0.2
        if lt > I:
            x = 60 - slide(lt, I, 500)
            card(d, (x, 480, x + 460, 820), fill=WHITE, outline=RED)
            text(d, (x + 230, 540), "INTERCEPTIONS", M(30, 800), GREY, "mm")
            punch(d, (x + 230, 690), "2", 200, lt, I + 0.05, RED)
        F = at("dak", "fumble") - 0.25
        if lt > F:
            x = 560 + slide(lt, F, 500)
            card(d, (x, 480, x + 460, 820), fill=WHITE, outline=RED)
            text(d, (x + 230, 540), "LOST FUMBLE", M(30, 800), GREY, "mm")
            punch(d, (x + 230, 690), "1", 200, lt, F + 0.05, RED)
        if lt > F + 0.2:
            stamp(img, "3 TURNOVERS", W // 2, 1000, lt, F + 0.25, RED, 90, -5, fill=WHITE)
            d = ImageDraw.Draw(img)
            pill(d, W // 2, 1180, "Dak Prescott · Cowboys", 38, fg=WHITE, bgc=INK, anchor="m")

    elif sid == "take":
        y = 220 + dy
        card(d, (60, y, W - 60, y + 760), fill=NAVY, outline=NAVY)
        text(d, (110, y + 80), "THE TAKE:", A(96), FLAG, "lm")
        f = A(68)
        lines = [("THIS ONE IS ON", 0.0), ("COACHING.", 0.0), ("SPEED? CAN'T TEACH IT.", at("take", "speed")),
                 ("SNAP COUNT? YOU CAN.", at("take", "teach", 2))]
        for i, (ln, st) in enumerate(lines):
            if lt > max(0.3, st - 0.2):
                text(d, (110, y + 200 + i * 100), ln, f, WHITE if i != 1 else (150, 220, 90), "lm")
        D = at("take", "discipline") - 0.4
        if lt > at("take", "talent") - 0.3:
            text(d, (110, y + 640), "NOT TALENT.", A(72), (200, 210, 225), "lm")
        stamp(img, "DISCIPLINE", W // 2, 1180, lt, D, RED, 100, -6, fill=WHITE)
        d = ImageDraw.Draw(img)
        for i in range(2):
            flag(img, 170 + i * 740, 1400, lt, D + 0.2 + i * 0.1, 120, -18 + i * 30)

    elif sid == "outro":
        title(d, 220, [[("Who's to ", "ink"), ("BLAME?", ("box", RED))]], 120, a, dy)
        polaroid(img, v, "lamb_a", W // 2, 820, 460, 520, -4, prog, back((lt - 0.1) / 0.35)); d = ImageDraw.Draw(img)
        if lt > at("outro", "coaches") - 0.2:
            pill(d, 290, 1190, "COACHES", 50, fg=WHITE, bgc=NAVY, anchor="m")
            pill(d, W - 290, 1190, "PLAYERS", 50, fg=INK, bgc=FLAG, anchor="m")
        if lt > at("outro", "Comment") - 0.2:
            text(d, (W // 2, 1330), "Comment below · Follow @sportssauce", M(32, 800), GREY, "mm")

    draw_credits(ImageDraw.Draw(img), sid)
