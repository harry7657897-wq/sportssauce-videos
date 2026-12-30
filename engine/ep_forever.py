"""4 NBA career records built to last forever — records format (flex).
Look: dark ink-navy -> near-black + gold + Jazz teal accent, Anton counters, padlock tiles, assist bars w/ gap bracket,
100-steal block grids, 11 ring circles (Celtics green), ironman streak bars + 1986-2001 timeline, take equation card.
Photos: mj_97 cut-out (rings scene), LeBron All-Star cut-out (take). Most scenes typography only."""
import os, json as _json
import ss2
HERE = os.path.dirname(os.path.abspath(__file__))
NAVY1 = (16, 22, 60); NAVY2 = (4, 6, 20)
GOLD = (246, 196, 58); TEAL = (40, 196, 190); WHITE = (248, 248, 245); GREY = (150, 166, 198); CARD = (26, 36, 84); INK = (8, 10, 22)
CELT = (20, 150, 85); BULLS = (214, 40, 58); LAK = (130, 80, 200); CP3 = (120, 140, 175); KNX = (240, 120, 40)
ss2.set_theme(bg1=NAVY1, bg2=NAVY2, card=CARD, acc=GOLD, neg=BULLS, white=WHITE, grey=GREY, ink=INK,
              bar=TEAL, handle=GOLD, src=(130, 148, 180), credit_size=17, jersey_alpha=10,
              music="lofi", music_level=0.13, sfx_level=0.22)
from ss2 import *
from cutouts import load_cut, nice_sticker as _ns


def nice_sticker(img, layer, x, y, shadow=(24, 44, 104)):
    tmp = Image.new('RGBA', img.size, (0, 0, 0, 0)); _ns(tmp, layer, x, y, shadow=shadow); img.paste(tmp, (0, 0), tmp)

NAME = "forever"
DATE = ""
JERSEY = "12"
SPEED = 1.28
SOURCE = "Sources: NBA.com · Basketball-Reference · ESPN · StatMuse · Yahoo"
GAP = {}

SCENES = [
    ("hook",
     "Some NBA records weren't made to be broken. They were built to last forever.",
     "Some NBA records weren't made to be broken. They were built to last forever."),
    ("assists",
     "One. John Stockton, fifteen thousand, eight hundred six assists. Chris Paul retired second, three thousand, two hundred fifty-four behind.",
     "1. John Stockton, 15,806 assists. Chris Paul retired second, 3,254 behind."),
    ("steals",
     "Two. Stockton's steals record: three thousand, two hundred sixty-five. Paul, second again, five hundred thirty-seven back.",
     "2. Stockton's steals record: 3,265. Paul, second again, 537 back."),
    ("rings",
     "Three. Bill Russell won eleven titles in thirteen seasons. Michael Jordan won six. Closest ever? His teammate Sam Jones, ten.",
     "3. Bill Russell won 11 titles in 13 seasons. Michael Jordan won 6. Closest ever? His teammate Sam Jones, 10."),
    ("ironman",
     "Four. A.C. Green played one thousand, one hundred ninety-two straight games, from nineteen eighty-six to two thousand one. The old record: nine hundred six. Last season's longest active streak, Mikal Bridges: six hundred thirty-eight.",
     "4. A.C. Green played 1,192 straight games, from 1986 to 2001. The old record: 906. Last season's longest active streak, Mikal Bridges: 638."),
    ("take",
     "The take: Stockton's assists are the safest. Average ten assists a game for nineteen full seasons, and you're still short. LeBron, the best active passer, is thirty-five hundred plus behind.",
     "The take: Stockton's assists are the safest. Average 10 assists a game for 19 full seasons, and you're still short. LeBron, the best active passer, is 3,500+ behind."),
    ("outro",
     "Which one falls first? Tell us below, and follow Sports Sauce.",
     "Which one falls first? Tell us below, and follow Sports Sauce."),
]

# arithmetic checks
assert 15806 - 12552 == 3254 and 3265 - 2728 == 537 and 1192 - 638 == 554 and 1192 - 906 == 286
assert 10 * 82 * 19 == 15580 and 15580 < 15806 and 15806 - 15580 == 226
assert 15806 - 12166 > 3500 + 100  # LeBron 12,166 entering Christmas 2026 (Yahoo); margin for a few games since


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


