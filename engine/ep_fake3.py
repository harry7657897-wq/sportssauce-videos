"""3 NBA stats that sound fake (but are 100% real) — light editorial style."""
import os, math, json as _json
import ss2
import ep_rodman2 as ed
HERE = os.path.dirname(os.path.abspath(__file__))
CREAM = (241, 237, 228); INK = (20, 20, 22); PINK = (232, 64, 122); NAVY = (28, 52, 120)
GOLD = (253, 185, 39); GREY = (120, 114, 104); WHITE = (255, 255, 255); ORANGE = (232, 112, 36)
ss2.set_theme(style="light", bg1=CREAM, bg2=CREAM, dots=(219, 213, 200), card=WHITE, acc=PINK,
              neg=PINK, white=WHITE, grey=GREY, ink=INK, logo=GOLD, bar=INK, handle=INK,
              src=(140, 134, 122), credit_size=17, jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.2,
              font_head=f"{HERE}/fonts/Poppins-ExtraBold.ttf", font_body=f"{HERE}/fonts/Poppins-SemiBold.ttf")
from ss2 import *
from PIL import ImageFilter

NAME = "fake3"
DATE = ""
JERSEY = ""
SPEED = 1.12
SOURCE = "Sources: NBA.com · ESPN · Basketball-Reference"
title, sticker, card = ed.title, ed.sticker, ed.card
GAP = {"hook": 0.3, "one": 0.15, "rings": 0.35, "klay": 0.35, "wilt": 0.35}

