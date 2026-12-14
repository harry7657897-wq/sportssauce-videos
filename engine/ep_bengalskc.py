"""Bengals 30, Chiefs 20 — news reaction: light peach-cream bg in Bengals orange/black + Chiefs red, Anton + Montserrat,
head-to-head W/L tiles, THE TAKE card."""
import os, json as _json
import ss2
import ep_fake3 as fk
HERE = os.path.dirname(os.path.abspath(__file__))
BG = (255, 244, 234); INK = (18, 16, 14); OR = (251, 79, 20); KC = (227, 24, 55); WHITE = (255, 255, 255)
GREY = (112, 100, 92); BLACK = (20, 18, 16); SOFT = (255, 226, 206); GOLD = (255, 184, 28); TURF = (46, 125, 66)
ss2.set_theme(style="light", bg1=BG, bg2=BG, dots=(246, 222, 204), card=WHITE, acc=OR,
              neg=KC, white=WHITE, grey=GREY, ink=INK, logo=OR, bar=OR, handle=OR,
              src=(130, 116, 106), credit_size=17, font_head=f"{HERE}/fonts/Anton.ttf", font_body=f"{HERE}/fonts/Montserrat.ttf", jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.22)
from ss2 import *
from cutouts import load_cut, nice_sticker as _ns
def nice_sticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return _ns(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); _ns(c, layer, x, y, shadow); img.paste(c, (0, 0), c)

NAME = "bengalskc"
DATE = ""
JERSEY = ""
SPEED = 1.2
SOURCE = "Sources: AP · ESPN · Bengals.com · Yahoo Sports · TSN · Yardbarker"
fk.FOCUS.update({"burrow_a": (0.5, 0.25), "burrow_c": (0.5, 0.3), "mahomes_b": (0.5, 0.3), "mahomes_c": (0.5, 0.25)})
polaroid, stamp = fk.polaroid, fk.stamp
GAP = {"hook": 0.3, "score": 0.25, "pick": 0.25, "dagger": 0.3, "lines": 0.3, "h2h": 0.3, "take": 0.35}

