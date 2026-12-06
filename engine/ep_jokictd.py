"""Jokic is 7 triple-doubles from Westbrook's regular-season record — milestone countdown, dark midnight + gold, sky-blue accent."""
import os, math, json as _json
import ss2
HERE = os.path.dirname(os.path.abspath(__file__))
MID1 = (14, 36, 68); MID2 = (5, 12, 28); GOLD = (254, 197, 36); WHITE = (248, 248, 245)
GREY = (150, 168, 200); CARD = (24, 50, 92); SKY = (120, 180, 240); RED = (200, 16, 46); INK = (10, 12, 20)
ss2.set_theme(bg1=MID1, bg2=MID2, card=CARD, acc=GOLD, neg=RED, white=WHITE, grey=GREY, ink=INK,
              bar=GOLD, handle=GOLD, src=(120, 140, 175), credit_size=17, jersey_alpha=14,
              music="lofi", music_level=0.13, sfx_level=0.22)
from ss2 import *
from cutouts import load_cut, nice_sticker as _ns
def nice_sticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return _ns(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); _ns(c, layer, x, y, shadow); img.paste(c, (0, 0), c)

NAME = "jokictd"
DATE = ""
JERSEY = "15"
SPEED = 1.1
SOURCE = "Sources: NBA.com · ESPN · Denver Gazette · Basketball-Reference"

GAP = {"hook": 0.3, "count": 0.25, "club": 0.25, "playoffs": 0.3, "retired": 0.3, "pace": 0.3, "take": 0.3}

