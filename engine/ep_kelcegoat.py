"""Travis Kelce debate — 'greatest tight end ever?' Debate format: light warm cream bg in Chiefs red + gold,
tale-of-the-tape scoreboard (KELCE vs GONZALEZ), yard-gap bar, 1,000-yd season blocks, THE TAKE card."""
import os, json as _json
import ss2
import ep_fake3 as fk
HERE = os.path.dirname(os.path.abspath(__file__))
BG = (251, 245, 233); INK = (34, 20, 16); RED = (200, 16, 46); GOLD = (178, 128, 0); WHITE = (255, 255, 255)
GREY = (112, 98, 86); SOFT = (244, 230, 206); LGOLD = (255, 190, 40); DRED = (140, 10, 30); TEAL = (40, 70, 110)
ss2.set_theme(style="light", bg1=BG, bg2=BG, dots=(232, 220, 198), card=WHITE, acc=RED,
              neg=DRED, white=WHITE, grey=GREY, ink=INK, logo=INK, bar=RED, handle=RED,
              src=(128, 114, 100), credit_size=17, font_head=f"{HERE}/fonts/Anton.ttf", font_body=f"{HERE}/fonts/Montserrat.ttf",
              jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.22)
from ss2 import *
from cutouts import load_cut, nice_sticker as _ns
def nice_sticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return _ns(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); _ns(c, layer, x, y, shadow); img.paste(c, (0, 0), c)

NAME = "kelcegoat"
DATE = ""
JERSEY = ""
SPEED = 1.2
SOURCE = "Sources: NFL.com · Chiefs.com · ESPN · Sports Illustrated · Fox Sports · StatMuse"
fk.FOCUS.update({"kelce_a": (0.45, 0.3), "kelce_b": (0.5, 0.3)})
polaroid, stamp, count = fk.polaroid, fk.stamp, fk.count
GAP = {"hook": 0.3, "yards": 0.25, "gap": 0.3, "streak": 0.25, "playoffs": 0.25, "rings": 0.3, "take": 0.35}

