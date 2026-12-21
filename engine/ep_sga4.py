"""Shai Gilgeous-Alexander: 4 stats that sound fake — cream editorial, Thunder blue + sunset orange,
segmented 'STAT n/4' meter header (not dots), trade-sheet scene, AI voice, ends with a take."""
import os, json as _json
import ss2
import ep_rodman2 as ed
HERE = os.path.dirname(os.path.abspath(__file__))
CREAM = (247, 242, 232); INK = (16, 24, 40); BLUE = (0, 114, 188); NAVY = (0, 45, 98); ORANGE = (239, 69, 36)
YELLOW = (253, 187, 48); GREY = (120, 116, 106); WHITE = (255, 255, 255); PALE = (226, 220, 206); ICE = (221, 236, 248)
ss2.set_theme(style="light", bg1=CREAM, bg2=CREAM, dots=(224, 216, 200), card=WHITE, acc=BLUE,
              neg=BLUE, white=WHITE, grey=GREY, ink=INK, logo=ORANGE, bar=ORANGE, handle=INK,
              src=(140, 130, 116), credit_size=17, jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.2,
              font_head=f"{HERE}/fonts/Poppins-ExtraBold.ttf", font_body=f"{HERE}/fonts/Poppins-SemiBold.ttf")
from ss2 import *
from PIL import ImageFilter

NAME = "sga4"
DATE = ""
JERSEY = ""
SPEED = 1.2
SOURCE = "Sources: NBA.com · AP · CBS Sports · SI · Global News · On3"
title, card = ed.title, ed.card
from cutouts import load_cut, nice_sticker
GAP = {"hook": 0.3, "one": 0.35, "two": 0.35, "three": 0.35, "four": 0.35, "take": 0.35}

