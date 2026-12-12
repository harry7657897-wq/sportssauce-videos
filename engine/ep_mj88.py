"""Michael Jordan 1987-88 — 'only player ever': MVP + DPOY + scoring title in one season. Light paper, Bulls red/black."""
import os, json as _json
import ss2
import ep_rodman2 as ed
HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = (246, 238, 224); INK = (16, 16, 18); RED = (206, 17, 65); GOLD = (232, 176, 40)
GREY = (116, 108, 98); WHITE = (255, 255, 255); ROSE = (252, 232, 232); SLATE = (150, 146, 140)
ss2.set_theme(style="light", bg1=PAPER, bg2=PAPER, dots=(226, 214, 196), card=WHITE, acc=RED,
              neg=RED, white=WHITE, grey=GREY, ink=INK, logo=GOLD, bar=INK, handle=INK,
              src=(140, 132, 120), credit_size=17, jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.2,
              font_head=f"{HERE}/fonts/Poppins-ExtraBold.ttf", font_body=f"{HERE}/fonts/Poppins-SemiBold.ttf")
from ss2 import *
from PIL import ImageFilter
from cutouts import load_cut, nice_sticker

NAME = "mj88"
DATE = ""
JERSEY = ""
SPEED = 1.22
SOURCE = "Sources: NBA.com · Basketball-Reference · StatMuse · AP · theScore"
title, card = ed.title, ed.card
GAP = {"hook": 0.3, "one": 0.35, "two": 0.35, "three": 0.35, "four": 0.35, "take": 0.35}

