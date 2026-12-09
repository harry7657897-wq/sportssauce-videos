"""Vandersloot is 201 assists from Sue Bird's WNBA career record — milestone countdown.
Look: deep royal-blue gradient + Sky yellow, Anton counters, ring gauge (no player photos: none in bank)."""
import os, math, json as _json
import ss2
HERE = os.path.dirname(os.path.abspath(__file__))
ROY1 = (22, 52, 122); ROY2 = (5, 13, 38); YEL = (255, 205, 0); WHITE = (248, 248, 245)
GREY = (160, 178, 214); CARD = (30, 62, 132); SKYB = (110, 185, 245); INK = (10, 14, 26)
ss2.set_theme(bg1=ROY1, bg2=ROY2, card=CARD, acc=YEL, neg=SKYB, white=WHITE, grey=GREY, ink=INK,
              bar=YEL, handle=YEL, src=(130, 150, 195), credit_size=17, jersey_alpha=12,
              music="lofi", music_level=0.13, sfx_level=0.22)
from ss2 import *

NAME = "slootbird"
DATE = ""
JERSEY = "3,234"
SPEED = 1.2
SOURCE = "Sources: Basketball-Reference · StatsCrew · WNBA.com · ESPN"
GAP = {"hook": 0.3, "count": 0.3, "club": 0.3, "comeback": 0.3, "pace": 0.3, "take": 0.3}

SCENES = [
    ("hook",
     "Two hundred one assists. That's all that separates Courtney Vandersloot from Sue Bird's WNBA record.",
     "201 assists. That's all that separates Courtney Vandersloot from Sue Bird's WNBA record."),
    ("count",
     "Bird retired with three thousand, two hundred thirty-four. Vandersloot is second, at three thousand and thirty-three.",
     "Bird retired with 3,234. Vandersloot is second, at 3,033."),
    ("club",
     "They're the only two ever with three thousand. The top active player, Alyssa Thomas, is over eight hundred behind.",
     "They're the only two ever with 3,000. The top active player, Alyssa Thomas, is over 800 behind."),
    ("comeback",
     "Vandersloot hit three thousand this August, at thirty-seven, a year after tearing her A C L. This season: twenty-seven games, one hundred forty-seven assists.",
     "Vandersloot hit 3,000 this August, at 37, a year after tearing her ACL. This season: 27 games, 147 assists."),
    ("pace",
     "At that pace, she catches Bird in about thirty-seven games. And in twenty twenty-seven, the season grows to fifty.",
     "At that pace, she catches Bird in about 37 games. And in 2027, the season grows to 50."),
    ("take",
     "The take: the record falls next summer. Her deal reportedly runs through twenty twenty-seven, and thirty-seven of fifty is very doable.",
     "The take: the record falls next summer. Her deal reportedly runs through 2027, and 37 of 50 is very doable."),
    ("outro",
     "Does she pass Bird in twenty twenty-seven? Yes or no? Comment, and follow Sports Sauce.",
     "Does she pass Bird in 2027? Yes or no? Comment, and follow Sports Sauce."),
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


CUES = [("hook", "boom", 0.1), ("hook", "riser", max(0.0, at("hook", "record") - 1.2)), ("hook", "boom", at("hook", "record")),
        ("count", "tick", at("count", "Bird")), ("count", "boom", at("count", "Vandersloot")),
        ("club", "tick", at("club", "only")), ("club", "whoosh", at("club", "Alyssa") - 0.2), ("club", "boom", at("club", "800")),
        ("comeback", "tick", at("comeback", "August")), ("comeback", "boom", at("comeback", "ACL")),
        ("comeback", "tick", at("comeback", "27")), ("comeback", "tick", at("comeback", "147")),
        ("pace", "boom", at("pace", "37")), ("pace", "whoosh", at("pace", "2027") - 0.2),
        ("pace", "boom", at("pace", "50")),
        ("take", "boom", 0.2), ("take", "crowd", at("take", "summer") - 0.2),
        ("outro", "tick", at("outro", "Yes"))]


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def mix(c, a):
    return tuple(int(v * a + ROY1[i] * (1 - a)) for i, v in enumerate(c))


def big_title(d, y, lines, size, a, dy, x=80):
    f = A(size)
    for line in lines:
        xx = x
        for s, c in line:
            text(d, (xx, y + dy), s, f, mix(c, a)); xx += tw(d, s, f)
        y += int(size * 1.05)
    return y


def dcard(d, box, fill=CARD, outline=None, r=26):
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=5 if outline else 0)


