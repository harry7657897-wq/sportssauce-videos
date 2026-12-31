"""Luka Doncic 40 pts / 10 ast in his return (Tue Dec 29 2026, LAL 131-113 HOU) — news reaction.
Look: pale butter-gold paper w/ drifting faint purple diagonal hatch bands, Lakers purple/gold + Rockets red for the
opponent, Poppins ExtraBold heads on slanted GOLD marker slabs, Anton numbers, 'sick bay' thermometer hook that fills
to 40, 26-game calendar grid w/ 11 gold '40' tiles, Big O podium (46 / 32 / 32), Grimes 7-for-7 net row,
l_b full-body cut-out + l_lak polaroid, purple THE TAKE ticket w/ 15-to-go meter. AI voice."""
import os, math, json as _json
import ss2
import ep_fake3 as fk
HERE = os.path.dirname(os.path.abspath(__file__))
BG = (252, 246, 226); INK = (38, 20, 64); PURPLE = (85, 37, 130); GOLD = (253, 185, 39); WHITE = (255, 255, 255)
GREY = (120, 108, 128); HATCH = (243, 234, 208); DIM = (230, 220, 196); RED = (206, 17, 65); LILAC = (196, 176, 226)
ss2.set_theme(style="light", bg1=BG, bg2=BG, dots=HATCH, card=WHITE, acc=PURPLE,
              neg=RED, white=WHITE, grey=GREY, ink=INK, logo=PURPLE, bar=GOLD, handle=PURPLE,
              src=(132, 118, 132), credit_size=17, font_head=f"{HERE}/fonts/Anton.ttf",
              font_body=f"{HERE}/fonts/Montserrat.ttf", jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.24)
from ss2 import *
from PIL import ImageFont
from cutouts import load_cut, nice_sticker as _ns


def nice_sticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return _ns(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); _ns(c, layer, x, y, shadow); img.paste(c, (0, 0), c)


NAME = "luka40back"
DATE = ""
JERSEY = ""
SPEED = 1.32
SOURCE = "Sources: ESPN · AP (CBS LA) · Yahoo Sports · Lakers PR"
fk.FOCUS.update({"l_lak": (0.5, 0.25), "reaves_a": (0.5, 0.3)})
polaroid, stamp, count = fk.polaroid, fk.stamp, fk.count
_pf = {}


def P(size):
    if size not in _pf: _pf[size] = ImageFont.truetype(f"{HERE}/fonts/Poppins-ExtraBold.ttf", size)
    return _pf[size]


SCENES = [
    ("hook",
     "Sick, with a bruised quad, he missed two games. Then Luka Doncic came back, and dropped forty.",
     "Sick, with a bruised quad, he missed two games. Then Luka Dončić came back… and dropped 40."),
    ("game",
     "Forty points, ten assists, six threes, and eighteen in the first quarter alone. The Lakers beat Houston, one thirty-one to one thirteen.",
     "40 points, 10 assists, 6 threes, and 18 in the first quarter alone. The Lakers beat Houston, 131 to 113."),
    ("forty",
     "That's his eleventh forty-point game this season, in just twenty-six games. Most in the league. The last player with eleven that fast? James Harden, in twenty nineteen, twenty.",
     "That's his 11th 40-point game this season, in just 26 games. Most in the league. The last player with 11 that fast? James Harden, in 2019-20."),
    ("bigo",
     "It was also his thirty-second career game with forty points and ten assists. That ties Harden for second all time. Only Oscar Robertson has more, with forty-six.",
     "It was also his 32nd career game with 40 points and 10 assists. That ties Harden for second all time. Only Oscar Robertson has more, with 46."),
    ("grimes",
     "Even the bench was on fire. Quentin Grimes went seven for seven from three, tying a Lakers record held by Kobe Bryant. L A is now twenty-five and eight.",
     "Even the bench was on fire. Quentin Grimes went 7 for 7 from three, tying a Lakers record held by Kobe Bryant. LA is now 25 and 8."),
    ("take",
     "The take: the Big O's record is in real danger. Luka needs fifteen more to pass him. He already has five this season, and it's still December. Give him three seasons, tops.",
     "The take: the Big O's record is in real danger. Luka needs 15 more to pass him. He already has 5 this season, and it's still December. Give him three seasons, tops."),
    ("outro",
     "Will Luka pass Oscar Robertson? Comment below, and follow Sports Sauce.",
     "Will Luka pass Oscar Robertson? Comment below, and follow Sports Sauce."),
]
GAP = {s[0]: 0.28 for s in SCENES}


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


