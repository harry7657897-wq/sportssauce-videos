"""4 NFL single-game records that sound fake — cream editorial, a team colour per record
(Rams royal blue/gold, Vikings purple, Chiefs red), AI voice, ends with a take. Typography only (no photos)."""
import os, json as _json
import ss2
import ep_rodman2 as ed
HERE = os.path.dirname(os.path.abspath(__file__))
CREAM = (245, 240, 230); INK = (22, 22, 30); GREY = (118, 112, 104); WHITE = (255, 255, 255)
PALE = (232, 226, 212); WARM = (255, 248, 232)
RAMS = (0, 53, 148); RGOLD = (255, 194, 14); VIK = (79, 38, 131); VGOLD = (255, 198, 47)
KC = (227, 24, 55); KGOLD = (255, 184, 28); SEA = (0, 34, 68); TEAL = (0, 150, 136)
ss2.set_theme(style="light", bg1=CREAM, bg2=CREAM, dots=(224, 216, 198), card=WHITE, acc=RAMS,
              neg=KC, white=WHITE, grey=GREY, ink=INK, logo=RGOLD, bar=INK, handle=INK,
              src=(140, 130, 116), credit_size=17, jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.2,
              font_head=f"{HERE}/fonts/Poppins-ExtraBold.ttf", font_body=f"{HERE}/fonts/Poppins-SemiBold.ttf")
from ss2 import *
from PIL import ImageFilter

NAME = "records4"
DATE = ""
JERSEY = ""
SPEED = 1.2
SOURCE = "Sources: Pro-Football-Reference · ESPN · Pro Football Hall of Fame · SI · StatMuse"
title, card = ed.title, ed.card
GAP = {"hook": 0.3, "one": 0.3, "two": 0.3, "three": 0.3, "four": 0.3, "take": 0.3}

