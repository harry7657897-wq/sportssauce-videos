"""Jayson Tatum debate — 'Is he all the way back?' (Achilles May 2025 -> return Mar 2026 -> NBA Cup MVP Dec 2026).
Debate format: light ivory bg + deep Celtics green + gold + coral 'injury' accent, Anton, recovery-monitor
heartbeat line, 10-month calendar strip, triple stat boxes, 21-shot dot grid, THE TAKE card."""
import os, math, json as _json
import ss2
import ep_fake3 as fk
HERE = os.path.dirname(os.path.abspath(__file__))
BG = (247, 244, 236); INK = (16, 28, 22); GREEN = (0, 110, 52); GOLD = (186, 150, 82); WHITE = (255, 255, 255)
GREY = (108, 112, 106); CORAL = (226, 84, 70); MINT = (214, 236, 220); CREAM = (255, 250, 238)
ss2.set_theme(style="light", bg1=BG, bg2=BG, dots=(226, 224, 212), card=WHITE, acc=GREEN,
              neg=CORAL, white=WHITE, grey=GREY, ink=INK, logo=INK, bar=GREEN, handle=GREEN,
              src=(124, 124, 116), credit_size=17, font_head=f"{HERE}/fonts/Anton.ttf", font_body=f"{HERE}/fonts/Montserrat.ttf",
              jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.22)
from ss2 import *
from cutouts import load_cut, nice_sticker as _ns
def nice_sticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return _ns(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); _ns(c, layer, x, y, shadow); img.paste(c, (0, 0), c)

NAME = "tatumback"
DATE = ""
JERSEY = ""
SPEED = 1.33
SOURCE = "Sources: NBA.com · NBC News · Boston Globe · CBS · theScore · AP"
fk.FOCUS.update({"tatum_b": (0.5, 0.25), "tatum_parade": (0.5, 0.3), "tatum_a": (0.5, 0.25)})
polaroid, stamp, count = fk.polaroid, fk.stamp, fk.count
GAP = {"hook": 0.3, "injury": 0.3, "before": 0.3, "return": 0.3, "final": 0.3, "take": 0.35}