CUES = [("hook", "boom", 0.1), ("hook", "riser", max(0.0, at("hook", "forever") - 1.2)), ("hook", "boom", at("hook", "forever")),
        
        ("assists", "whoosh", 0.05), ("assists", "boom", at("assists", "15,806")), ("assists", "tick", at("assists", "Paul")),
        ("assists", "boom", at("assists", "3,254")),
        ("steals", "whoosh", 0.05), ("steals", "boom", at("steals", "3,265")), ("steals", "tick", at("steals", "537")),
        ("rings", "whoosh", 0.05), ("rings", "boom", at("rings", "11")), ("rings", "tick", at("rings", "Jordan")),
        ("rings", "tick", at("rings", "Sam")),
        ("ironman", "whoosh", 0.05), ("ironman", "boom", at("ironman", "1,192")), ("ironman", "tick", at("ironman", "906")),
        ("ironman", "tick", at("ironman", "638")),
        ("take", "boom", 0.2), ("take", "tick", at("take", "10")), ("take", "boom", at("take", "short")),
        ("take", "tick", at("take", "LeBron")),
        ("outro", "tick", at("outro", "Tell"))]

CREDIT = {"rings": ["mj_97"], "take": ["allstar"]}


def credit_text(sid):
    cr = _json.load(open(os.path.join(HERE, f"photos_{NAME}", "credits.json")))
    names = {"mj_97": "Jordan", "allstar": "LeBron James (All-Star Game photo)"}
    parts = [f"{names[s]}: {cr[s]}" for s in CREDIT.get(sid, [])]
    return ("Photo: " + " · ".join(parts)) if parts else ""


def cut(slot, h, n=""):
    return load_cut(os.path.join(HERE, f"photos_{NAME}", f"_{slot}_cut{n}.png"), h)


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def mix(c, a):
    return tuple(int(v * a + NAVY1[i] * (1 - a)) for i, v in enumerate(c))


def big_title(d, y, lines, size, a, dy, x=80):
    f = A(size)
    for line in lines:
        xx = x
        for s, c in line:
            text(d, (xx, y + dy), s, f, mix(c, a)); xx += tw(d, s, f)
        y += int(size * 1.05)
    return y


def dcard(d, box, fill=CARD, outline=None, r=22):
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=5 if outline else 0)


def count(lt, st, dur, a0, a1):
    if lt < st: return a0
    return int(round(a0 + (a1 - a0) * ease((lt - st) / dur)))


