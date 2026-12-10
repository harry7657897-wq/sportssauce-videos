"""Kawhi Leonard debate — 'Greatest one-season stint ever?' (he's back in Toronto).
Debate format: light warm blush bg in Raptors red/black + championship gold accent, Anton, rim-bounce graphic,
postseason points bar chart, 2019 -> 2026 timeline, THE TAKE card."""
import os, json as _json
import ss2
import ep_fake3 as fk
HERE = os.path.dirname(os.path.abspath(__file__))
BG = (248, 241, 236); INK = (20, 18, 20); RED = (206, 17, 65); GOLD = (184, 148, 72); WHITE = (255, 255, 255)
GREY = (112, 104, 104); SOFT = (250, 226, 230); CREAM = (255, 249, 238)
ss2.set_theme(style="light", bg1=BG, bg2=BG, dots=(232, 218, 212), card=WHITE, acc=RED,
              neg=RED, white=WHITE, grey=GREY, ink=INK, logo=INK, bar=RED, handle=RED,
              src=(128, 118, 116), credit_size=17, font_head=f"{HERE}/fonts/Anton.ttf", font_body=f"{HERE}/fonts/Montserrat.ttf",
              jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.22)
from ss2 import *
from cutouts import load_cut, nice_sticker as _ns
def nice_sticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return _ns(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); _ns(c, layer, x, y, shadow); img.paste(c, (0, 0), c)

NAME = "kawhi19"
DATE = ""
JERSEY = ""
SPEED = 1.27
SOURCE = "Sources: ESPN · AP · NBA.com · Basketball-Reference · CBS Sports · The Ringer"
fk.FOCUS.update({"kawhi_b": (0.55, 0.3), "kawhi_a": (0.5, 0.3)})
polaroid, stamp, count = fk.polaroid, fk.stamp, fk.count
GAP = {"hook": 0.3, "shot": 0.3, "points": 0.3, "finals": 0.3, "gone": 0.25, "back": 0.3, "take": 0.35}

