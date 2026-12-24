"""The NFL's longest field goal record: 63 stood 43 years, then fell 3 times in 12 years — records format.
Look: dark midnight-blue gradient + goalpost gold + per-kicker team accents (Saints gold, Broncos orange,
Ravens purple, Jaguars teal, Chiefs red), Anton numbers, horizontal 'distance ruler' 50→70 yds that gains a
marker each era, drawn goalpost, 19-17 twin scoreboards. Typography-only (no kicker photos in the bank)."""
import os, json as _json
import ss2
HERE = os.path.dirname(os.path.abspath(__file__))
NAVY1 = (16, 30, 62); NAVY2 = (4, 8, 22)
GOLD = (246, 200, 60); WHITE = (248, 248, 245); GREY = (150, 168, 198); CARD = (26, 46, 88); INK = (8, 12, 24)
SAINTS = (211, 188, 141); BRONCOS = (251, 100, 30); RAVENS = (160, 120, 240); JAGS = (0, 182, 196); CHIEFS = (227, 40, 60)
GREEN = (70, 200, 120)
ss2.set_theme(bg1=NAVY1, bg2=NAVY2, card=CARD, acc=GOLD, neg=CHIEFS, white=WHITE, grey=GREY, ink=INK,
              bar=GOLD, handle=GOLD, src=(130, 150, 180), credit_size=17, jersey_alpha=11,
              music="lofi", music_level=0.13, sfx_level=0.22)
from ss2 import *

NAME = "longfg"
DATE = ""
JERSEY = "68"
SPEED = 1.35
SOURCE = "Sources: Pro-Football-Reference · Pro Football HOF · CBS · ESPN"
GAP = {}

