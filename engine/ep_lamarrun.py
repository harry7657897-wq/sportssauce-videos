"""Lamar Jackson debate — 'greatest running QB ever?' Debate format: light lavender bg in Ravens purple + gold, THE TAKE card."""
import os, json as _json
import ss2
import ep_fake3 as fk
HERE = os.path.dirname(os.path.abspath(__file__))
BG = (240, 237, 247); INK = (20, 14, 40); PURPLE = (36, 23, 115); GOLD = (158, 124, 12); WHITE = (255, 255, 255)
GREY = (98, 92, 118); SOFT = (226, 220, 244); RED = (200, 36, 52); LGOLD = (236, 196, 80)
ss2.set_theme(style="light", bg1=BG, bg2=BG, dots=(214, 208, 230), card=WHITE, acc=PURPLE,
              neg=RED, white=WHITE, grey=GREY, ink=INK, logo=INK, bar=PURPLE, handle=PURPLE,
              src=(116, 110, 134), credit_size=17, font_head=f"{HERE}/fonts/Anton.ttf", font_body=f"{HERE}/fonts/Montserrat.ttf",
              jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.22)
from ss2 import *
from cutouts import load_cut, nice_sticker as _ns
def nice_sticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return _ns(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); _ns(c, layer, x, y, shadow); img.paste(c, (0, 0), c)

NAME = "lamarrun"
DATE = ""
JERSEY = ""
SPEED = 1.2
SOURCE = "Sources: NFL.com · ESPN · CBS Sports · NBC Sports · Guinness World Records · StatMuse"
fk.FOCUS.update({"lamar_a": (0.45, 0.25), "lamar_b": (0.5, 0.35)})
polaroid, stamp, count = fk.polaroid, fk.stamp, fk.count
GAP = {"hook": 0.3, "season": 0.25, "twice": 0.25, "career": 0.3, "mvp": 0.25, "against": 0.3, "take": 0.35}

