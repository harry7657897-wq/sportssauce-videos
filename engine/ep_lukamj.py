"""Luka vs Jordan's 30.12 career scoring average — debate / record-chase take.
Look: warm newsprint paper + Bulls red vs Lakers gold, Anton heads, horizontal 'race track' bars,
gap ruler, pace odometer, Bulls/Wizards split bars, THE TAKE card."""
import os, json as _json
import ss2
import ep_fake3 as fk
HERE = os.path.dirname(os.path.abspath(__file__))
BG = (246, 241, 230); INK = (24, 20, 20); RED = (200, 16, 46); GOLD = (244, 172, 24); PURP = (85, 37, 130)
WHITE = (255, 255, 255); GREY = (112, 106, 100); PAPER = (255, 252, 244); LINE = (226, 218, 200); WIZ = (0, 43, 92)
ss2.set_theme(style="light", bg1=BG, bg2=BG, dots=(232, 224, 206), card=WHITE, acc=RED,
              neg=RED, white=WHITE, grey=GREY, ink=INK, logo=INK, bar=RED, handle=RED,
              src=(126, 118, 108), credit_size=17, font_head=f"{HERE}/fonts/Anton.ttf", font_body=f"{HERE}/fonts/Montserrat.ttf",
              jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.22)
from ss2 import *
from cutouts import load_cut, nice_sticker as _ns
def nice_sticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return _ns(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); _ns(c, layer, x, y, shadow); img.paste(c, (0, 0), c)

NAME = "lukamj"
DATE = ""
JERSEY = ""
SPEED = 1.3
SOURCE = "Sources: Basketball-Reference · StatMuse · Sportskeeda (through Dec 17)"
fk.FOCUS.update({"wilt": (0.5, 0.25), "mj_84": (0.5, 0.3), "l_lak": (0.5, 0.25)})
polaroid, stamp = fk.polaroid, fk.stamp
GAP = {"hook": 0.3, "ladder": 0.3, "pace": 0.3, "math": 0.3, "catch": 0.3, "take": 0.35}

