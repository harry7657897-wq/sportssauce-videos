"""Kevin Durant is 535 points behind Kobe Bryant for No. 4 all-time — milestone countdown, dark maroon-black + Rockets red + gold."""
import os, math, json as _json
import ss2
HERE = os.path.dirname(os.path.abspath(__file__))
BG1 = (52, 16, 26); BG2 = (10, 5, 9); GOLD = (250, 192, 48); WHITE = (248, 246, 242)
GREY = (190, 160, 165); CARD = (70, 26, 38); RED = (206, 17, 65); INK = (14, 8, 10); PURP = (130, 90, 190)
ss2.set_theme(bg1=BG1, bg2=BG2, card=CARD, acc=GOLD, neg=RED, white=WHITE, grey=GREY, ink=INK,
              bar=RED, handle=GOLD, src=(170, 130, 140), credit_size=17, jersey_alpha=12,
              music="lofi", music_level=0.13, sfx_level=0.22)
from ss2 import *
from PIL import ImageFilter

NAME = "kdkobe"
DATE = ""
JERSEY = ""
SPEED = 1.18
SOURCE = "Sources: ESPN · NBA.com · Yahoo Sports · AP · SI · Basketball Insiders"

GAP = {"hook": 0.3, "count": 0.3, "ladder": 0.3, "jordan": 0.3, "pace": 0.3, "take": 0.3}

