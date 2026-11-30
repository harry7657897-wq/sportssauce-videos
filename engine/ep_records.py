"""3 NBA records that will probably never be broken — light editorial style (evergreen)."""
import os, math, json as _json
import ss2
import ep_rodman2 as ed
import ep_fake3 as fk
HERE = os.path.dirname(os.path.abspath(__file__))
CREAM = (242, 238, 230); INK = (18, 18, 20); RED = (200, 16, 46); NAVY = (24, 44, 104)
GOLD = (253, 185, 39); GREY = (120, 114, 104); WHITE = (255, 255, 255); BLUSH = (255, 240, 236)
ss2.set_theme(style="light", bg1=CREAM, bg2=CREAM, dots=(220, 214, 202), card=WHITE, acc=RED,
              neg=RED, white=WHITE, grey=GREY, ink=INK, logo=GOLD, bar=RED, handle=INK,
              src=(138, 132, 122), credit_size=17, jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.2,
              font_head=f"{HERE}/fonts/Poppins-ExtraBold.ttf", font_body=f"{HERE}/fonts/Poppins-SemiBold.ttf")
from ss2 import *

NAME = "records"
DATE = ""
JERSEY = ""
SPEED = 1.12
SOURCE = "Sources: NBA.com · Basketball-Reference · AP"
fk.FOCUS.update({"mj_97": (0.5, 0.3), "lbj_a": (0.3, 0.2), "wilt": (0.5, 0.3), "mj_84": (0.45, 0.3)})
title, sticker, card = ed.title, ed.sticker, ed.card
polaroid, stamp, count = fk.polaroid, fk.stamp, fk.count
GAP = {"hook": 0.3, "one": 0.35, "two": 0.35, "three": 0.35}

