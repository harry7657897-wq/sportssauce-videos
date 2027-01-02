"""Wembanyama breaks George Gervin's Spurs record (19 straight 25-point games, Dec 31 2026 at CHA 115-93)
and the streak ends the next day (24 pts in 28 min, SAS 120-101 at WAS, Jan 1 2027). News reaction.
Look: pale warm sand paper with drifting faint TALLY-MARK groups, Spurs black + fiesta teal/pink/orange,
Barlow Condensed Bold heads on slanted tape tabs, Anton numbers, 19-tile streak wall, Iceman typography card,
PPG bars, 30-6 calendar page, 25-line meter ('1 SHORT'), blowout scoreboard + lead meter, black THE TAKE card
with teal tab, w_cup cut-out + polaroid. AI voice."""
import os, json as _json, math
import ss2
import ep_fake3 as fk
from PIL import ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
BG = (247, 242, 233); INK = (16, 16, 18); SILVER = (150, 154, 160); TEAL = (0, 146, 160); PINK = (222, 58, 120)
ORANGE = (240, 140, 40); WHITE = (255, 255, 255); GREY = (104, 100, 96); LIGHT = (228, 222, 210); GOLD = (214, 166, 48)
ss2.set_theme(style="light", bg1=BG, bg2=BG, dots=(236, 230, 220), card=WHITE, acc=INK,
              neg=PINK, white=WHITE, grey=GREY, ink=INK, logo=INK, bar=TEAL, handle=INK,
              src=(118, 112, 104), credit_size=17, font_head=f"{HERE}/fonts/BarlowCondensed-Bold.ttf",
              font_body=f"{HERE}/fonts/Montserrat.ttf", jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.22)
from ss2 import *
from cutouts import load_cut, nice_sticker as _ns

NAME = "wemby19"
DATE = ""
JERSEY = ""
SPEED = 1.22
SOURCE = "Sources: NBA.com · Yahoo Sports · Fox Sports · Flashscore · ClutchPoints · StatMuse · AP"
fk.FOCUS.update({"w_cup": (0.5, 0.25)})
polaroid, stamp = fk.polaroid, fk.stamp
_af = {}
def N(size):
    if size not in _af: _af[size] = ImageFont.truetype(f"{HERE}/fonts/Anton.ttf", size)
    return _af[size]


def nice_sticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return _ns(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); _ns(c, layer, x, y, shadow); img.paste(c, (0, 0), c)


