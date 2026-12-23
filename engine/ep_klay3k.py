"""Klay Thompson hits career 3-pointer No. 3,000 (3rd ever) — milestone celebration, dark Heat black/red + gold."""
import os, json as _json
import ss2
HERE = os.path.dirname(os.path.abspath(__file__))
BG1 = (74, 10, 22); BG2 = (8, 3, 6); GOLD = (249, 160, 27); WHITE = (248, 244, 242)
GREY = (190, 160, 160); CARD = (44, 14, 22); RED = (186, 12, 47); INK = (12, 6, 8)
ss2.set_theme(bg1=BG1, bg2=BG2, card=CARD, acc=GOLD, neg=RED, white=WHITE, grey=GREY, ink=INK,
              bar=GOLD, handle=GOLD, src=(170, 140, 140), credit_size=17, jersey_alpha=12,
              music="lofi", music_level=0.13, sfx_level=0.22)
from ss2 import *
from PIL import ImageFilter
from cutouts import load_cut, nice_sticker

NAME = "klay3k"
DATE = ""
JERSEY = ""
SPEED = 1.25
SOURCE = "Sources: NBA.com · ESPN · Yahoo · B-Ref · CBS"

GAP = {"hook": 0.3, "moment": 0.3, "club": 0.3, "bulls": 0.3, "comeback": 0.3, "take": 0.3}

