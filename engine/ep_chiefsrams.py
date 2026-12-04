"""Chiefs 17, Rams 10 (TNF) — news reaction format: light gold bg in Chiefs red/gold, Anton + Montserrat, THE TAKE card."""
import os, math, json as _json
import ss2
import ep_fake3 as fk
HERE = os.path.dirname(os.path.abspath(__file__))
BG = (255, 247, 228); INK = (22, 16, 14); RED = (227, 24, 55); GOLD = (255, 184, 28); WHITE = (255, 255, 255)
GREY = (120, 108, 92); RAMS = (0, 53, 148); SOFT = (255, 236, 196)
ss2.set_theme(style="light", bg1=BG, bg2=BG, dots=(240, 222, 180), card=WHITE, acc=RED,
              neg=RED, white=WHITE, grey=GREY, ink=INK, logo=GOLD, bar=RED, handle=RED,
              src=(140, 126, 104), credit_size=17, font_head=f"{HERE}/fonts/Anton.ttf", font_body=f"{HERE}/fonts/Montserrat.ttf", jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.22)
from ss2 import *
from cutouts import load_cut, nice_sticker as _ns
def nice_sticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return _ns(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); _ns(c, layer, x, y, shadow); img.paste(c, (0, 0), c)

NAME = "chiefsrams"
DATE = ""
JERSEY = ""
SPEED = 1.22
SOURCE = "Sources: AP · ESPN · FOX Sports · Sky Sports"
fk.FOCUS.update({"garrett_a": (0.42, 0.3), "mahomes_b": (0.5, 0.3), "kelce_a": (0.5, 0.25)})
polaroid, stamp, count = fk.polaroid, fk.stamp, fk.count
GAP = {"hook": 0.3, "score": 0.25, "mahomes": 0.25, "defense": 0.3, "clutch": 0.3, "tucker": 0.25, "garrett": 0.3, "take": 0.35}

