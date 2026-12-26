"""Debate: Aaron Rodgers may have thrown his last pass (released by the Steelers in Nov 2026, still a free agent) —
where does he rank all-time?  Look: pale sage paper with faint chalk 'X & O' play-diagram doodles, Packers green +
gold, Steelers black/gold only on the exit card, Barlow Condensed heads in gold-underlined 'tab' labels, Anton
numbers, scales-of-justice FOR / AGAINST tabs, green THE TAKE card with a gold ribbon, rank ladder of TD passes.
Photos are Packers-era (labelled)."""
import os, json as _json
import ss2
import ep_fake3 as fk
from PIL import ImageFont, Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
BG = (236, 241, 232); INK = (20, 34, 28); GREEN = (24, 72, 52); GOLD = (244, 178, 30); DKGOLD = (190, 132, 10)
BLACK = (18, 18, 18); STEEL = (255, 182, 18); WHITE = (255, 255, 255); GREY = (98, 110, 100); LIGHT = (214, 224, 210)
CHALK = (220, 229, 216); RED = (178, 40, 40)
ss2.set_theme(style="light", bg1=BG, bg2=BG, dots=(226, 233, 222), card=WHITE, acc=GREEN,
              neg=RED, white=WHITE, grey=GREY, ink=INK, logo=GREEN, bar=GOLD, handle=GREEN,
              src=(112, 122, 112), credit_size=17, font_head=f"{HERE}/fonts/BarlowCondensed-Bold.ttf",
              font_body=f"{HERE}/fonts/Montserrat.ttf", jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.22)
from ss2 import *
from cutouts import load_cut, nice_sticker as _ns


def nice_sticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return _ns(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); _ns(c, layer, x, y, shadow); img.paste(c, (0, 0), c)


NAME = "rodgersrank"
DATE = ""
JERSEY = ""
SPEED = 1.22
SOURCE = "Sources: NFL.com · Steelers.com · AP · ESPN · Packers.com · Guinness World Records"
fk.FOCUS.update({"rodgers_a": (0.5, 0.25), "rodgers_b": (0.5, 0.22)})
polaroid, stamp = fk.polaroid, fk.stamp
GAP = {"hook": 0.3, "exit": 0.3, "mvp": 0.25, "rating": 0.3, "streak": 0.25, "tds": 0.3, "against": 0.3, "take": 0.35}
_af = {}


def N(size):  # Anton numbers
    if size not in _af: _af[size] = ImageFont.truetype(f"{HERE}/fonts/Anton.ttf", size)
    return _af[size]