def count(lt, st, dur, a0, a1):
    if lt < st: return a0
    return int(round(a0 + (a1 - a0) * ease((lt - st) / dur)))


def ring(img, cx, cy, r, frac, width=46, col=YEL, label=None, sub=None):
    """Progress ring (supersampled for smooth edges)."""
    S = 3; size = (2 * r + width + 20) * S
    lay = Image.new("RGBA", (size, size), (0, 0, 0, 0)); g = ImageDraw.Draw(lay)
    o = (size - 2 * r * S) // 2
    box = (o, o, o + 2 * r * S, o + 2 * r * S)
    g.arc(box, 0, 360, fill=(255, 255, 255, 40), width=width * S)
    if frac > 0:
        g.arc(box, -90, -90 + 360 * frac, fill=col + (255,), width=width * S)
    lay = lay.resize((size // S, size // S), Image.LANCZOS)
    img.paste(lay, (cx - lay.width // 2, cy - lay.height // 2), lay)


def fmt(n): return f"{n:,}"


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        fr = 0.938 * ease(lt / 1.4)
        ring(img, W // 2, 700, 330, fr)
        d = ImageDraw.Draw(img)
        sc = back(min(1.0, lt / 0.35)); s = max(40, int(300 * (1.4 - 0.4 * sc)))
        text(d, (W // 2, 680), "201", A(min(s, 300)), YEL, "mm")
        text(d, (W // 2, 840), "ASSISTS TO GO", M(36, 900), WHITE, "mm")
        if lt > at("hook", "Vandersloot") - 0.2:
            x0 = 60 - slide(lt, at("hook", "Vandersloot") - 0.2, 600)
            text(d, (x0 + 20, 1150), "COURTNEY VANDERSLOOT", A(78), WHITE, "lm")
        if lt > at("hook", "Bird's") - 0.2:
            x0 = 60 + slide(lt, at("hook", "Bird's") - 0.2, 600)
            text(d, (x0 + 20, 1250), "VS. SUE BIRD'S RECORD", A(78), YEL, "lm")

    elif sid == "count":
        big_title(d, 200, [[("THE ", WHITE), ("GAP.", YEL)]], 120, a, dy)
        st = at("count", "Bird") - 0.2
        if lt > st:
            x0 = 60 - slide(lt, st, 700)
            dcard(d, (x0, 400, W - 60, 640), outline=SKYB)
            text(d, (x0 + 40, 455), "SUE BIRD · RETIRED 2022", M(30, 900), SKYB, "lm")
            text(d, (W - 100, 560), fmt(count(lt, st, 0.9, 2500, 3234)), A(140), WHITE, "rm")
            text(d, (x0 + 40, 580), "No. 1", M(40, 900), GREY, "lm")
        st = at("count", "Vandersloot") - 0.2
        if lt > st:
            x0 = 60 + slide(lt, st, 700)
            dcard(d, (x0, 680, W - 60 + (x0 - 60), 920), fill=YEL)
            text(d, (x0 + 40, 735), "COURTNEY VANDERSLOOT · ACTIVE", M(30, 900), INK, "lm")
            text(d, (W - 100 + (x0 - 60), 840), fmt(count(lt, st, 0.9, 2500, 3033)), A(140), INK, "rm")
            text(d, (x0 + 40, 860), "No. 2", M(40, 900), INK, "lm")
        st = at("count", "3,033") - 0.6
        if lt > st:
            # progress bar 0..3234
            x0, x1, y = 80, W - 80, 1040
            k = ease((lt - st) / 0.8)
            d.rounded_rectangle((x0, y, x1, y + 70), 35, fill=CARD)
            d.rounded_rectangle((x0, y, x0 + int((x1 - x0) * 3033 / 3234 * k), y + 70), 35, fill=YEL)
            text(d, (x1 - 10, y + 120), "3,234", M(30, 900), SKYB, "rm")
            text(d, (x0, y + 120), "0", M(30, 900), GREY, "lm")
            if k > 0.95:
                d.line((x1 - 4, y - 20, x1 - 4, y + 90), fill=SKYB, width=5)
                pill(d, W // 2, 1230, "201 to tie · 202 to break", 38, fg=INK, bgc=YEL, anchor="m")

    elif sid == "club":
        big_title(d, 200, [[("THE ", WHITE), ("3,000 CLUB.", YEL)]], 120, a, dy)
        rows = [("1", "SUE BIRD", 3234, SKYB, at("club", "only") - 0.3),
                ("2", "COURTNEY VANDERSLOOT", 3033, YEL, at("club", "only") - 0.05),
                ("", "ALYSSA THOMAS (top active)", 2150, WHITE, at("club", "Alyssa") - 0.3)]
        for i, (rk, nm, val, col, st) in enumerate(rows):
            if lt < st: continue
            y = 420 + i * 240 + (90 if i == 2 else 0); x0 = 60 + slide(lt, st, 500)
            k = ease((lt - st) / 0.8)
            dcard(d, (x0, y, W - 60, y + 200), fill=CARD if i != 1 else (80, 70, 20), outline=col if i < 2 else None)
            text(d, (x0 + 40, y + 55), (f"{rk}. " if rk else "") + nm, M(32, 900), col, "lm")
            bw = int((W - 400) * val / 3234 * k)
            d.rounded_rectangle((x0 + 40, y + 110, x0 + 40 + max(bw, 20), y + 165), 16, fill=col)
            text(d, (W - 90, y + 138), fmt(int(val * k)) if i < 2 else "800+ back", A(60) if i < 2 else M(34, 900), col, "rm")
        if lt > at("club", "Alyssa") - 0.5:
            d.line((80, 915, W - 80, 915), fill=GREY, width=3)
            text(d, (W // 2, 890), "— 3,000 LINE —", M(24, 800), GREY, "mm")
        if lt > at("club", "800") - 0.2:
            punch(d, (W // 2, 1270), "800+ BEHIND VANDERSLOOT", 70, lt, at("club", "800") - 0.2, YEL)

    elif sid == "comeback":
        big_title(d, 200, [[("THE ", WHITE), ("COMEBACK.", YEL)]], 120, a, dy)
        items = [("JUNE 2025", "Torn ACL — season over", SKYB, at("comeback", "ACL") - 0.6),
                 ("AUG 2026", "3,000 assists, age 37", YEL, at("comeback", "August") - 0.3)]
        # timeline (ACL first chronologically, but appear in spoken order)
        for i, (lab, desc, col, st) in enumerate(items):
            if lt < st: continue
            y = 420 + i * 200; x0 = 140 + slide(lt, st, 600)
            d.ellipse((90 - 22, y + 58, 90 + 22, y + 102), fill=col)
            text(d, (x0, y + 50), lab, M(32, 900), col, "lm")
            text(d, (x0, y + 110), desc, A(64), WHITE, "lm")
        if lt > min(items[0][3], items[1][3]):
            d.line((90, 480, 90, 680), fill=GREY, width=4)
        st = at("comeback", "season:") - 0.2
        if lt > st:
            x0 = 60 - slide(lt, st, 600)
            dcard(d, (x0, 860, x0 + 460, 1180))
            text(d, (x0 + 230, 920), "2026 GAMES", M(28, 900), GREY, "mm")
            text(d, (x0 + 230, 1060), str(count(lt, st, 0.6, 0, 27)), A(150), WHITE, "mm")
        st = at("comeback", "season:") + 0.1
        if lt > st:
            x0 = W - 520 + slide(lt, st, 600)
            dcard(d, (x0, 860, x0 + 460, 1180), fill=YEL)
            text(d, (x0 + 230, 920), "2026 ASSISTS", M(28, 900), INK, "mm")
            text(d, (x0 + 230, 1060), str(count(lt, st, 0.6, 0, 147)), A(150), INK, "mm")

    elif sid == "pace":
        big_title(d, 200, [[("THE ", WHITE), ("MATH.", YEL)]], 120, a, dy)
        st = 0.2
        if lt > st:
            x0 = 60 - slide(lt, st, 600)
            dcard(d, (x0, 400, W - 60, 620))
            text(d, (x0 + 40, 450), "2026 PACE", M(28, 900), GREY, "lm")
            text(d, (x0 + 40, 555), "5.4", A(120), YEL, "lm")
            text(d, (x0 + 260, 555), "assists per game", M(40, 800), WHITE, "lm")
        st = at("pace", "37") - 0.3
        if lt > st:
            x0 = 60 - slide(lt, st, 600)
            dcard(d, (x0, 660, W - 60, 880), fill=YEL)
            text(d, (x0 + 40, 710), "GAMES TO CATCH BIRD", M(28, 900), INK, "lm")
            text(d, (x0 + 40, 815), f"~{count(lt, st, 0.7, 0, 37)}", A(120), INK, "lm")
            text(d, (x0 + 300, 815), "201 ÷ 5.4", M(40, 800), INK, "lm")
        st = at("pace", "2027") - 0.3
        if lt > st:
            # 50-game grid, 37 highlighted
            x0, y0 = 95, 960; cols = 10; cw = 89; ch = 52
            text(d, (W // 2, y0 - 25), "2027 SEASON: 50 GAMES (up from 44)", M(30, 900), SKYB, "mm")
            for j in range(50):
                if lt < st + 0.3 + j * 0.02: continue
                cx = x0 + (j % cols) * cw; cy = y0 + 10 + (j // cols) * (ch + 12)
                on = j < 37 and lt > st + 1.3 + j * 0.015
                d.rounded_rectangle((cx, cy, cx + cw - 12, cy + ch), 10, fill=YEL if on else CARD)

    elif sid == "take":
        big_title(d, 200, [[("THE ", WHITE), ("TAKE:", YEL)]], 130, a, dy)
        if lt > 0.3:
            text(d, (80, 450), "The record falls", M(58, 900), WHITE, "lm")
            text(d, (80, 528), "next summer.", M(58, 900), YEL, "lm")
        st = at("take", "deal") - 0.3
        if lt > st:
            x0 = 60 - slide(lt, st, 600)
            dcard(d, (x0, 640, W - 60, 860), outline=SKYB)
            text(d, (x0 + 40, 695), "CONTRACT (REPORTED)", M(28, 900), SKYB, "lm")
            text(d, (x0 + 40, 790), "2-YEAR DEAL · THROUGH 2027", A(66), WHITE, "lm")
        st = at("take", "37") - 0.4
        if lt > st:
            fr = 37 / 50 * ease((lt - st) / 1.0)
            ring(img, W // 2, 1110, 170, fr, width=34)
            d = ImageDraw.Draw(img)
            text(d, (W // 2, 1095), "37/50", A(90), YEL, "mm")
            text(d, (W // 2, 1170), "games needed", M(24, 800), GREY, "mm")

    elif sid == "outro":
        big_title(d, 200, [[("PASSES BIRD", WHITE)], [("IN 2027?", YEL)]], 130, a, dy)
        opts = [("YES", YEL, INK), ("NO", CARD, WHITE)]
        for i, (s, bg, fg) in enumerate(opts):
            st = 0.4 + i * 0.25
            if lt < st: continue
            x0 = 80 + i * 480; y = 600 + slide(lt, st, 300)
            dcard(d, (x0, y, x0 + 440, y + 300), fill=bg, outline=YEL if i else None)
            text(d, (x0 + 220, y + 150), s, A(140), fg, "mm")
        if lt > at("outro", "Comment") - 0.3:
            pill(d, W // 2, 1000, "Your call — and why?", 36, fg=INK, bgc=YEL, anchor="m")
        if lt > 0.8:
            text(d, (W // 2, 1180), "3,033  →  3,234", A(90), SKYB, "mm")
