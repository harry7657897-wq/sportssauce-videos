"""WNBA records that may never be broken — records format: dark navy gradient + gold, Anton counters, coral accent."""
import os, json as _json
import ss2
HERE = os.path.dirname(os.path.abspath(__file__))
NAV1 = (16, 30, 72); NAV2 = (4, 8, 24); GOLD = (250, 190, 40); WHITE = (248, 246, 240)
GREY = (150, 164, 196); CARD = (28, 46, 96); CORAL = (255, 112, 88); INK = (10, 12, 20)
ss2.set_theme(bg1=NAV1, bg2=NAV2, card=CARD, acc=GOLD, neg=CORAL, white=WHITE, grey=GREY, ink=INK,
              bar=GOLD, handle=GOLD, src=(120, 138, 178), credit_size=17, jersey_alpha=0,
              music="lofi", music_level=0.13, sfx_level=0.22)
from ss2 import *
from cutouts import load_cut, nice_sticker as _ns


def nice_sticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return _ns(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); _ns(c, layer, x, y, shadow); img.paste(c, (0, 0), c)


NAME = "wnbarec"
DATE = ""
JERSEY = ""
SPEED = 1.15
SOURCE = "Sources: WNBA.com · StatMuse · ESPN · NBC Sports"
GAP = {"hook": 0.3, "comets": 0.3, "cooper": 0.3, "taurasi": 0.3, "take": 0.3}

