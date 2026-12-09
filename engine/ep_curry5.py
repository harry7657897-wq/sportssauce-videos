"""Steph Curry: 4 stats that sound fake — cream editorial, Warriors royal blue + gold, progress-dot header, AI voice, ends with a take."""
import os, math, json as _json
import ss2
import ep_rodman2 as ed
HERE = os.path.dirname(os.path.abspath(__file__))
CREAM = (245, 240, 228); INK = (18, 22, 34); BLUE = (29, 66, 138); GOLD = (255, 190, 30)
GREY = (118, 114, 104); WHITE = (255, 255, 255); PALE = (228, 222, 206); NETS = (40, 40, 40); SKY = (214, 226, 246)
ss2.set_theme(style="light", bg1=CREAM, bg2=CREAM, dots=(222, 214, 196), card=WHITE, acc=BLUE,
              neg=BLUE, white=WHITE, grey=GREY, ink=INK, logo=GOLD, bar=INK, handle=INK,
              src=(140, 130, 116), credit_size=17, jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.2,
              font_head=f"{HERE}/fonts/Poppins-ExtraBold.ttf", font_body=f"{HERE}/fonts/Poppins-SemiBold.ttf")
from ss2 import *
from PIL import ImageFilter

NAME = "curry5"
DATE = ""
JERSEY = ""
SPEED = 1.15
SOURCE = "Sources: Basketball-Reference · StatMuse · NBA.com · CBS Sports · SI"
title, card = ed.title, ed.card
from cutouts import load_cut, nice_sticker
GAP = {"hook": 0.3, "one": 0.3, "two": 0.35, "three": 0.35, "four": 0.35, "take": 0.35}