SCENES = [
    ("hook",
     "On New Year's Eve, Wemby broke a Spurs record that stood for nearly forty-seven years. A day later, it was gone.",
     "On New Year's Eve, Wemby broke a Spurs record that stood for nearly 47 years. A day later… it was gone."),
    ("record",
     "Nineteen straight games with twenty-five or more, passing George Gervin's eighteen from nineteen seventy-nine, eighty.",
     "19 straight games with 25 or more, passing George Gervin's 18 from 1979-80."),
    ("run",
     "The Iceman averaged thirty-six point eight in his run. Wemby, thirty-three point eight. Then game nineteen: thirty-one points and four blocks, one fifteen to ninety-three at Charlotte.",
     "The Iceman averaged 36.8 in his run. Wemby, 33.8. Then game 19: 31 points and 4 blocks, 115-93 at Charlotte."),
    ("thirty",
     "San Antonio hit thirty and six, the franchise's first thirty-win start before New Year's.",
     "San Antonio hit 30-6, the franchise's first 30-win start before New Year's."),
    ("end",
     "Next day at Washington: twenty-four points in just twenty-eight minutes. One point short. Streak over at nineteen.",
     "Next day at Washington: 24 points in just 28 minutes. One point short. Streak over at 19."),
    ("why",
     "Blame the blowout. Spurs won by nineteen, and led by as many as thirty-four.",
     "Blame the blowout. Spurs won by 19, and led by as many as 34."),
    ("take",
     "The take: that's great news for San Antonio. Eight straight wins, thirty-one and six, and they win by nineteen when Wemby scores twenty-four. Good luck in a series.",
     "The take: that's GREAT news for San Antonio. 8 straight wins, 31-6… and they win by 19 when Wemby scores 24. Good luck in a series."),
    ("outro",
     "New streak starting now? Comment below, and follow Sports Sauce.",
     "New streak starting now? Comment below, and follow Sports Sauce."),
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


CUES = [("hook", "whoosh", 0.0), ("hook", "boom", at("hook", "47")), ("hook", "tick", at("hook", "day")), ("hook", "boom", at("hook", "gone")),
        ("record", "whoosh", 0.0), ("record", "riser", 0.1), ("record", "boom", at("record", "more,")), ("record", "tick", at("record", "18")),
        ("run", "whoosh", 0.0), ("run", "tick", at("run", "36.8")), ("run", "tick", at("run", "33.8")), ("run", "boom", at("run", "19:")),
        ("run", "boom", at("run", "115-93")),
        ("thirty", "whoosh", 0.0), ("thirty", "boom", at("thirty", "30-6")), ("thirty", "boom", at("thirty", "first")),
        ("end", "whoosh", 0.0), ("end", "tick", at("end", "24")), ("end", "tick", at("end", "28")), ("end", "boom", at("end", "One")),
        ("end", "boom", at("end", "19.")),
        ("why", "whoosh", 0.0), ("why", "boom", at("why", "19,")), ("why", "riser", at("why", "led")), ("why", "boom", at("why", "34.")),
        ("take", "boom", 0.15), ("take", "tick", at("take", "8")), ("take", "tick", at("take", "31-6")), ("take", "boom", at("take", "19")),
        ("outro", "tick", at("outro", "Comment"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["w_cup"], "record": [], "run": ["w_cup"], "thirty": [], "end": [],
                "why": [], "take": ["w_cup"], "outro": ["w_cup"]}


def draw_credits(d, sid):
    names = []
    for s in SCENE_PHOTOS.get(sid, []):
        c = PHOTO_CREDITS.get(s)
        if c and c not in names: names.append(c)
    if not names: return
    text(d, (W // 2, H - 100), "Photo: " + " · ".join(names) + ", via Wikimedia Commons", M(17, 600), ss2.TH["src"], "mm")


def cut(slot, height, n=""):
    return load_cut(f"{HERE}/photos_{NAME}/_{slot}_cut{n}.png", height)


def tallies(d, t):
    """Faint drifting tally-mark groups (the streak motif)."""
    col = (232, 225, 212)
    for i in range(14):
        bx = (i * 293 + int(t * 18)) % (W + 260) - 160
        by = 120 + (i * 431) % 1600
        for k in range(4):
            x = bx + k * 22
            d.line((x, by, x + 6, by + 80), fill=col, width=7)
        d.line((bx - 14, by + 60, bx + 86, by + 18), fill=col, width=7)


def title(d, y, lines, size, a=1.0, dy=0, x0=80):
    f = A(size)
    for line in lines:
        x = x0
        for s, kind in line:
            w = tw(d, s, f)
            if isinstance(kind, tuple) and kind[0] == "box":
                sk = int(size * 0.12)
                y0, y1 = y + dy + int(size * 0.12), y + dy + int(size * 1.08)
                d.polygon([(x - 16 + sk, y0), (x + w + 16 + sk, y0), (x + w + 16 - sk, y1), (x - 16 - sk, y1)], fill=kind[1])
                text(d, (x, y + dy), s, f, kind[2] if len(kind) > 2 else WHITE); x += w + 36
            else:
                text(d, (x, y + dy), s, f, INK if kind == "ink" else kind); x += w
        y += int(size * 1.08)
    return y


def card(d, box, r=22, fill=WHITE, outline=INK, width=5):
    d.rounded_rectangle((box[0] + 9, box[1] + 11, box[2] + 9, box[3] + 11), r, fill=LIGHT)
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def tile_wall(d, lt, start, n_on, extra=None, y0=600, step=0.06):
    """19 streak tiles (4 rows of 5). extra = ('X', col) for a 20th tile."""
    total = n_on + (1 if extra else 0)
    for i in range(total):
        st = start + i * step
        if lt < st: continue
        r, c = divmod(i, 5)
        x = 90 + c * 186; y = y0 + r * 170 + slide(lt, st, 80, 0.2)
        if i < n_on:
            col = GOLD if i == n_on - 1 and n_on == 19 and extra is None else TEAL
            d.rounded_rectangle((x, y, x + 164, y + 148), 18, fill=col)
            text(d, (x + 82, y + 60), str(i + 1), N(64), WHITE, "mm")
            text(d, (x + 82, y + 120), "25+", M(24, 900), WHITE, "mm")
        else:
            d.rounded_rectangle((x, y, x + 164, y + 148), 18, fill=WHITE, outline=PINK, width=6)
            text(d, (x + 82, y + 74), extra[0], N(80), PINK, "mm")


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)
    tallies(d, v.t if hasattr(v, "t") else lt)

    if sid == "hook":
        title(d, 190, [[("47 YEARS.", "ink")], [("ONE DAY.", ("box", PINK))]], 150, a, dy)
        m = cut("w_cup", 980, "2")
        nice_sticker(img, m, W - m.width + 190 + slide(lt, 0.05, 600), 1460 - m.height, TEAL); d = ImageDraw.Draw(img)
        S = at("hook", "47") - 0.3
        if lt > S:
            xx = 70 - slide(lt, S, 500)
            card(d, (xx, 640, xx + 420, 910), fill=WHITE, outline=TEAL, width=7)
            text(d, (xx + 210, 690), "DEC 31", M(32, 900), GREY, "mm")
            punch(d, (xx + 210, 810), "RECORD", 96, lt, S, TEAL)
        T = at("hook", "gone") - 0.3
        if lt > T:
            xx = 70 - slide(lt, T, 500)
            card(d, (xx, 970, xx + 420, 1240), fill=INK, outline=INK)
            text(d, (xx + 210, 1020), "JAN 1", M(32, 900), PINK, "mm")
            punch(d, (xx + 210, 1140), "OVER", 96, lt, T, WHITE)

    elif sid == "record":
        title(d, 190, [[("19 ", ("box", TEAL)), ("STRAIGHT", "ink")], [("25-POINT GAMES", "ink")]], 120, a, dy)
        tile_wall(d, lt, 0.2, 19, y0=560, step=0.07)
        T = at("record", "18") - 0.4
        if lt > T:
            yy = 1270 + slide(lt, T, 300)
            card(d, (60, yy, W - 60, yy + 170), fill=INK, outline=INK)
            text(d, (100, yy + 85), "OLD RECORD", M(30, 900), SILVER, "lm")
            text(d, (W - 100, yy + 85), "GERVIN 18 · 1979-80", N(64), WHITE, "rm")

    elif sid == "run":
        title(d, 190, [[("WEMBY'S ", "ink"), ("RUN", ("box", TEAL))]], 130, a, dy)
        m = cut("w_cup", 720, "2")
        nice_sticker(img, m, W - m.width + 200 + slide(lt, 0.05, 500), 1450 - m.height, PINK); d = ImageDraw.Draw(img)
        S = at("run", "36.8") - 0.5
        if lt > S:
            text(d, (80, 420), "PPG DURING EACH 18-GAME RUN", M(26, 900), GREY, "lm")
            for i, (lab, val, col) in enumerate([("GERVIN", 36.8, INK), ("WEMBY", 33.8, TEAL)]):
                yy = 470 + i * 110; k = ease((lt - S - i * 0.15) / 0.5)
                bw = int(560 * val / 36.8 * max(0, k))
                text(d, (80, yy + 40), lab, M(30, 900), col, "lm")
                d.rounded_rectangle((260, yy, 820, yy + 80), 18, fill=LIGHT)
                if bw > 20: d.rounded_rectangle((260, yy, 260 + bw, yy + 80), 18, fill=col)
                if k > 0.6: text(d, (240 + bw, yy + 40), f"{val}", N(52), WHITE, "rm")
        T = at("run", "19:") - 0.3
        if lt > T:
            xx = 70 - slide(lt, T, 500)
            card(d, (xx, 730, xx + 520, 1020), fill=WHITE, outline=GOLD, width=8)
            text(d, (xx + 260, 780), "GAME 19 · DEC 31", M(30, 900), GREY, "mm")
            punch(d, (xx + 260, 900), "31 PTS", 120, lt, T, INK)
            if lt > at("run", "4") - 0.2:
                text(d, (xx + 260, 985), "+ 4 BLOCKS", M(34, 900), TEAL, "mm")
        U = at("run", "115-93") - 0.4
        if lt > U:
            xx = 70 - slide(lt, U, 500)
            card(d, (xx, 1080, xx + 520, 1350), fill=INK, outline=INK)
            text(d, (xx + 130, 1135), "SAS", M(36, 900), SILVER, "mm"); text(d, (xx + 390, 1135), "CHA", M(36, 900), TEAL, "mm")
            punch(d, (xx + 130, 1260), "115", 130, lt, U, WHITE); punch(d, (xx + 390, 1260), "93", 130, lt, U + 0.1, TEAL)

    elif sid == "thirty":
        title(d, 190, [[("A SPURS", "ink")], [("FIRST", ("box", ORANGE, INK))]], 130, a, dy)
        S = at("thirty", "30-6") - 0.4
        if lt > S:
            yy = 560 + slide(lt, S, 300)
            card(d, (170, yy, W - 170, yy + 560), fill=WHITE, outline=INK, width=6)
            d.rounded_rectangle((170, yy, W - 170, yy + 130), 22, fill=PINK)
            d.rectangle((170, yy + 100, W - 170, yy + 130), fill=PINK)
            text(d, (W // 2, yy + 65), "DECEMBER 31", N(70), WHITE, "mm")
            for k in range(2):
                d.ellipse((330 + k * 360, yy - 24, 370 + k * 360, yy + 16), fill=INK)
            punch(d, (W // 2, yy + 330), "30-6", 250, lt, S, INK)
            text(d, (W // 2, yy + 500), "BEST RECORD IN THE NBA", M(32, 900), TEAL, "mm")
        T = at("thirty", "first") - 0.3
        if lt > T:
            stamp(img, "30 WINS BEFORE NEW YEAR'S", W // 2, 1300, lt, T, TEAL, 64, -4, fill=WHITE)

    elif sid == "end":
        title(d, 190, [[("ONE ", "ink"), ("POINT", ("box", PINK))], [("SHORT.", "ink")]], 130, a, dy)
        S = at("end", "24") - 0.4
        if lt > S:
            # meter 0-30 with dashed 25 line
            x0, x1, yy = 100, 980, 640
            card(d, (60, yy - 60, W - 60, yy + 240), fill=WHITE, outline=INK, width=5)
            text(d, (100, yy - 20), "POINTS · JAN 1 AT WASHINGTON", M(28, 900), GREY, "lm")
            d.rounded_rectangle((x0, yy + 40, x1, yy + 130), 24, fill=LIGHT)
            k = ease((lt - S) / 0.9); v24 = 24 * k
            bw = int((x1 - x0) * v24 / 30)
            if bw > 30: d.rounded_rectangle((x0, yy + 40, x0 + bw, yy + 130), 24, fill=TEAL)
            lx = x0 + int((x1 - x0) * 25 / 30)
            for yd in range(yy + 20, yy + 150, 22): d.line((lx, yd, lx, yd + 12), fill=PINK, width=6)
            text(d, (lx, yy + 185), "25", N(50), PINK, "mm")
            text(d, (x0 + max(bw, 120) - 20, yy + 85), f"{int(round(v24))}", N(64), WHITE, "rm")
        T = at("end", "28") - 0.4
        if lt > T:
            xx = 60 - slide(lt, T, 500)
            card(d, (xx, 920, xx + 960, 1110), fill=WHITE, outline=ORANGE)
            text(d, (xx + 50, 1015), "28", N(110), ORANGE, "lm")
            text(d, (xx + 230, 1015), "MINUTES · OUT OF 48", M(32, 900), INK, "lm")
        U = at("end", "19.") - 0.5
        if lt > U:
            yy = 1160 + slide(lt, U, 300)
            card(d, (60, yy, W - 60, yy + 240), fill=INK, outline=INK)
            text(d, (W // 2, yy + 60), "THE STREAK", M(32, 900), SILVER, "mm")
            punch(d, (W // 2, yy + 160), "ENDS AT 19", 110, lt, U, PINK)

    elif sid == "why":
        title(d, 190, [[("BLOWOUT.", "ink")]], 140, a, dy)
        S = 0.2
        if lt > S:
            xx = 70 - slide(lt, S, 500)
            card(d, (xx, 400, xx + 940, 650), fill=INK, outline=INK)
            text(d, (xx + 235, 450), "SAS", M(36, 900), SILVER, "mm"); text(d, (xx + 705, 450), "WAS", M(36, 900), PINK, "mm")
            punch(d, (xx + 235, 565), "120", 140, lt, S, WHITE); punch(d, (xx + 705, 565), "101", 140, lt, S + 0.1, PINK)
            text(d, (xx + 470, 565), "–", N(100), SILVER, "mm")
        T = at("why", "led") - 0.2; U = at("why", "34.") - 0.4
        if lt > T:
            yy = 720
            card(d, (60, yy, W - 60, yy + 270), fill=WHITE, outline=TEAL, width=6)
            text(d, (100, yy + 50), "BIGGEST SPURS LEAD", M(28, 900), GREY, "lm")
            k = ease((lt - T) / max(0.3, U - T + 0.3)); val = int(round(34 * k))
            bw = int(700 * k)
            d.rounded_rectangle((100, yy + 110, 800, yy + 200), 24, fill=LIGHT)
            if bw > 30: d.rounded_rectangle((100, yy + 110, 100 + bw, yy + 200), 24, fill=TEAL)
            text(d, (960, yy + 155), f"+{val}", N(100), TEAL, "rm")
    elif sid == "take":
        m = cut("w_cup", 700, "2")
        nice_sticker(img, m, W - m.width + 150, 1470 - m.height, TEAL); d = ImageDraw.Draw(img)
        y = 180 + dy
        d.rounded_rectangle((60, y, W - 60, y + 560), 28, fill=INK)
        d.rounded_rectangle((60, y, 104, y + 560), 20, fill=TEAL)
        text(d, (145, y + 90), "THE TAKE:", A(100), TEAL, "lm")
        for i, ln in enumerate(["THE STREAK ENDING", "IS GOOD NEWS", "FOR SAN ANTONIO."]):
            text(d, (145, y + 225 + i * 105), ln, A(88), WHITE, "lm")
        rows = [("8 STRAIGHT WINS", at("take", "8") - 0.2, TEAL, WHITE), ("31-6 · BEST IN THE NBA", at("take", "31-6") - 0.2, INK, WHITE),
                ("+19 WIN · WEMBY 24", at("take", "19") - 0.2, PINK, WHITE)]
        for i, (s, t0, bgc, fg) in enumerate(rows):
            if lt < t0: continue
            pill(d, 70 - slide(lt, t0, 300), 860 + i * 120, s, 36, fg=fg, bgc=bgc)

    elif sid == "outro":
        title(d, 190, [[("NEW STREAK", "ink")], [("STARTS NOW?", ("box", TEAL))]], 130, a, dy)
        polaroid(img, v, "w_cup", W // 2, 880, 440, 540, -4, prog, back((lt - 0.1) / 0.35)); d = ImageDraw.Draw(img)
        if lt > 0.6:
            pill(d, 330, 1270, "YES", 50, fg=WHITE, bgc=INK, anchor="m")
            pill(d, 750, 1270, "NO", 50, fg=WHITE, bgc=PINK, anchor="m")
        if lt > at("outro", "Comment") - 0.2:
            text(d, (W // 2, 1400), "Comment below · Follow @sportssauce", M(32, 800), GREY, "mm")

    draw_credits(ImageDraw.Draw(img), sid)
