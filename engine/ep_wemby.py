"""Wemby vs Luka: Spurs erase 20-point deficit, eliminate Lakers from NBA Cup — light editorial style."""
import os, math, json as _json
import ss2
import ep_rodman2 as ed
import ep_fake3 as fk
HERE = os.path.dirname(os.path.abspath(__file__))
CREAM = (240, 237, 232); INK = (16, 16, 18); SILVER = (138, 141, 146); PURPLE = (85, 37, 130)
GOLD = (253, 185, 39); GREY = (118, 114, 108); WHITE = (255, 255, 255); LILAC = (240, 233, 250); RED = (214, 48, 49)
ss2.set_theme(style="light", bg1=CREAM, bg2=CREAM, dots=(214, 210, 202), card=WHITE, acc=INK,
              neg=RED, white=WHITE, grey=GREY, ink=INK, logo=GOLD, bar=INK, handle=INK,
              src=(136, 132, 124), credit_size=17, jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.2,
              font_head=f"{HERE}/fonts/Poppins-ExtraBold.ttf", font_body=f"{HERE}/fonts/Poppins-SemiBold.ttf")
from ss2 import *

NAME = "wemby"
DATE = ""
JERSEY = ""
SPEED = 1.12
SOURCE = "Sources: ESPN · AP · NBA.com"
fk.FOCUS.update({"castle": (0.48, 0.3), "l_smile": (0.5, 0.35), "w_cup": (0.55, 0.25), "w_close": (0.5, 0.3)})
title, sticker, card = ed.title, ed.sticker, ed.card
polaroid, stamp, count = fk.polaroid, fk.stamp, fk.count
GAP = {"hook": 0.3, "half": 0.25, "third": 0.3, "final": 0.3, "luka": 0.3, "mvp": 0.3}