SCENES = [
    ("hook",
     "Steph Curry's numbers sound fake. Here are four that are one hundred percent real.",
     "Steph Curry's numbers sound fake. Here are 4 that are 100% real."),
    ("one",
     "Four hundred two threes, in one season. That was twenty fifteen, sixteen. Nobody else has ever made even three hundred eighty.",
     "402 threes, in one season. That was 2015-16. Nobody else has ever made even 380."),
    ("two",
     "Two hundred sixty-eight straight games with at least one three. The streak ran from December twenty eighteen, to December twenty twenty-three.",
     "268 straight games with at least one three. The streak ran from December 2018, to December 2023."),
    ("three",
     "In twenty sixteen, he got all one hundred thirty-one first-place votes. He's still the only unanimous MVP in NBA history.",
     "In 2016, he got all 131 first-place votes. He's still the only unanimous MVP in NBA history."),
    ("four",
     "And in March twenty twenty-five, he became the first player ever to make four thousand career threes.",
     "And in March 2025, he became the first player ever to make 4,000 career threes."),
    ("take",
     "The take: four hundred two is the most unbreakable record in basketball. Last season's leader made two hundred seventy-three. That's one hundred twenty-nine short.",
     "The take: 402 is the most unbreakable record in basketball. Last season's leader made 273. That's 129 short."),
    ("outro",
     "Will anyone ever make four hundred three? Tell us below, and follow Sports Sauce.",
     "Will anyone ever make 403? Tell us below, and follow Sports Sauce."),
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


CUES = [("hook", "tick", at("hook", "fake")), ("hook", "boom", at("hook", "100%")),
        ("one", "boom", 0.05), ("one", "tick", at("one", "2015-16")), ("one", "boom", at("one", "380")),
        ("two", "riser", 0.0), ("two", "boom", at("two", "straight")), ("two", "tick", at("two", "December")),
        ("two", "tick", at("two", "December", 2)),
        ("three", "tick", at("three", "131")), ("three", "crowd", at("three", "unanimous")),
        ("four", "riser", 0.0), ("four", "boom", at("four", "4,000")),
        ("take", "boom", at("take", "unbreakable")), ("take", "tick", at("take", "273")), ("take", "boom", at("take", "129")),
        ("outro", "tick", at("outro", "403")), ("outro", "tick", at("outro", "below"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["curry"], "one": ["curry", "harden_bkn"], "two": [], "three": ["curry"],
                "four": ["curry"], "take": ["curry"], "outro": ["curry"]}
WHO = {"curry": "Stephen Curry", "harden_bkn": "James Harden"}


def credit_line(sid):
    return ""


def draw_credits(d, sid):
    slots = SCENE_PHOTOS.get(sid, [])
    if not slots: return
    if len(slots) > 1:
        full = "Photos: " + " · ".join(f"{WHO[s]}: {PHOTO_CREDITS[s]}" for s in slots) + ", via Wikimedia Commons"
    else:
        full = f"Photo: {PHOTO_CREDITS[slots[0]]}, via Wikimedia Commons"
    text(d, (W // 2, H - 100), full, M(18 if len(full) < 90 else 16, 600), ss2.TH["src"], "mm")


FOCUS = {"curry": (0.45, 0.3), "harden_bkn": (0.5, 0.35)}
def polaroid(img, v, slot, cx, cy, w, h, rot, prog, appear=1.0, caption=None):
    if appear <= 0: return
    ph = v.photos.ken(slot, (w, h), prog, focus=FOCUS.get(slot, (0.5, 0.4)), zoom=(1.0, 1.08))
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


def header(d, n, label):
    # progress dots (1 of 4) + small label: different from Rice's "STAT #n" tag
    y = 250
    for i in range(4):
        x = 70 + i * 70
        on = i < n
        d.ellipse((x, y, x + 46, y + 46), fill=BLUE if on else PALE)
        if i == n - 1:
            d.ellipse((x - 6, y - 6, x + 52, y + 52), outline=GOLD, width=5)
        text(d, (x + 23, y + 23), str(i + 1), M(24, 800), WHITE if on else GREY, "mm")
    text(d, (370, y + 23), label, M(34, 800), INK, "lm")


def ball(d, cx, cy, r, col):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col)


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        title(d, 230, [[("Steph Curry's", "ink")], [("numbers sound", "ink")], [("FAKE.", ("box", BLUE))]], 96, a, dy)
        b = cut("curry", 900)
        k = min(1.0, back((lt - 0.1) / 0.45)); y = 1470 - b.height + int((1 - k) * 700)
        nsticker(img, b, W - b.width + 60, y, GOLD); d = ImageDraw.Draw(img)
        if lt > at("hook", "4") - 0.2:
            pill(d, 60, 640, "4 stats · all real", 40, fg=WHITE, bgc=INK)
        stamp(img, "100% REAL", 270, 1150, lt, at("hook", "100%") - 0.15, BLUE, 80, 8, fill=WHITE)

    elif sid == "one":
        header(d, 1, "threes in ONE season")
        st = 0.1
        n = count(lt, st, 1.0, 402)
        punch(d, (W // 2, 520), str(n), 260, lt, st, BLUE)
        g = at("one", "2015-16") - 0.3
        if lt > g:
            pill(d, W // 2 - 130, 700, "2015-16 · Warriors", 36, fg=INK, bgc=GOLD)
        rows = [("curry", "STEPH CURRY · 2015-16", 402, BLUE, 0.6),
                ("harden_bkn", "NEXT BEST: J. HARDEN · 2018-19", 378, NETS, at("one", "Nobody") - 0.3)]
        for i, (slot, nm, val, col, s0) in enumerate(rows):
            if lt < s0: continue
            y = 800 + i * 250
            kk = back((lt - s0) / 0.3); x0 = 60 + int((1 - min(1, kk)) * 600)
            card(d, (x0, y, W - 60, y + 220), fill=(240, 245, 255) if i == 0 else WHITE)
            ph = v.photos.ken(slot, (170, 170), prog, focus=(0.5, 0.2) if slot == "harden_bkn" else (0.45, 0.25), zoom=(1.0, 1.04))
            img.paste(ph, (x0 + 25, y + 25)); d = ImageDraw.Draw(img)
            text(d, (x0 + 220, y + 55), nm, M(26, 700), GREY, "lm")
            vv = count(lt, s0, 0.8, val)
            bw = int((W - 120 - 260 - 40) * vv / 402)
            d.rounded_rectangle((x0 + 220, y + 100, x0 + 220 + max(bw, 20), y + 180), 14, fill=col)
            text(d, (x0 + 200 + max(bw, 20), y + 140), str(vv), A(50), WHITE, "rm")
        stamp(img, "+24 OVER ANYONE ELSE", W // 2, 1390, lt, at("one", "380") - 0.15, BLUE, 64, -5, fill=WHITE)

    elif sid == "two":
        header(d, 2, "games in a row with a 3")
        st = 0.1
        n = count(lt, st, max(0.5, dur * 0.55), 268)
        punch(d, (W // 2, 500), str(n), 230, lt, st, BLUE)
        text(d, (W // 2, 650), "STRAIGHT GAMES · AT LEAST ONE THREE", M(32, 800), INK, "mm")
        # 268 balls grid: 20 x 14 = 280 slots
        cols, rows = 20, 14; gx, gy = 47, 47; x0 = (W - cols * gx) // 2 + gx // 2; y0 = 720
        card(d, (x0 - 40, y0 - 30, x0 + cols * gx - 10, y0 + rows * gy + 0), fill=WHITE)
        for j in range(cols * rows):
            cx = x0 + (j % cols) * gx; cy = y0 + (j // cols) * gy + 10
            if j < 268:
                ball(d, cx, cy, 17, GOLD if j < n else PALE)
            else:
                d.line((cx - 12, cy - 12, cx + 12, cy + 12), fill=(200, 60, 60), width=4) if (n >= 268 and j == 268) else None
        s1 = at("two", "December") - 0.3
        if lt > s1:
            ty = 1450
            d.line((140, ty, W - 140, ty), fill=INK, width=6)
            ball(d, 140, ty, 18, BLUE); text(d, (140, ty + 60), "DEC 2018", A(44), INK, "mm")
            k2 = min(1.0, max(0.0, (lt - at("two", "December", 2) + 0.3) / 0.4))
            if k2 > 0:
                xe = int(140 + (W - 280) * ease(k2))
                d.line((140, ty, xe, ty), fill=BLUE, width=10); ball(d, xe, ty, 18, BLUE)
                if k2 >= 1: text(d, (W - 140, ty + 60), "DEC 2023", A(44), INK, "mm")
            text(d, (W // 2, ty - 45), "5 YEARS", M(30, 800), GREY, "mm")

    elif sid == "three":
        header(d, 3, "MVP first-place votes")
        st = at("three", "131") - 0.4
        n = count(lt, st, 1.1, 131)
        if lt > st:
            punch(d, (60, 500), f"{n}/131", 190, lt, st, BLUE, anchor="lm")
        # ballot grid 131 checks: 12 x 11 = 132
        cols = 12; gx = 52; x0 = 90; y0 = 640
        card(d, (60, y0 - 30, 60 + cols * gx + 40, y0 + 11 * gx + 10), fill=WHITE)
        for j in range(131):
            cx = x0 + (j % cols) * gx + 10; cy = y0 + (j // cols) * gx + 10
            on = j < n
            d.rounded_rectangle((cx - 18, cy - 18, cx + 18, cy + 18), 6, fill=BLUE if on else PALE)
            if on: d.line((cx - 9, cy, cx - 2, cy + 8, cx + 10, cy - 8), fill=GOLD, width=5)
        b = cut("curry", 600)
        nsticker(img, b, W - b.width + 140, 1470 - b.height, BLUE); d = ImageDraw.Draw(img)
        u = at("three", "only") - 0.3
        if lt > u:
            kk = back((lt - u) / 0.3); x0c = 60 + int((1 - min(1, kk)) * -700)
            d.rounded_rectangle((x0c, 1290, x0c + 640, 1500), 24, fill=GOLD)
            text(d, (x0c + 30, 1345), "STILL THE ONLY", M(32, 800), INK, "lm")
            text(d, (x0c + 30, 1430), "UNANIMOUS MVP", A(66), INK, "lm")

    elif sid == "four":
        header(d, 4, "career threes")
        b = cut("curry", 720)
        k = min(1.0, back(lt / 0.4)); y = 1470 - b.height + int((1 - k) * 700)
        nsticker(img, b, (W - b.width) // 2, y, GOLD); d = ImageDraw.Draw(img)
        st = at("four", "first") - 0.5
        if lt > st:
            n = count(lt, st, 1.1, 4000)
            d.rounded_rectangle((60, 360, W - 60, 640), 30, fill=BLUE)
            punch(d, (W // 2, 480), f"{n:,}", 200, lt, st, GOLD)
            text(d, (W // 2, 600), "CAREER THREES", M(34, 800), WHITE, "mm")
        if lt > 0.2:
            pill(d, 60, 690, "March 2025", 36, fg=INK, bgc=GOLD)
        stamp(img, "1ST EVER", 250, 1000, lt, at("four", "4,000") + 0.1, BLUE, 80, 7, fill=WHITE)

    elif sid == "take":
        d.rectangle((0, 200, W, 1460), fill=BLUE)
        d.rounded_rectangle((60, 250, 520, 350), 20, fill=GOLD)
        text(d, (290, 302), "THE TAKE:", A(64), INK, "mm")
        lines = [("402 is the most", WHITE), ("UNBREAKABLE", GOLD), ("record in", WHITE), ("basketball.", WHITE)]
        g0 = at("take", "unbreakable") - 0.6
        for i, (s, col) in enumerate(lines):
            st = 0.15 + i * 0.12 if i == 0 else g0 + (i - 1) * 0.12
            if lt < st: continue
            k = min(1.0, ease((lt - st) / 0.25))
            text(d, (60 - int((1 - k) * 80), 430 + i * 100), s, A(86), col, "lm")
        bars = [("STEPH · 2015-16", 402, GOLD, at("take", "unbreakable")),
                ("2025-26 LEADER", 273, SKY, at("take", "273") - 0.4)]
        for i, (lab, val, col, s0) in enumerate(bars):
            if lt < s0: continue
            y = 880 + i * 160
            text(d, (60, y), lab, M(28, 800), WHITE, "lm")
            vv = count(lt, s0, 0.7, val)
            bw = int(560 * vv / 402)
            d.rounded_rectangle((60, y + 30, 60 + max(bw, 20), y + 110), 14, fill=col)
            text(d, (60 + max(bw, 20) - 18, y + 70), str(vv), A(52), INK, "rm")
        stamp(img, "-129", 470, 1300, lt, at("take", "129") - 0.15, GOLD, 100, -6, fill=BLUE)
        b = cut("curry", 560)
        nsticker(img, b, W - b.width + 120, 1460 - b.height, INK)

    elif sid == "outro":
        title(d, 230, [[("Will anyone", "ink")], [("ever hit ", "ink"), ("403?", ("box", BLUE))]], 100, a, dy)
        polaroid(img, v, "curry", 300, 860, 380, 440, -6, prog, back(lt / 0.35), caption="Chef Curry")
        rows = [("402 threes · 1 season", BLUE), ("268 games in a row", GOLD), ("131/131 MVP votes", INK), ("1st to 4,000", BLUE)]
        for i, (s, col) in enumerate(rows):
            st = 0.4 + i * 0.18
            if lt < st: continue
            k = back((lt - st) / 0.3); y = 580 + i * 150; x0 = 560 + int((1 - min(1, k)) * 400)
            card(d, (x0, y, W - 40, y + 125))
            d.ellipse((x0 + 18, y + 30, x0 + 83, y + 95), fill=col)
            text(d, (x0 + 50, y + 62), str(i + 1), A(36), WHITE, "mm")
            text(d, (x0 + 98, y + 62), s, M(24, 800), INK, "lm")
        if lt > at("outro", "follow") - 0.2:
            text(d, (W // 2, 1330), "Comment below · Follow @sportssauce", M(32, 700), GREY, "mm")

    draw_credits(ImageDraw.Draw(img), sid)
