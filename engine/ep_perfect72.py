"""The 1972 Dolphins: still the NFL's only perfect season — records format.
Look: dark navy gradient + Dolphins aqua/orange + gold, Anton counters, 17-0 win-tile grid,
'closest calls' ladder (1934/1942 Bears, 2007 Patriots), 20-0 math card. Brady cut-out in 2007 scene only."""
import os, json as _json
import ss2
HERE = os.path.dirname(os.path.abspath(__file__))
NAVY1 = (14, 36, 70); NAVY2 = (3, 10, 24); AQUA = (0, 170, 180); ORANGE = (252, 96, 30)
GOLD = (240, 196, 72); WHITE = (248, 248, 245); GREY = (150, 172, 200); CARD = (24, 56, 98); INK = (8, 14, 26)
PRED = (200, 32, 52)
ss2.set_theme(bg1=NAVY1, bg2=NAVY2, card=CARD, acc=AQUA, neg=ORANGE, white=WHITE, grey=GREY, ink=INK,
              bar=AQUA, handle=AQUA, src=(130, 150, 180), credit_size=17, jersey_alpha=12,
              music="lofi", music_level=0.13, sfx_level=0.22)
from ss2 import *
from cutouts import load_cut, nice_sticker

NAME = "perfect72"
DATE = ""
JERSEY = "72"
SPEED = 1.28
SOURCE = "Sources: NFL.com · Pro Football HOF · Pro-Football-Reference · CBS"
GAP = {"hook": 0.3, "perfect": 0.3, "backup": 0.3, "run": 0.3, "close": 0.3, "pats": 0.3, "now": 0.3, "take": 0.3}

