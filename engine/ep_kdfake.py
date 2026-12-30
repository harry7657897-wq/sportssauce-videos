"""Kevin Durant: 4 stats that sound fake — cream editorial, Team USA navy/red + medal gold,
left-edge star rail 'FAKE? n/4' header, medal drop scene, AI voice, ends with a take. Typography + B&W polaroids."""
import os, json as _json
import ss2
import ep_rodman2 as ed
HERE = os.path.dirname(os.path.abspath(__file__))
CREAM = (248, 243, 234); INK = (14, 22, 44); NAVY = (12, 35, 82); RED = (191, 13, 52); GOLD = (214, 166, 44)
GOLD2 = (246, 210, 110); GREY = (120, 116, 106); WHITE = (255, 255, 255); PALE = (226, 220, 206); SKY = (226, 234, 246)
ss2.set_theme(style="light", bg1=CREAM, bg2=CREAM, dots=(226, 218, 202), card=WHITE, acc=NAVY,
              neg=NAVY, white=WHITE, grey=GREY, ink=INK, logo=RED, bar=RED, handle=INK,
              src=(140, 130, 116), credit_size=17, jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.2,
              font_head=f"{HERE}/fonts/Poppins-ExtraBold.ttf", font_body=f"{HERE}/fonts/Poppins-SemiBold.ttf")
from ss2 import *
from PIL import ImageFilter

NAME = "kdfake"
DATE = ""
JERSEY = ""
SPEED = 1.2
SOURCE = "Sources: NBA.com · Guinness World Records · CBS · Bleacher Report · On3 · StatMuse"
title, card = ed.title, ed.card
GAP = {"hook": 0.3, "one": 0.35, "two": 0.35, "three": 0.35, "four": 0.35, "take": 0.35}

