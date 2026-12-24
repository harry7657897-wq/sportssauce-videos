"""LeBron owns Christmas — and faces the Lakers in a Sixers jersey. Debate / news-preview take.
Look: frosty cool-white with drifting snow dots, Sixers royal blue/red + Lakers purple/gold, Barlow Condensed
heads, gift-tag labels, ornament-style counters, Christmas-points podium, 20 stocking tiles, ticket card, THE TAKE slab."""
import os, math, json as _json
import ss2
import ep_fake3 as fk
HERE = os.path.dirname(os.path.abspath(__file__))
BG = (243, 246, 251); INK = (16, 24, 44); BLUE = (0, 107, 182); RED = (237, 23, 76); NAVY = (0, 43, 92)
PURP = (85, 37, 130); GOLD = (253, 185, 39); WHITE = (255, 255, 255); GREY = (104, 112, 128); LINE = (214, 222, 236)
SNOW = (214, 224, 240)
BC = f"{HERE}/fonts/BarlowCondensed-Bold.ttf"
ss2.set_theme(style="light", bg1=BG, bg2=BG, dots=BG, card=WHITE, acc=RED,
              neg=RED, white=WHITE, grey=GREY, ink=INK, logo=INK, bar=BLUE, handle=BLUE,
              src=(120, 128, 144), credit_size=17, font_head=BC, font_body=f"{HERE}/fonts/Montserrat.ttf",
              jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.22)
from ss2 import *
from cutouts import load_cut, nice_sticker as _ns
def nice_sticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return _ns(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); _ns(c, layer, x, y, shadow); img.paste(c, (0, 0), c)

NAME = "lbjxmas"
DATE = ""
JERSEY = ""
SPEED = 1.25
SOURCE = "Sources: NBA.com · SI · CBS Sports/AP · NBC Sports Philadelphia · Yahoo Sports"
fk.FOCUS.update({"closeup": (0.5, 0.3), "lbj_a": (0.3, 0.3), "allstar": (0.5, 0.3)})
polaroid, stamp = fk.polaroid, fk.stamp
GAP = {"hook": 0.3, "points": 0.3, "gap": 0.3, "return": 0.3, "catch": 0.3, "take": 0.35}