SCENES = [
    ("hook",
     "Aaron Rodgers may have thrown his last NFL pass. So where does he rank all-time?",
     "Aaron Rodgers may have thrown his last NFL pass. So where does he rank all-time?"),
    ("exit",
     "In November, the Steelers benched him, then released him. He cleared waivers, and he's still a free agent.",
     "In November, the Steelers benched him, then released him. He cleared waivers, and he's still a free agent."),
    ("mvp",
     "The case for him starts with four MVPs. Only Peyton Manning has more, with five.",
     "The case for him starts with 4 MVPs. Only Peyton Manning has more, with 5."),
    ("rating",
     "Twenty eleven: forty-five touchdowns, six interceptions, a one twenty-two point five passer rating. Still the single-season record.",
     "2011: 45 touchdowns, 6 interceptions, a 122.5 passer rating. Still the single-season record."),
    ("streak",
     "In twenty eighteen, four hundred two straight passes without an interception. Another record.",
     "In 2018, 402 straight passes without an interception. Another record."),
    ("tds",
     "And he's third all-time in touchdown passes, behind only Tom Brady and Drew Brees.",
     "And he's 3rd all-time in touchdown passes, behind only Tom Brady and Drew Brees."),
    ("against",
     "The case against him: one Super Bowl ring in twenty-two seasons. And it came against the Steelers, the team that just cut him.",
     "The case against him: 1 Super Bowl ring in 22 seasons. And it came against the Steelers, the team that just cut him."),
    ("take",
     "The take: Rodgers is a top five quarterback ever, but not top three. Four MVPs and that rating record still can't make up for one ring.",
     "The take: Rodgers is a top-5 QB ever, but not top 3. 4 MVPs and that rating record still can't make up for 1 ring."),
    ("outro",
     "Where does Rodgers rank on your all-time list? Comment, and follow Sports Sauce.",
     "Where does Rodgers rank on your all-time list? Comment, and follow Sports Sauce."),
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


CUES = [("hook", "boom", 0.1), ("hook", "tick", at("hook", "last")), ("hook", "riser", at("hook", "So")),
        ("hook", "boom", at("hook", "rank")),
        ("exit", "whoosh", 0.0), ("exit", "boom", at("exit", "benched")), ("exit", "boom", at("exit", "released")),
        ("exit", "tick", at("exit", "waivers")), ("exit", "tick", at("exit", "free")),
        ("mvp", "whoosh", 0.0), ("mvp", "boom", at("mvp", "4")), ("mvp", "tick", at("mvp", "Peyton")), ("mvp", "boom", at("mvp", "5.")),
        ("rating", "whoosh", 0.0), ("rating", "tick", at("rating", "45")), ("rating", "tick", at("rating", "6")),
        ("rating", "boom", at("rating", "122.5")), ("rating", "boom", at("rating", "record")),
        ("streak", "riser", 0.0), ("streak", "boom", at("streak", "402")), ("streak", "boom", at("streak", "Another")),
        ("tds", "whoosh", 0.0), ("tds", "boom", at("tds", "3rd")), ("tds", "tick", at("tds", "Brady")), ("tds", "tick", at("tds", "Brees")),
        ("against", "whoosh", 0.0), ("against", "boom", at("against", "1")), ("against", "tick", at("against", "22")),
        ("against", "boom", at("against", "Steelers")),
        ("take", "boom", 0.15), ("take", "tick", at("take", "top-5")), ("take", "boom", at("take", "not")), ("take", "boom", at("take", "ring.")),
        ("outro", "tick", at("outro", "list"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["rodgers_b"], "exit": [], "mvp": ["rodgers_a"], "rating": [], "streak": [], "tds": [],
                "against": ["rodgers_a"], "take": ["rodgers_b"], "outro": ["rodgers_b"]}


def credit_line(sid): return ""


def draw_credits(d, sid):
    names = []
    for s in SCENE_PHOTOS.get(sid, []):
        c = PHOTO_CREDITS.get(s)
        if c and c not in names: names.append(c)
    if not names: return
    text(d, (W // 2, H - 100), "Photo (Packers era): " + " · ".join(names) + ", via Wikimedia Commons", M(17, 600), ss2.TH["src"], "mm")


def cut(slot, height):
    return load_cut(f"{HERE}/photos_{NAME}/_{slot}_cut.png", height)


def chalk(d, lt):
    """Faint chalk play-diagram doodles (X's, O's, route arrows) drifting slowly upward."""
    off = int(lt * 18) % 420
    for j in range(-1, 6):
        for i in range(3):
            x = 120 + i * 380 + (j % 2) * 160
            y = j * 420 - off + 60
            if (i + j) % 2 == 0:
                d.line((x - 22, y - 22, x + 22, y + 22), fill=CHALK, width=6)
                d.line((x - 22, y + 22, x + 22, y - 22), fill=CHALK, width=6)
            else:
                d.ellipse((x - 24, y - 24, x + 24, y + 24), outline=CHALK, width=6)
            d.line((x + 40, y, x + 150, y - 90), fill=CHALK, width=5)
            d.line((x + 150, y - 90, x + 230, y - 90), fill=CHALK, width=5)
            d.polygon([(x + 230, y - 104), (x + 258, y - 90), (x + 230, y - 76)], fill=CHALK)


def tab(d, x, y, s, size=46, fg=WHITE, bgc=GREEN, line=GOLD):
    f = A(size); w = tw(d, s, f)
    d.rectangle((x, y, x + w + 44, y + int(size * 1.35)), fill=bgc)
    d.rectangle((x, y + int(size * 1.35), x + w + 44, y + int(size * 1.35) + 8), fill=line)
    text(d, (x + 22, y + int(size * 0.67)), s, f, fg, "lm")


def title(d, y, lines, size, a=1.0, dy=0, x0=80):
    f = A(size)
    for line in lines:
        x = x0
        for s, kind in line:
            w = tw(d, s, f)
            if isinstance(kind, tuple) and kind[0] == "box":
                d.rectangle((x - 14, y + dy + int(size * 0.06), x + w + 14, y + dy + int(size * 1.04)), fill=kind[1])
                d.rectangle((x - 14, y + dy + int(size * 1.04), x + w + 14, y + dy + int(size * 1.04) + 10), fill=GOLD)
                text(d, (x, y + dy), s, f, WHITE); x += w + 30
            else:
                text(d, (x, y + dy), s, f, INK if kind == "ink" else kind); x += w
        y += int(size * 1.12)
    return y


def card(d, box, r=12, fill=WHITE, outline=None, width=0, edge=None):
    d.rounded_rectangle((box[0] + 6, box[1] + 12, box[2] + 6, box[3] + 12), r, fill=(206, 216, 202))
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)
    if edge: d.rectangle((box[0], box[1] + r, box[0] + 16, box[3] - r), fill=edge)


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def trophy(d, cx, cy, s=1.0, col=GOLD, outline=None):
    d.rounded_rectangle((cx - 40 * s, cy - 60 * s, cx + 40 * s, cy + 10 * s), int(20 * s), fill=col, outline=outline, width=3)
    d.arc((cx - 62 * s, cy - 52 * s, cx - 22 * s, cy - 8 * s), 90, 270, fill=col if not outline else outline, width=int(8 * s))
    d.arc((cx + 22 * s, cy - 52 * s, cx + 62 * s, cy - 8 * s), 270, 90, fill=col if not outline else outline, width=int(8 * s))
    d.rectangle((cx - 9 * s, cy + 10 * s, cx + 9 * s, cy + 36 * s), fill=col if not outline else outline)
    d.rounded_rectangle((cx - 36 * s, cy + 34 * s, cx + 36 * s, cy + 52 * s), 6, fill=col if not outline else outline)


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)
    chalk(d, lt)

    if sid == "hook":
        m = cut("rodgers_b", 1060)
        nice_sticker(img, m, W - m.width + 230 + slide(lt, 0.05, 500), H - m.height - 330, GOLD); d = ImageDraw.Draw(img)
        title(d, 190, [[("AARON", "ink")], [("RODGERS", ("box", GREEN))]], 150, a, dy)
        L = at("hook", "last") - 0.3
        if lt > L:
            x = 60 + slide(lt, L, -500)
            card(d, (x, 560, x + 520, 820), fill=WHITE, edge=GOLD)
            text(d, (x + 50, 615), "LAST NFL PASS", M(26, 900), GREY, "lm")
            text(d, (x + 50, 720), "ALREADY", A(92), GREEN, "lm")
            text(d, (x + 50, 790), "THROWN?", A(48), DKGOLD, "lm")
        R = at("hook", "rank") - 0.3
        if lt > R:
            x = 60 + slide(lt, R, -500)
            card(d, (x, 880, x + 520, 1200), fill=GREEN)
            text(d, (x + 50, 935), "ALL-TIME QB RANK", M(26, 900), (190, 214, 196), "lm")
            punch(d, (x + 260, 1080), "#?", 200, lt, R, GOLD)

    elif sid == "exit":
        title(d, 190, [[("THE ", "ink"), ("EXIT", ("box", BLACK))]], 150, a, dy)
        text(d, (80, 380), "PITTSBURGH · NOVEMBER 2026", M(30, 900), GREY, "la")
        steps = [("benched", "BENCHED", "for Mason Rudolph"), ("released", "RELEASED", "by the Steelers"),
                 ("waivers", "CLEARED WAIVERS", "no claim"), ("free", "FREE AGENT", "still unsigned")]
        for i, (w, big, small) in enumerate(steps):
            S = at("exit", w) - 0.35
            if lt < S: continue
            y = 480 + i * 225
            x = 60 + slide(lt, S, 700)
            last = i == 3
            card(d, (x, y, W - 60 + (x - 60), y + 190), fill=BLACK if not last else STEEL)
            d.ellipse((x + 40, y + 45, x + 140, y + 145), fill=STEEL if not last else BLACK)
            text(d, (x + 90, y + 95), str(i + 1), N(60), BLACK if not last else STEEL, "mm")
            text(d, (x + 180, y + 75), big, A(76), WHITE if not last else BLACK, "lm")
            text(d, (x + 182, y + 145), small, M(30, 800), (200, 200, 200) if not last else (60, 50, 20), "lm")
            if i < 3:
                d.polygon([(W // 2 - 22, y + 196), (W // 2 + 22, y + 196), (W // 2, y + 226)], fill=GREY)

    elif sid == "mvp":
        tab(d, 80, 190, "THE CASE FOR", 54)
        title(d, 300, [[("4 MVPs", ("box", GREEN))]], 140, a, dy)
        polaroid(img, v, "rodgers_a", W - 230, 420, 280, 300, 5, prog, back((lt - 0.05) / 0.35)); d = ImageDraw.Draw(img)
        F = at("mvp", "4") - 0.3
        for i, yr in enumerate(["2011", "2014", "2020", "2021"]):
            if lt > F + i * 0.18:
                cx = 175 + i * 245; cy = 760
                trophy(d, cx, cy, 1.25)
                text(d, (cx, cy + 105), yr, N(46), GREEN, "mm")
        P = at("mvp", "Peyton") - 0.3
        if lt > P:
            y = 980
            card(d, (60, y, W - 60, y + 360), fill=WHITE, edge=GREEN)
            text(d, (120, y + 60), "MOST MVP AWARDS EVER", M(28, 900), GREY, "lm")
            rows = [("PEYTON MANNING", 5, DKGOLD), ("AARON RODGERS", 4, GREEN)]
            for k, (nm, n, col) in enumerate(rows):
                yy = y + 140 + k * 110
                text(d, (120, yy), nm, A(52), INK, "lm")
                for j in range(n):
                    if lt > P + 0.3 + j * 0.08:
                        d.rounded_rectangle((560 + j * 88, yy - 34, 630 + j * 88, yy + 34), 10, fill=col)
            F5 = at("mvp", "5.") - 0.3
            if lt > F5: pill(d, W - 280, y + 30, "No. 2 ALL-TIME", 28, fg=WHITE, bgc=GREEN)

    elif sid == "rating":
        tab(d, 80, 190, "THE CASE FOR", 54)
        title(d, 300, [[("2011", ("box", GREEN)), ("SEASON", "ink")]], 140, a, dy)
        T = at("rating", "45") - 0.3
        if lt > T:
            card(d, (60, 520, 520, 800), fill=WHITE, edge=GREEN)
            text(d, (110, 570), "TOUCHDOWNS", M(26, 900), GREY, "lm")
            punch(d, (290, 700), "45", 160, lt, T, GREEN)
        I = at("rating", "6") - 0.3
        if lt > I:
            card(d, (560, 520, W - 60, 800), fill=WHITE, edge=RED)
            text(d, (610, 570), "INTERCEPTIONS", M(26, 900), GREY, "lm")
            punch(d, (790, 700), "6", 160, lt, I, RED)
        R = at("rating", "122.5") - 0.4
        if lt > R:
            card(d, (60, 860, W - 60, 1180), fill=GREEN)
            text(d, (W // 2, 915), "PASSER RATING", M(30, 900), (190, 214, 196), "mm")
            k = ease((lt - R) / 0.8)
            punch(d, (W // 2, 1060), f"{122.5 * k:.1f}", 210, lt, R, GOLD)
        C = at("rating", "record") - 0.4
        if lt > C:
            stamp(img, "STILL THE NFL RECORD", W // 2, 1300, lt, C, GREEN, 66, -3, fill=WHITE); d = ImageDraw.Draw(img)

    elif sid == "streak":
        tab(d, 80, 190, "THE CASE FOR", 54)
        title(d, 300, [[("NO PICKS.", "ink")], [("FOR MONTHS.", ("box", GREEN))]], 120, a, dy)
        # 402 passes as a dot field: 20 cols x 21 rows = 420 cells; fill 402
        S = at("streak", "402") - 0.9
        n = 0 if lt < S else min(402, int(402 * ease((lt - S) / 1.1)))
        x0, y0, sp = 105, 610, 44
        for i in range(402):
            r, c = divmod(i, 20)
            cx, cy = x0 + c * sp, y0 + r * 22
            col = GREEN if i < n else LIGHT
            d.ellipse((cx - 9, cy - 9, cx + 9, cy + 9), fill=col)
        if lt > S:
            card(d, (220, 1070, W - 220, 1300), fill=WHITE, edge=GOLD)
            text(d, (W // 2, 1118), "STRAIGHT PASSES, 0 INT", M(26, 900), GREY, "mm")
            text(d, (W // 2, 1215), f"{n}", N(120), GREEN, "mm")
        A2 = at("streak", "Another") - 0.3
        if lt > A2:
            stamp(img, "NFL RECORD", W // 2, 1400, lt, A2, DKGOLD, 60, 4, fill=WHITE); d = ImageDraw.Draw(img)

    elif sid == "tds":
        tab(d, 80, 190, "THE CASE FOR", 54)
        title(d, 300, [[("TD PASSES,", "ink")], [("ALL-TIME", ("box", GREEN))]], 120, a, dy)
        rows = [("1", "TOM BRADY", "Brady"), ("2", "DREW BREES", "Brees"), ("3", "AARON RODGERS", "3rd")]
        for i, (rk, nm, w) in enumerate(rows):
            S = at("tds", w) - 0.35
            if lt < S: continue
            y = 620 + i * 220
            x = 60 + slide(lt, S, 700)
            me = i == 2
            card(d, (x, y, W - 60 + (x - 60), y + 180), fill=GREEN if me else WHITE, edge=None if me else LIGHT)
            text(d, (x + 90, y + 90), rk, N(110), GOLD if me else GREY, "mm")
            text(d, (x + 190, y + 90), nm, A(78), WHITE if me else INK, "lm")
        if lt > at("tds", "Brees") + 0.4:
            text(d, (W // 2, 1320), "passed Peyton Manning (539) in October", M(30, 800), GREY, "mm")

    elif sid == "against":
        tab(d, 80, 190, "THE CASE AGAINST", 54, bgc=RED, line=INK)
        R = at("against", "1") - 0.3
        title(d, 300, [[("1 RING", ("box", RED))]], 140, a, dy)
        if lt > R:
            card(d, (60, 500, W - 60, 820), fill=WHITE, edge=RED)
            trophy(d, 200, 650, 1.4)
            text(d, (330, 600), "SUPER BOWL WINS", M(28, 900), GREY, "lm")
            punch(d, (330, 700), "1", 140, lt, R, RED, "lm")
            S22 = at("against", "22") - 0.3
            if lt > S22:
                text(d, (470, 700), "in 22 seasons", A(64), INK, "lm")
        T = at("against", "Steelers") - 0.4
        if lt > T:
            x = 60 + slide(lt, T, 700)
            card(d, (x, 880, x + W - 120, 1230), fill=BLACK)
            text(d, (x + 50, 935), "SUPER BOWL XLV · FEB 2011", M(28, 900), STEEL, "lm")
            text(d, (x + 50, 1030), "PACKERS 31", A(80), (120, 200, 150), "lm")
            text(d, (x + 50, 1120), "STEELERS 25", A(80), STEEL, "lm")
            text(d, (x + 50, 1195), "Rodgers: Super Bowl MVP", M(28, 800), (210, 210, 210), "lm")
        if lt > at("against", "cut") - 0.3:
            polaroid(img, v, "rodgers_a", W - 220, 1060, 230, 250, -6, prog, back((lt - at("against", "cut") + 0.3) / 0.35)); d = ImageDraw.Draw(img)

    elif sid == "take":
        y = 190 + dy
        card(d, (60, y, W - 60, y + 740), fill=GREEN)
        d.rectangle((60, y + 40, 400, y + 140), fill=GOLD)
        d.polygon([(400, y + 40), (440, y + 90), (400, y + 140)], fill=GOLD)
        text(d, (100, y + 90), "THE TAKE", A(70), GREEN, "lm")
        f = A(72)
        lines = [("TOP 5 QB EVER?  YES.", WHITE, at("take", "top-5")),
                 ("TOP 3?  NOT QUITE.", GOLD, at("take", "not")),
                 ("4 MVPs + THE RATING RECORD", (200, 222, 206), at("take", "MVPs")),
                 ("STILL ONLY 1 RING.", WHITE, at("take", "ring."))]
        for i, (ln, col, st) in enumerate(lines):
            if lt > st - 0.3:
                text(d, (110, y + 230 + i * 120), ln, f, col, "lm")
        m = cut("rodgers_b", 560)
        nice_sticker(img, m, W - m.width - 10 + slide(lt, 0.2, 500), H - m.height - 420, GOLD); d = ImageDraw.Draw(img)
        if lt > at("take", "MVPs") - 0.3:
            x = 70
            for k, (big, small, col) in enumerate([("4", "MVPs", GREEN), ("122.5", "RATING", DKGOLD), ("1", "RING", RED)]):
                yy = 990 + k * 145
                card(d, (x, yy, x + 420, yy + 120), fill=WHITE, edge=col)
                text(d, (x + 50, yy + 60), big, N(72), col, "lm")
                text(d, (x + 400, yy + 60), small, M(28, 900), GREY, "rm")

    elif sid == "outro":
        title(d, 190, [[("WHERE DOES", "ink")], [("HE RANK?", ("box", GREEN))]], 140, a, dy)
        polaroid(img, v, "rodgers_b", W // 2, 740, 400, 420, -3, prog, back((lt - 0.1) / 0.35)); d = ImageDraw.Draw(img)
        text(d, (W // 2, 1010), "Aaron Rodgers · Packers photo", M(24, 700), GREY, "mm")
        if lt > 0.6:
            for k, s in enumerate(["TOP 3", "TOP 5", "TOP 10"]):
                pill(d, 210 + k * 330, 1100, s, 42, fg=WHITE if k != 1 else GREEN, bgc=GREEN if k != 1 else GOLD, anchor="m")
        if lt > at("outro", "Comment") - 0.2:
            text(d, (W // 2, 1320), "Comment below · Follow @sportssauce", M(32, 800), GREY, "mm")

    draw_credits(ImageDraw.Draw(img), sid)
