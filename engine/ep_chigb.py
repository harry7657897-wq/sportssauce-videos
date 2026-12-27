"""Bears 21, Packers 19 (Christmas Day, Wk 16, Soldier Field) — news reaction.
Look: pale frost-white bg with faint drifting navy/orange chevrons ("first-down arrows"), Bears navy + orange lead,
Packers green/gold for Green Bay numbers, Barlow Condensed Bold heads with slanted highlight slabs, Anton numbers,
4 fourth-down 'down markers' that tick to CONVERTED, yellow penalty flag wiping out a FG, Bears single-season rush-TD
record 3-way tie podium, 2-PT 'NO GOOD' card, standings cards, navy THE TAKE card with orange tab, Parsons cut-out."""
import os, json as _json
import ss2
import ep_fake3 as fk
from PIL import ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
BG = (241, 244, 248); INK = (11, 22, 42); NAVY = (11, 22, 42); ORANGE = (214, 72, 16); GB = (24, 77, 60)
GOLD = (255, 184, 28); WHITE = (255, 255, 255); GREY = (98, 106, 122); LIGHT = (222, 228, 238); FLAG = (250, 204, 20)
ss2.set_theme(style="light", bg1=BG, bg2=BG, dots=(228, 233, 240), card=WHITE, acc=ORANGE,
              neg=GB, white=WHITE, grey=GREY, ink=INK, logo=ORANGE, bar=ORANGE, handle=NAVY,
              src=(116, 124, 138), credit_size=17, font_head=f"{HERE}/fonts/BarlowCondensed-Bold.ttf",
              font_body=f"{HERE}/fonts/Montserrat.ttf", jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.22)
from ss2 import *
from cutouts import load_cut, nice_sticker as _ns
def nice_sticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return _ns(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); _ns(c, layer, x, y, shadow); img.paste(c, (0, 0), c)

NAME = "chigb"
DATE = ""
JERSEY = ""
SPEED = 1.2
SOURCE = "Sources: ESPN · theScore · ChicagoBears.com · FOX6 · Sportsnaut · Pro-Football-Reference"
fk.FOCUS.update({"parsons_a": (0.5, 0.3)})
polaroid, stamp = fk.polaroid, fk.stamp
GAP = {"hook": 0.3, "parsons": 0.25, "flag": 0.3, "swift": 0.3, "finish": 0.3, "stand": 0.3, "take": 0.35}
_af = {}
def N(size):  # Anton numbers
    if size not in _af: _af[size] = ImageFont.truetype(f"{HERE}/fonts/Anton.ttf", size)
    return _af[size]

