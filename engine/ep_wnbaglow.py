"""WNBA then vs now — 2023 vs 2026 attendance glow-up.
Then-vs-now format: light pale-gold bg in Fever navy/red/gold, Anton, THEN|NOW split columns with greyed 'then'
and counting 'now', % change chips, sellout seat grid, take card in Valkyries violet. AI voice."""
import os, json as _json
import ss2
import ep_fake3 as fk
HERE = os.path.dirname(os.path.abspath(__file__))
BG = (250, 246, 232); INK = (12, 28, 60); NAVY = (0, 45, 98); RED = (224, 58, 62); GOLD = (255, 205, 30)
WHITE = (255, 255, 255); GREY = (128, 128, 140); PALE = (214, 214, 222); VIO = (108, 62, 170); LILAC = (214, 196, 246)
ss2.set_theme(style="light", bg1=BG, bg2=BG, dots=(236, 228, 204), card=WHITE, acc=RED,
              neg=RED, white=WHITE, grey=GREY, ink=INK, logo=INK, bar=NAVY, handle=RED,
              src=(120, 118, 128), credit_size=17, font_head=f"{HERE}/fonts/Anton.ttf", font_body=f"{HERE}/fonts/Montserrat.ttf",
              jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.22)
from ss2 import *
from cutouts import load_cut, nice_sticker as _ns
def nice_sticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return _ns(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); _ns(c, layer, x, y, shadow); img.paste(c, (0, 0), c)

NAME = "wnbaglow"
DATE = ""
JERSEY = ""
SPEED = 1.3
SOURCE = "Sources: WNBA.com · NBA PR · AP · ESPN · Front Office Sports · CBS News"
polaroid, stamp, count = fk.polaroid, fk.stamp, fk.count
GAP = {"hook": 0.3, "crowd": 0.3, "sell": 0.3, "total": 0.3, "clark": 0.3, "take": 0.35}

