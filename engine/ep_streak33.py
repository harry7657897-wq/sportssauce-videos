"""Celtics win 9 straight -> NBA's longest win streaks (Heat 27, Warriors 28, Lakers 33) + Celtics' own 19.
Records format: dark navy + gold + Celtics green accent, Anton counters, W-tile grids, streak ruler. AI voice."""
import os, json as _json
import ss2
HERE = os.path.dirname(os.path.abspath(__file__))
BG1 = (12, 24, 52); BG2 = (2, 6, 18); GOLD = (244, 190, 60); WHITE = (246, 246, 250)
GREY = (150, 164, 192); CARD = (26, 42, 80); GREEN = (0, 150, 82); INK = (8, 12, 24)
DIM = (40, 56, 96); RED = (200, 50, 60)
ss2.set_theme(bg1=BG1, bg2=BG2, card=CARD, acc=GOLD, neg=GREEN, white=WHITE, grey=GREY, ink=INK,
              bar=GOLD, handle=GOLD, src=(130, 145, 175), credit_size=17, jersey_alpha=0,
              music="lofi", music_level=0.13, sfx_level=0.22)
from ss2 import *
from PIL import ImageFilter
from cutouts import load_cut, nice_sticker
from PIL import ImageDraw as _ID
_rr = _ID.ImageDraw.rounded_rectangle
def _safe_rr(self, xy, *a, **k):
    x0, y0, x1, y1 = xy
    if x1 - x0 < 4 or y1 - y0 < 4: return
    r = a[0] if a else k.get("radius", 0)
    r = min(r, (x1 - x0) // 2, (y1 - y0) // 2)
    if a: a = (r,) + tuple(a[1:])
    else: k["radius"] = r
    return _rr(self, xy, *a, **k)
_ID.ImageDraw.rounded_rectangle = _safe_rr

NAME = "streak33"
DATE = ""
JERSEY = ""
SPEED = 1.2
SOURCE = "Sources: NBA.com · AP · Yahoo Sports · NBC Sports Boston · History.com"

GAP = {"hook": 0.3, "tatum": 0.3, "heat": 0.3, "gsw": 0.3, "lakers": 0.3, "celtics": 0.3, "take": 0.3}

SCENES = [
    ("hook",
     "The Celtics have won nine in a row. Sounds hot? The NBA record is thirty-three.",
     "The Celtics have won 9 in a row. Sounds hot? The NBA record is 33."),
    ("tatum",
     "Jayson Tatum carried them past Detroit, one eighteen to one fifteen. Thirty-five points, his fourth straight game with thirty-five or more.",
     "Jayson Tatum carried them past Detroit, 118-115. 35 points, his 4th straight game with 35 or more."),
    ("heat",
     "So how far is history? Number three: the twenty thirteen Miami Heat. Twenty-seven straight wins.",
     "So how far is history? Number 3: the 2013 Miami Heat. 27 straight wins."),
    ("gsw",
     "Number two: Golden State. Twenty-eight in a row, stretched across two seasons, from April to December, twenty fifteen.",
     "Number 2: Golden State. 28 in a row, stretched across two seasons, from April to December 2015."),
    ("lakers",
     "Number one: the nineteen seventy-two Lakers, with Wilt Chamberlain and Jerry West. Thirty-three straight, until Kareem's Bucks ended it. They finished sixty-nine and thirteen, and won the title.",
     "Number 1: the 1972 Lakers, with Wilt Chamberlain and Jerry West. 33 straight, until Kareem's Bucks ended it. They finished 69-13, and won the title."),
    ("celtics",
     "Boston's own record is nineteen, set in two thousand eight. It ended on Christmas Day, against the Lakers. This Christmas, the Celtics play Miami.",
     "Boston's own record is 19, set in 2008. It ended on Christmas Day, against the Lakers. This Christmas, the Celtics play Miami."),
    ("take",
     "The take: Boston can catch its own nineteen. But thirty-three is untouchable. In more than fifty years, no team has even reached thirty.",
     "The take: Boston can catch its own 19. But 33 is untouchable. In more than 50 years, no team has even reached 30."),
    ("outro",
     "How long does Boston's streak last? Comment below, and follow Sports Sauce.",
     "How long does Boston's streak last? Comment below, and follow Sports Sauce."),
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


CUES = [("hook", "tick", at("hook", "9")), ("hook", "riser", max(0.0, at("hook", "record") - 1.0)), ("hook", "boom", at("hook", "33")),
        ("tatum", "whoosh", 0.0), ("tatum", "boom", at("tatum", "118-115")), ("tatum", "tick", at("tatum", "35")),
        ("tatum", "boom", at("tatum", "4th")),
        ("heat", "tick", at("heat", "3:")), ("heat", "boom", at("heat", "27")),
        ("gsw", "tick", at("gsw", "2:")), ("gsw", "boom", at("gsw", "28")), ("gsw", "tick", at("gsw", "April")),
        ("lakers", "riser", 0.0), ("lakers", "boom", at("lakers", "33")), ("lakers", "tick", at("lakers", "Kareem's")),
        ("lakers", "tick", at("lakers", "69-13")), ("lakers", "crowd", at("lakers", "title") - 0.2),
        ("celtics", "boom", at("celtics", "19")), ("celtics", "tick", at("celtics", "Christmas")), ("celtics", "tick", at("celtics", "Miami")),
        ("take", "boom", 0.2), ("take", "boom", at("take", "untouchable")), ("take", "tick", at("take", "30")),
        ("outro", "tick", at("outro", "Comment"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["tatum_a"], "tatum": ["tatum_a"], "heat": ["allstar"], "gsw": ["curry"],
                "lakers": ["wilt"], "celtics": ["tatum_parade"], "take": [], "outro": ["tatum_a"]}
WHO = {"tatum_a": "Jayson Tatum", "tatum_parade": "Jayson Tatum", "allstar": "LeBron James",
       "curry": "Stephen Curry", "wilt": "Wilt Chamberlain"}


def draw_credits(d, sid):
    slots = SCENE_PHOTOS.get(sid, [])
    if not slots: return
    s = f"Photo ({WHO[slots[0]]}): {PHOTO_CREDITS[slots[0]]}, via Wikimedia Commons"
    text(d, (W // 2, H - 128), s, M(17 if len(s) < 95 else 15, 600), ss2.TH["src"], "mm")


_CUTS = {}
def cut(slot, h):
    k = (slot, h)
    if k not in _CUTS:
        fn = {"tatum_a": "_tatum_a_cut2.png", "curry": "_curry_cut.png", "allstar": "_allstar_cut.png"}[slot]
        _CUTS[k] = load_cut(f"{HERE}/photos_{NAME}/{fn}", h)
    return _CUTS[k]


def nsticker(img, layer, x, y, shadow):
    if x >= W - 20 or x + layer.width <= 20: return
    if img.mode == "RGBA": return nice_sticker(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); nice_sticker(c, layer, x, y, shadow); img.paste(c, (0, 0), c)


FOCUS = {"wilt": (0.5, 0.3), "tatum_parade": (0.5, 0.4), "allstar": (0.5, 0.3)}
def polaroid(img, v, slot, cx, cy, w, h, rot, prog, appear=1.0, caption=None):
    if appear <= 0: return
    ph = v.photos.ken(slot, (w, h), prog, focus=FOCUS.get(slot, (0.5, 0.4)), zoom=(1.0, 1.08))
    pad, bot = 20, 70
    fr = Image.new("RGBA", (w + pad * 2, h + pad + bot), (255, 255, 255, 255))
    fr.paste(ph, (pad, pad))
    if caption:
        fd = ImageDraw.Draw(fr); fd.text((fr.width // 2, h + pad + bot // 2), caption, font=A(34), fill=INK, anchor="mm")
    tape = Image.new("RGBA", (130, 40), (236, 222, 180, 210)).rotate(-8, expand=True)
    fr.alpha_composite(tape, ((fr.width - tape.width) // 2, 0))
    sc = 0.85 + 0.15 * min(1.0, appear)
    fr = fr.resize((int(fr.width * sc), int(fr.height * sc)))
    fr = fr.rotate(rot, expand=True, resample=Image.BICUBIC)
    sh = Image.new("RGBA", fr.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 110), (0, 0), fr.split()[3])
    sh = sh.filter(ImageFilter.GaussianBlur(10))
    x, y = cx - fr.width // 2, cy - fr.height // 2
    img.paste(sh, (x + 10, y + 14), sh); img.paste(fr, (x, y), fr)


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def big_title(d, y, lines, size, a, dy, x=70):
    f = A(size)
    for line in lines:
        xx = x
        for s, c in line:
            c = tuple(int(q * a + BG1[i] * (1 - a)) for i, q in enumerate(c))
            text(d, (xx, y + dy), s, f, c); xx += tw(d, s, f)
        y += int(size * 1.05)
    return y


def dcard(d, box, fill=CARD, outline=None, r=26):
    if box[2] - box[0] < 2 * r + 2 or box[3] - box[1] < 2 * r + 2: return
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=5 if outline else 0)


def count(lt, st, dur, a0, a1):
    if lt < st: return a0
    return int(round(a0 + (a1 - a0) * ease((lt - st) / dur)))


def wgrid(d, x0, y0, n, lt, st, col, per=9, size=92, gap=12, total=None, step=0.045, label="W"):
    """Grid of W tiles filling one by one. total = empty slots shown."""
    total = total or n
    shown = 0 if lt < st else int((lt - st) / step) + 1
    for j in range(total):
        cx = x0 + (j % per) * (size + gap); cy = y0 + (j // per) * (size + gap)
        on = j < n and j < shown
        if j >= n:
            d.rounded_rectangle((cx, cy, cx + size, cy + size), 14, outline=DIM, width=4)
            continue
        d.rounded_rectangle((cx, cy, cx + size, cy + size), 14, fill=col if on else DIM)
        if on: text(d, (cx + size // 2, cy + size // 2 + 2), label, A(int(size * 0.5)), INK if col == GOLD else WHITE, "mm")


def ruler(d, y, lt, st, marks, hi=33):
    """Horizontal streak ruler 0..33 with team markers."""
    x0, x1 = 90, W - 90
    def X(v): return int(x0 + (x1 - x0) * v / hi)
    d.rounded_rectangle((x0, y, x1, y + 36), 18, fill=CARD)
    for v in range(0, hi + 1, 5):
        d.line((X(v), y + 44, X(v), y + 60), fill=GREY, width=3)
        text(d, (X(v), y + 84), str(v), M(22, 800), GREY, "mm")
    for k, (val, lab, col, s0, up) in enumerate(marks):
        if lt < s0: continue
        kk = ease((lt - s0) / 0.6); cur = val * kk
        if k == 0:
            d.rounded_rectangle((x0, y, max(x0 + 36, X(cur)), y + 36), 18, fill=col)
        yy = y - 30 if up else y + 66
        d.polygon([(X(cur), y + (-4 if up else 40)), (X(cur) - 16, yy + (0 if up else 0)), (X(cur) + 16, yy)], fill=col)
        ty = y - 70 if up else y + 120
        text(d, (X(cur), ty), lab, M(28, 900), col, "mm")


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        c = cut("tatum_a", 1050)
        nsticker(img, c, W - c.width + 90 + slide(lt, 0.0, 500, 0.4), H - c.height - 280, GREEN)
        d = ImageDraw.Draw(img)
        big_title(d, 200, [[("WIN STREAK", WHITE)], [("WATCH.", GOLD)]], 120, a, dy)
        st = at("hook", "9") - 0.3
        if lt > st:
            pill(d, 70, 480, "CELTICS", 34, fg=WHITE, bgc=GREEN)
            wgrid(d, 70, 560, 9, lt, st, GREEN, per=3, size=120, gap=16, step=0.07)
        st = at("hook", "33") - 0.3
        if lt > st:
            dcard(d, (60, 1020, 620, 1340), fill=GOLD)
            text(d, (95, 1065), "NBA RECORD", M(30, 900), INK, "lm")
            punch(d, (95, 1220), str(count(lt, st, 0.7, 0, 33)), 220, lt, st, INK, anchor="lm")
            text(d, (380, 1230), "STRAIGHT", A(54), INK, "lm")

    elif sid == "tatum":
        c = cut("tatum_a", 960)
        nsticker(img, c, -120 - slide(lt, 0.0, 400, 0.4), H - c.height - 260, GREEN)
        d = ImageDraw.Draw(img)
        big_title(d, 200, [[("TATUM ", WHITE), ("TAKES OVER.", GOLD)]], 96, a, dy)
        st = at("tatum", "118-115") - 0.35
        if lt > st:
            x0 = 60 + slide(lt, st, 600)
            d.rounded_rectangle((x0, 360, W - 60, 620), 26, fill=INK, outline=GOLD, width=4)
            text(d, (x0 + 40, 405), "FINAL · SUNDAY", M(26, 900), GREY, "lm")
            text(d, (x0 + 40, 500), "CELTICS", A(64), WHITE, "lm"); text(d, (W - 110, 500), "118", A(84), GOLD, "rm")
            text(d, (x0 + 40, 575), "PISTONS", A(50), GREY, "lm"); text(d, (W - 110, 575), "115", A(60), GREY, "rm")
        st = at("tatum", "35") - 0.3
        if lt > st:
            x0 = 440 + slide(lt, st, 600)
            dcard(d, (x0, 680, W - 60, 900), fill=GREEN)
            text(d, (x0 + 34, 725), "TATUM", M(28, 900), WHITE, "lm")
            text(d, (x0 + 34, 830), f"{count(lt, st, 0.5, 0, 35)} PTS", A(110), WHITE, "lm")
        st = at("tatum", "4th") - 0.35
        if lt > st:
            x0 = 440 + slide(lt, st, 600)
            dcard(d, (x0, 940, W - 60, 1330), outline=GOLD)
            text(d, (x0 + 34, 990), "35+ POINTS · LAST 4 GAMES", M(26, 900), GOLD, "lm")
            for j in range(4):
                sj = st + 0.15 + j * 0.15
                if lt < sj: continue
                cx = x0 + 90 + j * 130; cy = 1120
                d.ellipse((cx - 55, cy - 55, cx + 55, cy + 55), fill=GOLD)
                text(d, (cx, cy), "35+", A(40), INK, "mm")
            if lt > st + 0.9:
                text(d, (x0 + 34, 1270), "4 STRAIGHT", A(58), WHITE, "lm")

    elif sid == "heat":
        big_title(d, 200, [[("NO. ", GOLD), ("3", WHITE)], [("2013 HEAT", WHITE)]], 116, a, dy)
        polaroid(img, v, "allstar", 830, 420, 300, 340, 7, prog, back((lt - 0.3) / 0.35), caption="LEBRON")
        d = ImageDraw.Draw(img)
        st = min(at("heat", "27") - 0.35, at("heat", "Miami") - 0.2)
        if lt > st:
            punch(d, (70, 700), str(count(lt, st, 0.8, 0, 27)), 200, lt, st, GOLD, anchor="lm")
            text(d, (340, 700), "STRAIGHT WINS", A(60), WHITE, "lm")
            wgrid(d, 70, 820, 27, lt, st, (152, 0, 46), per=9, size=98, gap=12, step=0.04)
            if lt > st + 1.3:
                pill(d, 70, 1180, "Feb. 3 → March 2013", 32, fg=INK, bgc=GOLD)

    elif sid == "gsw":
        c = cut("curry", 980)
        nsticker(img, c, W - c.width + 110 + slide(lt, 0.0, 500, 0.4), H - c.height - 270, (29, 66, 138))
        d = ImageDraw.Draw(img)
        big_title(d, 200, [[("NO. ", GOLD), ("2", WHITE)], [("WARRIORS", WHITE)]], 116, a, dy)
        st = at("gsw", "28") - 0.35
        if lt > st:
            punch(d, (70, 640), str(count(lt, st, 0.8, 0, 28)), 200, lt, st, GOLD, anchor="lm")
            text(d, (330, 640), "IN A ROW", A(60), WHITE, "lm")
        st = at("gsw", "two") - 0.3
        if lt > st:
            x0 = 60 - slide(lt, st, 600)
            dcard(d, (x0, 780, x0 + 600, 1010), fill=CARD)
            text(d, (x0 + 30, 830), "END OF 2014-15", M(26, 900), GREY, "lm")
            text(d, (x0 + 30, 930), "4 WINS", A(90), WHITE, "lm")
            st2 = st + 0.35
            if lt > st2:
                x1 = 60 - slide(lt, st2, 600)
                dcard(d, (x1, 1040, x1 + 600, 1270), fill=(29, 66, 138), outline=GOLD)
                text(d, (x1 + 30, 1090), "START OF 2015-16", M(26, 900), GOLD, "lm")
                text(d, (x1 + 30, 1190), "24-0", A(90), WHITE, "lm")
        if lt > at("gsw", "April") - 0.2:
            pill(d, 70, 1320, "April → Dec. 2015", 32, fg=INK, bgc=GOLD)

    elif sid == "lakers":
        big_title(d, 200, [[("NO. ", GOLD), ("1", WHITE)], [("1972 LAKERS", WHITE)]], 116, a, dy)
        polaroid(img, v, "wilt", 840, 610, 290, 330, 6, prog, back((lt - at("lakers", "Wilt") + 0.4) / 0.35), caption="WILT")
        d = ImageDraw.Draw(img)
        st = at("lakers", "33") - 0.35
        if lt > st:
            punch(d, (70, 590), str(count(lt, st, 0.8, 0, 33)), 190, lt, st, GOLD, anchor="lm")
            text(d, (330, 600), "STRAIGHT", A(60), WHITE, "lm")
            wgrid(d, 70, 830, 33, lt, st, GOLD, per=11, size=80, gap=10, step=0.035)
        st = at("lakers", "Kareem's") - 0.3
        if lt > st:
            x0 = 60 + slide(lt, st, 600)
            d.rounded_rectangle((x0, 1130, W - 60, 1260), 22, fill=INK, outline=RED, width=4)
            text(d, (x0 + 30, 1195), "ENDED: BUCKS 120, LAKERS 104", M(34, 900), WHITE, "lm")
        st = at("lakers", "69-13") - 0.3
        if lt > st:
            pill(d, 70, 1300, "69-13", 36, fg=INK, bgc=GOLD)
        if lt > at("lakers", "title") - 0.3:
            pill(d, 300, 1300, "NBA CHAMPIONS", 36, fg=WHITE, bgc=GREEN)

    elif sid == "celtics":
        big_title(d, 200, [[("BOSTON'S ", WHITE), ("OWN", GOLD)], [("RECORD.", WHITE)]], 110, a, dy)
        polaroid(img, v, "tatum_parade", 850, 470, 260, 260, 6, prog, back((lt - 0.3) / 0.35), caption="BOSTON")
        d = ImageDraw.Draw(img)
        st = at("celtics", "19") - 0.35
        if lt > st:
            punch(d, (70, 640), str(count(lt, st, 0.6, 0, 19)), 180, lt, st, GOLD, anchor="lm")
            text(d, (300, 640), "IN 2008-09", A(56), WHITE, "lm")
            wgrid(d, 70, 760, 19, lt, st, GOLD, per=10, size=88, gap=10, step=0.04)
        st = at("celtics", "Christmas") - 0.3
        if lt > st:
            x0 = 60 + slide(lt, st, 600)
            d.rounded_rectangle((x0, 990, W - 60, 1110), 22, fill=INK, outline=RED, width=4)
            text(d, (x0 + 30, 1050), "ENDED DEC. 25: LAKERS 92-83", M(34, 900), WHITE, "lm")
        st = at("celtics", "Miami") - 0.4
        if lt > st:
            x0 = 60 - slide(lt, st, 600)
            dcard(d, (x0, 1150, W - 60, 1340), fill=GREEN)
            text(d, (x0 + 30, 1200), "THIS CHRISTMAS", M(26, 900), WHITE, "lm")
            text(d, (x0 + 30, 1285), "CELTICS vs. HEAT", A(70), WHITE, "lm")

    elif sid == "take":
        big_title(d, 200, [[("THE ", WHITE), ("TAKE:", GOLD)]], 130, a, dy)
        if lt > 0.3:
            text(d, (75, 430), "19? REACHABLE.", A(84), WHITE, "lm")
        if lt > at("take", "untouchable") - 0.2:
            text(d, (75, 530), "33? UNTOUCHABLE.", A(84), GOLD, "lm")
        st = 0.6
        marks = [(9, "BOS 9", GREEN, st, True), (19, "BOS RECORD 19", WHITE, st + 0.3, False),
                 (28, "GSW 28", GREY, st + 0.6, True), (33, "LAL 33", GOLD, st + 0.9, False)]
        ruler(d, 760, lt, st, marks)
        s2 = at("take", "50") - 0.3
        if lt > s2:
            x0 = 60 + slide(lt, s2, 600)
            dcard(d, (x0, 1010, W - 60, 1330), outline=GOLD)
            text(d, (x0 + 34, 1060), "STREAKS OF 30+ SINCE 1972", M(28, 900), GOLD, "lm")
            text(d, (x0 + 34, 1200), "0", A(170), WHITE, "lm")
            text(d, (x0 + 200, 1180), "IN 50+ YEARS", A(64), WHITE, "lm")

    elif sid == "outro":
        c = cut("tatum_a", 980)
        nsticker(img, c, W - c.width + 90, H - c.height - 280, GREEN)
        d = ImageDraw.Draw(img)
        big_title(d, 200, [[("HOW LONG", WHITE)], [("DOES IT LAST?", GOLD)]], 112, a, dy)
        opts = [("A", "ENDS BEFORE", "XMAS"), ("B", "10-14", "STRAIGHT"), ("C", "CATCHES", "THE 19")]
        for i, (l, s1, s2) in enumerate(opts):
            st = 0.4 + i * 0.25
            if lt < st: continue
            y = 480 + i * 190; x0 = 60 - slide(lt, st, 500)
            dcard(d, (x0, y, x0 + 560, y + 160), outline=GOLD if i == 2 else None)
            d.ellipse((x0 + 24, y + 40, x0 + 104, y + 120), fill=GOLD)
            text(d, (x0 + 64, y + 81), l, A(48), INK, "mm")
            text(d, (x0 + 130, y + 58), s1, A(50), WHITE, "lm")
            text(d, (x0 + 130, y + 114), s2, M(28, 900), GREY, "lm")
        if lt > at("outro", "Comment") - 0.3:
            pill(d, 60, 1080, "Comment A, B or C", 34, fg=INK, bgc=GOLD)

    draw_credits(ImageDraw.Draw(img), sid)