SCENES = [
    ("hook",
     "Four fourth downs. Four conversions. That's how the Bears beat the Packers on Christmas, twenty-one to nineteen.",
     "Four fourth downs. Four conversions. That's how the Bears beat the Packers on Christmas, 21 to 19."),
    ("parsons",
     "Micah Parsons was everywhere early. Two sacks and a forced fumble, and Green Bay led ten to seven at halftime.",
     "Micah Parsons was everywhere early. 2 sacks and a forced fumble, and Green Bay led 10 to 7 at halftime."),
    ("flag",
     "Then a Packers penalty wiped out a Bears field goal. Chicago went for it on fourth down instead, and D'Andre Swift scored. Fourteen to ten.",
     "Then a Packers penalty wiped out a Bears field goal. Chicago went for it on fourth down instead, and D'Andre Swift scored. 14 to 10."),
    ("swift",
     "Swift added a nineteen-yard score, his fourteenth rushing touchdown this season, tying Walter Payton and Gale Sayers for the Bears record.",
     "Swift added a 19-yard score, his 14th rushing TD this season, tying Walter Payton and Gale Sayers for the Bears record."),
    ("finish",
     "Jordan Love's touchdown with one sixteen left made it twenty-one, nineteen. But the two-point try was broken up, and Chicago recovered the onside kick.",
     "Jordan Love's TD with 1:16 left made it 21-19. But the two-point try was broken up, and Chicago recovered the onside kick."),
    ("stand",
     "The Bears are twelve and three, and in the playoffs. The Packers fall to eight and seven. Next for Chicago: the Lions.",
     "The Bears are 12-3, and in the playoffs. The Packers fall to 8-7. Next for Chicago: the Lions."),
    ("take",
     "The take: Caleb Williams threw for just one hundred twenty yards, and they still won. Four for four on fourth down isn't luck. It's built for January.",
     "The take: Caleb Williams threw for just 120 yards, and they still won. 4 for 4 on fourth down isn't luck. It's built for January."),
    ("outro",
     "Are the Bears real Super Bowl contenders? Comment, and follow Sports Sauce.",
     "Are the Bears real Super Bowl contenders? Comment, and follow Sports Sauce."),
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


CUES = [("hook", "boom", 0.1), ("hook", "tick", at("hook", "Four", 2)), ("hook", "boom", at("hook", "Bears")),
        ("hook", "boom", at("hook", "21")),
        ("parsons", "whoosh", 0.0), ("parsons", "boom", at("parsons", "2")), ("parsons", "tick", at("parsons", "fumble")),
        ("parsons", "tick", at("parsons", "10")),
        ("flag", "whoosh", 0.0), ("flag", "boom", at("flag", "penalty")), ("flag", "riser", at("flag", "went")),
        ("flag", "boom", at("flag", "scored")),
        ("swift", "whoosh", 0.0), ("swift", "boom", at("swift", "19")), ("swift", "tick", at("swift", "14th")),
        ("swift", "boom", at("swift", "tying")),
        ("finish", "riser", 0.0), ("finish", "tick", at("finish", "1:16")), ("finish", "boom", at("finish", "broken")),
        ("finish", "boom", at("finish", "onside")),
        ("stand", "whoosh", 0.0), ("stand", "boom", at("stand", "12-3")), ("stand", "tick", at("stand", "8-7")),
        ("stand", "tick", at("stand", "Lions")),
        ("take", "boom", 0.15), ("take", "tick", at("take", "120")), ("take", "boom", at("take", "January")),
        ("outro", "tick", at("outro", "contenders"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": [], "parsons": ["parsons_a"], "flag": [], "swift": [], "finish": [], "stand": [],
                "take": [], "outro": []}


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


def chevrons(d, lt):
    """Faint first-down arrows drifting right."""
    off = int(lt * 60) % 220
    for r in range(0, 11):
        for c in range(-1, 6):
            x = c * 220 + off + (r % 2) * 110; y = 120 + r * 175
            col = (226, 231, 239) if (r + c) % 3 else (240, 226, 218)
            d.line((x, y, x + 34, y + 34, x, y + 68), fill=col, width=9)


def title(d, y, lines, size, a=1.0, dy=0, x0=80):
    f = A(size)
    for line in lines:
        x = x0
        for s, kind in line:
            w = tw(d, s, f)
            if isinstance(kind, tuple) and kind[0] == "box":
                t = int(size * 0.12); yy0 = y + dy + int(size * 0.12); yy1 = y + dy + int(size * 1.12)
                d.polygon([(x - 14 + t, yy0), (x + w + 14 + t, yy0), (x + w + 14 - t, yy1), (x - 14 - t, yy1)], fill=kind[1])
                text(d, (x, y + dy), s, f, WHITE); x += w + 30
            else:
                text(d, (x, y + dy), s, f, INK if kind == "ink" else kind); x += w
        y += int(size * 1.08)
    return y


def card(d, box, r=16, fill=WHITE, outline=None, width=0, edge=None):
    d.rounded_rectangle((box[0] + 6, box[1] + 12, box[2] + 6, box[3] + 12), r, fill=(206, 213, 226))
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)
    if edge: d.rounded_rectangle((box[0], box[1], box[0] + 16, box[3]), 8, fill=edge)


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def flag(d, cx, cy, s=1.0):
    d.polygon([(cx - 60 * s, cy - 40 * s), (cx + 60 * s, cy - 30 * s), (cx + 50 * s, cy + 50 * s), (cx - 55 * s, cy + 40 * s)], fill=FLAG)
    d.ellipse((cx - 14 * s, cy - 2 * s, cx + 14 * s, cy + 26 * s), fill=(230, 180, 10))


def score(d, y, a, b, lt, st, big=200, la="BEARS", lb="PACKERS", ca=NAVY, cb=GB, hi=None):
    card(d, (60, y, W - 60, y + 380), fill=WHITE)
    d.rectangle((76, y, W // 2, y + 20), fill=ca); d.rectangle((W // 2, y, W - 60, y + 20), fill=cb)
    text(d, (290, y + 90), la, A(64), ca, "mm"); text(d, (W - 290, y + 90), lb, A(64), cb, "mm")
    for (x, s, col, k) in ((290, a, ca, "a"), (W - 290, b, cb, "b")):
        if hi == k and lt > st: punch(d, (x, y + 245), s, big, lt, st, ORANGE)
        else: text(d, (x, y + 245), s, N(big), col, "mm")


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)
    chevrons(d, lt)

    if sid == "hook":
        title(d, 180, [[("4TH DOWN:", "ink")], [("4 FOR 4", ("box", ORANGE))]], 130, a, dy)
        T0 = at("hook", "Four", 2) - 0.4
        for i in range(4):
            cx = 175 + i * 243; cy = 640
            on = lt > T0 + i * 0.22
            d.rounded_rectangle((cx - 100, cy - 110, cx + 100, cy + 110), 18, fill=NAVY if on else WHITE,
                                outline=NAVY, width=5)
            text(d, (cx, cy - 40), "4TH", N(64), WHITE if on else NAVY, "mm")
            if on: d.line((cx - 34, cy + 50, cx - 8, cy + 76, cx + 40, cy + 20), fill=ORANGE, width=14, joint="curve")
            else: text(d, (cx, cy + 50), "?", M(70, 900), GREY, "mm")
        if lt > T0 + 0.9:
            text(d, (W // 2, 810), "CONVERTED · CONVERTED · CONVERTED · CONVERTED", M(24, 900), ORANGE, "mm")
        S = at("hook", "Bears") - 0.3
        if lt > S:
            y = 900 + slide(lt, S, 500)
            text(d, (W // 2, y), "CHRISTMAS DAY · SOLDIER FIELD", M(28, 900), GREY, "mm")
            score(d, y + 40, "21", "19", lt, at("hook", "21") - 0.3, hi="a")

    elif sid == "parsons":
        title(d, 180, [[("PARSONS", ("box", GB))], [("WRECKED IT EARLY", "ink")]], 112, a, dy)
        m = cut("parsons_a", 1000)
        nice_sticker(img, m, W - m.width + 60 + slide(lt, 0.05, 500), H - m.height - 150, GB); d = ImageDraw.Draw(img)
        S = at("parsons", "2") - 0.3
        if lt > S:
            x = 70 - slide(lt, S, 500)
            card(d, (x, 520, x + 440, 760), fill=GB)
            text(d, (x + 40, 570), "SACKS", M(28, 900), GOLD, "lm"); punch(d, (x + 60, 680), "2", 150, lt, S, WHITE, "lm")
        F = at("parsons", "fumble") - 0.3
        if lt > F:
            x = 70 - slide(lt, F, 500)
            card(d, (x, 800, x + 440, 1000), fill=WHITE, edge=GOLD)
            text(d, (x + 50, 850), "FORCED FUMBLE", M(28, 900), GREY, "lm"); text(d, (x + 50, 935), "+1", N(80), GB, "lm")
        Hh = at("parsons", "10") - 0.3
        if lt > Hh:
            x = 70 - slide(lt, Hh, 500)
            card(d, (x, 1040, x + 440, 1330), fill=INK)
            text(d, (x + 220, 1090), "HALFTIME", M(28, 900), (170, 182, 200), "mm")
            text(d, (x + 110, 1150), "GB", M(30, 900), GOLD, "mm"); text(d, (x + 330, 1150), "CHI", M(30, 900), (255, 150, 110), "mm")
            punch(d, (x + 110, 1250), "10", 120, lt, Hh, WHITE); text(d, (x + 330, 1250), "7", N(120), WHITE, "mm")

    elif sid == "flag":
        title(d, 180, [[("FLAG.", ("box", FLAG))], [("THEN GO FOR IT.", "ink")]], 120, a, dy)
        # field-goal card
        y = 520 + slide(lt, 0.05, -300)
        card(d, (60, y, W - 60, y + 260), fill=WHITE, edge=NAVY)
        text(d, (110, y + 70), "BEARS FIELD GOAL", M(30, 900), GREY, "lm")
        text(d, (110, y + 170), "+3", N(120), NAVY, "lm")
        P = at("flag", "penalty") - 0.4
        if lt > P:
            k = ease((lt - P) / 0.45)
            flag(d, int(W - 170), int(y - 200 + 300 * k), 1.3)
            if k >= 1:
                d.line((100, y + 180, 360, y + 160), fill=ORANGE, width=14)
                text(d, (400, y + 150), "WIPED OUT", A(64), ORANGE, "lm")
                text(d, (400, y + 215), "Packers penalty", M(26, 800), GREY, "lm")
        G = at("flag", "went") - 0.3
        if lt > G:
            x = 60 + slide(lt, G, 700)
            card(d, (x, 860, x + W - 120, 1080), fill=NAVY)
            text(d, (x + 50, 920), "4TH DOWN", M(28, 900), (170, 182, 200), "lm")
            text(d, (x + 50, 1010), "GOING FOR IT", A(80), WHITE, "lm")
        S = at("flag", "scored") - 0.3
        if lt > S:
            stamp(img, "SWIFT TD", W // 2, 1170, lt, S, ORANGE, 80, -5, fill=WHITE); d = ImageDraw.Draw(img)
        Q = at("flag", "14") - 0.3
        if lt > Q:
            card(d, (240, 1260, W - 240, 1430), fill=WHITE, edge=ORANGE)
            text(d, (W // 2, 1300), "BEARS LEAD", M(26, 900), GREY, "mm")
            punch(d, (W // 2, 1375), "14-10", 90, lt, Q, NAVY)

    elif sid == "swift":
        title(d, 180, [[("A BEARS RECORD", "ink")], [("THREE-WAY TIE", ("box", NAVY))]], 112, a, dy)
        S = at("swift", "19") - 0.3
        if lt > S:
            card(d, (60, 470, W - 60, 650), fill=WHITE, edge=ORANGE)
            text(d, (110, 525), "4TH QUARTER · SWIFT RUN", M(28, 900), GREY, "lm")
            punch(d, (110, 600), "19-YD TD · 21-10", 72, lt, S, NAVY, "lm")
        text(d, (W // 2, 720), "MOST RUSHING TDs IN ONE SEASON · BEARS", M(28, 900), GREY, "mm")
        T = at("swift", "14th") - 0.3
        names = [("WALTER", "PAYTON", 0), ("GALE", "SAYERS", 1), ("D'ANDRE", "SWIFT", 2)]
        for fn, ln, i in names:
            cx = 200 + i * 340; base = 1330; h = 420
            st = T if i == 2 else at("swift", "Payton" if i == 0 else "Sayers") - 0.3
            if lt > st:
                k = ease((lt - st) / 0.5)
                top = base - int(h * k)
                col = ORANGE if i == 2 else NAVY
                d.rounded_rectangle((cx - 130, top, cx + 130, base), 16, fill=col)
                if k > 0.6: text(d, (cx, top + 110), "14", N(140), WHITE, "mm")
                text(d, (cx, base + 50), fn, M(28, 900), GREY, "mm"); text(d, (cx, base + 100), ln, A(54), INK, "mm")
        Y = at("swift", "tying") - 0.3
        if lt > Y and lt > at("swift", "record") - 0.5:
            stamp(img, "TIED", W // 2, 820, lt, at("swift", "record") - 0.5, ORANGE, 90, -6, fill=WHITE); d = ImageDraw.Draw(img)

    elif sid == "finish":
        title(d, 180, [[("ONE LAST", "ink")], [("CHANCE", ("box", GB))]], 120, a, dy)
        C = at("finish", "1:16") - 0.3
        if lt > C:
            card(d, (60, 480, 500, 720), fill=GB)
            text(d, (280, 530), "LOVE TD", M(26, 900), GOLD, "mm"); punch(d, (280, 635), "1:16", 120, lt, C, WHITE)
        R = at("finish", "21-19") - 0.3
        if lt > R:
            card(d, (560, 480, W - 60, 720), fill=WHITE, edge=GB)
            text(d, (800, 530), "SCORE", M(26, 900), GREY, "mm"); punch(d, (800, 635), "21-19", 110, lt, R, INK)
        B = at("finish", "two-point") - 0.3
        if lt > B:
            y = 790 + slide(lt, B, 400)
            card(d, (60, y, W - 60, y + 300), fill=WHITE, edge=GB)
            text(d, (110, y + 70), "2-POINT TRY TO TIE IT", M(30, 900), GREY, "lm")
            text(d, (110, y + 190), "21-21?", N(130), (170, 178, 190), "lm")
            X = at("finish", "broken") - 0.3
            if lt > X:
                stamp(img, "NO GOOD", W - 290, y + 160, lt, X, ORANGE, 90, -8, fill=WHITE); d = ImageDraw.Draw(img)
        O = at("finish", "onside") - 0.3
        if lt > O:
            x = 60 + slide(lt, O, 700)
            card(d, (x, 1160, x + W - 120, 1390), fill=NAVY)
            text(d, (x + 50, 1220), "ONSIDE KICK", M(28, 900), (170, 182, 200), "lm")
            text(d, (x + 50, 1315), "BEARS BALL. GAME OVER.", A(78), WHITE, "lm")

    elif sid == "stand":
        title(d, 180, [[("WHERE IT", "ink")], [("LEAVES THEM", ("box", NAVY))]], 120, a, dy)
        S = at("stand", "12-3") - 0.3
        if lt > S:
            x = 60 - slide(lt, S, 600)
            card(d, (x, 490, x + W - 120, 790), fill=NAVY)
            text(d, (x + 50, 550), "BEARS", M(30, 900), (255, 150, 110), "lm")
            punch(d, (x + 50, 680), "12-3", 170, lt, S, WHITE, "lm")
            pill(d, x + 520, 660, "PLAYOFFS CLINCHED", 34, fg=WHITE, bgc=ORANGE)
        P = at("stand", "8-7") - 0.3
        if lt > P:
            x = 60 + slide(lt, P, 600)
            card(d, (x, 850, x + W - 120, 1120), fill=WHITE, edge=GB)
            text(d, (x + 50, 905), "PACKERS", M(30, 900), GB, "lm")
            punch(d, (x + 50, 1020), "8-7", 150, lt, P, GB, "lm")
            text(d, (x + 400, 1020), "playoff hopes hurt", M(34, 800), GREY, "lm")
        L = at("stand", "Lions") - 0.4
        if lt > L:
            card(d, (180, 1180, W - 180, 1380), fill=WHITE, edge=ORANGE)
            text(d, (W // 2, 1230), "NEXT FOR CHICAGO", M(26, 900), GREY, "mm")
            punch(d, (W // 2, 1315), "vs LIONS", 80, lt, L, NAVY)

    elif sid == "take":
        y = 180 + dy
        card(d, (60, y, W - 60, y + 800), fill=NAVY)
        d.rounded_rectangle((60, y, 380, y + 120), 16, fill=ORANGE)
        text(d, (220, y + 60), "THE TAKE", A(70), WHITE, "mm")
        f = A(78)
        lines = [("CALEB: JUST 120 PASS YDS.", (170, 182, 200), at("take", "120")),
                 ("THEY STILL WON.", WHITE, at("take", "still")),
                 ("4 FOR 4 ON 4TH DOWN", WHITE, at("take", "4", 1)),
                 ("ISN'T LUCK.", WHITE, at("take", "luck")),
                 ("BUILT FOR JANUARY.", (255, 150, 110), at("take", "January"))]
        for i, (ln, col, st) in enumerate(lines):
            if lt > st - 0.25:
                text(d, (110, y + 220 + i * 110), ln, f, col, "lm")
        if lt > at("take", "January") - 0.3:
            for i, (lab, val) in enumerate((("4TH DOWNS", "4/4"), ("RECORD", "12-3"), ("FINAL", "21-19"))):
                cx = 220 + i * 320
                card(d, (cx - 140, 1080, cx + 140, 1320), fill=WHITE, edge=ORANGE)
                text(d, (cx + 8, 1130), lab, M(24, 900), GREY, "mm")
                punch(d, (cx + 8, 1230), val, 90, lt, at("take", "January") - 0.3 + i * 0.12, NAVY)

    elif sid == "outro":
        title(d, 180, [[("REAL SUPER BOWL", "ink")], [("CONTENDERS?", ("box", ORANGE))]], 120, a, dy)
        if lt > 0.4:
            pill(d, 250, 700, "YES", 70, fg=WHITE, bgc=NAVY, anchor="m")
            pill(d, W - 250, 700, "NOT YET", 70, fg=WHITE, bgc=ORANGE, anchor="m")
        if lt > 0.8:
            card(d, (140, 860, W - 140, 1160), fill=WHITE, edge=NAVY)
            text(d, (W // 2, 930), "BEARS 2026", M(30, 900), GREY, "mm")
            text(d, (W // 2, 1050), "12-3 · 4/4 ON 4TH", N(96), NAVY, "mm")
        if lt > at("outro", "Comment") - 0.2:
            text(d, (W // 2, 1300), "Comment below · Follow @sportssauce", M(32, 800), GREY, "mm")

    draw_credits(ImageDraw.Draw(img), sid)
