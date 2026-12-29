"""Most 50-point games in NBA history — records format.
Look: deep midnight navy → black + trophy gold + 'fifty fire' orange, Anton numbers, vertical TOWER bars
(Wilt 118 vs Jordan 31 hook), one-season-vs-a-career bars, Harden 51 box-score card w/ PASSED KOBE stamp,
top-4 horizontal ladder, stacked 'add them up' bar 114 vs 118, active-chasers cards, timeline take.
Photos: wilt cut-out (Globetrotters photo), mj_97 cut-out, harden_bkn cut-out (Nets-era photo), curry + l_b cut-outs."""
import os, json as _json
import ss2
HERE = os.path.dirname(os.path.abspath(__file__))
NAVY1 = (14, 22, 52); NAVY2 = (3, 5, 16)
GOLD = (246, 196, 58); FIRE = (255, 112, 40); WHITE = (248, 248, 245); GREY = (150, 166, 198); CARD = (24, 38, 80); INK = (8, 10, 22)
BULLS = (214, 40, 58); CAVS = (150, 30, 60); LAK = (130, 80, 200); GSW = (40, 110, 220); PHI = (30, 90, 200); KOBE = (120, 70, 190)
ss2.set_theme(bg1=NAVY1, bg2=NAVY2, card=CARD, acc=GOLD, neg=BULLS, white=WHITE, grey=GREY, ink=INK,
              bar=FIRE, handle=GOLD, src=(130, 148, 180), credit_size=17, jersey_alpha=10,
              music="lofi", music_level=0.13, sfx_level=0.22)
from ss2 import *
from cutouts import load_cut, nice_sticker as _ns


def nice_sticker(img, layer, x, y, shadow=(24, 44, 104)):
    tmp = Image.new('RGBA', img.size, (0, 0, 0, 0)); _ns(tmp, layer, x, y, shadow=shadow); img.paste(tmp, (0, 0), tmp)

NAME = "fifty"
DATE = ""
JERSEY = "50"
SPEED = 1.25
SOURCE = "Sources: Basketball-Reference · StatMuse · ESPN · TSN · AP"
GAP = {}

SCENES = [
    ("hook",
     "Wilt Chamberlain scored fifty or more points one hundred eighteen times. The next best? Michael Jordan. Thirty-one.",
     "Wilt Chamberlain scored 50+ points 118 times. The next best? Michael Jordan. 31."),
    ("season",
     "In one season, nineteen sixty-one, sixty-two, Wilt had forty-five fifty-point games. More than Jordan had in his whole career.",
     "In one season, 1961-62, Wilt had 45 fifty-point games. More than Jordan had in his whole career."),
    ("harden",
     "Last month, James Harden passed Kobe Bryant for third. Fifty-one against the Pacers, fourteen for fourteen at the line, at thirty-seven years old.",
     "Last month, James Harden passed Kobe Bryant for third. 51 against the Pacers, 14-for-14 at the line, at 37 years old."),
    ("ladder",
     "So the top four: Wilt, one eighteen. Jordan, thirty-one. Harden, twenty-six. Kobe, twenty-five.",
     "So the top 4: Wilt, 118. Jordan, 31. Harden, 26. Kobe, 25."),
    ("combined",
     "Now add up Jordan, Harden, Kobe, Elgin Baylor and Damian Lillard. One hundred fourteen. Still short of Wilt.",
     "Now add up Jordan, Harden, Kobe, Elgin Baylor and Damian Lillard. 114. Still short of Wilt."),
    ("active",
     "The active chasers? Steph Curry, fifteen. LeBron James, fourteen. Luka Dončić, eleven.",
     "The active chasers? Steph Curry, 15. LeBron James, 14. Luka Dončić, 11."),
    ("take",
     "The take: Wilt's one eighteen is the safest record in sports, and Jordan's thirty-one is safe too. Harden needs six more to pass him, and his last two fifty-pointers came a year apart.",
     "The take: Wilt's 118 is the safest record in sports, and Jordan's 31 is safe too. Harden needs 6 more to pass him, and his last two 50-pointers came a year apart."),
    ("outro",
     "Does anyone ever catch Jordan's thirty-one? Tell us in the comments, and follow Sports Sauce.",
     "Does anyone ever catch Jordan's 31? Tell us in the comments, and follow Sports Sauce."),
]

