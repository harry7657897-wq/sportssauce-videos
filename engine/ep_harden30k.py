"""James Harden ~200 points from 30,000 (9th player ever) — milestone countdown, dark Cavs navy + gold + wine accent."""
import os, json as _json
import ss2
HERE = os.path.dirname(os.path.abspath(__file__))
BG1 = (14, 30, 60); BG2 = (3, 8, 22); GOLD = (253, 187, 48); WHITE = (246, 246, 250)
GREY = (160, 172, 196); CARD = (28, 48, 86); WINE = (150, 12, 64); INK = (8, 12, 24)
ss2.set_theme(bg1=BG1, bg2=BG2, card=CARD, acc=GOLD, neg=WINE, white=WHITE, grey=GREY, ink=INK,
              bar=GOLD, handle=GOLD, src=(130, 145, 175), credit_size=17, jersey_alpha=12,
              music="lofi", music_level=0.13, sfx_level=0.22)
from ss2 import *
from PIL import ImageFilter
from cutouts import load_cut, nice_sticker

NAME = "harden30k"
DATE = ""
JERSEY = ""
SPEED = 1.2
SOURCE = "Sources: NBA.com · ESPN · AP · SI · CBS Sports · Heavy"

GAP = {"hook": 0.3, "club": 0.3, "season": 0.3, "only": 0.3, "rank": 0.3, "take": 0.3}

