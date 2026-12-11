"""Vikings 10, Patriots 9 (TNF Wk 14) — news reaction: the kicker scored all 9 points and NE still lost.
Look: light blush-cream bg with red dots, Patriots navy + red + silver, Vikings purple/gold for the winners,
goal-post kick-arc graphic, 3+3+3 blocks, drive bar with INT stamp, THE TAKE card. Typography only."""
import os, json as _json
import ss2
import ep_fake3 as fk
HERE = os.path.dirname(os.path.abspath(__file__))
BG = (246, 239, 236); INK = (12, 20, 38); NAVY = (0, 34, 68); RED = (198, 12, 48); SILVER = (176, 183, 188)
WHITE = (255, 255, 255); GREY = (100, 104, 118); PURP = (79, 38, 131); GOLD = (255, 198, 47)
TURF = (52, 120, 66)
ss2.set_theme(style="light", bg1=BG, bg2=BG, dots=(236, 214, 212), card=WHITE, acc=RED,
              neg=RED, white=WHITE, grey=GREY, ink=INK, logo=NAVY, bar=RED, handle=NAVY,
              src=(112, 112, 124), credit_size=17, font_head=f"{HERE}/fonts/Anton.ttf",
              font_body=f"{HERE}/fonts/Montserrat.ttf", jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.22)
from ss2 import *

NAME = "borregales"
DATE = ""
JERSEY = ""
SPEED = 1.32
SOURCE = "Sources: NFL.com · ESPN · Yahoo Sports · SI · NESN · MassLive"
stamp, count = fk.stamp, fk.count
GAP = {"hook": 0.3, "score": 0.25, "kicks": 0.25, "record": 0.3, "offense": 0.3, "end": 0.3, "take": 0.35}

