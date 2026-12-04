"""A'ja Wilson — 'only player ever': 3 straight MVPs, 5 total, the 2025 five-trophy season. Light editorial, Aces red."""
import os, json as _json
import ss2
import ep_rodman2 as ed
HERE = os.path.dirname(os.path.abspath(__file__))
CREAM = (243, 239, 231); INK = (18, 18, 20); RED = (200, 16, 46); SILVER = (150, 154, 160)
GOLD = (240, 186, 40); GREY = (118, 112, 104); WHITE = (255, 255, 255); BLUSH = (255, 240, 236)
ss2.set_theme(style="light", bg1=CREAM, bg2=CREAM, dots=(222, 215, 202), card=WHITE, acc=RED,
              neg=RED, white=WHITE, grey=GREY, ink=INK, logo=GOLD, bar=RED, handle=INK,
              src=(140, 134, 122), credit_size=17, jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.2,
              font_head=f"{HERE}/fonts/Poppins-ExtraBold.ttf", font_body=f"{HERE}/fonts/Poppins-SemiBold.ttf")
from ss2 import *
from PIL import ImageFilter
from cutouts import load_cut, nice_sticker

NAME = "ajamvp"
DATE = ""
JERSEY = ""
SPEED = 1.2
SOURCE = "Sources: WNBA.com · AP · ESPN · Bleacher Report · StatMuse"
title, card = ed.title, ed.card
GAP = {"hook": 0.3, "one": 0.35, "two": 0.35, "three": 0.35, "four": 0.35, "take": 0.35}