SCENES = [
    ("hook",
     "Kawhi Leonard is back in Toronto. So was his twenty nineteen run the greatest one-season stint in N B A history?",
     "Kawhi Leonard is back in Toronto. So was his 2019 run the greatest one-season stint in NBA history?"),
    ("shot",
     "Start with the shot. Game seven against Philly, tied at ninety. It bounced four times, then dropped. The first Game seven buzzer-beater in N B A history.",
     "Start with the shot. Game 7 against Philly, tied at 90. It bounced four times, then dropped. The first Game 7 buzzer-beater in NBA history."),
    ("points",
     "He scored seven hundred thirty-two points that postseason. Only Michael Jordan and LeBron James have ever scored more in one playoff run.",
     "He scored 732 points that postseason. Only Michael Jordan and LeBron James have ever scored more in one playoff run."),
    ("finals",
     "Then he beat the Warriors in six, won Finals M V P, and became the first player to win it in both conferences.",
     "Then he beat the Warriors in six, won Finals MVP, and became the first player to win it in both conferences."),
    ("gone",
     "It's still Toronto's only title. And that summer, he left for the Clippers.",
     "It's still Toronto's only title. And that summer, he left for the Clippers."),
    ("back",
     "Seven years later, the Raptors traded for him again.",
     "7 years later, the Raptors traded for him again."),
    ("take",
     "The take: it's the best one-and-done run ever. One season, one ring, and a shot nobody had ever hit.",
     "The take: it's the best one-and-done run ever. One season, one ring, and a shot nobody had ever hit."),
    ("outro",
     "Greatest one-year run ever, or can you name a better one? Comment below, and follow Sports Sauce.",
     "Greatest one-year run ever, or can you name a better one? Comment below, and follow Sports Sauce."),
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


CUES = [("hook", "whoosh", 0.0), ("hook", "boom", at("hook", "greatest")),
        ("shot", "tick", at("shot", "90.")), ("shot", "tick", at("shot", "bounced")), ("shot", "boom", at("shot", "dropped")),
        ("shot", "crowd", at("shot", "first") - 0.1),
        ("points", "riser", 0.0), ("points", "boom", at("points", "732")), ("points", "tick", at("points", "Jordan")), ("points", "tick", at("points", "LeBron")),
        ("finals", "whoosh", 0.0), ("finals", "boom", at("finals", "MVP")), ("finals", "tick", at("finals", "both")),
        ("gone", "tick", at("gone", "only")), ("gone", "whoosh", at("gone", "left")),
        ("back", "boom", at("back", "7")), ("back", "tick", at("back", "again")),
        ("take", "boom", 0.15), ("take", "tick", at("take", "ring")), ("take", "crowd", at("take", "nobody") - 0.2),
        ("outro", "tick", at("outro", "Greatest"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["kawhi_a"], "shot": [], "points": ["kawhi_a"], "finals": ["kawhi_b"], "gone": [],
                "back": ["kawhi_a"], "take": ["kawhi_a"], "outro": ["kawhi_b"]}


def credit_line(sid): return ""


def draw_credits(d, sid):
    names = []
    for s in SCENE_PHOTOS.get(sid, []):
        c = PHOTO_CREDITS.get(s)
        if c and c not in names: names.append(c)
    if not names: return
    text(d, (W // 2, H - 100), "Photo: " + " · ".join(names) + ", via Wikimedia Commons (2019)", M(17, 600), ss2.TH["src"], "mm")


def cut(slot, height):
    return load_cut(f"{HERE}/photos_{NAME}/_{slot}_cut2.png", height)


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


def card(d, box, r=22, fill=WHITE, outline=INK, width=5):
    d.rounded_rectangle((box[0] + 12, box[1] + 12, box[2] + 12, box[3] + 12), r, fill=(226, 210, 204))
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        title(d, 210, [[("KAWHI'S ", "ink"), ("BACK", ("box", RED))]], 132, a, dy)
        title(d, 375, [[("IN TORONTO.", "ink")]], 132, a, dy)
        m = cut("kawhi_a", 1000)
        nice_sticker(img, m, W - m.width + 260 + slide(lt, 0.05, 500), 1560 - m.height, RED); d = ImageDraw.Draw(img)
        G = at("hook", "greatest") - 0.25
        if lt > G:
            x0 = 60 - slide(lt, G, 600)
            card(d, (x0, 600, x0 + 560, 900), fill=INK, outline=INK)
            text(d, (x0 + 34, 660), "THE 2019 RUN:", M(30, 900), GOLD, "lm")
            text(d, (x0 + 34, 760), "GREATEST", A(84), WHITE, "lm")
            text(d, (x0 + 34, 850), "ONE-YEAR STINT EVER?", M(30, 900), WHITE, "lm")
        if lt > 0.4:
            pill(d, 70, 1440, "Kawhi Leonard · 2019 Raptors", 36, fg=WHITE, bgc=RED)

    elif sid == "shot":
        title(d, 210, [[("THE ", "ink"), ("SHOT.", ("box", INK))]], 120, a, dy)
        text(d, (80, 400), "Game 7 · East semis vs 76ers · tied 90-90", M(32, 800), GREY, "lm")
        # rim graphic: four bounce dots then the drop
        cx, cy = W // 2, 860
        d.rounded_rectangle((cx - 300, 560, cx + 300, 600), 8, fill=(200, 196, 196))      # backboard edge
        d.line((cx, 600, cx, 700), fill=(200, 196, 196), width=12)
        d.ellipse((cx - 190, cy - 40, cx + 190, cy + 40), outline=RED, width=14)          # rim
        for k in range(8):                                                                  # net
            x1 = cx - 170 + k * 48
            d.line((x1, cy + 30, cx - 110 + k * 31, cy + 230), fill=(210, 206, 206), width=4)
        B = at("shot", "bounced") - 0.2
        pts = [(cx - 150, cy - 70), (cx - 60, cy - 150), (cx + 130, cy - 100), (cx + 30, cy - 120)]
        for i, (px, py) in enumerate(pts):
            t0 = B + i * 0.35
            if lt < t0: continue
            r = 30
            d.ellipse((px - r, py - r, px + r, py + r), fill=(232, 120, 40), outline=INK, width=4)
            text(d, (px, py), str(i + 1), A(36), WHITE, "mm")
        if lt > B:
            n = min(4, int((lt - B) / 0.35) + 1)
            text(d, (cx, 1160), f"BOUNCE {n}", A(70), INK, "mm")
        D = at("shot", "dropped") - 0.15
        if lt > D:
            punch(d, (cx, cy + 120), "GOOD", 110, lt, D, RED)
        F = at("shot", "first") - 0.2
        if lt > F:
            stamp(img, "1ST GAME 7 BUZZER-BEATER EVER", W // 2, 1300, lt, F, RED, 58, -3, fill=WHITE)

    elif sid == "points":
        title(d, 210, [[("MOST POINTS,", "ink")], [("ONE ", "ink"), ("POSTSEASON", ("box", RED))]], 104, a, dy)
        rows = [("MICHAEL JORDAN", "1992", 759, INK, at("points", "Jordan") - 0.3),
                ("LEBRON JAMES", "2018", 748, INK, at("points", "LeBron") - 0.3),
                ("KAWHI LEONARD", "2019", 732, RED, at("points", "732") - 0.3)]
        for i, (nm, yr, val, col, st) in enumerate(rows):
            if lt < st: continue
            y = 590 + i * 220
            text(d, (80, y), f"{i + 1}. {nm}", M(36, 900), col, "lm")
            text(d, (W - 80, y), yr, M(30, 700), GREY, "rm")
            wmax = W - 160
            wv = int(wmax * (val / 759) * ease((lt - st) / 0.6))
            d.rounded_rectangle((80, y + 40, 80 + max(wv, 20), y + 140), 14, fill=col)
            text(d, (100, y + 90), str(count(lt, st, 0.6, val)), A(70), WHITE if col == INK else CREAM, "lm")
        if lt > at("points", "Only") - 0.2:
            pill(d, 80, 1290, "No. 3 all-time — still, through 2026", 34, fg=WHITE, bgc=GOLD)

    elif sid == "finals":
        title(d, 210, [[("THE ", "ink"), ("FINALS.", ("box", GOLD))]], 120, a, dy)
        polaroid(img, v, "kawhi_b", 300, 900, 440, 600, -5, prog, back((lt - 0.05) / 0.35)); d = ImageDraw.Draw(img)
        S = at("finals", "Warriors") - 0.3
        if lt > S:
            x0 = 580 + slide(lt, S, 500)
            card(d, (x0, 470, x0 + 440, 700), outline=RED)
            text(d, (x0 + 30, 520), "VS. WARRIORS", M(27, 900), GREY, "lm")
            text(d, (x0 + 30, 620), "WON 4-2", A(90), RED, "lm")
        Mv = at("finals", "MVP") - 0.3
        if lt > Mv:
            x0 = 580 + slide(lt, Mv, 500)
            card(d, (x0, 750, x0 + 440, 980), fill=INK, outline=INK)
            text(d, (x0 + 30, 800), "FINALS MVP", M(27, 900), GOLD, "lm")
            text(d, (x0 + 30, 900), "2ND ONE", A(90), WHITE, "lm")
        C = at("finals", "both") - 0.3
        if lt > C:
            x0 = 580 + slide(lt, C, 500)
            card(d, (x0, 1030, x0 + 440, 1300), fill=GOLD, outline=GOLD)
            text(d, (x0 + 30, 1080), "FIRST EVER IN", M(27, 900), WHITE, "lm")
            text(d, (x0 + 30, 1165), "BOTH", A(84), WHITE, "lm")
            text(d, (x0 + 30, 1250), "CONFERENCES", M(32, 900), WHITE, "lm")
            text(d, (x0 + 30, 1345), "2014 Spurs · 2019 Raptors", M(24, 700), GREY, "lm")

    elif sid == "gone":
        title(d, 210, [[("ONE ", "ink"), ("SEASON.", ("box", RED))]], 120, a, dy)
        O = at("gone", "only") - 0.3
        if lt > O:
            card(d, (60, 470, W - 60, 800), fill=WHITE, outline=GOLD, width=7)
            text(d, (W // 2, 540), "RAPTORS NBA TITLES", M(32, 900), GREY, "mm")
            punch(d, (W // 2, 680), "1", 190, lt, O, GOLD)
        L = at("gone", "left") - 0.3
        if lt > L:
            # timeline: 2018 arrive -> 2019 title -> July 2019 leaves
            y = 1000
            d.line((120, y, W - 120, y), fill=INK, width=8)
            marks = [(160, "2018", "ARRIVES"), (W // 2, "JUNE 2019", "CHAMPION"), (W - 160, "SUMMER '19", "LEAVES FOR LA")]
            for i, (x, a1, b1) in enumerate(marks):
                t0 = L + i * 0.25
                if lt < t0: continue
                col = RED if i == 2 else (GOLD if i == 1 else INK)
                d.ellipse((x - 26, y - 26, x + 26, y + 26), fill=col)
                text(d, (x, y - 80), a1, M(30, 900), col, "mm")
                text(d, (x, y + 75), b1, M(26, 800), GREY, "mm")

    elif sid == "back":
        m = cut("kawhi_a", 980)
        nice_sticker(img, m, -260 - slide(lt, 0.05, 500), 1560 - m.height, GOLD); d = ImageDraw.Draw(img)
        S = at("back", "7") - 0.25
        if lt > S:
            x0 = W - 520 + slide(lt, S, 500)
            card(d, (x0, 260, x0 + 460, 700), fill=INK, outline=INK)
            punch(d, (x0 + 230, 430), "7", 230, lt, S, GOLD)
            text(d, (x0 + 230, 620), "YEARS LATER", M(34, 900), WHITE, "mm")
        T = at("back", "traded") - 0.25
        if lt > T:
            x0 = W - 520 + slide(lt, T, 500)
            card(d, (x0, 760, x0 + 460, 1060), fill=WHITE, outline=RED)
            text(d, (x0 + 30, 820), "SEPT. 2026", M(28, 900), GREY, "lm")
            text(d, (x0 + 30, 910), "TRADED", A(80), RED, "lm")
            text(d, (x0 + 30, 1000), "BACK TO TORONTO", M(30, 900), INK, "lm")

    elif sid == "take":
        m = cut("kawhi_a", 760)
        nice_sticker(img, m, W - m.width + 230, 1560 - m.height, RED); d = ImageDraw.Draw(img)
        y = 210 + dy
        card(d, (60, y, W - 60, y + 560), fill=INK, outline=INK)
        text(d, (110, y + 80), "THE TAKE:", A(96), GOLD, "lm")
        for i, ln in enumerate(["BEST ONE-AND-DONE", "RUN IN NBA", "HISTORY."]):
            text(d, (110, y + 210 + i * 100), ln, A(80), WHITE if i < 2 else (255, 120, 140), "lm")
        rows = [("1 SEASON", at("take", "season,") - 0.2), ("1 RING", at("take", "ring") - 0.2), ("1 SHOT NOBODY HAD HIT", at("take", "shot") - 0.2)]
        for i, (s, t0) in enumerate(rows):
            if lt < t0: continue
            pill(d, 70 - slide(lt, t0, 300), 860 + i * 120, s, 44, fg=WHITE if i == 2 else INK, bgc=RED if i == 2 else (236, 222, 200))

    elif sid == "outro":
        title(d, 210, [[("GREATEST ", "ink"), ("EVER", ("box", RED))], [("OR NAME A BETTER ONE", "ink")]], 92, a, dy)
        polaroid(img, v, "kawhi_b", W // 2, 860, 500, 620, 4, prog, back((lt - 0.1) / 0.35)); d = ImageDraw.Draw(img)
        if lt > 0.6:
            pill(d, 300, 1290, "GREATEST", 48, fg=WHITE, bgc=RED, anchor="m")
            pill(d, 780, 1290, "NAME ONE", 48, fg=WHITE, bgc=INK, anchor="m")
        if lt > at("outro", "Comment") - 0.2:
            text(d, (W // 2, 1420), "Comment below · Follow @sportssauce", M(32, 800), GREY, "mm")

    draw_credits(ImageDraw.Draw(img), sid)