SCENES = [
    ("hook",
     "Seven. That's how many more triple-doubles Nikola Yokitch needs to break Russell Westbrook's all-time record.",
     "7. That's how many more triple-doubles Nikola Jokić needs to break Russell Westbrook's all-time record."),
    ("count",
     "Westbrook finished with two hundred nine. Yokitch is at two hundred three, after his latest one in Philadelphia.",
     "Westbrook finished with 209. Jokić is at 203, after his latest one in Philadelphia."),
    ("club",
     "They are the only two players in NBA history with two hundred. Oscar Robertson is third, with one hundred eighty-one.",
     "They are the only two players in NBA history with 200. Oscar Robertson is third, with 181."),
    ("playoffs",
     "And if you count the playoffs, Yokitch already passed him. Two hundred twenty-six to two hundred twenty-one.",
     "And if you count the playoffs, Jokić already passed him. 226 to 221."),
    ("retired",
     "Westbrook retired in August. So the number isn't moving. It's just sitting there, waiting.",
     "Westbrook retired in August. So the number isn't moving. It's just sitting there, waiting."),
    ("pace",
     "This season, Yokitch has five triple-doubles in twenty games. At that pace, he needs about twenty-eight more games.",
     "This season, Jokić has 5 triple-doubles in 20 games. At that pace, he needs about 28 more games."),
    ("take",
     "The take: the record falls before the All-Star break. Twenty-eight games is plenty of runway.",
     "The take: the record falls before the All-Star break. 28 games is plenty of runway."),
    ("outro",
     "So when does he break it? Before Christmas, January, or later? Comment your guess, and follow Sports Sauce for more.",
     "So when does he break it? Before Christmas, January, or later? Comment your guess, and follow Sports Sauce for more."),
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


CUES = [("hook", "boom", 0.1), ("hook", "riser", max(0.0, at("hook", "break") - 1.0)), ("hook", "boom", at("hook", "record")),
        ("count", "tick", at("count", "209")), ("count", "boom", at("count", "203")),
        ("club", "tick", at("club", "only")), ("club", "tick", at("club", "181")),
        ("playoffs", "whoosh", at("playoffs", "playoffs") - 0.2), ("playoffs", "boom", at("playoffs", "226")),
        ("retired", "whoosh", 0.0), ("retired", "tick", at("retired", "waiting")),
        ("pace", "tick", at("pace", "5")), ("pace", "tick", at("pace", "20")), ("pace", "boom", at("pace", "28")),
        ("take", "boom", 0.2), ("take", "crowd", at("take", "break") - 0.2),
        ("outro", "tick", at("outro", "Comment"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["jokic_ft"], "count": ["jokic_ft"], "club": [], "playoffs": ["jokic_b"],
                "retired": [], "pace": ["jokic_ft"], "take": ["jokic_b"], "outro": ["jokic_ft"]}


def draw_credits(d, sid):
    names = []
    for s in SCENE_PHOTOS.get(sid, []):
        c = PHOTO_CREDITS.get(s)
        if c and c not in names: names.append(c)
    if not names: return
    f = M(17, 600); col = ss2.TH["src"]
    text(d, (W // 2, H - 128), "Photo: " + " · ".join(names) + ", via Wikimedia Commons", f, col, "mm")


def cut(h): return load_cut(f"{HERE}/photos_{NAME}/_jokic_ft_cut2.png", h)


FOCUS = {"jokic_ft": (0.5, 0.3), "jokic_b": (0.6, 0.4)}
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
    sh = Image.new("RGBA", fr.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 90), (0, 0), fr.split()[3])
    sh = sh.filter(ImageFilter.GaussianBlur(10))
    x, y = cx - fr.width // 2, cy - fr.height // 2
    img.paste(sh, (x + 10, y + 14), sh); img.paste(fr, (x, y), fr)


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def big_title(d, y, lines, size, a, dy, x=80):
    f = A(size)
    for line in lines:
        xx = x
        for s, c in line:
            c = tuple(int(v * a + MID1[i] * (1 - a)) for i, v in enumerate(c))
            text(d, (xx, y + dy), s, f, c); xx += tw(d, s, f)
        y += int(size * 1.05)
    return y


def dcard(d, box, fill=CARD, outline=None, r=26):
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=5 if outline else 0)


def count(lt, st, dur, a0, a1):
    if lt < st: return a0
    return int(round(a0 + (a1 - a0) * ease((lt - st) / dur)))


def tracker(d, y, lt, st, fill_to, label=True):
    """Segmented tracker: 7 boxes from 204 to 210; none filled yet (Jokic at 203)."""
    x0, x1 = 60, W - 60; n = 7; gap = 14
    bw = (x1 - x0 - gap * (n - 1)) / n
    for j in range(n):
        if lt < st + j * 0.08: continue
        bx = int(x0 + j * (bw + gap))
        num = 204 + j
        last = num == 210
        ring = num == 209
        col = GOLD if last else (SKY if ring else CARD)
        d.rounded_rectangle((bx, y, int(bx + bw), y + 130), 18, fill=CARD, outline=col, width=6)
        text(d, (int(bx + bw / 2), y + 65), str(num), A(46), GOLD if last else (SKY if ring else WHITE), "mm")
    if label and lt > st + 0.7:
        text(d, (int(x0 + 5 * (bw + gap) + bw / 2), y + 165), "TIE", M(28, 900), SKY, "mm")
        text(d, (int(x0 + 6 * (bw + gap) + bw / 2), y + 165), "RECORD", M(28, 900), GOLD, "mm")


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        k = cut(920)
        nice_sticker(img, k, W - k.width + 60 + slide(lt, 0.0), 1460 - k.height, GOLD)
        d = ImageDraw.Draw(img)
        sc = back(min(1.0, lt / 0.35)); s = max(40, int(560 * (1.4 - 0.4 * sc)))
        text(d, (300, 620), "7", A(min(s, 560)), GOLD, "mm")
        if lt > 0.5:
            for i, (s_, c_) in enumerate([("TRIPLE-", WHITE), ("DOUBLES", WHITE), ("FROM THE", GOLD), ("RECORD", GOLD)]):
                text(d, (80, 930 + i * 82), s_, A(80), c_, "lm")
        if lt > at("hook", "Westbrook") - 0.2:
            pill(d, 80, 1270, "Westbrook: 209", 34, fg=INK, bgc=SKY)

    elif sid == "count":
        big_title(d, 200, [[("THE ", WHITE), ("GAP.", GOLD)]], 120, a, dy)
        st = at("count", "209") - 0.3
        if lt > st:
            x0 = 60 - slide(lt, st, 600)
            dcard(d, (x0, 400, x0 + 470, 700), outline=SKY)
            text(d, (x0 + 235, 455), "WESTBROOK", M(30, 900), SKY, "mm")
            text(d, (x0 + 235, 580), f"{count(lt, st, 0.8, 150, 209)}", A(150), WHITE, "mm")
            text(d, (x0 + 235, 670), "retired", M(26, 800), GREY, "mm")
        st = at("count", "203") - 0.3
        if lt > st:
            x0 = W - 530 + slide(lt, st, 600)
            dcard(d, (x0, 400, x0 + 470, 700), fill=GOLD)
            text(d, (x0 + 235, 455), "JOKIĆ", M(30, 900), INK, "mm")
            text(d, (x0 + 235, 580), f"{count(lt, st, 0.8, 150, 203)}", A(150), INK, "mm")
            text(d, (x0 + 235, 670), "active", M(26, 800), INK, "mm")
        st = at("count", "latest") - 0.2
        if lt > st:
            tracker(d, 770, lt, st, 0)
        k = cut(440)
        nice_sticker(img, k, (W - k.width) // 2, 1480 - k.height, GOLD); d = ImageDraw.Draw(img)
        if lt > at("count", "Philadelphia") - 0.2:
            pill(d, W // 2, 990, "Latest: 18 pts · 13 reb · 11 ast at PHI", 30, fg=WHITE, bgc=CARD, anchor="m")

    elif sid == "club":
        big_title(d, 200, [[("THE ", WHITE), ("200 CLUB.", GOLD)]], 120, a, dy)
        rows = [("1", "RUSSELL WESTBROOK", 209, SKY, at("club", "only") - 0.3),
                ("2", "NIKOLA JOKIĆ", 203, GOLD, at("club", "only") - 0.1),
                ("3", "OSCAR ROBERTSON", 181, WHITE, at("club", "Oscar") - 0.3)]
        for i, (rk, nm, val, col, st) in enumerate(rows):
            if lt < st: continue
            y = 440 + i * 250 + (60 if i == 2 else 0); x0 = 60 + slide(lt, st, 500)
            k = ease((lt - st) / 0.8)
            dcard(d, (x0, y, W - 60, y + 210), fill=CARD if i != 1 else (64, 54, 22), outline=col if i < 2 else None)
            text(d, (x0 + 40, y + 60), f"{rk}. {nm}", M(34, 900), col, "lm")
            bw = int((W - 380) * val / 209 * k)
            d.rounded_rectangle((x0 + 40, y + 115, x0 + 40 + max(bw, 20), y + 175), 16, fill=col)
            text(d, (W - 90, y + 145), str(int(val * k)), A(64), col, "rm")
        if lt > at("club", "third") - 0.4:
            d.line((80, 950, W - 80, 950), fill=GREY, width=3)
            text(d, (W // 2, 925), "— 200 LINE —", M(24, 800), GREY, "mm")
        if lt > 0.6:
            text(d, (W // 2, 1290), "Regular season, career", M(26, 700), GREY, "mm")

    elif sid == "playoffs":
        big_title(d, 200, [[("WITH ", WHITE), ("PLAYOFFS:", GOLD)]], 112, a, dy)
        polaroid(img, v, "jokic_b", 300, 860, 400, 560, -5, prog, back(lt / 0.35)); d = ImageDraw.Draw(img)
        st = at("playoffs", "226") - 0.3
        if lt > st:
            x0 = 560 + slide(lt, st, 500)
            dcard(d, (x0, 520, W - 50, 800), fill=GOLD)
            text(d, (x0 + 30, 570), "JOKIĆ", M(30, 900), INK, "lm")
            text(d, (x0 + 30, 690), f"{count(lt, st, 0.7, 180, 226)}", A(130), INK, "lm")
            dcard(d, (x0, 830, W - 50, 1110), outline=SKY)
            text(d, (x0 + 30, 880), "WESTBROOK", M(30, 900), SKY, "lm")
            text(d, (x0 + 30, 1000), f"{count(lt, st, 0.7, 180, 221)}", A(130), WHITE, "lm")
        if lt > st + 0.9:
            pill(d, W // 2, 1290, "Already No. 1 (reg. season + playoffs)", 32, fg=INK, bgc=GOLD, anchor="m")

    elif sid == "retired":
        big_title(d, 260, [[("209", SKY)]], 300, a, dy, x=80)
        if lt > 0.4:
            text(d, (85, 640), "WESTBROOK'S MARK", A(80), WHITE, "lm")
        st = at("retired", "retired") - 0.2
        if lt > st:
            x0 = 60 - slide(lt, st, 600)
            dcard(d, (x0, 760, W - 60, 960))
            text(d, (x0 + 40, 820), "RETIRED", M(30, 900), GREY, "lm")
            text(d, (x0 + 40, 905), "AUGUST 2026", A(70), WHITE, "lm")
        st = at("retired", "moving") - 0.2
        if lt > st:
            x0 = 60 - slide(lt, st, 600)
            dcard(d, (x0, 1000, W - 60, 1200), outline=GOLD)
            text(d, (x0 + 40, 1060), "THE TARGET", M(30, 900), GOLD, "lm")
            punch(d, (x0 + 40, 1145), "LOCKED IN PLACE", 70, lt, st + 0.1, WHITE, anchor="lm")

    elif sid == "pace":
        big_title(d, 200, [[("THE ", WHITE), ("PACE.", GOLD)]], 120, a, dy)
        k = cut(760)
        nice_sticker(img, k, W - k.width + 120, 1480 - k.height, GOLD); d = ImageDraw.Draw(img)
        st = at("pace", "5") - 0.3
        if lt > st:
            x0 = 60 - slide(lt, st, 500)
            dcard(d, (x0, 400, x0 + 600, 700))
            text(d, (x0 + 36, 450), "THIS SEASON", M(28, 900), GREY, "lm")
            text(d, (x0 + 36, 580), "5", A(150), GOLD, "lm")
            text(d, (x0 + 160, 560), "triple-doubles", M(32, 800), WHITE, "lm")
            if lt > at("pace", "20") - 0.2:
                text(d, (x0 + 160, 615), "in 20 games", M(32, 800), WHITE, "lm")
        st = at("pace", "28") - 0.3
        if lt > st:
            x0 = 60 - slide(lt, st, 500)
            dcard(d, (x0, 740, x0 + 600, 1040), fill=GOLD)
            text(d, (x0 + 36, 790), "AT THAT PACE", M(28, 900), INK, "lm")
            text(d, (x0 + 36, 920), f"~{count(lt, st, 0.7, 0, 28)}", A(150), INK, "lm")
            text(d, (x0 + 320, 920), "more games", M(32, 900), INK, "lm")
        if lt > st + 0.8:
            text(d, (80, 1100), "7 needed ÷ (5 per 20 games) = 28", M(28, 800), GREY, "lm")

    elif sid == "take":
        big_title(d, 200, [[("THE ", WHITE), ("TAKE:", GOLD)]], 130, a, dy)
        if lt > 0.3:
            text(d, (80, 450), "The record falls", M(56, 900), WHITE, "lm")
            text(d, (80, 525), "before the All-Star break.", M(56, 900), GOLD, "lm")
        polaroid(img, v, "jokic_b", 760, 1010, 380, 500, 6, prog, back((lt - 0.4) / 0.35)); d = ImageDraw.Draw(img)
        st = at("take", "28") - 0.3
        if lt > st:
            x0 = 60 - slide(lt, st, 500)
            dcard(d, (x0, 700, x0 + 470, 1250))
            text(d, (x0 + 235, 760), "NEEDS", M(30, 900), GREY, "mm")
            text(d, (x0 + 235, 880), "7", A(150), GOLD, "mm")
            text(d, (x0 + 235, 990), "IN ABOUT", M(30, 900), GREY, "mm")
            text(d, (x0 + 235, 1110), "28 GP", A(110), WHITE, "mm")
            text(d, (x0 + 235, 1205), "at this season's pace", M(22, 700), GREY, "mm")

    elif sid == "outro":
        big_title(d, 200, [[("WHEN DOES", WHITE)], [("HE BREAK IT?", GOLD)]], 120, a, dy)
        k = cut(820)
        g = int(60 * (1 - ease(lt / 1.5)))
        nice_sticker(img, k, W - k.width + 100 + g, 1480 - k.height, GOLD)
        d = ImageDraw.Draw(img)
        opts = [("A", "BEFORE CHRISTMAS"), ("B", "IN JANUARY"), ("C", "LATER")]
        for i, (l, s) in enumerate(opts):
            st = 0.4 + i * 0.25
            if lt < st: continue
            y = 500 + i * 160; x0 = 60 - slide(lt, st, 500)
            dcard(d, (x0, y, x0 + 600, y + 130), outline=GOLD if i == 1 else None)
            d.ellipse((x0 + 24, y + 30, x0 + 94, y + 100), fill=GOLD)
            text(d, (x0 + 59, y + 66), l, A(44), INK, "mm")
            text(d, (x0 + 120, y + 66), s, A(50), WHITE, "lm")
        if lt > at("outro", "Comment") - 0.3:
            pill(d, 60, 1020, "Comment A, B or C", 34, fg=INK, bgc=GOLD)

    draw_credits(ImageDraw.Draw(img), sid)