SCENES = [
    ("hook",
     "The Lakers were up twenty on the Spurs. Then Victor Wembanyama woke up.",
     "The Lakers were up 20 on the Spurs. Then Victor Wembanyama woke up."),
    ("half",
     "In the first half, Luka Donchich had nineteen points. Wemby had just eight.",
     "In the first half, Luka Dončić had 19 points. Wemby had just 8."),
    ("third",
     "Then came the third quarter. San Antonio won it, thirty to fourteen.",
     "Then came the third quarter. San Antonio won it, 30 to 14."),
    ("final",
     "Wemby finished with twenty-five points, sixteen rebounds, four steals and two blocks. Stephon Castle added twenty-six, and the Spurs won, ninety-nine to ninety-six.",
     "Wemby finished with 25 points, 16 rebounds, 4 steals and 2 blocks. Stephon Castle added 26, and the Spurs won, 99 to 96."),
    ("luka",
     "Luka still dropped thirty-one. But he went one for thirteen from three, and the Lakers are out of the NBA Cup.",
     "Luka still dropped 31. But he went 1 for 13 from three, and the Lakers are out of the NBA Cup."),
    ("mvp",
     "These two are the top two on the NBA's MVP ladder. Round one goes to Wemby. Next for San Antonio, a Cup quarterfinal in Dallas.",
     "These two are the top two on the NBA's MVP ladder. Round one goes to Wemby. Next for San Antonio, a Cup quarterfinal in Dallas."),
    ("outro",
     "So who's your MVP right now? Luka, or Wemby? Comment below, and follow Sports Sauce for more.",
     "So who's your MVP right now? Luka, or Wemby? Comment below, and follow Sports Sauce for more."),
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


CUES = [("hook", "tick", at("hook", "20")), ("hook", "boom", at("hook", "Victor")), ("hook", "whoosh", at("hook", "Victor") - 0.25),
        ("half", "tick", at("half", "19")), ("half", "tick", at("half", "8.")),
        ("third", "riser", 0.0), ("third", "boom", at("third", "30")),
        ("final", "tick", at("final", "25")), ("final", "tick", at("final", "16")), ("final", "tick", at("final", "4")),
        ("final", "tick", at("final", "2")), ("final", "tick", at("final", "26,")), ("final", "crowd", at("final", "99") - 0.1),
        ("luka", "tick", at("luka", "31.")), ("luka", "tick", at("luka", "13")), ("luka", "boom", at("luka", "out")),
        ("mvp", "whoosh", 0.0), ("mvp", "boom", at("mvp", "Round")), ("mvp", "tick", at("mvp", "Next")),
        ("outro", "tick", at("outro", "Luka,")), ("outro", "tick", at("outro", "Wemby?"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["l_lak", "w_cup"], "half": ["l_lak", "w_close"], "third": [], "final": ["w_close", "castle"],
                "luka": ["l_lak"], "mvp": ["l_lak", "w_close"], "outro": ["l_smile", "w_cup"]}


def credit_line(sid): return ""


def draw_credits(d, sid):
    names = []
    for s in SCENE_PHOTOS.get(sid, []):
        c = PHOTO_CREDITS.get(s)
        if c and c not in names: names.append(c)
    if not names: return
    f = M(17, 600); col = ss2.TH["src"]
    text(d, (W // 2, H - 100), "Photos: " + " · ".join(names) + ", via Wikimedia Commons", f, col, "mm")


CUTFILE = {"w_cup": "_w_cup_cut2.png", "w_close": "_w_close_cut2.png", "l_lak": "_l_lak_cut.png"}
_cut = {}
def cut(slot, height):
    k = (slot, height)
    if k not in _cut:
        c = Image.open(f"{HERE}/photos_{NAME}/" + CUTFILE.get(slot, f"_{slot}_cut.png")).convert("RGBA")
        c = c.crop(c.getbbox())
        _cut[k] = c.resize((int(c.width * height / c.height), height), Image.LANCZOS)
    return _cut[k]


HEADBOX = {"l_lak": (0.27, 0.0, 0.46), "w_close": (0.2, 0.0, 0.6)}
def head(slot, size, ring=None):
    c = cut(slot, 900)
    fx, fy, fw = HEADBOX.get(slot, (0.05, 0.0, 0.9))
    w = int(c.width * fw); x0 = int(c.width * fx); y0 = int(c.height * fy)
    sq = c.crop((x0, y0, x0 + w, y0 + w)).resize((size, size), Image.LANCZOS)
    base = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    m = Image.new("L", (size, size), 0); ImageDraw.Draw(m).ellipse((0, 0, size - 1, size - 1), fill=255)
    bg = Image.new("RGBA", (size, size), (228, 224, 216, 255)); bg.alpha_composite(sq)
    base.paste(bg, (0, 0), m)
    if ring: ImageDraw.Draw(base).ellipse((2, 2, size - 3, size - 3), outline=ring, width=max(6, size // 30))
    return base


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        V = at("hook", "Victor") - 0.25
        if lt < V:
            title(d, 230, [[("Lakers up ", "ink"), ("20.", ("box", PURPLE))]], 104, a, dy)
            l = cut("l_lak", 860)
            sticker(img, l, 40 - slide(lt, 0.05), 1450 - l.height, PURPLE); d = ImageDraw.Draw(img)
            if lt > at("hook", "20") - 0.2:
                card(d, (W - 420, 620, W - 60, 840))
                text(d, (W - 390, 668), "1ST HALF", M(26, 700), GREY, "lm")
                punch(d, (W - 390, 770), "LAL +20", 76, lt, at("hook", "20") - 0.2, PURPLE, anchor="lm")
        else:
            title(d, 230, [[("Then ", "ink"), ("Wemby", ("box", INK))], [("woke up.", "ink")]], 104, 1.0, 0)
            w = cut("w_cup", 1000)
            sticker(img, w, W // 2 - w.width // 2 + slide(lt, V, 600), 1460 - w.height, SILVER); d = ImageDraw.Draw(img)
            if lt > V + 0.4:
                pill(d, W // 2, 1400, "Victor Wembanyama", 40, fg=WHITE, bgc=INK, anchor="m")

    elif sid == "half":
        title(d, 230, [[("First ", "ink"), ("half.", ("box", PURPLE))]], 104, a, dy)
        rows = [("l_lak", "LUKA DONČIĆ", 19, PURPLE, at("half", "19") - 0.4), ("w_close", "VICTOR WEMBANYAMA", 8, INK, at("half", "8.") - 0.4)]
        for i, (slot, nm, n, col, st) in enumerate(rows):
            if lt < st: continue
            y = 560 + i * 380; x0 = 60 + slide(lt, st, 300)
            card(d, (x0, y, W - 60, y + 330), fill=LILAC if col == PURPLE else WHITE, outline=col)
            img.paste(h := head(slot, 230, ring=col), (x0 + 30, y + 50), h); d = ImageDraw.Draw(img)
            text(d, (x0 + 300, y + 80), nm, M(30, 700), GREY, "lm")
            k = count(lt, st + 0.2, 0.8, n)
            text(d, (x0 + 300, y + 190), f"{k} PTS", A(110), col, "lm")
            bw = int((W - 120 - x0 - 300 - 40) * k / 19)
            d.rounded_rectangle((x0 + 300, y + 262, x0 + 300 + max(bw, 20), y + 290), 14, fill=col)
        if lt > at("half", "just") - 0.1:
            pill(d, W // 2, 1340, "Lakers led by as many as 20", 34, fg=INK, bgc=GOLD, anchor="m")

    elif sid == "third":
        title(d, 230, [[("3rd quarter:", "ink")], [("30–14.", ("box", INK))]], 104, a, dy)
        cols = ["Q1", "Q2", "Q3", "Q4", "T"]
        rows = [("LAL", [27, 27, 14, 28, 96], PURPLE), ("SAS", [14, 24, 30, 31, 99], INK)]
        x0, y0 = 60, 600
        card(d, (x0, y0, W - 60, y0 + 420))
        cw = (W - 120 - 200) // 5
        reveal = at("third", "30") - 0.3
        hx = x0 + 200 + 2 * cw
        if lt > reveal:
            k = ease((lt - reveal) / 0.3)
            d.rounded_rectangle((hx + 6, y0 + 16, hx + cw - 6, y0 + 404), 22, fill=GOLD if k > 0.5 else (250, 230, 180))
        for j, c in enumerate(cols):
            text(d, (x0 + 200 + j * cw + cw // 2, y0 + 70), c, M(30, 700), GREY, "mm")
        for i, (tm, vals, col) in enumerate(rows):
            y = y0 + 190 + i * 150
            text(d, (x0 + 40, y), tm, A(64), col, "lm")
            for j, val in enumerate(vals):
                show = j < 2 or (j == 2 and lt > reveal) or (j > 2 and lt > at("third", "14") + 0.6)
                if show:
                    text(d, (x0 + 200 + j * cw + cw // 2, y), str(val), A(64 if j != 2 else 78), col, "mm")
        if lt > reveal + 0.2:
            pill(d, W // 2, 1110, "Spurs win the 3rd by 16", 40, fg=WHITE, bgc=INK, anchor="m")

    elif sid == "final":
        title(d, 230, [[("Wemby's ", "ink"), ("line.", ("box", INK))]], 104, a, dy)
        w = cut("w_close", 900)
        sticker(img, w, W - w.width + 160, 1240 - w.height + 60, SILVER); d = ImageDraw.Draw(img)
        stats = [("25", "PTS", "25"), ("16", "REB", "16"), ("4", "STL", "4"), ("2", "BLK", "2")]
        for i, (val, lab, key) in enumerate(stats):
            st = at("final", key, 1) - 0.2 if key not in ("4", "2") else at("final", key + " ", 1) - 0.2
            if key == "4": st = at("final", "steals") - 0.5
            if key == "2": st = at("final", "blocks") - 0.5
            if lt < st: continue
            cx = 60 + (i % 2) * 270; cy = 480 + (i // 2) * 290
            x0 = cx - slide(lt, st, 400)
            card(d, (x0, cy, x0 + 250, cy + 260))
            punch(d, (x0 + 125, cy + 120), val, 120, lt, st, INK, anchor="mm")
            text(d, (x0 + 125, cy + 215), lab, M(32, 800), GREY, "mm")
        C = at("final", "Castle") - 0.4
        if lt > C:
            polaroid(img, v, "castle", 830, 1010, 240, 240, 5, prog, back((lt - C) / 0.35)); d = ImageDraw.Draw(img)
            pill(d, 690, 1190, "Castle: 26 PTS", 30, fg=INK, bgc=GOLD)
        F = at("final", "99") - 0.3
        if lt > F:
            y = 1260 + slide(lt, F, -150)
            card(d, (60, y, W - 60, y + 160), fill=INK, outline=INK)
            text(d, (110, y + 80), "SAS", A(56), WHITE, "lm"); text(d, (W - 110, y + 80), "LAL", A(56), (200, 180, 230), "rm")
            text(d, (W // 2, y + 82), "99 – 96", A(88), GOLD, "mm")
            text(d, (W // 2, y + 22), "FINAL", M(20, 800), (190, 190, 190), "mm")

    elif sid == "luka":
        title(d, 230, [[("Luka: ", "ink"), ("31.", ("box", PURPLE))], [("But…", "ink")]], 104, a, dy)
        l = cut("l_lak", 860)
        sticker(img, l, -60, 1450 - l.height, PURPLE); d = ImageDraw.Draw(img)
        rows = [("POINTS", "31", at("luka", "31.") - 0.3, PURPLE), ("FROM THREE", "1/13", at("luka", "13") - 0.5, RED)]
        for i, (lab, val, st, col) in enumerate(rows):
            if lt < st: continue
            y = 600 + i * 270; x0 = W - 470 + slide(lt, st, 500)
            card(d, (x0, y, x0 + 410, y + 240))
            text(d, (x0 + 34, y + 50), lab, M(28, 700), GREY, "lm")
            if val == "31": text(d, (x0 + 34, y + 150), str(count(lt, st, 0.8, 31)), A(120), col, "lm")
            else: punch(d, (x0 + 34, y + 150), val, 120, lt, st, col, anchor="lm")
        stamp(img, "OUT OF THE CUP", 640, 1240, lt, at("luka", "out") - 0.1, RED, 60, -7, fill=WHITE)

    elif sid == "mvp":
        title(d, 230, [[("MVP race:", "ink")], [("#1 vs #2.", ("box", GOLD))]], 104, a, dy)
        for i, (slot, nm, col) in enumerate([("l_lak", "LUKA", PURPLE), ("w_close", "WEMBY", INK)]):
            st = 0.15 + i * 0.25
            if lt < st: continue
            cx = 290 + i * 500; s = 380
            hh = head(slot, s, ring=col); x = cx - s // 2 + (-1 if i == 0 else 1) * slide(lt, st, 400)
            img.paste(hh, (x, 560), hh); d = ImageDraw.Draw(img)
            pill(d, cx, 980, nm, 44, fg=WHITE, bgc=col, anchor="m")
        R = at("mvp", "Round")
        if lt > R - 0.1:
            card(d, (60, 1060, W - 60, 1210), fill=INK, outline=INK)
            text(d, (W // 2, 1100), "ROUND 1", M(28, 800), (190, 190, 190), "mm")
            punch(d, (W // 2, 1165), "WEMBY", 72, lt, R - 0.1, GOLD, anchor="mm")
            if lt > R:
                d.ellipse((790 - 205, 545, 790 + 205, 955), outline=GOLD, width=12)
        if lt > at("mvp", "Next") - 0.2:
            pill(d, W // 2, 1290, "Next: Cup quarterfinal in Dallas", 34, fg=INK, bgc=GOLD, anchor="m")

    elif sid == "outro":
        title(d, 230, [[("Your MVP", "ink")], [("right now?", ("box", INK))]], 104, a, dy)
        polaroid(img, v, "l_smile", 290, 820, 380, 460, -6, prog, back((lt - 0.1) / 0.35))
        polaroid(img, v, "w_cup", 790, 820, 380, 460, 6, prog, back((lt - 0.3) / 0.35)); d = ImageDraw.Draw(img)
        if lt > at("outro", "Luka,") - 0.2:
            pill(d, 290, 1150, "LUKA", 48, fg=WHITE, bgc=PURPLE, anchor="m")
        if lt > at("outro", "Wemby?") - 0.2:
            pill(d, 790, 1150, "WEMBY", 48, fg=WHITE, bgc=INK, anchor="m")
        if lt > 0.5:
            d.ellipse((W // 2 - 60, 760, W // 2 + 60, 880), fill=GOLD, outline=WHITE, width=8)
            text(d, (W // 2, 822), "VS", A(52), INK, "mm")
        if lt > at("outro", "Comment") - 0.2:
            text(d, (W // 2, 1300), "Comment Luka or Wemby · Follow @sportssauce", M(30, 700), GREY, "mm")

    draw_credits(ImageDraw.Draw(img), sid)