SCENES = [
    ("hook",
     "Three NBA stats that sound fake, but are one hundred percent real. And number three is the craziest.",
     "3 NBA stats that sound fake, but are 100% real. And number 3 is the craziest."),
    ("one",
     "Number one. Robert Horry has more championship rings than Michael Jordan.",
     "Number 1. Robert Horry has more championship rings than Michael Jordan."),
    ("rings",
     "Seven, to six. Two with Houston, three with the Lakers, and two with San Antonio.",
     "Seven, to six. Two with Houston, three with the Lakers, and two with San Antonio."),
    ("klay",
     "Number two. Klay Thompson once scored sixty points, in just twenty-nine minutes. And he only dribbled the ball eleven times.",
     "Number 2. Klay Thompson once scored 60 points, in just 29 minutes. And he only dribbled the ball 11 times."),
    ("wilt",
     "Number three. Wilt Chamberlain played over a thousand NBA games, and never fouled out. Not once.",
     "Number 3. Wilt Chamberlain played over a thousand NBA games, and never fouled out. Not once."),
    ("outro",
     "So which one is the craziest? One, two, or three? Comment below, and follow Sports Sauce for more.",
     "So which one is the craziest? 1, 2, or 3? Comment below, and follow Sports Sauce for more."),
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


CUES = [("hook", "tick", at("hook", "fake")), ("hook", "boom", at("hook", "real")), ("hook", "whoosh", at("hook", "craziest") - 0.2),
        ("one", "tick", at("one", "Horry")), ("one", "tick", at("one", "Jordan")),
        ("rings", "boom", 0.05), ("rings", "tick", at("rings", "Houston")), ("rings", "tick", at("rings", "Lakers")),
        ("rings", "tick", at("rings", "Antonio")),
        ("klay", "boom", at("klay", "60")), ("klay", "tick", at("klay", "29")), ("klay", "tick", at("klay", "11")),
        ("klay", "crowd", at("klay", "11") + 0.3),
        ("wilt", "riser", 0.0), ("wilt", "tick", at("wilt", "thousand")), ("wilt", "boom", at("wilt", "never")),
        ("wilt", "boom", at("wilt", "Not")),
        ("outro", "tick", at("outro", "1,")), ("outro", "tick", at("outro", "2,")), ("outro", "tick", at("outro", "3?"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["h_spurs", "k_gsw", "wilt"], "one": ["h_espn", "mj_97"], "rings": ["h_spurs", "mj_84"],
                "klay": ["k_gsw"], "wilt": ["wilt"], "outro": ["h_espn", "k_usa", "wilt"]}


def credit_line(sid):
    return ""          # drawn by draw_credits (wraps onto two lines when needed)


def draw_credits(d, sid):
    names = []
    for s in SCENE_PHOTOS.get(sid, []):
        c = PHOTO_CREDITS.get(s)
        if c and c not in names: names.append(c)
    if not names: return
    f = M(18, 600); col = ss2.TH["src"]
    full = "Photos: " + " · ".join(names) + ", via Wikimedia Commons"
    if tw(d, full, f) <= W - 80:
        text(d, (W // 2, H - 100), full, f, col, "mm"); return
    l1 = "Photos: " + " · ".join(names[:2]); l2 = " · ".join(names[2:]) + (", " if names[2:] else "") + "via Wikimedia Commons"
    text(d, (W // 2, H - 122), l1, f, col, "mm"); text(d, (W // 2, H - 98), l2, f, col, "mm")


CUTFILE = {"mj_84": "_mj_84_cut2.png", "k_gsw": "_k_gsw_cut2.png"}
_cut = {}
def cut(slot, height):
    k = (slot, height)
    if k not in _cut:
        c = Image.open(f"{HERE}/photos_{NAME}/" + CUTFILE.get(slot, f"_{slot}_cut.png")).convert("RGBA")
        c = c.crop(c.getbbox())
        _cut[k] = c.resize((int(c.width * height / c.height), height), Image.LANCZOS)
    return _cut[k]


FOCUS = {"h_spurs": (0.5, 0.35), "k_gsw": (0.5, 0.25), "wilt": (0.5, 0.3), "mj_84": (0.45, 0.3),
         "h_espn": (0.5, 0.3), "k_usa": (0.5, 0.25)}
def polaroid(img, v, slot, cx, cy, w, h, rot, prog, appear=1.0):
    if appear <= 0: return
    ph = v.photos.ken(slot, (w, h), prog, focus=FOCUS.get(slot, (0.5, 0.4)), zoom=(1.0, 1.08))
    pad, bot = 20, 60
    fr = Image.new("RGBA", (w + pad * 2, h + pad + bot), (255, 255, 255, 255))
    fr.paste(ph, (pad, pad))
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


def basketball(d, cx, cy, r):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=ORANGE, outline=INK, width=max(3, r // 12))
    w = max(3, r // 14)
    d.line((cx - r, cy, cx + r, cy), fill=INK, width=w)
    d.line((cx, cy - r, cx, cy + r), fill=INK, width=w)
    d.arc((cx - r * 1.6, cy - r, cx - r * 0.35, cy + r), -60, 60, fill=INK, width=w)
    d.arc((cx + r * 0.35, cy - r, cx + r * 1.6, cy + r), 120, 240, fill=INK, width=w)


def ring(d, cx, cy, r, on=True):
    col = GOLD if on else (222, 216, 204)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=col, width=max(6, r // 3))
    if on:
        d.polygon([(cx, cy - r - 16), (cx - 12, cy - r - 2), (cx + 12, cy - r - 2)], fill=(120, 200, 240))


def num_title(d, n, a, dy, sub=None):
    title(d, 230, [[("STAT ", "ink"), (f"#{n}", ("box", PINK))]] + ([[(sub, "ink")]] if sub else []), 96, a, dy)


def count(lt, start, dur, target):
    if lt < start: return 0
    return int(round(target * ease((lt - start) / dur)))


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        title(d, 230, [[("3 NBA stats that", "ink")], [("sound ", "ink"), ("FAKE.", ("box", PINK))]], 92, a, dy)
        for i, (slot, cx, cy, rot) in enumerate([("h_spurs", 250, 860, -8), ("wilt", 830, 860, 7), ("k_gsw", 540, 820, 0)]):
            polaroid(img, v, slot, cx, cy, 340, 420, rot, prog, back((lt - 0.15 - i * 0.25) / 0.35))
        d = ImageDraw.Draw(img)
        R = at("hook", "real") - 0.15
        stamp(img, "100% REAL", W // 2, 1180, lt, R, PINK, 96, -7, fill=WHITE)
        d = ImageDraw.Draw(img)
        if lt > at("hook", "craziest") - 0.3:
            pill(d, W // 2, 1340, "Wait for #3", 40, fg=INK, bgc=GOLD, anchor="m")

    elif sid == "one":
        num_title(d, 1, a, dy, "Rings > Jordan?")
        h = cut("h_espn", 600); m = cut("mj_97", 680)
        sH = at("one", "Horry") - 0.3; sM = at("one", "Jordan") - 0.4
        if lt > sH:
            k = min(1.0, back((lt - sH) / 0.35)); x = int(30 - (1 - k) * 400)
            sticker(img, h, x, 1340 - h.height, GOLD)
        if lt > sM:
            k = min(1.0, back((lt - sM) / 0.35)); x = int(W - m.width - 40 + (1 - k) * 400)
            sticker(img, m, x, 1340 - m.height + 20, NAVY)
        d = ImageDraw.Draw(img)
        if lt > sH + 0.2:
            pill(d, 60, 1380, "Robert Horry", 38, fg=INK, bgc=GOLD)
        if lt > sM + 0.2:
            pill(d, W - 60 - 390, 1380, "Michael Jordan", 38, fg=WHITE, bgc=NAVY)
        if lt > sM + 0.1:
            k = back((lt - sM - 0.1) / 0.3); r = int(70 * min(1.1, max(0.0, k)))
            if r > 4:
                d.ellipse((W // 2 - r, 1180 - r, W // 2 + r, 1180 + r), fill=PINK, outline=WHITE, width=8)
                text(d, (W // 2, 1182), "VS", A(max(10, int(r * 0.85))), WHITE, "mm")

    elif sid == "rings":
        title(d, 230, [[("Seven ", ("box", GOLD)), ("to six.", "ink")]], 104, a, dy)
        polaroid(img, v, "h_spurs", 270, 560, 300, 240, -5, prog, back(lt / 0.35))
        polaroid(img, v, "mj_84", 810, 560, 300, 240, 5, prog, back((lt - 0.2) / 0.35))
        d = ImageDraw.Draw(img)
        rows = [("HORRY", 7, GOLD, 0.15), ("JORDAN", 6, NAVY, 0.45)]
        for i, (nm, n, col, st) in enumerate(rows):
            y = 790 + i * 230
            if lt < st: continue
            k = back((lt - st) / 0.3); x0 = 60 + int((1 - min(1, k)) * 300)
            card(d, (x0, y, W - 60, y + 200))
            text(d, (x0 + 36, y + 62), nm, M(30, 700), GREY, "lm")
            text(d, (x0 + 36, y + 135), str(n), A(96), col if col != GOLD else INK, "lm")
            shown = min(n, int((lt - st) / 0.12))
            for j in range(7):
                ring(d, x0 + 230 + j * 102, y + 112, 34, j < shown and j < n)
        tms = [("Rockets ×2", at("rings", "Houston") - 0.2, (206, 17, 65)), ("Lakers ×3", at("rings", "Lakers") - 0.2, (85, 37, 130)),
               ("Spurs ×2", at("rings", "Antonio") - 0.3, INK)]
        x = 60
        for s, st, col in tms:
            if lt < st: break
            f = M(36, 900); w = tw(d, s, f) + 44
            pill(d, x, 1290, s, 36, fg=WHITE, bgc=col); x += w + 20

    elif sid == "klay":
        num_title(d, 2, a, dy, "Klay Thompson")
        k = cut("k_gsw", 960)
        sticker(img, k, W - k.width - 10, 1430 - k.height, NAVY); d = ImageDraw.Draw(img)
        rows = [("POINTS", "60", at("klay", "60") - 0.2, PINK), ("MINUTES", "29", at("klay", "29") - 0.2, NAVY),
                ("DRIBBLES", "11", at("klay", "11") - 0.2, ORANGE)]
        for i, (lab, val, st, col) in enumerate(rows):
            if lt < st: continue
            y = 520 + i * 270
            kk = back((lt - st) / 0.3); x0 = 60 - int((1 - min(1, kk)) * 500)
            card(d, (x0, y, x0 + 460, y + 240))
            text(d, (x0 + 34, y + 50), lab, M(28, 700), GREY, "lm")
            if lab == "DRIBBLES":
                n = count(lt, st, 1.0, 11); text(d, (x0 + 34, y + 150), str(n), A(120), col, "lm")
                for j in range(min(n, 11)):
                    basketball(d, x0 + 230 + (j % 6) * 36, y + 120 + (j // 6) * 44, 15)
            elif lab == "MINUTES":
                n = count(lt, st, 0.9, 29); text(d, (x0 + 34, y + 150), f"{n}:00", A(90), col, "lm")
                cx, cy, r = x0 + 380, y + 140, 50
                d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=WHITE, outline=INK, width=6)
                d.pieslice((cx - r + 8, cy - r + 8, cx + r - 8, cy + r - 8), -90, -90 + 360 * n / 48, fill=(200, 210, 235))
                ang = math.radians(-90 + 360 * n / 48)
                d.line((cx, cy, cx + (r - 14) * math.cos(ang), cy + (r - 14) * math.sin(ang)), fill=INK, width=6)
            else:
                punch(d, (x0 + 34, y + 150), val, 130, lt, st, col, anchor="lm")
        if lt > at("klay", "60") + 0.8:
            pill(d, 60, 1340, "vs Pacers · Dec. 5, 2016", 32, fg=INK, bgc=GOLD)

    elif sid == "wilt":
        num_title(d, 3, a, dy, "Wilt Chamberlain")
        w_ = cut("wilt", 860)
        sticker(img, w_, -30, 1440 - w_.height, GOLD); d = ImageDraw.Draw(img)
        st = at("wilt", "thousand") - 0.4
        if lt > st:
            kk = back((lt - st) / 0.3); x0 = W - 470 + int((1 - min(1, kk)) * 500)
            card(d, (x0, 560, x0 + 420, 800))
            text(d, (x0 + 34, 608), "NBA GAMES", M(28, 700), GREY, "lm")
            text(d, (x0 + 34, 708), f"{count(lt, st, 1.0, 1045):,}", A(110), NAVY, "lm")
            text(d, (x0 + 34, 770), "regular season", M(24, 700), GREY, "lm")
        stamp(img, "FOULED OUT: 0", 760, 960, lt, at("wilt", "never") - 0.1, PINK, 64, -8, fill=WHITE)
        d = ImageDraw.Draw(img)
        if lt > at("wilt", "Not") - 0.1:
            kk = back((lt - at("wilt", "Not") + 0.1) / 0.3)
            title(d, 1170, [[("Not once.", ("box", INK))]], int(96 * min(1.05, max(0.5, kk))))
            # small screen shake on the reveal
            if lt - at("wilt", "Not") < 0.25:
                pass

    elif sid == "outro":
        title(d, 230, [[("Which is the", "ink")], [("craziest?", ("box", PINK))]], 100, a, dy)
        rows = [("h_espn", "Horry: 7 rings, Jordan: 6", GOLD), ("k_usa", "Klay: 60 pts on 11 dribbles", NAVY),
                ("wilt", "Wilt: 0 foul-outs, ever", PINK)]
        for i, (slot, s, col) in enumerate(rows):
            st = 0.2 + i * 0.25
            if lt < st: continue
            y = 520 + i * 250
            kk = back((lt - st) / 0.3); x0 = 60 + int((1 - min(1, kk)) * 400)
            hi = lt > at("outro", f"{i + 1}" + ("?" if i == 2 else ","), 1) - 0.1 and lt < at("outro", "Comment")
            card(d, (x0, y, W - 60, y + 220), fill=(255, 247, 222) if hi else WHITE)
            ph = v.photos.ken(slot, (180, 180), prog, focus=FOCUS.get(slot, (0.5, 0.3)), zoom=(1.0, 1.05))
            img.paste(ph, (x0 + 20, y + 20)); d = ImageDraw.Draw(img)
            d.ellipse((x0 + 150, y + 140, x0 + 220, y + 210), fill=col, outline=WHITE, width=5)
            text(d, (x0 + 185, y + 176), str(i + 1), A(40), INK if col == GOLD else WHITE, "mm")
            text(d, (x0 + 240, y + 110), s, A(40 if len(s) < 25 else 36), INK, "lm")
        if lt > at("outro", "follow") - 0.2:
            text(d, (W // 2, 1340), "Comment 1, 2 or 3 · Follow @sportssauce", M(32, 700), GREY, "mm")

    draw_credits(ImageDraw.Draw(img), sid)
