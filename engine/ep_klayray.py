"""Klay Thompson closing in on Ray Allen — light editorial style, Heat palette."""
import os, math, json as _json
import ss2
import ep_rodman2 as ed
import ep_fake3 as fk          # polaroid, stamp, basketball, count helpers
HERE = os.path.dirname(os.path.abspath(__file__))
CREAM = (244, 239, 231); INK = (18, 18, 20); RED = (152, 0, 46); GOLD = (249, 160, 27)
GREY = (122, 114, 104); WHITE = (255, 255, 255); BLUSH = (255, 236, 232)
ss2.set_theme(style="light", bg1=CREAM, bg2=CREAM, dots=(222, 212, 198), card=WHITE, acc=RED,
              neg=RED, white=WHITE, grey=GREY, ink=INK, logo=GOLD, bar=RED, handle=INK,
              src=(140, 132, 120), credit_size=17, jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.2,
              font_head=f"{HERE}/fonts/Poppins-ExtraBold.ttf", font_body=f"{HERE}/fonts/Poppins-SemiBold.ttf")
from ss2 import *

NAME = "klayray"
DATE = ""
JERSEY = ""
SPEED = 1.12
SOURCE = "Sources: NBA.com · AP · ESPN"
fk.FOCUS.update({"k_wsu": (0.78, 0.3), "ray_bos": (0.42, 0.28), "k_rio": (0.45, 0.25)})
title, sticker, card = ed.title, ed.sticker, ed.card
polaroid, stamp, basketball, count = fk.polaroid, fk.stamp, fk.basketball, fk.count
GAP = {"hook": 0.3, "gap": 0.25, "ladder": 0.25, "season": 0.25, "pace": 0.3, "jersey": 0.3}