SCENES = [
    ("hook",
     "Michael Jordan's scariest record isn't six rings. It's thirty point one two. And Luka Doncic is coming for it.",
     "Michael Jordan's scariest record isn't 6 rings. It's 30.12. And Luka Dončić is coming for it."),
    ("ladder",
     "Highest career scoring average in N B A history: Jordan, thirty point one two. Wilt Chamberlain, thirty point oh seven. Third: Luka, at twenty-nine point five.",
     "Highest career scoring average in NBA history: Jordan, 30.12. Wilt Chamberlain, 30.07. Third: Luka, at 29.5."),
    ("pace",
     "The gap is about six tenths of a point. And this season, Luka is scoring thirty-six point one a night. Best in the league.",
     "The gap is about 0.6 of a point. And this season, Luka is scoring 36.1 a night. Best in the league."),
    ("math",
     "Keep that pace, and he passes Jordan in about fifty-five more games. That's roughly the rest of this season.",
     "Keep that pace, and he passes Jordan in about 55 more games. That's roughly the rest of this season."),
    ("catch",
     "The catch? With the Bulls, Jordan averaged thirty-one point five. Two Wizards seasons at twenty-one point two dragged him down to thirty point one.",
     "The catch? With the Bulls, Jordan averaged 31.5. Two Wizards seasons at 21.2 dragged him down to 30.1."),
    ("take",
     "The take: Luka takes number one, and keeps it. At twenty-seven, he's scoring more than ever. The decline is years away.",
     "The take: Luka takes No. 1, and keeps it. At 27, he's scoring more than ever. The decline is years away."),
    ("outro",
     "Does Luka retire above Jordan? Comment below, and follow Sports Sauce.",
     "Does Luka retire above Jordan? Comment below, and follow Sports Sauce."),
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


CUES = [("hook", "whoosh", 0.0), ("hook", "tick", at("hook", "rings.")), ("hook", "boom", at("hook", "30.12.")),
        ("hook", "whoosh", at("hook", "Luka")),
        ("ladder", "whoosh", 0.0), ("ladder", "tick", at("ladder", "30.12.")), ("ladder", "tick", at("ladder", "30.07.")),
        ("ladder", "boom", at("ladder", "29.5.")),
        ("pace", "tick", at("pace", "0.6")), ("pace", "riser", at("pace", "this") - 0.3), ("pace", "boom", at("pace", "36.1")),
        ("math", "whoosh", 0.0), ("math", "boom", at("math", "55")), ("math", "tick", at("math", "rest")),
        ("catch", "tick", 0.1), ("catch", "boom", at("catch", "31.5.")), ("catch", "boom", at("catch", "21.2")),
        ("catch", "tick", at("catch", "30.1.")),
        ("take", "boom", 0.15), ("take", "tick", at("take", "27,")), ("take", "crowd", at("take", "decline") - 0.2),
        ("outro", "tick", at("outro", "Does"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["mj_97", "l_b"], "ladder": ["wilt"], "pace": ["l_lak"], "math": [],
                "catch": ["mj_97"], "take": ["l_lak"], "outro": ["mj_84", "l_lak"]}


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


def card(d, box, r=18, fill=WHITE, outline=INK, width=5):
    d.rounded_rectangle((box[0] + 10, box[1] + 10, box[2] + 10, box[3] + 10), r, fill=LINE)
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def head(d, y, parts, size, dy=0, x0=70):
    f = A(size); x = x0
    for s, col in parts:
        w = tw(d, s, f)
        if isinstance(col, tuple) and len(col) == 2 and col[0] == "box":
            d.rectangle((x - 8, y + dy + int(size * 0.1), x + w + 14, y + dy + int(size * 1.22)), fill=col[1])
            text(d, (x + 3, y + dy), s, f, WHITE); x += w + 26
        else:
            text(d, (x, y + dy), s, f, col); x += w
    return y + int(size * 1.2)


def bar(d, y, val, lo, hi, col, lab, lt, st, x0=70, x1=None, h=96, txtcol=WHITE):
    """Horizontal race bar: length proportional to val inside [lo, hi]."""
    if lt < st: return
    x1 = x1 or W - 70
    k = ease((lt - st) / 0.6)
    full = x0 + int((x1 - x0) * (val - lo) / (hi - lo))
    xe = x0 + int((full - x0) * k)
    d.rounded_rectangle((x0, y, x1, y + h), h // 2, fill=LINE)
    d.rounded_rectangle((x0, y, max(x0 + h, xe), y + h), h // 2, fill=col)
    text(d, (x0 + 34, y + h // 2), lab, M(34, 900), txtcol, "lm")
    shown = lo + (val - lo) * k
    text(d, (max(x0 + h, xe) - 24, y + h // 2), f"{shown:.2f}", A(62), txtcol, "rm")


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        mj = cut("mj_97_cut", 1050)
        nice_sticker(img, mj, -60 - slide(lt, 0.0, 500), 1560 - mj.height, RED)
        L = at("hook", "Luka") - 0.25
        if lt > L:
            lk = cut("l_b_cut", 900)
            nice_sticker(img, lk, W - lk.width - 40 + slide(lt, L, 500), 1560 - lk.height, GOLD)
        d = ImageDraw.Draw(img)
        text(d, (W - 70, 260 + dy), "NOT 6 RINGS.", A(64), GREY, "rm")
        if lt > 0.5:
            d.line((W - 70 - tw(d, "NOT 6 RINGS.", A(64)), 300, W - 70, 300), fill=RED, width=8)
        S = at("hook", "30.12.") - 0.25
        if lt > S:
            card(d, (W - 560, 340, W - 70, 600), fill=PAPER, outline=RED, width=7)
            punch(d, (W - 315, 445), "30.12", 150, lt, S, RED)
            text(d, (W - 315, 560), "CAREER POINTS PER GAME", M(25, 900), INK, "mm")
        if lt > L:
            stamp(img, "LUKA IS COMING", 330, 380, lt, L, PURP, 56, -5, fill=PAPER)

    elif sid == "ladder":
        head(d, 200, [("HIGHEST CAREER ", INK)], 92, dy)
        head(d, 310, [("SCORING ", INK), ("AVERAGE", ("box", RED))], 92, dy)
        text(d, (70, 470), "NBA history · regular season", M(30, 800), GREY, "lm")
        rows = [("1", "MICHAEL JORDAN", 30.12, RED, WHITE, at("ladder", "Jordan,") - 0.2),
                ("2", "WILT CHAMBERLAIN", 30.07, INK, WHITE, at("ladder", "Wilt") - 0.2),
                ("3", "LUKA DONČIĆ", 29.51, GOLD, INK, at("ladder", "Luka,") - 0.2)]
        for i, (rk, nm, val, col, tc, st) in enumerate(rows):
            y = 560 + i * 170
            if lt < st: continue
            text(d, (95, y + 48), rk, A(80), col if col != GOLD else PURP, "mm")
            bar(d, y, val, 27.0, 30.3, col, nm, lt, st, x0=160, txtcol=tc)
        if lt > at("ladder", "Luka,") + 0.5:
            polaroid(img, v, "wilt", 840, 1230, 260, 300, 6, prog, back((lt - at("ladder", "Wilt")) / 0.35)); d = ImageDraw.Draw(img)
            text(d, (840, 1420), "Wilt (file photo)", M(22, 700), GREY, "mm")
            pill(d, 70, 1150, "Luka: active", 38, fg=WHITE, bgc=PURP)
            pill(d, 70, 1250, "MJ & Wilt: retired", 38, fg=WHITE, bgc=INK)

    elif sid == "pace":
        head(d, 200, [("THE ", INK), ("GAP", ("box", RED))], 120, dy)
        # gap ruler 29.5 -> 30.12
        x0, x1, y = 90, W - 90, 560
        d.line((x0, y, x1, y), fill=INK, width=6)
        for i in range(8):
            x = x0 + (x1 - x0) * i // 7
            d.line((x, y - 22, x, y + 22), fill=INK, width=4)
        k = ease(lt / 0.8)
        xl = x0 + int((x1 - x0) * 0.0); xm = x0 + int((x1 - x0) * k)
        d.rectangle((xl, y - 14, xm, y + 14), fill=GOLD)
        text(d, (x0, y + 70), "LUKA 29.5", M(32, 900), PURP, "lm")
        text(d, (x1, y + 70), "MJ 30.12", M(32, 900), RED, "rm")
        G = at("pace", "0.6") - 0.25
        if lt > G:
            punch(d, (W // 2, 440), "0.6", 130, lt, G, INK)
        P = at("pace", "this") - 0.2
        if lt > P:
            m = cut("l_lak_cut2", 900)
            nice_sticker(img, m, W - m.width + 120 + slide(lt, P, 500), 1600 - m.height, GOLD); d = ImageDraw.Draw(img)
            card(d, (70, 760, 560, 1120), fill=PURP, outline=PURP)
            text(d, (110, 815), "THIS SEASON", M(30, 900), GOLD, "lm")
            punch(d, (315, 960), "36.1", 170, lt, at("pace", "36.1") - 0.2, WHITE)
            text(d, (315, 1075), "POINTS PER GAME", M(26, 900), WHITE, "mm")
        B = at("pace", "Best") - 0.2
        if lt > B:
            stamp(img, "NO. 1 IN THE NBA", 330, 1230, lt, B, RED, 52, -4, fill=PAPER)

    elif sid == "math":
        head(d, 200, [("THE ", INK), ("MATH", ("box", PURP))], 120, dy)
        text(d, (70, 400), "If Luka keeps scoring 36.1 a night", M(32, 800), GREY, "lm")
        # 55 game tiles, 11 x 5
        N = at("math", "55") - 0.3
        for i in range(55):
            t0 = max(0, N - 0.6) + i * 0.025
            if lt < t0: continue
            r, c = divmod(i, 11)
            x = 76 + c * 86; y = 470 + r * 86
            d.rounded_rectangle((x, y, x + 74, y + 74), 12, fill=GOLD if i < 54 else RED)
            text(d, (x + 37, y + 37), str(i + 1), M(22, 900), INK if i < 54 else WHITE, "mm")
        if lt > N:
            card(d, (70, 960, W - 70, 1220), fill=PAPER, outline=INK, width=6)
            punch(d, (250, 1090), "≈55", 150, lt, N, RED)
            text(d, (430, 1050), "MORE GAMES", A(70), INK, "lm")
            text(d, (430, 1135), "to pass Jordan's 30.12", M(32, 800), GREY, "lm")
        R = at("math", "rest") - 0.3
        if lt > R:
            pill(d, 70 - slide(lt, R, 400), 1290, "≈ the rest of this season", 42, fg=WHITE, bgc=PURP)

    elif sid == "catch":
        head(d, 200, [("THE ", INK), ("CATCH", ("box", INK))], 120, dy)
        mj = cut("mj_97_cut", 820)
        nice_sticker(img, mj, W - mj.width + 140 + slide(lt, 0.0, 500), 1600 - mj.height, RED); d = ImageDraw.Draw(img)
        B = at("catch", "Bulls,") - 0.2
        if lt > B:
            x0 = 70 - slide(lt, B, 500)
            card(d, (x0, 420, x0 + 520, 680), fill=RED, outline=RED)
            text(d, (x0 + 30, 470), "WITH THE BULLS", M(28, 900), WHITE, "lm")
            punch(d, (x0 + 200, 590), "31.5", 130, lt, at("catch", "31.5.") - 0.2, WHITE)
            text(d, (x0 + 400, 610), "930 G", M(28, 900), WHITE, "mm")
        Z = at("catch", "Wizards") - 0.2
        if lt > Z:
            x0 = 70 - slide(lt, Z, 500)
            card(d, (x0, 730, x0 + 520, 990), fill=WIZ, outline=WIZ)
            text(d, (x0 + 30, 780), "2 WIZARDS SEASONS", M(28, 900), WHITE, "lm")
            punch(d, (x0 + 200, 900), "21.2", 130, lt, at("catch", "21.2") - 0.2, WHITE)
            text(d, (x0 + 400, 920), "142 G", M(28, 900), WHITE, "mm")
        C = at("catch", "30.1.") - 0.3
        if lt > C:
            x0 = 70 - slide(lt, C, 500)
            card(d, (x0, 1040, x0 + 520, 1280), fill=PAPER, outline=INK, width=6)
            text(d, (x0 + 30, 1090), "CAREER", M(28, 900), GREY, "lm")
            punch(d, (x0 + 200, 1195), "30.1", 120, lt, C, INK)
            text(d, (x0 + 400, 1205), "▼ 1.4", M(34, 900), RED, "mm")

    elif sid == "take":
        m = cut("l_lak_cut2", 820)
        nice_sticker(img, m, W - m.width + 100, 1600 - m.height, GOLD); d = ImageDraw.Draw(img)
        y = 200 + dy
        card(d, (60, y, W - 60, y + 560), fill=PURP, outline=PURP)
        text(d, (110, y + 80), "THE TAKE:", A(96), GOLD, "lm")
        for i, ln in enumerate(["LUKA TAKES NO. 1", "AND KEEPS IT."]):
            text(d, (110, y + 220 + i * 115), ln, A(90), WHITE, "lm")
        rows = [("Age 27", at("take", "27,") - 0.2, INK),
                ("36.1 PPG = career high", at("take", "scoring") - 0.2, RED),
                ("decline: years away", at("take", "decline") - 0.2, PURP)]
        for i, (s, t0, col) in enumerate(rows):
            if lt < t0: continue
            pill(d, 70 - slide(lt, t0, 300), 840 + i * 120, s, 40, fg=WHITE, bgc=col)

    elif sid == "outro":
        head(d, 200, [("ABOVE ", INK), ("JORDAN?", ("box", RED))], 110, dy)
        polaroid(img, v, "mj_84", 300, 780, 360, 420, -5, prog, back((lt - 0.05) / 0.35))
        polaroid(img, v, "l_lak", 780, 800, 360, 420, 5, prog, back((lt - 0.2) / 0.35)); d = ImageDraw.Draw(img)
        if lt > 0.6:
            pill(d, 300, 1160, "MJ 30.12", 46, fg=WHITE, bgc=RED, anchor="m")
            pill(d, 780, 1160, "LUKA 29.5", 46, fg=INK, bgc=GOLD, anchor="m")
        if lt > at("outro", "Comment") - 0.2:
            text(d, (W // 2, 1320), "Comment below · Follow @sportssauce", M(32, 800), GREY, "mm")

    draw_credits(ImageDraw.Draw(img), sid)