SCENES = [
    ("hook",
     "Kevin Durant's resume sounds made up. All four of these are real.",
     "Kevin Durant's résumé sounds made up. All 4 of these are real."),
    ("one",
     "At twenty-one years old, he won the N B A scoring title. Thirty point one points a game. Nobody younger has ever done it.",
     "At 21 years old, he won the NBA scoring title. 30.1 points a game. Nobody younger has ever done it."),
    ("two",
     "Then he did it again. And again. Four scoring titles in five seasons, plus the MVP in twenty fourteen.",
     "Then he did it again. And again. 4 scoring titles in 5 seasons, plus the MVP in 2014."),
    ("three",
     "With Golden State, he won two straight titles. And two straight Finals MVPs. Back to back, twenty seventeen and twenty eighteen.",
     "With Golden State, he won 2 straight titles. And 2 straight Finals MVPs. Back-to-back, 2017 and 2018."),
    ("four",
     "Four Olympic gold medals. No men's basketball player had ever won four. And he passed Lisa Leslie's four hundred eighty-eight points to become America's all-time Olympic scoring leader, man or woman.",
     "4 Olympic gold medals. No men's basketball player had ever won 4. And he passed Lisa Leslie's 488 points to become America's all-time Olympic scoring leader, man or woman."),
    ("take",
     "The take: Kevin Durant is the greatest men's Olympic basketball player ever. Four golds, and more points than any American.",
     "The take: Kevin Durant is the greatest men's Olympic basketball player ever. 4 golds, and more points than any American."),
    ("outro",
     "Who's better in a Team U S A jersey? Tell us below, and follow Sports Sauce.",
     "Who's better in a Team USA jersey? Tell us below, and follow Sports Sauce."),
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


CUES = [("hook", "tick", at("hook", "made")), ("hook", "boom", at("hook", "real")),
        ("one", "boom", 0.05), ("one", "tick", at("one", "30.1")), ("one", "boom", at("one", "Nobody")),
        ("two", "tick", at("two", "again.")), ("two", "tick", at("two", "again.", 2)), ("two", "boom", at("two", "4")),
        ("two", "tick", at("two", "MVP")),
        ("three", "whoosh", 0.05), ("three", "tick", at("three", "titles.")), ("three", "boom", at("three", "Back-to-back")),
        ("four", "riser", 0.0), ("four", "boom", at("four", "Olympic")), ("four", "tick", at("four", "ever")),
        ("four", "boom", at("four", "all-time")),
        ("take", "boom", at("take", "greatest")), ("take", "crowd", at("take", "golds,")),
        ("outro", "tick", at("outro", "better")), ("outro", "tick", at("outro", "below"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["kd"], "one": ["kd"], "two": [], "three": ["kd"], "four": [], "take": ["kd"], "outro": ["kd"]}


def draw_credits(d, sid):
    slots = SCENE_PHOTOS.get(sid, [])
    if not slots: return
    full = f"Photo: {PHOTO_CREDITS[slots[0]]}, via Wikimedia Commons"
    text(d, (W // 2, H - 100), full, M(18, 600), ss2.TH["src"], "mm")


FOCUS = {"kd": (0.6, 0.42)}


def polaroid(img, v, slot, cx, cy, w, h, rot, prog, appear=1.0, caption=None, tape=RED):
    if appear <= 0: return
    ph = v.photos.ken(slot, (w, h), prog, focus=FOCUS.get(slot, (0.5, 0.4)), zoom=(1.0, 1.08))
    pad, bot = 18, 64
    fr = Image.new("RGBA", (w + pad * 2, h + pad + bot), (255, 255, 255, 255))
    fr.paste(ph, (pad, pad))
    if caption:
        fd = ImageDraw.Draw(fr); fd.text((fr.width // 2, h + pad + bot // 2), caption, font=M(28, 700), fill=INK, anchor="mm")
    tp = Image.new("RGBA", (120, 36), tape + (200,)).rotate(-6, expand=True)
    fr.alpha_composite(tp, ((fr.width - tp.width) // 2, 0))
    sc = 0.85 + 0.15 * min(1.0, appear)
    fr = fr.resize((int(fr.width * sc), int(fr.height * sc)))
    fr = fr.rotate(rot, expand=True, resample=Image.BICUBIC)
    sh = Image.new("RGBA", fr.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 70), (0, 0), fr.split()[3])
    sh = sh.filter(ImageFilter.GaussianBlur(10))
    x, y = cx - fr.width // 2, cy - fr.height // 2
    img.paste(sh, (x + 10, y + 14), sh); img.paste(fr, (x, y), fr)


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


def star(d, cx, cy, r, col):
    import math
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.42
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=col)


def header(d, n, label):
    # navy band with 'FAKE? n/4' + 4 stars filling in, label beneath in red
    y = 225
    d.rounded_rectangle((60, y, 470, y + 84), 16, fill=NAVY)
    text(d, (90, y + 44), f"FAKE?  {n}/4", A(50), WHITE, "lm")
    for i in range(4):
        star(d, 545 + i * 120, y + 42, 42, RED if i < n else PALE)
    text(d, (60, y + 135), "NOPE. " + label.upper(), M(30, 800), RED, "lm")


def medal(d, cx, cy, r, k, year, city):
    if k <= 0: return
    rr = int(r * (0.55 + 0.45 * k))
    # ribbon
    d.polygon([(cx - rr * 0.55, cy - rr * 2.0), (cx - rr * 0.05, cy - rr * 2.0), (cx + rr * 0.25, cy - rr * 0.8), (cx - rr * 0.25, cy - rr * 0.8)], fill=NAVY)
    d.polygon([(cx + rr * 0.05, cy - rr * 2.0), (cx + rr * 0.55, cy - rr * 2.0), (cx + rr * 0.25, cy - rr * 0.8), (cx - rr * 0.25, cy - rr * 0.8)], fill=RED)
    d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=GOLD, outline=(160, 118, 20), width=6)
    d.ellipse((cx - rr + 16, cy - rr + 16, cx + rr - 16, cy + rr - 16), outline=GOLD2, width=4)
    text(d, (cx, cy - 8), year, A(max(1, int(48 * k))), WHITE, "mm")
    text(d, (cx, cy + rr + 36), city, M(max(1, int(28 * k)), 800), INK, "mm")


def count(lt, start, dur, target):
    if lt < start: return 0
    return int(round(target * ease((lt - start) / dur)))


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        title(d, 220, [[("KD's résumé", "ink")], [("sounds", "ink")], [("MADE UP.", ("box", RED))]], 100, a, dy)
        polaroid(img, v, "kd", 700, 1000, 520, 480, 5, prog, back((lt - 0.1) / 0.4), caption="Kevin Durant")
        d = ImageDraw.Draw(img)
        if lt > at("hook", "4") - 0.2:
            pill(d, 70, 640, "4 stats · all real", 40, fg=WHITE, bgc=NAVY)
        stamp(img, "100% REAL", 300, 1330, lt, at("hook", "real") - 0.15, RED, 80, -7, fill=WHITE)

    elif sid == "one":
        header(d, 1, "youngest scoring champ ever")
        n = count(lt, 0.1, 0.9, 21)
        punch(d, (60, 560), str(n), 300, lt, 0.1, NAVY, anchor="lm")
        text(d, (60, 740), "YEARS OLD", A(64), INK, "lm")
        text(d, (60, 800), "2009-10 · SCORING TITLE", M(30, 800), GREY, "lm")
        polaroid(img, v, "kd", 820, 600, 300, 320, 6, prog, back(lt / 0.35), caption="KD")
        d = ImageDraw.Draw(img)
        s1 = at("one", "30.1") - 0.3
        if lt > s1:
            k = min(1.0, ease((lt - s1) / 0.6))
            card(d, (60, 880, W - 60, 1080), fill=WHITE)
            text(d, (95, 925), "POINTS PER GAME", M(26, 800), GREY, "lm")
            bw = int((W - 220) * k)
            d.rounded_rectangle((95, 965, 95 + max(bw, 30), 1045), 16, fill=RED)
            text(d, (95 + max(bw, 30) - 20, 1005), f"{30.1 * k:.1f}", A(54), WHITE, "rm")
        s2 = at("one", "Nobody") - 0.25
        if lt > s2:
            d.rounded_rectangle((60, 1130, W - 60, 1420), 28, fill=NAVY)
            text(d, (W // 2, 1215), "NOBODY YOUNGER", A(80), GOLD2, "mm")
            text(d, (W // 2, 1320), "21 years, 197 days old", M(40, 800), WHITE, "mm")

    elif sid == "two":
        header(d, 2, "4 scoring titles in 5 years")
        yrs = [("2010", True), ("2011", True), ("2012", True), ("2013", False), ("2014", True)]
        starts = [0.15, at("two", "again.") - 0.2, at("two", "again.", 2) - 0.2, at("two", "4") - 0.2, at("two", "4") + 0.1]
        for i, (yr, won) in enumerate(yrs):
            st = starts[i]
            if lt < st: continue
            k = min(1.0, back((lt - st) / 0.3))
            x = 60 + i * 194; y = 470 + int((1 - k) * 120)
            fill = NAVY if won else WHITE
            d.rounded_rectangle((x, y, x + 180, y + 300), 22, fill=fill, outline=INK, width=4)
            text(d, (x + 90, y + 60), yr, A(52), WHITE if won else PALE, "mm")
            if won:
                cx = x + 90; cy = y + 175
                d.polygon([(cx - 55, cy + 40), (cx - 60, cy - 30), (cx - 28, cy), (cx, cy - 45), (cx + 28, cy), (cx + 60, cy - 30), (cx + 55, cy + 40)], fill=GOLD)
                text(d, (x + 90, y + 260), "PTS LEADER", M(20, 800), GOLD2, "mm")
            else:
                text(d, (x + 90, y + 175), "—", A(70), PALE, "mm")
        s4 = at("two", "4") - 0.1
        if lt > s4:
            n = count(lt, s4, 0.5, 4)
            text(d, (60, 900), f"{n} OF 5", A(170), RED, "lm")
            text(d, (620, 870), "SEASONS", M(36, 800), INK, "lm")
            text(d, (620, 925), "2009-10 TO 2013-14", M(28, 800), GREY, "lm")
        s5 = at("two", "MVP") - 0.25
        if lt > s5:
            k = min(1.0, back((lt - s5) / 0.35))
            cx, cy = W // 2, 1260; r = int(150 * (0.6 + 0.4 * k))
            d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=GOLD, outline=NAVY, width=8)
            d.ellipse((cx - r + 22, cy - r + 22, cx + r - 22, cy + r - 22), outline=WHITE, width=4)
            text(d, (cx, cy - 25), "MVP", A(int(80 * k) + 1), NAVY, "mm")
            text(d, (cx, cy + 50), "2014", M(int(40 * k) + 1, 800), NAVY, "mm")

    elif sid == "three":
        header(d, 3, "2 titles, 2 finals MVPs")
        polaroid(img, v, "kd", 290, 900, 380, 440, -5, prog, back(lt / 0.35), caption="2x Finals MVP")
        d = ImageDraw.Draw(img)
        for i, yr in enumerate(["2017", "2018"]):
            st = 0.3 if i == 0 else at("three", "titles.") - 0.3
            if lt < st: continue
            k = min(1.0, back((lt - st) / 0.35))
            x = 560 + int((1 - k) * 400); y = 470 + i * 360
            d.rounded_rectangle((x, y, W - 60, y + 320), 26, fill=WHITE, outline=INK, width=4)
            d.rectangle((x + 2, y + 2, x + 26, y + 318), fill=RED if i else NAVY)
            text(d, (x + 60, y + 70), yr, A(80), INK, "lm")
            on = lt > at("three", "Finals") - 0.2
            for j, lab in enumerate(["TITLE", "FINALS MVP"]):
                yy = y + 160 + j * 90
                c = GOLD if (j == 0 or on) else PALE
                d.ellipse((x + 60, yy - 30, x + 120, yy + 30), fill=c)
                if j == 0 or on:
                    d.line((x + 75, yy, x + 87, yy + 14, x + 107, yy - 14), fill=WHITE, width=7)
                text(d, (x + 140, yy), lab, M(34, 800), INK, "lm")
        s2 = at("three", "Back-to-back") - 0.25
        if lt > s2:
            d.rounded_rectangle((60, 1250, W - 60, 1430), 28, fill=NAVY)
            text(d, (W // 2, 1340), "BACK-TO-BACK FINALS MVP", A(58), GOLD2, "mm")

    elif sid == "four":
        header(d, 4, "most olympic golds, men's hoops")
        games = [("2012", "LONDON"), ("2016", "RIO"), ("2020", "TOKYO"), ("2024", "PARIS")]
        s0 = at("four", "Olympic") - 0.4
        for i, (yr, city) in enumerate(games):
            st = s0 + i * 0.25
            if lt < st: continue
            k = min(1.0, back((lt - st) / 0.35))
            medal(d, 175 + i * 243, 640 - int((1 - k) * 150), 100, k, yr, city)
        s1 = at("four", "ever") - 0.4
        if lt > s1:
            stamp(img, "FIRST EVER", W // 2, 905, lt, s1, RED, 70, -4, fill=WHITE)
            d = ImageDraw.Draw(img)
        s2 = at("four", "Leslie's") - 0.3
        if lt > s2:
            card(d, (60, 1000, W - 60, 1440), fill=WHITE)
            text(d, (95, 1050), "MOST U.S. OLYMPIC POINTS", M(28, 800), GREY, "lm")
            rows = [("KEVIN DURANT", 500, NAVY, "500+", at("four", "America's") - 0.3), ("LISA LESLIE", 488, RED, "488", s2 + 0.2)]
            for i, (nm, val, col, lab, st) in enumerate(rows):
                if lt < st: continue
                k = ease(min(1.0, (lt - st) / 0.6))
                y = 1100 + i * 160
                text(d, (95, y + 20), nm, M(28, 800), INK, "lm")
                bw = int((W - 240) * val / 520 * k)
                d.rounded_rectangle((95, y + 50, 95 + max(bw, 30), y + 130), 16, fill=col)
                text(d, (95 + max(bw, 30) - 18, y + 90), lab, A(48), WHITE, "rm")
            if lt > at("four", "man") - 0.2:
                pill(d, 600, 1035, "MEN OR WOMEN", 30, fg=WHITE, bgc=RED)

    elif sid == "take":
        d.rectangle((0, 200, W, 1470), fill=NAVY)
        for i in range(7):
            d.rectangle((0, 1180 + i * 42, W, 1180 + i * 42 + 21), fill=RED if i % 2 == 0 else WHITE)
        d.rounded_rectangle((60, 250, 520, 350), 20, fill=RED)
        text(d, (290, 302), "THE TAKE:", A(64), WHITE, "mm")
        lines = [("The greatest", WHITE), ("men's Olympic", WHITE), ("hooper", GOLD2), ("EVER.", GOLD2)]
        g0 = at("take", "greatest") - 0.5
        for i, (s, col) in enumerate(lines):
            st = 0.15 if i == 0 else g0 + (i - 1) * 0.15
            if lt < st: continue
            k = min(1.0, ease((lt - st) / 0.25))
            text(d, (60 - int((1 - k) * 80), 430 + i * 100), s, A(86), col, "lm")
        chips = [("4 GOLDS", at("take", "golds,") - 0.3), ("NO. 1 IN U.S.", at("take", "points") - 0.3)]
        for i, (s, s0) in enumerate(chips):
            if lt < s0: continue
            k = min(1.0, back((lt - s0) / 0.3))
            y = 880 + i * 145; x = 60 - int((1 - k) * 500)
            d.rounded_rectangle((x, y, x + 440, y + 115), 20, fill=WHITE)
            text(d, (x + 220, y + 60), s, A(58), NAVY if i == 0 else RED, "mm")
        polaroid(img, v, "kd", 790, 990, 300, 340, 6, prog, back(lt / 0.35), caption="KD")
        d = ImageDraw.Draw(img)

    elif sid == "outro":
        title(d, 220, [[("Better in a", "ink")], [("TEAM USA", ("box", NAVY))], [("jersey?", "ink")]], 100, a, dy)
        polaroid(img, v, "kd", 300, 960, 380, 440, -6, prog, back(lt / 0.35), caption="KD")
        rows = [("Champ at 21", NAVY), ("4 titles in 5 yrs", RED), ("2x Finals MVP", NAVY), ("4 Olympic golds", GOLD)]
        for i, (s, col) in enumerate(rows):
            st = 0.4 + i * 0.18
            if lt < st: continue
            k = back((lt - st) / 0.3); y = 690 + i * 150; x0 = 560 + int((1 - min(1, k)) * 400)
            card(d, (x0, y, W - 40, y + 125))
            d.rectangle((x0 + 2, y + 2, x0 + 22, y + 123), fill=col)
            text(d, (x0 + 40, y + 62), s, M(30, 800), INK, "lm")
        if lt > at("outro", "below") - 0.2:
            text(d, (W // 2, 1360), "Comment below · Follow @sportssauce", M(32, 700), GREY, "mm")

    draw_credits(ImageDraw.Draw(img), sid)