SCENES = [
    ("hook",
     "Patrick Mahomes has a Joe Burrow problem.",
     "Patrick Mahomes has a Joe Burrow problem."),
    ("score",
     "The Bengals beat the Chiefs thirty to twenty in Cincinnati. Both teams are now nine and four.",
     "The Bengals beat the Chiefs 30 to 20 in Cincinnati. Both teams are now 9-4."),
    ("pick",
     "Kansas City had third and goal, down twenty-three to twenty, with about four minutes left. Mahomes threw into the end zone, and former Chief Bryan Cook picked it off.",
     "Kansas City had third and goal, down 23 to 20, with about 4 minutes left. Mahomes threw into the end zone, and former Chief Bryan Cook picked it off."),
    ("dagger",
     "Then Dexter Lawrence recovered a Mahomes fumble in the end zone. Touchdown. Thirty to twenty.",
     "Then Dexter Lawrence recovered a Mahomes fumble in the end zone. Touchdown. 30 to 20."),
    ("lines",
     "Mahomes threw for two hundred forty-three yards and two touchdowns, but also two interceptions. Burrow ran one in himself on a sneak.",
     "Mahomes threw for 243 yards and 2 touchdowns, but also 2 interceptions. Burrow ran one in himself on a sneak."),
    ("h2h",
     "Their first five meetings were all nail-biters. Burrow now leads the head-to-head four to two, playoffs included. Only Josh Allen has more wins against Mahomes.",
     "Their first five meetings were all nail-biters. Burrow now leads the head-to-head 4-2, playoffs included. Only Josh Allen has more wins against Mahomes."),
    ("take",
     "The take: Burrow isn't scared of Mahomes, and his team plays like it. If these two meet in January, I'm taking Cincinnati.",
     "The take: Burrow isn't scared of Mahomes, and his team plays like it. If these two meet in January, I'm taking Cincinnati."),
    ("outro",
     "Playoff rematch: Bengals or Chiefs? Comment below, and follow Sports Sauce.",
     "Playoff rematch: Bengals or Chiefs? Comment below, and follow Sports Sauce."),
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


CUES = [("hook", "tick", at("hook", "Mahomes")), ("hook", "boom", at("hook", "Burrow")),
        ("score", "whoosh", 0.0), ("score", "boom", at("score", "30")), ("score", "tick", at("score", "9-4")),
        ("pick", "riser", 0.0), ("pick", "tick", at("pick", "23")), ("pick", "boom", at("pick", "picked")),
        ("dagger", "tick", at("dagger", "fumble")), ("dagger", "boom", at("dagger", "Touchdown")), ("dagger", "boom", at("dagger", "30")),
        ("lines", "whoosh", 0.0), ("lines", "tick", at("lines", "243")), ("lines", "boom", at("lines", "interceptions")), ("lines", "tick", at("lines", "Burrow")),
        ("h2h", "tick", at("h2h", "five")), ("h2h", "boom", at("h2h", "4-2")), ("h2h", "tick", at("h2h", "Allen")),
        ("take", "boom", 0.15), ("take", "tick", at("take", "his")), ("take", "boom", at("take", "Cincinnati")),
        ("outro", "tick", at("outro", "Bengals"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["burrow_c"], "score": [], "pick": [], "dagger": ["mahomes_c"], "lines": ["mahomes_b", "burrow_a"],
                "h2h": [], "take": ["burrow_a"], "outro": ["burrow_c", "mahomes_b"]}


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


def card(d, box, r=26, fill=WHITE, outline=INK, width=5):
    d.rounded_rectangle((box[0] + 10, box[1] + 12, box[2] + 10, box[3] + 12), r, fill=(236, 206, 186))
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def stripes(d, box, n=6):
    """Tiger-stripe accent inside a box (Bengals)."""
    x0, y0, x1, y1 = box
    for i in range(n):
        x = x0 + 40 + i * (x1 - x0 - 80) // n
        d.polygon([(x, y0), (x + 26, y0), (x + 60, y1), (x + 34, y1)], fill=(40, 34, 30))


def field(d, y0, ball_yd, lt, st):
    """End zone on the left, yard lines, ball at the given yard line."""
    x0, x1 = 60, W - 60
    d.rounded_rectangle((x0, y0, x1, y0 + 280), 22, fill=TURF)
    d.rectangle((x0 + 20, y0, x0 + 230, y0 + 280), fill=OR)
    text(d, (x0 + 125, y0 + 140), "END ZONE", M(30, 900), WHITE, "mm")
    for i in range(0, 6):
        x = x0 + 230 + i * 150
        d.line((x, y0, x, y0 + 280), fill=WHITE, width=6 if i == 0 else 3)
        if i > 0: text(d, (x, y0 + 250), str(i * 2 if i < 5 else 10), M(24, 800), WHITE, "mm")
    if lt > st:
        bx = x0 + 230 + int(ball_yd * 75) + slide(lt, st, 400)
        d.ellipse((bx - 36, y0 + 118, bx + 36, y0 + 162), fill=(124, 62, 30), outline=WHITE, width=3)
        d.line((bx - 14, y0 + 140, bx + 14, y0 + 140), fill=WHITE, width=3)


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        title(d, 200, [[("MAHOMES", "ink")], [("HAS A", "ink")]], 130, a, dy)
        title(d, 512, [[("BURROW", ("box", OR))]], 150, a, dy)
        title(d, 712, [[("PROBLEM.", KC)]], 130, a, dy)
        m = cut("burrow_c", 1020)
        nice_sticker(img, m, W - m.width - 20 + slide(lt, 0.05, 500), H - m.height - 170, BLACK); d = ImageDraw.Draw(img)
        if lt > at("hook", "Burrow") - 0.2:
            pill(d, 70, 1000, "Joe Burrow · Bengals", 38, fg=WHITE, bgc=BLACK)

    elif sid == "score":
        title(d, 200, [[("FINAL ", "ink"), ("in Cincinnati", ("box", OR))]], 100, a, dy)
        y = 460 + slide(lt, 0.1, -200)
        card(d, (60, y, W - 60, y + 400), fill=BLACK, outline=BLACK)
        stripes(d, (60, y + 330, W - 60, y + 400), 9)
        text(d, (W // 2, y + 50), "WEEK 14 · FINAL", M(26, 800), (220, 200, 190), "mm")
        S = at("score", "30") - 0.2
        text(d, (230, y + 125), "BENGALS", M(40, 900), OR, "mm"); text(d, (W - 230, y + 125), "CHIEFS", M(40, 900), (255, 120, 140), "mm")
        if lt > S:
            punch(d, (230, y + 240), "30", 170, lt, S, WHITE)
            punch(d, (W - 230, y + 240), "20", 170, lt, S + 0.15, (170, 160, 155))
            text(d, (W // 2, y + 240), "–", A(120), (130, 120, 115), "mm")
        R = at("score", "9-4") - 0.4
        if lt > R:
            for i, (tm, col) in enumerate((("BENGALS", OR), ("CHIEFS", KC))):
                x = 60 + i * 500 + slide(lt, R + i * 0.15, (-1 if i == 0 else 1) * 500)
                card(d, (x, 960, x + 460, 1170), fill=WHITE, outline=col)
                text(d, (x + 30, 1005), tm, M(28, 800), GREY, "lm")
                text(d, (x + 30, 1095), "9-4", A(90), col, "lm")
            if lt > R + 0.5:
                pill(d, W // 2, 1230, "Same record. Different vibes.", 36, fg=WHITE, bgc=INK, anchor="m")

    elif sid == "pick":
        title(d, 200, [[("3RD & GOAL", ("box", KC))]], 120, a, dy)
        T = at("pick", "down") - 0.2
        if lt > T:
            card(d, (60, 420, 500, 610), fill=WHITE, outline=KC)
            text(d, (90, 462), "CHIEFS TRAIL", M(26, 800), GREY, "lm")
            text(d, (90, 545), "23-20", A(80), KC, "lm")
            card(d, (580, 420, W - 60, 610), fill=WHITE, outline=INK)
            text(d, (610, 462), "TIME LEFT", M(26, 800), GREY, "lm")
            text(d, (610, 545), "~4:00", A(80), INK, "lm")
        field(d, 700, 4, lt, at("pick", "third") - 0.4)
        if lt > at("pick", "Mahomes") - 0.2:
            text(d, (W // 2, 1080), "THROWN INTO THE END ZONE...", A(64), INK, "mm")
        P = at("pick", "picked") - 0.15
        stamp(img, "INTERCEPTED", W // 2, 1220, lt, P, OR, 80, -6, fill=WHITE); d = ImageDraw.Draw(img)
        if lt > at("pick", "former") - 0.2:
            pill(d, W // 2, 1340, "Bryan Cook · ex-Chief, now a Bengal", 34, fg=WHITE, bgc=BLACK, anchor="m")

    elif sid == "dagger":
        title(d, 200, [[("THEN...", "ink")]], 120, a, dy)
        m = cut("mahomes_c", 860)
        nice_sticker(img, m, -40 - slide(lt, 0.05, 500), H - m.height - 160, KC); d = ImageDraw.Draw(img)
        if lt > at("dagger", "fumble") - 0.3:
            text(d, (W - 80, 420), "FUMBLE", A(120), KC, "rm")
            text(d, (W - 80, 560), "IN THE END ZONE", A(62), INK, "rm")
        if lt > at("dagger", "Lawrence") - 0.2:
            pill(d, W - 520, 650, "Dexter Lawrence recovers", 32, fg=WHITE, bgc=OR)
        stamp(img, "TOUCHDOWN", W - 330, 860, lt, at("dagger", "Touchdown") - 0.15, OR, 76, 6, fill=WHITE); d = ImageDraw.Draw(img)
        F = at("dagger", "30") - 0.3
        if lt > F:
            x = 580 + slide(lt, F, 500)
            card(d, (x, 1000, x + 440, 1240), fill=BLACK, outline=BLACK)
            text(d, (x + 30, 1045), "BENGALS LEAD", M(26, 800), (220, 200, 190), "lm")
            text(d, (x + 30, 1150), "30-20", A(100), OR, "lm")

    elif sid == "lines":
        title(d, 200, [[("The ", "ink"), ("QB duel", ("box", INK))]], 110, a, dy)
        cols = [("MAHOMES", KC, "mahomes_b", [("YARDS", "243"), ("PASS TD", "2"), ("INT", "2")], 0.0),
                ("BURROW", OR, "burrow_a", [("YARDS", "217"), ("COMP", "20/31"), ("RUSH TD", "1")], at("lines", "Burrow") - 0.3)]
        for i, (nm, col, slot, rows, st) in enumerate(cols):
            if lt < st: continue
            cx = 280 + i * 520
            ap = back((lt - st - 0.05) / 0.35)
            polaroid(img, v, slot, cx, 560, 300, 300, -4 if i == 0 else 4, prog, ap); d = ImageDraw.Draw(img)
            text(d, (cx, 790), nm, A(64), col, "mm")
            for j, (lab, val) in enumerate(rows):
                y = 850 + j * 150
                card(d, (cx - 220, y, cx + 220, y + 125), fill=WHITE, outline=col, width=4)
                text(d, (cx - 190, y + 62), lab, M(26, 800), GREY, "lm")
                hot = (i == 0 and lab == "INT")
                text(d, (cx + 190, y + 62), val, A(72), KC if hot else INK, "rm")
        if lt > at("lines", "interceptions") - 0.1:
            stamp(img, "+ A FUMBLE", 280, 1365, lt, at("lines", "interceptions") + 0.3, KC, 44, -5, fill=WHITE)

    elif sid == "h2h":
        title(d, 200, [[("BURROW vs MAHOMES", "ink")]], 92, a, dy)
        games = [("2021", "REG", "W"), ("2021", "AFC CG", "W"), ("2022", "REG", "W"),
                 ("2022", "AFC CG", "L"), ("2024", "REG", "L"), ("NOW", "WK 14", "W")]
        for i, (yr, kind, res) in enumerate(games):
            st = 0.2 + i * 0.22
            if lt < st: continue
            col, row = i % 3, i // 3
            x = 70 + col * 320; y = 360 + row * 300 + slide(lt, st, -120)
            win = res == "W"
            fill = OR if win else WHITE
            card(d, (x, y, x + 290, y + 260), fill=fill, outline=OR if win else KC, width=5)
            text(d, (x + 145, y + 55), yr, M(30, 900), WHITE if win else GREY, "mm")
            text(d, (x + 145, y + 95), kind, M(24, 800), WHITE if win else GREY, "mm")
            text(d, (x + 145, y + 180), res, A(110), WHITE if win else KC, "mm")
        if lt > at("h2h", "five") - 0.2 and lt < at("h2h", "4-2") - 0.3:
            pill(d, W // 2, 1000, "First 5: all decided by 3 or less", 36, fg=WHITE, bgc=INK, anchor="m")
        R = at("h2h", "4-2") - 0.25
        if lt > R:
            punch(d, (W // 2, 1090), "BURROW 4-2", 120, lt, R, OR)
            text(d, (W // 2, 1180), "playoffs included", M(30, 800), GREY, "mm")
        if lt > at("h2h", "Allen") - 0.3:
            pill(d, W // 2, 1240, "Most wins vs Mahomes: Josh Allen (6)", 32, fg=WHITE, bgc=BLACK, anchor="m")

    elif sid == "take":
        m = cut("burrow_a", 760)
        y = 200 + dy
        card(d, (60, y, W - 60, y + 640), fill=BLACK, outline=BLACK)
        stripes(d, (60, y + 570, W - 60, y + 640), 9)
        text(d, (110, y + 80), "THE TAKE:", A(96), GOLD, "lm")
        f = A(66)
        lines = [("BURROW ISN'T SCARED", WHITE, at("take", "Burrow")), ("OF MAHOMES.", WHITE, at("take", "Mahomes")),
                 ("JANUARY REMATCH?", WHITE, at("take", "If")), ("I'M TAKING CINCY.", OR, at("take", "taking"))]
        for i, (ln, col, st) in enumerate(lines):
            if lt > st - 0.25:
                text(d, (110, y + 200 + i * 92), ln, f, col, "lm")
        nice_sticker(img, m, W - m.width + 40 + slide(lt, 0.1, 500), H - m.height - 170, OR); d = ImageDraw.Draw(img)
        if lt > at("take", "Cincinnati") - 0.4:
            pill(d, 70, 1080, "Burrow 4-2 vs Mahomes", 40, fg=WHITE, bgc=OR)

    elif sid == "outro":
        title(d, 200, [[("Playoff rematch:", "ink")], [("who wins?", ("box", OR))]], 110, a, dy)
        polaroid(img, v, "burrow_c", 300, 820, 400, 460, -5, prog, back((lt - 0.1) / 0.35))
        polaroid(img, v, "mahomes_b", W - 300, 820, 400, 460, 5, prog, back((lt - 0.3) / 0.35)); d = ImageDraw.Draw(img)
        if lt > 0.6:
            pill(d, 300, 1130, "BENGALS", 46, fg=WHITE, bgc=OR, anchor="m")
            pill(d, W - 300, 1130, "CHIEFS", 46, fg=WHITE, bgc=KC, anchor="m")
        if lt > at("outro", "Comment") - 0.2:
            text(d, (W // 2, 1290), "Comment below · Follow @sportssauce", M(32, 800), GREY, "mm")

    draw_credits(ImageDraw.Draw(img), sid)
