"""Peyton Manning 2013: 4 stats that sound fake — cream editorial, Broncos orange + navy, AI voice, ends with a take."""
import os, math, json as _json
import ss2
import ep_rodman2 as ed
HERE = os.path.dirname(os.path.abspath(__file__))
CREAM = (246, 240, 230); INK = (20, 24, 34); ORANGE = (240, 90, 30); NAVY = (0, 34, 68)
GREY = (118, 112, 104); WHITE = (255, 255, 255); PALE = (236, 226, 210); SEA = (0, 120, 92); PATS = (176, 183, 188)
ss2.set_theme(style="light", bg1=CREAM, bg2=CREAM, dots=(226, 214, 196), card=WHITE, acc=ORANGE,
              neg=ORANGE, white=WHITE, grey=GREY, ink=INK, logo=ORANGE, bar=NAVY, handle=INK,
              src=(140, 130, 116), credit_size=17, jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.2,
              font_head=f"{HERE}/fonts/Poppins-ExtraBold.ttf", font_body=f"{HERE}/fonts/Poppins-SemiBold.ttf")
from ss2 import *
from PIL import ImageFilter

NAME = "peyton13"
DATE = ""
JERSEY = ""
SPEED = 1.08
SOURCE = "Sources: NFL.com · Fox Sports · CBS · StatMuse · Wikipedia"
title, card = ed.title, ed.card
from cutouts import load_cut, nice_sticker
GAP = {"hook": 0.3, "one": 0.3, "two": 0.35, "three": 0.35, "four": 0.35, "twist": 0.35, "take": 0.35}

