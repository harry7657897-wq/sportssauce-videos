"""Patrick Mahomes 620 regular-season yards from 40,000 — on track to be fastest ever. Milestone countdown,
dark charcoal-black + Chiefs red + gold, Anton, odometer, games race lanes, speedometer, staircase."""
import os, math, json as _json
import ss2
HERE = os.path.dirname(os.path.abspath(__file__))
BG1 = (34, 14, 18); BG2 = (8, 5, 7); RED = (227, 24, 55); GOLD = (255, 184, 28); WHITE = (248, 244, 240)
GREY = (176, 160, 160); CARD = (56, 26, 32); INK = (14, 8, 10)
ss2.set_theme(bg1=BG1, bg2=BG2, card=CARD, acc=GOLD, neg=RED, white=WHITE, grey=GREY, ink=INK,
              bar=RED, handle=GOLD, src=(150, 130, 132), credit_size=17, jersey_alpha=10,
              music="lofi", music_level=0.13, sfx_level=0.22)
from ss2 import *
from PIL import ImageFilter
from cutouts import load_cut, nice_sticker

NAME = "mahomes40k"
DATE = ""
JERSEY = ""
SPEED = 1.2
SOURCE = "Sources: ESPN · Chiefs.com · StatMuse · CBS Sports · NFL.com · SI"

GAP = {"hook": 0.3, "count": 0.3, "record": 0.3, "math": 0.3, "habit": 0.3, "knee": 0.3, "take": 0.3}