SCENES = [
    ("hook",
     "Three NBA records that will probably never be broken. Number three has stood for over sixty years.",
     "3 NBA records that will probably never be broken. Number 3 has stood for over 60 years."),
    ("one",
     "Number one. Michael Jordan won ten scoring titles. Nobody else has more than seven. And the most by any active player? Kevin Durant, with four.",
     "Number 1. Michael Jordan won 10 scoring titles. Nobody else has more than 7. And the most by any active player? Kevin Durant, with 4."),
    ("two",
     "Number two. LeBron James is the only player ever to score forty thousand points. Second place all-time? Kareem Abdul-Jabbar, with thirty-eight thousand, three hundred eighty-seven.",
     "Number 2. LeBron James is the only player ever to score 40,000 points. Second place all-time? Kareem Abdul-Jabbar, with 38,387."),
    ("three",
     "Number three. Wilt Chamberlain scored one hundred points in a single game, in nineteen sixty-two. The closest anyone has come since? Bam Adebayo's eighty-three, in twenty twenty-six.",
     "Number 3. Wilt Chamberlain scored 100 points in a single game, in 1962. The closest anyone has come since? Bam Adebayo's 83, in 2026."),
    ("outro",
     "So which record falls first, if any? Comment one, two, or three, and follow Sports Sauce for more.",
     "So which record falls first, if any? Comment 1, 2, or 3, and follow Sports Sauce for more."),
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


CUES = [("hook", "boom", at("hook", "never")), ("hook", "riser", at("hook", "stood") - 0.6),
        ("one", "boom", at("one", "10")), ("one", "tick", at("one", "7.")), ("one", "tick", at("one", "Durant")),
        ("two", "tick", at("two", "40,000")), ("two", "boom", at("two", "40,000") + 0.9), ("two", "tick", at("two", "38,387")),
        ("three", "boom", at("three", "100")), ("three", "tick", at("three", "Bam")), ("three", "crowd", at("three", "83,") + 0.3),
        ("outro", "tick", at("outro", "1,")), ("outro", "tick", at("outro", "2,")), ("outro", "tick", at("outro", "3,"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["mj_97", "lbj_a", "wilt"], "one": ["mj_97"], "two": ["lbj_b"], "three": ["wilt"],
                "outro": ["mj_84", "lbj_a", "wilt"]}


def credit_line(sid): return ""


def draw_credits(d, sid):
    names = []
    for s in SCENE_PHOTOS.get(sid, []):
        c = PHOTO_CREDITS.get(s)
        if c and c not in names: names.append(c)
    if not names: return
    f = M(17, 600); col = ss2.TH["src"]
    full = "Photos: " + " · ".join(names) + ", via Wikimedia Commons"
    if tw(d, full, f) <= W - 80:
        text(d, (W // 2, H - 100), full, f, col, "mm"); return
    l1 = "Photos: " + " · ".join(names[:2]); l2 = " · ".join(names[2:]) + ", via Wikimedia Commons"
    text(d, (W // 2, H - 121), l1, f, col, "mm"); text(d, (W // 2, H - 98), l2, f, col, "mm")


CUTFILE = {"mj_84": "_mj_84_cut2.png"}
_cut = {}
def cut(slot, height):
    k = (slot, height)
    if k not in _cut:
        c = Image.open(f"{HERE}/photos_{NAME}/" + CUTFILE.get(slot, f"_{slot}_cut.png")).convert("RGBA")
        c = c.crop(c.getbbox())
        _cut[k] = c.resize((int(c.width * height / c.height), height), Image.LANCZOS)
    return _cut[k]


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def rec_title(d, n, sub, a, dy):
    title(d, 230, [[("RECORD ", "ink"), (f"#{n}", ("box", RED))], [(sub, "ink")]], 92, a, dy)


def bars(d, img, lt, rows, x0, y0, w, maxv, bh=86, gap=30):
    for i, (nm, val, col, st, label) in enumerate(rows):
        if lt < st: continue
        y = y0 + i * (bh + gap)
        k = ease((lt - st) / 0.5)
        text(d, (x0, y - 4), nm, M(26, 700), GREY, "ls")
        bw = int(w * val / maxv * k)
        d.rounded_rectangle((x0, y + 8, x0 + max(bw, 24), y + 8 + bh - 30), 16, fill=col)
        text(d, (x0 + max(bw, 24) + 14, y + 8 + (bh - 30) // 2), label if k > 0.95 else str(int(val * k)),
             A(44), col if col != GOLD else INK, "lm")


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        title(d, 230, [[("3 NBA records", "ink")], [("never ", ("box", RED)), ("broken.", "ink")]], 96, a, dy)
        for i, (slot, cx, cy, rot) in enumerate([("mj_97", 250, 860, -8), ("wilt", 830, 860, 7), ("lbj_a", 540, 820, 0)]):
            polaroid(img, v, slot, cx, cy, 340, 420, rot, prog, back((lt - 0.15 - i * 0.25) / 0.35))
        stamp(img, "UNBREAKABLE?", W // 2, 1190, lt, at("hook", "never") + 0.2, RED, 78, -6, fill=WHITE)
        d = ImageDraw.Draw(img)
        if lt > at("hook", "stood") - 0.3:
            pill(d, W // 2, 1350, "#3 has stood since 1962", 40, fg=INK, bgc=GOLD, anchor="m")

    elif sid == "one":
        rec_title(d, 1, "Michael Jordan", a, dy)
        m = cut("mj_97", 900)
        sticker(img, m, W - m.width + 60, 1440 - m.height, RED); d = ImageDraw.Draw(img)
        st = at("one", "10") - 0.3
        if lt > st:
            x0 = 60 - slide(lt, st, 500)
            card(d, (x0, 520, x0 + 520, 800))
            punch(d, (x0 + 40, 650), "10", 170, lt, st, RED, anchor="lm")
            text(d, (x0 + 250, 630), "SCORING", M(34, 800), INK, "lm")
            text(d, (x0 + 250, 680), "TITLES", M(34, 800), INK, "lm")
            text(d, (x0 + 40, 760), "Most in NBA history", M(24, 700), GREY, "lm")
        rows = [("MICHAEL JORDAN", 10, RED, at("one", "7.") - 0.6, "10"), ("NEXT BEST", 7, NAVY, at("one", "7.") - 0.3, "7"),
                ("BEST ACTIVE: K. DURANT", 4, GOLD, at("one", "Durant") - 0.2, "4")]
        if lt > rows[0][3]:
            card(d, (60, 840, 600, 1300))
            bars(d, img, lt, rows, 100, 920, 380, 10)

    elif sid == "two":
        rec_title(d, 2, "LeBron James", a, dy)
        l = cut("lbj_b", 900)
        sticker(img, l, W - l.width + 120, 1440 - l.height, NAVY); d = ImageDraw.Draw(img)
        st = at("two", "40,000") - 0.4
        if lt > st:
            x0 = 60 - slide(lt, st, 500)
            card(d, (x0, 520, x0 + 560, 800))
            text(d, (x0 + 40, 570), "CAREER POINTS", M(28, 700), GREY, "lm")
            n = count(lt, st, 1.1, 40000)
            text(d, (x0 + 40, 680), f"{n:,}+", A(110), NAVY if n < 40000 else RED, "lm")
            text(d, (x0 + 40, 760), "Only player ever", M(26, 700), INK, "lm")
        st2 = at("two", "Kareem") - 0.3
        if lt > st2:
            x0 = 60 - slide(lt, st2, 500)
            card(d, (x0, 840, x0 + 560, 1080))
            text(d, (x0 + 40, 890), "NO. 2 ALL-TIME", M(28, 700), GREY, "lm")
            text(d, (x0 + 40, 960), "Kareem Abdul-Jabbar", M(34, 800), INK, "lm")
            text(d, (x0 + 40, 1030), f"{count(lt, at('two', '38,387') - 0.3, 0.8, 38387):,}", A(64), INK, "lm")
        if lt > at("two", "38,387") + 0.6:
            pill(d, 60, 1140, "First to 40K: March 2, 2024", 32, fg=INK, bgc=GOLD)

    elif sid == "three":
        rec_title(d, 3, "Wilt Chamberlain", a, dy)
        w_ = cut("wilt", 860)
        sticker(img, w_, -40, 1440 - w_.height, GOLD); d = ImageDraw.Draw(img)
        st = at("three", "100") - 0.2
        if lt > st:
            x0 = W - 470 + slide(lt, st, 500)
            card(d, (x0, 520, x0 + 420, 760))
            text(d, (x0 + 34, 566), "POINTS · ONE GAME", M(24, 700), GREY, "lm")
            punch(d, (x0 + 34, 668), "100", 130, lt, st, RED, anchor="lm")
            text(d, (x0 + 34, 732), "March 2, 1962", M(24, 700), INK, "lm")
        sb = at("three", "Bam") - 0.4
        if lt > sb:
            x0 = W - 470 + slide(lt, sb, 500)
            card(d, (x0, 790, x0 + 420, 1160))
            text(d, (x0 + 34, 836), "TOP SCORING GAMES", M(24, 700), GREY, "lm")
            for i, (nm, val, col) in enumerate([("Wilt", 100, RED), ("Bam", 83, NAVY), ("Kobe", 81, INK)]):
                y = 890 + i * 88; k = ease((lt - sb - i * 0.15) / 0.4)
                text(d, (x0 + 34, y + 26), nm, M(28, 800), INK, "lm")
                bw = int(220 * val / 100 * k)
                d.rounded_rectangle((x0 + 130, y + 6, x0 + 130 + max(bw, 10), y + 46), 12, fill=col)
                if k > 0.9: text(d, (x0 + 140 + bw, y + 27), str(val), A(34), col, "lm")
        if lt > at("three", "83,") + 0.5:
            pill(d, W - 470, 1200, "Still 17 points short", 32, fg=INK, bgc=GOLD)

    elif sid == "outro":
        title(d, 230, [[("Which falls", "ink")], [("first?", ("box", RED))]], 108, a, dy)
        rows = [("mj_84", "MJ: 10 scoring titles", RED), ("lbj_a", "LeBron: 40,000 points", NAVY),
                ("wilt", "Wilt: 100 in one game", GOLD)]
        for i, (slot, s, col) in enumerate(rows):
            st = 0.2 + i * 0.25
            if lt < st: continue
            y = 520 + i * 250
            x0 = 60 + slide(lt, st, 400)
            card(d, (x0, y, W - 60, y + 220))
            ph = v.photos.ken(slot, (180, 180), prog, focus=fk.FOCUS.get(slot, (0.5, 0.3)), zoom=(1.0, 1.05))
            img.paste(ph, (x0 + 20, y + 20)); d = ImageDraw.Draw(img)
            d.ellipse((x0 + 150, y + 140, x0 + 220, y + 210), fill=col, outline=WHITE, width=5)
            text(d, (x0 + 185, y + 176), str(i + 1), A(40), INK if col == GOLD else WHITE, "mm")
            text(d, (x0 + 240, y + 110), s, A(38), INK, "lm")
        if lt > at("outro", "follow") - 0.2:
            text(d, (W // 2, 1340), "Comment 1, 2 or 3 · Follow @sportssauce", M(32, 700), GREY, "mm")

    draw_credits(ImageDraw.Draw(img), sid)