SCENES = [
    ("hook",
     "Asia Wilson just did what no WNBA player ever had. And it puts her next to Michael Jordan.",
     "A'ja Wilson just did what no WNBA player ever had. And it puts her next to Michael Jordan."),
    ("one",
     "Three MVPs in a row. Twenty twenty-four, twenty-five, twenty-six. Nobody in WNBA history had ever done that.",
     "Three MVPs in a row. 2024, 2025, 2026. Nobody in WNBA history had ever done that."),
    ("two",
     "That's five MVPs. Same as Michael Jordan and Bill Russell. Only Kareem has more. No other WNBA player has more than three.",
     "That's five MVPs. Same as Michael Jordan and Bill Russell. Only Kareem has more. No other WNBA player has more than three."),
    ("three",
     "In twenty twenty-five, she won the scoring title, MVP, Defensive Player of the Year, Finals MVP, and the title. Nobody in the NBA or WNBA had ever done all five.",
     "In 2025, she won the scoring title, MVP, Defensive Player of the Year, Finals MVP, and the title. Nobody in the NBA or WNBA had ever done all five."),
    ("four",
     "Her career scoring average, twenty-two point one, is the highest in WNBA history.",
     "Her career scoring average, 22.1, is the highest in WNBA history."),
    ("take",
     "The take: she's already the greatest WNBA player ever. Most MVPs, highest scoring average, and she's only thirty. One more MVP ties Kareem.",
     "The take: she's already the greatest WNBA player ever. Most MVPs, highest scoring average, and she's only 30. One more MVP ties Kareem."),
    ("outro",
     "Is Asia the WNBA GOAT? Comment below, and follow Sports Sauce.",
     "Is A'ja the WNBA GOAT? Comment below, and follow Sports Sauce."),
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


CUES = [("hook", "tick", at("hook", "never")), ("hook", "boom", at("hook", "Jordan")),
        ("one", "tick", at("one", "2024")), ("one", "tick", at("one", "2025")), ("one", "boom", at("one", "2026")),
        ("one", "boom", at("one", "Nobody")),
        ("two", "boom", at("two", "five")), ("two", "tick", at("two", "Jordan")), ("two", "boom", at("two", "Kareem")),
        ("three", "riser", 0.0), ("three", "tick", at("three", "scoring")), ("three", "tick", at("three", "MVP,")),
        ("three", "tick", at("three", "Defensive")), ("three", "tick", at("three", "Finals")),
        ("three", "boom", at("three", "title.")), ("three", "crowd", at("three", "Nobody") + 0.3),
        ("four", "boom", at("four", "22.1")),
        ("take", "boom", at("take", "take:")), ("take", "tick", at("take", "ties")),
        ("outro", "tick", at("outro", "GOAT"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["wilson_a"], "one": ["wilson_b"], "two": ["wilson_a"], "three": ["wilson_b"],
                "four": ["wilson_a"], "take": ["wilson_b"], "outro": ["wilson_a"]}


def credit_line(sid):
    return ""


def draw_credits(d, sid):
    names = [PHOTO_CREDITS[s] for s in SCENE_PHOTOS.get(sid, []) if s in PHOTO_CREDITS]
    if not names: return
    text(d, (W // 2, H - 100), "Photo: " + " · ".join(names) + ", via Wikimedia Commons", M(18, 600), ss2.TH["src"], "mm")


def cut(slot, h):
    return load_cut(f"{HERE}/photos_{NAME}/_{slot}_cut.png", h)


def nsticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return nice_sticker(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); nice_sticker(c, layer, x, y, shadow); img.paste(c, (0, 0), c)


FOCUS = {"wilson_a": (0.45, 0.3), "wilson_b": (0.62, 0.35)}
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


def slide(lt, st, dist=500):
    return int((1 - min(1.0, back((lt - st) / 0.3))) * dist)


def count(lt, start, dur, target):
    if lt < start: return 0
    return target * ease((lt - start) / dur)


def trophy(d, cx, cy, s, col=GOLD):
    d.pieslice((cx - s, cy - s, cx + s, cy + s), 0, 180, fill=col)
    d.rectangle((cx - s, cy - 4, cx + s, cy + 2), fill=col)
    d.rectangle((cx - s // 6, cy + s - 4, cx + s // 6, cy + int(s * 1.5)), fill=col)
    d.rounded_rectangle((cx - s // 2, cy + int(s * 1.45), cx + s // 2, cy + int(s * 1.75)), 4, fill=col)


def only_tag(d, x, y, s="ONLY PLAYER EVER"):
    f = M(28, 800); w = tw(d, s, f) + 44
    d.rounded_rectangle((x, y, x + w, y + 54), 27, fill=INK)
    text(d, (x + w // 2, y + 28), s, f, GOLD, "mm")


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        title(d, 220, [[("A'ja Wilson did", "ink")], [("what ", "ink"), ("NO ONE", ("box", RED))], [("had ever done.", "ink")]], 92, a, dy)
        b = cut("wilson_a", 860)
        k = min(1.0, back((lt - 0.1) / 0.4)); x = int(W - b.width + 30 + (1 - k) * 500)
        nsticker(img, b, x, 1480 - b.height, RED); d = ImageDraw.Draw(img)
        s = at("hook", "Jordan") - 0.4
        if lt > s:
            x0 = 60 - slide(lt, s)
            card(d, (x0, 820, x0 + 500, 1080), fill=BLUSH)
            text(d, (x0 + 30, 870), "NOW SHE'S RIGHT", M(28, 800), GREY, "lm")
            text(d, (x0 + 30, 915), "NEXT TO...", M(28, 800), GREY, "lm")
            text(d, (x0 + 30, 1010), "MICHAEL JORDAN", A(46), RED, "lm")

    elif sid == "one":
        title(d, 220, [[("3 MVPs", ("box", RED)), (" in a row", "ink")]], 96, a, dy)
        only_tag(d, 80, 360)
        polaroid(img, v, "wilson_b", 540, 690, 760, 380, -3, prog, back(lt / 0.35)); d = ImageDraw.Draw(img)
        for j, yr in enumerate(["2024", "2025", "2026"]):
            s = at("one", yr) - 0.25
            if lt < s: continue
            x0 = 70 + j * 320; y = 960 + slide(lt, s, 300)
            card(d, (x0, y, x0 + 290, y + 220), fill=WHITE)
            trophy(d, x0 + 145, y + 60, 34)
            text(d, (x0 + 145, y + 170), yr, A(64), INK, "mm")
        stamp(img, "FIRST EVER", W // 2, 1300, lt, at("one", "Nobody") - 0.1, RED, 80, -5, fill=WHITE)

    elif sid == "two":
        title(d, 220, [[("5", ("box", RED)), (" MVPs.", "ink")]], 120, a, dy)
        b = cut("wilson_a", 760)
        k = min(1.0, back(lt / 0.4)); x = int(W - b.width + 90 + (1 - k) * 500)
        nsticker(img, b, x, 1480 - b.height, INK); d = ImageDraw.Draw(img)
        rows = [("Kareem Abdul-Jabbar", 6, SILVER, "Kareem"), ("A'ja Wilson", 5, RED, "five"),
                ("Michael Jordan", 5, SILVER, "Jordan"), ("Bill Russell", 5, SILVER, "Russell"),
                ("Next-best WNBA", 3, SILVER, "three")]
        order = [1, 4, 2, 3, 0]
        for rank, i in enumerate(order):
            name, n, col, key = rows[i]
            s = at("two", key) - 0.3
            if lt < s: continue
            y = 420 + i * 170; x0 = 60 - slide(lt, s)
            hi = i == 1
            card(d, (x0, y, x0 + 600, y + 145), fill=BLUSH if hi else WHITE, outline=RED if hi else INK)
            text(d, (x0 + 28, y + 50), name, M(32, 800), INK, "lm")
            for t in range(n):
                trophy(d, x0 + 48 + t * 70, y + 92, 20, GOLD if (hi or i == 0) else (200, 190, 160))
            text(d, (x0 + 570, y + 74), str(n), A(80), RED if hi else INK, "rm")
        if lt > at("two", "three") - 0.2:
            text(d, (70, 1300), "Next-most in WNBA: 3 (Swoopes, Leslie, L. Jackson)", M(22, 700), GREY, "lm")

    elif sid == "three":
        title(d, 220, [[("2025:", ("box", RED)), (" one season", "ink")]], 96, a, dy)
        polaroid(img, v, "wilson_b", 800, 560, 400, 260, 5, prog, back(lt / 0.35)); d = ImageDraw.Draw(img)
        items = [("scoring", "SCORING TITLE"), ("MVP,", "LEAGUE MVP"), ("Defensive", "DEFENSIVE PLAYER OF THE YEAR"),
                 ("Finals", "FINALS MVP"), ("title.", "WNBA CHAMPION")]
        for j, (key, lab) in enumerate(items):
            s = at("three", key) - 0.25
            if lt < s: continue
            y = 720 + j * 105; x0 = 60 - slide(lt, s)
            card(d, (x0, y, x0 + 820, y + 88), fill=WHITE)
            d.ellipse((x0 + 20, y + 16, x0 + 76, y + 72), fill=RED)
            d.line((x0 + 34, y + 44, x0 + 46, y + 57, x0 + 64, y + 30), fill=WHITE, width=7)
            text(d, (x0 + 100, y + 46), lab, M(34, 800), INK, "lm")
        stamp(img, "NEVER DONE IN NBA OR WNBA", W // 2, 1330, lt, at("three", "Nobody") - 0.1, RED, 50, -4, fill=WHITE)

    elif sid == "four":
        title(d, 220, [[("Career scoring", "ink")], [("average", ("box", RED))]], 92, a, dy)
        b = cut("wilson_a", 900)
        k = min(1.0, back(lt / 0.4)); x = max(int(-60 - (1 - k) * 500), -b.width + 60)
        nsticker(img, b, x, 1480 - b.height, GOLD); d = ImageDraw.Draw(img)
        s = at("four", "22.1") - 0.4
        if lt > s:
            x0 = 520 + slide(lt, s, 400)
            card(d, (x0, 560, x0 + 500, 900), fill=WHITE)
            text(d, (x0 + 250, 700), f"{count(lt, s, 0.9, 22.1):.1f}", A(150), RED, "mm")
            text(d, (x0 + 250, 830), "POINTS PER GAME", M(30, 800), GREY, "mm")
        if lt > at("four", "highest") - 0.3:
            x0 = 520 + slide(lt, at("four", "highest") - 0.3, 400)
            card(d, (x0, 940, x0 + 500, 1200), fill=BLUSH)
            text(d, (x0 + 30, 990), "No. 1 ALL-TIME", M(30, 800), RED, "lm")
            text(d, (x0 + 30, 1060), "2. Cynthia Cooper  21.0", M(28, 700), INK, "lm")
            text(d, (x0 + 30, 1110), "3. Breanna Stewart  20.5", M(28, 700), INK, "lm")
            text(d, (x0 + 30, 1160), "min. 100 games · StatMuse", M(20, 600), GREY, "lm")

    elif sid == "take":
        d.rounded_rectangle((60, 200 + dy, W - 60, 330 + dy), 20, fill=INK)
        text(d, (100, 265 + dy), "THE TAKE:", A(72), GOLD, "lm")
        polaroid(img, v, "wilson_b", 330, 700, 460, 340, -4, prog, back(lt / 0.35)); d = ImageDraw.Draw(img)
        s = at("take", "greatest") - 0.3
        if lt > s:
            x0 = 640 + slide(lt, s, 400)
            card(d, (x0, 480, x0 + 390, 900), fill=WHITE)
            text(d, (x0 + 30, 560), "GREATEST", A(62), RED, "lm")
            text(d, (x0 + 30, 640), "WNBA", A(62), INK, "lm")
            text(d, (x0 + 30, 720), "PLAYER", A(62), INK, "lm")
            text(d, (x0 + 30, 800), "EVER.", A(62), INK, "lm")
        facts = [("Most", "Most MVPs: 5"), ("highest", "Highest career PPG: 22.1"), ("30.", "Age: 30")]
        for j, (key, lab) in enumerate(facts):
            s2 = at("take", key) - 0.25
            if lt < s2: continue
            y = 990 + j * 95; x0 = 80 - slide(lt, s2)
            pill(d, x0, y, lab, 40, fg=WHITE, bgc=RED if j < 2 else INK)
        stamp(img, "1 MORE = KAREEM", W // 2, 1340, lt, at("take", "ties") - 0.4, RED, 62, -5, fill=WHITE)

    elif sid == "outro":
        title(d, 220, [[("WNBA", "ink")], [("GOAT?", ("box", RED))]], 130, a, dy)
        b = cut("wilson_a", 1000)
        k = min(1.0, back(lt / 0.4)); x = int(W - b.width - 20 + (1 - k) * 500)
        nsticker(img, b, x, 1480 - b.height, RED); d = ImageDraw.Draw(img)
        for j, lab in enumerate(["YES — it's A'ja", "NOT YET", "Someone else"]):
            s = 0.4 + j * 0.25
            if lt < s: continue
            y = 700 + j * 150; x0 = 60 - slide(lt, s)
            card(d, (x0, y, x0 + 470, y + 120), fill=BLUSH if j == 0 else WHITE)
            text(d, (x0 + 30, y + 62), lab, M(38, 800), RED if j == 0 else INK, "lm")
        if lt > at("outro", "follow") - 0.2:
            text(d, (70, 1200), "Comment below", M(30, 800), GREY, "lm"); text(d, (70, 1245), "Follow @sportssauce", M(30, 800), GREY, "lm")

    draw_credits(ImageDraw.Draw(img), sid)
