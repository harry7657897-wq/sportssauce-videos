"""Klay Thompson passes Ray Allen for No. 3 all-time in 3-pointers — milestone format, dark navy + gold."""
import os, math, json as _json
import ss2
HERE = os.path.dirname(os.path.abspath(__file__))
NAVY1 = (16, 30, 70); NAVY2 = (4, 9, 26); GOLD = (253, 185, 39); WHITE = (248, 248, 245)
GREY = (150, 165, 200); CARD = (24, 42, 88); RED = (200, 16, 46); INK = (10, 12, 20)
ss2.set_theme(bg1=NAVY1, bg2=NAVY2, card=CARD, acc=GOLD, neg=RED, white=WHITE, grey=GREY, ink=INK,
              bar=GOLD, handle=GOLD, src=(120, 135, 170), credit_size=17, jersey_alpha=14,
              music="lofi", music_level=0.13, sfx_level=0.22)
from ss2 import *
from cutouts import load_cut, nice_sticker as _ns
def nice_sticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return _ns(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); _ns(c, layer, x, y, shadow); img.paste(c, (0, 0), c)

NAME = "klaypass"
DATE = ""
JERSEY = "3"
SPEED = 1.1
SOURCE = "Sources: NBA.com · ESPN · AP · StatMuse"

# ---- tonight's verified numbers (filled after the game) ----

GAP = {"hook": 0.3, "night": 0.25, "ladder": 0.25, "pace": 0.3, "comeback": 0.3, "heat": 0.3, "take": 0.3}

SCENES = [
    ("hook",
     "Klay Thompson just passed Ray Allen. He is now number three all-time in made threes.",
     "Klay Thompson just passed Ray Allen. He is now No. 3 all-time in made threes."),
    ("night",
     "And it didn't come easy. He missed his first seven threes against the Wizards. Then, in the third quarter, he hit the two he needed.",
     "And it didn't come easy. He missed his first seven threes against the Wizards. Then, in the third quarter, he hit the two he needed."),
    ("ladder",
     "Only Steph Curry and James Harden have made more. Ray Allen slides to fourth.",
     "Only Steph Curry and James Harden have made more. Ray Allen slides to fourth."),
    ("pace",
     "And Klay got there way faster. Ray Allen played thirteen hundred games. Klay needed nearly three hundred fifty fewer.",
     "And Klay got there way faster. Ray Allen played 1,300 games. Klay needed nearly 350 fewer."),
    ("comeback",
     "All after a torn A C L and a torn Achilles cost him two full seasons.",
     "All after a torn ACL and a torn Achilles cost him two full seasons."),
    ("heat",
     "And he did it for the Heat. The same team Ray Allen saved with that corner three in the twenty thirteen Finals.",
     "And he did it for the Heat. The same team Ray Allen saved with that corner three in the 2013 Finals."),
    ("take",
     "The take: Klay is the better shooter. More threes per game, three point one to two point three. And a better percentage.",
     "The take: Klay is the better shooter. More threes per game, 3.1 to 2.3. And a better percentage."),
    ("outro",
     "So, Klay or Ray? Comment your pick, and follow Sports Sauce for more.",
     "So, Klay or Ray? Comment your pick, and follow Sports Sauce for more."),
]