SCENES = [
    ("hook",
     "Jayson Tatum tore his Achilles in May twenty twenty-five. Last week, he was N B A Cup M V P. So is he all the way back?",
     "Jayson Tatum tore his Achilles in May 2025. Last week, he was NBA Cup MVP. So is he all the way back?"),
    ("injury",
     "Game four against the Knicks. Right Achilles, ruptured. Surgery the very next day.",
     "Game 4 against the Knicks. Right Achilles, ruptured. Surgery the very next day."),
    ("before",
     "Remember what Boston lost: a twenty twenty-four champion with four straight All-N B A First Team selections.",
     "Remember what Boston lost: a 2024 champion with four straight All-NBA First Team selections."),
    ("return",
     "About ten months later, March sixth, he was back. Fifteen points, twelve rebounds, seven assists in twenty-seven minutes. And Boston won.",
     "About 10 months later, March 6, he was back. 15 points, 12 rebounds, 7 assists in 27 minutes. And Boston won."),
    ("final",
     "Then the Cup final against Wemby's Spurs. He shot five for twenty-one. Still: fourteen points, eighteen rebounds, seven assists. Boston won ninety-four to eighty-four, its first Cup, and Tatum took M V P.",
     "Then the Cup final against Wemby's Spurs. He shot 5-for-21. Still: 14 points, 18 rebounds, 7 assists. Boston won 94-84, its first Cup, and Tatum took MVP."),
    ("take",
     "The take: he's back, and he's better. When you shoot five for twenty-one and you're still the best player on the floor, you're not just a scorer anymore.",
     "The take: he's back, and he's better. When you shoot 5-for-21 and you're still the best player on the floor, you're not just a scorer anymore."),
    ("outro",
     "All the way back, or not yet? Comment below, and follow Sports Sauce.",
     "All the way back, or not yet? Comment below, and follow Sports Sauce."),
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


CUES = [("hook", "whoosh", 0.0), ("hook", "boom", at("hook", "MVP.")), ("hook", "tick", at("hook", "back?")),
        ("injury", "boom", at("injury", "ruptured")), ("injury", "tick", at("injury", "Surgery")),
        ("before", "whoosh", 0.0), ("before", "boom", at("before", "2024")), ("before", "tick", at("before", "four")),
        ("return", "riser", 0.0), ("return", "boom", at("return", "back.")), ("return", "tick", at("return", "15")),
        ("return", "tick", at("return", "12")), ("return", "tick", at("return", "7")), ("return", "crowd", at("return", "won") - 0.2),
        ("final", "whoosh", 0.0), ("final", "tick", at("final", "5-for-21")), ("final", "boom", at("final", "14")),
        ("final", "boom", at("final", "94-84")), ("final", "crowd", at("final", "MVP") - 0.3),
        ("take", "boom", 0.15), ("take", "tick", at("take", "better")), ("take", "tick", at("take", "scorer")),
        ("outro", "tick", at("outro", "All"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["tatum_a"], "injury": [], "before": ["tatum_parade"], "return": ["tatum_b"],
                "final": [], "take": ["tatum_a"], "outro": ["tatum_b"]}


def credit_line(sid): return ""


def draw_credits(d, sid):
    names = []
    for s in SCENE_PHOTOS.get(sid, []):
        c = PHOTO_CREDITS.get(s)
        if c and c not in names: names.append(c)
    if not names: return
    text(d, (W // 2, H - 100), "Photo: " + " · ".join(names) + ", via Wikimedia Commons (file photo)", M(17, 600), ss2.TH["src"], "mm")


def cut(height):
    return load_cut(f"{HERE}/photos_{NAME}/_tatum_a_cut2.png", height)


def title(d, y, lines, size, a=1.0, dy=0, x0=80):
    f = A(size)
    for line in lines:
        x = x0
        for s, kind in line:
            w = tw(d, s, f)
            if isinstance(kind, tuple) and kind[0] == "box":
                d.rectangle((x - 8, y + dy + int(size * 0.1), x + w + 16, y + dy + int(size * 1.22)), fill=kind[1])
                text(d, (x + 4, y + dy), s, f, WHITE); x += w + 30
            else:
                text(d, (x, y + dy), s, f, INK if kind == "ink" else kind); x += w
        y += int(size * 1.2)
    return y


def card(d, box, r=22, fill=WHITE, outline=INK, width=5):
    d.rounded_rectangle((box[0] + 12, box[1] + 12, box[2] + 12, box[3] + 12), r, fill=(222, 220, 206))
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def monitor(d, y, lt, col, flat_from=None, x0=60, x1=None, amp=70):
    """Heartbeat line that draws left->right; flat after flat_from (fraction of width)."""
    x1 = x1 or W - 60
    reveal = min(1.0, lt / 1.2)
    xe = x0 + int((x1 - x0) * reveal)
    pts = []
    for x in range(x0, xe, 6):
        f = (x - x0) / (x1 - x0)
        ph = (x - x0) % 220
        yy = y
        if flat_from is None or f < flat_from:
            if 90 < ph < 110: yy = y - amp
            elif 110 <= ph < 125: yy = y + amp * 0.6
            elif 125 <= ph < 135: yy = y - amp * 0.25
        pts.append((x, yy))
    if len(pts) > 1: d.line(pts, fill=col, width=7, joint="curve")
    if pts: d.ellipse((pts[-1][0] - 12, pts[-1][1] - 12, pts[-1][0] + 12, pts[-1][1] + 12), fill=col)


def statbox(d, x, y, w, val, lab, col, lt, st):
    if lt < st: return
    card(d, (x, y, x + w, y + 230), fill=WHITE, outline=col, width=6)
    punch(d, (x + w // 2, y + 95), str(val), 120, lt, st, col)
    text(d, (x + w // 2, y + 190), lab, M(28, 900), GREY, "mm")


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        m = cut(1080)
        nice_sticker(img, m, W - m.width - 30 + slide(lt, 0.05, 500), 1600 - m.height, GREEN); d = ImageDraw.Draw(img)
        x0 = 60 - slide(lt, 0.0, 600)
        card(d, (x0, 230, x0 + 470, 470), fill=WHITE, outline=CORAL)
        text(d, (x0 + 30, 285), "MAY 2025", M(30, 900), CORAL, "lm")
        text(d, (x0 + 30, 380), "TORN ACHILLES", A(70), INK, "lm")
        S = at("hook", "Last") - 0.25
        if lt > S:
            x0 = 60 - slide(lt, S, 600)
            card(d, (x0, 540, x0 + 470, 780), fill=GREEN, outline=GREEN)
            text(d, (x0 + 30, 595), "LAST WEEK", M(30, 900), CREAM, "lm")
            text(d, (x0 + 30, 690), "NBA CUP MVP", A(74), WHITE, "lm")
        Q = at("hook", "So") - 0.2
        if lt > Q:
            stamp(img, "ALL THE WAY BACK?", 300, 960, lt, Q, INK, 60, -4, fill=CREAM)
        if lt > 0.4:
            pill(d, 70, 1300, "Jayson Tatum · Celtics", 36, fg=WHITE, bgc=INK)

    elif sid == "injury":
        title(d, 210, [[("MAY ", "ink"), ("2025", ("box", CORAL))]], 130, a, dy)
        text(d, (80, 420), "East semis · Game 4 · vs Knicks", M(34, 800), GREY, "lm")
        R = at("injury", "ruptured") - 0.2
        monitor(d, 700, lt, CORAL, flat_from=0.62 if lt > R else None)
        if lt > R:
            stamp(img, "RIGHT ACHILLES: RUPTURED", W // 2, 930, lt, R, CORAL, 62, -3, fill=WHITE)
        S = at("injury", "Surgery") - 0.2
        if lt > S:
            x0 = 80 + slide(lt, S, 500)
            card(d, (x0, 1080, W - 80, 1300), fill=INK, outline=INK)
            text(d, (x0 + 40, 1140), "NEXT DAY", M(30, 900), GOLD, "lm")
            text(d, (x0 + 40, 1230), "SURGERY", A(90), WHITE, "lm")

    elif sid == "before":
        title(d, 210, [[("WHAT BOSTON ", "ink")], [("LOST", ("box", GREEN))]], 110, a, dy)
        polaroid(img, v, "tatum_parade", 300, 880, 420, 520, -5, prog, back((lt - 0.05) / 0.35)); d = ImageDraw.Draw(img)
        T = at("before", "2024") - 0.3
        if lt > T:
            x0 = 570 + slide(lt, T, 500)
            card(d, (x0, 560, x0 + 450, 800), fill=GOLD, outline=GOLD)
            text(d, (x0 + 30, 610), "2024", M(30, 900), WHITE, "lm")
            text(d, (x0 + 30, 710), "CHAMPION", A(84), WHITE, "lm")
        F = at("before", "four") - 0.3
        if lt > F:
            x0 = 570 + slide(lt, F, 500)
            card(d, (x0, 860, x0 + 450, 1180), fill=WHITE, outline=GREEN, width=6)
            text(d, (x0 + 30, 910), "ALL-NBA 1ST TEAM", M(27, 900), GREY, "lm")
            for i, yr in enumerate(["2022", "2023", "2024", "2025"]):
                t0 = F + 0.15 + i * 0.18
                if lt < t0: continue
                bx = x0 + 30 + i * 102
                d.rounded_rectangle((bx, 960, bx + 90, 1050), 14, fill=GREEN)
                d.line((bx + 22, 1005, bx + 40, 1025, bx + 70, 982), fill=WHITE, width=9, joint="curve")
                text(d, (bx + 45, 1090), yr, M(24, 800), INK, "mm")
            text(d, (x0 + 30, 1145), "4 STRAIGHT", M(30, 900), GREEN, "lm")
        text(d, (300, 1215), "2024 title parade", M(24, 700), GREY, "mm")

    elif sid == "return":
        title(d, 210, [[("MARCH 6: ", "ink"), ("BACK", ("box", GREEN))]], 112, a, dy)
        # 10-month calendar strip May -> March
        months = ["MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC", "JAN", "FEB", "MAR"]
        for i, mo in enumerate(months):
            t0 = i * 0.09
            if lt < t0: continue
            x = 70 + i * 86; y = 400
            col = CORAL if i == 0 else (GREEN if i == len(months) - 1 else (220, 218, 206))
            d.rounded_rectangle((x, y, x + 76, y + 76), 12, fill=col)
            text(d, (x + 38, y + 38), mo, M(20, 900), WHITE if i in (0, len(months) - 1) else GREY, "mm")
        if lt > 1.0:
            text(d, (W // 2, 520), "≈ 10 MONTHS", M(34, 900), INK, "mm")
        polaroid(img, v, "tatum_b", 790, 870, 360, 420, 5, prog, back((lt - 0.2) / 0.35)); d = ImageDraw.Draw(img)
        statbox(d, 70, 600, 300, 15, "POINTS", GREEN, lt, at("return", "15") - 0.2)
        statbox(d, 70, 860, 300, 12, "REBOUNDS", GREEN, lt, at("return", "12") - 0.2)
        statbox(d, 70, 1120, 300, 7, "ASSISTS", GREEN, lt, at("return", "7", 1) - 0.2)
        if lt > at("return", "27") - 0.2:
            pill(d, 610, 1150, "in 27 minutes", 34, fg=INK, bgc=MINT)
        if lt > at("return", "won") - 0.2:
            pill(d, 610, 1260, "vs Mavs · Boston won", 34, fg=WHITE, bgc=GREEN)

    elif sid == "final":
        title(d, 210, [[("THE CUP ", "ink"), ("FINAL", ("box", GOLD))]], 116, a, dy)
        text(d, (80, 420), "vs Spurs · Hinkle Fieldhouse, Indianapolis", M(30, 800), GREY, "lm")
        S = at("final", "5-for-21") - 0.3
        if lt > S:
            # 21 shot dots, 5 makes
            for i in range(21):
                t0 = S + i * 0.04
                if lt < t0: continue
                r, c = divmod(i, 7)
                x = 110 + c * 128; y = 530 + r * 110
                made = i in (2, 8, 11, 15, 19)
                d.ellipse((x - 40, y - 40, x + 40, y + 40), fill=GREEN if made else WHITE, outline=GREEN if made else (196, 192, 182), width=5)
                if not made: d.line((x - 18, y - 18, x + 18, y + 18), fill=(196, 192, 182), width=5)
            text(d, (W - 80, 870), "FG 5 / 21", A(60), CORAL, "rm")
        T = at("final", "Still:") - 0.2
        if lt > T:
            for i, (val, lab, w0) in enumerate([(14, "PTS", "14"), (18, "REB", "18"), (7, "AST", "7,")]):
                st = at("final", w0) - 0.2
                if lt < st: continue
                x = 70 + i * 320
                card(d, (x, 950, x + 290, 1150), fill=WHITE if i != 1 else GREEN, outline=GREEN, width=6)
                punch(d, (x + 145, 1030), str(val), 110, lt, st, GREEN if i != 1 else WHITE)
                text(d, (x + 145, 1115), lab, M(28, 900), GREY if i != 1 else CREAM, "mm")
        Sc = at("final", "94-84") - 0.3
        if lt > Sc:
            x0 = 70 - slide(lt, Sc, 600)
            card(d, (x0, 1200, x0 + 600, 1380), fill=INK, outline=INK)
            text(d, (x0 + 30, 1250), "BOS 94 · SA 84", A(60), WHITE, "lm")
            text(d, (x0 + 30, 1335), "FIRST NBA CUP", M(28, 900), GOLD, "lm")
        Mv = at("final", "MVP") - 0.3
        if lt > Mv:
            stamp(img, "CUP MVP", 860, 1290, lt, Mv, GOLD, 62, 6, fill=WHITE)

    elif sid == "take":
        m = cut(820)
        nice_sticker(img, m, W - m.width - 40, 1600 - m.height, GOLD); d = ImageDraw.Draw(img)
        y = 210 + dy
        card(d, (60, y, W - 60, y + 520), fill=GREEN, outline=GREEN)
        text(d, (110, y + 80), "THE TAKE:", A(96), GOLD, "lm")
        for i, ln in enumerate(["HE'S BACK.", "AND HE'S BETTER."]):
            text(d, (110, y + 220 + i * 110), ln, A(90), WHITE if i == 0 else CREAM, "lm")
        rows = [("5-for-21 shooting", at("take", "5-for-21") - 0.2, CORAL),
                ("still the best on the floor", at("take", "best") - 0.2, INK),
                ("18 REB · 7 AST · CUP MVP", at("take", "scorer") - 0.3, GOLD)]
        for i, (s, t0, col) in enumerate(rows):
            if lt < t0: continue
            pill(d, 70 - slide(lt, t0, 300), 800 + i * 120, s, 40, fg=WHITE, bgc=col)

    elif sid == "outro":
        title(d, 210, [[("ALL THE WAY ", "ink"), ("BACK?", ("box", GREEN))]], 100, a, dy)
        polaroid(img, v, "tatum_b", W // 2, 820, 480, 560, 4, prog, back((lt - 0.1) / 0.35)); d = ImageDraw.Draw(img)
        if lt > 0.6:
            pill(d, 300, 1210, "ALL THE WAY", 46, fg=WHITE, bgc=GREEN, anchor="m")
            pill(d, 780, 1210, "NOT YET", 46, fg=WHITE, bgc=CORAL, anchor="m")
        if lt > at("outro", "Comment") - 0.2:
            text(d, (W // 2, 1350), "Comment below · Follow @sportssauce", M(32, 800), GREY, "mm")

    draw_credits(ImageDraw.Draw(img), sid)
