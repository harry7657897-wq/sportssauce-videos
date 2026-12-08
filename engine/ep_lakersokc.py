"""Lakers 117, Thunder 113 (Dec 6 2026, OKC) — news reaction: light warm cream bg in Lakers purple/gold + Thunder blue, revenge framing, THE TAKE card."""
import os, math, json as _json
import ss2
import ep_fake3 as fk
HERE = os.path.dirname(os.path.abspath(__file__))
BG = (250, 244, 228); INK = (30, 16, 48); PURPLE = (85, 37, 130); GOLD = (253, 185, 39); WHITE = (255, 255, 255)
GREY = (110, 98, 120); OKC = (0, 125, 195); ORANGE = (239, 59, 36); SOFT = (238, 228, 200)
RED = PURPLE
ss2.set_theme(style="light", bg1=BG, bg2=BG, dots=(236, 224, 192), card=WHITE, acc=RED,
              neg=RED, white=WHITE, grey=GREY, ink=INK, logo=PURPLE, bar=RED, handle=RED,
              src=(120, 108, 128), credit_size=17, font_head=f"{HERE}/fonts/Anton.ttf", font_body=f"{HERE}/fonts/Montserrat.ttf", jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.22)
from ss2 import *
from cutouts import load_cut, nice_sticker as _ns
def nice_sticker(img, layer, x, y, shadow):
    if x + layer.width <= 40 or x >= img.width - 40: return
    if img.mode == "RGBA": return _ns(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); _ns(c, layer, x, y, shadow); img.paste(c, (0, 0), c)

NAME = "lakersokc"
DATE = ""
JERSEY = ""
SPEED = 1.2
SOURCE = "Sources: AP via NBC LA · Bleacher Report · Yahoo Sports · ABC7"
fk.FOCUS.update({"sga_a": (0.6, 0.3), "l_lak": (0.5, 0.25), "reaves_b": (0.5, 0.3)})
polaroid, stamp, count = fk.polaroid, fk.stamp, fk.count

SCENES = [
    ("hook",
     "In May, Oklahoma City swept the Lakers out of the playoffs. On Sunday night, L A got its revenge.",
     "In May, Oklahoma City swept the Lakers out of the playoffs. On Sunday night, LA got its revenge."),
    ("score",
     "The Lakers won one seventeen to one thirteen in Oklahoma City, their first meeting since the sweep.",
     "The Lakers won 117 to 113 in Oklahoma City, their first meeting since the sweep."),
    ("reaves",
     "Austin Reaves scored twenty-six, and twelve of them came in the fourth quarter.",
     "Austin Reaves scored 26, and 12 of them came in the fourth quarter."),
    ("luka",
     "Luka Doncic added twenty-seven points, ten rebounds and eight assists.",
     "Luka Dončić added 27 points, 10 rebounds and 8 assists."),
    ("ending",
     "Then the wild finish. Shai missed a game-tying jumper with twenty-four seconds left, and Alex Caruso fumbled a wide-open breakaway with ten to go.",
     "Then the wild finish. Shai missed a game-tying jumper with 24 seconds left, and Alex Caruso fumbled a wide-open breakaway with 10 to go."),
    ("okc",
     "Now the Thunder are eleven and twelve. Chet Holmgren, Jalen Williams and Cason Wallace haven't played since October twenty-fifth.",
     "Now the Thunder are 11 and 12. Chet Holmgren, Jalen Williams and Cason Wallace haven't played since October 25."),
    ("take",
     "The take: don't bury O K C, three key players are out. The real story is L A: eighteen and five, with a win on the two-time M V P's floor.",
     "The take: don't bury OKC, three key players are out. The real story is LA: 18 and 5, with a win on the two-time MVP's floor."),
    ("outro",
     "So, are the Lakers a real title threat? Comment below, and follow Sports Sauce.",
     "So, are the Lakers a real title threat? Comment below, and follow Sports Sauce."),
]
GAP = {s[0]: 0.3 for s in SCENES}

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