SCENES = [
    ("hook",
     "In twenty twenty-three, the average W N B A crowd was six thousand six hundred fifteen. What about now?",
     "In 2023, the average WNBA crowd was 6,615. What about now?"),
    ("crowd",
     "This season: eleven thousand four hundred seventy-four a game. Up seventy-three percent.",
     "This season: 11,474 a game. Up 73 percent."),
    ("sell",
     "Sellouts: forty-five in twenty twenty-three. Two hundred twelve this season. Sixty-four percent of all games.",
     "Sellouts: 45 in 2023. 212 this season. 64 percent of all games."),
    ("total",
     "Total fans: one point five nine million then, three point seven nine million now, with fifteen teams instead of twelve.",
     "Total fans: 1.59 million then, 3.79 million now, with 15 teams instead of 12."),
    ("clark",
     "Yes, the Clark effect is real. The Fever drew a league-best fifteen thousand one hundred sixteen per road game, and Sky versus Fever pulled three point three one million viewers.",
     "Yes, the Clark effect is real. The Fever drew a league-best 15,116 per road game, and Sky vs Fever pulled 3.31 million viewers."),
    ("take",
     "The take: it's not a one-player bubble anymore. The Valkyries didn't exist in twenty twenty-three. This year they led the league in attendance, and won the title.",
     "The take: it's not a one-player bubble anymore. The Valkyries didn't exist in 2023. This year they led the league in attendance, and won the title."),
    ("outro",
     "The average crowd in twenty thirty? Drop your number below, and follow Sports Sauce.",
     "The average crowd in 2030? Drop your number below, and follow Sports Sauce."),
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


CUES = [("hook", "whoosh", 0.0), ("hook", "tick", at("hook", "6,615")), ("hook", "boom", at("hook", "now")),
        ("crowd", "riser", at("crowd", "11,474") - 0.6), ("crowd", "boom", at("crowd", "11,474")),
        ("crowd", "tick", at("crowd", "73")),
        ("sell", "tick", at("sell", "45")), ("sell", "boom", at("sell", "212")), ("sell", "crowd", at("sell", "64") - 0.1),
        ("total", "tick", at("total", "1.59")), ("total", "boom", at("total", "3.79")), ("total", "tick", at("total", "15", 2)),
        ("clark", "whoosh", 0.0), ("clark", "boom", at("clark", "15,116")), ("clark", "tick", at("clark", "3.31")),
        ("take", "boom", 0.15), ("take", "tick", at("take", "attendance")), ("take", "crowd", at("take", "title") - 0.2),
        ("outro", "tick", at("outro", "2030"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": [], "crowd": [], "sell": [], "total": [], "clark": ["clark_b"], "take": [], "outro": []}


def credit_line(sid): return ""


def draw_credits(d, sid):
    names = []
    for s in SCENE_PHOTOS.get(sid, []):
        c = PHOTO_CREDITS.get(s)
        if c and c not in names: names.append(c)
    if not names: return
    text(d, (W // 2, H - 100), "Photo: " + " · ".join(names) + ", via Wikimedia Commons", M(17, 600), ss2.TH["src"], "mm")


def cut(slot, height):
    return load_cut(f"{HERE}/photos_{NAME}/_{slot}_cut.png", height)


def title(d, y, lines, size, dy=0):
    f = A(size)
    for line in lines:
        x = 80
        for s, kind in line:
            w = tw(d, s, f)
            if isinstance(kind, tuple) and kind[0] == "box":
                d.rectangle((x - 8, y + dy + int(size * 0.1), x + w + 16, y + dy + int(size * 1.22)), fill=kind[1])
                text(d, (x + 4, y + dy), s, f, kind[2] if len(kind) > 2 else WHITE); x += w + 30
            else:
                text(d, (x, y + dy), s, f, INK if kind == "ink" else kind); x += w
        y += int(size * 1.2)
    return y


def card(d, box, r=22, fill=WHITE, outline=INK, width=5):
    d.rounded_rectangle((box[0] + 12, box[1] + 12, box[2] + 12, box[3] + 12), r, fill=(228, 220, 196))
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def fmt(n, dec=0):
    return f"{n:,.{dec}f}"


def split(d, lt, y0, label, then_val, now_val, t_then, t_now, dec=0, suffix=""):
    """THEN | NOW columns: then greyed on paper card, now navy card counting up."""
    text(d, (W // 2, y0), label, M(34, 900), GREY, "mm")
    L = (60, y0 + 50, W // 2 - 20, y0 + 450); R = (W // 2 + 20, y0 + 50, W - 60, y0 + 450)
    if lt > t_then:
        o = slide(lt, t_then, 500)
        card(d, (L[0] - o, L[1], L[2] - o, L[3]), fill=WHITE, outline=PALE)
        cx = (L[0] + L[2]) // 2 - o
        pill(d, cx, L[1] + 30, "THEN · 2023", 30, fg=WHITE, bgc=GREY, anchor="m")
        text(d, (cx, L[1] + 235), fmt(then_val, dec) + suffix, A(108 if len(fmt(then_val, dec)) < 6 else 96), GREY, "mm")
    if lt > t_now:
        o = slide(lt, t_now, 500)
        card(d, (R[0] + o, R[1], R[2] + o, R[3]), fill=NAVY, outline=NAVY)
        cx = (R[0] + R[2]) // 2 + o
        pill(d, cx, R[1] + 30, "NOW · 2026", 30, fg=NAVY, bgc=GOLD, anchor="m")
        k = ease((lt - t_now) / 0.7)
        v = then_val + (now_val - then_val) * k
        text(d, (cx, R[1] + 235), fmt(v, dec) + suffix, A(108 if len(fmt(now_val, dec)) < 6 else 96), WHITE, "mm")
    # arrow between
    if lt > t_now:
        d.polygon([(W // 2 - 26, y0 + 220), (W // 2 + 30, y0 + 250), (W // 2 - 26, y0 + 280)], fill=RED)


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        title(d, 200, [[("THEN ", "ink"), ("VS", ("box", RED)), (" NOW", "ink")]], 150, dy)
        text(d, (80, 420), "The WNBA's 3-season glow-up", M(40, 800), GREY, "lm")
        T = at("hook", "6,615") - 0.3
        if lt > T:
            card(d, (60, 540, W - 60, 960), fill=WHITE, outline=PALE)
            pill(d, 100, 575, "2023 · AVERAGE CROWD", 32, fg=WHITE, bgc=GREY)
            punch(d, (W // 2, 790), "6,615", 200, lt, T, GREY)
        N = at("hook", "What") - 0.3
        if lt > N:
            card(d, (60 + slide(lt, N, 700), 1020, W - 60 + slide(lt, N, 700), 1380), fill=NAVY, outline=NAVY)
            text(d, (W // 2 + slide(lt, N, 700), 1150), "2026?", A(150), GOLD, "mm")
            text(d, (W // 2 + slide(lt, N, 700), 1300), "keep watching", M(34, 800), WHITE, "mm")

    elif sid == "crowd":
        title(d, 200, [[("AVERAGE ", "ink"), ("CROWD", ("box", NAVY))]], 120, dy)
        split(d, lt, 470, "FANS PER GAME", 6615, 11474, 0.05, at("crowd", "11,474") - 0.3)
        P = at("crowd", "73") - 0.3
        if lt > P:
            stamp(img, "+73%", W // 2, 1150, lt, P, RED, 150, -6, fill=WHITE)
        if lt > P + 0.5:
            text(d, (W // 2, 1340), "Highest average in league history", M(32, 800), INK, "mm")

    elif sid == "sell":
        title(d, 200, [[("SOLD ", "ink"), ("OUT", ("box", RED))]], 130, dy)
        # seat grid: 330 games as dots, sellouts fill in
        T1 = at("sell", "45") - 0.3; T2 = at("sell", "212") - 0.3
        cols, rows = 22, 15; s = 40; x0 = (W - cols * s) // 2 + 4; y0 = 470
        if lt > T1:
            n = 45 if lt < T2 else int(45 + (212 - 45) * ease((lt - T2) / 0.9))
            for i in range(cols * rows):
                r, c = divmod(i, cols)
                col = (RED if lt >= T2 else GREY) if i < n else (226, 222, 210)
                d.ellipse((x0 + c * s, y0 + r * s, x0 + c * s + 30, y0 + r * s + 30), fill=col)
            yb = y0 + rows * s + 30
            text(d, (80, yb + 40), "2023", M(36, 900), GREY, "lm"); text(d, (220, yb + 40), "45", A(80), GREY, "lm")
            if lt > T2:
                text(d, (W - 340, yb + 40), "2026", M(36, 900), RED, "lm")
                text(d, (W - 200, yb + 40), str(n), A(80), RED, "lm")
            text(d, (W // 2, yb + 140), "330 dots = 2026's 330 games (2023 had 240)", M(26, 700), GREY, "mm")
        P = at("sell", "64") - 0.3
        if lt > P:
            pill(d, W // 2, 1420, "64% OF ALL GAMES SOLD OUT", 42, fg=WHITE, bgc=NAVY, anchor="m")

    elif sid == "total":
        title(d, 200, [[("TOTAL ", "ink"), ("FANS", ("box", GOLD, NAVY))]], 130, dy)
        split(d, lt, 470, "REGULAR-SEASON ATTENDANCE", 1.59, 3.79, at("total", "1.59") - 0.3, at("total", "3.79") - 0.3, dec=2, suffix="M")
        T = at("total", "15", 2) - 0.3
        if lt > T:
            for i in range(15):
                x = 95 + i * 60; t0 = T + i * 0.04
                if lt < t0: continue
                col = NAVY if i < 12 else RED
                d.rounded_rectangle((x, 1050, x + 46, 1160), 10, fill=col)
            text(d, (80, 1230), "12 TEAMS", M(36, 900), NAVY, "lm")
            text(d, (W - 80, 1230), "+3 NEW = 15", M(36, 900), RED, "rm")
            text(d, (W // 2, 1310), "Valkyries 2025 · Tempo & Fire 2026", M(28, 700), GREY, "mm")

    elif sid == "clark":
        m = cut("clark_b", 950)
        nice_sticker(img, m, W - m.width + 220 + slide(lt, 0.05, 500), H - m.height - 200, RED); d = ImageDraw.Draw(img)
        title(d, 200, [[("THE ", "ink"), ("CLARK", ("box", RED))], [("EFFECT", "ink")]], 120, dy)
        R = at("clark", "15,116") - 0.3
        if lt > R:
            x0 = 60 - slide(lt, R, 600)
            card(d, (x0, 560, x0 + 560, 870), fill=NAVY, outline=NAVY)
            text(d, (x0 + 34, 610), "FEVER ROAD CROWDS", M(28, 900), GOLD, "lm")
            text(d, (x0 + 34, 720), "15,116", A(110), WHITE, "lm")
            text(d, (x0 + 34, 830), "per game · No. 1 in WNBA", M(26, 800), WHITE, "lm")
        V = at("clark", "3.31") - 0.3
        if lt > V:
            x0 = 60 - slide(lt, V, 600)
            card(d, (x0, 920, x0 + 560, 1250), fill=WHITE, outline=RED)
            text(d, (x0 + 34, 970), "SKY vs FEVER · AUG 23", M(28, 900), GREY, "lm")
            text(d, (x0 + 34, 1080), "3.31M", A(110), RED, "lm")
            text(d, (x0 + 34, 1190), "3rd most-watched WNBA game ever", M(24, 800), INK, "lm")

    elif sid == "take":
        y = 200 + dy
        card(d, (60, y, W - 60, y + 600), fill=VIO, outline=VIO)
        text(d, (110, y + 85), "THE TAKE:", A(100), GOLD, "lm")
        for i, ln in enumerate(["NOT A ONE-PLAYER", "BUBBLE ANYMORE."]):
            text(d, (110, y + 230 + i * 110), ln, A(88), WHITE, "lm")
        text(d, (110, y + 500), "Exhibit A: the Golden State Valkyries", M(32, 800), LILAC, "lm")
        rows = [("2023: DIDN'T EXIST", at("take", "exist") - 0.3, GREY, WHITE),
                ("2026: 18,064 PER GAME · NO. 1", at("take", "attendance") - 0.3, NAVY, WHITE),
                ("2026: WNBA CHAMPIONS", at("take", "title") - 0.3, GOLD, NAVY)]
        for i, (s, t0, bgc, fg) in enumerate(rows):
            if lt < t0: continue
            pill(d, 70 - slide(lt, t0, 300), 900 + i * 140, s, 44, fg=fg, bgc=bgc)

    elif sid == "outro":
        title(d, 200, [[("2030", ("box", NAVY, GOLD)), (" AVERAGE", "ink")], [("CROWD = ?", "ink")]], 120, dy)
        if lt > 0.4:
            card(d, (60, 560, W - 60, 900), fill=WHITE, outline=PALE)
            pts = [(2023, 6615), (2026, 11474)]
            for i, (yr, val) in enumerate(pts):
                x = 200 + i * 340; h = int(260 * val / 15000)
                d.rounded_rectangle((x, 860 - h, x + 140, 860), 12, fill=GREY if i == 0 else NAVY)
                text(d, (x + 70, 860 - h - 30), fmt(val), M(30, 900), INK, "mm")
                text(d, (x + 70, 880), str(yr), M(24, 800), GREY, "mm")
            x = 880; d.rounded_rectangle((x - 70, 600, x + 70, 860), 12, outline=RED, width=6)
            text(d, (x, 730), "?", A(120), RED, "mm"); text(d, (x, 880), "2030", M(24, 800), RED, "mm")
        if lt > at("outro", "Drop") - 0.2:
            pill(d, W // 2, 1000, "DROP YOUR NUMBER", 52, fg=WHITE, bgc=RED, anchor="m")
            text(d, (W // 2, 1160), "Comment below · Follow @sportssauce", M(32, 800), GREY, "mm")

    draw_credits(ImageDraw.Draw(img), sid)