SCENES = [
    ("hook",
     "Five hundred thirty-five points. That's all that separates Kevin Durant from Kobe Bryant, all-time.",
     "535 points. That's all that separates Kevin Durant from Kobe Bryant, all-time."),
    ("count",
     "Kobe finished with thirty-three thousand, six hundred forty-three. Durant is at thirty-three thousand, one hundred eight, after a season-high thirty-three.",
     "Kobe finished with 33,643. Durant is at 33,108, after a season-high 33."),
    ("ladder",
     "Only four players have ever scored more. LeBron, Kareem, Karl Malone, and Kobe.",
     "Only 4 players have ever scored more. LeBron, Kareem, Karl Malone, and Kobe."),
    ("jordan",
     "And Michael Jordan? Durant already passed him, last March, with the game-winning basket.",
     "And Michael Jordan? Durant already passed him, last March, with the game-winning basket."),
    ("pace",
     "This season he's scoring twenty-one point three a game for the nineteen and five Rockets. At that pace, he passes Kobe in about twenty-six games.",
     "This season he's scoring 21.3 a game for the 19-5 Rockets. At that pace, he passes Kobe in about 26 games."),
    ("take",
     "The take: number four is a lock. Number three is not. Malone is three thousand, eight hundred twenty ahead. That's about one hundred eighty games, over two full seasons.",
     "The take: No. 4 is a lock. No. 3 is not. Malone is 3,820 ahead. That's about 180 games, over two full seasons."),
    ("outro",
     "When does he pass Kobe? January, February, or later? Comment below, and follow Sports Sauce.",
     "When does he pass Kobe? January, February, or later? Comment below, and follow Sports Sauce."),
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


CUES = [("hook", "boom", 0.1), ("hook", "riser", max(0.0, at("hook", "Kobe") - 1.0)), ("hook", "boom", at("hook", "all-time")),
        ("count", "tick", at("count", "33,643")), ("count", "boom", at("count", "33,108")), ("count", "tick", at("count", "season-high")),
        ("ladder", "tick", at("ladder", "LeBron")), ("ladder", "tick", at("ladder", "Kareem")),
        ("ladder", "tick", at("ladder", "Malone")), ("ladder", "boom", at("ladder", "Kobe")),
        ("jordan", "whoosh", 0.0), ("jordan", "boom", at("jordan", "passed")), ("jordan", "crowd", at("jordan", "game-winning") - 0.2),
        ("pace", "tick", at("pace", "21.3")), ("pace", "tick", at("pace", "19-5")), ("pace", "boom", at("pace", "26")),
        ("take", "boom", 0.2), ("take", "tick", at("take", "3,820")), ("take", "boom", at("take", "180")),
        ("outro", "tick", at("outro", "Comment"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["kd"], "count": [], "ladder": [], "jordan": ["mj_97", "kd"],
                "pace": ["kd"], "take": [], "outro": ["kd"]}
WHO = {"kd": "Kevin Durant", "mj_97": "Michael Jordan"}


def draw_credits(d, sid):
    slots = SCENE_PHOTOS.get(sid, [])
    if not slots: return
    if len(slots) > 1:
        s = "Photos: " + " · ".join(f"{WHO[x]}: {PHOTO_CREDITS[x]}" for x in slots) + ", via Wikimedia Commons"
    else:
        s = f"Photo: {PHOTO_CREDITS[slots[0]]}, via Wikimedia Commons"
    text(d, (W // 2, H - 128), s, M(17 if len(s) < 95 else 15, 600), ss2.TH["src"], "mm")


FOCUS = {"kd": (0.62, 0.45), "mj_97": (0.5, 0.25)}
def polaroid(img, v, slot, cx, cy, w, h, rot, prog, appear=1.0, caption=None):
    if appear <= 0: return
    ph = v.photos.ken(slot, (w, h), prog, focus=FOCUS.get(slot, (0.5, 0.4)), zoom=(1.0, 1.08))
    pad, bot = 20, 70
    fr = Image.new("RGBA", (w + pad * 2, h + pad + bot), (255, 255, 255, 255))
    fr.paste(ph, (pad, pad))
    if caption:
        fd = ImageDraw.Draw(fr); fd.text((fr.width // 2, h + pad + bot // 2), caption, font=A(38), fill=INK, anchor="mm")
    tape = Image.new("RGBA", (130, 40), (236, 222, 180, 210)).rotate(-8, expand=True)
    fr.alpha_composite(tape, ((fr.width - tape.width) // 2, 0))
    sc = 0.85 + 0.15 * min(1.0, appear)
    fr = fr.resize((int(fr.width * sc), int(fr.height * sc)))
    fr = fr.rotate(rot, expand=True, resample=Image.BICUBIC)
    sh = Image.new("RGBA", fr.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 110), (0, 0), fr.split()[3])
    sh = sh.filter(ImageFilter.GaussianBlur(10))
    x, y = cx - fr.width // 2, cy - fr.height // 2
    img.paste(sh, (x + 10, y + 14), sh); img.paste(fr, (x, y), fr)


def fullbleed(img, v, slot, prog, y0=0, h=1250):
    """Photo across the top, fading into the background."""
    ph = v.photos.ken(slot, (W, h), prog, focus=FOCUS.get(slot, (0.5, 0.4)), zoom=(1.0, 1.1)).convert("RGB")
    ph = Image.blend(ph, Image.new("RGB", ph.size, BG1), 0.25)
    g = Image.linear_gradient("L").resize((W, h)).point(lambda q: 255 if q < 120 else max(0, int(255 - (q - 120) * 1.9)))
    img.paste(ph, (0, y0), g)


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
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=5 if outline else 0)


def count(lt, st, dur, a0, a1):
    if lt < st: return a0
    return int(round(a0 + (a1 - a0) * ease((lt - st) / dur)))


def gap_bar(d, y, lt, st):
    """Horizontal gauge: Jordan 32,292 -> Kobe 33,643, Durant marker at 33,108."""
    x0, x1 = 80, W - 80
    lo, hi = 32000, 33800
    def X(v): return int(x0 + (x1 - x0) * (v - lo) / (hi - lo))
    k = ease((lt - st) / 0.9)
    d.rounded_rectangle((x0, y, x1, y + 44), 22, fill=CARD)
    d.rounded_rectangle((x0, y, max(x0 + 44, int(x0 + (X(33108) - x0) * k)), y + 44), 22, fill=RED)
    for v, lab, col in [(32292, "JORDAN", GREY), (33643, "KOBE", GOLD)]:
        d.line((X(v), y - 20, X(v), y + 64), fill=col, width=6)
        text(d, (X(v), y + 100), lab, M(26, 900), col, "mm")
        text(d, (X(v), y + 136), f"{v:,}", M(24, 800), col, "mm")
    if k > 0.95:
        text(d, (X(33108), y - 44), "KD", A(48), WHITE, "mm")


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        fullbleed(img, v, "kd", prog, 120, 1000)
        d = ImageDraw.Draw(img)
        sc = back(min(1.0, lt / 0.35)); s = max(40, int(330 * (1.4 - 0.4 * sc)))
        text(d, (80, 1000), "535", A(min(s, 330)), GOLD, "lm", stroke=4, sfill=INK)
        if lt > 0.5:
            text(d, (85, 1185), "POINTS BEHIND", A(84), WHITE, "lm")
        if lt > at("hook", "Kobe") - 0.2:
            text(d, (85, 1280), "KOBE BRYANT", A(84), RED, "lm", stroke=3, sfill=INK)
        if lt > at("hook", "all-time") - 0.2:
            pill(d, 80, 1360, "For No. 4 all-time in points", 32, fg=INK, bgc=GOLD)

    elif sid == "count":
        big_title(d, 200, [[("THE ", WHITE), ("GAP.", GOLD)]], 120, a, dy)
        st = at("count", "33,643") - 0.3
        if lt > st:
            x0 = 60 - slide(lt, st, 600)
            dcard(d, (x0, 400, W - 60, 620), outline=GOLD)
            text(d, (x0 + 40, 450), "KOBE BRYANT · FINAL", M(30, 900), GOLD, "lm")
            text(d, (x0 + 40, 555), f"{count(lt, st, 0.8, 30000, 33643):,}", A(120), WHITE, "lm")
            text(d, (W - 100, 555), "No. 4", A(70), GOLD, "rm")
        st = at("count", "33,108") - 0.3
        if lt > st:
            x0 = 60 + slide(lt, st, 600)
            dcard(d, (x0, 650, W - 60, 870), fill=RED)
            text(d, (x0 + 40, 700), "KEVIN DURANT · ACTIVE", M(30, 900), WHITE, "lm")
            text(d, (x0 + 40, 805), f"{count(lt, st, 0.8, 30000, 33108):,}", A(120), WHITE, "lm")
            text(d, (W - 100, 805), "No. 5", A(70), WHITE, "rm")
        if lt > at("count", "season-high") - 0.6:
            gap_bar(d, 1010, lt, at("count", "season-high") - 0.6)
        if lt > at("count", "season-high") - 0.2:
            pill(d, W // 2, 1250, "Latest: season-high 33 vs Clippers", 32, fg=INK, bgc=GOLD, anchor="m")

    elif sid == "ladder":
        big_title(d, 190, [[("THE ", WHITE), ("TOP 5.", GOLD)]], 120, a, dy)
        rows = [("1", "LEBRON JAMES", "ACTIVE", WHITE, at("ladder", "LeBron") - 0.3),
                ("2", "KAREEM ABDUL-JABBAR", "38,387", WHITE, at("ladder", "Kareem") - 0.3),
                ("3", "KARL MALONE", "36,928", WHITE, at("ladder", "Malone") - 0.3),
                ("4", "KOBE BRYANT", "33,643", GOLD, at("ladder", "Kobe") - 0.3),
                ("5", "KEVIN DURANT", "33,108", RED, 0.2)]
        for i, (rk, nm, val, col, st) in enumerate(rows):
            if lt < st: continue
            y = 380 + i * 196; x0 = 60 + slide(lt, st, 500)
            fill = RED if i == 4 else ((84, 62, 24) if i == 3 else CARD)
            dcard(d, (x0, y, W - 60, y + 170), fill=fill, outline=GOLD if i == 3 else None)
            text(d, (x0 + 40, y + 85), rk, A(90), GOLD if i != 4 else WHITE, "lm")
            text(d, (x0 + 140, y + 85), nm, M(38, 900), WHITE, "lm")
            text(d, (W - 100, y + 85), val, A(56) if val != "ACTIVE" else M(28, 900), col if i != 4 else WHITE, "rm")
        if lt > 0.9:
            text(d, (W // 2, 1380), "Career regular-season points", M(26, 700), GREY, "mm")

    elif sid == "jordan":
        big_title(d, 200, [[("ALREADY ", WHITE), ("PASSED:", GOLD)]], 112, a, dy)
        polaroid(img, v, "mj_97", 320, 820, 440, 560, -6, prog, back(lt / 0.35), caption="JORDAN 32,292")
        d = ImageDraw.Draw(img)
        st = at("jordan", "passed") - 0.25
        if lt > st:
            x0 = 600 + slide(lt, st, 500)
            dcard(d, (x0, 560, W - 50, 1100), fill=RED)
            text(d, (x0 + 200, 620), "KD PASSED", M(30, 900), WHITE, "mm")
            text(d, (x0 + 200, 740), "MJ", A(150), WHITE, "mm")
            text(d, (x0 + 200, 860), "MARCH", A(76), GOLD, "mm")
            text(d, (x0 + 200, 940), "2026", A(76), GOLD, "mm")
            text(d, (x0 + 200, 1035), "for No. 5", M(28, 800), WHITE, "mm")
        if lt > at("jordan", "game-winning") - 0.2:
            stamp_w = "WITH A GAME-WINNER"
            pill(d, W // 2, 1230, stamp_w, 38, fg=INK, bgc=GOLD, anchor="m")

    elif sid == "pace":
        big_title(d, 200, [[("THE ", WHITE), ("PACE.", GOLD)]], 120, a, dy)
        polaroid(img, v, "kd", 830, 1080, 360, 450, 5, prog, back((lt - 0.2) / 0.35))
        d = ImageDraw.Draw(img)
        st = at("pace", "21.3") - 0.3
        if lt > st:
            x0 = 60 - slide(lt, st, 500)
            dcard(d, (x0, 400, x0 + 900, 640))
            text(d, (x0 + 36, 450), "2026-27", M(28, 900), GREY, "lm")
            text(d, (x0 + 36, 565), "21.3", A(130), GOLD, "lm")
            text(d, (x0 + 290, 545), "points per game", M(34, 800), WHITE, "lm")
            if lt > at("pace", "19-5") - 0.2:
                text(d, (x0 + 290, 595), "Rockets: 19-5", M(30, 800), GREY, "lm")
        st = at("pace", "26") - 0.3
        if lt > st:
            x0 = 60 - slide(lt, st, 500)
            dcard(d, (x0, 680, x0 + 540, 1000), fill=GOLD)
            text(d, (x0 + 36, 730), "PASSES KOBE IN", M(28, 900), INK, "lm")
            text(d, (x0 + 36, 860), f"~{count(lt, st, 0.7, 0, 26)}", A(150), INK, "lm")
            text(d, (x0 + 36, 960), "more games", M(32, 900), INK, "lm")
        if lt > st + 0.8:
            text(d, (80, 1060), "536 to pass ÷ 21.3", M(28, 800), GREY, "lm")
            text(d, (80, 1100), "per game ≈ 26", M(28, 800), GREY, "lm")

    elif sid == "take":
        big_title(d, 200, [[("THE ", WHITE), ("TAKE:", GOLD)]], 130, a, dy)
        if lt > 0.3:
            text(d, (80, 450), "No. 4 is a lock.", M(60, 900), WHITE, "lm")
        if lt > at("take", "3") - 0.2:
            text(d, (80, 530), "No. 3 is not.", M(60, 900), RED, "lm")
        st = at("take", "Malone") - 0.3
        if lt > st:
            x0 = 60 - slide(lt, st, 500)
            dcard(d, (x0, 630, W - 60, 900), outline=GOLD)
            text(d, (x0 + 40, 680), "BEHIND KARL MALONE (36,928)", M(30, 900), GOLD, "lm")
            text(d, (x0 + 40, 800), f"{count(lt, st, 0.8, 0, 3820):,}", A(140), WHITE, "lm")
            text(d, (x0 + 470, 815), "points", M(40, 900), WHITE, "lm")
        st = at("take", "180") - 0.3
        if lt > st:
            x0 = 60 + slide(lt, st, 500)
            dcard(d, (x0, 930, W - 60, 1200), fill=RED)
            text(d, (x0 + 40, 980), "AT 21.3 PER GAME", M(30, 900), WHITE, "lm")
            text(d, (x0 + 40, 1100), f"~{count(lt, st, 0.7, 0, 180)}", A(140), WHITE, "lm")
            text(d, (x0 + 400, 1100), "games", M(40, 900), WHITE, "lm")
        if lt > at("take", "seasons") - 0.3:
            pill(d, W // 2, 1250, "Over two full seasons", 34, fg=INK, bgc=GOLD, anchor="m")

    elif sid == "outro":
        big_title(d, 200, [[("WHEN DOES HE", WHITE)], [("PASS KOBE?", GOLD)]], 120, a, dy)
        polaroid(img, v, "kd", 820, 1020, 340, 440, 6, prog, back((lt - 0.2) / 0.35))
        d = ImageDraw.Draw(img)
        opts = [("A", "JANUARY"), ("B", "FEBRUARY"), ("C", "LATER")]
        for i, (l, s) in enumerate(opts):
            st = 0.4 + i * 0.25
            if lt < st: continue
            y = 500 + i * 160; x0 = 60 - slide(lt, st, 500)
            dcard(d, (x0, y, x0 + 560, y + 130), outline=GOLD if i == 0 else None)
            d.ellipse((x0 + 24, y + 30, x0 + 94, y + 100), fill=GOLD)
            text(d, (x0 + 59, y + 66), l, A(44), INK, "mm")
            text(d, (x0 + 120, y + 66), s, A(50), WHITE, "lm")
        if lt > at("outro", "Comment") - 0.3:
            pill(d, 60, 1020, "Comment A, B or C", 34, fg=INK, bgc=GOLD)

    draw_credits(ImageDraw.Draw(img), sid)