SCENES = [
    ("hook",
     "Michael Jordan's nineteen eighty-eight season has something no other NBA season has. Thirty-eight years later, nobody has matched it.",
     "Michael Jordan's 1988 season has something no other NBA season has. 38 years later, nobody has matched it."),
    ("one",
     "He won MVP, and Defensive Player of the Year, in the same season. The first player ever to do it.",
     "He won MVP, and Defensive Player of the Year, in the same season. The first player ever to do it."),
    ("two",
     "Hakeem Olajuwon did it in ninety-four. Giannis, in twenty twenty. But neither won the scoring title. Jordan did, at thirty-five a game. Still the only player with all three in one season.",
     "Hakeem Olajuwon did it in '94. Giannis, in 2020. But neither won the scoring title. Jordan did, at 35 a game. Still the only player with all three in one season."),
    ("three",
     "He also led the league in steals, at three point two a game. At All-Star weekend in Chicago, he won the dunk contest from the free-throw line, then scored forty for All-Star MVP.",
     "He also led the league in steals, at 3.2 a game. At All-Star weekend in Chicago, he won the dunk contest from the free-throw line, then scored 40 for All-Star MVP."),
    ("four",
     "The ending? The Pistons knocked the Bulls out in the second round, four games to one.",
     "The ending? The Pistons knocked the Bulls out in the second round, four games to one."),
    ("take",
     "The take: it's the greatest individual season in NBA history. The best scorer and the best defender, in the same year. The rings started three years later.",
     "The take: it's the greatest individual season in NBA history. The best scorer and the best defender, in the same year. The rings started three years later."),
    ("outro",
     "Name a better single season. Comment below, and follow Sports Sauce.",
     "Name a better single season. Comment below, and follow Sports Sauce."),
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


CUES = [("hook", "tick", at("hook", "1988")), ("hook", "boom", at("hook", "nobody")),
        ("one", "tick", at("one", "MVP,")), ("one", "tick", at("one", "Defensive")), ("one", "boom", at("one", "first")),
        ("two", "tick", at("two", "Hakeem")), ("two", "tick", at("two", "Giannis")), ("two", "whoosh", at("two", "neither")),
        ("two", "boom", at("two", "35")), ("two", "crowd", at("two", "only") + 0.3),
        ("three", "riser", 0.0), ("three", "tick", at("three", "3.2")), ("three", "tick", at("three", "dunk", 1)),
        ("three", "boom", at("three", "free-throw")), ("three", "boom", at("three", "40")),
        ("four", "whoosh", 0.1), ("four", "boom", at("four", "four")),
        ("take", "boom", at("take", "take:")), ("take", "tick", at("take", "scorer")), ("take", "tick", at("take", "defender")),
        ("take", "boom", at("take", "rings")),
        ("outro", "tick", at("outro", "better"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["mj_84"], "one": ["mj_97"], "two": ["mj_84"], "three": ["mj_97"],
                "four": ["mj_84"], "take": ["mj_97"], "outro": ["mj_84"]}


def credit_line(sid):
    return ""


def draw_credits(d, sid):
    names = [PHOTO_CREDITS[s] for s in SCENE_PHOTOS.get(sid, []) if s in PHOTO_CREDITS]
    if not names: return
    text(d, (W // 2, H - 100), "Photo: " + " · ".join(names) + ", via Wikimedia Commons", M(18, 600), ss2.TH["src"], "mm")


_CUTS = {}
def cut(slot, h):
    k = (slot, h)
    if k not in _CUTS:
        fn = {"mj_84": "_mj_84_cut2.png", "mj_97": "_mj_97_cut.png"}[slot]
        _CUTS[k] = load_cut(f"{HERE}/photos_{NAME}/{fn}", h)
    return _CUTS[k]


def nsticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return nice_sticker(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); nice_sticker(c, layer, x, y, shadow); img.paste(c, (0, 0), c)


FOCUS = {"mj_97": (0.45, 0.25), "mj_84": (0.45, 0.35)}
def polaroid(img, v, slot, cx, cy, w, h, rot, prog, appear=1.0, gray=False):
    if appear <= 0: return
    ph = v.photos.ken(slot, (w, h), prog, focus=FOCUS.get(slot, (0.5, 0.4)), zoom=(1.0, 1.08))
    if gray: ph = ph.convert("L").convert("RGBA")
    pad, bot = 20, 60
    fr = Image.new("RGBA", (w + pad * 2, h + pad + bot), (255, 255, 255, 255))
    fr.paste(ph, (pad, pad))
    tape = Image.new("RGBA", (130, 40), (236, 222, 180, 210)).rotate(-8, expand=True)
    fr.alpha_composite(tape, ((fr.width - tape.width) // 2, 0))
    sc = 0.85 + 0.15 * min(1.0, appear)
    fr = fr.resize((int(fr.width * sc), int(fr.height * sc)))
    fr = fr.rotate(rot, expand=True, resample=Image.BICUBIC)
    sh = Image.new("RGBA", fr.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 70), (0, 0), fr.split()[3])
    sh = sh.filter(ImageFilter.GaussianBlur(10))
    x, y = cx - fr.width // 2, cy - fr.height // 2
    img.paste(sh, (x + 10, y + 14), sh); img.paste(fr, (x, y), fr)


def stamp(img, s, cx, cy, lt, start, col, size=90, rot=-8, fill=None):
    if lt < start: return
    b = ease((lt - start) / 0.22)
    f = A(size); dd = ImageDraw.Draw(Image.new("RGB", (5, 5)))
    w = tw(dd, s, f) + 70; h = int(size * 1.55)
    st = Image.new("RGBA", (w, h), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
    if fill: sd.rounded_rectangle((6, 6, w - 7, h - 7), 18, fill=fill)
    sd.rounded_rectangle((6, 6, w - 7, h - 7), 18, outline=col, width=10)
    sd.text((w // 2, h // 2 + 4), s, font=f, fill=col, anchor="mm")
    sc = 1.6 - 0.6 * b
    st = st.resize((int(w * sc), int(h * sc))).rotate(rot, expand=True, resample=Image.BICUBIC)
    img.paste(st, (cx - st.width // 2, cy - st.height // 2), st)


def slide(lt, st, dist=500):
    return int((1 - min(1.0, back((lt - st) / 0.3))) * dist)


def count(lt, start, dur, target):
    if lt < start: return 0
    return target * ease((lt - start) / dur)


def check(d, cx, cy, r, col=RED):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col)
    d.line((cx - r * 0.45, cy, cx - r * 0.1, cy + r * 0.38, cx + r * 0.5, cy - r * 0.4), fill=WHITE, width=max(4, r // 4))


def cross(d, cx, cy, r):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=SLATE, width=5)
    k = r * 0.42
    d.line((cx - k, cy - k, cx + k, cy + k), fill=SLATE, width=6); d.line((cx - k, cy + k, cx + k, cy - k), fill=SLATE, width=6)


def medal(d, cx, cy, r, lab, sub, col):
    d.ellipse((cx - r - 10, cy - r - 10, cx + r + 10, cy + r + 10), fill=GOLD)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col)
    text(d, (cx, cy - 12), lab, A(r // 2 + 18), WHITE, "mm")
    text(d, (cx, cy + r // 2 + 4), sub, M(22, 800), WHITE, "mm")


def season_chip(d, x, y, s="1987-88"):
    f = M(30, 800); w = tw(d, s, f) + 50
    d.rounded_rectangle((x, y, x + w, y + 58), 10, fill=INK)
    d.rectangle((x, y, x + 12, y + 58), fill=RED)
    text(d, (x + w // 2 + 6, y + 30), s, f, WHITE, "mm")


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        season_chip(d, 80, 190 + dy)
        title(d, 280, [[("One season", "ink")], [("nobody", ("box", RED)), (" has", "ink")], [("matched.", "ink")]], 96, a, dy)
        b = cut("mj_84", 1000)
        k = min(1.0, back((lt - 0.1) / 0.4)); x = int(W - b.width + 40 + (1 - k) * 500)
        nsticker(img, b, x, 1500 - b.height, RED); d = ImageDraw.Draw(img)
        s = at("hook", "38") - 0.3
        if lt > s:
            x0 = 60 - slide(lt, s)
            card(d, (x0, 900, x0 + 430, 1180), fill=WHITE)
            text(d, (x0 + 215, 1010), f"{int(count(lt, s, 0.8, 38))}", A(130), RED, "mm")
            text(d, (x0 + 215, 1125), "YEARS & COUNTING", M(28, 800), GREY, "mm")

    elif sid == "one":
        title(d, 210, [[("Same season:", "ink")]], 92, a, dy)
        polaroid(img, v, "mj_97", 540, 1110, 520, 330, 3, prog, back((lt - 0.2) / 0.35)); d = ImageDraw.Draw(img)
        s1 = at("one", "MVP,") - 0.3; s2 = at("one", "Defensive") - 0.3
        if lt > s1:
            r = int(140 * min(1.0, back((lt - s1) / 0.3)))
            if r > 10: medal(d, 280, 580, r, "MVP", "MOST VALUABLE", RED)
        if lt > s2:
            r = int(140 * min(1.0, back((lt - s2) / 0.3)))
            if r > 10: medal(d, 800, 580, r, "DPOY", "BEST DEFENDER", INK)
        if lt > s2 + 0.2:
            d.ellipse((500, 540, 580, 620), fill=WHITE, outline=INK, width=5)
            text(d, (540, 576), "+", A(60), INK, "mm")
        stamp(img, "FIRST EVER", W // 2, 1400, lt, at("one", "first") - 0.1, RED, 76, -5, fill=WHITE)

    elif sid == "two":
        title(d, 200, [[("The ", "ink"), ("triple", ("box", RED))], [("nobody else has", "ink")]], 84, a, dy)
        x0, y0 = 50, 450
        cols = [("MVP", 560), ("DPOY", 735), ("SCORING\nTITLE", 905)]
        card(d, (x0, y0, W - 50, y0 + 120), fill=INK, outline=INK)
        text(d, (x0 + 30, y0 + 60), "SEASON", M(28, 800), GOLD, "lm")
        for lab, cx in cols:
            ls = lab.split("\n")
            for i, l in enumerate(ls):
                text(d, (cx, y0 + 60 + (i - (len(ls) - 1) / 2) * 34), l, M(26, 800), WHITE, "mm")
        rows = [("Hakeem Olajuwon", "1993-94", "Hakeem", False), ("Giannis A.", "2019-20", "Giannis", False),
                ("Michael Jordan", "1987-88", "Jordan", True)]
        for i, (nm, yr, key, mj) in enumerate(rows):
            s = at("two", key) - 0.3
            if lt < s: continue
            y = y0 + 150 + i * 190; xs = x0 - slide(lt, s)
            card(d, (xs, y, xs + W - 100, y + 165), fill=ROSE if mj else WHITE, outline=RED if mj else INK)
            text(d, (xs + 30, y + 60), nm, M(34, 800), RED if mj else INK, "lm")
            text(d, (xs + 30, y + 112), yr, M(28, 700), GREY, "lm")
            check(d, xs + 560 - x0 + 50, y + 82, 36); check(d, xs + 735 - x0 + 50, y + 82, 36)
            sc = at("two", "neither") - 0.1 if not mj else at("two", "35") - 0.3
            if lt > sc:
                if mj: check(d, xs + 905 - x0 + 50, y + 82, 40, GOLD)
                else: cross(d, xs + 905 - x0 + 50, y + 82, 36)
        s = at("two", "35") - 0.2
        if lt > s:
            pill(d, 80, 1210, f"{count(lt, s, 0.7, 35.0):.1f} PPG — No. 1 in the NBA", 40, fg=WHITE, bgc=RED)
        stamp(img, "ONLY PLAYER EVER", W // 2, 1385, lt, at("two", "only") - 0.1, RED, 64, -4, fill=WHITE)

    elif sid == "three":
        title(d, 200, [[("And he ", "ink"), ("wasn't", ("box", RED))], [("done.", "ink")]], 92, a, dy)
        tiles = [("3.2", "STEALS PER GAME", "No. 1 in the NBA", "3.2", RED),
                 ("DUNK", "CONTEST CHAMP", "from the free-throw line", "dunk", INK),
                 ("40", "POINTS", "All-Star Game MVP", "40", GOLD)]
        for j, (big, lab, sub, key, col) in enumerate(tiles):
            s = at("three", key) - 0.3
            if lt < s: continue
            y = 460 + j * 270; x0 = 60 - slide(lt, s)
            card(d, (x0, y, x0 + 700, y + 240), fill=WHITE)
            d.rounded_rectangle((x0, y, x0 + 260, y + 240), 24, fill=col)
            d.rectangle((x0 + 236, y, x0 + 260, y + 240), fill=col)
            if big.replace(".", "").isdigit():
                v_ = count(lt, s, 0.6, float(big)); bs = f"{v_:.1f}" if "." in big else f"{int(v_)}"
            else: bs = big
            text(d, (x0 + 130, y + 120), bs, A(96 if len(big) < 4 else 74), WHITE if col != GOLD else INK, "mm")
            text(d, (x0 + 290, y + 95), lab, M(36, 800), INK, "lm")
            text(d, (x0 + 290, y + 150), sub, M(28, 700), GREY, "lm")
        b = cut("mj_97", 700)
        k = min(1.0, back((lt - 0.2) / 0.4)); x = int(W - b.width * 0.62 + (1 - k) * 400)
        nsticker(img, b, x, 1500 - b.height, RED); d = ImageDraw.Draw(img)
        if lt > at("three", "Chicago") - 0.2:
            pill(d, 80, 1300, "All-Star weekend · Chicago", 34, fg=WHITE, bgc=INK)

    elif sid == "four":
        title(d, 210, [[("The ", "ink"), ("ending", ("box", INK))]], 96, a, dy)
        polaroid(img, v, "mj_84", 300, 760, 380, 460, -4, prog, back(lt / 0.35), gray=True); d = ImageDraw.Draw(img)
        s = at("four", "Pistons") - 0.3
        if lt > s:
            x0 = 560 + slide(lt, s, 400)
            card(d, (x0, 470, x0 + 460, 1050), fill=INK, outline=INK)
            text(d, (x0 + 230, 530), "EAST · 2ND ROUND", M(26, 800), GOLD, "mm")
            text(d, (x0 + 120, 650), "DET", A(70), WHITE, "mm"); text(d, (x0 + 340, 650), "CHI", A(70), (220, 120, 140), "mm")
            if lt > at("four", "four") - 0.2:
                text(d, (x0 + 120, 830), "4", A(190), WHITE, "mm"); text(d, (x0 + 340, 830), "1", A(190), RED, "mm")
                text(d, (x0 + 230, 830), "–", A(100), GREY, "mm")
            text(d, (x0 + 230, 1000), "SERIES", M(28, 800), GREY, "mm")
        stamp(img, "NO RING", W // 2, 1280, lt, at("four", "one.") - 0.3, RED, 80, -6, fill=WHITE)

    elif sid == "take":
        d.rounded_rectangle((60, 190 + dy, W - 60, 320 + dy), 20, fill=RED)
        text(d, (100, 255 + dy), "THE TAKE:", A(72), WHITE, "lm")
        b = cut("mj_97", 820)
        k = min(1.0, back(lt / 0.4)); x = int(W - b.width * 0.7 + (1 - k) * 500)
        nsticker(img, b, x, 1500 - b.height, INK); d = ImageDraw.Draw(img)
        s = at("take", "greatest") - 0.3
        if lt > s:
            x0 = 60 - slide(lt, s)
            card(d, (x0, 380, x0 + 600, 760), fill=WHITE)
            for i, (w_, c_) in enumerate([("GREATEST", RED), ("SOLO SEASON", INK), ("EVER.", INK)]):
                text(d, (x0 + 30, 450 + i * 100), w_, A(70), c_, "lm")
        facts = [("scorer", "Best scorer: 35.0 PPG"), ("defender", "Best defender: DPOY"), ("rings", "1st title: 1991")]
        for j, (key, lab) in enumerate(facts):
            s2 = at("take", key) - 0.25
            if lt < s2: continue
            y = 820 + j * 100; x0 = 70 - slide(lt, s2)
            pill(d, x0, y, lab, 40, fg=WHITE, bgc=RED if j < 2 else INK)

    elif sid == "outro":
        title(d, 210, [[("Name a ", "ink"), ("better", ("box", RED))], [("season.", "ink")]], 104, a, dy)
        b = cut("mj_84", 1000)
        k = min(1.0, back(lt / 0.4)); x = int(W - b.width + 40 + (1 - k) * 500)
        nsticker(img, b, x, 1500 - b.height, RED); d = ImageDraw.Draw(img)
        for j, lab in enumerate(["MJ '88 is No. 1", "I've got a better one", "(drop it below)"]):
            s = 0.4 + j * 0.25
            if lt < s: continue
            y = 640 + j * 150; x0 = 60 - slide(lt, s)
            if j < 2:
                card(d, (x0, y, x0 + 520, y + 120), fill=ROSE if j == 0 else WHITE)
                text(d, (x0 + 30, y + 62), lab, M(38, 800), RED if j == 0 else INK, "lm")
            else:
                text(d, (x0 + 30, y + 20), lab, M(30, 700), GREY, "lm")
        if lt > at("outro", "follow") - 0.2:
            text(d, (70, 1200), "Comment below", M(30, 800), GREY, "lm"); text(d, (70, 1245), "Follow @sportssauce", M(30, 800), GREY, "lm")

    draw_credits(ImageDraw.Draw(img), sid)