CUES = [("hook", "tick", at("hook", "two")), ("hook", "riser", at("hook", "Then")), ("hook", "boom", at("hook", "40.")),
        ("game", "whoosh", 0.0), ("game", "boom", at("game", "40")), ("game", "tick", at("game", "10")), ("game", "tick", at("game", "6")),
        ("game", "tick", at("game", "18")), ("game", "boom", at("game", "131")),
        ("forty", "whoosh", 0.0), ("forty", "boom", at("forty", "11th")), ("forty", "tick", at("forty", "26")), ("forty", "boom", at("forty", "Harden,")),
        ("bigo", "whoosh", 0.0), ("bigo", "tick", at("bigo", "32nd")), ("bigo", "boom", at("bigo", "ties")), ("bigo", "boom", at("bigo", "46.")),
        ("grimes", "whoosh", 0.0), ("grimes", "tick", at("grimes", "7")), ("grimes", "boom", at("grimes", "Kobe")), ("grimes", "tick", at("grimes", "25")),
        ("take", "boom", 0.15), ("take", "tick", at("take", "15")), ("take", "tick", at("take", "5")), ("take", "boom", at("take", "three")),
        ("outro", "tick", at("outro", "Oscar"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["l_b"], "game": ["l_lak"], "bigo": ["l_b"], "outro": ["l_b"]}


def draw_credits(d, sid):
    names = []
    for s in SCENE_PHOTOS.get(sid, []):
        c = PHOTO_CREDITS.get(s)
        if c and c not in names: names.append(c)
    if not names: return
    text(d, (W // 2, H - 100), "Photo: " + " · ".join(names) + ", via Wikimedia Commons", M(17, 600), ss2.TH["src"], "mm")


def hatch(d, t):
    """Faint purple-ish diagonal hatch bands drifting slowly — this video's backdrop."""
    off = int(t * 14) % 120
    for k in range(-20, 30):
        x = k * 120 + off
        d.polygon([(x, 0), (x + 46, 0), (x + 46 - 700, H), (x - 700, H)], fill=HATCH)


def title(d, y, lines, size, a=1.0, dy=0, x0=80):
    """Poppins ExtraBold; ('word','g') parts sit on a slanted gold marker slab."""
    f = P(size)
    for line in lines:
        x = x0
        for s, kind in line:
            w = tw(d, s, f)
            if kind == "g":
                k = ease(a); pad = int(size * 0.18)
                x1 = x - pad + int((w + 2 * pad) * k)
                d.polygon([(x - pad + 10, y + dy + int(size * 0.18)), (x1 + 10, y + dy + int(size * 0.12)),
                           (x1 - 10, y + dy + int(size * 1.3)), (x - pad - 10, y + dy + int(size * 1.36))], fill=GOLD)
                text(d, (x, y + dy), s, f, PURPLE)
            elif kind == "r":
                text(d, (x, y + dy), s, f, RED)
            else:
                text(d, (x, y + dy), s, f, INK)
            x += w + int(size * 0.3)
        y += int(size * 1.4)
    return y


def card(d, box, r=24, fill=WHITE, outline=PURPLE, width=5, shadow=True):
    if shadow: d.rounded_rectangle((box[0] + 10, box[1] + 12, box[2] + 10, box[3] + 12), r, fill=DIM)
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def cut(slot, h):
    return load_cut(f"{HERE}/photos_{NAME}/_{slot}_cut.png", h)


def thermo(d, x, ytop, ybot, k, label):
    """Vertical thermometer, filled to fraction k (0..1)."""
    r = 62
    d.rounded_rectangle((x - 34, ytop, x + 34, ybot), 34, fill=WHITE, outline=INK, width=6)
    d.ellipse((x - r, ybot - 40, x + r, ybot - 40 + 2 * r), fill=RED, outline=INK, width=6)
    fy = int(ybot - (ybot - ytop - 30) * k)
    d.rounded_rectangle((x - 20, fy, x + 20, ybot + 10), 20, fill=RED)
    for i in range(0, 5):
        yy = ybot - 40 - i * (ybot - ytop - 70) // 4
        d.line((x + 44, yy, x + 74, yy), fill=INK, width=5)
        text(d, (x + 88, yy), str(i * 10), M(28, 900), GREY, "lm")
    text(d, (x, ybot + 130), label, M(26, 900), GREY, "mm")


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)
    S0 = {x["id"]: x["start"] for x in v.timing}[sid]
    hatch(d, S0 + lt)

    if sid == "hook":
        title(d, 200, [[("SICK BAY", "ink")], [("TO 40.", "g")]], 140, a, dy)
        m = cut("l_b", 1060)
        nice_sticker(img, m, W - m.width - 60 + slide(lt, 0.05, 600), 1490 - m.height, PURPLE); d = ImageDraw.Draw(img)
        T = at("hook", "Then") - 0.2; U = at("hook", "40.") - 0.4
        k = 0.12 if lt < T else min(1.0, 0.12 + 0.88 * ease((lt - T) / max(0.3, U - T + 0.3)))
        thermo(d, 190, 660, 1240, k, "POINTS")
        S = at("hook", "two") - 0.3
        if lt > S:
            y = 680 + slide(lt, S, 300)
            card(d, (330, y, 640, y + 230), fill=WHITE, outline=RED, width=6)
            punch(d, (485, y + 95), "2", 120, lt, S, RED)
            text(d, (485, y + 190), "GAMES MISSED", M(24, 900), GREY, "mm")
        if lt > U:
            stamp(img, "40 PTS", 470, 1050, lt, U, PURPLE, 90, -6, fill=GOLD)

    elif sid == "game":
        title(d, 200, [[("THE", "ink"), ("RETURN", "g")]], 120, a, dy)
        tiles = [("PTS", "40", "40"), ("AST", "10", "10"), ("3PM", "6", "6"), ("1ST QTR", "18", "18")]
        for i, (lab, val, w_) in enumerate(tiles):
            st = at("game", w_) - 0.3
            if lt < st: continue
            x = 70 + (i % 2) * 480; y = 420 + (i // 2) * 290 + slide(lt, st, 300)
            col = PURPLE if i in (0, 3) else WHITE
            card(d, (x, y, x + 450, y + 260), fill=col, outline=PURPLE, width=6)
            punch(d, (x + 225, y + 110), val, 150, lt, st, GOLD if col == PURPLE else PURPLE)
            text(d, (x + 225, y + 215), lab, M(34, 900), LILAC if col == PURPLE else GREY, "mm")
        U = at("game", "131") - 0.3
        if lt > U:
            y = 1030 + slide(lt, U, 300)
            card(d, (70, y, W - 70, y + 330), fill=WHITE, outline=INK, width=6)
            text(d, (W // 2, y + 45), "FINAL · TUESDAY IN LA", M(26, 900), GREY, "mm")
            text(d, (290, y + 110), "LAKERS", M(38, 900), PURPLE, "mm")
            text(d, (W - 290, y + 110), "ROCKETS", M(38, 900), RED, "mm")
            punch(d, (290, y + 220), "131", 150, lt, U, PURPLE)
            text(d, (W // 2, y + 220), "–", A(110), GREY, "mm")
            punch(d, (W - 290, y + 220), "113", 150, lt, U + 0.12, RED)

    elif sid == "forty":
        title(d, 200, [[("11 FORTY-BALLS", "ink")], [("IN 26 GAMES", "g")]], 100, a, dy)
        S = at("forty", "11th") - 0.3
        if lt > S:
            # 26 squares = his 26 games; 11 gold '40' tiles (grouped, not in game order)
            hits = set(range(11))
            n_on = count(lt, S, 1.2, 11)
            on_seen = 0
            for i in range(26):
                st = S + i * 0.04
                if lt < st: continue
                x = 95 + (i % 7) * 130; y = 520 + (i // 7) * 130
                kk = back((lt - st) / 0.2); s = int(56 * kk)
                is_hit = i in hits
                if is_hit: on_seen += 1
                lit = is_hit and on_seen <= n_on
                d.rounded_rectangle((x + 56 - s, y + 56 - s, x + 56 + s, y + 56 + s), 16,
                                    fill=GOLD if lit else WHITE, outline=PURPLE if lit else DIM, width=5)
                if kk > 0.8 and lit: text(d, (x + 56, y + 58), "40", A(52), PURPLE, "mm")
            text(d, (W // 2, 1060), "11 OF HIS 26 GAMES THIS SEASON", M(24, 800), GREY, "mm")
        T = at("forty", "Most") - 0.3
        if lt > T:
            pill(d, W // 2, 1130, "MOST IN THE NBA", 40, fg=WHITE, bgc=PURPLE, anchor="m")
        U = at("forty", "Harden,") - 0.3
        if lt > U:
            y = 1230 + slide(lt, U, 300)
            card(d, (110, y, W - 110, y + 200), fill=INK, outline=INK)
            text(d, (W // 2, y + 60), "LAST TO DO IT THAT FAST", M(28, 900), GOLD, "mm")
            text(d, (W // 2, y + 135), "JAMES HARDEN · 2019-20", P(54), WHITE, "mm")

    elif sid == "bigo":
        title(d, 200, [[("40 PTS +", "ink"), ("10 AST", "g")]], 110, a, dy)
        text(d, (80, 400 + dy), "MOST CAREER REGULAR-SEASON GAMES", M(28, 900), GREY, "lm")
        m = cut("l_b", 760)
        bars = [("OSCAR ROBERTSON", 46, INK, at("bigo", "Oscar") - 0.3),
                ("JAMES HARDEN", 32, GREY, at("bigo", "Harden") - 0.3),
                ("LUKA DONČIĆ", 32, PURPLE, at("bigo", "32nd") - 0.3)]
        for i, (nm, val, col, st) in enumerate(bars):
            if lt < st: continue
            y = 480 + i * 190; full = 600; k = ease((lt - st) / 0.6)
            text(d, (80, y), nm, M(32, 900), INK, "lm")
            d.rounded_rectangle((80, y + 30, 80 + full, y + 110), 16, fill=WHITE, outline=DIM, width=4)
            d.rounded_rectangle((80, y + 30, 80 + max(40, int(full * val / 46 * k)), y + 110), 16, fill=col)
            text(d, (80 + int(full * val / 46 * k) - 20, y + 72), str(count(lt, st, 0.6, val)), A(62),
                 GOLD if col == PURPLE else WHITE, "rm")
        T = at("bigo", "ties") - 0.2
        if lt > T:
            stamp(img, "TIED 2ND", 330, 1150, lt, T, PURPLE, 76, -5, fill=GOLD)
        nice_sticker(img, m, W - m.width - 40 + slide(lt, 0.1, 500), 1490 - m.height, GOLD); d = ImageDraw.Draw(img)

    elif sid == "grimes":
        title(d, 200, [[("BENCH ON", "ink"), ("FIRE", "g")]], 120, a, dy)
        S = at("grimes", "7") - 0.3
        if lt > S:
            text(d, (80, 430), "QUENTIN GRIMES · 3-POINTERS", M(30, 900), GREY, "lm")
            for i in range(7):
                st = S + i * 0.09
                if lt < st: continue
                cx = 135 + i * 130; cy = 540; kk = back((lt - st) / 0.2); r = int(52 * kk)
                d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=GOLD, outline=PURPLE, width=6)
                if kk > 0.8:
                    d.line((cx - 20, cy, cx - 4, cy + 18, cx + 24, cy - 18), fill=PURPLE, width=9)
            text(d, (W - 80, 660), "7 / 7", A(80), PURPLE, "rm")
        T = at("grimes", "Kobe") - 0.4
        if lt > T:
            y = 780 + slide(lt, T, -500)
            card(d, (70, y, W - 70, y + 220), fill=PURPLE, outline=PURPLE)
            text(d, (W // 2, y + 60), "LAKERS RECORD · NO MISS", M(24, 900), LILAC, "mm")
            text(d, (W // 2, y + 145), "TIED KOBE BRYANT", P(62), GOLD, "mm")
        U = at("grimes", "25") - 0.3
        if lt > U:
            y = 1070 + slide(lt, U, 300)
            card(d, (270, y, W - 270, y + 270), fill=WHITE, outline=PURPLE, width=6)
            text(d, (W // 2, y + 50), "LAKERS NOW", M(28, 900), GREY, "mm")
            punch(d, (W // 2, y + 170), "25-8", 150, lt, U, PURPLE)

    elif sid == "take":
        y = 190 + dy
        card(d, (60, y, W - 60, y + 560), fill=PURPLE, outline=PURPLE)
        for nx in (60, W - 60):
            d.ellipse((nx - 30, y + 250, nx + 30, y + 310), fill=BG)
        text(d, (110, y + 105), "THE TAKE:", A(110), GOLD, "lm")
        for i, ln in enumerate(["THE BIG O'S RECORD", "IS IN REAL DANGER.", "3 SEASONS, TOPS."]):
            text(d, (110, y + 240 + i * 95), ln, P(60), WHITE, "lm")
        S = at("take", "15") - 0.3
        if lt > S:
            yy = 830
            text(d, (80, yy), "40-10 GAMES TO PASS OSCAR", M(30, 900), GREY, "lm")
            text(d, (W - 80, yy), f"{count(lt, S, 0.8, 15)} TO GO", A(60), RED, "rm")
            for i in range(47):
                x = 80 + (i % 24) * 38; y2 = yy + 60 + (i // 24) * 60
                if i < 32: col = PURPLE
                elif i < 46: col = WHITE
                else: col = GOLD
                vis = i < 32 or lt > S + (i - 32) * 0.05
                if vis: d.rounded_rectangle((x, y2, x + 30, y2 + 48), 8, fill=col, outline=PURPLE, width=3)
            text(d, (80, yy + 210), "■ LUKA: 32", M(24, 900), PURPLE, "lm")
            text(d, (420, yy + 210), "□ 14 TO TIE", M(24, 900), GREY, "lm")
            text(d, (650, yy + 210), "■ NO. 47 = PASSES HIM", M(24, 900), (200, 140, 20), "lm")
        T = at("take", "5") - 0.3
        if lt > T:
            y3 = 1130 + slide(lt, T, 300)
            card(d, (70, y3, W - 70, y3 + 250), fill=WHITE, outline=GOLD, width=8)
            punch(d, (230, y3 + 125), "5", 170, lt, T, PURPLE)
            text(d, (400, y3 + 90), "40-10 GAMES THIS", M(34, 900), INK, "lm")
            text(d, (400, y3 + 150), "SEASON ALREADY", M(34, 900), INK, "lm")

    elif sid == "outro":
        title(d, 200, [[("PASSING", "ink")], [("THE BIG O?", "g")]], 130, a, dy)
        m = cut("l_b", 900)
        nice_sticker(img, m, W - m.width - 70, 1490 - m.height, PURPLE); d = ImageDraw.Draw(img)
        if lt > 0.4:
            pill(d, 80, 820, "YES, SOON", 46, fg=WHITE, bgc=PURPLE, anchor="l")
            pill(d, 80, 960, "NEVER", 46, fg=WHITE, bgc=RED, anchor="l")
        if lt > at("outro", "Comment") - 0.2:
            text(d, (80, 1180), "Comment below", M(36, 800), INK, "lm")
            text(d, (80, 1235), "Follow @sportssauce", M(32, 800), GREY, "lm")

    draw_credits(ImageDraw.Draw(img), sid)