SCENES = [
    ("hook",
     "LeBron James owns Christmas. And this year, he spends it facing the Lakers. In a Sixers jersey.",
     "LeBron James owns Christmas. And this year, he spends it facing the Lakers. In a Sixers jersey."),
    ("points",
     "Most Christmas Day points in N B A history: Oscar Robertson, three seventy-seven. Kobe Bryant, three ninety-five. And LeBron, five hundred twenty-five.",
     "Most Christmas Day points in NBA history: Oscar Robertson, 377. Kobe Bryant, 395. And LeBron, 525."),
    ("gap",
     "That's a hundred and thirty points clear of Kobe. And he's played twenty Christmas games. Also an N B A record.",
     "That's 130 points clear of Kobe. And he's played 20 Christmas games. Also an NBA record."),
    ("return",
     "This one is personal. He left the Lakers for Philadelphia this summer. Christmas is the first time he faces them. Five P M Eastern, in L A.",
     "This one is personal. He left the Lakers for Philadelphia this summer. Christmas is the first time he faces them. 5 PM ET, in L.A."),
    ("catch",
     "The catch? His back kept him out on Wednesday. And Joel Embiid is hurt too.",
     "The catch? His back kept him out on Wednesday. And Joel Embiid is hurt too."),
    ("take",
     "The take: nobody ever catches five twenty-five. The closest active player, Kevin Durant, is a hundred fifty-eight back. That's about eight more twenty-point Christmases.",
     "The take: nobody ever catches 525. The closest active player, Kevin Durant, is 158 back. That's about 8 more 20-point Christmases."),
    ("outro",
     "Does LeBron play, and beat his old team? Comment below, and follow Sports Sauce.",
     "Does LeBron play, and beat his old team? Comment below, and follow Sports Sauce."),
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


CUES = [("hook", "whoosh", 0.0), ("hook", "boom", at("hook", "Christmas.")), ("hook", "whoosh", at("hook", "Lakers.")),
        ("hook", "boom", at("hook", "Sixers")),
        ("points", "whoosh", 0.0), ("points", "tick", at("points", "377.")), ("points", "tick", at("points", "395.")),
        ("points", "boom", at("points", "525.")),
        ("gap", "boom", at("gap", "130")), ("gap", "riser", max(0.1, at("gap", "played") - 0.5)), ("gap", "boom", at("gap", "20")),
        ("return", "whoosh", 0.0), ("return", "tick", at("return", "left")), ("return", "boom", at("return", "first")),
        ("return", "tick", at("return", "5")),
        ("catch", "tick", 0.1), ("catch", "boom", at("catch", "back")), ("catch", "boom", at("catch", "Embiid")),
        ("take", "boom", 0.15), ("take", "tick", at("take", "Durant,")), ("take", "boom", at("take", "158")),
        ("take", "crowd", at("take", "8") - 0.2),
        ("outro", "tick", at("outro", "Does"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["allstar"], "points": ["closeup"], "gap": [], "return": ["closeup"],
                "catch": [], "take": ["allstar"], "outro": ["lbj_a"]}


def credit_line(sid): return ""


def draw_credits(d, sid):
    names = []
    for s in SCENE_PHOTOS.get(sid, []):
        c = PHOTO_CREDITS.get(s)
        if c and c not in names: names.append(c)
    if not names: return
    text(d, (W // 2, H - 100), "Photo: " + " · ".join(names) + ", via Wikimedia Commons (file photo)", M(17, 600), ss2.TH["src"], "mm")


def cut(name, height):
    return load_cut(f"{HERE}/photos_{NAME}/_{name}.png", height)


def snow(d, t):
    """Slow drifting snow dots — the background texture of this format."""
    for i in range(70):
        sx = (i * 397) % W; sp = 40 + (i * 53) % 60
        y = (i * 211 + t * sp) % (H + 40) - 20
        x = sx + 18 * math.sin(t * 0.8 + i)
        r = 3 + (i % 4)
        d.ellipse((x - r, y - r, x + r, y + r), fill=SNOW)


def card(d, box, r=26, fill=WHITE, outline=None, width=0):
    d.rounded_rectangle((box[0] + 8, box[1] + 12, box[2] + 8, box[3] + 12), r, fill=LINE)
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)


def tag(d, x, y, s, col, size=40, fg=WHITE):
    """Gift-tag label: notched left end + string hole."""
    f = A(size); w = tw(d, s, f) + 70; h = int(size * 1.45)
    d.polygon([(x, y + h // 2), (x + 30, y), (x + w, y), (x + w, y + h), (x + 30, y + h)], fill=col)
    d.ellipse((x + 18, y + h // 2 - 7, x + 32, y + h // 2 + 7), fill=BG)
    text(d, (x + 46, y + h // 2), s, f, fg, "lm")
    return x + w


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def head(d, y, parts, size, x0=70):
    f = A(size); x = x0
    for s, col in parts:
        w = tw(d, s, f)
        if isinstance(col, tuple) and len(col) == 2 and col[0] == "box":
            d.rounded_rectangle((x - 10, y + int(size * 0.08), x + w + 16, y + int(size * 1.12)), 14, fill=col[1])
            text(d, (x + 3, y), s, f, WHITE); x += w + 30
        else:
            text(d, (x, y), s, f, col); x += w
    return y + int(size * 1.15)


def ornament(d, cx, cy, r, col, s, lt, st, size=None):
    """Christmas-ornament counter: ball + cap + number."""
    if lt < st: return
    k = back((lt - st) / 0.35); rr = int(r * (0.6 + 0.4 * min(1.2, k)))
    d.line((cx, cy - rr - 60, cx, cy - rr - 18), fill=GREY, width=4)
    d.rounded_rectangle((cx - 26, cy - rr - 26, cx + 26, cy - rr + 6), 6, fill=GOLD)
    d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=col)
    d.ellipse((cx - rr * 0.55, cy - rr * 0.7, cx - rr * 0.25, cy - rr * 0.4), fill=tuple(min(255, c + 70) for c in col))
    text(d, (cx, cy + 4), s, A(size or int(r * 0.9)), WHITE, "mm")


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)
    T = v.t if hasattr(v, "t") else lt
    snow(d, lt + {"hook": 0, "points": 9, "gap": 17, "return": 24, "catch": 33, "take": 38, "outro": 47}[sid])

    if sid == "hook":
        lb = cut("allstar_cut", 1120)
        nice_sticker(img, lb, W - lb.width - 10 + slide(lt, 0.0, 500), 1470 - lb.height, BLUE); d = ImageDraw.Draw(img)
        head(d, 200, [("LEBRON", INK)], 150)
        head(d, 375, [("OWNS", INK)], 150)
        C = at("hook", "Christmas.") - 0.25
        if lt > C:
            x = 70 - slide(lt, C, 500)
            head(d, 550, [("CHRISTMAS", ("box", RED))], 150, x0=x)
        L = at("hook", "Lakers.") - 0.25
        if lt > L:
            tag(d, 70 - slide(lt, L, 500), 790, "VS. THE LAKERS", PURP, 52, GOLD)
        S = at("hook", "Sixers") - 0.25
        if lt > S:
            tag(d, 70 - slide(lt, S, 500), 900, "IN A SIXERS JERSEY", BLUE, 52)
            stamp(img, "HIS OLD TEAM", 300, 1110, lt, S + 0.25, RED, 50, -5, fill=WHITE)

    elif sid == "points":
        head(d, 190, [("MOST ", INK), ("CHRISTMAS", ("box", RED))], 104)
        head(d, 310, [("DAY POINTS", INK)], 104)
        text(d, (72, 450), "NBA history · Christmas Day games", M(30, 800), GREY, "lm")
        # podium: 3rd Oscar (left), 2nd Kobe (middle), 1st LeBron (right, tallest)
        base = 1320
        cols = [("OSCAR ROBERTSON", 377, NAVY, 90, at("points", "Oscar") - 0.2),
                ("KOBE BRYANT", 395, PURP, 400, at("points", "Kobe") - 0.2),
                ("LEBRON JAMES", 525, RED, 710, at("points", "LeBron,") - 0.2)]
        for nm, val, col, x, st in cols:
            if lt < st: continue
            k = ease((lt - st) / 0.6)
            hgt = int(620 * val / 525 * k)
            top = base - hgt
            d.rounded_rectangle((x, top, x + 280, base), 18, fill=col)
            shown = int(val * k)
            text(d, (x + 140, top + 70), f"{shown}", A(92), WHITE, "mm")
            text(d, (x + 140, base + 40), nm, A(34), INK, "mm")
        polaroid(img, v, "closeup", 235, 650, 230, 260, -6, prog, back((lt - 0.1) / 0.35)); d = ImageDraw.Draw(img)
        if lt > at("points", "525.") + 0.2:
            pill(d, 690, 560, "NO. 1 ALL-TIME", 40, fg=WHITE, bgc=RED)

    elif sid == "gap":
        head(d, 190, [("UNWRAPPING ", INK), ("THE GAP", ("box", BLUE))], 104)
        G = at("gap", "130") - 0.25
        if lt > G:
            card(d, (70, 380, W - 70, 700), fill=WHITE, outline=RED, width=6)
            ornament(d, 260, 560, 120, RED, "+130", lt, G, 88)
            text(d, (430, 500), "POINTS CLEAR", A(66), INK, "lm")
            text(d, (430, 580), "of Kobe Bryant (395)", M(32, 800), GREY, "lm")
            text(d, (430, 635), "LeBron 525 − Kobe 395", M(26, 700), GREY, "lm")
        P = at("gap", "played") - 0.3
        if lt > P:
            text(d, (72, 790), "CHRISTMAS GAMES PLAYED", A(52), INK, "lm")
            # 20 stocking tiles, 10 x 2
            for i in range(20):
                t0 = P + i * 0.05
                if lt < t0: continue
                r, c = divmod(i, 10)
                x = 72 + c * 94; y = 870 + r * 130
                d.rounded_rectangle((x, y, x + 78, y + 70), 10, fill=RED if (i % 2 == 0) else BLUE)
                d.rounded_rectangle((x + 30, y + 50, x + 92, y + 110), 22, fill=RED if (i % 2 == 0) else BLUE)
                d.rectangle((x - 4, y - 4, x + 82, y + 18), fill=WHITE, outline=LINE, width=2)
                text(d, (x + 39, y + 40), str(i + 1), M(24, 900), WHITE, "mm")
        R = at("gap", "record.") - 0.6
        if lt > R:
            stamp(img, "20 = NBA RECORD", W // 2, 1250, lt, R, RED, 64, -4, fill=WHITE)

    elif sid == "return":
        head(d, 190, [("THIS ONE IS ", INK), ("PERSONAL", ("box", PURP))], 104)
        L = at("return", "left") - 0.25
        if lt > L:
            polaroid(img, v, "closeup", 300, 610, 340, 380, -5, prog, back((lt - L) / 0.35)); d = ImageDraw.Draw(img)
            text(d, (300, 850), "Lakers days (file photo)", M(24, 700), GREY, "mm")
            x0 = 560 + slide(lt, L + 0.15, 500)
            card(d, (x0, 420, x0 + 450, 560), fill=PURP)
            text(d, (x0 + 225, 490), "LEFT THE LAKERS", A(50), GOLD, "mm")
            d.polygon([(x0 + 200, 580), (x0 + 250, 580), (x0 + 225, 620)], fill=INK)
            card(d, (x0, 640, x0 + 450, 780), fill=BLUE)
            text(d, (x0 + 225, 710), "TO PHILADELPHIA", A(50), WHITE, "mm")
        F = at("return", "first") - 0.25
        if lt > F:
            # ticket card
            y = 940; x0 = 70 - slide(lt, F, 500)
            card(d, (x0, y, x0 + 940, y + 300), fill=WHITE, outline=INK, width=5)
            d.line((x0 + 680, y + 20, x0 + 680, y + 280), fill=LINE, width=4)
            for k in range(8): d.ellipse((x0 + 672, y + 26 + k * 34, x0 + 688, y + 42 + k * 34), fill=BG)
            text(d, (x0 + 40, y + 60), "CHRISTMAS DAY", M(30, 900), RED, "lm")
            text(d, (x0 + 40, y + 140), "SIXERS AT LAKERS", A(72), INK, "lm")
            text(d, (x0 + 40, y + 225), "1st meeting since he left", M(28, 800), GREY, "lm")
            if lt > at("return", "5") - 0.2:
                punch(d, (x0 + 810, y + 120), "5 PM", 70, lt, at("return", "5") - 0.2, BLUE)
                text(d, (x0 + 810, y + 200), "ET · L.A.", M(30, 900), INK, "mm")

    elif sid == "catch":
        head(d, 190, [("THE ", INK), ("CATCH", ("box", INK))], 130)
        B = at("catch", "back") - 0.25
        if lt > B:
            x0 = 70 - slide(lt, B, 500)
            card(d, (x0, 430, x0 + 940, 700), fill=WHITE, outline=BLUE, width=6)
            text(d, (x0 + 40, 490), "LEBRON JAMES", A(56), BLUE, "lm")
            text(d, (x0 + 40, 565), "Back issue", M(36, 800), INK, "lm")
            text(d, (x0 + 40, 625), "Ruled OUT on Wednesday", M(32, 700), GREY, "lm")
            stamp(img, "OUT", x0 + 790, 565, lt, B + 0.3, RED, 70, 8, fill=WHITE); d = ImageDraw.Draw(img)
        E = at("catch", "Embiid") - 0.25
        if lt > E:
            x0 = 70 - slide(lt, E, 500)
            card(d, (x0, 760, x0 + 940, 1030), fill=WHITE, outline=BLUE, width=6)
            text(d, (x0 + 40, 820), "JOEL EMBIID", A(56), BLUE, "lm")
            text(d, (x0 + 40, 895), "Left ankle sprain", M(36, 800), INK, "lm")
            text(d, (x0 + 40, 955), "Also out on Wednesday", M(32, 700), GREY, "lm")
        if lt > E + 0.8:
            tag(d, 70, 1110, "CHRISTMAS STATUS: ?", RED, 56)

    elif sid == "take":
        lb = cut("allstar_cut", 900)
        nice_sticker(img, lb, W - lb.width + 60, 1470 - lb.height, BLUE); d = ImageDraw.Draw(img)
        y = 190
        card(d, (60, y, W - 60, y + 470), fill=RED)
        text(d, (110, y + 85), "THE TAKE:", A(100), WHITE, "lm")
        for i, ln in enumerate(["NOBODY EVER", "CATCHES 525."]):
            text(d, (110, y + 215 + i * 110), ln, A(100), WHITE, "lm")
        K = at("take", "Durant,") - 0.25
        if lt > K:
            x0 = 70 - slide(lt, K, 500)
            card(d, (x0, 720, x0 + 560, 960), fill=WHITE, outline=INK, width=5)
            text(d, (x0 + 30, 770), "CLOSEST ACTIVE: DURANT", M(28, 900), GREY, "lm")
            text(d, (x0 + 30, 860), "367", A(110), NAVY, "lm")
            if lt > at("take", "158") - 0.2:
                punch(d, (x0 + 400, 860), "−158", 90, lt, at("take", "158") - 0.2, RED)
        E = at("take", "8") - 0.3
        if lt > E:
            x0 = 70 - slide(lt, E, 500)
            card(d, (x0, 1010, x0 + 560, 1250), fill=NAVY)
            text(d, (x0 + 30, 1060), "THAT'S ABOUT", M(28, 900), GOLD, "lm")
            text(d, (x0 + 30, 1150), "8 MORE", A(90), WHITE, "lm")
            text(d, (x0 + 30, 1215), "20-point Christmases", M(28, 800), WHITE, "lm")

    elif sid == "outro":
        head(d, 190, [("REVENGE ON ", INK), ("CHRISTMAS?", ("box", RED))], 104)
        polaroid(img, v, "lbj_a", W // 2, 760, 560, 560, -3, prog, back((lt - 0.05) / 0.35)); d = ImageDraw.Draw(img)
        if lt > 0.5:
            tag(d, 150, 1120, "DOES HE PLAY?", BLUE, 48)
            tag(d, 520, 1210, "DOES HE WIN?", PURP, 48, GOLD)
        if lt > at("outro", "Comment") - 0.2:
            text(d, (W // 2, 1360), "Comment below · Follow @sportssauce", M(32, 800), GREY, "mm")

    draw_credits(ImageDraw.Draw(img), sid)
