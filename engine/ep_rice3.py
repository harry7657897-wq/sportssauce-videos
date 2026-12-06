"""Jerry Rice: 3 stats that sound fake — cream editorial, 49ers red + gold, AI voice, ends with a take."""
import os, math, json as _json
import ss2
import ep_rodman2 as ed
HERE = os.path.dirname(os.path.abspath(__file__))
CREAM = (243, 238, 226); INK = (24, 20, 18); RED = (170, 0, 0); GOLD = (196, 160, 82)
GREY = (120, 112, 100); WHITE = (255, 255, 255); PALE = (232, 224, 206); DALLAS = (0, 53, 148)
ss2.set_theme(style="light", bg1=CREAM, bg2=CREAM, dots=(222, 212, 192), card=WHITE, acc=RED,
              neg=RED, white=WHITE, grey=GREY, ink=INK, logo=GOLD, bar=INK, handle=INK,
              src=(140, 130, 116), credit_size=17, jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.2,
              font_head=f"{HERE}/fonts/Poppins-ExtraBold.ttf", font_body=f"{HERE}/fonts/Poppins-SemiBold.ttf")
from ss2 import *
from PIL import ImageFilter

NAME = "rice3"
DATE = ""
JERSEY = ""
SPEED = 1.08
SOURCE = "Sources: NFL.com · ESPN · CBS Sports · StatMuse"
title, card = ed.title, ed.card
from cutouts import load_cut, nice_sticker
GAP = {"hook": 0.3, "one": 0.3, "two": 0.35, "three": 0.35, "take": 0.35}