CUES = [("hook", "tick", at("hook", "swept")), ("hook", "boom", at("hook", "revenge")),
        ("score", "whoosh", 0.0), ("score", "boom", at("score", "117")), ("score", "tick", at("score", "first")),
        ("reaves", "whoosh", 0.0), ("reaves", "boom", at("reaves", "26")), ("reaves", "tick", at("reaves", "12")),
        ("luka", "whoosh", 0.0), ("luka", "tick", at("luka", "27")), ("luka", "tick", at("luka", "10")), ("luka", "tick", at("luka", "8")),
        ("ending", "riser", at("ending", "Shai") - 0.3), ("ending", "tick", at("ending", "24")), ("ending", "tick", at("ending", "fumbled")), ("ending", "boom", at("ending", "10")),
        ("okc", "whoosh", 0.0), ("okc", "boom", at("okc", "11")), ("okc", "tick", at("okc", "Holmgren")),
        ("take", "boom", 0.15), ("take", "tick", at("take", "18")),
        ("outro", "tick", at("outro", "Lakers"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["l_b", "sga_a"], "score": [], "reaves": ["reaves_a"], "luka": ["l_b"], "ending": ["sga_a"],
                "okc": [], "take": ["reaves_a"], "outro": ["l_lak"]}


def credit_line(sid): return ""


def draw_credits(d, sid):
    names = []
    for s in SCENE_PHOTOS.get(sid, []):
        c = PHOTO_CREDITS.get(s)
        if c and c not in names: names.append(c)
    if not names: return
    text(d, (W // 2, H - 100), "Photos: " + " · ".join(names) + ", via Wikimedia Commons", M(17, 600), ss2.TH["src"], "mm")


def cut(slot, height):
    return load_cut(f"{HERE}/photos_{NAME}/_{slot}_cut.png", height)


def title(d, y, lines, size, a=1.0, dy=0):
    f = A(size)
    for line in lines:
        x = 80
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
    d.rounded_rectangle((box[0] + 10, box[1] + 12, box[2] + 10, box[3] + 12), r, fill=(226, 212, 176))
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)




def scoreboard(d, y, lt, S):
    card(d, (60, y, W - 60, y + 360), fill=INK, outline=INK)
    text(d, (W // 2, y + 50), "FINAL · IN OKLAHOMA CITY", M(26, 800), (200, 190, 215), "mm")
    text(d, (250, y + 125), "LAKERS", M(42, 900), GOLD, "mm"); text(d, (W - 250, y + 125), "THUNDER", M(42, 900), (120, 190, 240), "mm")
    if lt > S:
        punch(d, (250, y + 250), "117", 160, lt, S, WHITE)
        punch(d, (W - 250, y + 250), "113", 160, lt, S + 0.15, (175, 175, 185))
        text(d, (W // 2, y + 250), "–", A(120), (130, 120, 140), "mm")


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        # May: swept (left, blue) -> Sunday: revenge (purple)
        title(d, 220, [[("MAY: ", "ink"), ("SWEPT.", ("box", OKC))]], 120, a, dy)
        polaroid(img, v, "sga_a", 300, 760, 400, 440, -5, prog, back((lt - 0.1) / 0.35)); d = ImageDraw.Draw(img)
        if lt > 0.5:
            pill(d, 110, 1040, "THUNDER 4 · LAKERS 0", 34, fg=WHITE, bgc=OKC)
        R = at("hook", "revenge") - 0.35
        m = cut("l_b", 1000)
        if lt > at("hook", "Sunday") - 0.3:
            nice_sticker(img, m, W - m.width + 40 + slide(lt, at("hook", "Sunday") - 0.3, 500), 1560 - m.height, GOLD); d = ImageDraw.Draw(img)
        if lt > R:
            title(d, 1180, [[("SUNDAY:", "ink")], [("REVENGE.", ("box", PURPLE))]], 120, 1.0, 0)

    elif sid == "score":
        title(d, 220, [[("The ", "ink"), ("rematch.", ("box", PURPLE))]], 120, a, dy)
        y = 480 + slide(lt, 0.1, -200)
        scoreboard(d, y, lt, at("score", "117") - 0.2)
        F = at("score", "first") - 0.25
        if lt > F:
            y2 = 950 + slide(lt, F, 300)
            card(d, (60, y2, W - 60, y2 + 300), fill=WHITE, outline=GOLD, width=8)
            text(d, (W // 2, y2 + 70), "FIRST MEETING SINCE", M(36, 900), GREY, "mm")
            punch(d, (W // 2, y2 + 185), "THE SWEEP", 120, lt, F, PURPLE)

    elif sid == "reaves":
        title(d, 220, [[("Reaves ", "ink"), ("closed.", ("box", PURPLE))]], 120, a, dy)
        m = cut("reaves_a", 1000)
        nice_sticker(img, m, W - m.width + 110 + slide(lt, 0.05, 500), 1490 - m.height, GOLD); d = ImageDraw.Draw(img)
        S = at("reaves", "26") - 0.3
        if lt > S:
            xx = 70 - slide(lt, S, 500)
            card(d, (xx, 520, xx + 440, 800), outline=PURPLE)
            text(d, (xx + 30, 570), "POINTS", M(30, 800), GREY, "lm")
            punch(d, (xx + 30, 690), "26", 150, lt, S, PURPLE, anchor="lm")
        T = at("reaves", "12") - 0.3
        if lt > T:
            xx = 70 - slide(lt, T, 500)
            card(d, (xx, 860, xx + 440, 1180), fill=GOLD, outline=INK)
            text(d, (xx + 30, 910), "IN THE 4TH QTR", M(30, 900), INK, "lm")
            punch(d, (xx + 30, 1040), "12", 150, lt, T, INK, anchor="lm")

    elif sid == "luka":
        title(d, 220, [[("Luka ", "ink"), ("filled it up.", ("box", GOLD))]], 110, a, dy)
        m = cut("l_b", 1180)
        nice_sticker(img, m, -40 - slide(lt, 0.05, 500), 1560 - m.height, PURPLE); d = ImageDraw.Draw(img)
        rows = [("POINTS", "27", PURPLE, at("luka", "27") - 0.3), ("REBOUNDS", "10", INK, at("luka", "10") - 0.3),
                ("ASSISTS", "8", INK, at("luka", "8") - 0.3)]
        for i, (lab, val, col, st) in enumerate(rows):
            if lt < st: continue
            y = 520 + i * 250; xx = W - 460 + slide(lt, st, 500)
            card(d, (xx, y, xx + 400, y + 210), outline=col)
            text(d, (xx + 30, y + 50), lab, M(28, 800), GREY, "lm")
            punch(d, (xx + 30, y + 140), val, 120, lt, st, col, anchor="lm")

    elif sid == "ending":
        title(d, 220, [[("The ", "ink"), ("wild finish.", ("box", ORANGE))]], 110, a, dy)
        polaroid(img, v, "sga_a", W // 2, 700, 520, 400, 3, prog, back((lt - 0.1) / 0.35)); d = ImageDraw.Draw(img)
        S = at("ending", "24") - 0.3
        if lt > S:
            y = 1000 + slide(lt, S, 300)
            card(d, (60, y, W - 60, y + 180), outline=OKC)
            punch(d, (190, y + 90), ":24", 90, lt, S, OKC)
            text(d, (330, y + 65), "SHAI MISSES THE", M(34, 900), INK, "lm")
            text(d, (330, y + 118), "GAME-TYING JUMPER", M(34, 900), INK, "lm")
        T = at("ending", "Caruso") - 0.2
        if lt > T:
            y = 1210 + slide(lt, T, 300)
            card(d, (60, y, W - 60, y + 180), outline=ORANGE)
            punch(d, (190, y + 90), ":10", 90, lt, T, ORANGE)
            text(d, (330, y + 65), "CARUSO FUMBLES AN", M(34, 900), INK, "lm")
            text(d, (330, y + 118), "OPEN BREAKAWAY", M(34, 900), INK, "lm")
        stamp(img, "TURNOVER!", W // 2 + 160, 900, lt, at("ending", "10") - 0.1, ORANGE, 70, -6, fill=WHITE)

    elif sid == "okc":
        title(d, 220, [[("OKC is ", "ink"), ("below .500.", ("box", OKC))]], 110, a, dy)
        S = at("okc", "11") - 0.3
        y = 480 + slide(lt, 0.1, -200)
        card(d, (60, y, W - 60, y + 330), fill=WHITE, outline=OKC, width=8)
        text(d, (W // 2, y + 60), "THUNDER RECORD", M(34, 900), GREY, "mm")
        if lt > S: punch(d, (W // 2, y + 200), "11-12", 170, lt, S, OKC)
        T = at("okc", "Holmgren") - 0.3
        if lt > T:
            text(d, (W // 2, 900), "OUT SINCE OCT. 25", M(36, 900), INK, "mm")
            for i, nm in enumerate(["CHET HOLMGREN", "JALEN WILLIAMS", "CASON WALLACE"]):
                st = T + i * 0.35
                if lt < st: continue
                yy = 960 + i * 150; xx = 120 + slide(lt, st, -600)
                d.rounded_rectangle((xx, yy, W - 120 + (xx - 120), yy + 120), 22, fill=INK)
                text(d, (W // 2 + (xx - 120), yy + 60), nm, A(64), WHITE, "mm")

    elif sid == "take":
        m = cut("reaves_a", 640)
        nice_sticker(img, m, W - m.width + 60, 1490 - m.height, GOLD); d = ImageDraw.Draw(img)
        y = 220 + dy
        card(d, (60, y, W - 60, y + 600), fill=PURPLE, outline=PURPLE)
        text(d, (110, y + 80), "THE TAKE:", A(96), GOLD, "lm")
        f = A(68)
        for i, ln in enumerate(["DON'T BURY OKC.", "THE REAL STORY IS LA:", "18-5, WITH A WIN ON", "THE 2X MVP'S FLOOR."]):
            text(d, (110, y + 200 + i * 95), ln, f, WHITE, "lm")
        rows = [("OKC: 3 KEY PLAYERS OUT", 1.0, OKC), ("LAKERS: 18-5", at("take", "18") - 0.2, GOLD)]
        for i, (s, t0, col) in enumerate(rows):
            if lt < t0: continue
            pill(d, 70 - slide(lt, t0, 300), 900 + i * 130, s, 44, fg=WHITE if col == OKC else INK, bgc=col)

    elif sid == "outro":
        title(d, 220, [[("Title ", "ink"), ("threat?", ("box", PURPLE))]], 120, a, dy)
        polaroid(img, v, "l_lak", W // 2, 800, 500, 560, -4, prog, back((lt - 0.1) / 0.35)); d = ImageDraw.Draw(img)
        if lt > 0.6:
            pill(d, 300, 1200, "FOR REAL", 48, fg=INK, bgc=GOLD, anchor="m")
            pill(d, 780, 1200, "NOT YET", 48, fg=WHITE, bgc=PURPLE, anchor="m")
        if lt > at("outro", "Comment") - 0.2:
            text(d, (W // 2, 1340), "Comment below · Follow @sportssauce", M(32, 800), GREY, "mm")

    draw_credits(ImageDraw.Draw(img), sid)
