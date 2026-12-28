"""Jets 34, Patriots 0 (Sun Dec 27 2026, MetLife) — news reaction, typography only (no player photos).
Look: pale mint-grey 'sideline chalk' bg with faint drifting vertical yard ticks, Jets green lead + Patriots navy/red,
Poppins ExtraBold heads with skewed highlight tags, Anton numbers, 450-vs-97 yardage bars, play-count dot grid,
QB line comparison, 1993 history card, green THE TAKE card with red tab."""
import os, json as _json
import ss2
import ep_fake3 as fk
from PIL import ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
BG = (236, 242, 238); INK = (14, 30, 26); JETS = (18, 87, 64); NAVY = (0, 34, 68); RED = (198, 12, 48)
SILVER = (176, 183, 188); WHITE = (255, 255, 255); GREY = (96, 106, 104); MINT = (196, 230, 214)
ss2.set_theme(style="light", bg1=BG, bg2=BG, dots=(224, 233, 228), card=WHITE, acc=JETS,
              neg=RED, white=WHITE, grey=GREY, ink=INK, logo=JETS, bar=JETS, handle=NAVY,
              src=(112, 122, 118), credit_size=17, font_head=f"{HERE}/fonts/Poppins-ExtraBold.ttf",
              font_body=f"{HERE}/fonts/Montserrat.ttf", jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.22)
from ss2 import *

NAME = "nyjne"
DATE = ""
JERSEY = ""
SPEED = 1.26
SOURCE = "Sources: ESPN · NewYorkJets.com · NESN · Boston Globe · Boston.com · The Boston Report"
stamp = fk.stamp
GAP = {"hook": 0.3, "yards": 0.25, "plays": 0.25, "klub": 0.3, "devito": 0.3, "hist": 0.3, "take": 0.35}
_af = {}
def N(size):
    if size not in _af: _af[size] = ImageFont.truetype(f"{HERE}/fonts/Anton.ttf", size)
    return _af[size]