SCENES = [
    ("hook",
     "Is Travis Kelce the greatest tight end in N F L history?",
     "Is Travis Kelce the greatest tight end in NFL history?"),
    ("yards",
     "Tony Gonzalez owns the yardage record. Fifteen thousand one hundred twenty-seven. Kelce is second, with thirteen thousand six hundred seventy-three.",
     "Tony Gonzalez owns the yardage record. 15,127. Kelce is second, with 13,673."),
    ("gap",
     "That's one thousand four hundred fifty-four yards away. About twenty-six games at his pace this season.",
     "That's 1,454 yards away. About 26 games at his pace this season."),
    ("streak",
     "But Kelce strung together seven straight thousand-yard seasons, from twenty sixteen to twenty twenty-two. No tight end has more.",
     "But Kelce strung together seven straight 1,000-yard seasons, from 2016 to 2022. No tight end has more."),
    ("playoffs",
     "And in January, it's not even close. One hundred seventy-eight playoff catches. The most in N F L history, more than Jerry Rice.",
     "And in January, it's not even close. 178 playoff catches. The most in NFL history, more than Jerry Rice."),
    ("rings",
     "Gonzalez played seven playoff games and won just one. Kelce has three Super Bowl rings.",
     "Gonzalez played seven playoff games and won just one. Kelce has three Super Bowl rings."),
    ("take",
     "The take: Kelce is the greatest tight end ever. Gonzalez had the longer career. Kelce had the bigger moments, and those count more.",
     "The take: Kelce is the greatest tight end ever. Gonzalez had the longer career. Kelce had the bigger moments, and those count more."),
    ("outro",
     "So, Kelce or Gonzalez? Comment below, and follow Sports Sauce.",
     "So, Kelce or Gonzalez? Comment below, and follow Sports Sauce."),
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


CUES = [("hook", "tick", at("hook", "greatest")), ("hook", "boom", at("hook", "history")),
        ("yards", "whoosh", 0.0), ("yards", "boom", at("yards", "15,127")), ("yards", "tick", at("yards", "13,673")),
        ("gap", "riser", 0.0), ("gap", "boom", at("gap", "1,454")), ("gap", "tick", at("gap", "26")),
        ("streak", "whoosh", 0.0), ("streak", "boom", at("streak", "seven")), ("streak", "tick", at("streak", "No")),
        ("playoffs", "boom", at("playoffs", "178")), ("playoffs", "tick", at("playoffs", "most")), ("playoffs", "tick", at("playoffs", "Rice")),
        ("rings", "tick", at("rings", "seven")), ("rings", "boom", at("rings", "one.")), ("rings", "boom", at("rings", "three")),
        ("take", "boom", 0.15), ("take", "tick", at("take", "longer")), ("take", "tick", at("take", "bigger")), ("take", "crowd", at("take", "count") - 0.2),
        ("outro", "tick", at("outro", "Kelce"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["kelce_a"], "yards": [], "gap": [], "streak": ["kelce_b"], "playoffs": ["kelce_a"],
                "rings": [], "take": ["kelce_b"], "outro": ["kelce_a"]}


def credit_line(sid): return ""


def draw_credits(d, sid):
    names = []
    for s in SCENE_PHOTOS.get(sid, []):
        c = PHOTO_CREDITS.get(s)
        if c and c not in names: names.append(c)
    if not names: return
    text(d, (W // 2, H - 100), "Photo: " + " · ".join(names) + ", via Wikimedia Commons", M(17, 600), ss2.TH["src"], "mm")


def cut(slot, height):
    return load_cut(f"{HERE}/photos_{NAME}/_{slot}_cut.png", height)


def title(d, y, lines, size, a=1.0, dy=0, x0=80):
    f = A(size)
    for line in lines:
        x = x0
        for s, kind in line:
            w = tw(d, s, f)
            if isinstance(kind, tuple) and kind[0] == "box":
                d.rectangle((x - 8, y + dy + int(size * 0.1), x + w + 16, y + dy + int(size * 1.22)), fill=kind[1])
                text(d, (x + 4, y + dy), s, f, WHITE); x += w + 30
            else:
                text(d, (x, y + dy), s, f, INK if kind == "ink" else kind); x += w
        y += int(size * 1.2)
    return y


def card(d, box, r=22, fill=WHITE, outline=INK, width=5):
    d.rounded_rectangle((box[0] + 10, box[1] + 12, box[2] + 10, box[3] + 12), r, fill=(226, 212, 186))
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def vs_header(d, y, lt):
    """Tale-of-the-tape header: KELCE | GONZALEZ."""
    d.rounded_rectangle((60, y, W // 2 - 10, y + 110), 18, fill=RED)
    d.rounded_rectangle((W // 2 + 10, y, W - 60, y + 110), 18, fill=TEAL)
    text(d, (W // 4 + 25, y + 55), "KELCE", A(70), WHITE, "mm")
    text(d, (3 * W // 4 - 25, y + 55), "GONZALEZ", A(70), WHITE, "mm")
    d.ellipse((W // 2 - 50, y + 5, W // 2 + 50, y + 105), fill=INK)
    text(d, (W // 2, y + 55), "VS", A(48), LGOLD, "mm")


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        m = cut("kelce_a", 1050)
        nice_sticker(img, m, W - m.width + 40 + slide(lt, 0.05, 500), 1600 - m.height, RED); d = ImageDraw.Draw(img)
        title(d, 190, [[("GREATEST", ("box", RED))]], 140, a, dy)
        title(d, 370, [[("TIGHT END", "ink")]], 140, a, dy)
        title(d, 550, [[("EVER?", GOLD)]], 140, a, dy)
        if lt > 0.4:
            pill(d, 70, 1440, "Travis Kelce", 42, fg=WHITE, bgc=INK)
        if lt > at("hook", "history") - 0.2:
            stamp(img, "THE DEBATE", 290, 1000, lt, at("hook", "history") - 0.2, RED, 70, -7, fill=WHITE)

    elif sid == "yards":
        title(d, 190, [[("The ", "ink"), ("yards.", ("box", TEAL))]], 110, a, dy)
        vs_header(d, 380, lt)
        G = at("yards", "15,127") - 0.3
        K = at("yards", "13,673") - 0.3
        text(d, (W // 2, 560), "CAREER RECEIVING YARDS · TIGHT ENDS", M(28, 900), GREY, "mm")
        rows = [("1", "TONY GONZALEZ", 15127, TEAL, G), ("2", "TRAVIS KELCE", 13673, RED, K)]
        for i, (rk, who, val, col, st) in enumerate(rows):
            if lt < st: continue
            y = 620 + i * 260; x0 = 60 - slide(lt, st, 700)
            card(d, (x0, y, x0 + W - 120, y + 220), outline=col, width=7)
            d.ellipse((x0 + 30, y + 50, x0 + 150, y + 170), fill=col)
            text(d, (x0 + 90, y + 110), rk, A(70), WHITE, "mm")
            text(d, (x0 + 180, y + 70), who, M(32, 900), GREY, "lm")
            text(d, (x0 + 180, y + 150), f"{count(lt, st, 0.8, val):,}", A(110), col, "lm")
        if lt > G + 0.5:
            pill(d, 760, 668, "NO. 1 EVER", 34, fg=WHITE, bgc=GOLD)
        if lt > K + 0.6:
            text(d, (W // 2, 1200), "Kelce passed Witten for No. 2 in Week 1 of 2026", M(30, 700), GREY, "mm")

    elif sid == "gap":
        title(d, 190, [[("The ", "ink"), ("gap.", ("box", RED))]], 110, a, dy)
        # yard bar 0 -> 15,127
        x0, x1, y = 100, W - 100, 560
        d.rounded_rectangle((x0, y, x1, y + 90), 45, fill=SOFT, outline=INK, width=4)
        fillw = int((x1 - x0) * 13673 / 15127 * min(1.0, ease(lt / 0.9)))
        d.rounded_rectangle((x0, y, x0 + max(90, fillw), y + 90), 45, fill=RED)
        text(d, (x0, y - 50), "KELCE 13,673", M(30, 900), RED, "lm")
        text(d, (x1, y - 50), "GONZALEZ 15,127", M(30, 900), TEAL, "rm")
        d.line((x1 - 6, y - 20, x1 - 6, y + 110), fill=TEAL, width=8)
        S = at("gap", "1,454") - 0.3
        if lt > S:
            card(d, (60, 760, W - 60, 1060), fill=INK, outline=INK)
            text(d, (W // 2, 820), "YARDS TO GO", M(32, 900), LGOLD, "mm")
            text(d, (W // 2, 950), f"{count(lt, S, 0.7, 1454):,}", A(150), WHITE, "mm")
        P = at("gap", "26") - 0.3
        if lt > P:
            x0b = 60 + slide(lt, P, -700)
            card(d, (x0b, 1120, x0b + W - 120, 1360), outline=RED, width=7)
            text(d, (x0b + 40, 1180), "2026 PACE · 671 YDS IN 12 GAMES", M(28, 900), GREY, "lm")
            text(d, (x0b + 40, 1285), "≈ 26 MORE GAMES", A(96), RED, "lm")

    elif sid == "streak":
        m = cut("kelce_b", 760)
        nice_sticker(img, m, W - m.width + 120, 1600 - m.height, GOLD); d = ImageDraw.Draw(img)
        title(d, 190, [[("Seven ", "ink"), ("straight.", ("box", RED))]], 110, a, dy)
        S = at("streak", "seven") - 0.4
        yrs = ["2016", "2017", "2018", "2019", "2020", "2021", "2022"]
        for i, yr in enumerate(yrs):
            st = S + i * 0.18
            if lt < st: continue
            y = 380 + i * 112; x0 = 60 - slide(lt, st, 500, 0.25)
            d.rounded_rectangle((x0, y, x0 + 470, y + 92), 16, fill=RED if i % 2 == 0 else DRED)
            text(d, (x0 + 26, y + 46), yr, A(62), LGOLD, "lm")
            text(d, (x0 + 445, y + 46), "1,000+ YDS", M(30, 900), WHITE, "rm")
        N = at("streak", "No") - 0.2
        if lt > N:
            stamp(img, "TE RECORD", 300, 1240, lt, N, GOLD, 84, -6, fill=WHITE)

    elif sid == "playoffs":
        title(d, 190, [[("In ", "ink"), ("January.", ("box", RED))]], 110, a, dy)
        polaroid(img, v, "kelce_a", 800, 930, 420, 520, 5, prog, back((lt - 0.1) / 0.35)); d = ImageDraw.Draw(img)
        S = at("playoffs", "178") - 0.3
        if lt > S:
            x0 = 60 - slide(lt, S, 600)
            card(d, (x0, 420, x0 + 560, 760), fill=RED, outline=RED)
            text(d, (x0 + 280, 480), "PLAYOFF CATCHES", M(30, 900), LGOLD, "mm")
            text(d, (x0 + 280, 640), f"{count(lt, S, 0.8, 178)}", A(190), WHITE, "mm")
        R = at("playoffs", "most") - 0.2
        if lt > R:
            stamp(img, "MOST EVER", 330, 900, lt, R, GOLD, 82, -6, fill=WHITE); d = ImageDraw.Draw(img)
        J = at("playoffs", "Rice") - 0.3
        if lt > J:
            x0 = 60 - slide(lt, J, 600)
            card(d, (x0, 1060, x0 + 560, 1250), fill=SOFT, outline=INK, width=4)
            text(d, (x0 + 30, 1110), "PASSED IN JAN. 2024", M(24, 900), GREY, "lm")
            text(d, (x0 + 30, 1190), "JERRY RICE", A(70), INK, "lm")

    elif sid == "rings":
        title(d, 190, [[("The ", "ink"), ("hardware.", ("box", GOLD))]], 110, a, dy)
        vs_header(d, 380, lt)
        G = at("rings", "seven") - 0.3
        if lt > G:
            card(d, (W // 2 + 10, 540, W - 60, 1050), fill=WHITE, outline=TEAL, width=6)
            text(d, (3 * W // 4 - 25, 600), "PLAYOFF RECORD", M(26, 900), GREY, "mm")
            punch(d, (3 * W // 4 - 25, 760), "1-6", 170, lt, G + 0.6, TEAL)
            text(d, (3 * W // 4 - 25, 930), "1 win in 7 games", M(28, 700), GREY, "mm")
            text(d, (3 * W // 4 - 25, 980), "0 Super Bowl trips", M(28, 700), GREY, "mm")
        K = at("rings", "three") - 0.3
        if lt > K:
            card(d, (60, 540, W // 2 - 10, 1050), fill=RED, outline=RED, width=6)
            text(d, (W // 4 + 25, 600), "SUPER BOWL RINGS", M(26, 900), LGOLD, "mm")
            punch(d, (W // 4 + 25, 760), "3", 200, lt, K, WHITE)
            text(d, (W // 4 + 25, 930), "LIV · LVII · LVIII", M(30, 800), WHITE, "mm")
            for i in range(3):
                cx = W // 4 - 75 + i * 100
                if lt > K + 0.2 + i * 0.15:
                    d.ellipse((cx - 32, 990 - 32 + 0, cx + 32, 990 + 32), outline=LGOLD, width=9)

    elif sid == "take":
        m = cut("kelce_b", 620)
        nice_sticker(img, m, W - m.width + 50, 1600 - m.height, RED); d = ImageDraw.Draw(img)
        y = 190 + dy
        card(d, (60, y, W - 60, y + 520), fill=INK, outline=INK)
        text(d, (110, y + 85), "THE TAKE:", A(96), LGOLD, "lm")
        for i, ln in enumerate(["KELCE IS THE", "GREATEST TE EVER."]):
            text(d, (110, y + 230 + i * 115), ln, A(92), WHITE, "lm")
        rows = [("GONZALEZ: LONGER CAREER", at("take", "longer") - 0.2, SOFT, INK),
                ("KELCE: BIGGER MOMENTS", at("take", "bigger") - 0.2, RED, WHITE),
                ("3 RINGS · 178 PLAYOFF CATCHES", at("take", "count") - 0.2, GOLD, WHITE)]
        for i, (s, t0, bgc, fg) in enumerate(rows):
            if lt < t0: continue
            pill(d, 70 - slide(lt, t0, 300), 800 + i * 115, s, 38, fg=fg, bgc=bgc)

    elif sid == "outro":
        title(d, 190, [[("Greatest ", "ink"), ("TE ever?", ("box", RED))]], 110, a, dy)
        polaroid(img, v, "kelce_a", W // 2, 840, 480, 560, -4, prog, back((lt - 0.1) / 0.35)); d = ImageDraw.Draw(img)
        if lt > 0.6:
            pill(d, 330, 1240, "KELCE", 48, fg=WHITE, bgc=RED, anchor="m")
            pill(d, 750, 1240, "GONZALEZ", 48, fg=WHITE, bgc=TEAL, anchor="m")
        if lt > at("outro", "Comment") - 0.2:
            text(d, (W // 2, 1370), "Comment below · Follow @sportssauce", M(32, 800), GREY, "mm")

    draw_credits(ImageDraw.Draw(img), sid)