SCENES = [
    ("hook",
     "Is Lamar Jackson the greatest running quarterback in N F L history?",
     "Is Lamar Jackson the greatest running quarterback in NFL history?"),
    ("season",
     "In twenty nineteen he ran for one thousand two hundred six yards. The most ever by a quarterback in one season.",
     "In 2019 he ran for 1,206 yards. The most ever by a quarterback in one season."),
    ("twice",
     "Then he did it again. He's still the only quarterback with two thousand-yard rushing seasons.",
     "Then he did it again. He's still the only quarterback with two 1,000-yard rushing seasons."),
    ("career",
     "On Christmas Day twenty twenty-four, he passed Michael Vick's career record of six thousand one hundred nine rushing yards, in forty-one fewer games.",
     "On Christmas Day 2024, he passed Michael Vick's career record of 6,109 rushing yards, in 41 fewer games."),
    ("mvp",
     "And he's not just a runner. Two MVPs, and the twenty nineteen one was unanimous.",
     "And he's not just a runner. Two MVPs, and the 2019 one was unanimous."),
    ("against",
     "The case against? Vick changed the position first, and Cam Newton has a Super Bowl trip and an MVP too.",
     "The case against? Vick changed the position first, and Cam Newton has a Super Bowl trip and an MVP too."),
    ("take",
     "The take: it's Lamar, and it's not close. He owns the season record, the career record, and the hardware.",
     "The take: it's Lamar, and it's not close. He owns the season record, the career record, and the hardware."),
    ("outro",
     "So, Lamar, Vick or Cam? Comment below, and follow Sports Sauce.",
     "So, Lamar, Vick or Cam? Comment below, and follow Sports Sauce."),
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


CUES = [("hook", "tick", at("hook", "greatest")), ("hook", "boom", at("hook", "history")),
        ("season", "whoosh", 0.0), ("season", "boom", at("season", "1,206")), ("season", "tick", at("season", "most")),
        ("twice", "boom", at("twice", "only")), ("twice", "tick", at("twice", "two")),
        ("career", "riser", 0.0), ("career", "tick", at("career", "6,109")), ("career", "boom", at("career", "41")),
        ("mvp", "boom", at("mvp", "MVPs")), ("mvp", "tick", at("mvp", "unanimous")),
        ("against", "whoosh", 0.0), ("against", "tick", at("against", "Vick")), ("against", "tick", at("against", "Cam")),
        ("take", "boom", 0.15), ("take", "tick", at("take", "season")), ("take", "tick", at("take", "career")), ("take", "crowd", at("take", "hardware") - 0.2),
        ("outro", "tick", at("outro", "Lamar,"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["lamar_b"], "season": ["lamar_a"], "twice": [], "career": ["lamar_b"], "mvp": ["lamar_a"],
                "against": [], "take": ["lamar_b"], "outro": ["lamar_a"]}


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
    d.rounded_rectangle((box[0] + 10, box[1] + 12, box[2] + 10, box[3] + 12), r, fill=(206, 200, 222))
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        title(d, 200, [[("GREATEST", ("box", PURPLE))]], 130, a, dy)
        title(d, 365, [[("RUNNING QB", "ink")]], 130, a, dy)
        title(d, 530, [[("EVER?", GOLD)]], 130, a, dy)
        m = cut("lamar_b", 820)
        nice_sticker(img, m, W - m.width + 60 + slide(lt, 0.05, 500), 1560 - m.height, PURPLE); d = ImageDraw.Draw(img)
        if lt > 0.4:
            pill(d, 70, 1420, "Lamar Jackson", 40, fg=WHITE, bgc=INK)

    elif sid == "season":
        title(d, 200, [[("One ", "ink"), ("season.", ("box", PURPLE))]], 110, a, dy)
        polaroid(img, v, "lamar_a", 790, 1020, 440, 540, 5, prog, back((lt - 0.1) / 0.35)); d = ImageDraw.Draw(img)
        S = at("season", "1,206") - 0.3
        if lt > S:
            x0 = 60 - slide(lt, S, 600)
            card(d, (x0, 440, x0 + 600, 740), outline=PURPLE, width=7)
            text(d, (x0 + 36, 500), "QB RUSHING YARDS · 2019", M(26, 900), GREY, "lm")
            text(d, (x0 + 36, 640), f"{count(lt, S, 0.8, 1206):,}", A(140), PURPLE, "lm")
        R = at("season", "most") - 0.2
        if lt > R:
            stamp(img, "QB RECORD", 330, 860, lt, R, GOLD, 80, -6, fill=WHITE); d = ImageDraw.Draw(img)
        if lt > R + 0.4:
            x0 = 60 - slide(lt, R + 0.4, 600)
            card(d, (x0, 1000, x0 + 480, 1200), fill=SOFT, outline=INK, width=4)
            text(d, (x0 + 30, 1050), "OLD RECORD", M(24, 900), GREY, "lm")
            text(d, (x0 + 30, 1130), "VICK · 1,039 (2006)", M(34, 900), INK, "lm")

    elif sid == "twice":
        title(d, 200, [[("Then he ", "ink"), ("did it again.", ("box", INK))]], 96, a, dy)
        rows = [("2019", "1,206 YDS", at("twice", "again") - 0.3), ("2020", "1,005 YDS", at("twice", "again") + 0.2)]
        for i, (yr, val, st) in enumerate(rows):
            if lt < st: continue
            y = 440 + i * 250; x0 = 60 - slide(lt, st, 600)
            card(d, (x0, y, x0 + W - 120, y + 200), fill=WHITE, outline=PURPLE)
            text(d, (x0 + 40, y + 100), yr, A(96), GOLD, "lm")
            text(d, (x0 + W - 160, y + 100), val, A(96), PURPLE, "rm")
        O = at("twice", "only") - 0.2
        if lt > O:
            card(d, (60, 990, W - 60, 1330), fill=PURPLE, outline=PURPLE)
            text(d, (W // 2, 1060), "QBs WITH TWO 1,000-YARD", M(34, 900), LGOLD, "mm")
            text(d, (W // 2, 1110), "RUSHING SEASONS", M(34, 900), LGOLD, "mm")
            punch(d, (W // 2, 1235), "ONLY LAMAR", 120, lt, O, WHITE)

    elif sid == "career":
        title(d, 200, [[("The ", "ink"), ("career record.", ("box", PURPLE))]], 96, a, dy)
        m = cut("lamar_b", 640)
        nice_sticker(img, m, W - m.width + 120, 1560 - m.height, PURPLE); d = ImageDraw.Draw(img)
        V = at("career", "6,109") - 0.3
        if lt > V:
            x0 = 60 - slide(lt, V, 600)
            card(d, (x0, 400, x0 + 620, 640), outline=INK)
            text(d, (x0 + 36, 455), "VICK'S OLD QB RECORD", M(26, 900), GREY, "lm")
            text(d, (x0 + 36, 560), "6,109 YDS", A(110), INK, "lm")
        rows = [("VICK", "143 GAMES", INK, at("career", "41") - 0.5), ("LAMAR", "102 GAMES", PURPLE, at("career", "41") - 0.2)]
        for i, (who, val, col, st) in enumerate(rows):
            if lt < st: continue
            y = 700 + i * 230; x0 = 60 - slide(lt, st, 600)
            card(d, (x0, y, x0 + 560, y + 190), fill=col, outline=col)
            text(d, (x0 + 36, y + 55), who, M(30, 900), LGOLD, "lm")
            text(d, (x0 + 36, y + 130), val, A(84), WHITE, "lm")
        if lt > at("career", "41") + 0.4:
            pill(d, 70, 1180, "41 fewer games · Christmas 2024", 34, fg=WHITE, bgc=GOLD)

    elif sid == "mvp":
        title(d, 200, [[("Not just ", "ink"), ("a runner.", ("box", PURPLE))]], 100, a, dy)
        polaroid(img, v, "lamar_a", 300, 900, 440, 540, -5, prog, back((lt - 0.1) / 0.35)); d = ImageDraw.Draw(img)
        M2 = at("mvp", "MVPs") - 0.3
        if lt > M2:
            x0 = 560 + slide(lt, M2, 500)
            card(d, (x0, 560, x0 + 460, 900), fill=PURPLE, outline=PURPLE)
            text(d, (x0 + 230, 620), "NFL MVPs", M(32, 900), LGOLD, "mm")
            punch(d, (x0 + 230, 780), "2", 220, lt, M2, WHITE)
        U = at("mvp", "unanimous") - 0.2
        if lt > U:
            stamp(img, "2019: UNANIMOUS", W // 2, 1300, lt, U, GOLD, 78, -4, fill=WHITE)
        if lt > U + 0.3:
            pill(d, W // 2, 1440, "MVPs: 2019 · 2023", 36, fg=WHITE, bgc=INK, anchor="m")

    elif sid == "against":
        title(d, 200, [[("The case ", "ink"), ("against.", ("box", RED))]], 110, a, dy)
        rows = [("MICHAEL VICK", "Changed the position first", at("against", "Vick") - 0.3),
                ("CAM NEWTON", "MVP + a Super Bowl trip", at("against", "Cam") - 0.3)]
        for i, (who, why, st) in enumerate(rows):
            if lt < st: continue
            y = 460 + i * 300; x0 = 60 - slide(lt, st, 600)
            card(d, (x0, y, x0 + W - 120, y + 240), fill=WHITE, outline=INK)
            text(d, (x0 + 40, y + 85), who, A(84), INK, "lm")
            text(d, (x0 + 40, y + 180), why, M(34, 700), GREY, "lm")

    elif sid == "take":
        m = cut("lamar_b", 600)
        nice_sticker(img, m, W - m.width + 120, 1560 - m.height, GOLD); d = ImageDraw.Draw(img)
        y = 200 + dy
        card(d, (60, y, W - 60, y + 500), fill=PURPLE, outline=PURPLE)
        text(d, (110, y + 80), "THE TAKE:", A(96), LGOLD, "lm")
        for i, ln in enumerate(["IT'S LAMAR.", "AND IT'S NOT CLOSE."]):
            text(d, (110, y + 220 + i * 110), ln, A(90), WHITE, "lm")
        rows = [("SEASON RECORD", at("take", "season") - 0.2), ("CAREER RECORD", at("take", "career") - 0.2), ("2 MVPs", at("take", "hardware") - 0.2)]
        for i, (s, t0) in enumerate(rows):
            if lt < t0: continue
            pill(d, 70 - slide(lt, t0, 300), 790 + i * 120, s, 44, fg=WHITE if i == 2 else INK, bgc=GOLD if i == 2 else SOFT)

    elif sid == "outro":
        title(d, 200, [[("Best ", "ink"), ("running QB", ("box", PURPLE))], [("ever?", "ink")]], 110, a, dy)
        polaroid(img, v, "lamar_a", W // 2, 880, 500, 580, -4, prog, back((lt - 0.1) / 0.35)); d = ImageDraw.Draw(img)
        if lt > 0.6:
            pill(d, 210, 1280, "LAMAR", 46, fg=WHITE, bgc=PURPLE, anchor="m")
            pill(d, 540, 1280, "VICK", 46, fg=WHITE, bgc=INK, anchor="m")
            pill(d, 860, 1280, "CAM", 46, fg=WHITE, bgc=GOLD, anchor="m")
        if lt > at("outro", "Comment") - 0.2:
            text(d, (W // 2, 1400), "Comment below · Follow @sportssauce", M(32, 800), GREY, "mm")

    draw_credits(ImageDraw.Draw(img), sid)