SCENES = [
    ("hook",
     "Three thousand. Klay Thompson just became only the third player ever with three thousand career threes.",
     "3,000. Klay Thompson just became only the 3rd player ever with 3,000 career threes."),
    ("moment",
     "Heat down three to Chicago, two minutes left. Triple number three thousand ties it at one twenty, and Miami pulls away to win, one twenty-eight to one twenty-two.",
     "Heat down 3 to Chicago, 2 minutes left. Triple No. 3,000 ties it at 120, and Miami pulls away to win, 128-122."),
    ("club",
     "The three thousand club: Steph Curry, James Harden, and now Klay. That's the whole list.",
     "The 3,000 club: Steph Curry, James Harden, and now Klay. That's the whole list."),
    ("bulls",
     "Fitting, against the Bulls. Same team he hit his NBA record fourteen threes against, in twenty eighteen.",
     "Fitting, against the Bulls. Same team he hit his NBA-record 14 threes against, in 2018."),
    ("comeback",
     "All this after missing two full seasons to ACL and Achilles tears. At thirty-six, he has a hundred threes in twenty-eight games this season.",
     "All this after missing 2 full seasons to ACL and Achilles tears. At 36, he has 100 threes in 28 games this season."),
    ("take",
     "The take: Klay is the second-greatest shooter ever. Harden has more threes, but Klay owns the records. Fourteen in a game, thirty-seven points in a quarter.",
     "The take: Klay is the 2nd-greatest shooter ever. Harden has more threes, but Klay owns the records: 14 in a game, 37 points in a quarter."),
    ("outro",
     "Is he number two all-time? Comment below, and follow Sports Sauce.",
     "Is he No. 2 all-time? Comment below, and follow Sports Sauce."),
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


CUES = [("hook", "boom", 0.1), ("hook", "riser", max(0.0, at("hook", "3rd") - 1.0)), ("hook", "boom", at("hook", "3rd")),
        ("moment", "whoosh", 0.0), ("moment", "tick", at("moment", "3")), ("moment", "boom", at("moment", "120,")),
        ("moment", "tick", at("moment", "pulls")), ("moment", "boom", at("moment", "128-122.")),
        ("club", "boom", 0.15), ("club", "tick", at("club", "Curry")), ("club", "tick", at("club", "Harden")),
        ("club", "boom", at("club", "Klay.")), ("club", "tick", at("club", "whole")),
        ("bulls", "whoosh", 0.0), ("bulls", "boom", at("bulls", "14")), ("bulls", "tick", at("bulls", "2018")),
        ("comeback", "tick", at("comeback", "ACL")), ("comeback", "tick", at("comeback", "Achilles")),
        ("comeback", "boom", at("comeback", "100")),
        ("take", "boom", 0.2), ("take", "tick", at("take", "14")), ("take", "boom", at("take", "37")),
        ("outro", "tick", at("outro", "Comment"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["k_rio"], "moment": [], "club": ["curry", "harden_bkn", "k_rio"], "bulls": ["k_gsw"],
                "comeback": ["k_usa"], "take": [], "outro": ["k_rio"]}
WHO = {"k_rio": "Klay Thompson", "k_gsw": "Klay Thompson", "k_usa": "Klay Thompson",
       "curry": "Stephen Curry", "harden_bkn": "James Harden"}


def draw_credits(d, sid):
    slots = SCENE_PHOTOS.get(sid, [])
    if not slots: return
    if len(slots) > 1:
        s = "Photos: " + " · ".join(f"{WHO[x].split()[-1]}: {PHOTO_CREDITS[x]}" for x in slots) + ", via Wikimedia Commons"
    else:
        s = f"Photo ({WHO[slots[0]]}): {PHOTO_CREDITS[slots[0]]}, via Wikimedia Commons"
    text(d, (W // 2, H - 128), s, M(17 if len(s) < 95 else 14, 600), ss2.TH["src"], "mm")


_CUTS = {}
def cut(slot, h):
    k = (slot, h)
    if k not in _CUTS:
        fn = {"k_rio": "_k_rio_cut.png", "k_gsw": "_k_gsw_cut2.png", "curry": "_curry_cut2.png",
              "harden_bkn": "_harden_bkn_cut2.png"}[slot]
        _CUTS[k] = load_cut(f"{HERE}/photos_{NAME}/{fn}", h)
    return _CUTS[k]


def nsticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return nice_sticker(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); nice_sticker(c, layer, x, y, shadow); img.paste(c, (0, 0), c)


FOCUS = {"k_usa": (0.5, 0.25)}
def polaroid(img, v, slot, cx, cy, w, h, rot, prog, appear=1.0, caption=None):
    if appear <= 0: return
    ph = v.photos.ken(slot, (w, h), prog, focus=FOCUS.get(slot, (0.5, 0.4)), zoom=(1.0, 1.08))
    pad, bot = 20, 70
    fr = Image.new("RGBA", (w + pad * 2, h + pad + bot), (255, 255, 255, 255))
    fr.paste(ph, (pad, pad))
    if caption:
        fd = ImageDraw.Draw(fr); fd.text((fr.width // 2, h + pad + bot // 2), caption, font=A(36), fill=INK, anchor="mm")
    tape = Image.new("RGBA", (130, 40), (236, 222, 180, 210)).rotate(-8, expand=True)
    fr.alpha_composite(tape, ((fr.width - tape.width) // 2, 0))
    sc = 0.85 + 0.15 * min(1.0, appear)
    fr = fr.resize((int(fr.width * sc), int(fr.height * sc)))
    fr = fr.rotate(rot, expand=True, resample=Image.BICUBIC)
    sh = Image.new("RGBA", fr.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 110), (0, 0), fr.split()[3])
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
            c = tuple(int(q * a + BG1[i] * (1 - a)) for i, q in enumerate(c))
            text(d, (xx, y + dy), s, f, c); xx += tw(d, s, f)
        y += int(size * 1.05)
    return y


def dcard(d, box, fill=CARD, outline=None, r=26):
    if box[2] - box[0] < 2 * r + 2 or box[3] - box[1] < 2 * r + 2: return
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=5 if outline else 0)


def count(lt, st, dur, a0, a1):
    if lt < st: return a0
    return int(round(a0 + (a1 - a0) * ease((lt - st) / dur)))


def rings(d, cx, cy, lt, n=3):
    """Expanding 'splash' rings behind the big number."""
    for i in range(n):
        k = ((lt * 0.7) + i / n) % 1.0
        r = int(120 + 380 * k); al = int(90 * (1 - k))
        d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=GOLD + (al,), width=6)


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        dr = ImageDraw.Draw(img, "RGBA"); rings(dr, 330, 430, lt)
        c = cut("k_rio", 1180)
        sx = W - c.width + 170 + slide(lt, 0.0, 500, 0.4)
        nsticker(img, c, sx, H - c.height - 330, RED)
        d = ImageDraw.Draw(img)
        n = count(lt, 0.0, 0.8, 2990, 3000)
        sc = back(min(1.0, max(0.0, lt - 0.8) / 0.3)) if lt > 0.8 else 0
        size = 250 + int(40 * sc * (1 if lt < 1.4 else 0))
        text(d, (70, 430), f"{n:,}", A(size), GOLD, "lm", stroke=6, sfill=INK)
        if lt > 0.6:
            text(d, (75, 620), "CAREER THREES", A(84), WHITE, "lm", stroke=3, sfill=INK)
        if lt > at("hook", "3rd") - 0.2:
            pill(d, 70, 730, "Only the 3rd player ever", 38, fg=INK, bgc=GOLD)

    elif sid == "moment":
        big_title(d, 190, [[("THE ", WHITE), ("SHOT.", GOLD)]], 120, a, dy)
        # scoreboard
        x0 = 60; y0 = 380 + slide(lt, 0.0, 200, 0.3)
        dcard(d, (x0, y0, W - 60, y0 + 380), fill=(20, 8, 12), outline=GOLD)
        tied = lt > at("moment", "120,") - 0.2
        final = lt > at("moment", "128-122.") - 0.2
        mia, chi = (128, 122) if final else ((120, 120) if tied else (117, 120))
        if final:
            mia = count(lt, at("moment", "128-122.") - 0.2, 0.5, 120, 128); chi = count(lt, at("moment", "128-122.") - 0.2, 0.5, 120, 122)
        text(d, (W // 2, y0 + 60), "FINAL" if final else "4TH QTR · 2:07 LEFT", M(34, 900), GOLD if final else GREY, "mm")
        text(d, (280, y0 + 130), "HEAT", M(40, 900), WHITE, "mm")
        text(d, (W - 280, y0 + 130), "BULLS", M(40, 900), WHITE, "mm")
        text(d, (280, y0 + 250), str(mia), A(150), GOLD if (final or tied) else WHITE, "mm")
        text(d, (W - 280, y0 + 250), str(chi), A(150), WHITE, "mm")
        text(d, (W // 2, y0 + 250), "–", A(110), GREY, "mm")
        if tied and not final:
            pill(d, W // 2, y0 + 345, "TRIPLE No. 3,000 TIES IT", 30, fg=INK, bgc=GOLD, anchor="m")
        st = at("moment", "pulls") - 0.3
        if lt > st:
            xx = 60 - slide(lt, st, 600)
            dcard(d, (xx, 820, xx + 470, 1060), fill=RED)
            text(d, (xx + 36, 870), "CLOSING RUN", M(28, 900), WHITE, "lm")
            text(d, (xx + 36, 985), "11-2", A(130), WHITE, "lm")
        st = at("moment", "128-122.") - 0.1
        if lt > st:
            xx = 560 + slide(lt, st, 600)
            dcard(d, (xx, 820, W - 60, 1060), outline=GOLD)
            text(d, (xx + 36, 870), "KLAY'S NIGHT", M(28, 900), GOLD, "lm")
            text(d, (xx + 36, 950), "18 PTS", A(70), WHITE, "lm")
            text(d, (xx + 36, 1020), "4 THREES", A(56), WHITE, "lm")

    elif sid == "club":
        big_title(d, 190, [[("THE ", WHITE), ("3,000", GOLD)], [("CLUB.", WHITE)]], 112, a, dy)
        cols = [("curry", "CURRY", "4,300+", 1180, 0.95, at("club", "Curry") - 0.3, (40, 70, 150)),
                ("harden_bkn", "HARDEN", "3,400+", 1180, 0.75, at("club", "Harden") - 0.3, (60, 60, 70)),
                ("k_rio", "KLAY", "3,000", 1180, 0.66, at("club", "Klay.") - 0.3, RED)]
        base = 1240; maxh = 520
        for i, (slot, nm, val, _, frac, st, sh) in enumerate(cols):
            if lt < st: continue
            cx = 200 + i * 340; bw = 270
            k = ease((lt - st) / 0.5)
            top = int(base - maxh * frac * k)
            # cut-out standing on bar
            ch = {"curry": 260, "harden_bkn": 330, "k_rio": 360}[slot]
            c = cut(slot, ch)
            nsticker(img, c, cx - c.width // 2, top - c.height + 30, sh)
            d = ImageDraw.Draw(img)
            d.rounded_rectangle((cx - bw // 2, top, cx + bw // 2, base), 18, fill=GOLD if slot == "k_rio" else CARD,
                                outline=GOLD, width=4)
            text(d, (cx, top + 60), val, A(62), INK if slot == "k_rio" else WHITE, "mm")
            text(d, (cx, base - 40), nm, M(32, 900), INK if slot == "k_rio" else GOLD, "mm")
        if lt > at("club", "whole") - 0.2:
            pill(d, W // 2, 1300, "That's the whole list", 34, fg=WHITE, bgc=RED, anchor="m")

    elif sid == "bulls":
        c = cut("k_gsw", 1000)
        nsticker(img, c, -40 - slide(lt, 0.0, 500, 0.4), H - c.height - 380, RED)
        d = ImageDraw.Draw(img)
        big_title(d, 190, [[("SAME ", WHITE), ("VICTIM.", GOLD)]], 120, a, dy)
        st = 0.4
        if lt > st:
            xx = 560 + slide(lt, st, 600)
            dcard(d, (xx, 400, W - 60, 620), fill=CARD, outline=GOLD)
            text(d, (xx + 30, 450), "THREE No. 3,000", M(28, 900), GOLD, "lm")
            text(d, (xx + 30, 550), "vs. BULLS", A(80), WHITE, "lm")
        st = at("bulls", "14") - 0.3
        if lt > st:
            xx = 560 + slide(lt, st, 600)
            dcard(d, (xx, 660, W - 60, 1040), fill=RED)
            text(d, (xx + 30, 710), "THREES IN A GAME", M(28, 900), WHITE, "lm")
            n = count(lt, st, 0.6, 0, 14)
            text(d, (xx + 30, 870), str(n), A(220), WHITE, "lm")
            text(d, (xx + 30, 1000), "NBA RECORD", M(32, 900), GOLD, "lm")
        st = at("bulls", "2018") - 0.3
        if lt > st:
            pill(d, 560, 1100, "vs. Bulls · Oct. 29, 2018", 32, fg=INK, bgc=GOLD)

    elif sid == "comeback":
        big_title(d, 190, [[("THE ", WHITE), ("COMEBACK.", GOLD)]], 112, a, dy)
        polaroid(img, v, "k_usa", 830, 1110, 280, 340, 5, prog, back((lt - 0.2) / 0.35), caption="TEAM USA")
        d = ImageDraw.Draw(img)
        for i, (season, why, w) in enumerate([("2019-20", "TORN ACL", "ACL"), ("2020-21", "TORN ACHILLES", "Achilles")]):
            st = at("comeback", w) - 0.4
            if lt < st: continue
            y = 380 + i * 190; xx = 60 - slide(lt, st, 600)
            dcard(d, (xx, y, xx + 600, y + 160), fill=CARD)
            text(d, (xx + 36, y + 55), season, A(64), GREY, "lm")
            text(d, (xx + 36, y + 120), why, M(28, 900), GOLD, "lm")
            if lt > st + 0.3:
                d.line((xx + 30, y + 55, xx + 260, y + 55), fill=RED, width=10)
                text(d, (xx + 570, y + 80), "MISSED", A(52), RED, "rm")
        st = at("comeback", "36") - 0.3
        if lt > st:
            pill(d, 60 - slide(lt, st, 400), 790, "Age 36", 38, fg=INK, bgc=GOLD)
        st = at("comeback", "100") - 0.3
        if lt > st:
            xx = 60 - slide(lt, st, 600)
            dcard(d, (xx, 880, xx + 600, 1180), fill=RED)
            text(d, (xx + 36, 930), "THREES THIS SEASON", M(28, 900), WHITE, "lm")
            text(d, (xx + 36, 1060), str(count(lt, st, 0.7, 0, 100)), A(170), WHITE, "lm")
            if lt > at("comeback", "28") - 0.2:
                text(d, (xx + 330, 1080), "IN 28 GAMES", M(30, 900), GOLD, "lm")

    elif sid == "take":
        big_title(d, 190, [[("THE ", WHITE), ("TAKE:", GOLD)]], 130, a, dy)
        if lt > 0.3:
            text(d, (80, 440), "NO. 2 SHOOTER EVER.", A(92), WHITE, "lm")
        st = at("take", "Harden") - 0.3
        if lt > st:
            text(d, (80, 535), "Harden has more threes. Klay has the records.", M(32, 800), GOLD, "lm")
        for i, (num, lab, w) in enumerate([("14", "THREES IN A GAME", "14"), ("37", "POINTS IN A QUARTER", "37")]):
            st = at("take", w) - 0.3
            if lt < st: continue
            y = 620 + i * 290; xx = 60 + slide(lt, st, 600)
            dcard(d, (xx, y, W - 60, y + 260), fill=CARD if i else RED, outline=GOLD)
            text(d, (xx + 40, y + 130), str(count(lt, st, 0.5, 0, int(num))), A(190), GOLD if i else WHITE, "lm")
            text(d, (xx + 330, y + 100), lab, M(34, 900), WHITE, "lm")
            text(d, (xx + 330, y + 160), "NBA RECORD", A(54), GOLD if not i else WHITE, "lm")

    elif sid == "outro":
        c = cut("k_rio", 1000)
        nsticker(img, c, W - c.width + 120, H - c.height - 330, RED)
        d = ImageDraw.Draw(img)
        big_title(d, 190, [[("NO. 2 SHOOTER", WHITE)], [("OF ALL TIME?", GOLD)]], 112, a, dy)
        opts = [("A", "YES", "KLAY IS NO. 2"), ("B", "NO", "SOMEONE ELSE")]
        for i, (l, s1, s2) in enumerate(opts):
            st = 0.4 + i * 0.3
            if lt < st: continue
            y = 520 + i * 200; x0 = 60 - slide(lt, st, 500)
            dcard(d, (x0, y, x0 + 520, y + 170), outline=GOLD if i == 0 else None)
            d.ellipse((x0 + 24, y + 45, x0 + 104, y + 125), fill=GOLD)
            text(d, (x0 + 64, y + 86), l, A(48), INK, "mm")
            text(d, (x0 + 130, y + 60), s1, A(52), WHITE, "lm")
            text(d, (x0 + 130, y + 118), s2, M(28, 900), GREY, "lm")
        if lt > at("outro", "Comment") - 0.3:
            pill(d, 60, 960, "Comment A or B", 34, fg=INK, bgc=GOLD)

    draw_credits(ImageDraw.Draw(img), sid)