SCENES = [
    ("hook",
     "Klay Thompson is just fourteen threes away from passing a Miami Heat legend.",
     "Klay Thompson is just 14 threes away from passing a Miami Heat legend."),
    ("gap",
     "Ray Allen finished his career with two thousand, nine hundred seventy-three threes. Klay is at two thousand, nine hundred sixty.",
     "Ray Allen finished his career with 2,973 threes. Klay is at 2,960."),
    ("ladder",
     "Pass him, and Klay becomes number three all-time. Only Steph Curry and James Harden would be ahead.",
     "Pass him, and Klay becomes No. 3 all-time. Only Steph Curry and James Harden would be ahead."),
    ("season",
     "And at thirty-six, he's red hot. Sixty-one threes in his first season with Miami, the fastest he's ever reached fifty, at nearly four a game.",
     "And at 36, he's red hot. 61 threes in his first season with Miami, the fastest he's ever reached 50, at nearly four a game."),
    ("pace",
     "At that pace, he could get there in about four games.",
     "At that pace, he could get there in about four games."),
    ("jersey",
     "And he'd do it in a Heat jersey. The team Ray Allen hit his famous corner three for, in Game 6 of the 2013 Finals.",
     "And he'd do it in a Heat jersey. The team Ray Allen hit his famous corner three for, in Game 6 of the 2013 Finals."),
    ("outro",
     "So, how many games will it take? Comment your guess, and follow Sports Sauce for more.",
     "So, how many games will it take? Comment your guess, and follow Sports Sauce for more."),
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


CUES = [("hook", "boom", at("hook", "14")), ("hook", "whoosh", at("hook", "legend") - 0.3),
        ("gap", "tick", at("gap", "2,973")), ("gap", "tick", at("gap", "2,960")),
        ("ladder", "whoosh", at("ladder", "No.") - 0.1), ("ladder", "tick", at("ladder", "Curry")), ("ladder", "tick", at("ladder", "Harden")),
        ("season", "boom", at("season", "red")), ("season", "tick", at("season", "61")), ("season", "tick", at("season", "fastest")),
        ("season", "tick", at("season", "nearly")),
        ("pace", "tick", 0.5), ("pace", "tick", 0.9), ("pace", "tick", 1.3), ("pace", "riser", 0.4), ("pace", "boom", at("pace", "four")),
        ("jersey", "whoosh", 0.0), ("jersey", "crowd", at("jersey", "Game") - 0.2),
        ("outro", "tick", at("outro", "Comment"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["k_rio", "ray_heat"], "gap": ["ray_bos", "k_wsu"], "ladder": ["curry", "harden_bkn", "ray_heat", "k_rio"],
                "season": ["k_rio"], "pace": ["k_wsu"], "jersey": ["ray_heat", "ray_bos"], "outro": ["k_rio", "ray_heat"]}


def credit_line(sid): return ""


def draw_credits(d, sid):
    names = []
    for s in SCENE_PHOTOS.get(sid, []):
        c = PHOTO_CREDITS.get(s)
        if c and c not in names: names.append(c)
    if not names: return
    f = M(17, 600); col = ss2.TH["src"]
    full = "Photos: " + " · ".join(names) + ", via Wikimedia Commons"
    if tw(d, full, f) <= W - 80:
        text(d, (W // 2, H - 100), full, f, col, "mm"); return
    l1 = "Photos: " + " · ".join(names[:2]); l2 = " · ".join(names[2:]) + (", " if names[2:] else "") + "via Wikimedia Commons"
    text(d, (W // 2, H - 121), l1, f, col, "mm"); text(d, (W // 2, H - 98), l2, f, col, "mm")


CUTFILE = {"ray_bos": "_ray_bos_cut2.png"}
_cut = {}
def cut(slot, height):
    k = (slot, height)
    if k not in _cut:
        c = Image.open(f"{HERE}/photos_{NAME}/" + CUTFILE.get(slot, f"_{slot}_cut.png")).convert("RGBA")
        c = c.crop(c.getbbox())
        _cut[k] = c.resize((int(c.width * height / c.height), height), Image.LANCZOS)
    return _cut[k]


HEADBOX = {"curry": (0.15, 0.0, 0.6), "harden_bkn": (0.26, 0.43, 0.48), "ray_heat": (0.2, 0.0, 0.55), "k_rio": (0.22, 0.0, 0.42)}
def head(slot, size):
    """Square head-and-shoulders crop from the cut-out, on a tinted circle."""
    c = cut(slot, 900)
    fx, fy, fw = HEADBOX.get(slot, (0.05, 0.0, 0.9))
    w = int(c.width * fw); x0 = int(c.width * fx); y0 = int(c.height * fy)
    sq = c.crop((x0, y0, x0 + w, y0 + w)).resize((size, size), Image.LANCZOS)
    base = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    m = Image.new("L", (size, size), 0); ImageDraw.Draw(m).ellipse((0, 0, size - 1, size - 1), fill=255)
    bg = Image.new("RGBA", (size, size), (236, 226, 212, 255)); bg.alpha_composite(sq)
    base.paste(bg, (0, 0), m)
    return base


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        title(d, 230, [[("14 threes", ("box", RED))], [("from history.", "ink")]], 104, a, dy)
        k = cut("k_rio", 900)
        sticker(img, k, 10 - slide(lt, 0.05), 1450 - k.height, RED)
        L = at("hook", "legend") - 0.5
        if lt > L:
            r = cut("ray_heat", 720)
            sticker(img, r, W - r.width + 30 + slide(lt, L), 1450 - r.height, INK)
        d = ImageDraw.Draw(img)
        if lt > 0.5:
            pill(d, 60, 1400, "Klay Thompson", 36, fg=WHITE, bgc=RED)
        if lt > L + 0.3:
            pill(d, W - 60 - 410, 1400, "Heat legend: Ray Allen", 30, fg=INK, bgc=GOLD)

    elif sid == "gap":
        title(d, 230, [[("Mind the ", "ink"), ("gap.", ("box", RED))]], 104, a, dy)
        polaroid(img, v, "ray_bos", 270, 560, 300, 250, -5, prog, back(lt / 0.35))
        polaroid(img, v, "k_wsu", 810, 560, 300, 250, 5, prog, back((lt - 0.2) / 0.35))
        d = ImageDraw.Draw(img)
        rows = [("RAY ALLEN · CAREER", 2973, INK, at("gap", "2,973") - 0.6), ("KLAY THOMPSON · NOW", 2960, RED, at("gap", "2,960") - 0.5)]
        for i, (lab, n, col, st) in enumerate(rows):
            if lt < st: continue
            y = 790 + i * 220; x0 = 60 + slide(lt, st, 300)
            card(d, (x0, y, W - 60, y + 195), fill=BLUSH if col == RED else WHITE)
            text(d, (x0 + 36, y + 52), lab, M(28, 700), GREY, "lm")
            text(d, (x0 + 36, y + 128), f"{count(lt, st, 0.9, n):,}", A(100), col, "lm")
            text(d, (W - 100, y + 128), "3PM", A(54), (210, 200, 188), "rm")
        st = at("gap", "2,960") + 0.4
        if lt > st:
            k = ease((lt - st) / 0.6)
            x1, x2, y = 60, W - 60, 1250
            d.rounded_rectangle((x1, y, x2, y + 30), 15, fill=(226, 216, 202))
            fill_to = x1 + (x2 - x1) * (0.6 + 0.37 * k)
            d.rounded_rectangle((x1, y, int(fill_to), y + 30), 15, fill=RED)
            d.line((x2 - 30, y - 14, x2 - 30, y + 44), fill=INK, width=6)
            if k > 0.95:
                pill(d, W // 2, 1310, "13 to tie · 14 to pass", 38, fg=INK, bgc=GOLD, anchor="m")

    elif sid == "ladder":
        title(d, 230, [[("All-time ", "ink"), ("threes.", ("box", RED))]], 96, a, dy)
        S = at("ladder", "No.") - 0.1
        sw = ease((lt - S) / 0.6) if lt > S else 0.0
        rows = [("curry", "Stephen Curry", 0, 0), ("harden_bkn", "James Harden", 1, 1),
                ("ray_heat", "Ray Allen · 2,973", 2, 2 + sw), ("k_rio", "Klay Thompson", 3, 3 - sw)]
        order = sorted(rows, key=lambda r: 0 if r[0] == "k_rio" else -1)  # Klay drawn on top
        for slot, nm, rank, pos in order:
            st = 0.1 + rank * 0.18
            if lt < st: continue
            y = int(470 + pos * 215); x0 = 60 + slide(lt, st, 300)
            klay = slot == "k_rio"
            if klay and sw > 0: x0 -= int(math.sin(sw * math.pi) * 40)
            card(d, (x0, y, W - 60, y + 190), fill=BLUSH if klay else WHITE, outline=RED if klay else INK)
            shown_rank = (3 if klay and sw > 0.5 else 4) if klay else (4 if slot == "ray_heat" and sw > 0.5 else rank + 1)
            d.ellipse((x0 + 26, y + 60, x0 + 96, y + 130), fill=RED if klay else INK)
            text(d, (x0 + 61, y + 97), str(shown_rank), A(40), WHITE, "mm")
            img.paste(h := head(slot, 150), (x0 + 120, y + 20), h); d = ImageDraw.Draw(img)
            text(d, (x0 + 300, y + 95), nm, A(46 if len(nm) < 15 else 40), RED if klay else INK, "lm")
            if klay and sw > 0.9:
                text(d, (x0 + 300, y + 150), "after he passes Allen", M(24, 700), GREY, "lm")
        if lt > at("ladder", "Only") - 0.2:
            pill(d, W // 2, 1340, "Only Curry & Harden ahead", 36, fg=INK, bgc=GOLD, anchor="m")

    elif sid == "season":
        title(d, 230, [[("At 36,", "ink")], [("red hot.", ("box", RED))]], 104, a, dy)
        k = cut("k_rio", 960)
        sticker(img, k, W - k.width + 40, 1450 - k.height, RED); d = ImageDraw.Draw(img)
        rows = [("THREES THIS SEASON", "61", at("season", "61") - 0.2), ("FASTEST TO 50", "Career best", at("season", "fastest") - 0.2),
                ("PER GAME", "≈ 4", at("season", "nearly") - 0.2)]
        for i, (lab, val, st) in enumerate(rows):
            if lt < st: continue
            y = 560 + i * 260; x0 = 60 - slide(lt, st, 500)
            card(d, (x0, y, x0 + 520, y + 225))
            text(d, (x0 + 34, y + 50), lab, M(26, 700), GREY, "lm")
            if val == "61":
                text(d, (x0 + 34, y + 145), str(count(lt, st, 0.9, 61)), A(120), RED, "lm")
                for j in range(5): basketball(d, x0 + 260 + j * 46, y + 145, 18)
            elif val == "≈ 4":
                punch(d, (x0 + 34, y + 145), "~4", 120, lt, st, RED, anchor="lm")
                text(d, (x0 + 230, y + 150), "threes a night", M(30, 700), INK, "lm")
            else:
                punch(d, (x0 + 34, y + 140), val, 72, lt, st, INK, anchor="lm")

    elif sid == "pace":
        title(d, 230, [[("ETA:", ("box", RED))], [("~4 games.", "ink")]], 100, a, dy)
        polaroid(img, v, "k_wsu", 860, 330, 230, 190, 6, prog, back(lt / 0.35)); d = ImageDraw.Draw(img)
        for g in range(4):
            st = 0.3 + g * 0.4
            if lt < st: continue
            x0 = 60 + g * 245; y = 640 - slide(lt, st, -200)
            card(d, (x0, y, x0 + 225, y + 300), fill=BLUSH if g == 3 else WHITE, outline=RED if g == 3 else INK)
            text(d, (x0 + 112, y + 48), f"GAME {g + 1}", M(26, 700), GREY, "mm")
            for j in range(4):
                basketball(d, x0 + 62 + (j % 2) * 100, y + 130 + (j // 2) * 96, 34)
        tot = 2960 + min(14, int(max(0.0, lt - 0.3) / 1.6 * 14))
        if lt > 0.3:
            card(d, (60, 1020, W - 60, 1230))
            text(d, (100, 1068), "KLAY'S CAREER THREES", M(26, 700), GREY, "lm")
            text(d, (100, 1160), f"{tot:,}", A(100), RED if tot >= 2974 else INK, "lm")
            text(d, (W - 100, 1160), "Allen: 2,973", A(48), GREY, "rm")
        if lt > at("pace", "four"):
            stamp(img, "PASSED", W // 2, 1340, lt, at("pace", "four"), RED, 70, -6, fill=WHITE)

    elif sid == "jersey":
        title(d, 230, [[("In a ", "ink"), ("Heat", ("box", RED))], [("jersey.", "ink")]], 104, a, dy)
        r = cut("ray_heat", 820)
        sticker(img, r, -20 - slide(lt, 0.0), 1450 - r.height, GOLD)
        polaroid(img, v, "ray_bos", 860, 560, 230, 260, 6, prog, back((lt - 0.3) / 0.35)); d = ImageDraw.Draw(img)
        st = at("jersey", "Ray") - 0.3
        if lt > st:
            x0 = 520 + slide(lt, st, 500)
            card(d, (x0, 800, W - 50, 1220), fill=INK, outline=INK)
            text(d, (x0 + 34, 860), "RAY ALLEN", M(28, 700), GOLD, "lm")
            text(d, (x0 + 34, 940), "The corner", A(56), WHITE, "lm")
            text(d, (x0 + 34, 1010), "three.", A(56), WHITE, "lm")
            if lt > at("jersey", "Game") - 0.2:
                pill(d, x0 + 34, 1080, "2013 Finals · Game 6", 28, fg=INK, bgc=GOLD)
        if lt > at("jersey", "Heat") - 0.1:
            pill(d, 60, 1390, "Miami Heat · 2012–14", 32, fg=WHITE, bgc=RED)

    elif sid == "outro":
        title(d, 230, [[("How many", "ink")], [("games?", ("box", RED))]], 112, a, dy)
        k = cut("k_rio", 520); r = cut("ray_heat", 480)
        gap = int(50 * (1 - ease(lt / 1.5)))
        sticker(img, k, 70 - gap, 1010 - k.height, RED); sticker(img, r, W - r.width - 60 + gap, 1010 - r.height, INK)
        d = ImageDraw.Draw(img)
        for i, (s, col) in enumerate([("1–2", GOLD), ("3–4", RED), ("5+", INK)]):
            st = at("outro", "Comment") - 0.4 + i * 0.15
            if lt < st: continue
            x = 60 + i * 330; y = 1060 + slide(lt, st, -160)
            card(d, (x, y, x + 300, y + 200), fill=col)
            text(d, (x + 150, y + 85), s, A(84), INK if col == GOLD else WHITE, "mm")
            text(d, (x + 150, y + 160), "GAMES", M(24, 700), INK if col == GOLD else WHITE, "mm")
        if lt > at("outro", "follow") - 0.2:
            text(d, (W // 2, 1320), "Comment your guess · Follow @sportssauce", M(30, 700), GREY, "mm")

    draw_credits(ImageDraw.Draw(img), sid)
