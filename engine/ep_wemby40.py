"""Wemby 40-10-7 as Spurs beat Celtics 126-105 — light editorial style."""
import os, json as _json
import ss2
import ep_rodman2 as ed
import ep_fake3 as fk
from cutouts import load_cut, nice_sticker
HERE = os.path.dirname(os.path.abspath(__file__))
CREAM = (240, 237, 232); INK = (16, 16, 18); SILVER = (138, 141, 146); GREEN = (0, 122, 51)
GOLD = (253, 185, 39); GREY = (118, 114, 108); WHITE = (255, 255, 255); MINT = (226, 242, 232); RED = (214, 48, 49)
ss2.set_theme(style="light", bg1=CREAM, bg2=CREAM, dots=(214, 210, 202), card=WHITE, acc=INK,
              neg=RED, white=WHITE, grey=GREY, ink=INK, logo=GOLD, bar=INK, handle=INK,
              src=(136, 132, 124), credit_size=17, jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.2,
              font_head=f"{HERE}/fonts/Poppins-ExtraBold.ttf", font_body=f"{HERE}/fonts/Poppins-SemiBold.ttf")
from ss2 import *

NAME = "wemby40"
DATE = ""
JERSEY = ""
SPEED = 1.12
SOURCE = "Sources: AP · NBC Sports Boston · SI"
fk.FOCUS.update({"w_cup": (0.55, 0.25), "w_close": (0.5, 0.3), "tatum_a": (0.5, 0.3), "tatum_b": (0.5, 0.3)})
title, card = ed.title, ed.card
polaroid, stamp, count = fk.polaroid, fk.stamp, fk.count
GAP = {"hook": 0.3, "line": 0.25, "shoot": 0.3, "final": 0.3, "fake": 0.3, "tatum": 0.3}