SCENES = [
    ("hook",
     "Patrick Mahomes is six hundred twenty yards from forty thousand. And nobody has ever gotten there this fast.",
     "Patrick Mahomes is 620 yards from 40,000. And nobody has ever gotten there this fast."),
    ("count",
     "He has thirty-nine thousand, three hundred eighty regular-season passing yards, in one hundred thirty-nine games. Counting playoffs, he already passed forty thousand last year.",
     "He has 39,380 regular-season passing yards, in 139 games. Counting playoffs, he already passed 40,000 last year."),
    ("record",
     "The fastest to forty thousand? Matthew Stafford, in one hundred forty-seven games. Before him, Matt Ryan, in one hundred fifty-one.",
     "The fastest to 40,000? Matthew Stafford, in 147 games. Before him, Matt Ryan, in 151."),
    ("math",
     "Kansas City has four games left. Mahomes needs one hundred fifty-five yards a game. He's averaging about two hundred sixty-five.",
     "Kansas City has 4 games left. Mahomes needs 155 yards a game. He's averaging about 265."),
    ("habit",
     "It's a habit. Fastest to ten thousand, in thirty-four games. Fastest to thirty thousand, in one hundred three.",
     "It's a habit. Fastest to 10,000, in 34 games. Fastest to 30,000, in 103."),
    ("knee",
     "And he tore his A C L last December. He came back with three thousand, four hundred forty-one yards and twenty-four touchdowns in thirteen games.",
     "And he tore his ACL last December. He came back with 3,441 yards and 24 touchdowns in 13 games."),
    ("take",
     "The take: this is his most impressive fastest-ever yet. A rebuilt knee, and he still beats Stafford by at least four games.",
     "The take: this is his most impressive fastest-ever yet. A rebuilt knee, and he still beats Stafford by at least 4 games."),
    ("outro",
     "Which week does he get there? Sixteen, seventeen, or the finale? Comment below, and follow Sports Sauce.",
     "Which week does he get there? 16, 17, or the finale? Comment below, and follow Sports Sauce."),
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


CUES = [("hook", "boom", 0.1), ("hook", "boom", at("hook", "40,000")), ("hook", "riser", max(0.0, at("hook", "fast") - 1.2)),
        ("hook", "boom", at("hook", "fast")),
        ("count", "whoosh", 0.0), ("count", "boom", at("count", "139")), ("count", "tick", at("count", "playoffs")),
        ("record", "tick", at("record", "Stafford")), ("record", "boom", at("record", "147")), ("record", "tick", at("record", "Ryan")),
        ("record", "boom", at("record", "151")),
        ("math", "tick", at("math", "4")), ("math", "boom", at("math", "155")), ("math", "riser", max(0.0, at("math", "265") - 1.0)),
        ("math", "boom", at("math", "265")),
        ("habit", "tick", at("habit", "10,000")), ("habit", "boom", at("habit", "34")), ("habit", "tick", at("habit", "30,000")),
        ("habit", "boom", at("habit", "103")),
        ("knee", "boom", at("knee", "ACL")), ("knee", "tick", at("knee", "3,441")), ("knee", "tick", at("knee", "24")),
        ("knee", "boom", at("knee", "13")),
        ("take", "boom", 0.2), ("take", "boom", at("take", "4")),
        ("outro", "tick", at("outro", "Comment"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["mahomes_c"], "count": [], "record": [], "math": [], "habit": ["mahomes_b"],
                "knee": ["mahomes_c"], "take": [], "outro": ["mahomes_c"]}


def draw_credits(d, sid):
    slots = SCENE_PHOTOS.get(sid, [])
    if not slots: return
    s = f"Photo (Patrick Mahomes): {PHOTO_CREDITS[slots[0]]}, via Wikimedia Commons"
    text(d, (W // 2, H - 128), s, M(17, 600), ss2.TH["src"], "mm")


_CUTS = {}
def cut(slot, h):
    k = (slot, h)
    if k not in _CUTS:
        _CUTS[k] = load_cut(f"{HERE}/photos_{NAME}/_{slot}_cut.png", h)
    return _CUTS[k]


def nsticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return nice_sticker(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); nice_sticker(c, layer, x, y, shadow); img.paste(c, (0, 0), c)


FOCUS = {"mahomes_b": (0.5, 0.3), "mahomes_c": (0.5, 0.22)}
def polaroid(img, v, slot, cx, cy, w, h, rot, prog, appear=1.0, caption=None):
    if appear <= 0: return
    ph = v.photos.ken(slot, (w, h), prog, focus=FOCUS.get(slot, (0.5, 0.4)), zoom=(1.0, 1.08))
    pad, bot = 20, 70
    fr = Image.new("RGBA", (w + pad * 2, h + pad + bot), (255, 255, 255, 255))
    fr.paste(ph, (pad, pad))
    if caption:
        fd = ImageDraw.Draw(fr); fd.text((fr.width // 2, h + pad + bot // 2), caption, font=A(36), fill=INK, anchor="mm")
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


def big_title(d, y, lines, size, a, dy, x=80):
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


def odometer(d, y, val, lit):
    s = f"{val:05d}"
    s = s[:2] + "," + s[2:]
    bw, gap = 140, 14
    total = 5 * bw + 4 * gap + 40
    x = (W - total) // 2
    for ch in s:
        if ch == ",":
            text(d, (x + 14, y + 150), ",", A(90), GOLD, "mm"); x += 40; continue
        d.rounded_rectangle((x, y, x + bw, y + 180), 16, fill=INK, outline=RED if lit else (90, 50, 56), width=4)
        d.line((x + 6, y + 90, x + bw - 6, y + 90), fill=(40, 22, 26), width=3)
        text(d, (x + bw // 2, y + 92), ch, A(130), WHITE, "mm")
        x += bw + gap


def lanes(d, y0, lt):
    """Games-to-40,000 race: finish = 40,000. Bars proportional to games."""
    x0, x1 = 300, W - 90
    gmax = 155
    def X(g): return int(x0 + (x1 - x0) * g / gmax)
    rows = [("RYAN", 151, "151 G", at("record", "Ryan") - 0.3, (110, 90, 96)),
            ("STAFFORD", 147, "147 G", at("record", "Stafford") - 0.3, GOLD),
            ("MAHOMES", 139, "139 G", 0.2, RED)]
    for i, (nm, g, lab, st, col) in enumerate(rows):
        y = y0 + i * 190
        text(d, (80, y + 45), nm, A(54), WHITE if nm != "MAHOMES" else GOLD, "lm")
        d.rounded_rectangle((x0, y + 10, x1, y + 80), 35, fill=(40, 20, 24))
        if lt < st: continue
        k = ease((lt - st) / 0.7)
        xe = X(g * k)
        d.rounded_rectangle((x0, y + 10, max(x0 + 70, xe), y + 80), 35, fill=col)
        if nm == "MAHOMES":
            text(d, (x0 + 20, y + 120), "NOW · STILL 620 YDS SHORT", M(26, 900), GREY, "lm")
            if lt > at("record", "151"):
                text(d, (xe + 60, y + 45), "?", A(70), GOLD, "mm")
        text(d, (max(x0 + 70, xe) - 20, y + 45), lab if k > 0.6 else "", M(30, 900), INK, "rm")


def speedo(d, cx, cy, r, lt):
    """Gauge 0-350 yds/game: red mark at 155 needed, needle to ~265 average."""
    lo, hi = 0, 350
    def ang(v): return math.radians(180 + 180 * (v - lo) / (hi - lo))
    d.arc((cx - r, cy - r, cx + r, cy + r), 180, 360, fill=(60, 30, 36), width=46)
    need_on = lt > at("math", "155") - 0.3
    avg_on = lt > at("math", "265") - 0.5
    if need_on:
        d.arc((cx - r, cy - r, cx + r, cy + r), 180, 180 + 180 * 155 / 350, fill=RED, width=46)
    for v in range(0, 351, 50):
        a = ang(v); x1, y1 = cx + (r - 40) * math.cos(a), cy + (r - 40) * math.sin(a)
        x2, y2 = cx + (r - 70) * math.cos(a), cy + (r - 70) * math.sin(a)
        d.line((x1, y1, x2, y2), fill=GREY, width=5)
        text(d, (cx + (r - 105) * math.cos(a), cy + (r - 105) * math.sin(a)), str(v), M(24, 800), GREY, "mm")
    val = 0
    if avg_on:
        val = 265 * ease((lt - (at("math", "265") - 0.5)) / 0.8)
    elif need_on:
        val = 155 * ease((lt - (at("math", "155") - 0.3)) / 0.5)
    a = ang(val)
    d.line((cx, cy, cx + (r - 30) * math.cos(a), cy + (r - 30) * math.sin(a)), fill=GOLD, width=12)
    d.ellipse((cx - 26, cy - 26, cx + 26, cy + 26), fill=GOLD)
    text(d, (cx, cy + 70), "YARDS PER GAME", M(26, 900), GREY, "mm")


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        c = cut("mahomes_c", 1100)
        sx = W - c.width + 120 + slide(lt, 0.0, 500, 0.4)
        nsticker(img, c, sx, H - c.height - 330, RED)
        d = ImageDraw.Draw(img)
        n = count(lt, 0.05, 0.6, 999, 620)
        text(d, (70, 420), f"{n}", A(300), GOLD, "lm", stroke=5, sfill=INK)
        if lt > 0.6:
            text(d, (75, 600), "YARDS FROM", A(82), WHITE, "lm", stroke=3, sfill=INK)
        if lt > at("hook", "40,000") - 0.2:
            text(d, (75, 700), "40,000", A(110), RED, "lm", stroke=4, sfill=INK)
        if lt > at("hook", "fast") - 0.2:
            pill(d, 70, 820, "Fastest ever?", 40, fg=INK, bgc=GOLD)

    elif sid == "count":
        big_title(d, 190, [[("THE ", WHITE), ("ODOMETER.", GOLD)]], 110, a, dy)
        text(d, (80, 380), "REGULAR-SEASON PASSING YARDS", M(30, 900), GREY, "lm")
        odometer(d, 430, count(lt, 0.2, 1.4, 0, 39380), lt > 1.6)
        st = at("count", "139") - 0.3
        if lt > st:
            x0 = 60 - slide(lt, st, 600)
            dcard(d, (x0, 690, x0 + 520, 900), fill=RED)
            text(d, (x0 + 34, 740), "GAMES PLAYED", M(28, 900), WHITE, "lm")
            text(d, (x0 + 34, 835), f"{count(lt, st, 0.5, 0, 139)}", A(110), WHITE, "lm")
            x1 = W - 60 + slide(lt, st, 600)
            dcard(d, (x1 - 400, 690, x1, 900), outline=GOLD)
            text(d, (x1 - 366, 740), "TO GO", M(28, 900), GOLD, "lm")
            text(d, (x1 - 366, 835), "620", A(110), WHITE, "lm")
        st = at("count", "playoffs") - 0.3
        if lt > st:
            x0 = 60 + slide(lt, st, 700)
            dcard(d, (x0, 950, W - 60, 1270), fill=(26, 14, 16), outline=(110, 70, 76))
            text(d, (x0 + 34, 1005), "FOOTNOTE", M(26, 900), GOLD, "lm")
            text(d, (x0 + 34, 1070), "With playoffs: 40,000 passed", M(40, 800), WHITE, "lm")
            text(d, (x0 + 34, 1128), "in Oct. 2025. The record counts", M(34, 700), GREY, "lm")
            pill(d, x0 + 34, 1170, "regular season only", 30, fg=INK, bgc=GOLD)

    elif sid == "record":
        big_title(d, 190, [[("GAMES TO ", WHITE), ("40,000", GOLD)]], 110, a, dy)
        text(d, (80, 380), "FEWEST GAMES EVER", M(30, 900), GREY, "lm")
        lanes(d, 480, lt)
        if lt > at("record", "147") + 0.1:
            pill(d, 80, 1120, "Record: Stafford, 147 games (2019)", 34, fg=INK, bgc=GOLD)
        if lt > at("record", "151") + 0.1:
            pill(d, 80, 1210, "Broke Matt Ryan's 151", 34, fg=WHITE, bgc=RED)

    elif sid == "math":
        big_title(d, 190, [[("THE ", WHITE), ("MATH.", GOLD)]], 120, a, dy)
        st = at("math", "4") - 0.3
        if lt > st:
            pill(d, 80 - slide(lt, st, 400), 360, "4 GAMES LEFT", 40, fg=INK, bgc=GOLD)
        speedo(d, W // 2, 870, 380, lt)
        st = at("math", "155") - 0.2
        if lt > st:
            x0 = 60 - slide(lt, st, 600)
            dcard(d, (x0, 1010, x0 + 460, 1220), fill=RED)
            text(d, (x0 + 30, 1055), "NEEDS", M(28, 900), WHITE, "lm")
            text(d, (x0 + 30, 1150), "155/G", A(100), WHITE, "lm")
        st = at("math", "265") - 0.2
        if lt > st:
            x1 = W - 60 + slide(lt, st, 600)
            dcard(d, (x1 - 460, 1010, x1, 1220), outline=GOLD)
            text(d, (x1 - 430, 1055), "AVERAGING", M(28, 900), GOLD, "lm")
            text(d, (x1 - 430, 1150), "~265/G", A(100), WHITE, "lm")

    elif sid == "habit":
        big_title(d, 190, [[("A ", WHITE), ("HABIT.", GOLD)]], 120, a, dy)
        polaroid(img, v, "mahomes_b", 830, 520, 300, 360, 6, prog, back((lt - 0.2) / 0.35), caption="NO. 15")
        d = ImageDraw.Draw(img)
        steps = [("10,000", "34 G", "Old record: Warner, 36", at("habit", "10,000") - 0.3, CARD),
                 ("30,000", "103 G", "Old record: Stafford, 109", at("habit", "30,000") - 0.3, RED),
                 ("40,000", "≤143 G?", "Record: Stafford, 147", at("habit", "30,000") + 1.0, (26, 14, 16))]
        for i, (mk, g, sub, st, fill) in enumerate(steps):
            if lt < st: continue
            x0 = 60 + i * 60; y = 760 + i * 190 + slide(lt, st, 150, 0.25)
            dcard(d, (x0, y, x0 + 820, y + 170), fill=fill, outline=GOLD if i == 2 else None)
            text(d, (x0 + 30, y + 62), mk, A(70), GOLD if i != 1 else WHITE, "lm")
            text(d, (x0 + 790, y + 62), g, A(70), WHITE, "rm")
            text(d, (x0 + 30, y + 132), sub, M(28, 800), GREY if i != 1 else WHITE, "lm")

    elif sid == "knee":
        big_title(d, 190, [[("THE ", WHITE), ("COMEBACK.", GOLD)]], 110, a, dy)
        st = at("knee", "ACL") - 0.4
        if lt > st:
            x0 = 60 - slide(lt, st, 600)
            dcard(d, (x0, 370, x0 + 560, 600), fill=RED)
            text(d, (x0 + 34, 420), "DEC. 14, 2025", M(30, 900), WHITE, "lm")
            text(d, (x0 + 34, 520), "TORN ACL", A(96), WHITE, "lm")
        polaroid(img, v, "mahomes_c", 850, 600, 250, 300, -5, prog, back((lt - st) / 0.35) if lt > st else 0, caption="BACK")
        d = ImageDraw.Draw(img)
        tiles = [("3,441", "YARDS", "3,441"), ("24", "TD", "24"), ("13", "GAMES", "13")]
        for i, (val, lab, w) in enumerate(tiles):
            st = at("knee", w) - 0.3
            if lt < st: continue
            x = 60 + i * 330; y = 780 + slide(lt, st, 200, 0.25)
            dcard(d, (x, y, x + 300, y + 260), outline=GOLD if i == 0 else None)
            text(d, (x + 150, y + 115), val, A(96 if len(val) < 5 else 84), GOLD if i == 0 else WHITE, "mm")
            text(d, (x + 150, y + 210), lab, M(30, 900), GREY, "mm")
        if lt > at("knee", "13") + 0.3:
            pill(d, W // 2, 1140, "2026 season, back from surgery", 34, fg=INK, bgc=GOLD, anchor="m")

    elif sid == "take":
        big_title(d, 190, [[("THE ", WHITE), ("TAKE:", GOLD)]], 130, a, dy)
        if lt > 0.3:
            text(d, (80, 440), "HIS BEST", A(100), WHITE, "lm")
            text(d, (80, 545), "\"FASTEST\" YET.", A(100), GOLD, "lm")
        st = at("take", "knee") - 0.3
        if lt > st:
            dcard(d, (60, 650, W - 60, 1230), outline=GOLD)
            text(d, (100, 710), "GAMES TO 40,000", M(28, 900), GOLD, "lm")
            bars = [("STAFFORD", 147, GREY), ("MAHOMES (MAX)", 143, RED)]
            for i, (nm, g, col) in enumerate(bars):
                y = 790 + i * 170
                k = ease((lt - st - 0.2 - i * 0.3) / 0.6)
                if k <= 0: continue
                text(d, (100, y + 10), nm, M(32, 900), WHITE, "lm")
                xe = int(100 + (W - 260) * (g / 150) * k)
                d.rounded_rectangle((100, y + 45, max(150, xe), y + 115), 30, fill=col)
                text(d, (max(150, xe) - 20, y + 80), str(g) if k > 0.7 else "", A(52), INK, "rm")
            if lt > at("take", "4") - 0.3:
                text(d, (W // 2, 1160), "AT LEAST 4 GAMES FASTER", A(62), WHITE, "mm")

    elif sid == "outro":
        c = cut("mahomes_c", 980)
        nsticker(img, c, W - c.width + 120, H - c.height - 330, RED)
        d = ImageDraw.Draw(img)
        big_title(d, 190, [[("WHICH WEEK", WHITE)], [("DOES HE HIT IT?", GOLD)]], 110, a, dy)
        opts = [("A", "WEEK 16", ""), ("B", "WEEK 17", ""), ("C", "FINALE", "WEEK 18")]
        for i, (l, s1, s2) in enumerate(opts):
            st = 0.4 + i * 0.3
            if lt < st: continue
            y = 480 + i * 190; x0 = 60 - slide(lt, st, 500)
            dcard(d, (x0, y, x0 + 520, y + 160), outline=GOLD if i == 1 else None)
            d.ellipse((x0 + 24, y + 40, x0 + 104, y + 120), fill=GOLD)
            text(d, (x0 + 64, y + 81), l, A(48), INK, "mm")
            text(d, (x0 + 130, y + 80 if not s2 else y + 62), s1, A(56), WHITE, "lm")
            if s2: text(d, (x0 + 130, y + 120), s2, M(28, 900), GREY, "lm")
        if lt > at("outro", "Comment") - 0.3:
            pill(d, 60, 1080, "Comment A, B or C", 34, fg=INK, bgc=GOLD)

    draw_credits(ImageDraw.Draw(img), sid)