# arithmetic checks
assert 31 + 26 + 25 + 17 + 15 == 114 and 114 < 118 and 118 - 114 == 4
assert 45 > 31 and 31 + 1 - 26 == 6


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


CUES = [("hook", "boom", 0.1), ("hook", "riser", max(0.0, at("hook", "118") - 1.2)), ("hook", "boom", at("hook", "118")),
        ("hook", "tick", at("hook", "next")), ("hook", "boom", at("hook", "31.")),
        ("season", "boom", at("season", "45")), ("season", "boom", at("season", "career")),
        ("harden", "whoosh", at("harden", "Harden") - 0.2), ("harden", "boom", at("harden", "51")), ("harden", "tick", at("harden", "14-for-14")),
        ("harden", "crowd", at("harden", "37")),
        ("ladder", "tick", at("ladder", "Wilt")), ("ladder", "tick", at("ladder", "Jordan")), ("ladder", "tick", at("ladder", "Harden")),
        ("ladder", "tick", at("ladder", "Kobe")),
        ("combined", "tick", at("combined", "Jordan")), ("combined", "tick", at("combined", "Harden")), ("combined", "tick", at("combined", "Kobe")),
        ("combined", "tick", at("combined", "Baylor")), ("combined", "tick", at("combined", "Lillard")), ("combined", "boom", at("combined", "114")),
        ("combined", "boom", at("combined", "short")),
        ("active", "tick", at("active", "Curry")), ("active", "tick", at("active", "LeBron")), ("active", "tick", at("active", "Luka")),
        ("take", "boom", 0.2), ("take", "tick", at("take", "6")), ("take", "boom", at("take", "apart")),
        ("outro", "tick", at("outro", "Tell"))]

CREDIT = {
    "hook": ["wilt", "mj_97"], "season": ["wilt"], "harden": ["harden_bkn"], "ladder": [], "combined": [],
    "active": ["curry", "l_b"], "take": ["harden_bkn"], "outro": ["mj_97"],
}
NOTE = {"wilt": "Globetrotters photo", "harden_bkn": "Nets-era photo"}


def credit_text(sid):
    cr = _json.load(open(os.path.join(HERE, f"photos_{NAME}", "credits.json")))
    names = {"wilt": "Wilt", "mj_97": "Jordan", "harden_bkn": "Harden", "curry": "Curry", "l_b": "Dončić"}
    parts = [f"{names[s]}: {cr[s]}" + (f" ({NOTE[s]})" if s in NOTE else "") for s in CREDIT.get(sid, [])]
    return ("Photos: " + " · ".join(parts)) if parts else ""


def cut(slot, h, n=""):
    return load_cut(os.path.join(HERE, f"photos_{NAME}", f"_{slot}_cut{n}.png"), h)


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