SCENES = [
    ("hook",
     "Patrick Mahomes threw two picks. The Chiefs still won.",
     "Patrick Mahomes threw two picks. The Chiefs still won."),
    ("score",
     "Kansas City beat the Rams seventeen to ten on Thursday night, moving to nine and three, and snapping L.A.'s five-game win streak.",
     "Kansas City beat the Rams 17 to 10 on Thursday night, moving to 9-3, and snapping L.A.'s five-game win streak."),
    ("mahomes",
     "Mahomes had three hundred fifteen yards. But the picks kept L.A. in it.",
     "Mahomes had 315 yards. But the picks kept L.A. in it."),
    ("defense",
     "So the defense took over. The Rams scored just three points after halftime, and Stafford threw for only one hundred twenty-six yards.",
     "So the defense took over. The Rams scored just 3 points after halftime, and Stafford threw for only 126 yards."),
    ("clutch",
     "Then Kenneth Walker's go-ahead touchdown, a Travis Kelce two-point catch, and a Chris Jones fourth-down sack to seal it.",
     "Then Kenneth Walker's go-ahead touchdown, a Travis Kelce two-point catch, and a Chris Jones fourth-down sack to seal it."),
    ("tucker",
     "And Justin Tucker went three for four on field goals in his Chiefs debut.",
     "And Justin Tucker went 3 for 4 on field goals in his Chiefs debut."),
    ("garrett",
     "Bad news for L.A.: Myles Garrett left with a hamstring injury.",
     "Bad news for L.A.: Myles Garrett left with a hamstring injury."),
    ("take",
     "The take: this Chiefs team doesn't need a perfect Mahomes anymore. And that should scare the A F C.",
     "The take: this Chiefs team doesn't need a perfect Mahomes anymore. And that should scare the AFC."),
    ("outro",
     "So, are the Chiefs the A F C team to beat? Comment below, and follow Sports Sauce.",
     "So, are the Chiefs the AFC team to beat? Comment below, and follow Sports Sauce."),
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


CUES = [("hook", "tick", at("hook", "two")), ("hook", "boom", at("hook", "still")),
        ("score", "whoosh", 0.0), ("score", "boom", at("score", "17")), ("score", "tick", at("score", "9-3")), ("score", "boom", at("score", "snapping")),
        ("mahomes", "tick", at("mahomes", "315")), ("mahomes", "boom", at("mahomes", "picks")),
        ("defense", "riser", 0.0), ("defense", "boom", at("defense", "3")), ("defense", "tick", at("defense", "126")),
        ("clutch", "tick", at("clutch", "Walker")), ("clutch", "tick", at("clutch", "Kelce")), ("clutch", "crowd", at("clutch", "sealed") - 0.1),
        ("tucker", "whoosh", 0.0), ("tucker", "boom", at("tucker", "3")),
        ("garrett", "tick", at("garrett", "Garrett")), ("garrett", "boom", at("garrett", "hamstring")),
        ("take", "boom", 0.15), ("take", "tick", 1.0), ("take", "tick", 1.6), ("take", "tick", 2.2),
        ("outro", "tick", at("outro", "Chiefs"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["mahomes_c"], "score": [], "mahomes": ["mahomes_b"], "defense": [], "clutch": ["kelce_b"],
                "tucker": [], "garrett": ["garrett_a"], "take": ["mahomes_c"], "outro": ["mahomes_b", "kelce_a"]}


def credit_line(sid): return ""


def draw_credits(d, sid):
    names = []
    for s in SCENE_PHOTOS.get(sid, []):
        c = PHOTO_CREDITS.get(s)
        if c and c not in names: names.append(c)
    if not names: return
    text(d, (W // 2, H - 100), "Photos: " + " · ".join(names) + ", via Wikimedia Commons", M(17, 600), ss2.TH["src"], "mm")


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
    d.rounded_rectangle((box[0] + 10, box[1] + 12, box[2] + 10, box[3] + 12), r, fill=(232, 214, 176))
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        title(d, 220, [[("2 PICKS.", ("box", RED))]], 150, a, dy)
        S = at("hook", "still") - 0.15
        m = cut("mahomes_c", 1020)
        nice_sticker(img, m, W - m.width + 40 + slide(lt, 0.05, 500), 1480 - m.height, RED); d = ImageDraw.Draw(img)
        if lt > S:
            title(d, 420, [[("STILL A ", "ink"), ("W.", ("box", GOLD))]], 150, 1.0, 0)
        if lt > 0.4:
            pill(d, 70, 1360, "Patrick Mahomes", 38, fg=WHITE, bgc=INK)

    elif sid == "score":
        title(d, 220, [[("FINAL ", "ink"), ("in L.A.", ("box", RED))]], 110, a, dy)
        y = 500 + slide(lt, 0.1, -200)
        card(d, (60, y, W - 60, y + 380), fill=INK, outline=INK)
        text(d, (W // 2, y + 50), "THURSDAY NIGHT FOOTBALL · FINAL", M(26, 800), (200, 190, 170), "mm")
        S = at("score", "17") - 0.2
        text(d, (230, y + 130), "CHIEFS", M(40, 900), GOLD, "mm"); text(d, (W - 230, y + 130), "RAMS", M(40, 900), (170, 190, 230), "mm")
        if lt > S:
            punch(d, (230, y + 260), "17", 170, lt, S, WHITE)
            punch(d, (W - 230, y + 260), "10", 170, lt, S + 0.15, (170, 170, 170))
            text(d, (W // 2, y + 260), "–", A(120), (120, 120, 120), "mm")
        R = at("score", "9-3") - 0.25
        if lt > R:
            x = 60 - slide(lt, R, 500)
            card(d, (x, 980, x + 440, 1180), fill=SOFT, outline=RED)
            text(d, (x + 30, 1025), "CHIEFS NOW", M(26, 800), GREY, "lm")
            punch(d, (x + 30, 1115), "9-3", 100, lt, R, RED, anchor="lm")
        X = at("score", "snapping") - 0.1
        if lt > X:
            card(d, (540, 980, W - 60, 1180), fill=WHITE, outline=RAMS)
            text(d, (570, 1025), "RAMS' WIN STREAK", M(26, 800), GREY, "lm")
            text(d, (570, 1115), "5 GAMES", A(80), RAMS, "lm")
            stamp(img, "OVER", 800, 1250, lt, X + 0.25, RED, 64, -8, fill=WHITE)

    elif sid == "mahomes":
        title(d, 220, [[("Mahomes' ", "ink"), ("night.", ("box", RED))]], 110, a, dy)
        m = cut("mahomes_b", 820)
        nice_sticker(img, m, -40 - slide(lt, 0.05, 500), 1460 - m.height, GOLD); d = ImageDraw.Draw(img)
        rows = [("PASS YARDS", "315", INK, at("mahomes", "315") - 0.3), ("INTERCEPTIONS", "2", RED, at("mahomes", "picks") - 0.3)]
        for i, (lab, val, col, st) in enumerate(rows):
            if lt < st: continue
            y = 520 + i * 300; x0 = W - 470 + slide(lt, st, 500)
            card(d, (x0, y, x0 + 410, y + 250), outline=col)
            text(d, (x0 + 34, y + 55), lab, M(28, 800), GREY, "lm")
            if val == "315": text(d, (x0 + 34, y + 160), str(count(lt, st, 0.8, 315)), A(130), col, "lm")
            else: punch(d, (x0 + 34, y + 160), val, 130, lt, st, col, anchor="lm")
        if lt > at("mahomes", "kept") - 0.2:
            pill(d, W - 450, 1150, "Kept LA in it", 36, fg=WHITE, bgc=RED)

    elif sid == "defense":
        title(d, 220, [[("Defense ", "ink"), ("took over.", ("box", INK))]], 110, a, dy)
        T = at("defense", "3") - 0.3
        if lt > T:
            card(d, (60, 480, W - 60, 900), fill=WHITE, outline=RED)
            text(d, (W // 2, 540), "RAMS POINTS AFTER HALFTIME", M(30, 800), GREY, "mm")
            punch(d, (W // 2, 720), "3", 260, lt, T, RED)
            # quarter strip
            qs = [("Q1", "0"), ("Q2", "7"), ("Q3", "3"), ("Q4", "0")]
            for j, (q, s) in enumerate(qs):
                cx = 200 + j * 227
                col = RED if j >= 2 else (190, 180, 160)
                text(d, (cx, 845), f"{q}: {s}", M(30, 900), col, "mm")
        S = at("defense", "126") - 0.4
        if lt > S:
            x = 60 + slide(lt, S, 600)
            card(d, (x, 980, W - 60 + (x - 60), 1220), fill=SOFT, outline=RAMS)
            text(d, (x + 40, 1040), "MATTHEW STAFFORD · PASS YARDS", M(28, 800), GREY, "lm")
            text(d, (x + 40, 1145), str(count(lt, S, 0.8, 126)), A(120), RAMS, "lm")
            text(d, (x + 330, 1150), "only", M(40, 800), GREY, "lm")

    elif sid == "clutch":
        title(d, 220, [[("How KC ", "ink"), ("closed it.", ("box", RED))]], 110, a, dy)
        k = cut("kelce_b", 760)
        nice_sticker(img, k, W - k.width + 60, 1460 - k.height, RED); d = ImageDraw.Draw(img)
        steps = [("1", "Kenneth Walker", "go-ahead TD run", at("clutch", "Walker") - 0.3),
                 ("2", "Travis Kelce", "2-point catch", at("clutch", "Kelce") - 0.3),
                 ("3", "Chris Jones", "4th-down sack", at("clutch", "Jones") - 0.3)]
        for i, (n, who, what, st) in enumerate(steps):
            if lt < st: continue
            y = 480 + i * 230; x0 = 60 - slide(lt, st, 600)
            card(d, (x0, y, x0 + 600, y + 190), fill=WHITE, outline=INK)
            d.ellipse((x0 + 26, y + 45, x0 + 126, y + 145), fill=GOLD if i != 1 else RED)
            text(d, (x0 + 76, y + 97), n, A(62), WHITE if i == 1 else INK, "mm")
            text(d, (x0 + 150, y + 68), who.upper(), M(30, 900), INK, "lm")
            text(d, (x0 + 150, y + 125), what, M(34, 700), RED, "lm")
        if lt > at("clutch", "Kelce"):
            pill(d, W - 380, 1300, "Travis Kelce", 32, fg=WHITE, bgc=INK)

    elif sid == "tucker":
        title(d, 220, [[("Oh, and…", "ink")]], 110, a, dy)
        y = 470 + slide(lt, 0.1, -200)
        card(d, (60, y, W - 60, y + 560), fill=WHITE, outline=GOLD, width=8)
        text(d, (W // 2, y + 70), "JUSTIN TUCKER", A(80), INK, "mm")
        text(d, (W // 2, y + 140), "CHIEFS DEBUT", M(32, 900), GREY, "mm")
        F = at("tucker", "3") - 0.25
        if lt > F:
            punch(d, (W // 2, y + 320), "3/4", 220, lt, F, RED)
            text(d, (W // 2, y + 480), "FIELD GOALS", M(40, 900), INK, "mm")
        # goalpost doodle
        gx, gy = W // 2, 1180
        if lt > 0.3:
            d.line((gx, gy + 160, gx, gy + 70), fill=GOLD, width=14)
            d.line((gx - 130, gy + 70, gx + 130, gy + 70), fill=GOLD, width=14)
            d.line((gx - 130, gy + 70, gx - 130, gy - 40), fill=GOLD, width=14)
            d.line((gx + 130, gy + 70, gx + 130, gy - 40), fill=GOLD, width=14)

    elif sid == "garrett":
        title(d, 220, [[("Bad news ", "ink"), ("for L.A.", ("box", RAMS))]], 110, a, dy)
        polaroid(img, v, "garrett_a", W // 2, 820, 600, 600, -4, prog, back((lt - 0.1) / 0.35)); d = ImageDraw.Draw(img)
        if lt > at("garrett", "Garrett") - 0.2:
            pill(d, W // 2, 1180, "Myles Garrett · Rams", 40, fg=WHITE, bgc=RAMS, anchor="m")
        stamp(img, "HAMSTRING", W // 2, 1340, lt, at("garrett", "hamstring") - 0.15, RED, 64, -6, fill=WHITE)

    elif sid == "take":
        m = cut("mahomes_c", 760)
        nice_sticker(img, m, W - m.width + 80, 1470 - m.height, GOLD); d = ImageDraw.Draw(img)
        y = 220 + dy
        card(d, (60, y, W - 60, y + 560), fill=RED, outline=RED)
        text(d, (110, y + 80), "THE TAKE:", A(96), GOLD, "lm")
        f = A(78)
        for i, ln in enumerate(["KC DOESN'T NEED", "A PERFECT", "MAHOMES ANYMORE."]):
            text(d, (110, y + 210 + i * 100), ln, f, WHITE, "lm")
        rows = [("2 INT", 0.9), ("315 YDS", 1.5), ("STILL A W", 2.1)]
        for i, (s, t0) in enumerate(rows):
            if lt < t0: continue
            pill(d, 70 - slide(lt, t0, 300), 860 + i * 120, s, 44, fg=INK if i < 2 else WHITE, bgc=GOLD if i < 2 else INK)
        if lt > at("take", "scare") - 0.2:
            text(d, (80, 1280), "…that should scare the AFC.", M(38, 900), RED, "lm")

    elif sid == "outro":
        title(d, 220, [[("AFC team", "ink")], [("to beat?", ("box", RED))]], 110, a, dy)
        polaroid(img, v, "mahomes_b", 300, 880, 380, 450, -6, prog, back((lt - 0.1) / 0.35))
        polaroid(img, v, "kelce_a", 780, 880, 380, 450, 6, prog, back((lt - 0.3) / 0.35)); d = ImageDraw.Draw(img)
        if lt > 0.6:
            pill(d, 300, 1180, "YES", 48, fg=WHITE, bgc=RED, anchor="m")
            pill(d, 780, 1180, "NOT YET", 48, fg=INK, bgc=GOLD, anchor="m")
        if lt > at("outro", "Comment") - 0.2:
            text(d, (W // 2, 1340), "Comment below · Follow @sportssauce", M(32, 800), GREY, "mm")

    draw_credits(ImageDraw.Draw(img), sid)
