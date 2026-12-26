"""Spurs 93, Knicks 91 (Christmas Day 2026 at MSG, NBA Finals rematch) — Wembanyama 41/13, Finals revenge. News reaction.
Look: pale silver 'arena ceiling' bg with faint concentric rings top-right, Spurs black/silver ink + Knicks orange/royal blue
as the opponent, Poppins ExtraBold heads + Anton numbers, 'REVENGE' ledger (June 1-4 -> Dec 25 W), 16 -> 0 lead meter,
4-POINT PLAY tile sequence, stat-sheet strip, 2024-vs-2026 Christmas split cards, black THE TAKE card w/ orange tab. AI voice."""
import os, json as _json, math
import ss2
import ep_fake3 as fk
from PIL import ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
BG = (238, 239, 241); INK = (14, 14, 16); SILVER = (150, 156, 162); ORANGE = (245, 132, 38); BLUE = (0, 107, 182)
WHITE = (255, 255, 255); GREY = (100, 104, 112); LIGHT = (222, 224, 228); TEAL = (0, 150, 150); RED = (206, 50, 60)
ss2.set_theme(style="light", bg1=BG, bg2=BG, dots=(226, 228, 232), card=WHITE, acc=INK,
              neg=RED, white=WHITE, grey=GREY, ink=INK, logo=INK, bar=ORANGE, handle=INK,
              src=(112, 116, 124), credit_size=17, font_head=f"{HERE}/fonts/Poppins-ExtraBold.ttf",
              font_body=f"{HERE}/fonts/Montserrat.ttf", jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.22)
from ss2 import *
from cutouts import load_cut, nice_sticker as _ns

NAME = "wembyxmas"
DATE = ""
JERSEY = ""
SPEED = 1.24
SOURCE = "Sources: AP · NBA.com · Fox Sports · Yahoo Sports · SI · CBS Sports"
fk.FOCUS.update({"w_cup": (0.5, 0.25), "brunson_a": (0.45, 0.25)})
polaroid, stamp, count = fk.polaroid, fk.stamp, fk.count
_af = {}
def N(size):
    if size not in _af: _af[size] = ImageFont.truetype(f"{HERE}/fonts/Anton.ttf", size)
    return _af[size]


def nice_sticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return _ns(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); _ns(c, layer, x, y, shadow); img.paste(c, (0, 0), c)