SCENES = [
    ("hook",
     "Victor Wembanyama just dropped forty on the Boston Celtics.",
     "Victor Wembanyama just dropped 40 on the Boston Celtics."),
    ("line",
     "Forty points, ten rebounds and seven blocks, in only thirty-one minutes.",
     "40 points, 10 rebounds and 7 blocks, in only 31 minutes."),
    ("shoot",
     "He shot thirteen for twenty-three from the field, and thirteen for fifteen at the line.",
     "He shot 13 for 23 from the field, and 13 for 15 at the line."),
    ("final",
     "The Spurs won, one twenty-six to one oh five. At seventeen and four, they have the best record in the NBA.",
     "The Spurs won, 126 to 105. At 17 and 4, they have the best record in the NBA."),
    ("fake",
     "Here's the wild part. Wemby has four career games with forty points, ten rebounds and five blocks. All four came this season.",
     "Here's the wild part. Wemby has 4 career games with 40 points, 10 rebounds and 5 blocks. All 4 came this season."),
    ("tatum",
     "Jayson Tatum had twenty-three points, seven rebounds and seven assists. But Boston has now lost six of its last seven.",
     "Jayson Tatum had 23 points, 7 rebounds and 7 assists. But Boston has now lost 6 of its last 7."),
    ("outro",
     "Can anyone stop Wemby this season? Comment below, and follow Sports Sauce for more.",
     "Can anyone stop Wemby this season? Comment below, and follow Sports Sauce for more."),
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


CUES = [("hook", "whoosh", 0.0), ("hook", "boom", at("hook", "40")),
        ("line", "tick", at("line", "40")), ("line", "tick", at("line", "10")), ("line", "tick", at("line", "7")),
        ("line", "tick", at("line", "31")),
        ("shoot", "tick", at("shoot", "13")), ("shoot", "tick", at("shoot", "13", 2)),
        ("final", "crowd", at("final", "126") - 0.1), ("final", "boom", at("final", "best")),
        ("fake", "riser", 0.0), ("fake", "tick", at("fake", "4")), ("fake", "boom", at("fake", "All")),
        ("tatum", "tick", at("tatum", "23")), ("tatum", "boom", at("tatum", "lost")),
        ("outro", "whoosh", 0.0), ("outro", "tick", at("outro", "Comment"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["w_cup"], "line": ["w_close"], "shoot": [], "final": ["w_close"], "fake": [],
                "tatum": ["tatum_a"], "outro": ["w_cup"]}


def credit_line(sid): return ""


def draw_credits(d, sid):
    names = []
    for s in SCENE_PHOTOS.get(sid, []):
        c = PHOTO_CREDITS.get(s)
        if c and c not in names: names.append(c)
    if not names: return
    text(d, (W // 2, H - 100), "Photos: " + " · ".join(names) + ", via Wikimedia Commons", M(17, 600), ss2.TH["src"], "mm")


CUTFILE = {"w_cup": "_w_cup_cut2.png", "w_close": "_w_close_cut2.png", "tatum_a": "_tatum_a_cut2.png", "tatum_b": "_tatum_b_cut.png"}
def cut(slot, height):
    return load_cut(f"{HERE}/photos_{NAME}/" + CUTFILE[slot], height)


def stk(img, layer, x, y, shadow):
    if img.mode == "RGBA": return nice_sticker(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); nice_sticker(c, layer, x, y, shadow); img.paste(c, (0, 0), c)


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        title(d, 230, [[("Wemby ", "ink"), ("dropped", "ink")], [("40 ", ("box", INK)), ("on Boston.", "ink")]], 100, a, dy)
        w = cut("w_cup", 1060)
        stk(img, w, W // 2 - w.width // 2 + slide(lt, 0.05, 600), H - 320 - w.height + 60, SILVER); d = ImageDraw.Draw(img)
        if lt > at("hook", "Boston") - 0.2:
            pill(d, W // 2, 1340, "Spurs vs Celtics", 40, fg=WHITE, bgc=GREEN, anchor="m")

    elif sid == "line":
        title(d, 230, [[("The ", "ink"), ("line.", ("box", INK))]], 104, a, dy)
        w = cut("w_close", 1000)
        stk(img, w, W - w.width + 180, 1640 - w.height, SILVER); d = ImageDraw.Draw(img)
        stats = [("40", "PTS", at("line", "40") - 0.2), ("10", "REB", at("line", "10") - 0.2), ("7", "BLK", at("line", "7") - 0.2)]
        for i, (val, lab, st) in enumerate(stats):
            if lt < st: continue
            y = 450 + i * 300; x0 = 60 - slide(lt, st, 400)
            card(d, (x0, y, x0 + 400, y + 260))
            punch(d, (x0 + 200, y + 115), val, 130, lt, st, INK, anchor="mm")
            text(d, (x0 + 200, y + 215), lab, M(34, 800), GREY, "mm")
        if lt > at("line", "31") - 0.3:
            pill(d, 260, 1400, "in 31 MIN", 44, fg=INK, bgc=GOLD, anchor="m")

    elif sid == "shoot":
        title(d, 230, [[("Bucket ", "ink"), ("after", "ink")], [("bucket.", ("box", INK))]], 104, a, dy)
        rows = [("FIELD GOALS", 13, 23, at("shoot", "13") - 0.2), ("FREE THROWS", 13, 15, at("shoot", "13", 2) - 0.2)]
        for i, (lab, mk, att, st) in enumerate(rows):
            if lt < st: continue
            y = 620 + i * 400; x0 = 60 + slide(lt, st, 300)
            card(d, (x0, y, W - 60, y + 340))
            text(d, (x0 + 50, y + 70), lab, M(32, 800), GREY, "lm")
            k = count(lt, st + 0.1, 0.7, mk)
            text(d, (x0 + 50, y + 175), f"{k}/{att}", A(120), INK, "lm")
            pct = round(100 * mk / att)
            text(d, (W - 110, y + 175), f"{pct}%", A(80), GREEN if False else SILVER, "rm")
            bw = int((W - 120 - x0 - 100) * (k / att))
            d.rounded_rectangle((x0 + 50, y + 265, x0 + 50 + (W - 120 - x0 - 100), y + 295), 15, fill=(228, 224, 216))
            d.rounded_rectangle((x0 + 50, y + 265, x0 + 50 + max(bw, 30), y + 295), 15, fill=INK)

    elif sid == "final":
        title(d, 230, [[("Spurs ", "ink"), ("win.", ("box", INK))]], 104, a, dy)
        F = at("final", "126") - 0.3
        if lt > F:
            y = 470 + slide(lt, F, -150)
            card(d, (60, y, W - 60, y + 220), fill=INK, outline=INK)
            text(d, (W // 2, y + 36), "FINAL", M(24, 800), (190, 190, 190), "mm")
            text(d, (120, y + 125), "SAS", A(64), WHITE, "lm"); text(d, (W - 120, y + 125), "BOS", A(64), (150, 210, 170), "rm")
            text(d, (W // 2, y + 125), "126 – 105", A(96), GOLD, "mm")
        R = at("final", "17") - 0.3
        if lt > R:
            card(d, (60, 760, 620, 1180))
            text(d, (340, 830), "RECORD", M(32, 800), GREY, "mm")
            punch(d, (340, 990), "17–4", 150, lt, R, INK, anchor="mm")
            w = cut("w_close", 760)
            stk(img, w, W - w.width + 140, 1500 - w.height, SILVER); d = ImageDraw.Draw(img)
        stamp(img, "BEST IN THE NBA", W // 2, 1300, lt, at("final", "best") - 0.1, INK, 64, -6, fill=GOLD)

    elif sid == "fake":
        title(d, 230, [[("40 pts · 10 reb", "ink")], [("· 5 blk games", ("box", INK))]], 88, a, dy)
        S = at("fake", "4") - 0.3
        if lt > S:
            card(d, (60, 560, W - 60, 900))
            text(d, (W // 2, 620), "CAREER GAMES", M(32, 800), GREY, "mm")
            for i in range(4):
                st = S + 0.15 * i
                if lt < st: continue
                cx = 200 + i * 227
                r = int(80 * min(1.0, back((lt - st) / 0.25)))
                d.ellipse((cx - r, 770 - r, cx + r, 770 + r), fill=INK)
                text(d, (cx, 772), str(i + 1), A(80), GOLD, "mm")
        A4 = at("fake", "All") - 0.1
        if lt > A4:
            card(d, (60, 960, W - 60, 1200), fill=GOLD, outline=INK)
            text(d, (W // 2, 1030), "ALL 4 CAME", M(40, 800), INK, "mm")
            punch(d, (W // 2, 1125), "THIS SEASON", 90, lt, A4, INK, anchor="mm")
        if lt > A4 + 0.6:
            stamp(img, "WILD", W // 2, 1340, lt, A4 + 0.6, RED, 80, -8, fill=WHITE)

    elif sid == "tatum":
        title(d, 230, [[("Tatum ", "ink"), ("tried.", ("box", GREEN))]], 104, a, dy)
        t = cut("tatum_a", 960)
        stk(img, t, -80, 1500 - t.height, GREEN); d = ImageDraw.Draw(img)
        rows = [("POINTS", "23", at("tatum", "23") - 0.2), ("REBOUNDS", "7", at("tatum", "7") - 0.2), ("ASSISTS", "7", at("tatum", "7", 2) - 0.2)]
        for i, (lab, val, st) in enumerate(rows):
            if lt < st: continue
            y = 450 + i * 230; x0 = W - 440 + slide(lt, st, 500)
            card(d, (x0, y, x0 + 380, y + 200), fill=MINT, outline=GREEN)
            text(d, (x0 + 30, y + 50), lab, M(26, 800), GREY, "lm")
            punch(d, (x0 + 30, y + 130), val, 100, lt, st, GREEN, anchor="lm")
        stamp(img, "LOST 6 OF 7", 700, 1260, lt, at("tatum", "lost") - 0.1, RED, 70, -7, fill=WHITE)

    elif sid == "outro":
        title(d, 230, [[("Can anyone", "ink")], [("stop Wemby?", ("box", INK))]], 104, a, dy)
        polaroid(img, v, "w_cup", W // 2, 840, 520, 600, -4, prog, back((lt - 0.1) / 0.35)); d = ImageDraw.Draw(img)
        if lt > at("outro", "Comment") - 0.2:
            pill(d, W // 2, 1260, "Comment below", 44, fg=WHITE, bgc=INK, anchor="m")
            text(d, (W // 2, 1360), "Follow @sportssauce", M(32, 700), GREY, "mm")

    draw_credits(ImageDraw.Draw(img), sid)