SCENES = [
    ("hook",
     "Thirty-four to nothing. The Jets didn't just beat the Patriots on Sunday. They erased them.",
     "34 to 0. The Jets didn't just beat the Patriots on Sunday. They erased them."),
    ("yards",
     "New York outgained New England four hundred fifty yards to ninety-seven. A three hundred fifty-three yard gap.",
     "New York outgained New England 450 yards to 97. A 353-yard gap."),
    ("plays",
     "The Jets ran seventy-six plays and piled up thirty-two first downs. The Patriots ran just thirty-four.",
     "The Jets ran 76 plays and piled up 32 first downs. The Patriots ran just 34."),
    ("klub",
     "With a backup, too. Geno Smith hurt his knee in the first quarter, so rookie Cade Klubnik took over: eighteen of twenty-seven, two hundred sixty yards, two touchdowns.",
     "With a backup, too. Geno Smith hurt his knee in the 1st quarter, so rookie Cade Klubnik took over: 18 of 27, 260 yards, 2 TDs."),
    ("devito",
     "Patriots quarterback Tommy DeVito? Nine of thirteen for forty-nine yards, before he was pulled in the fourth quarter.",
     "Patriots QB Tommy DeVito? 9 of 13 for 49 yards, before he was pulled in the 4th quarter."),
    ("hist",
     "It's the Jets' most lopsided win over New England since nineteen ninety-three. The Patriots fall to eight and seven. The Jets are six and nine.",
     "It's the Jets' most lopsided win over New England since 1993. The Patriots fall to 8-7. The Jets are 6-9."),
    ("take",
     "The take: last week's comeback over the Chiefs hid the truth. Without Drake Maye, this offense can't carry a playoff run. Ninety-seven yards is the proof.",
     "The take: last week's comeback over the Chiefs hid the truth. Without Drake Maye, this offense can't carry a playoff run. 97 yards is the proof."),
    ("outro",
     "Can the Patriots win a playoff game without Drake Maye? Comment, and follow Sports Sauce.",
     "Can the Patriots win a playoff game without Drake Maye? Comment, and follow Sports Sauce."),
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


CUES = [("hook", "boom", 0.1), ("hook", "boom", at("hook", "erased")),
        ("yards", "whoosh", 0.0), ("yards", "riser", at("yards", "450") - 0.3), ("yards", "boom", at("yards", "97")),
        ("yards", "tick", at("yards", "353")),
        ("plays", "whoosh", 0.0), ("plays", "tick", at("plays", "76")), ("plays", "boom", at("plays", "32")),
        ("plays", "tick", at("plays", "34.")),
        ("klub", "whoosh", 0.0), ("klub", "boom", at("klub", "knee")), ("klub", "riser", at("klub", "rookie")),
        ("klub", "boom", at("klub", "260")),
        ("devito", "whoosh", 0.0), ("devito", "boom", at("devito", "49")), ("devito", "tick", at("devito", "pulled")),
        ("hist", "whoosh", 0.0), ("hist", "boom", at("hist", "1993")), ("hist", "tick", at("hist", "8-7")),
        ("hist", "tick", at("hist", "6-9")),
        ("take", "boom", 0.15), ("take", "tick", at("take", "Maye")), ("take", "boom", at("take", "97")),
        ("outro", "tick", at("outro", "Maye"))]

PHOTO_CREDITS = {}
SCENE_PHOTOS = {s: [] for s, _, _ in SCENES}


def credit_line(sid): return ""


def ticks(d, lt):
    """Faint vertical yard ticks drifting upward like a sideline."""
    off = int(lt * 40) % 120
    for c in range(0, 9):
        x = 60 + c * 120
        for r in range(-1, 18):
            y = r * 120 - off + 40
            long_ = (r + c) % 5 == 0
            col = (214, 228, 220) if not long_ else (226, 214, 218)
            d.line((x, y, x, y + (54 if long_ else 26)), fill=col, width=6)


def title(d, y, lines, size, a=1.0, dy=0, x0=80):
    f = A(size)
    for line in lines:
        x = x0
        for s, kind in line:
            w = tw(d, s, f)
            if isinstance(kind, tuple) and kind[0] == "box":
                sk = int(size * 0.18); yy0 = y + dy + int(size * 0.18); yy1 = y + dy + int(size * 1.22)
                d.polygon([(x - 16 + sk, yy0), (x + w + 16 + sk, yy0), (x + w + 16, yy1), (x - 16, yy1)], fill=kind[1])
                text(d, (x + sk // 2, y + dy), s, f, WHITE); x += w + 36
            else:
                text(d, (x, y + dy), s, f, INK if kind == "ink" else kind); x += w + 20
        y += int(size * 1.25)
    return y


def card(d, box, r=18, fill=WHITE, outline=None, width=0, edge=None):
    d.rounded_rectangle((box[0] + 8, box[1] + 12, box[2] + 8, box[3] + 12), r, fill=(205, 218, 211))
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)
    if edge: d.rectangle((box[0] + 20, box[1], box[2] - 20, box[1] + 12), fill=edge)


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def draw(v, img, d, sid, lt, dur, a, dy):
    ticks(d, lt)

    if sid == "hook":
        title(d, 170, [[("NOT A WIN.", "ink")], [("AN ERASURE.", ("box", JETS))]], 104, a, dy)
        y = 560 + slide(lt, 0.1, 500)
        card(d, (60, y, W - 60, y + 520), fill=WHITE)
        d.rectangle((60, y, W // 2, y + 22), fill=JETS); d.rectangle((W // 2, y, W - 60, y + 22), fill=NAVY)
        text(d, (300, y + 100), "JETS", N(76), JETS, "mm"); text(d, (W - 300, y + 100), "PATRIOTS", N(76), NAVY, "mm")
        punch(d, (300, y + 320), "34", 300, lt, 0.2, JETS)
        punch(d, (W - 300, y + 320), "0", 300, lt, 0.45, RED)
        text(d, (W // 2, y + 470), "SUNDAY · METLIFE STADIUM", M(28, 900), GREY, "mm")
        E = at("hook", "erased") - 0.3
        if lt > E:
            stamp(img, "SHUTOUT", W // 2, 1250, lt, E, RED, 100, -6, fill=WHITE); d = ImageDraw.Draw(img)

    elif sid == "yards":
        title(d, 170, [[("TOTAL YARDS", "ink")], [("NOT CLOSE", ("box", RED))]], 104, a, dy)
        S = at("yards", "450") - 0.3
        maxw = W - 220
        for i, (lab, val, col, st) in enumerate((("JETS", 450, JETS, S), ("PATRIOTS", 97, NAVY, at("yards", "97") - 0.3))):
            y = 560 + i * 300
            text(d, (80, y), lab, M(34, 900), col, "lm")
            d.rounded_rectangle((80, y + 40, 80 + maxw, y + 170), 20, fill=(222, 232, 227))
            if lt > st:
                k = ease((lt - st) / 0.8)
                ww = int(maxw * val / 450 * k)
                if ww > 30: d.rounded_rectangle((80, y + 40, 80 + ww, y + 170), 20, fill=col)
                num = str(int(round(val * k)))
                if val == 97:
                    text(d, (80 + ww + 30, y + 105), num, N(110), NAVY, "lm")
                else:
                    text(d, (80 + ww - 30, y + 105), num, N(110), WHITE, "rm")
        G = at("yards", "353") - 0.3
        if lt > G:
            x = 60 + slide(lt, G, 700)
            card(d, (x, 1160, x + W - 120, 1400), fill=INK)
            text(d, (x + 50, 1220), "THE GAP", M(30, 900), MINT, "lm")
            punch(d, (x + 50, 1320), "353 YARDS", 110, lt, G, WHITE, "lm")

    elif sid == "plays":
        title(d, 170, [[("ONE TEAM", "ink")], [("HAD THE BALL", ("box", JETS))]], 104, a, dy)
        P = at("plays", "76") - 0.3
        # dot grid: 76 green vs 34 navy, 10 per row
        for team, n, col, st, x0 in (("JETS PLAYS", 76, JETS, P, 70), ("PATS PLAYS", 34, NAVY, at("plays", "Patriots") - 0.2, 560)):
            text(d, (x0 + 5, 540), team, M(30, 900), col, "lm")
            if lt > st:
                shown = min(n, int((lt - st) / 0.02) + 1)
                for i in range(shown):
                    r, c = divmod(i, 10); cx = x0 + 22 + c * 44; cy = 600 + r * 44
                    d.ellipse((cx - 16, cy - 16, cx + 16, cy + 16), fill=col)
                text(d, (x0 + 215, 1000), str(shown), N(120), col, "mm")
        F = at("plays", "32") - 0.3
        if lt > F:
            x = 60 - slide(lt, F, 600)
            card(d, (x, 1110, x + W - 120, 1390), fill=WHITE, edge=JETS)
            text(d, (x + 50, 1180), "JETS FIRST DOWNS", M(30, 900), GREY, "lm")
            punch(d, (x + 50, 1300), "32", 150, lt, F, JETS, "lm")

    elif sid == "klub":
        title(d, 170, [[("WITH A", "ink"), ("BACKUP", ("box", JETS))]], 104, a, dy)
        K = at("klub", "knee") - 0.3
        if lt > K:
            x = 60 - slide(lt, K, 600)
            card(d, (x, 400, x + W - 120, 600), fill=WHITE, edge=RED)
            text(d, (x + 50, 455), "1ST QUARTER", M(28, 900), GREY, "lm")
            text(d, (x + 50, 535), "GENO SMITH · KNEE · OUT", N(70), INK, "lm")
        R = at("klub", "rookie") - 0.3
        if lt > R:
            y = 680 + slide(lt, R, 500)
            card(d, (60, y, W - 60, y + 700), fill=JETS)
            text(d, (110, y + 70), "ROOKIE QB", M(30, 900), MINT, "lm")
            text(d, (110, y + 165), "CADE KLUBNIK", N(110), WHITE, "lm")
            for i, (lab, val, w0) in enumerate((("COMP/ATT", "18/27", "18"), ("YARDS", "260", "260"), ("TD", "2", "yards,"))):
                cx = 230 + i * 320
                st = at("klub", w0) - 0.3
                d.rounded_rectangle((cx - 140, y + 300, cx + 140, y + 620), 16, fill=(12, 66, 48))
                text(d, (cx, y + 360), lab, M(26, 900), MINT, "mm")
                if lt > st: punch(d, (cx, y + 490), val, 96 if "/" in val else 120, lt, st, WHITE)

    elif sid == "devito":
        title(d, 170, [[("MEANWHILE,", "ink")], [("NEW ENGLAND", ("box", NAVY))]], 104, a, dy)
        y = 600 + slide(lt, 0.1, 500)
        card(d, (60, y, W - 60, y + 560), fill=WHITE, edge=NAVY)
        text(d, (110, y + 80), "PATRIOTS QB", M(30, 900), GREY, "lm")
        text(d, (110, y + 170), "TOMMY DEVITO", N(100), NAVY, "lm")
        S = at("devito", "9") - 0.3
        if lt > S:
            text(d, (110, y + 300), "9 OF 13", N(90), INK, "lm")
        Y = at("devito", "49") - 0.3
        if lt > Y:
            punch(d, (W - 110, y + 300), "49 YDS", 130, lt, Y, RED, "rm")
        Pp = at("devito", "pulled") - 0.3
        if lt > Pp:
            d.rounded_rectangle((110, y + 400, W - 110, y + 500), 50, fill=RED)
            text(d, (W // 2, y + 450), "PULLED IN THE 4TH QUARTER", M(36, 900), WHITE, "mm")

    elif sid == "hist":
        title(d, 170, [[("BIGGEST SINCE", "ink")], [("1993", ("box", JETS))]], 104, a, dy)
        S = at("hist", "1993") - 0.3
        if lt > S:
            y = 560 + slide(lt, S, 500)
            card(d, (60, y, W - 60, y + 300), fill=INK)
            text(d, (110, y + 80), "JETS' MOST LOPSIDED WIN OVER NE", M(30, 900), MINT, "lm")
            text(d, (110, y + 200), "SINCE 1993", N(120), WHITE, "lm")
        P = at("hist", "8-7") - 0.3
        if lt > P:
            x = 60 - slide(lt, P, 600)
            card(d, (x, 940, x + 460, 1300), fill=WHITE, edge=NAVY)
            text(d, (x + 230, 1010), "PATRIOTS", M(32, 900), NAVY, "mm")
            punch(d, (x + 230, 1160), "8-7", 150, lt, P, RED)
        J = at("hist", "6-9") - 0.3
        if lt > J:
            x = 560 + slide(lt, J, 600)
            card(d, (x, 940, x + 460, 1300), fill=WHITE, edge=JETS)
            text(d, (x + 230, 1010), "JETS", M(32, 900), JETS, "mm")
            punch(d, (x + 230, 1160), "6-9", 150, lt, J, JETS)

    elif sid == "take":
        y = 170 + dy
        card(d, (60, y, W - 60, y + 860), fill=JETS)
        d.rounded_rectangle((60, y, 400, y + 120), 18, fill=RED)
        text(d, (230, y + 60), "THE TAKE", N(70), WHITE, "mm")
        f = N(76)
        lines = [("BEATING KC HID", MINT, at("take", "comeback")),
                 ("THE TRUTH.", WHITE, at("take", "truth")),
                 ("NO DRAKE MAYE =", WHITE, at("take", "Maye")),
                 ("NO PLAYOFF RUN.", WHITE, at("take", "playoff")),
                 ("97 YARDS. PROOF.", (255, 215, 220), at("take", "97"))]
        for i, (ln, col, st) in enumerate(lines):
            if lt > st - 0.25:
                text(d, (110, y + 230 + i * 120), ln, f, col, "lm")
        Q = at("take", "97") - 0.3
        if lt > Q:
            for i, (lab, val) in enumerate((("NE YARDS", "97"), ("NE PLAYS", "34"), ("FINAL", "0-34"))):
                cx = 220 + i * 320
                card(d, (cx - 140, 1100, cx + 140, 1340), fill=WHITE, edge=NAVY)
                text(d, (cx, 1160), lab, M(24, 900), GREY, "mm")
                punch(d, (cx, 1260), val, 90, lt, Q + i * 0.12, NAVY)

    elif sid == "outro":
        title(d, 170, [[("A PLAYOFF WIN", "ink")], [("WITHOUT MAYE?", ("box", NAVY))]], 100, a, dy)
        if lt > 0.4:
            pill(d, 250, 720, "YES", 70, fg=WHITE, bgc=JETS, anchor="m")
            pill(d, W - 250, 720, "NO WAY", 70, fg=WHITE, bgc=RED, anchor="m")
        if lt > 0.8:
            card(d, (140, 880, W - 140, 1180), fill=WHITE, edge=NAVY)
            text(d, (W // 2, 950), "PATRIOTS 2026", M(30, 900), GREY, "mm")
            text(d, (W // 2, 1070), "8-7 · 97 YDS SUNDAY", N(90), NAVY, "mm")
        if lt > at("outro", "Comment") - 0.2:
            text(d, (W // 2, 1300), "Comment below · Follow @sportssauce", M(32, 800), GREY, "mm")