SCENES = [
    ("hook",
     "Four straight titles. Four straight Finals MVPs. A scoring lead of more than two thousand points. These WNBA records may never fall.",
     "4 straight titles. 4 straight Finals MVPs. A scoring lead of more than 2,000 points. These WNBA records may never fall."),
    ("comets",
     "Record one. The Houston Comets won the first four WNBA titles, ninety-seven to two thousand. Since then, no team has won even three straight.",
     "Record 1. The Houston Comets won the first 4 WNBA titles, 1997 to 2000. Since then, no team has won even 3 straight."),
    ("cooper",
     "Record two. Cynthia Cooper was Finals MVP in all four. Nobody else has more than two.",
     "Record 2. Cynthia Cooper was Finals MVP in all 4. Nobody else has more than 2."),
    ("taurasi",
     "Record three. Diana Taurasi, ten thousand, six hundred forty-six points. Tina Charles is second, two thousand, two hundred fifty back.",
     "Record 3. Diana Taurasi, 10,646 points. Tina Charles is second, 2,250 back."),
    ("take",
     "The take: only number three falls, and Asia Wilson breaks it. She needs three thousand, eight hundred fifty-four more. At her career pace, that's about one hundred seventy-five games.",
     "The take: only number 3 falls, and A'ja Wilson breaks it. She needs 3,854 more. At her career pace, that's about 175 games."),
    ("outro",
     "Which falls first? Comment one, two, or three, and follow Sports Sauce for more.",
     "Which falls first? Comment 1, 2, or 3, and follow Sports Sauce for more."),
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


CUES = [("hook", "boom", 0.1), ("hook", "boom", at("hook", "MVPs") - 0.6), ("hook", "riser", max(0.0, at("hook", "never") - 1.2)),
        ("hook", "boom", at("hook", "never")),
        ("comets", "tick", at("comets", "first")), ("comets", "tick", at("comets", "2000.")), ("comets", "boom", at("comets", "even")),
        ("cooper", "boom", at("cooper", "all")), ("cooper", "tick", at("cooper", "more")),
        ("taurasi", "boom", at("taurasi", "10,646")), ("taurasi", "tick", at("taurasi", "Charles")), ("taurasi", "boom", at("taurasi", "2,250")),
        ("take", "whoosh", 0.0), ("take", "boom", at("take", "Wilson")), ("take", "tick", at("take", "3,854")), ("take", "crowd", at("take", "175") - 0.2),
        ("outro", "tick", at("outro", "1,")), ("outro", "tick", at("outro", "2,")), ("outro", "tick", at("outro", "3,"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"take": ["wilson_a"]}


def draw_credits(d, sid):
    names = [PHOTO_CREDITS[s] for s in SCENE_PHOTOS.get(sid, []) if s in PHOTO_CREDITS]
    if not names: return
    text(d, (W // 2, H - 128), "Photo: A'ja Wilson · " + " · ".join(names) + ", via Wikimedia Commons", M(17, 600), ss2.TH["src"], "mm")


def cut(h): return load_cut(f"{HERE}/photos_{NAME}/_wilson_a_cut.png", h)


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def big_title(d, y, lines, size, a, dy, x=80):
    f = A(size)
    for line in lines:
        xx = x
        for s, c in line:
            c = tuple(int(v * a + NAV1[i] * (1 - a)) for i, v in enumerate(c))
            text(d, (xx, y + dy), s, f, c); xx += tw(d, s, f)
        y += int(size * 1.05)
    return y


def dcard(d, box, fill=CARD, outline=None, r=26):
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=5 if outline else 0)


def count(lt, st, dur, a0, a1):
    if lt < st: return a0
    return int(round(a0 + (a1 - a0) * ease((lt - st) / dur)))


def rec_head(d, n, a, dy):
    big_title(d, 190, [[("RECORD ", WHITE), (f"#{n}", GOLD)]], 120, a, dy)


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        rows = [("4", "STRAIGHT TITLES", 0.0), ("4", "STRAIGHT FINALS MVPs", at("hook", "Finals") - 0.4),
                ("2,000+", "POINT LEAD ON NO. 2", at("hook", "scoring") - 0.3)]
        for i, (big, lab, st) in enumerate(rows):
            if lt < st: continue
            y = 260 + i * 250; x0 = 60 - slide(lt, st, 600)
            dcard(d, (x0, y, W - 60, y + 210), fill=CARD if i < 2 else (70, 56, 20), outline=GOLD if i == 2 else None)
            punch(d, (x0 + 40, y + 110), big, 150 if i < 2 else 120, lt, st, GOLD, anchor="lm")
            text(d, (x0 + (190 if i < 2 else 400), y + 110), lab, M(38 if i < 2 else 30, 900), WHITE, "lm")
        st = at("hook", "never") - 0.4
        if lt > st:
            sc = back(min(1.0, (lt - st) / 0.3))
            f = A(int(120 * (0.6 + 0.4 * sc)))
            text(d, (W // 2, 1110), "NEVER BROKEN?", f, CORAL, "mm")
            text(d, (W // 2, 1230), "WNBA EDITION", M(36, 900), GREY, "mm")

    elif sid == "comets":
        rec_head(d, 1, a, dy)
        if lt > 0.3:
            text(d, (80, 360), "Houston Comets: the only", M(40, 800), WHITE, "lm")
            text(d, (80, 412), "WNBA three-peat (and four-peat)", M(40, 800), GOLD, "lm")
        st = at("comets", "first") - 0.4
        n = 4; gap = 20; bw = (W - 120 - gap * (n - 1)) / n
        for j, yr in enumerate(["1997", "1998", "1999", "2000"]):
            if lt < st + j * 0.18: continue
            bx = int(60 + j * (bw + gap)); k = back(min(1.0, (lt - st - j * 0.18) / 0.3))
            top = 500 + int((1 - k) * 60)
            d.rounded_rectangle((bx, top, int(bx + bw), top + 260), 22, fill=GOLD)
            text(d, (int(bx + bw / 2), top + 95), "TITLE", M(30, 900), INK, "mm")
            text(d, (int(bx + bw / 2), top + 180), yr, A(68), INK, "mm")
        st2 = at("comets", "Since") - 0.4
        if lt > st2:
            x0 = 60 - slide(lt, st2, 600)
            dcard(d, (x0, 820, W - 60, 1200), outline=CORAL)
            text(d, (x0 + 40, 870), "BEST STREAK SINCE 2000", M(28, 900), GREY, "lm")
            text(d, (x0 + 40, 990), "2", A(170), CORAL, "lm")
            text(d, (x0 + 170, 950), "in a row", M(40, 900), WHITE, "lm")
            text(d, (x0 + 170, 1010), "Sparks 2001-02 · Aces 2022-23", M(30, 700), GREY, "lm")
            if lt > at("comets", "even") - 0.3:
                pill(d, x0 + 40, 1110, "Nobody has even reached 3", 34, fg=INK, bgc=CORAL)

    elif sid == "cooper":
        rec_head(d, 2, a, dy)
        if lt > 0.3:
            text(d, (80, 360), "Cynthia Cooper, Comets", M(42, 900), WHITE, "lm")
            text(d, (80, 412), "Finals MVP in all 4 title runs", M(36, 800), GREY, "lm")
        st = at("cooper", "all") - 0.5
        for j, yr in enumerate(["1997", "1998", "1999", "2000"]):
            if lt < st + j * 0.15: continue
            cx = 160 + j * 254; cy = 600; k = back(min(1.0, (lt - st - j * 0.15) / 0.3))
            r = int(105 * k)
            d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=GOLD)
            if k > 0.6:
                text(d, (cx, cy - 25), "MVP", M(30, 900), INK, "mm")
                text(d, (cx, cy + 30), yr, A(46), INK, "mm")
        sb = at("cooper", "Nobody") - 0.4
        if lt > sb:
            x0 = 60 - slide(lt, sb, 600)
            dcard(d, (x0, 770, W - 60, 1220))
            text(d, (x0 + 40, 820), "MOST FINALS MVPs EVER", M(28, 900), GREY, "lm")
            rows = [("COOPER", 4, GOLD), ("NEXT BEST", 2, CORAL)]
            for i, (nm, val, col) in enumerate(rows):
                y = 880 + i * 120; k = ease((lt - sb - i * 0.2) / 0.5)
                if k <= 0: continue
                text(d, (x0 + 40, y + 40), nm, M(34, 900), WHITE, "lm")
                bw = int(560 * val / 4 * k)
                d.rounded_rectangle((x0 + 290, y + 8, x0 + 290 + max(bw, 20), y + 72), 16, fill=col)
                if k > 0.9: text(d, (x0 + 310 + bw, y + 42), str(val), A(60), col, "lm")
            if lt > at("cooper", "more") - 0.2:
                text(d, (x0 + 40, 1160), "Leslie · Taurasi · Fowles · Stewart · Wilson: 2 each", M(26, 700), GREY, "lm")

    elif sid == "taurasi":
        rec_head(d, 3, a, dy)
        if lt > 0.3:
            text(d, (80, 360), "Diana Taurasi, career points", M(42, 900), WHITE, "lm")
            text(d, (80, 412), "Regular season · retired 2025", M(32, 800), GREY, "lm")
        st = at("taurasi", "10,646") - 0.4
        if lt > st:
            x0 = 60 - slide(lt, st, 600)
            dcard(d, (x0, 480, W - 60, 760), fill=GOLD)
            text(d, (x0 + 40, 530), "ALL-TIME NO. 1", M(30, 900), INK, "lm")
            n = count(lt, st, 1.0, 0, 10646)
            text(d, (x0 + 40, 660), f"{n:,}", A(170), INK, "lm")
        sb = at("taurasi", "Charles") - 0.5
        if lt > sb:
            x0 = 60 - slide(lt, sb, 600)
            dcard(d, (x0, 800, W - 60, 1060))
            rows = [("TAURASI", 10646, GOLD), ("CHARLES", 8396, GREY)]
            for i, (nm, val, col) in enumerate(rows):
                y = 830 + i * 105; k = ease((lt - sb - i * 0.2) / 0.5)
                if k <= 0: continue
                text(d, (x0 + 40, y + 40), nm, M(30, 900), WHITE, "lm")
                bw = int(430 * val / 10646 * k)
                d.rounded_rectangle((x0 + 250, y + 10, x0 + 250 + max(bw, 20), y + 70), 16, fill=col)
                if k > 0.9: text(d, (x0 + 266 + bw, y + 41), f"{val:,}", A(46), col, "lm")
        if lt > at("taurasi", "2,250") - 0.3:
            st3 = at("taurasi", "2,250") - 0.3
            sc = back(min(1.0, (lt - st3) / 0.3))
            text(d, (W // 2, 1180), "+2,250", A(int(150 * (0.6 + 0.4 * sc))), CORAL, "mm")

    elif sid == "take":
        big_title(d, 190, [[("THE ", WHITE), ("TAKE:", GOLD)]], 130, a, dy)
        k = cut(900)
        nice_sticker(img, k, W - k.width + 140 + slide(lt, 0.2, 300), 1470 - k.height, GOLD); d = ImageDraw.Draw(img)
        if lt > 0.3:
            text(d, (80, 380), "Only #3 falls —", M(50, 900), WHITE, "lm")
            text(d, (80, 446), "and A'ja breaks it.", M(50, 900), GOLD, "lm")
        st = at("take", "3,854") - 0.4
        if lt > st:
            x0 = 60 - slide(lt, st, 500)
            dcard(d, (x0, 540, x0 + 500, 820))
            text(d, (x0 + 36, 590), "POINTS TO GO", M(28, 900), GREY, "lm")
            text(d, (x0 + 36, 710), f"{count(lt, st, 0.8, 0, 3854):,}", A(140), WHITE, "lm")
            text(d, (x0 + 36, 790), "Now 6,792 in 308 games", M(26, 800), GREY, "lm")
        st = at("take", "175") - 0.4
        if lt > st:
            x0 = 60 - slide(lt, st, 500)
            dcard(d, (x0, 860, x0 + 500, 1140), fill=GOLD)
            text(d, (x0 + 36, 910), "AT 22.1 PPG", M(28, 900), INK, "lm")
            text(d, (x0 + 36, 1030), f"~{count(lt, st, 0.7, 0, 175)}", A(140), INK, "lm")
            text(d, (x0 + 340, 1030), "games", M(36, 900), INK, "lm")

    elif sid == "outro":
        big_title(d, 190, [[("WHICH FALLS", WHITE)], [("FIRST?", GOLD)]], 120, a, dy)
        opts = [("1", "COMETS: 4 STRAIGHT TITLES"), ("2", "COOPER: 4 FINALS MVPs"), ("3", "TAURASI: 10,646 PTS")]
        for i, (l, s) in enumerate(opts):
            st = 0.3 + i * 0.25
            if lt < st: continue
            y = 500 + i * 170; x0 = 60 - slide(lt, st, 500)
            dcard(d, (x0, y, W - 60, y + 140), outline=GOLD if i == 2 else None)
            d.ellipse((x0 + 24, y + 33, x0 + 98, y + 107), fill=GOLD)
            text(d, (x0 + 61, y + 71), l, A(46), INK, "mm")
            text(d, (x0 + 124, y + 71), s, A(52), WHITE, "lm")
        if lt > at("outro", "Comment") - 0.3:
            pill(d, W // 2, 1080, "Comment 1, 2 or 3 · Follow @sportssauce", 32, fg=INK, bgc=GOLD, anchor="m")

    draw_credits(ImageDraw.Draw(img), sid)