SCENES = [
    ("hook",
     "Peyton Manning's twenty thirteen season sounds fake. Every stat here is real.",
     "Peyton Manning's 2013 season sounds fake. Every stat here is real."),
    ("one",
     "Game one, against the defending champion Ravens: seven touchdown passes. That tied the NFL single-game record.",
     "Game 1, against the defending champion Ravens: 7 touchdown passes. That tied the NFL single-game record."),
    ("two",
     "Five thousand four hundred seventy-seven passing yards. Drew Brees's record was five thousand four hundred seventy-six. He broke it by one yard.",
     "5,477 passing yards. Drew Brees's record was 5,476. He broke it by 1 yard."),
    ("three",
     "Fifty-five touchdown passes. Still the NFL record. Nobody has thrown more than fifty since.",
     "55 touchdown passes. Still the NFL record. Nobody has thrown more than 50 since."),
    ("four",
     "His Broncos scored six hundred six points, the most ever. The two thousand seven Patriots are next, with five hundred eighty-nine.",
     "His Broncos scored 606 points, the most ever. The 2007 Patriots are next, with 589."),
    ("twist",
     "And then, the Super Bowl. Seattle won it, forty-three to eight.",
     "And then, the Super Bowl. Seattle won it, 43 to 8."),
    ("take",
     "The take: it's still the greatest regular season a quarterback has ever had. A record fifth MVP, and records that still stand. One bad night doesn't erase that.",
     "The take: it's still the greatest regular season a quarterback has ever had. A record 5th MVP, and records that still stand. One bad night doesn't erase that."),
    ("outro",
     "Greatest QB season ever, or does the Super Bowl ruin it? Tell us below, and follow Sports Sauce.",
     "Greatest QB season ever, or does the Super Bowl ruin it? Tell us below, and follow Sports Sauce."),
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


CUES = [("hook", "tick", at("hook", "fake")), ("hook", "boom", at("hook", "real")),
        ("one", "tick", at("one", "Ravens")), ("one", "boom", at("one", "7")), ("one", "tick", at("one", "tied")),
        ("two", "riser", 0.0), ("two", "boom", at("two", "5,477")), ("two", "tick", at("two", "5,476")), ("two", "boom", at("two", "1", 2)),
        ("three", "boom", at("three", "55")), ("three", "tick", at("three", "Nobody")),
        ("four", "boom", at("four", "606")), ("four", "tick", at("four", "589")),
        ("twist", "riser", 0.0), ("twist", "boom", at("twist", "43")),
        ("take", "boom", at("take", "greatest")), ("take", "tick", at("take", "MVP")), ("take", "tick", at("take", "stand")),
        ("outro", "tick", at("outro", "Greatest")), ("outro", "tick", at("outro", "below"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["peyton_a"], "one": [], "two": [], "three": ["peyton_a"], "four": [],
                "twist": [], "take": ["peyton_a"], "outro": ["peyton_a"]}


def credit_line(sid):
    return ""


def draw_credits(d, sid):
    if not SCENE_PHOTOS.get(sid): return
    full = "Photo: Peyton Manning (retired) by " + PHOTO_CREDITS["peyton_a"] + ", via Wikimedia Commons"
    text(d, (W // 2, H - 100), full, M(17, 600), ss2.TH["src"], "mm")


def polaroid(img, v, slot, cx, cy, w, h, rot, prog, appear=1.0, caption=None):
    if appear <= 0: return
    ph = v.photos.ken(slot, (w, h), prog, focus=(0.5, 0.28), zoom=(1.0, 1.08))
    pad, bot = 20, 70
    fr = Image.new("RGBA", (w + pad * 2, h + pad + bot), (255, 255, 255, 255))
    fr.paste(ph, (pad, pad))
    if caption:
        fd = ImageDraw.Draw(fr); fd.text((fr.width // 2, h + pad + bot // 2), caption, font=M(30, 700), fill=INK, anchor="mm")
    tape = Image.new("RGBA", (130, 40), (236, 222, 180, 210)).rotate(-8, expand=True)
    fr.alpha_composite(tape, ((fr.width - tape.width) // 2, 0))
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


def count(lt, start, dur, target):
    if lt < start: return 0
    return int(round(target * ease((lt - start) / dur)))


def cut(slot, h):
    return load_cut(f"{HERE}/photos_{NAME}/_{slot}_cut.png", h)


def nsticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return nice_sticker(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); nice_sticker(c, layer, x, y, shadow); img.paste(c, (0, 0), c)


def football(d, cx, cy, r, on):
    col = (122, 62, 30) if on else PALE
    d.ellipse((cx - r, cy - int(r * 0.62), cx + r, cy + int(r * 0.62)), fill=col)
    if on:
        d.line((cx - r * 0.45, cy, cx + r * 0.45, cy), fill=WHITE, width=3)
        for k in range(-2, 3):
            x = cx + k * r * 0.18; d.line((x, cy - 6, x, cy + 6), fill=WHITE, width=2)


def header(d, n):
    # progress squares top-right + "FACT n/4" ribbon — a different header from earlier fake-stat videos
    y = 225
    d.polygon([(0, y), (360, y), (330, y + 44), (360, y + 88), (0, y + 88)], fill=NAVY)
    text(d, (60, y + 46), f"FACT {n}/4", A(54), WHITE, "lm")
    for i in range(4):
        x = W - 70 - (3 - i) * 58
        d.rounded_rectangle((x - 22, y + 24, x + 22, y + 68), 8, fill=ORANGE if i < n else PALE)
    text(d, (60, y + 140), "2013 · Denver Broncos", M(36, 700), GREY, "lm")


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        title(d, 230, [[("Peyton's 2013", "ink")], [("season sounds", "ink")], [("FAKE.", ("box", ORANGE))]], 96, a, dy)
        b = cut("peyton_a", 900)
        k = min(1.0, back((lt - 0.1) / 0.45)); y = 1460 - b.height + int((1 - k) * 700) + 60
        nsticker(img, b, W - b.width + 40, y, NAVY); d = ImageDraw.Draw(img)
        if lt > at("hook", "Every") - 0.2:
            pill(d, 60, 1290, "4 stats · all real", 40, fg=WHITE, bgc=NAVY)
        stamp(img, "REAL", 240, 1080, lt, at("hook", "real") - 0.15, ORANGE, 90, -9, fill=WHITE)

    elif sid == "one":
        header(d, 1)
        st = at("one", "Ravens") - 0.3
        if lt > st:
            kk = back((lt - st) / 0.3); x0 = 60 + int((1 - min(1, kk)) * -700)
            card(d, (x0, 450, x0 + W - 120, 640), fill=NAVY, outline=NAVY)
            text(d, (x0 + 40, 500), "SEASON OPENER", M(28, 700), (190, 200, 220), "lm")
            text(d, (x0 + 40, 580), "vs defending champs", M(38, 800), WHITE, "lm")
            text(d, (x0 + W - 160, 545), "49-27", A(90), ORANGE, "rm")
        s7 = at("one", "7") - 0.3
        if lt > s7:
            n = min(7, int((lt - s7) / 0.16) + 1)
            card(d, (60, 690, W - 60, 1040))
            text(d, (100, 740), "TOUCHDOWN PASSES", M(30, 700), GREY, "lm")
            for j in range(7):
                cx = 140 + j * 133; cy = 830
                football(d, cx, cy, 52, j < n)
            punch(d, (W // 2, 960), f"{n} TDs", 110, lt, s7, ORANGE)
        stamp(img, "TIED NFL RECORD", W // 2, 1210, lt, at("one", "tied") - 0.1, ORANGE, 70, -5, fill=WHITE)

    elif sid == "two":
        header(d, 2)
        s1 = at("two", "5,477") - 0.4
        if lt > s1:
            kk = back((lt - s1) / 0.3); x0 = 60 + int((1 - min(1, kk)) * 700)
            card(d, (x0, 450, W - 60, 700), fill=(255, 240, 228))
            text(d, (x0 + 40, 500), "MANNING · 2013", M(30, 700), ORANGE, "lm")
            text(d, (x0 + 40, 610), f"{count(lt, s1, 1.0, 5477):,}", A(150), INK, "lm")
            text(d, (W - 100, 620), "yds", M(40, 800), GREY, "rm")
        s2 = at("two", "5,476") - 0.4
        if lt > s2:
            kk = back((lt - s2) / 0.3); x0 = 60 + int((1 - min(1, kk)) * -700)
            card(d, (x0, 730, W - 60, 980))
            text(d, (x0 + 40, 780), "OLD RECORD · BREES 2011", M(30, 700), GREY, "lm")
            text(d, (x0 + 40, 890), f"{count(lt, s2, 1.0, 5476):,}", A(150), (150, 140, 128), "lm")
            text(d, (W - 100, 900), "yds", M(40, 800), GREY, "rm")
        g = at("two", "1", 2) - 0.3
        if lt > g:
            stamp(img, "+1 YARD", W // 2, 1180, lt, g, ORANGE, 110, -6, fill=WHITE)

    elif sid == "three":
        header(d, 3)
        s = at("three", "55") - 0.3
        b = cut("peyton_a", 560)
        k = min(1.0, back(lt / 0.4)); y = 1480 - b.height + int((1 - k) * 700) + 40
        nsticker(img, b, W - b.width + 60, y, ORANGE); d = ImageDraw.Draw(img)
        if lt > -1:
            punch(d, (60, 560), str(count(lt, max(s, 0), 0.8, 55)), 260, lt, max(s, 0), ORANGE, anchor="lm")
            text(d, (450, 520), "TD PASSES", A(64), INK, "lm"); text(d, (450, 600), "NFL RECORD", M(34, 800), GREY, "lm")
        rows = [("Manning · 2013", 55, ORANGE), ("Mahomes · 2018", 50, PATS), ("Brady · 2007", 50, PATS)]
        st = at("three", "Nobody") - 0.4
        if lt > st:
            for i, (nm, n, col) in enumerate(rows):
                t0 = st + i * 0.15
                if lt < t0: continue
                y0 = 740 + i * 120
                bw = int(560 * ease((lt - t0) / 0.4) * n / 55)
                text(d, (60, y0), nm, M(28, 700), INK, "lm")
                d.rounded_rectangle((60, y0 + 26, 60 + max(bw, 30), y0 + 86), 12, fill=col)
                text(d, (60 + max(bw, 30) - 16, y0 + 56), str(n), A(44), WHITE, "rm")

    elif sid == "four":
        header(d, 4)
        s = at("four", "606") - 0.3
        if lt > s:
            punch(d, (W // 2, 620), str(count(lt, s, 0.9, 606)), 300, lt, s, NAVY)
            text(d, (W // 2, 800), "POINTS IN ONE SEASON", M(40, 800), ORANGE, "mm")
        st = at("four", "589") - 0.4
        if lt > st:
            rows = [("2013 BRONCOS", 606, ORANGE), ("2007 PATRIOTS", 589, PATS)]
            for i, (nm, n, col) in enumerate(rows):
                t0 = st + i * 0.15
                if lt < t0: continue
                y0 = 900 + i * 150
                card(d, (60, y0, W - 60, y0 + 130))
                text(d, (100, y0 + 40), nm, M(26, 700), GREY, "lm")
                bw = int(620 * ease((lt - t0) / 0.5) * n / 606)
                d.rounded_rectangle((100, y0 + 66, 100 + max(bw, 30), y0 + 106), 10, fill=col)
                text(d, (W - 100, y0 + 86), str(n), A(56), INK, "rm")
            stamp(img, "NFL RECORD", 780, 1360, lt, st + 0.6, NAVY, 60, 6, fill=WHITE)

    elif sid == "twist":
        d.rectangle((0, 200, W, 1440), fill=NAVY)
        text(d, (W // 2, 360), "BUT THEN…", A(110), WHITE, "mm")
        s = at("twist", "Super") - 0.3
        if lt > s:
            kk = back((lt - s) / 0.3); y0 = 520 + int((1 - min(1, kk)) * 500)
            d.rounded_rectangle((80, y0, W - 80, y0 + 520), 28, fill=(10, 18, 30), outline=ORANGE, width=6)
            text(d, (W // 2, y0 + 70), "SUPER BOWL XLVIII · FINAL", M(32, 800), (190, 200, 220), "mm")
            g = at("twist", "43") - 0.3
            sea = count(lt, g, 0.8, 43) if lt > g else 0
            den = count(lt, g, 0.8, 8) if lt > g else 0
            text(d, (300, y0 + 200), "SEATTLE", M(36, 800), (140, 220, 190), "mm")
            text(d, (W - 300, y0 + 200), "DENVER", M(36, 800), ORANGE, "mm")
            text(d, (300, y0 + 350), str(sea), A(200), WHITE, "mm")
            text(d, (W - 300, y0 + 350), str(den), A(200), (150, 160, 175), "mm")
        stamp(img, "WAIT, WHAT?", W // 2, 1200, lt, at("twist", "43") + 0.5, ORANGE, 80, -6, fill=WHITE)

    elif sid == "take":
        d.rectangle((0, 200, W, H - 200), fill=ORANGE)
        d.rounded_rectangle((60, 250, 520, 350), 20, fill=NAVY)
        text(d, (290, 302), "THE TAKE:", A(64), WHITE, "mm")
        f = A(78)
        lines = ["Still the GREATEST", "regular season", "a QB has", "ever had."]
        g0 = at("take", "greatest") - 0.4
        for i, s in enumerate(lines):
            st = g0 + i * 0.12
            if lt < st: continue
            k = min(1.0, ease((lt - st) / 0.25))
            text(d, (60 - int((1 - k) * 80), 430 + i * 100), s, f, WHITE if i else NAVY, "lm")
        items = [("5th", "MVP · record", at("take", "MVP") - 0.3), ("55", "TD passes · record", at("take", "stand") - 0.5),
                 ("606", "points · record", at("take", "stand") - 0.3)]
        for i, (big, small, st) in enumerate(items):
            if lt < st: continue
            k = back((lt - st) / 0.3); y = 860 + i * 150; x0 = 60 + int((1 - min(1, k)) * 600)
            d.rounded_rectangle((x0, y, x0 + 560, y + 130), 20, fill=WHITE)
            text(d, (x0 + 30, y + 65), big, A(70), ORANGE, "lm")
            text(d, (x0 + 200, y + 65), small, M(30, 700), INK, "lm")
        b = cut("peyton_a", 640)
        nsticker(img, b, W - b.width + 80, H - 200 - b.height, NAVY)

    elif sid == "outro":
        title(d, 230, [[("Greatest QB", "ink")], [("season ever?", ("box", ORANGE))]], 100, a, dy)
        polaroid(img, v, "peyton_a", 320, 830, 400, 480, -5, prog, back(lt / 0.35), caption="2013 Peyton")
        rows = [("7 TDs in game 1", ORANGE), ("5,477 yds, +1", NAVY), ("55 TDs · 606 pts", ORANGE), ("SB: lost 43-8", INK)]
        for i, (s, col) in enumerate(rows):
            st = 0.4 + i * 0.2
            if lt < st: continue
            k = back((lt - st) / 0.3); y = 560 + i * 160; x0 = 600 + int((1 - min(1, k)) * 500)
            card(d, (x0, y, W - 40, y + 130))
            d.ellipse((x0 + 18, y + 32, x0 + 84, y + 98), fill=col)
            text(d, (x0 + 51, y + 65), str(i + 1), A(38), WHITE, "mm")
            text(d, (x0 + 96, y + 65), s, M(25, 800), INK, "lm")
        if lt > at("outro", "follow") - 0.2:
            text(d, (W // 2, 1290), "Comment below · Follow @sportssauce", M(32, 700), GREY, "mm")

    draw_credits(ImageDraw.Draw(img), sid)