SCENES = [
    ("hook",
     "In over a hundred years of NFL football, only one team has won every game.",
     "In 100+ years of NFL football, only 1 team has won every game."),
    ("perfect",
     "The 1972 Dolphins. Seventeen wins, zero losses, capped by a fourteen-seven Super Bowl win.",
     "The 1972 Dolphins. 17 wins, 0 losses, capped by a 14-7 Super Bowl win."),
    ("backup",
     "The crazy part? Starter Bob Griese went down in week five. Backup Earl Morrall kept the streak alive.",
     "The crazy part? Starter Bob Griese went down in Week 5. Backup Earl Morrall kept the streak alive."),
    ("run",
     "Csonka and Morris both ran for a thousand yards. First teammates ever to do it.",
     "Csonka and Morris both ran for 1,000 yards. First teammates ever to do it."),
    ("close",
     "The 1934 Bears went thirteen and oh, then lost the title game. The 1942 Bears went eleven and oh, and lost again.",
     "The 1934 Bears went 13-0, then lost the title game. The 1942 Bears went 11-0, and lost again."),
    ("pats",
     "The 2007 Patriots? Brady threw fifty touchdowns, they started eighteen and oh, then lost the Super Bowl seventeen-fourteen.",
     "The 2007 Patriots? Brady threw 50 touchdowns, they started 18-0, then lost the Super Bowl 17-14."),
    ("now",
     "This season? Every team has already lost.",
     "This season? Every team has already lost."),
    ("take",
     "The take: it never happens again. Perfect now means seventeen wins, plus at least three playoff wins. Twenty and oh. Miami needed seventeen.",
     "The take: it never happens again. Perfect now means 17 wins, plus at least 3 playoff wins. 20-0. Miami needed 17."),
    ("outro",
     "Another perfect season, ever? Tell us which team could do it, and follow Sports Sauce.",
     "Another perfect season, ever? Tell us which team could do it, and follow Sports Sauce."),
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


CUES = [("hook", "boom", 0.1), ("hook", "riser", max(0.0, at("hook", "every") - 1.2)), ("hook", "boom", at("hook", "every")),
        ("perfect", "boom", at("perfect", "17")), ("perfect", "tick", at("perfect", "0")), ("perfect", "crowd", at("perfect", "14-7")),
        ("backup", "boom", at("backup", "down")), ("backup", "whoosh", at("backup", "Morrall") - 0.2),
        ("run", "tick", at("run", "Csonka")), ("run", "tick", at("run", "Morris")), ("run", "boom", at("run", "first")),
        ("close", "tick", at("close", "13-0")), ("close", "boom", at("close", "lost")),
        ("close", "tick", at("close", "11-0")), ("close", "boom", at("close", "again")),
        ("pats", "tick", at("pats", "50")), ("pats", "tick", at("pats", "18-0")), ("pats", "boom", at("pats", "17-14")),
        ("now", "boom", at("now", "lost")),
        ("take", "boom", 0.2), ("take", "riser", max(0.0, at("take", "20-0") - 1.2)), ("take", "boom", at("take", "20-0")),
        ("outro", "tick", at("outro", "Tell"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"pats": ["brady_a"]}


def photo_credit(d, sid):
    names = [PHOTO_CREDITS[s] for s in SCENE_PHOTOS.get(sid, []) if s in PHOTO_CREDITS]
    if names:
        text(d, (W - 50, 1405), "Photo: " + " · ".join(names) + ", via Wikimedia Commons", M(19, 600), (190, 200, 215), "rm")


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def mix(c, a):
    return tuple(int(v * a + NAVY1[i] * (1 - a)) for i, v in enumerate(c))


def big_title(d, y, lines, size, a, dy, x=80):
    f = A(size)
    for line in lines:
        xx = x
        for s, c in line:
            text(d, (xx, y + dy), s, f, mix(c, a)); xx += tw(d, s, f)
        y += int(size * 1.05)
    return y


def dcard(d, box, fill=CARD, outline=None, r=22):
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=5 if outline else 0)


def count(lt, st, dur, a0, a1):
    if lt < st: return a0
    return int(round(a0 + (a1 - a0) * ease((lt - st) / dur)))


def tiles(d, lt, st, n, x0, y0, cols, size, gap, col, label="W", lose_last=False, per=0.06):
    for i in range(n):
        if lt < st + i * per: break
        r, c = divmod(i, cols)
        x = x0 + c * (size + gap); y = y0 + r * (size + gap)
        k = back((lt - st - i * per) / 0.2); s = int(size * min(1.0, k))
        off = (size - s) // 2
        last = lose_last and i == n - 1
        d.rounded_rectangle((x + off, y + off, x + off + s, y + off + s), 12, fill=PRED if last else col)
        if k > 0.8:
            text(d, (x + size // 2, y + size // 2), "L" if last else label, A(int(size * 0.55)), WHITE if last else INK, "mm")


def draw(v, img, d, sid, lt, dur, a, dy):
    if sid == "hook":
        big_title(d, 210, [[("ONLY ", WHITE), ("ONE", AQUA)], [("PERFECT ", WHITE)], [("SEASON.", ORANGE)]], 150, a, dy)
        st = at("hook", "every") - 0.3
        if lt > 0.6:
            text(d, (80, 760), "In 100+ years of NFL football", M(40, 800), GREY, "lm")
        if lt > st:
            sc = back(min(1.0, (lt - st) / 0.35)); s = int(330 * (1.4 - 0.4 * sc))
            text(d, (W // 2, 1060), "17-0", A(max(40, min(s, 360))), GOLD, "mm")
            if lt > st + 0.5:
                pill(d, W // 2, 1270, "NEVER MATCHED", 44, fg=INK, bgc=AQUA, anchor="m")

    elif sid == "perfect":
        big_title(d, 190, [[("1972 ", ORANGE), ("DOLPHINS", AQUA)]], 130, a, dy)
        st = at("perfect", "17") - 0.3
        if lt > st:
            x0 = 60 - slide(lt, st, 600)
            dcard(d, (x0, 390, x0 + 465, 650))
            text(d, (x0 + 232, 440), "WINS", M(30, 900), GREY, "mm")
            text(d, (x0 + 232, 565), str(count(lt, st, 0.8, 0, 17)), A(150), AQUA, "mm")
        st2 = at("perfect", "0") - 0.3
        if lt > st2:
            x0 = W - 525 + slide(lt, st2, 600)
            dcard(d, (x0, 390, x0 + 465, 650))
            text(d, (x0 + 232, 440), "LOSSES", M(30, 900), GREY, "mm")
            text(d, (x0 + 232, 565), "0", A(150), ORANGE, "mm")
        if lt > st:
            tiles(d, lt, st, 17, 95, 700, 6, 130, 20, AQUA)
        st3 = at("perfect", "14-7") - 0.3
        if lt > st3:
            x0 = 60 + slide(lt, st3, 700)
            dcard(d, (x0, 1170, W - 60 + (x0 - 60), 1340), fill=GOLD)
            text(d, (x0 + 40, 1220), "SUPER BOWL VII", M(30, 900), INK, "lm")
            text(d, (x0 + 40, 1290), "MIAMI 14 · WASHINGTON 7", A(64), INK, "lm")

    elif sid == "backup":
        big_title(d, 190, [[("THE ", WHITE), ("CRAZY", ORANGE)], [("PART", WHITE)]], 130, a, dy)
        st = at("backup", "Griese") - 0.3
        if lt > st:
            x0 = 60 - slide(lt, st, 600)
            dcard(d, (x0, 500, W - 60, 760))
            text(d, (x0 + 40, 550), "STARTING QB", M(30, 900), GREY, "lm")
            text(d, (x0 + 40, 640), "BOB GRIESE", A(90), WHITE, "lm")
            text(d, (x0 + 40, 715), "Went down in Week 5", M(34, 800), GREY, "lm")
            if lt > at("backup", "down") - 0.1:
                pill(d, W - 330, 610, "INJURED", 36, fg=WHITE, bgc=PRED)
        st = at("backup", "Morrall") - 0.4
        if lt > st:
            x0 = 60 + slide(lt, st, 700)
            dcard(d, (x0, 800, W - 60 + (x0 - 60), 1080), fill=AQUA)
            text(d, (x0 + 40, 850), "THE BACKUP", M(30, 900), INK, "lm")
            text(d, (x0 + 40, 945), "EARL MORRALL", A(90), INK, "lm")
            text(d, (x0 + 40, 1025), "Kept the streak alive", M(34, 800), INK, "lm")
        if lt > at("backup", "streak") - 0.2:
            tiles(d, lt, at("backup", "streak") - 0.2, 17, 95, 1130, 17, 42, 9, AQUA, label="", per=0.03)

    elif sid == "run":
        big_title(d, 190, [[("GROUND ", WHITE), ("GAME", AQUA)]], 130, a, dy)
        for i, (nm, w) in enumerate([("LARRY CSONKA", "Csonka"), ("MERCURY MORRIS", "Morris")]):
            st = at("run", w) - 0.3
            if lt < st: continue
            y = 420 + i * 300; x0 = 60 + (slide(lt, st, 600) if i else -slide(lt, st, 600))
            dcard(d, (x0, y, W - 60 + (x0 - 60), y + 260))
            text(d, (x0 + 40, y + 60), nm, M(40, 900), WHITE, "lm")
            k = ease((lt - st) / 0.9)
            bx0, bx1 = x0 + 40, W - 100 + (x0 - 60)
            d.rounded_rectangle((bx0, y + 120, bx1, y + 180), 16, fill=(16, 40, 72))
            d.rounded_rectangle((bx0, y + 120, bx0 + max(30, int((bx1 - bx0) * k)), y + 180), 16, fill=AQUA if i == 0 else ORANGE)
            if k > 0.95:
                text(d, (bx1, y + 222), "1,000+ YARDS", A(44), GOLD, "rm")
        st = at("run", "first") - 0.3
        if lt > st:
            punch(d, (W // 2, 1110), "FIRST TEAMMATES EVER", 78, lt, st, GOLD)
            if lt > st + 0.4:
                text(d, (W // 2, 1200), "both with 1,000 rushing yards in one season", M(32, 800), GREY, "mm")

    elif sid == "close":
        big_title(d, 190, [[("SO ", WHITE), ("CLOSE", ORANGE)]], 130, a, dy)
        rows = [("1934 BEARS", "13-0", "Lost title game 30-13 to Giants", at("close", "13-0") - 0.4, at("close", "lost") - 0.2),
                ("1942 BEARS", "11-0", "Lost title game 14-6 to Washington", at("close", "11-0") - 0.4, at("close", "again") - 0.3)]
        for i, (nm, rec, note, st, sl) in enumerate(rows):
            if lt < st: continue
            y = 420 + i * 400; x0 = 60 + slide(lt, st, 600)
            dcard(d, (x0, y, W - 60 + (x0 - 60), y + 350))
            text(d, (x0 + 40, y + 60), nm, M(40, 900), GREY, "lm")
            text(d, (x0 + 40, y + 170), rec, A(150), WHITE, "lm")
            text(d, (x0 + 380, y + 150), "regular", M(34, 800), GREY, "lm")
            text(d, (x0 + 380, y + 195), "season", M(34, 800), GREY, "lm")
            if lt > sl:
                k = back((lt - sl) / 0.3)
                d.rounded_rectangle((x0 + 30, y + 255, W - 90 + (x0 - 60), y + 325), 14, fill=PRED)
                text(d, (x0 + 50, y + 290), note, M(int(32 * min(1.0, max(0.6, k))), 900), WHITE, "lm")
                cx, cy = W - 150 + (x0 - 60), y + 150
                d.line((cx - 45, cy - 45, cx + 45, cy + 45), fill=PRED, width=18)
                d.line((cx - 45, cy + 45, cx + 45, cy - 45), fill=PRED, width=18)

    elif sid == "pats":
        big_title(d, 190, [[("2007 ", WHITE), ("PATRIOTS", ORANGE)]], 130, a, dy)
        b = load_cut(f"{HERE}/photos_{NAME}/_brady_a_cut.png", 900)
        c = Image.new("RGBA", img.size, (0, 0, 0, 0)); nice_sticker(c, b, W - b.width + 120, 1440 - b.height, PRED)
        img.paste(c, (0, 0), c); d = ImageDraw.Draw(img)
        st = at("pats", "50") - 0.3
        if lt > st:
            x0 = 60 - slide(lt, st, 600)
            dcard(d, (x0, 420, x0 + 440, 650))
            text(d, (x0 + 40, 465), "BRADY TD PASSES", M(28, 900), GREY, "lm")
            text(d, (x0 + 40, 570), str(count(lt, st, 0.7, 0, 50)), A(140), GOLD, "lm")
        st = at("pats", "18-0") - 0.3
        if lt > st:
            x0 = 60 - slide(lt, st, 600)
            dcard(d, (x0, 680, x0 + 440, 910))
            text(d, (x0 + 40, 725), "STARTED", M(28, 900), GREY, "lm")
            text(d, (x0 + 40, 830), "18-0", A(140), AQUA, "lm")
        st = at("pats", "17-14") - 0.4
        if lt > st:
            x0 = 60 - slide(lt, st, 600)
            dcard(d, (x0, 940, x0 + 440, 1200), fill=PRED)
            text(d, (x0 + 40, 985), "SUPER BOWL XLII", M(28, 900), WHITE, "lm")
            text(d, (x0 + 40, 1085), "17-14", A(130), WHITE, "lm")
            text(d, (x0 + 40, 1165), "Giants win. 18-1.", M(30, 900), WHITE, "lm")
        photo_credit(d, sid)

    elif sid == "now":
        big_title(d, 190, [[("2026?", AQUA)]], 150, a, dy)
        # 32 team tiles, all with a loss
        st = 0.4
        for i in range(32):
            if lt < st + i * 0.025: break
            r, c = divmod(i, 8)
            x = 88 + c * 115; y = 470 + r * 130
            d.rounded_rectangle((x, y, x + 100, y + 110), 14, fill=CARD)
            if lt > at("now", "lost") - 0.2 + (i % 8) * 0.02:
                text(d, (x + 50, y + 56), "L", A(70), ORANGE, "mm")
        if lt > at("now", "lost") + 0.2:
            pill(d, W // 2, 1060, "ALL 32 TEAMS HAVE A LOSS", 44, fg=INK, bgc=GOLD, anchor="m")

    elif sid == "take":
        big_title(d, 190, [[("THE ", WHITE), ("TAKE:", AQUA)]], 130, a, dy)
        if lt > 0.3:
            text(d, (80, 400), "It never happens again.", M(56, 900), WHITE, "lm")
        st = at("take", "17") - 0.3
        if lt > st:
            x0 = 60 - slide(lt, st, 600)
            dcard(d, (x0, 470, x0 + 465, 700))
            text(d, (x0 + 232, 515), "REGULAR SEASON", M(28, 900), GREY, "mm")
            text(d, (x0 + 232, 625), "17", A(130), WHITE, "mm")
        st = at("take", "3") - 0.3
        if lt > st:
            x0 = W - 525 + slide(lt, st, 600)
            dcard(d, (x0, 470, x0 + 465, 700))
            text(d, (x0 + 232, 515), "PLAYOFFS (MIN.)", M(28, 900), GREY, "mm")
            text(d, (x0 + 232, 625), "+3", A(130), WHITE, "mm")
        st = at("take", "20-0") - 0.3
        if lt > st:
            x0 = 60 + slide(lt, st, 700)
            dcard(d, (x0, 740, W - 60 + (x0 - 60), 1000), fill=AQUA)
            text(d, (x0 + 40, 790), "PERFECT TODAY", M(30, 900), INK, "lm")
            text(d, (x0 + 40, 905), "20-0", A(150), INK, "lm")
            text(d, (x0 + 430, 905), "17 + 3 = 20", M(40, 800), INK, "lm")
        st = at("take", "Miami") - 0.3
        if lt > st:
            x0 = 60 - slide(lt, st, 600)
            dcard(d, (x0, 1040, W - 60, 1220), outline=ORANGE)
            text(d, (x0 + 40, 1090), "1972 DOLPHINS NEEDED", M(30, 900), GREY, "lm")
            text(d, (x0 + 40, 1170), "17", A(90), ORANGE, "lm")
            text(d, (x0 + 160, 1170), "wins", M(40, 800), WHITE, "lm")

    elif sid == "outro":
        big_title(d, 190, [[("ANOTHER", WHITE)], [("PERFECT ", AQUA), ("SEASON?", ORANGE)]], 120, a, dy)
        opts = [("YES", AQUA, INK), ("NEVER", CARD, WHITE)]
        for i, (s, bg, fg) in enumerate(opts):
            st = 0.4 + i * 0.25
            if lt < st: continue
            x0 = 80 + i * 480; y = 520 + slide(lt, st, 300)
            dcard(d, (x0, y, x0 + 440, y + 280), fill=bg, outline=ORANGE if i else None)
            text(d, (x0 + 220, y + 140), s, A(120), fg, "mm")
        if lt > at("outro", "Tell") - 0.3:
            pill(d, W // 2, 900, "Which team could do it?", 40, fg=INK, bgc=GOLD, anchor="m")
        if lt > 0.8:
            text(d, (W // 2, 1150), "17-0  →  20-0?", A(110), GREY, "mm")