SCENES = [
    ("hook",
     "Nine points. Three field goals. One kicker. And the Patriots still lost.",
     "9 points. 3 field goals. 1 kicker. And the Patriots STILL lost."),
    ("score",
     "The Vikings won ten to nine on Thursday night. Minnesota moves to ten and three, New England falls to seven and six.",
     "The Vikings won 10 to 9 on Thursday night. Minnesota moves to 10-3, New England falls to 7-6."),
    ("kicks",
     "Andy Borregales went three for three. From forty-seven. From sixty. From twenty-nine. That's every Patriots point.",
     "Andy Borregales went 3 for 3. From 47. From 60. From 29. That's every Patriots point."),
    ("record",
     "The sixty-yarder is the longest regular-season field goal in Gillette Stadium history, and the third-longest by any Patriots kicker.",
     "The 60-yarder is the longest regular-season field goal in Gillette Stadium history, and the third-longest by any Patriots kicker."),
    ("offense",
     "The rest of the offense? Zero touchdowns and one hundred ninety-three total yards. With Drake Maye out, Tommy DeVito went sixteen of thirty-three, with two picks.",
     "The rest of the offense? 0 touchdowns and 193 total yards. With Drake Maye out, Tommy DeVito went 16 of 33, with 2 picks."),
    ("end",
     "The second pick came in the final minute, and ended New England's last drive.",
     "The second pick came in the final minute, and ended New England's last drive."),
    ("take",
     "The take: their kicker is their best weapon right now, and that's the problem. You can't kick your way into the playoffs without Maye.",
     "The take: their kicker is their best weapon right now, and that's the problem. You can't kick your way into the playoffs without Maye."),
    ("outro",
     "Do the Patriots still make the playoffs? Yes or no? Comment below, and follow Sports Sauce.",
     "Do the Patriots still make the playoffs? Yes or no? Comment below, and follow Sports Sauce."),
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


CUES = [("hook", "boom", 0.1), ("hook", "tick", at("hook", "3")), ("hook", "tick", at("hook", "1")), ("hook", "boom", at("hook", "STILL")),
        ("score", "whoosh", 0.0), ("score", "boom", at("score", "10", 1)), ("score", "tick", at("score", "10-3")), ("score", "tick", at("score", "7-6")),
        ("kicks", "whoosh", at("kicks", "47.")), ("kicks", "whoosh", at("kicks", "60.")), ("kicks", "whoosh", at("kicks", "29.")),
        ("kicks", "boom", at("kicks", "every")),
        ("record", "riser", 0.0), ("record", "boom", at("record", "longest")), ("record", "tick", at("record", "third-longest")),
        ("offense", "whoosh", 0.0), ("offense", "boom", at("offense", "0")), ("offense", "tick", at("offense", "193")),
        ("offense", "tick", at("offense", "16")), ("offense", "boom", at("offense", "2", 1)),
        ("end", "riser", 0.0), ("end", "boom", at("end", "ended")),
        ("take", "boom", 0.15), ("take", "tick", at("take", "problem")), ("take", "boom", at("take", "kick")),
        ("outro", "tick", at("outro", "Yes"))]

SCENE_PHOTOS = {}


def credit_line(sid): return ""


def title(d, y, lines, size, a=1.0, dy=0, x0=80):
    f = A(size)
    for line in lines:
        x = x0
        for s, kind in line:
            w = tw(d, s, f)
            if isinstance(kind, tuple) and kind[0] == "box":
                fg = INK if kind[1] in (GOLD, SILVER) else WHITE
                d.rectangle((x - 8, y + dy + int(size * 0.1), x + w + 16, y + dy + int(size * 1.22)), fill=kind[1])
                text(d, (x + 4, y + dy), s, f, fg); x += w + 30
            else:
                text(d, (x, y + dy), s, f, INK if kind == "ink" else kind); x += w
        y += int(size * 1.2)
    return y


def card(d, box, r=26, fill=WHITE, outline=INK, width=5):
    d.rounded_rectangle((box[0] + 10, box[1] + 12, box[2] + 10, box[3] + 12), r, fill=(226, 212, 208))
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def football(d, cx, cy, r, rot=0):
    import math
    pts = []
    for i in range(40):
        t = i / 40 * 2 * math.pi
        x, y = r * math.cos(t), r * 0.58 * math.sin(t)
        c, s = math.cos(rot), math.sin(rot)
        pts.append((cx + x * c - y * s, cy + x * s + y * c))
    d.polygon(pts, fill=(120, 62, 30), outline=(70, 34, 14))
    c, s = math.cos(rot), math.sin(rot)
    d.line((cx - r * 0.35 * c, cy - r * 0.35 * s, cx + r * 0.35 * c, cy + r * 0.35 * s), fill=WHITE, width=max(2, r // 9))


def goalpost(d, cx, base_y, h=520, w=300, col=GOLD):
    cross = base_y - h * 0.42
    d.line((cx, base_y, cx, cross), fill=col, width=16)
    d.line((cx - w // 2, cross, cx + w // 2, cross), fill=col, width=16)
    d.line((cx - w // 2, cross, cx - w // 2, base_y - h), fill=col, width=12)
    d.line((cx + w // 2, cross, cx + w // 2, base_y - h), fill=col, width=12)
    return cross


def kick_arc(d, x0, y0, x1, y1, peak, k, col):
    """Draw a dashed arc from (x0,y0) to (x1,y1) up to fraction k; return ball pos."""
    pts = []
    n = 40
    for i in range(int(n * k) + 1):
        t = i / n
        x = x0 + (x1 - x0) * t
        y = y0 + (y1 - y0) * t - peak * 4 * t * (1 - t)
        pts.append((x, y))
    for i in range(0, len(pts) - 1, 2):
        d.line((pts[i], pts[i + 1]), fill=col, width=7)
    return pts[-1] if pts else (x0, y0)


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        punch(d, (W // 2, 420 + dy), "9", 430, lt, 0.05, RED)
        text(d, (W // 2, 660 + dy), "POINTS", A(90), NAVY, "mm")
        T3 = at("hook", "3") - 0.2
        for i in range(3):
            st = T3 + i * 0.12
            if lt > st:
                x = 150 + i * 280; y = 780 + slide(lt, st, -300)
                card(d, (x, y, x + 220, y + 220), fill=NAVY, outline=NAVY)
                text(d, (x + 110, y + 95), "3", A(110), WHITE, "mm")
                text(d, (x + 110, y + 180), "FG", M(30, 900), SILVER, "mm")
        if lt > at("hook", "1") - 0.2:
            pill(d, W // 2, 1110, "ALL FROM ONE KICKER", 44, fg=INK, bgc=GOLD, anchor="m")
        S = at("hook", "STILL") - 0.3
        if lt > S:
            title(d, 1190, [[("STILL ", "ink"), ("LOST.", ("box", RED))]], 120, 1, 0, x0=W // 2 - 260)

    elif sid == "score":
        title(d, 220, [[("FINAL ", "ink"), ("at Gillette", ("box", NAVY))]], 100, a, dy)
        y = 470 + slide(lt, 0.1, -200)
        card(d, (60, y, W - 60, y + 400), fill=INK, outline=INK)
        text(d, (W // 2, y + 50), "WEEK 14 · THURSDAY NIGHT · FINAL", M(26, 800), (180, 186, 205), "mm")
        S = at("score", "10", 1) - 0.25
        text(d, (250, y + 130), "VIKINGS", M(42, 900), GOLD, "mm"); text(d, (W - 250, y + 130), "PATRIOTS", M(42, 900), (200, 206, 214), "mm")
        if lt > S:
            punch(d, (250, y + 270), "10", 180, lt, S, WHITE)
            punch(d, (W - 250, y + 270), "9", 180, lt, S + 0.15, (150, 156, 170))
            text(d, (W // 2, y + 270), "–", A(120), (120, 126, 146), "mm")
        R1 = at("score", "10-3") - 0.3
        if lt > R1:
            x = 60 - slide(lt, R1, 500)
            card(d, (x, 960, x + 450, 1180), fill=PURP, outline=PURP)
            text(d, (x + 225, 1005), "MINNESOTA", M(30, 900), GOLD, "mm")
            text(d, (x + 225, 1110), "10-3", A(100), WHITE, "mm")
        R2 = at("score", "7-6") - 0.3
        if lt > R2:
            x = W - 510 + slide(lt, R2, 500)
            card(d, (x, 960, x + 450, 1180), fill=WHITE, outline=RED)
            text(d, (x + 225, 1005), "NEW ENGLAND", M(30, 900), GREY, "mm")
            text(d, (x + 225, 1110), "7-6", A(100), RED, "mm")

    elif sid == "kicks":
        title(d, 220, [[("3 FOR 3", ("box", RED))], [("Andy Borregales", "ink")]], 100, a, dy)
        # field strip + goalpost on the right
        d.rounded_rectangle((60, 1080, W - 60, 1180), 18, fill=TURF)
        for i in range(1, 9):
            x = 60 + i * (W - 120) // 9
            d.line((x, 1080, x, 1180), fill=(220, 240, 225), width=4)
        gx = W - 150; cross = goalpost(d, gx, 1090, 560, 200, GOLD)
        kicks = [("47.", 47, 560), ("60.", 60, 300), ("29.", 29, 760)]
        made = 0
        for i, (w, yd, sx) in enumerate(kicks):
            st = at("kicks", w) - 0.25
            if lt < st: continue
            k = min(1.0, (lt - st) / 0.55)
            col = [NAVY, RED, (90, 96, 116)][i]
            bx, by = kick_arc(d, sx, 1070, gx, cross - 90, 240 + i * 30, k, col)
            if k < 1: football(d, int(bx), int(by), 26, 0.6 + lt * 8)
            else: made += 1
            text(d, (sx, 1240), f"{yd}", A(80), col, "mm")
            d.polygon([(sx - 14, 1180), (sx + 14, 1180), (sx, 1200)], fill=col)
        d = ImageDraw.Draw(img)
        card(d, (60, 560, 420, 760), fill=WHITE, outline=NAVY)
        text(d, (240, 600), "FIELD GOALS", M(28, 800), GREY, "mm")
        text(d, (240, 690), f"{made}/3", A(100), NAVY, "mm")
        E = at("kicks", "every") - 0.25
        if lt > E:
            pill(d, W // 2, 1360, "= ALL 9 PATRIOTS POINTS", 48, fg=WHITE, bgc=RED, anchor="m")

    elif sid == "record":
        title(d, 220, [[("A ", "ink"), ("STADIUM RECORD", ("box", NAVY))]], 100, a, dy)
        y = 480 + slide(lt, 0.1, -200)
        card(d, (60, y, W - 60, y + 520), fill=WHITE, outline=NAVY, width=8)
        L = at("record", "longest") - 0.25
        if lt > L:
            punch(d, (W // 2, y + 170), "60", 240, lt, L, RED)
            text(d, (W // 2, y + 330), "YARDS", A(70), NAVY, "mm")
            text(d, (W // 2, y + 420), "Longest regular-season FG", M(36, 900), INK, "mm")
            text(d, (W // 2, y + 470), "in Gillette Stadium history", M(34, 700), GREY, "mm")
        T = at("record", "third-longest") - 0.3
        if lt > T:
            x = 60 + slide(lt, T, -600)
            card(d, (x, 1070, W - 60, 1250), fill=NAVY, outline=NAVY)
            text(d, (x + 40, 1120), "PATRIOTS HISTORY", M(28, 800), SILVER, "lm")
            text(d, (x + 40, 1195), "3RD-LONGEST FG EVER", A(64), WHITE, "lm")
            stamp(img, "NO. 3", W - 210, 1160, lt, T + 0.3, GOLD, 60, -8, fill=INK)

    elif sid == "offense":
        title(d, 220, [[("The rest of the ", "ink")], [("OFFENSE?", ("box", RED))]], 110, a, dy)
        Z = at("offense", "0") - 0.25
        if lt > Z:
            x = 60 - slide(lt, Z, 500)
            card(d, (x, 520, x + 460, 800), fill=WHITE, outline=RED)
            text(d, (x + 230, 570), "TOUCHDOWNS", M(30, 800), GREY, "mm")
            punch(d, (x + 230, 690), "0", 180, lt, Z + 0.05, RED)
        Y = at("offense", "193") - 0.25
        if lt > Y:
            x = 560 + slide(lt, Y, 500)
            card(d, (x, 520, x + 460, 800), fill=WHITE, outline=NAVY)
            text(d, (x + 230, 570), "TOTAL YARDS", M(30, 800), GREY, "mm")
            text(d, (x + 230, 690), str(count(lt, Y, 0.6, 193)), A(150), NAVY, "mm")
        MY = at("offense", "Maye") - 0.25
        if lt > MY:
            pill(d, W // 2, 880, "Drake Maye: OUT (fibula)", 40, fg=WHITE, bgc=INK, anchor="m")
        D = at("offense", "16") - 0.25
        if lt > D:
            y = 960 + slide(lt, D, -300)
            card(d, (60, y, W - 60, y + 260), fill=NAVY, outline=NAVY)
            text(d, (100, y + 55), "TOMMY DeVITO", M(32, 900), SILVER, "lm")
            text(d, (100, y + 160), "16/33", A(110), WHITE, "lm")
            I = at("offense", "2", 1) - 0.25
            if lt > I:
                text(d, (W - 100, y + 160), "2 INT", A(110), (255, 120, 130), "rm")

    elif sid == "end":
        title(d, 220, [[("THE ", "ink"), ("LAST DRIVE", ("box", NAVY))]], 110, a, dy)
        # horizontal field with drive arrow
        fx0, fx1, fy = 80, W - 80, 540
        d.rounded_rectangle((fx0, fy, fx1, fy + 300), 20, fill=TURF)
        for i in range(1, 10):
            x = fx0 + i * (fx1 - fx0) // 10
            d.line((x, fy, x, fy + 300), fill=(220, 240, 225), width=4)
        d.rectangle((fx1 - 80, fy, fx1, fy + 300), fill=PURP)
        text(d, (fx1 - 40, fy + 150), "MIN", M(30, 900), GOLD, "mm")
        k = min(1.0, max(0.0, (lt - 0.3) / 1.6))
        ax = fx0 + 120 + int((560 - 120) * k)
        d.line((fx0 + 120, fy + 150, ax, fy + 150), fill=WHITE, width=14)
        d.polygon([(ax, fy + 120), (ax + 40, fy + 150), (ax, fy + 180)], fill=WHITE)
        text(d, (fx0 + 120, fy + 220), "NE ball", M(28, 800), WHITE, "mm")
        E = at("end", "ended") - 0.3
        if lt > at("end", "final") - 0.3:
            pill(d, W // 2, 940, "FINAL MINUTE · DOWN 10-9", 44, fg=WHITE, bgc=INK, anchor="m")
        if lt > E:
            stamp(img, "INTERCEPTED", W // 2, 690, lt, E, RED, 100, -7, fill=WHITE)
            d = ImageDraw.Draw(img)
            text(d, (W // 2, 1070), "Game over. Vikings win.", M(44, 900), PURP, "mm")

    elif sid == "take":
        y = 220 + dy
        card(d, (60, y, W - 60, y + 720), fill=NAVY, outline=NAVY)
        text(d, (110, y + 80), "THE TAKE:", A(96), GOLD, "lm")
        f = A(66)
        lines = [("THEIR KICKER IS THEIR", 0.0, WHITE), ("BEST WEAPON.", 0.0, (255, 120, 130)),
                 ("THAT'S THE PROBLEM.", at("take", "problem"), WHITE),
                 ("YOU CAN'T KICK YOUR", at("take", "kick"), SILVER), ("WAY INTO THE PLAYOFFS.", at("take", "kick"), SILVER)]
        for i, (ln, st, c) in enumerate(lines):
            if lt > max(0.3, st - 0.2):
                text(d, (110, y + 200 + i * 98), ln, f, c, "lm")
        B = at("take", "Maye", 1) - 0.3
        if lt > B:
            stamp(img, "NEED MAYE", W // 2, 1110, lt, B, RED, 100, -6, fill=WHITE)

    elif sid == "outro":
        title(d, 220, [[("Playoffs ", "ink"), ("or not?", ("box", RED))]], 120, a, dy)
        y = 520 + slide(lt, 0.1, -200)
        card(d, (110, y, W - 110, y + 420), fill=WHITE, outline=NAVY)
        text(d, (W // 2, y + 70), "PATRIOTS", M(40, 900), GREY, "mm")
        text(d, (W // 2, y + 210), "7-6", A(190), NAVY, "mm")
        text(d, (W // 2, y + 350), "4 games left", M(34, 800), RED, "mm")
        if lt > at("outro", "Yes") - 0.2:
            pill(d, 300, 1080, "YES", 60, fg=WHITE, bgc=NAVY, anchor="m")
            pill(d, W - 300, 1080, "NO", 60, fg=WHITE, bgc=RED, anchor="m")
        if lt > at("outro", "Comment") - 0.2:
            text(d, (W // 2, 1230), "Comment below · Follow @sportssauce", M(32, 800), GREY, "mm")