SCENES = [
    ("hook",
     "James Harden is about two hundred points from a club only eight players have ever joined.",
     "James Harden is about 200 points from a club only 8 players have ever joined."),
    ("club",
     "The thirty thousand point club. LeBron, Kareem, Malone, Kobe, Jordan, Dirk, Wilt, and Kevin Durant. That's the whole list.",
     "The 30,000-point club: LeBron, Kareem, Malone, Kobe, Jordan, Dirk, Wilt, and Kevin Durant. That's the whole list."),
    ("season",
     "He started this season, his eighteenth, six hundred sixty-one points away. At about nineteen a night, he's now roughly ten games out.",
     "He started this season, his 18th, 661 points away. At about 19 a night, he's now roughly 10 games out."),
    ("only",
     "He also has over nine thousand assists. The only other player with twenty-nine thousand points and nine thousand assists? LeBron James.",
     "He also has over 9,000 assists. The only other player with 29,000 points and 9,000 assists? LeBron James."),
    ("rank",
     "He's ninth all-time, after passing Shaq earlier this year. Next up: Wilt Chamberlain, at thirty-one thousand, four hundred nineteen.",
     "He's 9th all-time, after passing Shaq earlier this year. Next up: Wilt Chamberlain, at 31,419."),
    ("take",
     "The take: Harden belongs in every all-time top twenty. Eight players have more points than him, and only one of them has more assists.",
     "The take: Harden belongs in every all-time top 20. 8 players have more points than him, and only 1 of them has more assists."),
    ("outro",
     "Does he get there before New Year's? Comment below, and follow Sports Sauce.",
     "Does he get there before New Year's? Comment below, and follow Sports Sauce."),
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


CLUB = ["LeBron", "Kareem", "Malone", "Kobe", "Jordan", "Dirk", "Wilt", "Durant"]

CUES = [("hook", "boom", 0.1), ("hook", "riser", max(0.0, at("hook", "club") - 1.0)), ("hook", "boom", at("hook", "8")),
        ("club", "boom", 0.15)] + [("club", "tick", at("club", n)) for n in CLUB] + [("club", "boom", at("club", "whole"))] + [
        ("season", "tick", at("season", "18th")), ("season", "boom", at("season", "661")), ("season", "tick", at("season", "19")),
        ("season", "boom", at("season", "10")),
        ("only", "whoosh", 0.0), ("only", "boom", at("only", "9,000")), ("only", "riser", max(0.0, at("only", "LeBron") - 1.2)),
        ("only", "boom", at("only", "LeBron")),
        ("rank", "tick", at("rank", "9th")), ("rank", "tick", at("rank", "Shaq")), ("rank", "boom", at("rank", "31,419")),
        ("take", "boom", 0.2), ("take", "tick", at("take", "8")), ("take", "boom", at("take", "only")),
        ("outro", "tick", at("outro", "Comment"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["harden_bkn"], "club": [], "season": ["harden_hou"], "only": ["allstar", "harden_bkn"],
                "rank": ["wilt"], "take": [], "outro": ["harden_bkn"]}
WHO = {"harden_bkn": "James Harden", "harden_hou": "James Harden", "allstar": "LeBron James", "wilt": "Wilt Chamberlain"}


def draw_credits(d, sid):
    slots = SCENE_PHOTOS.get(sid, [])
    if not slots: return
    if len(slots) > 1:
        s = "Photos: " + " · ".join(f"{WHO[x]}: {PHOTO_CREDITS[x]}" for x in slots) + ", via Wikimedia Commons"
    else:
        s = f"Photo ({WHO[slots[0]]}): {PHOTO_CREDITS[slots[0]]}, via Wikimedia Commons"
    text(d, (W // 2, H - 128), s, M(17 if len(s) < 95 else 15, 600), ss2.TH["src"], "mm")


_CUTS = {}
def cut(slot, h):
    k = (slot, h)
    if k not in _CUTS:
        fn = {"harden_bkn": "_harden_bkn_cut2.png", "allstar": "_allstar_cut.png"}[slot]
        _CUTS[k] = load_cut(f"{HERE}/photos_{NAME}/{fn}", h)
    return _CUTS[k]


def nsticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return nice_sticker(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); nice_sticker(c, layer, x, y, shadow); img.paste(c, (0, 0), c)


FOCUS = {"harden_hou": (0.68, 0.3), "wilt": (0.5, 0.3), "harden_bkn": (0.4, 0.35)}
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


def gauge(d, y, lt, st, end_k):
    """Progress gauge 29,000 -> 30,000. Start of season at 29,339, now ~29,800."""
    x0, x1 = 80, W - 80
    lo, hi = 29000, 30000
    def X(v): return int(x0 + (x1 - x0) * (v - lo) / (hi - lo))
    k = ease((lt - st) / 0.9)
    d.rounded_rectangle((x0, y, x1, y + 50), 25, fill=CARD)
    cur = 29339 + (29800 - 29339) * k * end_k
    d.rounded_rectangle((x0, y, max(x0 + 50, X(cur)), y + 50), 25, fill=GOLD)
    d.line((X(29339), y - 18, X(29339), y + 68), fill=WHITE, width=5)
    text(d, (X(29339), y + 108), "SEASON START", M(24, 900), GREY, "mm")
    text(d, (X(29339), y + 142), "29,339", M(26, 800), WHITE, "mm")
    d.line((x1 - 4, y - 18, x1 - 4, y + 68), fill=WINE, width=8)
    text(d, (x1, y - 46), "30,000", A(52), GOLD, "rm")


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        c = cut("harden_bkn", 1150)
        sx = W - c.width + 60 + slide(lt, 0.0, 500, 0.4)
        nsticker(img, c, sx, H - c.height - 300, WINE)
        d = ImageDraw.Draw(img)
        sc = back(min(1.0, lt / 0.35)); s = max(40, int(300 * (1.4 - 0.4 * sc)))
        text(d, (70, 420), "~200", A(min(s, 300)), GOLD, "lm", stroke=5, sfill=INK)
        if lt > 0.5:
            text(d, (75, 600), "POINTS FROM", A(80), WHITE, "lm", stroke=3, sfill=INK)
        if lt > at("hook", "club") - 0.2:
            text(d, (75, 695), "THE 30K CLUB", A(80), GOLD, "lm", stroke=3, sfill=INK)
        if lt > at("hook", "8") - 0.2:
            pill(d, 70, 790, "Only 8 players ever", 36, fg=WHITE, bgc=WINE)

    elif sid == "club":
        big_title(d, 190, [[("THE ", WHITE), ("30,000", GOLD)], [("POINT CLUB.", WHITE)]], 110, a, dy)
        for i, n in enumerate(CLUB + ["?"]):
            st = at("club", n) - 0.25 if n != "?" else at("club", "whole") - 0.3
            if i == 0: st = min(st, 0.6)
            if lt < st: continue
            col, row = i % 3, i // 3
            x = 70 + col * 320; y = 470 + row * 240 + slide(lt, st, 120, 0.25)
            if n == "?":
                d.rounded_rectangle((x, y, x + 290, y + 210), 24, outline=GOLD, width=6)
                text(d, (x + 145, y + 85), "No. 9", A(70), GOLD, "mm")
                text(d, (x + 145, y + 160), "HARDEN?", M(32, 900), WHITE, "mm")
            else:
                dcard(d, (x, y, x + 290, y + 210), fill=CARD)
                text(d, (x + 30, y + 50), str(i + 1), A(44), GOLD, "lm")
                text(d, (x + 145, y + 130), n.upper(), A(54 if len(n) < 7 else 48), WHITE, "mm")
        if lt > at("club", "whole") + 0.2:
            pill(d, W // 2, 1250, "That's the whole list", 36, fg=INK, bgc=GOLD, anchor="m")

    elif sid == "season":
        big_title(d, 190, [[("THE ", WHITE), ("COUNTDOWN.", GOLD)]], 112, a, dy)
        st = at("season", "18th") - 0.3
        if lt > st:
            pill(d, 80 - slide(lt, st, 400), 360, "Season 18", 34, fg=INK, bgc=GOLD)
        st = at("season", "661") - 0.3
        if lt > st:
            x0 = 60 - slide(lt, st, 600)
            dcard(d, (x0, 450, x0 + 560, 700), fill=WINE)
            text(d, (x0 + 36, 500), "AWAY AT TIP-OFF", M(28, 900), WHITE, "lm")
            text(d, (x0 + 36, 620), f"{count(lt, st, 0.7, 0, 661)}", A(140), WHITE, "lm")
        polaroid(img, v, "harden_hou", 860, 560, 270, 320, 6, prog, back((lt - 0.3) / 0.35), caption="HOUSTON DAYS")
        d = ImageDraw.Draw(img)
        if lt > at("season", "661") + 0.2:
            gauge(d, 960, lt, at("season", "661") + 0.2, 1.0)
        st = at("season", "10") - 0.3
        if lt > st:
            x0 = 60 + slide(lt, st, 600)
            dcard(d, (x0, 1170, W - 60, 1380), outline=GOLD)
            text(d, (x0 + 36, 1220), "AT ~19 POINTS A GAME", M(28, 900), GOLD, "lm")
            text(d, (x0 + 36, 1325), f"~{count(lt, st, 0.6, 0, 10)} GAMES", A(100), WHITE, "lm")

    elif sid == "only":
        lc = cut("allstar", 880)
        nsticker(img, lc, max(-150, 40 - slide(lt, at("only", "LeBron") - 0.4, 600)), 640, WINE) if lt > at("only", "LeBron") - 0.4 else None
        d = ImageDraw.Draw(img)
        big_title(d, 190, [[("ONLY ", WHITE), ("TWO.", GOLD)]], 120, a, dy)
        st = 0.5
        x0 = 520 + slide(lt, st, 600)
        dcard(d, (x0, 400, W - 60, 640), fill=CARD, outline=GOLD)
        text(d, (x0 + 30, 450), "CAREER POINTS", M(26, 900), GOLD, "lm")
        text(d, (x0 + 30, 560), "29,000+", A(100), WHITE, "lm")
        st = at("only", "9,000") - 0.3
        if lt > st:
            x0 = 520 + slide(lt, st, 600)
            dcard(d, (x0, 670, W - 60, 910), fill=WINE)
            text(d, (x0 + 30, 720), "CAREER ASSISTS", M(26, 900), WHITE, "lm")
            text(d, (x0 + 30, 830), "9,000+", A(100), WHITE, "lm")
        st = at("only", "LeBron") - 0.3
        if lt > st:
            x0 = 520 + slide(lt, st, 600)
            dcard(d, (x0, 950, W - 60, 1270), fill=GOLD)
            text(d, (x0 + 30, 1000), "PLAYERS EVER", M(26, 900), INK, "lm")
            text(d, (x0 + 30, 1090), "LEBRON", A(70), INK, "lm")
            text(d, (x0 + 30, 1180), "HARDEN", A(70), WINE, "lm")

    elif sid == "rank":
        big_title(d, 190, [[("ALL-TIME ", WHITE), ("SCORING.", GOLD)]], 104, a, dy)
        polaroid(img, v, "wilt", 830, 1180, 290, 320, 6, prog, back((lt - at("rank", "Wilt") + 0.4) / 0.35), caption="WILT")
        d = ImageDraw.Draw(img)
        rows = [("7", "DIRK NOWITZKI", "31,560", 0.2, CARD, WHITE),
                ("8", "WILT CHAMBERLAIN", "31,419", at("rank", "Wilt") - 0.3, (84, 62, 24), GOLD),
                ("9", "JAMES HARDEN", "ACTIVE", at("rank", "9th") - 0.3, WINE, WHITE),
                ("10", "SHAQUILLE O'NEAL", "28,596", at("rank", "Shaq") - 0.3, CARD, GREY)]
        for i, (rk, nm, val, st, fill, col) in enumerate(rows):
            st = max(0.2, st)
            if lt < st: continue
            y = 380 + i * 160; x0 = 60 + slide(lt, st, 500)
            dcard(d, (x0, y, W - 60, y + 140), fill=fill, outline=GOLD if rk == "8" else None)
            text(d, (x0 + 36, y + 70), rk, A(76), GOLD if rk != "9" else WHITE, "lm")
            text(d, (x0 + 150, y + 70), nm, M(36, 900), WHITE, "lm")
            text(d, (W - 100, y + 70), val, A(52) if val != "ACTIVE" else M(28, 900), col, "rm")
        if lt > at("rank", "Shaq") + 0.2:
            pill(d, 70, 1060, "Passed Shaq: Jan. 2026", 32, fg=INK, bgc=GOLD)
        if lt > at("rank", "31,419") - 0.2:
            pill(d, 70, 1140, "Next target: Wilt", 32, fg=WHITE, bgc=WINE)

    elif sid == "take":
        big_title(d, 190, [[("THE ", WHITE), ("TAKE:", GOLD)]], 130, a, dy)
        if lt > 0.3:
            text(d, (80, 440), "ALL-TIME TOP 20.", A(96), WHITE, "lm")
            text(d, (80, 530), "No debate.", M(44, 900), GOLD, "lm")
        st = at("take", "8") - 0.3
        if lt > st:
            dcard(d, (60, 620, W - 60, 1200), outline=GOLD)
            text(d, (100, 680), "MORE CAREER POINTS THAN HARDEN", M(28, 900), GOLD, "lm")
            hl = lt > at("take", "only") - 0.2
            for i, n in enumerate(CLUB):
                sti = st + i * 0.12
                if lt < sti: continue
                col, row = i % 4, i // 4
                cx = 175 + col * 243; cy = 820 + row * 170
                gold = hl and n == "LeBron"
                r = 66
                d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=GOLD if gold else (40, 64, 110) if not hl else (24, 36, 62))
                text(d, (cx, cy), n.upper()[:6], M(26, 900), INK if gold else (WHITE if not hl else GREY), "mm")
            if hl:
                text(d, (W // 2, 1150), "MORE ASSISTS TOO: ONLY 1", A(52), WHITE, "mm")

    elif sid == "outro":
        c = cut("harden_bkn", 1000)
        nsticker(img, c, W - c.width + 80, H - c.height - 300, WINE)
        d = ImageDraw.Draw(img)
        big_title(d, 190, [[("WHEN DOES HE", WHITE)], [("HIT 30K?", GOLD)]], 120, a, dy)
        opts = [("A", "BEFORE", "NEW YEAR'S"), ("B", "AFTER", "NEW YEAR'S")]
        for i, (l, s1, s2) in enumerate(opts):
            st = 0.4 + i * 0.3
            if lt < st: continue
            y = 520 + i * 200; x0 = 60 - slide(lt, st, 500)
            dcard(d, (x0, y, x0 + 560, y + 170), outline=GOLD if i == 0 else None)
            d.ellipse((x0 + 24, y + 45, x0 + 104, y + 125), fill=GOLD)
            text(d, (x0 + 64, y + 86), l, A(48), INK, "mm")
            text(d, (x0 + 130, y + 60), s1, A(52), WHITE, "lm")
            text(d, (x0 + 130, y + 118), s2, M(30, 900), GREY, "lm")
        if lt > at("outro", "Comment") - 0.3:
            pill(d, 60, 960, "Comment A or B", 34, fg=INK, bgc=GOLD)

    draw_credits(ImageDraw.Draw(img), sid)