SCENES = [
    ("hook",
     "Jerry Rice put up numbers that sound made up. All three of these are real.",
     "Jerry Rice put up numbers that sound made up. All 3 of these are real."),
    ("one",
     "Number one. In nineteen eighty-seven, Rice caught twenty-two touchdown passes, in just twelve games. Only Randy Moss has caught more in a season, and he had sixteen games.",
     "Number 1. In 1987, Rice caught 22 touchdown passes, in just 12 games. Only Randy Moss has caught more in a season, and he had 16 games."),
    ("two",
     "Number two. At forty years old, Rice caught ninety-two passes for one thousand two hundred eleven yards.",
     "Number 2. At 40 years old, Rice caught 92 passes for 1,211 yards."),
    ("three",
     "Number three. Rice scored two hundred eight total touchdowns. Emmitt Smith is second, with one hundred seventy-five. That's a thirty-three touchdown gap.",
     "Number 3. Rice scored 208 total touchdowns. Emmitt Smith is second, with 175. That's a 33-touchdown gap."),
    ("take",
     "The take: Jerry Rice isn't just the best receiver ever. He's the greatest football player of all time. Three rings, a Super Bowl MVP, and the most touchdowns in history.",
     "The take: Jerry Rice isn't just the best receiver ever. He's the greatest football player of all time. 3 rings, a Super Bowl MVP, and the most touchdowns in history."),
    ("outro",
     "Agree or disagree? Tell us below, and follow Sports Sauce.",
     "Agree or disagree? Tell us below, and follow Sports Sauce."),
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
        ("one", "tick", at("one", "1987")), ("one", "boom", at("one", "22")), ("one", "boom", at("one", "12")),
        ("one", "tick", at("one", "Moss")),
        ("two", "riser", 0.0), ("two", "boom", at("two", "40")), ("two", "tick", at("two", "92")), ("two", "boom", at("two", "1,211")),
        ("three", "tick", at("three", "208")), ("three", "boom", at("three", "208")), ("three", "tick", at("three", "175")),
        ("three", "crowd", at("three", "33") + 0.3),
        ("take", "boom", at("take", "greatest")), ("take", "tick", at("take", "rings")), ("take", "tick", at("take", "MVP")),
        ("outro", "tick", at("outro", "Agree")), ("outro", "tick", at("outro", "below"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["rice_a"], "one": [], "two": ["rice_a"], "three": ["rice_a", "emmitt_b"],
                "take": ["rice_a"], "outro": ["rice_a"]}


def credit_line(sid):
    return ""


def draw_credits(d, sid):
    names = []
    for s in SCENE_PHOTOS.get(sid, []):
        c = PHOTO_CREDITS.get(s)
        if c and c not in names: names.append(c)
    if not names: return
    who = {"rice_a": "Jerry Rice", "emmitt_b": "Emmitt Smith"}
    parts = [f"{who[s]}: {PHOTO_CREDITS[s]}" for s in SCENE_PHOTOS[sid]] if len(SCENE_PHOTOS[sid]) > 1 else names
    full = "Photo: " + " · ".join(parts) + ", via Wikimedia Commons"
    text(d, (W // 2, H - 100), full, M(18 if len(full) < 90 else 16, 600), ss2.TH["src"], "mm")


FOCUS = {"rice_a": (0.5, 0.3), "emmitt_b": (0.55, 0.3)}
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


def football(d, cx, cy, r, on):
    col = (122, 62, 30) if on else PALE
    d.ellipse((cx - r, cy - int(r * 0.62), cx + r, cy + int(r * 0.62)), fill=col)
    if on:
        d.line((cx - r * 0.45, cy, cx + r * 0.45, cy), fill=WHITE, width=3)
        for k in range(-2, 3):
            x = cx + k * r * 0.18; d.line((x, cy - 6, x, cy + 6), fill=WHITE, width=2)


def tag(d, n, a):
    # "FAKE?" tag top-left + big stat number: different from the Brady video's centred titles
    y = 230
    d.rounded_rectangle((60, y, 330, y + 84), 16, fill=RED)
    text(d, (195, y + 44), f"STAT #{n}", A(52), WHITE, "mm")
    text(d, (360, y + 44), "real or fake?", M(34, 700), GREY, "lm")


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        title(d, 230, [[("Jerry Rice's", "ink")], [("numbers sound", "ink")], [("MADE UP.", ("box", RED))]], 92, a, dy)
        b = cut("rice_a", 860)
        k = min(1.0, back((lt - 0.1) / 0.45)); y = 1450 - b.height + int((1 - k) * 700)
        nsticker(img, b, (W - b.width) // 2, y, GOLD); d = ImageDraw.Draw(img)
        if lt > at("hook", "3") - 0.2:
            pill(d, 60, 1330, "3 stats · all 100% real", 40, fg=WHITE, bgc=INK)
        stamp(img, "REAL", 820, 1080, lt, at("hook", "real") - 0.15, RED, 90, 9, fill=WHITE)

    elif sid == "one":
        tag(d, 1, a)
        st = at("one", "22") - 0.3
        text(d, (60, 400), "1987 · San Francisco", M(40, 700), GREY, "lm")
        if lt > st:
            n = count(lt, st, 0.9, 22)
            punch(d, (60, 560), str(n), 230, lt, st, RED, anchor="lm")
            text(d, (380, 520), "TOUCHDOWN", A(60), INK, "lm"); text(d, (380, 590), "CATCHES", A(60), INK, "lm")
        g = at("one", "12") - 0.3
        if lt > g:
            kk = back((lt - g) / 0.3); x0 = 60 + int((1 - min(1, kk)) * -600)
            card(d, (x0, 720, x0 + W - 120, 1080))
            text(d, (x0 + 36, 770), "IN JUST 12 GAMES", M(32, 700), GREY, "lm")
            shown = int((lt - g) / 0.08)
            for j in range(12):
                cx = x0 + 110 + (j % 6) * 150; cy = 870 + (j // 6) * 120
                on = j < shown
                d.rounded_rectangle((cx - 60, cy - 46, cx + 60, cy + 46), 14, fill=(255, 244, 236) if on else (247, 243, 234))
                text(d, (cx, cy - 24), f"G{j + 1}", M(20, 700), GREY, "mm")
                football(d, cx, cy + 12, 28, on)
        m = at("one", "Moss") - 0.2
        if lt > m:
            kk = back((lt - m) / 0.3); x0 = 60 + int((1 - min(1, kk)) * 600)
            card(d, (x0, 1130, W - 60, 1330), fill=(255, 247, 228))
            text(d, (x0 + 36, 1185), "MORE IN A SEASON? ONLY:", M(28, 700), GREY, "lm")
            text(d, (x0 + 36, 1270), "Randy Moss · 23 in 16 games", A(52), INK, "lm")

    elif sid == "two":
        tag(d, 2, a)
        b = cut("rice_a", 620)
        k = min(1.0, back(lt / 0.4)); y = 1450 - b.height + int((1 - k) * 700)
        nsticker(img, b, (W - b.width) // 2 - 120, y, RED); d = ImageDraw.Draw(img)
        s1 = at("two", "40") - 0.4
        if lt > s1:
            d.ellipse((60, 370, 440, 750), fill=GOLD)
            d.ellipse((82, 392, 418, 728), outline=WHITE, width=8)
            punch(d, (250, 540), str(count(lt, s1, 0.7, 40)), 180, lt, s1, INK)
            text(d, (250, 670), "YEARS OLD", M(32, 800), INK, "mm")
        s2 = at("two", "92") - 0.3
        if lt > s2:
            kk = back((lt - s2) / 0.3); x0 = 480 + int((1 - min(1, kk)) * 700)
            card(d, (x0, 380, W - 60, 550))
            text(d, (x0 + 30, 420), "CATCHES · 2002", M(26, 700), GREY, "lm")
            text(d, (x0 + 30, 495), str(count(lt, s2, 0.6, 92)), A(76), RED, "lm")
        s3 = at("two", "1,211") - 0.3
        if lt > s3:
            kk = back((lt - s3) / 0.3); x0 = 480 + int((1 - min(1, kk)) * 700)
            card(d, (x0, 575, W - 60, 745), fill=(255, 247, 228))
            text(d, (x0 + 30, 615), "RECEIVING YARDS", M(26, 700), GREY, "lm")
            text(d, (x0 + 30, 690), f"{count(lt, s3, 0.9, 1211):,}", A(76), RED, "lm")
        stamp(img, "AT 40!", 830, 1150, lt, at("two", "yards") + 0.1, RED, 80, -7, fill=WHITE)

    elif sid == "three":
        tag(d, 3, a)
        text(d, (60, 400), "Most total touchdowns, NFL history", M(38, 700), INK, "lm")
        rows = [("rice_a", "JERRY RICE", 208, RED, at("three", "208") - 0.3),
                ("emmitt_b", "EMMITT SMITH", 175, DALLAS, at("three", "175") - 0.3)]
        for i, (slot, nm, n, col, st) in enumerate(rows):
            if lt < st: continue
            y = 480 + i * 300
            kk = back((lt - st) / 0.3); x0 = 60 + int((1 - min(1, kk)) * 500)
            card(d, (x0, y, W - 60, y + 260), fill=(255, 247, 228) if i == 0 else WHITE)
            ph = v.photos.ken(slot, (200, 200), prog, focus=(0.5, 0.25), zoom=(1.0, 1.05))
            img.paste(ph, (x0 + 30, y + 30)); d = ImageDraw.Draw(img)
            text(d, (x0 + 260, y + 60), nm, M(32, 700), GREY, "lm")
            val = count(lt, st, 0.9, n)
            bw = int((W - 120 - 300 - 60) * val / 208)
            d.rounded_rectangle((x0 + 260, y + 120, x0 + 260 + max(bw, 20), y + 200), 14, fill=col)
            text(d, (x0 + 280 + max(bw, 20) - 20, y + 160), str(val), A(56), WHITE, "rm")
        g = at("three", "33") - 0.3
        if lt > g:
            stamp(img, "+33 TDs", W // 2, 1230, lt, g, RED, 110, -6, fill=WHITE)

    elif sid == "take":
        d.rectangle((0, 200, W, H - 200), fill=RED)
        d.rounded_rectangle((60, 250, 520, 350), 20, fill=GOLD)
        text(d, (290, 302), "THE TAKE:", A(64), INK, "mm")
        f = A(84)
        lines = ["Not just the best", "receiver ever.", "The GREATEST", "football player", "OF ALL TIME."]
        g0 = at("take", "greatest") - 0.4
        for i, s in enumerate(lines):
            st = 0.15 + i * 0.12 if i < 2 else g0 + (i - 2) * 0.12
            if lt < st: continue
            k = min(1.0, ease((lt - st) / 0.25))
            col = GOLD if i >= 2 else WHITE
            text(d, (60 - int((1 - k) * 80), 430 + i * 105), s, f, col, "lm")
        items = [("3", "Super Bowl rings", at("take", "rings") - 0.3), ("MVP", "Super Bowl XXIII", at("take", "MVP") - 0.3),
                 ("208", "TDs · most ever", at("take", "most") - 0.4)]
        for i, (big, small, st) in enumerate(items):
            if lt < st: continue
            k = back((lt - st) / 0.3); y = 980 + i * 150; x0 = 60 + int((1 - min(1, k)) * 600)
            d.rounded_rectangle((x0, y, x0 + 580, y + 130), 20, fill=WHITE)
            text(d, (x0 + 30, y + 65), big, A(70), RED, "lm")
            text(d, (x0 + 230, y + 65), small, M(30, 700), INK, "lm")
        b = cut("rice_a", 440)
        nsticker(img, b, W - b.width - 20, 1450 - b.height, INK)

    elif sid == "outro":
        title(d, 230, [[("Agree or", "ink")], [("disagree?", ("box", RED))]], 104, a, dy)
        polaroid(img, v, "rice_a", 300, 820, 380, 460, -6, prog, back(lt / 0.35), caption="GOAT?")
        rows = [("22 TDs in 12 games", RED), ("1,211 yds at 40", GOLD), ("208 total TDs", INK)]
        for i, (s, col) in enumerate(rows):
            st = 0.4 + i * 0.2
            if lt < st: continue
            k = back((lt - st) / 0.3); y = 600 + i * 170; x0 = 580 + int((1 - min(1, k)) * 500)
            card(d, (x0, y, W - 50, y + 140))
            d.ellipse((x0 + 20, y + 35, x0 + 90, y + 105), fill=col)
            text(d, (x0 + 55, y + 70), str(i + 1), A(40), WHITE, "mm")
            text(d, (x0 + 105, y + 70), s, M(28, 800), INK, "lm")
        if lt > at("outro", "follow") - 0.2:
            text(d, (W // 2, 1300), "Comment below · Follow @sportssauce", M(32, 700), GREY, "mm")

    draw_credits(ImageDraw.Draw(img), sid)