SCENES = [
    ("hook",
     "Four NFL single-game records that sound fake. One of them is seventy-five years old.",
     "4 NFL single-game records that sound fake. One of them is 75 years old."),
    ("one",
     "Number one. In nineteen fifty-one, Norm Van Brocklin threw for five hundred fifty-four yards in a game. It has never been topped.",
     "Number 1. In 1951, Norm Van Brocklin threw for 554 yards in a game. It has never been topped."),
    ("two",
     "Number two. Flipper Anderson caught fifteen passes for three hundred thirty-six yards, two of them in overtime. Calvin Johnson got within seven.",
     "Number 2. Flipper Anderson caught 15 passes for 336 yards, 2 of them in overtime. Calvin Johnson got within 7."),
    ("three",
     "Number three. Adrian Peterson ran for two hundred ninety-six yards, as a rookie. He broke the old record by one yard.",
     "Number 3. Adrian Peterson ran for 296 yards, as a rookie. He broke the old record by 1 yard."),
    ("four",
     "Number four. Derrick Thomas had seven sacks in one game, and the Chiefs still lost. On the final play, the quarterback escaped sack number eight, and threw the winning touchdown.",
     "Number 4. Derrick Thomas had 7 sacks in one game, and the Chiefs still lost. On the final play, the quarterback escaped sack number 8, and threw the winning touchdown."),
    ("take",
     "The take: Van Brocklin's record is the safest in football. Seventy-five years, and nobody has come within twenty-seven yards.",
     "The take: Van Brocklin's record is the safest in football. 75 years, and nobody has come within 27 yards."),
    ("outro",
     "Which record falls first? Tell us below, and follow Sports Sauce.",
     "Which record falls first? Tell us below, and follow Sports Sauce."),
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


CUES = [("hook", "tick", at("hook", "sound")), ("hook", "boom", at("hook", "75")),
        ("one", "tick", at("one", "1951")), ("one", "boom", at("one", "554")), ("one", "tick", at("one", "topped")),
        ("two", "riser", 0.0), ("two", "boom", at("two", "336")), ("two", "tick", at("two", "overtime")),
        ("two", "tick", at("two", "Johnson")),
        ("three", "boom", at("three", "296")), ("three", "tick", at("three", "rookie")), ("three", "boom", at("three", "1")),
        ("four", "boom", at("four", "7")), ("four", "tick", at("four", "lost")), ("four", "crowd", at("four", "touchdown") + 0.2),
        ("take", "boom", at("take", "safest")), ("take", "tick", at("take", "27")),
        ("outro", "tick", at("outro", "Which")), ("outro", "tick", at("outro", "below"))]

SCENE_PHOTOS = {}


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


def count(lt, start, dur, target):
    if lt < start: return 0
    return int(round(target * ease((lt - start) / dur)))


def header(d, n, col, team):
    """'RECORD n/4' ribbon with four progress squares + team chip."""
    y = 225
    d.rounded_rectangle((60, y, 400, y + 84), 16, fill=col)
    text(d, (230, y + 44), f"RECORD {n}/4", A(50), WHITE, "mm")
    for k in range(4):
        x = 430 + k * 52
        d.rounded_rectangle((x, y + 22, x + 40, y + 62), 8, fill=col if k < n else PALE)
    text(d, (W - 60, y + 44), team, M(30, 700), GREY, "rm")


def slide(lt, st, dist=600):
    return int((1 - min(1.0, back((lt - st) / 0.3))) * dist)


def bar_rows(d, lt, rows, y0, maxv, x0=60, x1=W - 60, h=96, gap=128):
    for i, (nm, val, col, st, sub) in enumerate(rows):
        if lt < st: continue
        y = y0 + i * gap; dx = slide(lt, st, 500)
        v = count(lt, st, 0.8, val)
        full = x1 - x0 - 300
        bw = max(30, int(full * v / maxv))
        text(d, (x0 + dx, y + h // 2 - 18), nm, M(30, 800), INK, "lm")
        text(d, (x0 + dx, y + h // 2 + 20), sub, M(22, 600), GREY, "lm")
        d.rounded_rectangle((x0 + 290 + dx, y + 8, x0 + 290 + dx + bw, y + h - 8), 14, fill=col)
        text(d, (x0 + 290 + dx + bw - 16, y + h // 2), str(v), A(50), WHITE, "rm")


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        title(d, 250, [[("4 NFL records", "ink")], [("that sound", "ink")], [("FAKE.", ("box", KC))]], 104, a, dy)
        # calendar chip: 1951 → 2026
        s = at("hook", "75") - 0.35
        if lt > s:
            dx = slide(lt, s, 700)
            card(d, (60 + dx, 760, W - 60 + dx, 1180), fill=WHITE)
            text(d, (100 + dx, 820), "OLDEST ONE WAS SET IN", M(32, 700), GREY, "lm")
            punch(d, (330 + dx, 990), "1951", 210, lt, s, RAMS)
            text(d, (650 + dx, 940), "STILL", A(64), INK, "lm")
            text(d, (650 + dx, 1030), "STANDING", A(64), KC, "lm")
            stamp(img, "75 YEARS", 780, 1260, lt, s + 0.35, KC, 80, -7, fill=WHITE)
        # four teaser chips
        chips = [("554", RAMS), ("336", RAMS), ("296", VIK), ("7", KC)]
        for i, (n, col) in enumerate(chips):
            st = 0.2 + i * 0.12
            if lt < st: continue
            k = min(1.0, back((lt - st) / 0.3)); x = 130 + i * 120; y = 650 + int((1 - k) * 200)
            d.ellipse((x - 46, y - 46, x + 46, y + 46), fill=col)
            text(d, (x, y), n, A(34 if len(n) > 1 else 44), WHITE, "mm")

    elif sid == "one":
        header(d, 1, RAMS, "Passing yards · one game")
        text(d, (60, 380), "1951 · Rams vs. New York Yanks", M(36, 700), GREY, "lm")
        st = at("one", "554") - 0.35
        if lt > st:
            punch(d, (60, 540), str(count(lt, st, 0.9, 554)), 230, lt, st, RAMS, anchor="lm")
            text(d, (560, 500), "PASSING", A(62), INK, "lm"); text(d, (560, 575), "YARDS", A(62), RGOLD, "lm")
        g = at("one", "1951") + 0.9
        if lt > g:
            dx = slide(lt, g)
            card(d, (60 + dx, 690, W - 60 + dx, 1190))
            text(d, (100 + dx, 740), "THE CLOSEST ANYONE HAS COME", M(28, 700), GREY, "lm")
        rows = [("Van Brocklin", 554, RAMS, g + 0.1, "1951"),
                ("Warren Moon", 527, (150, 160, 175), g + 0.35, "1990"),
                ("Matt Schaub", 527, (150, 160, 175), g + 0.55, "2012")]
        bar_rows(d, lt, rows, 790, 554, x0=100, x1=W - 100)
        tp = at("one", "topped") - 0.2
        stamp(img, "NEVER TOPPED", W // 2, 1300, lt, tp, RAMS, 78, -5, fill=WHITE)

    elif sid == "two":
        header(d, 2, RAMS, "Receiving yards · one game")
        text(d, (60, 380), "1989 · Rams at Saints", M(36, 700), GREY, "lm")
        st = at("two", "336") - 0.35
        if lt > st:
            punch(d, (60, 540), str(count(lt, st, 0.9, 336)), 230, lt, st, RAMS, anchor="lm")
            text(d, (560, 500), "RECEIVING", A(62), INK, "lm"); text(d, (560, 575), "YARDS", A(62), RGOLD, "lm")
        c = at("two", "15") - 0.3
        if lt > c:
            dx = slide(lt, c)
            card(d, (60 + dx, 690, W - 60 + dx, 1040))
            text(d, (100 + dx, 735), "15 CATCHES", M(30, 800), INK, "lm")
            text(d, (W - 100 + dx, 735), "OT", M(30, 800), RGOLD, "rm")
            shown = int((lt - c) / 0.07)
            ot = at("two", "overtime") - 0.3
            for j in range(15):
                cx = 140 + dx + (j % 8) * 115; cy = 830 + (j // 8) * 120
                isot = j >= 13
                on = j < shown and (not isot or lt > ot)
                fill = (RGOLD if isot else RAMS) if on else PALE
                d.rounded_rectangle((cx - 48, cy - 44, cx + 48, cy + 44), 14, fill=fill)
                text(d, (cx, cy), "OT" if isot else str(j + 1), A(34 if isot else 36), WHITE if on else GREY, "mm")
        m = at("two", "Johnson") - 0.2
        if lt > m:
            dx = slide(lt, m, -600)
            card(d, (60 + dx, 1080, W - 60 + dx, 1280), fill=WARM)
            text(d, (100 + dx, 1130), "CLOSEST EVER", M(26, 700), GREY, "lm")
            text(d, (100 + dx, 1215), "Calvin Johnson · 329 (2013)", A(50), INK, "lm")
            stamp(img, "−7", 950, 1110, lt, m + 0.3, KC, 60, 8, fill=WHITE)

    elif sid == "three":
        header(d, 3, VIK, "Rushing yards · one game")
        text(d, (60, 380), "2007 · Vikings vs. Chargers", M(36, 700), GREY, "lm")
        st = at("three", "296") - 0.35
        if lt > st:
            punch(d, (60, 540), str(count(lt, st, 0.9, 296)), 230, lt, st, VIK, anchor="lm")
            text(d, (560, 500), "RUSHING", A(62), INK, "lm"); text(d, (560, 575), "YARDS", A(62), VGOLD, "lm")
        r = at("three", "rookie") - 0.2
        stamp(img, "AS A ROOKIE", 760, 760, lt, r, VIK, 64, -6, fill=WHITE)
        b = at("three", "broke") - 0.2
        if lt > b:
            dx = slide(lt, b)
            card(d, (60 + dx, 880, W - 60 + dx, 1230))
            text(d, (100 + dx, 930), "THE RECORD HE BROKE", M(28, 700), GREY, "lm")
        rows = [("Adrian Peterson", 296, VIK, b + 0.1, "2007 · rookie"),
                ("Jamal Lewis", 295, (150, 160, 175), b + 0.35, "2003")]
        bar_rows(d, lt, rows, 980, 296, x0=100, x1=W - 100)
        stamp(img, "+1 YARD", W // 2, 1320, lt, at("three", "1") - 0.1, VIK, 86, -5, fill=WHITE)

    elif sid == "four":
        header(d, 4, KC, "Sacks · one game")
        text(d, (60, 380), "1990 · Chiefs vs. Seahawks", M(36, 700), GREY, "lm")
        st = at("four", "7") - 0.35
        if lt > st:
            punch(d, (60, 540), str(count(lt, st, 0.6, 7)), 230, lt, st, KC, anchor="lm")
            text(d, (250, 500), "SACKS BY", A(62), INK, "lm"); text(d, (250, 575), "DERRICK THOMAS", A(62), KC, "lm")
            shown = int((lt - st) / 0.12)
            for j in range(8):
                cx = 120 + j * 120; cy = 720
                if j < 7:
                    on = j < shown
                    d.ellipse((cx - 48, cy - 48, cx + 48, cy + 48), fill=KC if on else PALE)
                    text(d, (cx, cy), str(j + 1), A(40), WHITE if on else GREY, "mm")
                else:
                    e = at("four", "escaped") - 0.2
                    d.ellipse((cx - 48, cy - 48, cx + 48, cy + 48), outline=KC if lt > e else PALE, width=6)
                    text(d, (cx, cy), "8?", A(36), KC if lt > e else GREY, "mm")
        sc = at("four", "lost") - 0.4
        if lt > sc:
            dx = slide(lt, sc)
            d.rounded_rectangle((60 + dx, 820, W - 60 + dx, 1060), 24, fill=INK)
            text(d, (110 + dx, 870), "FINAL", M(26, 700), (170, 170, 180), "lm")
            text(d, (110 + dx, 970), "SEAHAWKS", A(56), WHITE, "lm"); text(d, (520 + dx, 970), "17", A(84), WHITE, "mm")
            text(d, (620 + dx, 970), "CHIEFS", A(56), (200, 200, 205), "lm"); text(d, (950 + dx, 970), "16", A(84), (200, 200, 205), "mm")
            stamp(img, "THEY LOST", 790, 860, lt, sc + 0.4, KC, 60, 7, fill=WHITE)
        fp = at("four", "final") - 0.2
        if lt > fp:
            dx = slide(lt, fp, -600)
            card(d, (60 + dx, 1100, W - 60 + dx, 1290), fill=WARM)
            text(d, (100 + dx, 1150), "LAST PLAY OF THE GAME", M(26, 700), GREY, "lm")
            text(d, (100 + dx, 1230), "Dave Krieg escapes, throws TD", A(52), SEA, "lm")

    elif sid == "take":
        d.rectangle((0, 200, W, H - 200), fill=RAMS)
        d.rounded_rectangle((60, 250, 520, 350), 20, fill=RGOLD)
        text(d, (290, 302), "THE TAKE:", A(64), INK, "mm")
        lines = [("Van Brocklin's 554", WHITE), ("is the SAFEST", RGOLD), ("record in", WHITE), ("football.", WHITE)]
        for i, (s, col) in enumerate(lines):
            st = 0.15 + i * 0.13
            if lt < st: continue
            k = min(1.0, ease((lt - st) / 0.25))
            text(d, (60 - int((1 - k) * 80), 440 + i * 105), s, A(88), col, "lm")
        g = at("take", "75") - 0.3
        if lt > g:
            dx = slide(lt, g)
            d.rounded_rectangle((60 + dx, 900, W - 60 + dx, 1250), 24, fill=WHITE)
            text(d, (100 + dx, 950), "75 YEARS OF TRYING", M(28, 700), GREY, "lm")
            full = W - 120 - 330
            for i, (nm, val, col) in enumerate([("RECORD", 554, RAMS), ("BEST SINCE", 527, (150, 160, 175))]):
                y = 1000 + i * 115
                bw = int(full * count(lt, g + 0.1 + i * 0.2, 0.7, val) / 554)
                text(d, (100 + dx, y + 48), nm, M(28, 800), INK, "lm")
                if bw > 20:
                    d.rounded_rectangle((330 + dx, y + 6, 330 + dx + bw, y + 90), 14, fill=col)
                    text(d, (330 + dx + bw - 14, y + 48), str(val), A(48), WHITE, "rm")
        stamp(img, "−27 YDS", 800, 1340, lt, at("take", "27") - 0.15, KC, 80, -6, fill=WHITE)

    elif sid == "outro":
        title(d, 240, [[("Which record", "ink")], [("falls FIRST?", ("box", KC))]], 100, a, dy)
        rows = [("554 pass yds · 1951", RAMS), ("336 rec yds · 1989", RAMS), ("296 rush yds · 2007", VIK), ("7 sacks · 1990", KC)]
        for i, (s, col) in enumerate(rows):
            st = 0.3 + i * 0.15
            if lt < st: continue
            y = 560 + i * 165; dx = slide(lt, st, 600)
            card(d, (60 + dx, y, W - 60 + dx, y + 135))
            d.rounded_rectangle((85 + dx, y + 28, 165 + dx, y + 108), 16, fill=col)
            text(d, (125 + dx, y + 68), str(i + 1), A(44), WHITE, "mm")
            text(d, (195 + dx, y + 68), s, A(52), INK, "lm")
        if lt > at("outro", "follow") - 0.2:
            text(d, (W // 2, 1290), "Comment 1, 2, 3 or 4 · Follow @sportssauce", M(32, 700), GREY, "mm")