_W = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten"}
def _words(n):
    """2,975 -> 'two thousand, nine hundred seventy-five' (2,900s only needed)."""
    t = {70: "seventy", 80: "eighty", 90: "ninety"}
    r = n - 2900; tens, ones = (r // 10) * 10, r % 10
    tail = t[tens] + (f"-{_W[ones]}" if ones else "")
    return f"two thousand, nine hundred {tail}"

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


CUES = [("hook", "boom", at("hook", "passed")), ("hook", "riser", at("hook", "No.") - 1.0), ("hook", "boom", at("hook", "No.")),
        ("night", "tick", at("night", "seven")), ("night", "whoosh", at("night", "third") - 0.2), ("night", "crowd", at("night", "needed") - 0.2),
        ("ladder", "tick", at("ladder", "Curry")), ("ladder", "tick", at("ladder", "Harden")), ("ladder", "whoosh", at("ladder", "slides")),
        ("pace", "tick", at("pace", "1,300")), ("pace", "boom", at("pace", "350")),
        ("comeback", "tick", at("comeback", "ACL")), ("comeback", "tick", at("comeback", "Achilles")), ("comeback", "boom", at("comeback", "two")),
        ("heat", "whoosh", 0.0), ("heat", "crowd", at("heat", "corner") - 0.2),
        ("take", "boom", 0.2), ("take", "tick", at("take", "3.1")), ("take", "tick", at("take", "percentage")),
        ("outro", "tick", at("outro", "Comment"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["k_rio", "ray_heat"], "night": ["k_gsw"], "ladder": ["curry", "harden_bkn", "k_rio", "ray_heat"],
                "pace": ["ray_bos", "k_rio"], "comeback": ["k_gsw"], "heat": ["ray_heat"], "take": ["k_rio", "ray_bos"],
                "outro": ["k_gsw", "ray_heat"]}


def draw_credits(d, sid):
    names = []
    for s in SCENE_PHOTOS.get(sid, []):
        c = PHOTO_CREDITS.get(s)
        if c and c not in names: names.append(c)
    if not names: return
    f = M(17, 600); col = ss2.TH["src"]
    full = "Photos: " + " · ".join(names) + ", via Wikimedia Commons"
    if tw(d, full, f) <= W - 80:
        text(d, (W // 2, H - 128), full, f, col, "mm"); return
    l1 = "Photos: " + " · ".join(names[:2]); l2 = " · ".join(names[2:]) + (", " if names[2:] else "") + "via Wikimedia Commons"
    f = M(15, 600)
    text(d, (W // 2, H - 141), l1, f, col, "mm"); text(d, (W // 2, H - 122), l2, f, col, "mm")


CUT = {"k_rio": "_k_rio_cut2.png", "ray_heat": "_ray_heat_cut.png", "ray_bos": "_ray_bos_cut2.png",
       "curry": "_curry_cut.png", "harden_bkn": "_harden_bkn_cut.png", "k_gsw": "_k_gsw_cut2.png"}
def cut(slot, h): return load_cut(f"{HERE}/photos_{NAME}/{CUT[slot]}", h)


HEADBOX = {"curry": (0.15, 0.0, 0.6), "harden_bkn": (0.26, 0.43, 0.48), "ray_heat": (0.2, 0.0, 0.55), "k_rio": (0.22, 0.0, 0.42)}
_heads = {}
def head(slot, size):
    k = (slot, size)
    if k in _heads: return _heads[k]
    c = Image.open(f"{HERE}/photos_{NAME}/{CUT[slot]}").convert("RGBA"); c = c.crop(c.getbbox())
    c = c.resize((int(c.width * 900 / c.height), 900), Image.LANCZOS)
    fx, fy, fw = HEADBOX.get(slot, (0.05, 0.0, 0.9))
    w = int(c.width * fw); x0 = int(c.width * fx); y0 = int(c.height * fy)
    sq = c.crop((x0, y0, x0 + w, y0 + w)).resize((size, size), Image.LANCZOS)
    m = Image.new("L", (size, size), 0); ImageDraw.Draw(m).ellipse((0, 0, size - 1, size - 1), fill=255)
    bg = Image.new("RGBA", (size, size), (40, 62, 120, 255)); bg.alpha_composite(sq)
    out = Image.new("RGBA", (size, size), (0, 0, 0, 0)); out.paste(bg, (0, 0), m)
    _heads[k] = out; return out


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def big_title(d, y, lines, size, a, dy):
    """lines: list of [(text, colour)] — Anton, uppercase, left aligned."""
    f = A(size)
    for line in lines:
        x = 80
        for s, c in line:
            c = tuple(int(v * a + NAVY1[i] * (1 - a)) for i, v in enumerate(c))
            text(d, (x, y + dy), s, f, c); x += tw(d, s, f)
        y += int(size * 1.05)
    return y


def dcard(d, box, fill=CARD, outline=None, r=26):
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=5 if outline else 0)


def count(lt, st, dur, a0, a1):
    if lt < st: return a0
    return int(round(a0 + (a1 - a0) * ease((lt - st) / dur)))


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        big_title(d, 210, [[("KLAY PASSES", WHITE)], [("RAY ALLEN.", GOLD)]], 128, a, dy)
        r = cut("ray_heat", 620)
        nice_sticker(img, r, -30 - slide(lt, 0.1), 1440 - r.height, RED)
        k = cut("k_rio", 980)
        nice_sticker(img, k, W - k.width + 20 + slide(lt, 0.0), 1440 - k.height, GOLD)
        d = ImageDraw.Draw(img)
        st = at("hook", "No.") - 0.15
        if lt > st:
            sc = back((lt - st) / 0.35); s = max(10, int(300 * (1.5 - 0.5 * sc)))
            dcard(d, (60, 560, 470, 900), fill=GOLD)
            text(d, (265, 640), "ALL-TIME 3PM", M(30, 900), INK, "mm")
            text(d, (265, 790), "NO.3", A(min(s, 200)), INK, "mm")

    elif sid == "night":
        big_title(d, 210, [[("NOT ", WHITE), ("EASY.", GOLD)]], 120, a, dy)
        k = cut("k_gsw", 860)
        nice_sticker(img, k, W - k.width + 60, 1440 - k.height, GOLD); d = ImageDraw.Draw(img)
        st = at("night", "missed") - 0.2
        if lt > st:
            x0 = 60 - slide(lt, st, 500)
            dcard(d, (x0, 400, x0 + 580, 680))
            text(d, (x0 + 34, 450), "FIRST 7 THREES", M(28, 800), GREY, "lm")
            for j in range(7):
                on = lt > st + 0.15 + j * 0.12
                cx = x0 + 70 + j * 72
                if on:
                    d.line((cx - 24, 560, cx + 24, 608), fill=RED, width=12); d.line((cx - 24, 608, cx + 24, 560), fill=RED, width=12)
            text(d, (x0 + 34, 650), "MISSED", M(30, 900), RED, "lm")
        st = at("night", "third") - 0.2
        if lt > st:
            x0 = 60 - slide(lt, st, 500)
            dcard(d, (x0, 730, x0 + 580, 1010))
            text(d, (x0 + 34, 780), "THIRD QUARTER", M(28, 800), GREY, "lm")
            punch(d, (x0 + 34, 900), "TIE + PASS", 96, lt, st + 0.1, GOLD, anchor="lm")
            text(d, (x0 + 34, 975), "two threes he needed", M(28, 800), WHITE, "lm")
        st = at("night", "needed") - 0.1
        if lt > st:
            x0 = 60 - slide(lt, st, 500)
            dcard(d, (x0, 1060, x0 + 580, 1300), fill=GOLD)
            text(d, (x0 + 34, 1105), "CAREER THREES", M(28, 900), INK, "lm")
            text(d, (x0 + 34, 1205), f"{count(lt, st, 0.8, 2972, 2974):,}", A(120), INK, "lm")
            text(d, (x0 + 340, 1205), "Allen: 2,973", M(26, 800), INK, "lm")

    elif sid == "ladder":
        big_title(d, 210, [[("ALL-TIME ", WHITE), ("THREES", GOLD)]], 112, a, dy)
        S = at("ladder", "slides") - 0.1
        sw = ease((lt - S) / 0.6) if lt > S else 0.0
        rows = [("curry", "STEPH CURRY", 0, 0), ("harden_bkn", "JAMES HARDEN", 1, 1),
                ("ray_heat", "RAY ALLEN", 2, 2 + sw), ("k_rio", "KLAY THOMPSON", 3, 3 - sw)]
        for slot, nm, rank, pos in sorted(rows, key=lambda r: r[0] == "k_rio"):
            st = 0.1 + rank * 0.18
            if lt < st: continue
            y = int(420 + pos * 215); x0 = 60 + slide(lt, st, 300)
            klay = slot == "k_rio"
            if klay and sw > 0: x0 -= int(math.sin(sw * math.pi) * 40)
            dcard(d, (x0, y, W - 60, y + 190), fill=(60, 48, 20) if klay else CARD, outline=GOLD if klay else None)
            shown = (3 if sw > 0.5 else 4) if klay else (4 if slot == "ray_heat" and sw > 0.5 else rank + 1)
            d.ellipse((x0 + 26, y + 60, x0 + 96, y + 130), fill=GOLD if klay else WHITE)
            text(d, (x0 + 61, y + 97), str(shown), A(44), INK, "mm")
            h = head(slot, 150); img.paste(h, (x0 + 120, y + 20), h); d = ImageDraw.Draw(img)
            text(d, (x0 + 300, y + 95), nm, A(56), GOLD if klay else WHITE, "lm")
            if slot == "ray_heat":
                text(d, (W - 100, y + 95), "2,973", A(48), GREY, "rm")

    elif sid == "pace":
        big_title(d, 210, [[("WAY ", WHITE), ("FASTER.", GOLD)]], 120, a, dy)
        bars = [("RAY ALLEN", 1300, "1,300 games", WHITE, at("pace", "1,300") - 0.3, "ray_heat"),
                ("KLAY THOMPSON", 1300 - 347, "~350 fewer", GOLD, at("pace", "Klay", 2) - 0.2, "k_rio")]
        for i, (nm, val, lab, col, st, slot) in enumerate(bars):
            if lt < st: continue
            y = 520 + i * 300; k = ease((lt - st) / 0.7)
            h = head(slot, 130); img.paste(h, (60, y), h); d = ImageDraw.Draw(img)
            text(d, (220, y + 30), nm, M(32, 900), GREY, "lm")
            bw = int((W - 300) * val / 1300 * k)
            d.rounded_rectangle((220, y + 70, 220 + max(bw, 30), y + 140), 18, fill=col)
            text(d, (220, y + 200), lab if k > 0.95 else f"{int(val * k):,}", A(64), col, "lm")
        st = at("pace", "350") + 0.3
        if lt > st:
            stamp_txt = "SAME MARK · FAR FEWER GAMES"
            dcard(d, (60, 1180, W - 60, 1320), fill=GOLD)
            punch(d, (W // 2, 1250), stamp_txt, 50, lt, st, INK)

    elif sid == "comeback":
        big_title(d, 210, [[("THE ", WHITE), ("COMEBACK.", GOLD)]], 120, a, dy)
        k = cut("k_gsw", 900)
        nice_sticker(img, k, W - k.width + 80, 1440 - k.height, RED); d = ImageDraw.Draw(img)
        rows = [("TORN ACL", "2019 Finals", at("comeback", "ACL") - 0.2),
                ("TORN ACHILLES", "2020", at("comeback", "Achilles") - 0.2),
                ("SEASONS MISSED", "2", at("comeback", "two") - 0.2)]
        for i, (lab, val, st) in enumerate(rows):
            if lt < st: continue
            y = 430 + i * 250; x0 = 60 - slide(lt, st, 500)
            dcard(d, (x0, y, x0 + 560, y + 215), fill=CARD if i < 2 else RED)
            text(d, (x0 + 34, y + 55), lab, M(30, 900), GREY if i < 2 else WHITE, "lm")
            punch(d, (x0 + 34, y + 140), val, 92 if i < 2 else 120, lt, st + 0.1, WHITE, anchor="lm")

    elif sid == "heat":
        big_title(d, 210, [[("IN A ", WHITE), ("HEAT", RED)], [("JERSEY.", WHITE)]], 120, a, dy)
        r = cut("ray_heat", 900)
        nice_sticker(img, r, -10 - slide(lt, 0.0), 1440 - r.height, RED); d = ImageDraw.Draw(img)
        st = at("heat", "same") - 0.3
        if lt > st:
            x0 = 560 + slide(lt, st, 500)
            dcard(d, (x0, 620, W - 50, 1100), fill=CARD, outline=GOLD)
            text(d, (x0 + 34, 690), "RAY ALLEN", M(30, 900), GOLD, "lm")
            text(d, (x0 + 34, 790), "THE CORNER", A(64), WHITE, "lm")
            text(d, (x0 + 34, 880), "THREE.", A(64), WHITE, "lm")
            if lt > at("heat", "2013") - 0.3:
                pill(d, x0 + 34, 960, "2013 Finals", 34, fg=INK, bgc=GOLD)
        if lt > 0.8:
            pill(d, 60, 1380, "Photo: Ray Allen with the Heat", 26, fg=WHITE, bgc=RED)

    elif sid == "take":
        big_title(d, 210, [[("THE ", WHITE), ("TAKE:", GOLD)]], 130, a, dy)
        if lt > 0.3:
            text(d, (80, 470), "Klay is a better", M(54, 900), WHITE, "lm")
            text(d, (80, 540), "shooter than Ray.", M(54, 900), GOLD, "lm")
        rows = [("3PM PER GAME", "3.1", "2.3", at("take", "3.1") - 0.3),
                ("CAREER 3P%", "40.9%", "40.0%", at("take", "percentage") - 0.3)]
        for i, (lab, kv, rv, st) in enumerate(rows):
            if lt < st: continue
            y = 640 + i * 300; x0 = 60 + slide(lt, st, 400)
            dcard(d, (x0, y, W - 60, y + 260))
            text(d, (W // 2 + (x0 - 60), y + 45), lab, M(30, 900), GREY, "mm")
            text(d, (x0 + 230, y + 150), kv, A(110), GOLD, "mm")
            text(d, (x0 + 230, y + 225), "KLAY", M(26, 900), GOLD, "mm")
            text(d, (W // 2 + (x0 - 60), y + 150), "vs", M(36, 800), GREY, "mm")
            text(d, (W - 290 + (x0 - 60), y + 150), rv, A(110), WHITE, "mm")
            text(d, (W - 290 + (x0 - 60), y + 225), "RAY", M(26, 900), WHITE, "mm")
        if lt > at("take", "percentage") + 0.5:
            text(d, (W // 2, 1290), "Regular season, career · via StatMuse / ESPN", M(24, 700), GREY, "mm")

    elif sid == "outro":
        big_title(d, 210, [[("KLAY ", GOLD), ("OR ", WHITE), ("RAY?", WHITE)]], 140, a, dy)
        k = cut("k_gsw", 900); r = cut("ray_heat", 720)
        g = int(60 * (1 - ease(lt / 1.5)))
        nice_sticker(img, k, 20 - g, 1440 - k.height, GOLD)
        nice_sticker(img, r, W - r.width - 20 + g, 1440 - r.height, RED)
        d = ImageDraw.Draw(img)
        if lt > at("outro", "Comment") - 0.3:
            pill(d, W // 2, 400, "Comment your pick  ·  Follow @sportssauce", 34, fg=INK, bgc=GOLD, anchor="m")

    draw_credits(ImageDraw.Draw(img), sid)