def tower(d, x, base, w, val, scale, col, lab, lt, st, dur=0.9):
    """vertical bar made of stacked tiles (1 tile = 5 games)"""
    if lt < st: return
    cur = val * ease((lt - st) / dur)
    hpx = int(cur * scale)
    d.rectangle((x, base - hpx, x + w, base), fill=col)
    for yy in range(base, base - hpx, -int(5 * scale)):
        d.line((x, yy, x + w, yy), fill=INK, width=3)
    text(d, (x + w // 2, base - hpx - 60), str(int(round(cur))), A(96), col, "mm")
    text(d, (x + w // 2, base + 45), lab, M(32, 900), WHITE, "mm")


def stamp(d, img, cx, cy, s, lt, st, col=FIRE, size=58, rot=-8):
    if lt < st: return
    k = min(1.0, back((lt - st) / 0.3))
    f = A(size); w = tw(d, s, f) + 60; h = size + 50
    L = Image.new("RGBA", (w + 20, h + 20), (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
    ld.rounded_rectangle((10, 10, w + 10, h + 10), 14, outline=col + (255,), width=8)
    ld.text(((w + 20) // 2, (h + 20) // 2), s, font=f, fill=col + (255,), anchor="mm")
    sc = 1.6 - 0.6 * k
    L = L.resize((max(1, int(L.width * sc)), max(1, int(L.height * sc)))).rotate(rot, expand=True, resample=Image.BICUBIC)
    img.paste(L, (int(cx - L.width / 2), int(cy - L.height / 2)), L)


def draw(v, img, d, sid, lt, dur, a, dy):
    cl = credit_text(sid)
    if cl: text(d, (W // 2, H - 132), cl, M(18 if len(cl) < 110 else 16, 600), (150, 160, 185), "mm")
    if sid == "hook":
        big_title(d, 200, [[("50-POINT", FIRE)], [("GAMES", WHITE)]], 150, a, dy)
        nice_sticker(img, cut("wilt", 760), W - 560 + slide(lt, 0.1, 500), 230, shadow=(140, 90, 10))
        d = ImageDraw.Draw(img)
        base = 1380; sc = 4.4
        tower(d, 140, base, 220, 118, sc, GOLD, "WILT", lt, at("hook", "118") - 0.9)
        st = at("hook", "Jordan") - 0.3
        if lt > st:
            nice_sticker(img, cut("mj_97", 240), 790 + slide(lt, st, 600), 990, shadow=(120, 20, 30))
            d = ImageDraw.Draw(img)
        tower(d, 520, base, 220, 31, sc, BULLS, "JORDAN", lt, at("hook", "31.") - 0.5)
        st = at("hook", "31.") - 0.1
        if lt > st:
            pill(d, 800, 1275, "No. 2", 40, fg=INK, bgc=GOLD)

    elif sid == "season":
        big_title(d, 200, [[("ONE ", WHITE), ("SEASON", GOLD)], [("> A CAREER", WHITE)]], 140, a, dy)
        # polaroid-ish Wilt photo
        if lt > 0.2:
            ph = v.photos.ken("wilt", (300, 380), lt / dur, focus=(0.5, 0.25))
            x0, y0 = W - 400, 520 + slide(lt, 0.2, 300)
            d.rectangle((x0 - 16, y0 - 16, x0 + 316, y0 + 450), fill=WHITE)
            img.paste(ph, (x0, y0)); d = ImageDraw.Draw(img)
            text(d, (x0 + 150, y0 + 415), "WILT CHAMBERLAIN", M(28, 900), INK, "mm")
        rows = [("WILT · 1961-62 ALONE", 45, GOLD, at("season", "45") - 0.5), ("JORDAN · WHOLE CAREER", 31, BULLS, at("season", "career") - 0.6)]
        for i, (lab, val, col, st) in enumerate(rows):
            if lt < st: continue
            y = 1060 + i * 170
            text(d, (80, y), lab, M(34, 900), WHITE, "lm")
            wpx = int(val * 17 * ease((lt - st) / 0.7))
            d.rounded_rectangle((80, y + 30, 80 + max(20, wpx), y + 110), 14, fill=col)
            text(d, (100 + wpx, y + 70), str(count(lt, st, 0.7, 0, val)), A(80), col, "lm")
        stamp(d, img, 880, 1250, "45 > 31", lt, at("season", "career") - 0.1, FIRE, 70)

    elif sid == "harden":
        big_title(d, 200, [[("HARDEN ", WHITE), ("PASSES", GOLD)], [("KOBE", WHITE)]], 140, a, dy)
        nice_sticker(img, cut("harden_bkn", 820, "2"), W - 520 + slide(lt, 0.1, 500), 470, shadow=(110, 20, 40))
        d = ImageDraw.Draw(img)
        st = at("harden", "51") - 0.5
        if lt > st:
            x0 = 60 - slide(lt, st, 700)
            dcard(d, (x0, 560, x0 + 520, 1030), outline=CAVS)
            text(d, (x0 + 30, 605), "NOV 20 · CAVS 128-119 PACERS", M(24, 900), GREY, "lm")
            text(d, (x0 + 30, 740), str(count(lt, st, 0.8, 30, 51)), A(200), FIRE, "lm")
            text(d, (x0 + 270, 760), "PTS", M(40, 900), WHITE, "lm")
            chips = [("15-26 FG", at("harden", "51")), ("7-11 3PT", at("harden", "51") + 0.3), ("14-14 FT", at("harden", "14-for-14") - 0.3)]
            for i, (s, t0) in enumerate(chips):
                if lt > t0:
                    pill(d, x0 + 30 + (i % 2) * 245, 860 + (i // 2) * 80, s, 30, fg=INK if i == 2 else WHITE, bgc=GOLD if i == 2 else (52, 70, 120))
        st = at("harden", "37") - 0.3
        if lt > st:
            dcard(d, (60, 1080, 520, 1250), fill=GOLD)
            text(d, (90, 1120), "AGE", M(30, 900), INK, "lm")
            text(d, (90, 1200), "37", A(110), INK, "lm")
            text(d, (230, 1200), "years old", M(36, 900), INK, "lm")
        stamp(d, img, 790, 1330, "26 > KOBE'S 25", lt, at("harden", "third") - 0.2, FIRE, 56, rot=6)

    elif sid == "ladder":
        big_title(d, 200, [[("THE ", WHITE), ("TOP 4", GOLD)]], 150, a, dy)
        rows = [("WILT CHAMBERLAIN", 118, GOLD, "Wilt"), ("MICHAEL JORDAN", 31, BULLS, "Jordan"),
                ("JAMES HARDEN", 26, FIRE, "Harden"), ("KOBE BRYANT", 25, KOBE, "Kobe")]
        for i, (nm, val, col, w) in enumerate(rows):
            st = at("ladder", w) - 0.3
            if lt < st: continue
            y = 420 + i * 220; x0 = 60 + slide(lt, st, 600)
            dcard(d, (x0, y, W - 60 + (x0 - 60), y + 200))
            text(d, (x0 + 30, y + 55), f"{i + 1}", A(70), GREY, "lm")
            text(d, (x0 + 110, y + 55), nm, M(38, 900), WHITE, "lm")
            bw = int((W - 380) * val / 118 * ease((lt - st) / 0.7))
            d.rounded_rectangle((x0 + 110, y + 100, x0 + 110 + max(14, bw), y + 160), 12, fill=col)
            text(d, (W - 90 + (x0 - 60), y + 70), str(count(lt, st, 0.7, 0, val)), A(96), col, "rm")
        if lt > at("ladder", "Kobe"):
            text(d, (W // 2, 1345), "Gap from No. 1 to No. 2: 87", M(40, 900), GREY, "mm")

    elif sid == "combined":
        big_title(d, 200, [[("ADD THEM ", WHITE), ("UP", GOLD)]], 150, a, dy)
        segs = [("JORDAN", 31, BULLS, "Jordan"), ("HARDEN", 26, FIRE, "Harden"), ("KOBE", 25, KOBE, "Kobe"),
                ("BAYLOR", 17, (60, 170, 150), "Baylor"), ("LILLARD", 15, (220, 60, 80), "Lillard")]
        sc = (W - 160) / 118.0
        y = 620; x = 80; tot = 0
        text(d, (80, y - 50), "5 GREATS COMBINED", M(34, 900), GREY, "lm")
        for i, (nm, val, col, w) in enumerate(segs):
            st = at("combined", w) - 0.3
            if lt < st: break
            k = ease((lt - st) / 0.4); wpx = int(val * sc * k)
            d.rectangle((x, y, x + wpx, y + 150), fill=col)
            d.line((x, y, x, y + 150), fill=INK, width=4)
            if k > 0.6:
                text(d, (x + wpx // 2, y + 55), str(val), A(60), WHITE, "mm")
                text(d, (x + wpx // 2, y + 118), nm, M(17 if val < 20 else 20, 900), WHITE, "mm")
            x += wpx; tot += val
        st = at("combined", "114") - 0.4
        if lt > st:
            text(d, (80, 860), "= " + str(count(lt, st, 0.6, 0, 114)), A(110), WHITE, "lm")
        y2 = 1040
        text(d, (80, y2 - 50), "WILT ALONE", M(34, 900), GOLD, "lm")
        d.rectangle((80, y2, 80 + int(118 * sc), y2 + 150), fill=GOLD)
        text(d, (80 + int(118 * sc) // 2, y2 + 75), "118", A(100), INK, "mm")
        if lt > st:
            xm = 80 + int(114 * sc)
            for k2 in range(560, y2 + 170, 30):
                d.line((xm, k2, xm, k2 + 16), fill=WHITE, width=4)
        stamp(d, img, W // 2, 1340, "STILL 4 SHORT", lt, at("combined", "short") - 0.3, FIRE, 70)

    elif sid == "active":
        big_title(d, 200, [[("THE ", WHITE), ("CHASERS", GOLD)]], 150, a, dy)
        text(d, (80, 400), "most 50-point games, active players*", M(32, 800), GREY, "lm")
        cards = [("STEPH CURRY", 15, GSW, "Curry", "curry", ""), ("LeBRON JAMES", 14, PHI, "LeBron", None, ""),
                 ("LUKA DONČIĆ", 11, LAK, "Luka", "l_b", "")]
        for i, (nm, val, col, w, slot, n) in enumerate(cards):
            st = at("active", w) - 0.3
            if lt < st: continue
            y = 470 + i * 300; x0 = 60 + slide(lt, st, 700)
            dcard(d, (x0, y, W - 60 + (x0 - 60), y + 270))
            d.rounded_rectangle((x0, y, x0 + 22, y + 270), 10, fill=col)
            text(d, (x0 + 60, y + 80), nm, A(70), WHITE, "lm")
            text(d, (x0 + 60, y + 190), str(count(lt, st, 0.6, 0, val)), A(130), GOLD, "lm")
            text(d, (x0 + 250, y + 205), "fifty-point games", M(30, 800), GREY, "lm")
            if slot:
                h = 300 if slot == "curry" else 330
                c = cut(slot, h, n)
                nice_sticker(img, c, W - 80 - c.width + (x0 - 60), y - 40 if slot == "l_b" else y - 25, shadow=col)
                d = ImageDraw.Draw(img)
        if lt > at("active", "Luka"):
            text(d, (W // 2, 1375), "*regular season, Basketball-Reference", M(26, 700), GREY, "mm")

    elif sid == "take":
        big_title(d, 200, [[("THE ", WHITE), ("TAKE:", GOLD)]], 150, a, dy)
        if lt > 0.3:
            dcard(d, (60, 400, W - 60, 560), fill=GOLD)
            text(d, (100, 480), "118", A(110), INK, "lm")
            text(d, (330, 480), "SAFE FOREVER", M(52, 900), INK, "lm")
        st = at("take", "Jordan's") - 0.3
        if lt > st:
            x0 = 60 + slide(lt, st, 700)
            dcard(d, (x0, 590, W - 60 + (x0 - 60), 750), outline=BULLS)
            text(d, (x0 + 40, 670), "31", A(110), BULLS, "lm")
            text(d, (x0 + 270, 670), "SAFE TOO", M(52, 900), WHITE, "lm")
        st = at("take", "6") - 0.3
        if lt > st:
            nice_sticker(img, cut("harden_bkn", 520), W - 380, 800, shadow=(110, 20, 40))
            d = ImageDraw.Draw(img)
            dcard(d, (60, 800, 640, 990))
            text(d, (90, 845), "HARDEN NEEDS", M(30, 900), GREY, "lm")
            text(d, (90, 935), str(count(lt, st, 0.5, 0, 6)) + " MORE", A(96), FIRE, "lm")
        st = at("take", "apart") - 1.2
        if lt > st:
            y = 1180
            d.line((100, y, 560, y), fill=GREY, width=6)
            for i, (yr, pts, team) in enumerate([("NOV 2025", "55", "Clippers"), ("NOV 2026", "51", "Cavs")]):
                if lt < st + i * 0.5: continue
                x = 140 + i * 380
                d.ellipse((x - 26, y - 26, x + 26, y + 26), fill=FIRE, outline=WHITE, width=5)
                text(d, (x, y - 70), pts, A(70), WHITE, "mm")
                text(d, (x, y + 55), yr, M(28, 900), GREY, "mm")
                text(d, (x, y + 95), team, M(26, 800), GREY, "mm")
            if lt > st + 0.9:
                pill(d, 330, y + 140, "1 A YEAR", 36, fg=INK, bgc=GOLD, anchor="m")

    elif sid == "outro":
        big_title(d, 200, [[("CATCH ", WHITE), ("MJ'S", BULLS)], [("31?", GOLD)]], 150, a, dy)
        nice_sticker(img, cut("mj_97", 700), W - 620 + slide(lt, 0.1, 500), 560, shadow=(120, 20, 30))
        d = ImageDraw.Draw(img)
        if lt > at("outro", "Tell") - 0.3:
            pill(d, 80, 1300, "YES or NO? Tell us below", 40, fg=INK, bgc=GOLD)