SCENES = [
    ("hook",
     "For forty-three years, no NFL kicker made a field goal past sixty-three yards. Then the record fell three times in twelve years.",
     "For 43 years, no NFL kicker made a field goal past 63 yards. Then the record fell 3 times in 12 years."),
    ("dempsey",
     "Nineteen seventy. Saints kicker Tom Dempsey, born without toes on his right foot, hits a sixty-three yarder to beat the Lions, nineteen to seventeen.",
     "1970. Saints kicker Tom Dempsey, born without toes on his right foot, hits a 63-yarder to beat the Lions, 19-17."),
    ("tied",
     "Elam, Janikowski and Akers all tied it. Nobody beat it.",
     "Elam, Janikowski and Akers all tied it. Nobody beat it."),
    ("prater",
     "Twenty thirteen. Matt Prater, Broncos, sixty-four yards against the Titans. After forty-three years, it moves.",
     "2013. Matt Prater, Broncos, 64 yards against the Titans. After 43 years, it moves."),
    ("tucker",
     "Twenty twenty-one. Justin Tucker, sixty-six yards, off the crossbar, on the final play. Against the Lions. Final score? Nineteen seventeen. Again.",
     "2021. Justin Tucker, 66 yards, off the crossbar, on the final play. Against the Lions. Final score? 19-17. Again."),
    ("little",
     "Twenty twenty-five. Jaguars kicker Cam Little hits sixty-eight against the Raiders. Then a sixty-seven that same season. He owns the top two.",
     "2025. Jaguars kicker Cam Little hits 68 against the Raiders. Then a 67 that same season. He owns the top 2."),
    ("butker",
     "And this August, Harrison Butker made a sixty-nine yarder. In the preseason. It doesn't count.",
     "And this August, Harrison Butker made a 69-yarder. In the preseason. It doesn't count."),
    ("take",
     "The take: a seventy yarder in a real game is coming soon. Three of the five longest field goals ever came in one season. Twenty twenty-five.",
     "The take: a 70-yarder in a real game is coming soon. 3 of the 5 longest field goals ever came in one season. 2025."),
    ("outro",
     "Who makes the first seventy yarder? Tell us in the comments, and follow Sports Sauce.",
     "Who makes the first 70-yarder? Tell us in the comments, and follow Sports Sauce."),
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


CUES = [("hook", "boom", 0.1), ("hook", "boom", at("hook", "63")), ("hook", "riser", max(0.0, at("hook", "fell") - 1.2)),
        ("hook", "boom", at("hook", "times") - 0.3),
        ("dempsey", "boom", at("dempsey", "63-yarder")), ("dempsey", "crowd", at("dempsey", "19-17")),
        ("tied", "tick", at("tied", "Elam")), ("tied", "tick", at("tied", "Janikowski")), ("tied", "tick", at("tied", "Akers")),
        ("tied", "boom", at("tied", "Nobody")),
        ("prater", "whoosh", at("prater", "64") - 0.2), ("prater", "boom", at("prater", "64")), ("prater", "tick", at("prater", "43")),
        ("tucker", "boom", at("tucker", "66")), ("tucker", "tick", at("tucker", "crossbar")), ("tucker", "riser", max(0.0, at("tucker", "19-17") - 1.2)),
        ("tucker", "boom", at("tucker", "19-17")),
        ("little", "whoosh", at("little", "68") - 0.2), ("little", "boom", at("little", "68")), ("little", "boom", at("little", "67")),
        ("little", "crowd", at("little", "top")),
        ("butker", "boom", at("butker", "69")), ("butker", "tick", at("butker", "preseason")), ("butker", "boom", at("butker", "count")),
        ("take", "boom", 0.2), ("take", "tick", at("take", "3", 1)), ("take", "riser", max(0.0, at("take", "2025") - 1.2)), ("take", "boom", at("take", "2025")),
        ("outro", "tick", at("outro", "Tell"))]

SCENE_PHOTOS = {}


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


# ---- distance ruler: 55 → 70 yards ----
RX0, RX1 = 90, W - 90


def rx(yd):
    return int(RX0 + (RX1 - RX0) * (yd - 55) / 15.0)


def ruler(d, y, marks, lt=99, grow_from=None, grow_st=0.0, ghost70=False):
    """marks: list of (yards, colour, label). grow_from: animate last mark from this yardage."""
    d.rounded_rectangle((RX0 - 20, y - 8, RX1 + 20, y + 8), 8, fill=(34, 56, 100))
    for yd in range(55, 71):
        x = rx(yd); big = yd % 5 == 0
        d.line((x, y - (26 if big else 14), x, y + (26 if big else 14)), fill=(120, 140, 175) if big else (70, 92, 130), width=4 if big else 3)
        if big:
            text(d, (x, y + 62), str(yd), M(30, 800), GREY, "mm")
    if ghost70:
        x = rx(70)
        for k in range(0, 160, 24):
            d.line((x, y - 190 + k, x, y - 178 + k), fill=GOLD, width=5)
        text(d, (x - 4, y - 215), "70?", A(54), GOLD, "rm")
    for i, (yd, col, lab) in enumerate(marks):
        cur = yd
        if grow_from is not None and i == len(marks) - 1:
            cur = grow_from + (yd - grow_from) * ease(max(0.0, min(1.0, (lt - grow_st) / 0.7)))
        x = int(RX0 + (RX1 - RX0) * (cur - 55) / 15.0)
        d.ellipse((x - 20, y - 20, x + 20, y + 20), fill=col, outline=INK, width=4)
        if lab:
            text(d, (x, y - 50 - (i % 2) * 56), lab, M(28, 900), col, "mm")


def goalpost(d, cx, y, h, col=GOLD, a=1.0):
    c = mix(col, a)
    w = int(h * 0.62)
    d.line((cx, y, cx, y - int(h * 0.38)), fill=c, width=16)
    d.line((cx - w // 2, y - int(h * 0.38), cx + w // 2, y - int(h * 0.38)), fill=c, width=16)
    d.line((cx - w // 2, y - int(h * 0.38), cx - w // 2, y - h), fill=c, width=14)
    d.line((cx + w // 2, y - int(h * 0.38), cx + w // 2, y - h), fill=c, width=14)


def football(d, x, y, s, col=(150, 82, 40)):
    d.ellipse((x - s, y - int(s * 0.6), x + s, y + int(s * 0.6)), fill=col, outline=INK, width=3)
    d.line((x - s // 2, y, x + s // 2, y), fill=WHITE, width=4)
    for k in (-2, -1, 0, 1, 2):
        d.line((x + k * s // 7, y - 8, x + k * s // 7, y + 8), fill=WHITE, width=3)


def kick_card(d, lt, st, y, yr, who, team, yds, col, note):
    x0 = 60 - slide(lt, st, 700)
    dcard(d, (x0, y, W - 60 + (x0 - 60), y + 300))
    d.rounded_rectangle((x0, y, x0 + 22, y + 300), 10, fill=col)
    text(d, (x0 + 60, y + 55), yr, M(34, 900), col, "lm")
    text(d, (x0 + 60, y + 130), who, A(78), WHITE, "lm")
    text(d, (x0 + 60, y + 205), team, M(32, 800), GREY, "lm")
    if note: text(d, (x0 + 60, y + 255), note, M(28, 800), GREY, "lm")
    text(d, (W - 110 + (x0 - 60), y + 150), str(count(lt, st, 0.7, 50, yds)), A(170), col, "rm")
    text(d, (W - 110 + (x0 - 60), y + 262), "YARDS", M(26, 900), col, "rm")


def scoreboard(d, x0, y, w, top, bot, col, lab):
    dcard(d, (x0, y, x0 + w, y + 270), fill=(10, 18, 36), outline=col)
    text(d, (x0 + w // 2, y + 40), lab, M(26, 900), col, "mm")
    text(d, (x0 + 40, y + 120), top[0], A(56), WHITE, "lm"); text(d, (x0 + w - 40, y + 120), top[1], A(72), GOLD, "rm")
    text(d, (x0 + 40, y + 210), bot[0], A(56), GREY, "lm"); text(d, (x0 + w - 40, y + 210), bot[1], A(72), GREY, "rm")


def draw(v, img, d, sid, lt, dur, a, dy):
    if sid == "hook":
        big_title(d, 200, [[("THE ", WHITE), ("LONGEST", GOLD)], [("KICK ", WHITE), ("EVER", GOLD)]], 150, a, dy)
        goalpost(d, W - 200, 700, 330, GOLD, a * 0.55)
        st = at("hook", "43") - 0.3
        if lt > st:
            x0 = 60 - slide(lt, st, 600)
            dcard(d, (x0, 560, x0 + 520, 830))
            text(d, (x0 + 40, 605), "THE LIMIT FOR", M(30, 900), GREY, "lm")
            text(d, (x0 + 40, 720), f"{count(lt, st, 0.9, 0, 43)} YEARS", A(120), WHITE, "lm")
        st = at("hook", "63") - 0.3
        if lt > st:
            punch(d, (W - 230, 950), "63", 200, lt, st, SAINTS)
        st = at("hook", "fell") - 0.3
        marks = [(63, SAINTS, "")]
        if lt > st: marks.append((64, BRONCOS, ""))
        if lt > st + 0.35: marks.append((66, RAVENS, ""))
        if lt > st + 0.7: marks.append((68, JAGS, ""))
        if lt > at("hook", "63") - 0.3:
            ruler(d, 1190, marks)
        st = at("hook", "times") - 0.6
        if lt > st:
            pill(d, W // 2, 1300, "BROKEN 3 TIMES IN 12 YEARS", 42, fg=INK, bgc=GOLD, anchor="m")

    elif sid == "dempsey":
        big_title(d, 190, [[("63", SAINTS), (" YARDS", WHITE)]], 150, a, dy)
        st = at("dempsey", "Dempsey") - 0.4
        if lt > st:
            kick_card(d, lt, st, 400, "1970 · SAINTS", "TOM DEMPSEY", "vs Detroit Lions", 63, SAINTS, "")
        st = at("dempsey", "toes") - 0.3
        if lt > st:
            x0 = 60 + slide(lt, st, 700)
            dcard(d, (x0, 740, W - 60 + (x0 - 60), 900), outline=SAINTS)
            text(d, (x0 + 40, 795), "BORN WITHOUT TOES", A(64), SAINTS, "lm")
            text(d, (x0 + 40, 862), "on his right foot, his kicking foot", M(30, 800), GREY, "lm")
        st = at("dempsey", "19-17") - 0.4
        if lt > st:
            scoreboard(d, 60 + slide(lt, st, 500), 940, W - 120, ("SAINTS", "19"), ("LIONS", "17"), SAINTS, "FINAL")
        if lt > st:
            ruler(d, 1320, [(63, SAINTS, "")])

    elif sid == "tied":
        big_title(d, 190, [[("TIED.", WHITE)], [("NEVER ", GREY), ("BEATEN.", GOLD)]], 135, a, dy)
        rows = [("JASON ELAM", "1998 · Broncos", "Elam"), ("SEBASTIAN JANIKOWSKI", "2011 · Raiders", "Janikowski"),
                ("DAVID AKERS", "2012 · 49ers", "Akers")]
        for i, (nm, yr, w) in enumerate(rows):
            st = at("tied", w) - 0.3
            if lt < st: continue
            y = 520 + i * 190; x0 = 60 + slide(lt, st, 600)
            dcard(d, (x0, y, W - 60 + (x0 - 60), y + 160))
            text(d, (x0 + 40, y + 60), nm, A(58), WHITE, "lm")
            text(d, (x0 + 40, y + 120), yr, M(30, 800), GREY, "lm")
            text(d, (W - 100 + (x0 - 60), y + 82), "63", A(110), GOLD, "rm")
        st = at("tied", "Nobody") - 0.3
        if lt > st:
            punch(d, (W // 2, 1180), "63 = THE LIMIT", 110, lt, st, GOLD)
            if lt > st + 0.4:
                text(d, (W // 2, 1290), "from 1970 until 2013", M(36, 800), GREY, "mm")

    elif sid == "prater":
        big_title(d, 190, [[("FINALLY: ", WHITE), ("64", BRONCOS)]], 150, a, dy)
        st = at("prater", "Prater") - 0.4
        if lt > st:
            kick_card(d, lt, st, 400, "2013 · BRONCOS", "MATT PRATER", "vs Tennessee Titans", 64, BRONCOS, "")
        st = at("prater", "43") - 0.3
        if lt > st:
            x0 = 60 + slide(lt, st, 700)
            dcard(d, (x0, 760, W - 60 + (x0 - 60), 980), fill=BRONCOS)
            text(d, (x0 + 40, 810), "RECORD UNTOUCHED FOR", M(30, 900), INK, "lm")
            text(d, (x0 + 40, 910), f"{count(lt, st, 0.8, 0, 43)} YEARS", A(110), INK, "lm")
            text(d, (W - 100 + (x0 - 60), 910), "1970 → 2013", M(34, 900), INK, "rm")
        if lt > at("prater", "64") - 0.3:
            ruler(d, 1240, [(63, SAINTS, "63"), (64, BRONCOS, "64")], lt, 63, at("prater", "64") - 0.3)

    elif sid == "tucker":
        big_title(d, 190, [[("66", RAVENS), (" OFF THE BAR", WHITE)]], 128, a, dy)
        st = at("tucker", "Tucker") - 0.4
        if lt > st:
            kick_card(d, lt, st, 380, "2021 · RAVENS", "JUSTIN TUCKER", "vs Detroit Lions", 66, RAVENS, "off the crossbar, final play")
        st = at("tucker", "19-17") - 0.5
        if lt > st:
            w = (W - 150) // 2
            scoreboard(d, 60 - slide(lt, st, 500), 730, w, ("SAINTS", "19"), ("LIONS", "17"), SAINTS, "1970")
            scoreboard(d, 90 + w + slide(lt, st + 0.15, 500), 730, w, ("RAVENS", "19"), ("LIONS", "17"), RAVENS, "2021")
        st = at("tucker", "Again") - 0.3
        if lt > st:
            punch(d, (W // 2, 1100), "SAME SCORE. SAME VICTIM.", 74, lt, st, GOLD)
        if lt > at("tucker", "66") - 0.3:
            ruler(d, 1290, [(63, SAINTS, "63"), (64, BRONCOS, "64"), (66, RAVENS, "66")], lt, 64, at("tucker", "66") - 0.3)

    elif sid == "little":
        big_title(d, 190, [[("68", JAGS), (" IS THE", WHITE)], [("RECORD", WHITE)]], 130, a, dy)
        st = at("little", "Little") - 0.4
        if lt > st:
            kick_card(d, lt, st, 495, "2025 · JAGUARS", "CAM LITTLE", "vs Las Vegas Raiders", 68, JAGS, "")
        st = at("little", "67") - 0.3
        if lt > st:
            x0 = 60 + slide(lt, st, 700)
            dcard(d, (x0, 825, W - 60 + (x0 - 60), 1035), outline=JAGS)
            text(d, (x0 + 40, 875), "SAME SEASON, ALSO", M(30, 900), GREY, "lm")
            text(d, (x0 + 40, 975), "67 YARDS", A(100), WHITE, "lm")
            text(d, (W - 100 + (x0 - 60), 975), "vs Titans", M(34, 800), GREY, "rm")
        st = at("little", "top") - 0.3
        if lt > st:
            pill(d, W // 2, 1075, "No. 1 AND No. 2 ALL-TIME", 42, fg=INK, bgc=JAGS, anchor="m")
        if lt > at("little", "68") - 0.3:
            ruler(d, 1330, [(63, SAINTS, "63"), (64, BRONCOS, "64"), (66, RAVENS, "66"), (68, JAGS, "68")], lt, 66, at("little", "68") - 0.3)

    elif sid == "butker":
        big_title(d, 190, [[("69", CHIEFS), ("...", WHITE)], [("DOESN'T ", WHITE), ("COUNT", GOLD)]], 140, a, dy)
        st = at("butker", "Butker") - 0.4
        if lt > st:
            x0 = 60 - slide(lt, st, 700)
            dcard(d, (x0, 520, W - 60 + (x0 - 60), 800))
            d.rounded_rectangle((x0, 520, x0 + 22, 800), 10, fill=CHIEFS)
            text(d, (x0 + 60, 575), "CHIEFS · PRESEASON", M(32, 900), CHIEFS, "lm")
            text(d, (x0 + 60, 660), "HARRISON BUTKER", A(78), WHITE, "lm")
            text(d, (x0 + 60, 740), "vs Tampa Bay Buccaneers", M(30, 800), GREY, "lm")
            text(d, (W - 110 + (x0 - 60), 670), str(count(lt, st, 0.7, 50, 69)), A(170), CHIEFS, "rm")
        st = at("butker", "count") - 0.3
        if lt > st:
            k = back((lt - st) / 0.3); s = int(50 * min(1.0, k))
            d.rounded_rectangle((120, 860, W - 120, 1040), 26, fill=(60, 20, 30), outline=CHIEFS, width=6)
            text(d, (W // 2, 950), "NOT IN THE RECORD BOOK", M(max(20, s), 900), WHITE, "mm")
        if lt > at("butker", "69") - 0.3:
            ruler(d, 1260, [(68, JAGS, "RECORD 68"), (69, (120, 120, 130), "")], lt, 68, at("butker", "69") - 0.3)
            if lt > st:
                x = rx(69)
                d.line((x - 26, 1234, x + 26, 1286), fill=CHIEFS, width=9); d.line((x - 26, 1286, x + 26, 1234), fill=CHIEFS, width=9)

    elif sid == "take":
        big_title(d, 190, [[("THE ", WHITE), ("TAKE:", GOLD)]], 140, a, dy)
        if lt > 0.3:
            text(d, (80, 400), "A 70-yarder is coming.", M(56, 900), WHITE, "lm")
        st = at("take", "3", 1) - 0.3
        top5 = [("68", "Cam Little", "2025", JAGS, True), ("67", "Cam Little", "2025", JAGS, True), ("66", "Justin Tucker", "2021", RAVENS, False),
                ("65", "C. McLaughlin", "2025", (220, 70, 60), True), ("65", "Brandon Aubrey", "2024", (150, 170, 200), False)]
        for i, (yd, nm, yr, col, hot) in enumerate(top5):
            s2 = st + i * 0.18
            if lt < s2: continue
            y = 480 + i * 120; x0 = 60 + slide(lt, s2, 600)
            dcard(d, (x0, y, W - 60 + (x0 - 60), y + 104), fill=CARD)
            text(d, (x0 + 30, y + 52), f"{i + 1}", A(60), GREY, "lm")
            text(d, (x0 + 110, y + 52), yd, A(70), col, "lm")
            text(d, (x0 + 230, y + 52), nm, M(36, 900), WHITE, "lm")
            on = hot and lt > at("take", "2025") - 0.3
            pill(d, W - 330 + (x0 - 60), y + 30, f"{yr} SEASON" if hot else yr, 26, fg=INK if on else WHITE, bgc=GOLD if on else (50, 72, 112))
        st = at("take", "2025") - 0.3
        if lt > st:
            punch(d, (W // 2, 1150), "3 OF THE TOP 5 — ONE SEASON", 62, lt, st, GOLD)
            ruler(d, 1320, [(68, JAGS, "")], ghost70=False)
            x = rx(70)
            for k in range(0, 150, 24):
                d.line((x, 1310 - 150 + k, x, 1310 - 138 + k), fill=GOLD, width=5)
            text(d, (x - 10, 1250), "70", A(50), GOLD, "rm")

    elif sid == "outro":
        big_title(d, 190, [[("FIRST ", WHITE), ("70", GOLD)], [("YARDER?", WHITE)]], 140, a, dy)
        goalpost(d, W // 2, 1000, 420, GOLD, min(1.0, lt / 0.5))
        if lt > 0.5:
            k = min(1.0, (lt - 0.5) / 1.4)
            bx = int(W // 2 + (1 - k) * 0); by = int(1180 - k * 520)
            football(d, bx, by, max(18, int(50 - 26 * k)))
        if lt > at("outro", "Tell") - 0.3:
            pill(d, W // 2, 1110, "Who kicks it? Tell us below", 40, fg=INK, bgc=GOLD, anchor="m")
        if lt > 0.8:
            text(d, (W // 2, 1290), "63 → 64 → 66 → 68 → ?", A(78), GREY, "mm")