SCENES = [
    ("hook",
     "Shai Gilgeous-Alexander's numbers sound made up. All four are real.",
     "Shai Gilgeous-Alexander's numbers sound made up. All 4 are real."),
    ("one",
     "One hundred forty-one straight twenty-point games. Wilt's old record was one hundred twenty-six. It ran from November twenty twenty-four to October twenty twenty-six.",
     "141 straight 20-point games. Wilt's old record was 126. It ran from November 2024 to October 2026."),
    ("two",
     "In twenty twenty-five: MVP, Finals MVP, and the scoring title at thirty-two point seven a game. Only Kareem, Jordan and Shaq had done that.",
     "In 2025: MVP, Finals MVP, and the scoring title at 32.7 a game. Only Kareem, Jordan and Shaq had done that."),
    ("three",
     "A year later, MVP again. Just the fourteenth player ever to go back to back.",
     "A year later, MVP again. Just the 14th player ever to go back-to-back."),
    ("four",
     "And the Clippers traded him. In twenty nineteen, for Paul George. O K C also got Danilo Gallinari, five first-round picks and two pick swaps.",
     "And the Clippers traded him. In 2019, for Paul George. OKC also got Danilo Gallinari, 5 first-round picks and 2 pick swaps."),
    ("take",
     "The take: most lopsided trade of the century. O K C got a two-time MVP, a title, and five first-rounders on top.",
     "The take: most lopsided trade of the century. OKC got a 2-time MVP, a title, and 5 first-rounders on top."),
    ("outro",
     "Is there a worse trade? Tell us below, and follow Sports Sauce.",
     "Is there a worse trade? Tell us below, and follow Sports Sauce."),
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


CUES = [("hook", "tick", at("hook", "made")), ("hook", "boom", at("hook", "100%")),
        ("one", "boom", 0.05), ("one", "tick", at("one", "126")), ("one", "tick", at("one", "November")),
        ("one", "boom", at("one", "October")),
        ("two", "tick", at("two", "MVP,")), ("two", "tick", at("two", "Finals")), ("two", "tick", at("two", "scoring")),
        ("two", "boom", at("two", "Only")),
        ("three", "riser", 0.0), ("three", "boom", at("three", "again")), ("three", "tick", at("three", "14th")),
        ("four", "whoosh", 0.05), ("four", "boom", at("four", "George")), ("four", "tick", at("four", "5")),
        ("four", "tick", at("four", "2", 2)),
        ("take", "boom", at("take", "lopsided")), ("take", "crowd", at("take", "title,")),
        ("outro", "tick", at("outro", "worse")), ("outro", "tick", at("outro", "below"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["sga_c"], "one": ["sga_b", "wilt"], "two": ["sga_a", "mj_97"], "three": ["sga_b"],
                "four": ["sga_a"], "take": ["sga_c"], "outro": ["sga_b"]}
WHO = {"sga_a": "Gilgeous-Alexander", "sga_b": "Gilgeous-Alexander", "sga_c": "Gilgeous-Alexander",
       "wilt": "Wilt Chamberlain", "mj_97": "Michael Jordan"}


def draw_credits(d, sid):
    slots = SCENE_PHOTOS.get(sid, [])
    if not slots: return
    if len(slots) > 1:
        full = "Photos: " + " · ".join(f"{WHO[s].split()[-1]}: {PHOTO_CREDITS[s]}" for s in slots) + " (Wikimedia Commons)"
    else:
        full = f"Photo: {PHOTO_CREDITS[slots[0]]}, via Wikimedia Commons"
    sz = 18
    while sz > 11 and tw(d, full, M(sz, 600)) > W - 60: sz -= 1
    text(d, (W // 2, H - 100), full, M(sz, 600), ss2.TH["src"], "mm")


FOCUS = {"sga_a": (0.45, 0.3), "sga_b": (0.5, 0.3), "sga_c": (0.5, 0.25), "wilt": (0.5, 0.3), "mj_97": (0.5, 0.3)}


def polaroid(img, v, slot, cx, cy, w, h, rot, prog, appear=1.0, caption=None, tape=ORANGE):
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


def count(lt, start, dur, target):
    if lt < start: return 0
    return int(round(target * ease((lt - start) / dur)))


def cut(slot, h):
    return load_cut(f"{HERE}/photos_{NAME}/_{slot}.png", h)


def nsticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return nice_sticker(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); nice_sticker(c, layer, x, y, shadow); img.paste(c, (0, 0), c)


def header(d, n, label):
    # segmented meter: 4 slanted segments, filled up to n, + "STAT n/4" + label underneath
    y = 235
    text(d, (60, y + 26), f"STAT {n}/4", A(46), ORANGE, "lm")
    for i in range(4):
        x = 300 + i * 190
        col = BLUE if i < n else PALE
        d.polygon([(x + 14, y + 6), (x + 176, y + 6), (x + 162, y + 46), (x, y + 46)], fill=col)
    text(d, (60, y + 100), label.upper(), M(30, 800), INK, "lm")


def check(d, cx, cy, r, on, col=BLUE):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col if on else PALE)
    if on: d.line((cx - r * 0.45, cy, cx - r * 0.1, cy + r * 0.4, cx + r * 0.5, cy - r * 0.4), fill=WHITE, width=max(4, r // 5))


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        title(d, 220, [[("Shai's numbers", "ink")], [("sound", "ink")], [("MADE UP.", ("box", BLUE))]], 100, a, dy)
        b = cut("sga_c_bust", 640)
        k = min(1.0, back((lt - 0.1) / 0.45)); y = 1480 - b.height + int((1 - k) * 700)
        nsticker(img, b, W - b.width - 20, y, ORANGE); d = ImageDraw.Draw(img)
        d.rectangle((0, 1440, W, 1480), fill=CREAM)
        if lt > at("hook", "4") - 0.2:
            pill(d, 70, 640, "4 stats · all real", 40, fg=WHITE, bgc=INK)
        stamp(img, "100% REAL", 300, 1050, lt, at("hook", "100%") - 0.15, ORANGE, 80, 7, fill=WHITE)

    elif sid == "one":
        header(d, 1, "straight 20-point games")
        st = 0.1
        n = count(lt, st, 1.2, 141)
        punch(d, (60, 520), str(n), 250, lt, st, BLUE, anchor="lm")
        text(d, (60, 680), "GAMES IN A ROW · 20+ PTS", M(30, 800), GREY, "lm")
        polaroid(img, v, "sga_b", 840, 520, 250, 290, 6, prog, back(lt / 0.35), caption="SGA")
        d = ImageDraw.Draw(img)
        rows = [("SHAI GILGEOUS-ALEXANDER", 141, BLUE, 0.6, None),
                ("OLD RECORD: WILT CHAMBERLAIN", 126, NAVY, at("one", "Wilt") - 0.3, "wilt")]
        for i, (nm, val, col, s0, slot) in enumerate(rows):
            if lt < s0: continue
            y = 790 + i * 200
            kk = back((lt - s0) / 0.3); x0 = 60 + int((1 - min(1, kk)) * 700)
            card(d, (x0, y, W - 60, y + 175), fill=ICE if i == 0 else WHITE)
            if slot:
                ph = v.photos.ken(slot, (125, 125), prog, focus=FOCUS[slot], zoom=(1.0, 1.04))
                img.paste(ph, (x0 + 25, y + 25)); d = ImageDraw.Draw(img); bx = x0 + 175
            else:
                bx = x0 + 30
            text(d, (bx, y + 45), nm, M(24, 800), GREY, "lm")
            vv = count(lt, s0, 0.8, val)
            bw = int((W - 60 - bx - 60) * vv / 141)
            d.rounded_rectangle((bx, y + 80, bx + max(bw, 20), y + 150), 14, fill=col)
            text(d, (bx + max(bw, 20) - 16, y + 115), str(vv), A(46), WHITE, "rm")
        stamp(img, "+15", 900, 1000, lt, at("one", "126") + 0.25, ORANGE, 90, -8, fill=WHITE)
        s1 = at("one", "November") - 0.3
        if lt > s1:
            ty = 1300
            d.line((140, ty, W - 140, ty), fill=PALE, width=8)
            d.ellipse((122, ty - 18, 158, ty + 18), fill=BLUE)
            text(d, (140, ty + 60), "NOV 2024", A(42), INK, "mm")
            k2 = min(1.0, max(0.0, (lt - at("one", "October") + 0.5) / 0.5))
            if k2 > 0:
                xe = int(140 + (W - 280) * ease(k2))
                d.line((140, ty, xe, ty), fill=BLUE, width=10); d.ellipse((xe - 18, ty - 18, xe + 18, ty + 18), fill=ORANGE)
                if k2 >= 1: text(d, (W - 140, ty + 60), "OCT 2026", A(42), INK, "mm")

    elif sid == "two":
        header(d, 2, "one season, three trophies")
        items = [("MVP", at("two", "MVP,")), ("FINALS MVP", at("two", "Finals")), ("SCORING TITLE", at("two", "scoring"))]
        for i, (lab, s0) in enumerate(items):
            y = 400 + i * 150
            on = lt > s0 - 0.1
            card(d, (60, y, W - 60, y + 125), fill=ICE if on else WHITE)
            check(d, 130, y + 62, 40, on)
            text(d, (195, y + 62), lab, A(60), INK if on else PALE, "lm")
            if lab == "SCORING TITLE" and lt > at("two", "32.7") - 0.2:
                pill(d, 720, y + 38, "32.7 PPG", 34, fg=WHITE, bgc=ORANGE)
        text(d, (W - 70, 870), "2024-25 · THUNDER", M(28, 800), GREY, "rm")
        s1 = at("two", "Only") - 0.3
        if lt > s1:
            text(d, (60, 940), "THE CLUB:", A(54), ORANGE, "lm")
            club = [("KAREEM", "1971"), ("JORDAN", "4 TIMES"), ("SHAQ", "2000"), ("SGA", "2025")]
            for i, (nm, yr) in enumerate(club):
                st = s1 + 0.15 + i * 0.22
                if nm == "SGA": st = max(st, at("two", "Shaq") - 0.2)
                if lt < st: continue
                k = min(1.0, back((lt - st) / 0.3))
                x = 60 + (i % 2) * 330; y = 1010 + (i // 2) * 200
                x += int((1 - k) * 300)
                fill = BLUE if nm == "SGA" else WHITE
                d.rounded_rectangle((x, y, x + 300, y + 175), 22, fill=fill, outline=INK, width=4)
                text(d, (x + 150, y + 70), nm, A(54), WHITE if nm == "SGA" else INK, "mm")
                text(d, (x + 150, y + 135), yr, M(28, 800), YELLOW if nm == "SGA" else GREY, "mm")
            if lt > s1 + 0.6:
                b = cut("mj_97_cut", 470)
                nsticker(img, b, W - b.width - 30, 1460 - b.height, (206, 17, 65))
                d = ImageDraw.Draw(img)
                d.rectangle((W - b.width - 80, 1440, W, 1480), fill=CREAM)

    elif sid == "three":
        header(d, 3, "MVPs in a row")
        s0 = at("three", "again") - 0.4
        polaroid(img, v, "sga_b", 300, 860, 400, 480, -5, prog, back(lt / 0.35), caption="2x MVP")
        d = ImageDraw.Draw(img)
        for i, yr in enumerate(["2025", "2026"]):
            st = 0.3 if i == 0 else s0
            if lt < st: continue
            k = min(1.0, back((lt - st) / 0.35))
            cx, cy = 790, 520 + i * 330; r = int(140 * (0.6 + 0.4 * k))
            d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=YELLOW, outline=NAVY, width=8)
            d.ellipse((cx - r + 22, cy - r + 22, cx + r - 22, cy + r - 22), outline=WHITE, width=4)
            text(d, (cx, cy - 25), "MVP", A(int(70 * k) + 1), NAVY, "mm")
            text(d, (cx, cy + 45), yr, M(int(36 * k) + 1, 800), NAVY, "mm")
        s2 = at("three", "14th") - 0.3
        if lt > s2:
            n = count(lt, s2, 0.6, 14)
            d.rounded_rectangle((60, 1200, W - 60, 1430), 28, fill=BLUE)
            text(d, (100, 1315), f"{n}TH", A(130), YELLOW, "lm")
            text(d, (560, 1280), "PLAYER EVER", M(40, 800), WHITE, "lm")
            text(d, (560, 1345), "BACK-TO-BACK MVP", M(40, 800), WHITE, "lm")

    elif sid == "four":
        header(d, 4, "the trade")
        polaroid(img, v, "sga_a", 830, 470, 260, 300, 7, prog, back(lt / 0.35), caption="2019: to OKC")
        d = ImageDraw.Draw(img)
        text(d, (60, 450), "THE CLIPPERS", A(64), INK, "lm")
        text(d, (60, 530), "TRADED HIM", A(64), ORANGE, "lm")
        s0 = at("four", "George") - 0.4
        if lt > s0:
            card(d, (60, 690, W - 60, 820), fill=WHITE)
            text(d, (90, 730), "CLIPPERS GOT", M(26, 800), GREY, "lm")
            text(d, (90, 782), "PAUL GEORGE", A(52), INK, "lm")
        s1 = at("four", "also") - 0.4
        if lt > s1:
            d.rounded_rectangle((60, 845, W - 60, 1440), 24, fill=BLUE)
            text(d, (90, 890), "THUNDER GOT", M(26, 800), ICE, "lm")
            text(d, (90, 950), "SHAI GILGEOUS-ALEXANDER", A(50), YELLOW, "lm")
            if lt > at("four", "Danilo") - 0.3:
                text(d, (90, 1025), "+ DANILO GALLINARI", A(46), WHITE, "lm")
            sp = at("four", "5") - 0.2
            for j in range(5):
                st = sp + j * 0.12
                if lt < st: continue
                k = min(1.0, back((lt - st) / 0.25)); x = 90 + j * 180; y = 1100
                s = int(150 * (0.5 + 0.5 * k))
                d.rounded_rectangle((x, y, x + s, y + 130), 16, fill=WHITE)
                text(d, (x + s // 2, y + 48), "1ST", A(max(1, int(44 * k))), BLUE, "mm")
                text(d, (x + s // 2, y + 98), "ROUND", M(max(1, int(20 * k)), 800), GREY, "mm")
            ss = at("four", "2", 2) - 0.2
            for j in range(2):
                st = ss + j * 0.15
                if lt < st: continue
                x = 90 + j * 260; y = 1265
                d.rounded_rectangle((x, y, x + 240, y + 130), 16, fill=ORANGE)
                text(d, (x + 120, y + 48), "SWAP", A(44), WHITE, "mm")
                text(d, (x + 120, y + 98), "1ST-ROUNDERS", M(18, 800), WHITE, "mm")
            if lt > ss + 0.4:
                text(d, (W - 90, 1330), "5 + 2", A(90), YELLOW, "rm")

    elif sid == "take":
        d.rectangle((0, 200, W, 1470), fill=NAVY)
        d.polygon([(0, 1250), (W, 1050), (W, 1470), (0, 1470)], fill=BLUE)
        d.rounded_rectangle((60, 250, 520, 350), 20, fill=ORANGE)
        text(d, (290, 302), "THE TAKE:", A(64), WHITE, "mm")
        lines = [("Most", WHITE), ("LOPSIDED", YELLOW), ("trade of the", WHITE), ("century.", WHITE)]
        g0 = at("take", "lopsided") - 0.6
        for i, (s, col) in enumerate(lines):
            st = 0.15 if i == 0 else g0 + (i - 1) * 0.12
            if lt < st: continue
            k = min(1.0, ease((lt - st) / 0.25))
            text(d, (60 - int((1 - k) * 80), 430 + i * 100), s, A(86), col, "lm")
        chips = [("2x MVP", at("take", "2-time")), ("1 TITLE", at("take", "title,")), ("+5 FIRSTS", at("take", "5", 1))]
        for i, (s, s0) in enumerate(chips):
            if lt < s0 - 0.2: continue
            k = min(1.0, back((lt - s0 + 0.2) / 0.3))
            y = 880 + i * 150; x = 60 - int((1 - k) * 500)
            d.rounded_rectangle((x, y, x + 420, y + 120), 20, fill=WHITE)
            text(d, (x + 210, y + 62), s, A(62), NAVY if i != 1 else ORANGE, "mm")
        b = cut("sga_c_bust", 470)
        nsticker(img, b, W - b.width - 20, 1470 - b.height, ORANGE)
        d = ImageDraw.Draw(img)
        d.rectangle((0, 1470, W, 1490), fill=CREAM)

    elif sid == "outro":
        title(d, 220, [[("Worst trade", "ink")], [("EVER?", ("box", ORANGE))]], 110, a, dy)
        polaroid(img, v, "sga_b", 300, 880, 380, 440, -6, prog, back(lt / 0.35), caption="Shai")
        rows = [("141 in a row", BLUE), ("MVP+FMVP+title", ORANGE),
                ("2x MVP", NAVY), ("Traded for PG", BLUE)]
        for i, (s, col) in enumerate(rows):
            st = 0.4 + i * 0.18
            if lt < st: continue
            k = back((lt - st) / 0.3); y = 600 + i * 150; x0 = 560 + int((1 - min(1, k)) * 400)
            card(d, (x0, y, W - 40, y + 125))
            d.rectangle((x0 + 2, y + 2, x0 + 22, y + 123), fill=col)
            text(d, (x0 + 40, y + 62), s, M(30, 800), INK, "lm")
        if lt > at("outro", "below") - 0.2:
            text(d, (W // 2, 1330), "Comment below · Follow @sportssauce", M(32, 700), GREY, "mm")

    draw_credits(ImageDraw.Draw(img), sid)