def stamp(d, img, cx, cy, s, lt, st, col=TEAL, size=58, rot=-8):
    if lt < st: return
    k = min(1.0, back((lt - st) / 0.3))
    f = A(size); w = tw(d, s, f) + 60; h = size + 50
    L = Image.new("RGBA", (w + 20, h + 20), (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
    ld.rounded_rectangle((10, 10, w + 10, h + 10), 14, outline=col + (255,), width=8)
    ld.text(((w + 20) // 2, (h + 20) // 2), s, font=f, fill=col + (255,), anchor="mm")
    sc = 1.6 - 0.6 * k
    L = L.resize((max(1, int(L.width * sc)), max(1, int(L.height * sc)))).rotate(rot, expand=True, resample=Image.BICUBIC)
    img.paste(L, (int(cx - L.width / 2), int(cy - L.height / 2)), L)


def padlock(d, cx, cy, s, col, open_=False):
    """simple padlock icon: shackle + body"""
    sh = int(s * 0.38); bw = int(s * 0.9); bh = int(s * 0.7)
    oy = -int(s * 0.18) if open_ else 0
    d.arc((cx - sh, cy - bh // 2 - sh * 2 + 10 + oy, cx + sh, cy - bh // 2 + 10 + oy), 180, 360, fill=col, width=max(6, s // 9))
    d.line((cx - sh, cy - bh // 2 - sh + 10 + oy, cx - sh, cy - bh // 2 + 6), fill=col, width=max(6, s // 9))
    d.line((cx + sh, cy - bh // 2 - sh + 10 + oy, cx + sh, cy - bh // 2 + 6), fill=col, width=max(6, s // 9))
    d.rounded_rectangle((cx - bw // 2, cy - bh // 2, cx + bw // 2, cy + bh // 2), 10, fill=col)
    d.ellipse((cx - 9, cy - 14, cx + 9, cy + 4), fill=INK); d.rectangle((cx - 4, cy, cx + 4, cy + 18), fill=INK)


def num_chip(d, n, lt):
    pill(d, 80, 425, f"RECORD {n} / 4", 34, fg=INK, bgc=TEAL)
    for i in range(4):
        x = W - 90 - (3 - i) * 46
        d.rounded_rectangle((x, 410, x + 30, 440), 6, fill=TEAL if i < n else (50, 64, 110))


def draw(v, img, d, sid, lt, dur, a, dy):
    cl = credit_text(sid)
    if cl: text(d, (W // 2, H - 132), cl, M(18, 600), (150, 160, 185), "mm")

    if sid == "hook":
        big_title(d, 200, [[("BUILT TO", WHITE)], [("LAST ", WHITE), ("FOREVER", GOLD)]], 140, a, dy)
        tiles = [("15,806", "ASSISTS"), ("3,265", "STEALS"), ("11", "TITLES"), ("1,192", "STRAIGHT GAMES")]
        st0 = 0.6
        for i, (n, lab) in enumerate(tiles):
            st = st0 + i * 0.35
            if lt < st: continue
            x0 = 70 + (i % 2) * 480; y0 = 560 + (i // 2) * 400 + slide(lt, st, 300)
            dcard(d, (x0, y0, x0 + 450, y0 + 360), outline=GOLD if i == 0 else None)
            padlock(d, x0 + 225, y0 + 110, 90, GOLD)
            text(d, (x0 + 225, y0 + 240), n, A(84), WHITE, "mm")
            text(d, (x0 + 225, y0 + 315), lab, M(28, 900), TEAL, "mm")

    elif sid == "assists":
        num_chip(d, 1, lt)
        big_title(d, 200, [[("ASSISTS", GOLD)]], 140, a, dy)
        st = at("assists", "15,806") - 0.6
        if lt > st:
            text(d, (80, 520), "JOHN STOCKTON", M(40, 900), WHITE, "lm")
            text(d, (80, 650), f"{count(lt, st, 0.9, 0, 15806):,}", A(170), GOLD, "lm")
            text(d, (80, 760), "career assists · NBA record", M(30, 800), GREY, "lm")
        sc = (W - 200) / 15806.0
        rows = [("STOCKTON", 15806, GOLD, st), ("CHRIS PAUL (retired, No. 2)", 12552, CP3, at("assists", "Paul") - 0.3)]
        for i, (lab, val, col, s0) in enumerate(rows):
            if lt < s0: continue
            y = 860 + i * 180
            text(d, (80, y), lab, M(32, 900), WHITE, "lm")
            wpx = int(val * sc * ease((lt - s0) / 0.8))
            d.rounded_rectangle((80, y + 30, 80 + max(20, wpx), y + 120), 14, fill=col)
            text(d, (100, y + 75), f"{count(lt, s0, 0.8, 0, val):,}", A(60), INK, "lm")
        s3 = at("assists", "3,254") - 0.4
        if lt > s3:
            x1 = 80 + int(12552 * sc); x2 = 80 + int(15806 * sc); yb = 1190
            d.line((x1, yb, x2, yb), fill=TEAL, width=6)
            d.line((x1, yb - 25, x1, yb + 25), fill=TEAL, width=6); d.line((x2, yb - 25, x2, yb + 25), fill=TEAL, width=6)
            for k in range(1060, yb, 26): d.line((x1, k, x1, k + 12), fill=TEAL, width=4)
        stamp(d, img, W // 2 + 120, 1320, "GAP: 3,254", lt, s3, TEAL, 70, rot=-5)

    elif sid == "steals":
        num_chip(d, 2, lt)
        big_title(d, 200, [[("STEALS", GOLD)]], 140, a, dy)
        st = at("steals", "3,265") - 0.6
        if lt > st:
            text(d, (80, 600), f"{count(lt, st, 0.8, 0, 3265):,}", A(170), GOLD, "lm")
            text(d, (520, 580), "STOCKTON", M(40, 900), WHITE, "lm")
            text(d, (520, 630), "NBA record", M(30, 800), GREY, "lm")
        # block grids: 1 block = 100 steals
        def grid(y0, val, col, s0, lab):
            if lt < s0: return
            text(d, (80, y0 - 40), lab, M(30, 900), WHITE, "lm")
            n_full = val // 100; frac = (val % 100) / 100.0
            shown = int((n_full + 1) * ease((lt - s0) / 1.0))
            for i in range(min(shown, n_full + 1)):
                c, r = i % 12, i // 12
                x = 80 + c * 76; y = y0 + r * 76
                if i < n_full: d.rounded_rectangle((x, y, x + 64, y + 64), 8, fill=col)
                elif frac > 0:
                    d.rounded_rectangle((x, y, x + 64, y + 64), 8, outline=col, width=4)
                    d.rounded_rectangle((x, y, x + int(64 * frac), y + 64), 8, fill=col)
        grid(760, 3265, GOLD, st + 0.3, "STOCKTON · 1 block = 100 steals")
        grid(1080, 2728, CP3, at("steals", "Paul") - 0.4, "CHRIS PAUL · No. 2")
        stamp(d, img, 790, 1350, "537 BEHIND", lt, at("steals", "537") - 0.3, TEAL, 64, rot=6)

    elif sid == "rings":
        num_chip(d, 3, lt)
        big_title(d, 200, [[("TITLES", GOLD)]], 140, a, dy)
        st = at("rings", "11") - 0.6
        if lt > st:
            text(d, (80, 520), "BILL RUSSELL · CELTICS", M(38, 900), WHITE, "lm")
            shown = int(11 * ease((lt - st) / 1.1) + 0.999) if lt > st else 0
            for i in range(shown):
                c, r = i % 6, i // 6
                cx = 140 + c * 160; cy = 650 + r * 160
                d.ellipse((cx - 62, cy - 62, cx + 62, cy + 62), outline=GOLD, width=16)
                d.ellipse((cx - 30, cy - 75, cx + 30, cy - 45), fill=CELT, outline=GOLD, width=4)
            if lt > st + 1.1:
                text(d, (W - 80, 820), "11", A(150), GOLD, "rm")
                text(d, (W - 80, 905), "in 13 seasons", M(28, 900), GREY, "rm")
        s2 = at("rings", "Jordan") - 0.3
        if lt > s2:
            nice_sticker(img, cut("mj_97", 420), W - 360 + slide(lt, s2, 500), 960, shadow=(120, 20, 30))
            d = ImageDraw.Draw(img)
            x0 = 60 - slide(lt, s2, 600)
            dcard(d, (x0, 990, x0 + 600, 1150), outline=BULLS)
            text(d, (x0 + 40, 1070), "6", A(120), BULLS, "lm")
            text(d, (x0 + 150, 1045), "MICHAEL JORDAN", M(32, 900), WHITE, "lm")
            text(d, (x0 + 150, 1095), "the GOAT, 5 short", M(26, 800), GREY, "lm")
        s3 = at("rings", "Sam") - 0.3
        if lt > s3:
            x0 = 60 - slide(lt, s3, 600)
            dcard(d, (x0, 1180, x0 + 600, 1340), outline=CELT)
            text(d, (x0 + 40, 1260), "10", A(120), CELT, "lm")
            text(d, (x0 + 200, 1235), "SAM JONES", M(32, 900), WHITE, "lm")
            text(d, (x0 + 200, 1285), "No. 2 · Russell's teammate", M(26, 800), GREY, "lm")

    elif sid == "ironman":
        num_chip(d, 4, lt)
        big_title(d, 200, [[("STRAIGHT ", WHITE), ("GAMES", GOLD)]], 130, a, dy)
        st = at("ironman", "1,192") - 0.6
        if lt > st:
            text(d, (80, 600), f"{count(lt, st, 0.9, 0, 1192):,}", A(180), GOLD, "lm")
            text(d, (560, 570), "A.C. GREEN", M(42, 900), WHITE, "lm")
            text(d, (560, 625), "games in a row · record", M(28, 800), GREY, "lm")
        s1 = at("ironman", "1986") - 0.3
        if lt > s1:
            y = 790; k = ease((lt - s1) / 0.8)
            d.line((110, y, 110 + int(860 * k), y), fill=GREY, width=6)
            for i, (yr, x) in enumerate([("NOV 1986", 110), ("APR 2001", 970)]):
                if i == 1 and k < 0.95: continue
                d.ellipse((x - 18, y - 18, x + 18, y + 18), fill=TEAL, outline=WHITE, width=4)
                text(d, (x, y + 50), yr, M(26, 900), GREY, "mm")
            if k > 0.95: text(d, (540, y - 40), "14½ seasons without missing one", M(28, 800), WHITE, "mm")
        sc = (W - 200) / 1192.0
        rows = [("A.C. GREEN · record", 1192, GOLD, at("ironman", "1,192")), ("RANDY SMITH · old record", 906, LAK, at("ironman", "906") - 0.5),
                ("MIKAL BRIDGES · longest active, end of 2025-26", 638, KNX, at("ironman", "638") - 0.6)]
        for i, (lab, val, col, s0) in enumerate(rows):
            if lt < s0: continue
            y = 940 + i * 150
            text(d, (80, y), lab, M(28, 900), WHITE, "lm")
            wpx = int(val * sc * ease((lt - s0) / 0.8))
            d.rounded_rectangle((80, y + 25, 80 + max(20, wpx), y + 100), 12, fill=col)
            text(d, (100, y + 63), f"{count(lt, s0, 0.8, 0, val):,}", A(50), INK, "lm")

    elif sid == "take":
        big_title(d, 200, [[("THE ", WHITE), ("TAKE:", GOLD)]], 150, a, dy)
        if lt > 0.3:
            dcard(d, (60, 400, W - 60, 560), fill=GOLD)
            padlock(d, 140, 485, 80, INK)
            text(d, (220, 480), "15,806", A(100), INK, "lm")
            text(d, (590, 480), "SAFEST", M(52, 900), INK, "lm")
        st = at("take", "10") - 0.4
        if lt > st:
            x0 = 60 + slide(lt, st, 700)
            dcard(d, (x0, 590, W - 60 + (x0 - 60), 870), outline=TEAL)
            parts = [("10", "AST/G"), ("×", ""), ("82", "GAMES"), ("×", ""), ("19", "SEASONS")]
            xx = x0 + 50
            for s, lab in parts:
                f = A(84) if lab else A(60)
                text(d, (xx, 690), s, f, WHITE if lab else GREY, "lm")
                if lab: text(d, (xx, 770), lab, M(22, 900), TEAL, "lm")
                xx += tw(d, s, f) + (60 if lab else 40)
            s2 = at("take", "short") - 0.5
            if lt > s2:
                text(d, (x0 + 50, 830), "= 15,580 → still 226 short", M(34, 900), GOLD, "lm")
        s3 = at("take", "LeBron") - 0.3
        if lt > s3:
            nice_sticker(img, cut("allstar", 470), W - 400, 900, shadow=(40, 80, 160))
            d = ImageDraw.Draw(img)
            dcard(d, (60, 930, 640, 1150))
            text(d, (90, 975), "LeBRON JAMES", M(30, 900), WHITE, "lm")
            text(d, (90, 1015), "best active passer", M(24, 800), GREY, "lm")
            text(d, (90, 1095), "3,500+ BEHIND", A(76), TEAL, "lm")

    elif sid == "outro":
        big_title(d, 200, [[("WHICH ONE", WHITE)], [("FALLS ", WHITE), ("FIRST?", GOLD)]], 140, a, dy)
        opts = [("A", "15,806 AST"), ("B", "3,265 STL"), ("C", "11 TITLES"), ("D", "1,192 GAMES")]
        for i, (k, s) in enumerate(opts):
            st = 0.3 + i * 0.2
            if lt < st: continue
            y = 560 + i * 170; x0 = 80 + slide(lt, st, 500)
            dcard(d, (x0, y, W - 80 + (x0 - 80), y + 140))
            d.ellipse((x0 + 25, y + 25, x0 + 115, y + 115), fill=GOLD)
            text(d, (x0 + 70, y + 72), k, A(60), INK, "mm")
            text(d, (x0 + 150, y + 72), s, A(70), WHITE, "lm")
            padlock(d, W - 160 + (x0 - 80), y + 78, 60, TEAL)
        if lt > at("outro", "Tell") - 0.3:
            pill(d, 80, 1300, "A, B, C or D? Tell us below", 40, fg=INK, bgc=GOLD)
