"""3 NFL records that may never be broken — light editorial style (evergreen)."""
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

NAME = "nflrecords"
DATE = ""
JERSEY = ""
SPEED = 1.12
SOURCE = "Sources: ESPN · Pro-Football-Reference · NFL.com · AP"
fk.FOCUS.update({"emmitt_b": (0.5, 0.25), "rice_a": (0.5, 0.3), "brady_b": (0.5, 0.25), "emmitt_a": (0.45, 0.25), "brady_a": (0.5, 0.25), "mahomes_c": (0.5, 0.25)})
from cutouts import load_cut, nice_sticker
title, sticker, card = ed.title, ed.sticker, ed.card
polaroid, stamp, count = fk.polaroid, fk.stamp, fk.count
GAP = {"hook": 0.3, "one": 0.35, "two": 0.35, "three": 0.35}

SCENES = [
    ("hook",
     "Three NFL records that may never be broken. Number three is more than double second place.",
     "3 NFL records that may never be broken. Number 3 is more than double second place."),
    ("one",
     "Number one. Emmitt Smith ran for eighteen thousand, three hundred fifty-five career yards. Second place? Walter Payton, sixteen hundred twenty-nine yards behind. You'd need fifteen hundred yards a year for twelve straight seasons.",
     "Number 1. Emmitt Smith ran for 18,355 career yards. Second place? Walter Payton, 1,629 yards behind. You'd need 1,500 yards a year for 12 straight seasons."),
    ("two",
     "Number two. Jerry Rice caught one hundred ninety-seven touchdown passes. Randy Moss is second, with one hundred fifty-six. That's forty-one more than anyone else.",
     "Number 2. Jerry Rice caught 197 touchdown passes. Randy Moss is second, with 156. That's 41 more than anyone else."),
    ("three",
     "Number three. Tom Brady won thirty-five playoff games. Second place is Patrick Mahomes, with seventeen. Brady has more than double.",
     "Number 3. Tom Brady won 35 playoff games. Second place is Patrick Mahomes, with 17. Brady has more than double."),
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



CUES = [("hook", "boom", at("hook", "never")), ("hook", "riser", at("hook", "double") - 0.8),
        ("one", "boom", at("one", "18,355")), ("one", "tick", at("one", "Payton")), ("one", "tick", at("one", "1,500")),
        ("two", "boom", at("two", "197")), ("two", "tick", at("two", "156.")), ("two", "crowd", at("two", "41") + 0.3),
        ("three", "boom", at("three", "35")), ("three", "tick", at("three", "Mahomes")), ("three", "boom", at("three", "double")),
        ("outro", "tick", at("outro", "1,")), ("outro", "tick", at("outro", "2,")), ("outro", "tick", at("outro", "3,"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["emmitt_b", "rice_a", "brady_b"], "one": ["emmitt_a"], "two": ["rice_a"],
                "three": ["brady_a", "mahomes_c"], "outro": ["emmitt_b", "rice_a", "brady_b"]}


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


def nsticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return nice_sticker(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); nice_sticker(c, layer, x, y, shadow); img.paste(c, (0, 0), c)


def cut(slot, height):
    return load_cut(f"{HERE}/photos_{NAME}/_{slot}_cut.png", height)


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def rec_title(d, n, sub, a, dy):
    title(d, 230, [[("RECORD ", "ink"), (f"#{n}", ("box", RED))], [(sub, "ink")]], 92, a, dy)


def hbars(d, lt, st, x0, y0, rows, maxv, wmax=300):
    for i, (nm, val, col) in enumerate(rows):
        y = y0 + i * 88; k = ease((lt - st - i * 0.15) / 0.4)
        if lt < st: return
        text(d, (x0, y + 26), nm, M(28, 800), INK, "lm")
        bw = int(wmax * val / maxv * k)
        d.rounded_rectangle((x0 + 120, y + 6, x0 + 120 + max(bw, 10), y + 46), 12, fill=col)
        if k > 0.9: text(d, (x0 + 132 + bw, y + 27), f"{val:,}", A(34), col if col != GOLD else INK, "lm")


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        title(d, 230, [[("3 NFL records", "ink")], [("never ", ("box", RED)), ("broken?", "ink")]], 96, a, dy)
        for i, (slot, cx, cy, rot) in enumerate([("emmitt_b", 250, 860, -8), ("brady_b", 830, 860, 7), ("rice_a", 540, 820, 0)]):
            polaroid(img, v, slot, cx, cy, 340, 420, rot, prog, back((lt - 0.15 - i * 0.25) / 0.35))
        stamp(img, "UNBREAKABLE?", W // 2, 1190, lt, at("hook", "never") + 0.2, RED, 78, -6, fill=WHITE)
        d = ImageDraw.Draw(img)
        if lt > at("hook", "double") - 0.5:
            pill(d, W // 2, 1350, "#3 is more than double 2nd place", 40, fg=INK, bgc=GOLD, anchor="m")

    elif sid == "one":
        rec_title(d, 1, "Emmitt Smith", a, dy)
        m = cut("emmitt_a", 880)
        nsticker(img, m, W - m.width + 90, 1440 - m.height, NAVY); d = ImageDraw.Draw(img)
        st = at("one", "18,355") - 0.4
        if lt > st:
            x0 = 60 - slide(lt, st, 500)
            card(d, (x0, 520, x0 + 560, 800))
            text(d, (x0 + 40, 570), "CAREER RUSHING YARDS", M(26, 700), GREY, "lm")
            n = count(lt, st, 1.0, 18355)
            text(d, (x0 + 40, 680), f"{n:,}", A(110), NAVY if n < 18355 else RED, "lm")
            text(d, (x0 + 40, 760), "NFL record since 2002", M(26, 700), INK, "lm")
        sb = at("one", "Payton") - 0.4
        if lt > sb:
            x0 = 60 - slide(lt, sb, 500)
            card(d, (x0, 840, x0 + 560, 1100))
            text(d, (x0 + 40, 886), "ALL-TIME RUSHING", M(24, 700), GREY, "lm")
            hbars(d, lt, sb, x0 + 40, 920, [("Smith", 18355, RED), ("Payton", 16726, NAVY)], 18355, 230)
        if lt > at("one", "1,500") - 0.3:
            pill(d, 60, 1150, "1,500 yds x 12 seasons", 34, fg=INK, bgc=GOLD)

    elif sid == "two":
        rec_title(d, 2, "Jerry Rice", a, dy)
        polaroid(img, v, "rice_a", 800, 1000, 380, 500, 5, prog, back((lt - 0.1) / 0.35)); d = ImageDraw.Draw(img)
        st = at("two", "197") - 0.3
        if lt > st:
            x0 = 60 - slide(lt, st, 500)
            card(d, (x0, 520, x0 + 520, 800))
            punch(d, (x0 + 40, 650), "197", 150, lt, st, RED, anchor="lm")
            text(d, (x0 + 300, 630), "TD", M(34, 800), INK, "lm")
            text(d, (x0 + 300, 680), "CATCHES", M(34, 800), INK, "lm")
            text(d, (x0 + 40, 760), "Most in NFL history", M(24, 700), GREY, "lm")
        sb = at("two", "Moss") - 0.4
        if lt > sb:
            x0 = 60 - slide(lt, sb, 500)
            card(d, (x0, 840, x0 + 520, 1100))
            text(d, (x0 + 40, 886), "RECEIVING TDs", M(24, 700), GREY, "lm")
            hbars(d, lt, sb, x0 + 40, 920, [("Rice", 197, RED), ("Moss", 156, NAVY)], 197, 230)
        if lt > at("two", "41") - 0.2:
            pill(d, 60, 1150, "+41 over No. 2", 40, fg=INK, bgc=GOLD)

    elif sid == "three":
        rec_title(d, 3, "Tom Brady", a, dy)
        b = cut("brady_a", 860)
        nsticker(img, b, -40, 1440 - b.height, RED); d = ImageDraw.Draw(img)
        st = at("three", "35") - 0.2
        if lt > st:
            x0 = W - 470 + slide(lt, st, 500)
            card(d, (x0, 520, x0 + 420, 760))
            text(d, (x0 + 34, 566), "PLAYOFF WINS", M(26, 700), GREY, "lm")
            punch(d, (x0 + 34, 668), "35", 130, lt, st, RED, anchor="lm")
            text(d, (x0 + 34, 732), "Most ever by a QB", M(24, 700), INK, "lm")
        sb = at("three", "Mahomes") - 0.5
        if lt > sb:
            x0 = W - 470 + slide(lt, sb, 500)
            card(d, (x0, 790, x0 + 420, 1180))
            text(d, (x0 + 34, 836), "NO. 2 ALL-TIME", M(24, 700), GREY, "lm")
            ph = v.photos.ken("mahomes_c", (150, 150), prog, focus=fk.FOCUS.get("mahomes_c", (0.5, 0.3)), zoom=(1.0, 1.05))
            img.paste(ph, (x0 + 34, 870)); d = ImageDraw.Draw(img)
            text(d, (x0 + 200, 915), "Patrick", M(30, 800), INK, "lm")
            text(d, (x0 + 200, 960), "Mahomes", M(30, 800), INK, "lm")
            text(d, (x0 + 34, 1100), str(count(lt, sb + 0.3, 0.6, 17)), A(90), NAVY, "lm")
            text(d, (x0 + 150, 1100), "wins", M(32, 700), GREY, "lm")
        if lt > at("three", "double") - 0.4:
            stamp(img, "2X", W - 260, 1290, lt, at("three", "double") - 0.4, RED, 80, 6, fill=WHITE)
            d = ImageDraw.Draw(img)

    elif sid == "outro":
        title(d, 230, [[("Which falls", "ink")], [("first?", ("box", RED))]], 108, a, dy)
        rows = [("emmitt_b", "Emmitt: 18,355 rush yds", NAVY), ("rice_a", "Rice: 197 TD catches", RED),
                ("brady_b", "Brady: 35 playoff wins", GOLD)]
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