SCENES = [
    ("hook",
     "The Knicks beat Wemby in the NBA Finals. On Christmas, he walked into their building and got revenge.",
     "The Knicks beat Wemby in the NBA Finals. On Christmas, he walked into their building… and got revenge."),
    ("june",
     "In June, New York won that series four to one, including a twenty-nine point comeback in Game Four.",
     "In June, New York won that series 4-1, including a 29-point comeback in Game 4."),
    ("lead",
     "Friday, the Spurs led by sixteen. The Knicks clawed back to tie it at seventy-nine.",
     "Friday, the Spurs led by 16. The Knicks clawed back to tie it at 79."),
    ("dagger",
     "Then Wemby hit a three, drew Karl-Anthony Towns' sixth foul, and made the free throw. Four-point play, up five with sixty-three seconds left.",
     "Then Wemby hit a three, drew Karl-Anthony Towns' sixth foul, and made the free throw. Four-point play, up 5 with 63 seconds left."),
    ("line",
     "Forty-one points, thirteen rebounds, nineteen of twenty-two at the line, and eighteen in the fourth.",
     "41 points, 13 rebounds, 19 of 22 at the line, and 18 in the fourth."),
    ("final",
     "Spurs ninety-three, Knicks ninety-one. Brunson's thirty-two wasn't enough. The champs have lost four straight.",
     "Spurs 93, Knicks 91. Brunson's 32 wasn't enough. The champs have lost four straight."),
    ("history",
     "Two Christmases ago in the same building, Wemby dropped forty-two and eighteen, and lost. Not this time.",
     "Two Christmases ago in the same building, Wemby dropped 42 and 18… and lost. Not this time."),
    ("take",
     "The take: the Spurs are the team to beat. They made eleven of forty threes and still won at the Garden. And they're twenty-seven and six, best in the NBA.",
     "The take: the Spurs are the team to beat. They made 11 of 40 threes and still won at the Garden. And they're 27-6, best in the NBA."),
    ("outro",
     "Spurs' year? Comment below, and follow Sports Sauce.",
     "Spurs' year? Comment below, and follow Sports Sauce."),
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


CUES = [("hook", "tick", at("hook", "Finals.")), ("hook", "whoosh", at("hook", "Victor")), ("hook", "boom", at("hook", "revenge")),
        ("june", "whoosh", 0.0), ("june", "tick", at("june", "4")), ("june", "boom", at("june", "29")),
        ("lead", "whoosh", 0.0), ("lead", "boom", at("lead", "16.")), ("lead", "riser", at("lead", "clawed")), ("lead", "boom", at("lead", "79")),
        ("dagger", "whoosh", 0.0), ("dagger", "tick", at("dagger", "three,")), ("dagger", "tick", at("dagger", "sixth")),
        ("dagger", "tick", at("dagger", "free")), ("dagger", "boom", at("dagger", "Four-point")), ("dagger", "boom", at("dagger", "up")),
        ("line", "whoosh", 0.0), ("line", "boom", at("line", "41")), ("line", "tick", at("line", "13")), ("line", "tick", at("line", "19")),
        ("line", "tick", at("line", "18")),
        ("final", "whoosh", 0.0), ("final", "boom", at("final", "Spurs")), ("final", "tick", at("final", "32")), ("final", "tick", at("final", "four")),
        ("history", "whoosh", 0.0), ("history", "tick", at("history", "42")), ("history", "boom", at("history", "Not")),
        ("take", "boom", 0.15), ("take", "tick", at("take", "11")), ("take", "boom", at("take", "27-6")),
        ("outro", "tick", at("outro", "Comment"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["w_cup"], "june": ["brunson_a"], "lead": [], "dagger": [], "line": ["w_cup"],
                "final": ["brunson_a"], "history": [], "take": ["w_cup"], "outro": ["w_cup"]}


def draw_credits(d, sid):
    names = []
    for s in SCENE_PHOTOS.get(sid, []):
        c = PHOTO_CREDITS.get(s)
        if c and c not in names: names.append(c)
    if not names: return
    text(d, (W // 2, H - 100), "Photos: " + " · ".join(names) + ", via Wikimedia Commons", M(17, 600), ss2.TH["src"], "mm")


def cut(slot, height, n=""):
    return load_cut(f"{HERE}/photos_{NAME}/_{slot}_cut{n}.png", height)


def rings(d):
    cx, cy = W + 60, 120
    for r in range(180, 1100, 120):
        d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=LIGHT, width=4)


def title(d, y, lines, size, a=1.0, dy=0, x0=80):
    f = A(size)
    for line in lines:
        x = x0
        for s, kind in line:
            w = tw(d, s, f)
            if isinstance(kind, tuple) and kind[0] == "box":
                d.rounded_rectangle((x - 14, y + dy + int(size * 0.14), x + w + 14, y + dy + int(size * 1.22)), 18, fill=kind[1])
                text(d, (x, y + dy), s, f, kind[2] if len(kind) > 2 else WHITE); x += w + 34
            else:
                text(d, (x, y + dy), s, f, INK if kind == "ink" else kind); x += w
        y += int(size * 1.22)
    return y


def card(d, box, r=26, fill=WHITE, outline=INK, width=5):
    d.rounded_rectangle((box[0] + 8, box[1] + 10, box[2] + 8, box[3] + 10), r, fill=LIGHT)
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)
    rings(d)

    if sid == "hook":
        title(d, 200, [[("FINALS", "ink")], [("REVENGE.", ("box", INK))]], 120, a, dy)
        m = cut("w_cup", 980, "2")
        nice_sticker(img, m, W - m.width + 170 + slide(lt, 0.05, 600), 1450 - m.height, ORANGE); d = ImageDraw.Draw(img)
        S = at("hook", "Finals.") - 0.3
        if lt > S:
            xx = 70 - slide(lt, S, 500)
            card(d, (xx, 640, xx + 400, 900), fill=WHITE, outline=BLUE)
            text(d, (xx + 200, 690), "JUNE 2026", M(30, 900), GREY, "mm")
            text(d, (xx + 200, 810), "KNICKS 4-1", N(88), BLUE, "mm")
        T = at("hook", "revenge") - 0.3
        if lt > T:
            xx = 70 - slide(lt, T, 500)
            card(d, (xx, 960, xx + 400, 1220), fill=INK, outline=INK)
            text(d, (xx + 200, 1010), "CHRISTMAS · MSG", M(30, 900), ORANGE, "mm")
            punch(d, (xx + 200, 1130), "SPURS WIN", 72, lt, T, WHITE)

    elif sid == "june":
        title(d, 200, [[("THE ", "ink"), ("JUNE", ("box", BLUE))], [("HEARTBREAK", "ink")]], 120, a, dy)
        polaroid(img, v, "brunson_a", 800, 1180, 340, 440, 6, prog, back((lt - 0.1) / 0.35)); d = ImageDraw.Draw(img)
        text(d, (800, 1460), "Jalen Brunson · Knicks", M(24, 800), GREY, "mm")
        S = at("june", "4") - 0.4
        if lt > S:
            text(d, (80, 560), "2026 NBA FINALS", M(32, 900), GREY, "lm")
            for i in range(5):
                st = S + i * 0.12
                if lt < st: continue
                x = 80 + i * 190; yy = 600 + slide(lt, st, 120)
                col = BLUE if i < 4 else INK
                d.rounded_rectangle((x, yy, x + 170, yy + 170), 20, fill=col)
                text(d, (x + 85, yy + 85), "NYK" if i < 4 else "SAS", N(60), WHITE if i < 4 else SILVER, "mm")
            text(d, (80, 820), "KNICKS WIN 4 GAMES TO 1", M(30, 900), BLUE, "lm")
        T = at("june", "29") - 0.4
        if lt > T:
            xx = 70 - slide(lt, T, 500)
            card(d, (xx, 920, xx + 500, 1260), fill=WHITE, outline=ORANGE, width=7)
            text(d, (xx + 250, 970), "GAME 4 COMEBACK", M(30, 900), GREY, "mm")
            punch(d, (xx + 250, 1110), "-29", 170, lt, T, ORANGE)
            text(d, (xx + 250, 1225), "POINTS DOWN", M(28, 900), INK, "mm")

    elif sid == "lead":
        title(d, 200, [[("16-POINT LEAD...", "ink")], [("GONE.", ("box", ORANGE))]], 110, a, dy)
        S = at("lead", "16.") - 0.4; T = at("lead", "clawed") - 0.1; U = at("lead", "79") - 0.4
        y = 620
        card(d, (60, y, W - 60, y + 360), fill=WHITE, outline=INK, width=6)
        text(d, (W // 2, y + 55), "SPURS LEAD", M(32, 900), GREY, "mm")
        if lt > S:
            val = 16
            if lt > T: val = max(0, 16 - int(16 * ease((lt - T) / max(0.2, U - T))))
            bw = int(820 * val / 16 * ease(min(1, (lt - S) / 0.4)))
            d.rounded_rectangle((130, y + 110, 950, y + 190), 30, fill=LIGHT)
            if bw > 10: d.rounded_rectangle((130, y + 110, 130 + bw, y + 190), 30, fill=INK)
            text(d, (W // 2, y + 280), f"+{val}" if val else "TIED", N(120), INK if val else ORANGE, "mm")
        if lt > U:
            yy = 1060 + slide(lt, U, 300)
            card(d, (60, yy, W - 60, yy + 330), fill=INK, outline=INK)
            text(d, (300, yy + 70), "SPURS", M(36, 900), SILVER, "mm"); text(d, (W - 300, yy + 70), "KNICKS", M(36, 900), ORANGE, "mm")
            punch(d, (300, yy + 200), "79", 170, lt, U, WHITE)
            text(d, (W // 2, yy + 200), "–", N(120), SILVER, "mm")
            punch(d, (W - 300, yy + 200), "79", 170, lt, U + 0.1, ORANGE)

    elif sid == "dagger":
        title(d, 200, [[("THE ", "ink"), ("4-POINT", ("box", INK))], [("PLAY.", "ink")]], 120, a, dy)
        steps = [("3", "HITS A THREE", at("dagger", "three,") - 0.3, INK),
                 ("6", "TOWNS' 6TH FOUL", at("dagger", "sixth") - 0.3, ORANGE),
                 ("+1", "MAKES THE FREE THROW", at("dagger", "free") - 0.3, INK)]
        for i, (big, lab, st, col) in enumerate(steps):
            if lt < st: continue
            yy = 580 + i * 190; xx = 70 - slide(lt, st, 500)
            card(d, (xx, yy, xx + 700, yy + 160), fill=WHITE, outline=col)
            d.rounded_rectangle((xx, yy, xx + 160, yy + 160), 26, fill=col)
            text(d, (xx + 80, yy + 80), big, N(90), WHITE, "mm")
            text(d, (xx + 190, yy + 80), lab, M(32, 900), INK, "lm")
        S = at("dagger", "Four-point") - 0.3
        if lt > S:
            stamp(img, "+4", 945, 850, lt, S, ORANGE, 110, -8, fill=WHITE)
        T = at("dagger", "up") - 0.4
        if lt > T:
            yy = 1180 + slide(lt, T, 300)
            card(d, (60, yy, W - 60, yy + 300), fill=INK, outline=INK)
            punch(d, (380, yy + 150), "85-80", 150, lt, T, WHITE)
            d.rounded_rectangle((690, yy + 80, 970, yy + 220), 24, fill=ORANGE)
            text(d, (830, yy + 150), "1:03", N(100), INK, "mm")

    elif sid == "line":
        title(d, 200, [[("WEMBY'S", "ink")], [("STAT SHEET", ("box", INK))]], 120, a, dy)
        m = cut("w_cup", 900, "2")
        nice_sticker(img, m, W - m.width + 200 + slide(lt, 0.05, 500), 1450 - m.height, ORANGE); d = ImageDraw.Draw(img)
        rows = [("POINTS", "41", at("line", "41") - 0.3, INK), ("REBOUNDS", "13", at("line", "13") - 0.3, INK),
                ("FREE THROWS", "19/22", at("line", "19") - 0.3, BLUE), ("4TH-QUARTER PTS", "18", at("line", "18") - 0.3, ORANGE)]
        for i, (lab, val, st, col) in enumerate(rows):
            if lt < st: continue
            yy = 560 + i * 215; xx = 70 - slide(lt, st, 500)
            card(d, (xx, yy, xx + 520, yy + 185), fill=WHITE, outline=col)
            text(d, (xx + 30, yy + 45), lab, M(28, 900), GREY, "lm")
            punch(d, (xx + 30, yy + 125), val, 110, lt, st, col, anchor="lm")

    elif sid == "final":
        title(d, 200, [[("FINAL", "ink")], [("AT THE GARDEN", ("box", ORANGE, INK))]], 110, a, dy)
        polaroid(img, v, "brunson_a", 790, 1100, 330, 430, -5, prog, back((lt - 0.1) / 0.35)); d = ImageDraw.Draw(img)
        S = at("final", "Spurs") - 0.4
        if lt > S:
            xx = 70 - slide(lt, S, 500)
            card(d, (xx, 560, xx + 520, 840), fill=INK, outline=INK)
            text(d, (xx + 130, 620), "SAS", M(36, 900), SILVER, "mm"); text(d, (xx + 390, 620), "NYK", M(36, 900), ORANGE, "mm")
            punch(d, (xx + 130, 750), "93", 140, lt, S, WHITE); punch(d, (xx + 390, 750), "91", 140, lt, S + 0.1, ORANGE)
        T = at("final", "32") - 0.3
        if lt > T:
            xx = 70 - slide(lt, T, 500)
            card(d, (xx, 900, xx + 520, 1110), fill=WHITE, outline=BLUE)
            text(d, (xx + 30, 950), "BRUNSON", M(30, 900), GREY, "lm")
            punch(d, (xx + 30, 1040), "32 PTS", 100, lt, T, BLUE, anchor="lm")
        U = at("final", "four") - 0.3
        if lt > U:
            xx = 70 - slide(lt, U, 500)
            card(d, (xx, 1170, xx + 520, 1380), fill=WHITE, outline=RED)
            text(d, (xx + 30, 1220), "KNICKS", M(30, 900), GREY, "lm")
            for i in range(4):
                d.rounded_rectangle((xx + 30 + i * 115, 1260, xx + 130 + i * 115, 1360), 16, fill=RED)
                text(d, (xx + 80 + i * 115, 1310), "L", N(60), WHITE, "mm")
        text(d, (790, 1360), "Jalen Brunson · Knicks", M(24, 800), GREY, "mm")

    elif sid == "history":
        title(d, 200, [[("CHRISTMAS", "ink")], [("AT MSG", ("box", INK))]], 120, a, dy)
        S = at("history", "42") - 0.4
        if lt > S:
            xx = 70 - slide(lt, S, 500)
            card(d, (xx, 600, xx + 450, 1120), fill=WHITE, outline=SILVER)
            text(d, (xx + 225, 660), "2024", N(70), GREY, "mm")
            text(d, (xx + 225, 800), "42 PTS", N(100), INK, "mm")
            text(d, (xx + 225, 920), "18 REB", N(80), INK, "mm")
            d.rounded_rectangle((xx + 90, 1000, xx + 360, 1080), 20, fill=RED)
            text(d, (xx + 225, 1040), "LOSS", M(36, 900), WHITE, "mm")
        T = at("history", "Not") - 0.3
        if lt > T:
            xx = W - 520 + slide(lt, T, 500)
            card(d, (xx, 600, xx + 450, 1120), fill=INK, outline=INK)
            text(d, (xx + 225, 660), "2026", N(70), ORANGE, "mm")
            text(d, (xx + 225, 800), "41 PTS", N(100), WHITE, "mm")
            text(d, (xx + 225, 920), "13 REB", N(80), WHITE, "mm")
            d.rounded_rectangle((xx + 90, 1000, xx + 360, 1080), 20, fill=TEAL)
            text(d, (xx + 225, 1040), "WIN", M(36, 900), WHITE, "mm")
            stamp(img, "NOT THIS TIME", W // 2, 1300, lt, T + 0.3, ORANGE, 72, -4, fill=WHITE)

    elif sid == "take":
        m = cut("w_cup", 760, "2")
        nice_sticker(img, m, W - m.width + 120, 1460 - m.height, ORANGE); d = ImageDraw.Draw(img)
        y = 190 + dy
        d.rounded_rectangle((60, y, W - 60, y + 560), 30, fill=INK)
        d.rounded_rectangle((60, y, 100, y + 560), 20, fill=ORANGE)
        text(d, (140, y + 90), "THE TAKE:", A(90), ORANGE, "lm")
        for i, ln in enumerate(["THE SPURS ARE", "THE TEAM", "TO BEAT."]):
            text(d, (140, y + 220 + i * 105), ln, A(80), WHITE, "lm")
        rows = [("11 OF 40 FROM THREE", at("take", "11") - 0.2, INK, WHITE), ("STILL WON AT MSG", at("take", "Garden.") - 0.2, BLUE, WHITE),
                ("27-6 · BEST IN THE NBA", at("take", "27-6") - 0.2, ORANGE, INK)]
        for i, (s, t0, bgc, fg) in enumerate(rows):
            if lt < t0: continue
            pill(d, 70 - slide(lt, t0, 300), 860 + i * 120, s, 36, fg=fg, bgc=bgc)

    elif sid == "outro":
        title(d, 200, [[("SPURS' YEAR", "ink")], [("THIS TIME?", ("box", INK))]], 120, a, dy)
        polaroid(img, v, "w_cup", W // 2, 860, 440, 540, -4, prog, back((lt - 0.1) / 0.35)); d = ImageDraw.Draw(img)
        if lt > 0.6:
            pill(d, 300, 1260, "TITLE TIME", 46, fg=WHITE, bgc=INK, anchor="m")
            pill(d, 780, 1260, "NOT YET", 46, fg=INK, bgc=ORANGE, anchor="m")
        if lt > at("outro", "Comment") - 0.2:
            text(d, (W // 2, 1390), "Comment below · Follow @sportssauce", M(32, 800), GREY, "mm")

    draw_credits(ImageDraw.Draw(img), sid)
