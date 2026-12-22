"""Patriots 23, Chiefs 20 (MNF Wk 15) — news reaction: pale frost-white 'stat sheet' bg with ruled lines,
Chiefs red/gold + Patriots navy/silver, Barlow Condensed heads, 109 counter, receiver-room bars, 4th-&-1 card,
drive meter to the end zone, 68-yd kick ruler, standings cards, red THE TAKE slab."""
import os, json as _json
import ss2
import ep_fake3 as fk
HERE = os.path.dirname(os.path.abspath(__file__))
BG = (242, 245, 250); INK = (14, 20, 34); KC = (210, 22, 50); GOLD = (255, 184, 28); NAVY = (0, 34, 68)
SILVER = (176, 183, 188); WHITE = (255, 255, 255); GREY = (100, 108, 122); TURF = (44, 118, 70)
ss2.set_theme(style="light", bg1=BG, bg2=BG, dots=(226, 231, 240), card=WHITE, acc=KC,
              neg=KC, white=WHITE, grey=GREY, ink=INK, logo=KC, bar=KC, handle=KC,
              src=(120, 128, 140), credit_size=17, font_head=f"{HERE}/fonts/BarlowCondensed-Bold.ttf",
              font_body=f"{HERE}/fonts/Montserrat.ttf", jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.22)
from ss2 import *
from cutouts import load_cut, nice_sticker as _ns
def nice_sticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return _ns(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); _ns(c, layer, x, y, shadow); img.paste(c, (0, 0), c)

NAME = "mahomes109"
DATE = ""
JERSEY = ""
SPEED = 1.2
SOURCE = "Sources: ESPN · AP · Yahoo Sports · Bleacher Report · KCTV5 · ClutchPoints"
fk.FOCUS.update({"mahomes_a": (0.5, 0.3), "mahomes_b": (0.5, 0.3), "mahomes_c": (0.5, 0.25), "kelce_a": (0.5, 0.25), "kelce_b": (0.5, 0.25)})
polaroid, stamp = fk.polaroid, fk.stamp
GAP = {"hook": 0.3, "score": 0.25, "line": 0.25, "fourth": 0.3, "drive": 0.3, "kick": 0.3, "table": 0.3, "take": 0.35}

SCENES = [
    ("hook",
     "One hundred nine yards. That's the fewest Patrick Mahomes has ever thrown for in a game he finished.",
     "109 yards. That's the fewest Patrick Mahomes has ever thrown for in a game he finished."),
    ("score",
     "New England stunned the Chiefs twenty-three to twenty on Monday night, as ten and a half point underdogs.",
     "New England stunned the Chiefs 23 to 20 on Monday night, as 10.5-point underdogs."),
    ("line",
     "Thirteen of twenty-seven, no touchdowns. His fifth game without a touchdown pass this season, a career high. His receivers? Five catches, thirty-two yards.",
     "13 of 27, no touchdowns. His 5th game without a TD pass this season, a career high. His receivers? 5 catches, 32 yards."),
    ("fourth",
     "Up twenty to sixteen, under two minutes left, fourth and one. Mahomes threw for Travis Kelce. Incomplete.",
     "Up 20 to 16, under 2 minutes left, fourth and 1. Mahomes threw for Travis Kelce. Incomplete."),
    ("drive",
     "Then backup Tommy DeVito hit Hunter Henry from nine yards out, with eight seconds left.",
     "Then backup Tommy DeVito hit Hunter Henry from 9 yards out, with 8 seconds left."),
    ("kick",
     "Justin Tucker tried a sixty-eight yard field goal to tie it. Way short. Patriots win.",
     "Justin Tucker tried a 68-yard field goal to tie it. Way short. Patriots win."),
    ("table",
     "The Patriots are eight and six, in a wild card spot for now. The Chiefs are nine and five, with three losses in four games.",
     "The Patriots are 8-6, in a wild-card spot for now. The Chiefs are 9-5, with 3 losses in 4 games."),
    ("take",
     "The take: this isn't a Mahomes problem, it's a receiver problem. Thirty-two yards from the whole receiver room won't win in January.",
     "The take: this isn't a Mahomes problem, it's a receiver problem. 32 yards from the whole receiver room won't win in January."),
    ("outro",
     "Mahomes or his receivers: who's to blame? Comment, and follow Sports Sauce.",
     "Mahomes or his receivers: who's to blame? Comment, and follow Sports Sauce."),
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


CUES = [("hook", "boom", 0.1), ("hook", "tick", at("hook", "fewest")), ("hook", "tick", at("hook", "finished")),
        ("score", "whoosh", 0.0), ("score", "boom", at("score", "23")), ("score", "tick", at("score", "10.5")),
        ("line", "whoosh", 0.0), ("line", "tick", at("line", "13")), ("line", "boom", at("line", "5th")),
        ("line", "tick", at("line", "receivers")), ("line", "boom", at("line", "32")),
        ("fourth", "riser", 0.0), ("fourth", "tick", at("fourth", "20")), ("fourth", "tick", at("fourth", "fourth")),
        ("fourth", "boom", at("fourth", "Incomplete")),
        ("drive", "whoosh", 0.0), ("drive", "tick", at("drive", "DeVito")), ("drive", "boom", at("drive", "Henry")),
        ("drive", "tick", at("drive", "8")),
        ("kick", "riser", 0.0), ("kick", "boom", at("kick", "short")), ("kick", "boom", at("kick", "win")),
        ("table", "whoosh", 0.0), ("table", "tick", at("table", "8-6")), ("table", "tick", at("table", "9-5")),
        ("take", "boom", 0.15), ("take", "tick", at("take", "receiver")), ("take", "boom", at("take", "32")),
        ("outro", "tick", at("outro", "blame"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["mahomes_c"], "score": [], "line": ["mahomes_b"], "fourth": ["kelce_a"], "drive": [],
                "kick": [], "table": [], "take": ["mahomes_b"], "outro": ["mahomes_a", "kelce_b"]}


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


def rules(d):
    """Faint stat-sheet ruled lines + red margin line."""
    for y in range(170, H - 150, 64):
        d.line((0, y, W, y), fill=(226, 232, 242), width=2)
    d.line((48, 150, 48, H - 140), fill=(244, 190, 198), width=3)


def title(d, y, lines, size, a=1.0, dy=0, x0=80):
    f = A(size)
    for line in lines:
        x = x0
        for s, kind in line:
            w = tw(d, s, f)
            if isinstance(kind, tuple) and kind[0] == "box":
                d.rectangle((x - 10, y + dy + int(size * 0.08), x + w + 14, y + dy + int(size * 1.12)), fill=kind[1])
                text(d, (x + 2, y + dy), s, f, WHITE); x += w + 30
            else:
                text(d, (x, y + dy), s, f, INK if kind == "ink" else kind); x += w
        y += int(size * 1.1)
    return y


def card(d, box, r=14, fill=WHITE, outline=INK, width=4, edge=None):
    d.rounded_rectangle((box[0] + 8, box[1] + 10, box[2] + 8, box[3] + 10), r, fill=(214, 220, 232))
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)
    if edge: d.rectangle((box[0] + width, box[1] + width, box[0] + width + 14, box[3] - width), fill=edge)


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)
    rules(d)

    if sid == "hook":
        m = cut("mahomes_c", 1080)
        nice_sticker(img, m, W - m.width + 60 + slide(lt, 0.05, 500), H - m.height - 160, KC); d = ImageDraw.Draw(img)
        n = int(109 * min(1.0, ease(lt / 0.9)))
        text(d, (80, 180), "PASSING YARDS", M(34, 900), GREY, "la")
        text(d, (60, 210), str(n), A(400), KC, "la")
        if lt > at("hook", "fewest") - 0.2:
            title(d, 720, [[("FEWEST", ("box", INK))], [("OF HIS", "ink")], [("CAREER", "ink")]], 120, a, dy)
        if lt > at("hook", "finished") - 0.4:
            pill(d, 70, 1150, "in a game he finished", 36, fg=WHITE, bgc=KC)
            pill(d, 70, 1240, "Patrick Mahomes · Chiefs", 30, fg=INK, bgc=GOLD)

    elif sid == "score":
        title(d, 200, [[("MONDAY NIGHT ", "ink"), ("UPSET", ("box", NAVY))]], 112, a, dy)
        y = 470 + slide(lt, 0.1, -200)
        card(d, (60, y, W - 60, y + 420), fill=NAVY, outline=NAVY)
        d.rectangle((60, y + 380, W - 60, y + 420), fill=KC)
        text(d, (W // 2, y + 55), "WEEK 15 · FINAL · ARROWHEAD", M(26, 800), (200, 210, 225), "mm")
        S = at("score", "23") - 0.2
        text(d, (250, y + 130), "PATRIOTS", A(56), WHITE, "mm"); text(d, (W - 250, y + 130), "CHIEFS", A(56), (255, 150, 165), "mm")
        if lt > S:
            punch(d, (250, y + 260), "23", 200, lt, S, WHITE)
            punch(d, (W - 250, y + 260), "20", 200, lt, S + 0.15, SILVER)
            text(d, (W // 2, y + 260), "–", A(130), SILVER, "mm")
        U = at("score", "10.5") - 0.3
        if lt > U:
            x = 120 + slide(lt, U, -600)
            card(d, (x, 1000, x + 840, 1200), fill=WHITE, outline=NAVY, edge=NAVY)
            text(d, (x + 60, 1050), "PATRIOTS WERE", M(28, 800), GREY, "lm")
            text(d, (x + 60, 1135), "10.5-PT UNDERDOGS", A(90), NAVY, "lm")

    elif sid == "line":
        title(d, 200, [[("MAHOMES' ", "ink"), ("STAT SHEET", ("box", KC))]], 104, a, dy)
        polaroid(img, v, "mahomes_b", W - 230, 520, 280, 300, 5, prog, back((lt - 0.05) / 0.35)); d = ImageDraw.Draw(img)
        rows = [("COMP / ATT", "13/27", at("line", "13")), ("PASS YARDS", "109", at("line", "13") + 0.2),
                ("PASS TD", "0", at("line", "no"))]
        for j, (lab, val, st) in enumerate(rows):
            if lt < st - 0.3: continue
            y = 390 + j * 120
            x = 70 + slide(lt, st - 0.3, -500)
            card(d, (x, y, x + 600, y + 100), fill=WHITE, outline=KC if val == "0" else INK, width=4)
            text(d, (x + 30, y + 50), lab, M(26, 800), GREY, "lm")
            text(d, (x + 570, y + 50), val, A(72), KC if val == "0" else INK, "rm")
        F = at("line", "5th") - 0.3
        if lt > F:
            card(d, (70, 780, W - 70, 960), fill=INK, outline=INK)
            punch(d, (190, 870), "5", 150, lt, F, GOLD)
            text(d, (300, 835), "GAMES WITHOUT A TD PASS", A(54), WHITE, "lm")
            if lt > at("line", "career") - 0.3:
                text(d, (300, 910), "this season = most of his career", M(30, 800), GOLD, "lm")
        R = at("line", "receivers") - 0.3
        if lt > R:
            text(d, (80, 1020), "WIDE RECEIVERS, COMBINED", M(30, 900), INK, "la")
            k = min(1.0, (lt - R) / 0.8)
            for i in range(5):
                if k > i / 5:
                    cx = 120 + i * 110
                    d.ellipse((cx - 40, 1090, cx + 40, 1170), fill=KC); text(d, (cx, 1130), "✓" if False else str(i + 1), A(48), WHITE, "mm")
            text(d, (700, 1130), "CATCHES", A(60), INK, "lm")
            Y = at("line", "32") - 0.3
            if lt > Y:
                full = W - 160
                frac = 32 / 109
                d.rounded_rectangle((80, 1220, 80 + full, 1290), 12, fill=(226, 232, 242))
                ww = int(full * frac * min(1.0, (lt - Y) / 0.5))
                d.rounded_rectangle((80, 1220, 80 + max(24, ww), 1290), 12, fill=KC)
                text(d, (100 + max(24, ww), 1255), "32 YARDS", A(56), KC, "lm")
                text(d, (80, 1330), "of Mahomes' 109 passing yards", M(26, 700), GREY, "la")

    elif sid == "fourth":
        title(d, 200, [[("4TH & 1", ("box", KC))], [("WITH THE GAME ON IT", "ink")]], 112, a, dy)
        T = at("fourth", "20") - 0.3
        if lt > T:
            card(d, (60, 470, 500, 660), fill=WHITE, outline=KC, edge=KC)
            text(d, (100, 515), "CHIEFS LEAD", M(26, 800), GREY, "lm")
            text(d, (100, 600), "20-16", A(96), KC, "lm")
            card(d, (580, 470, W - 60, 660), fill=WHITE, outline=INK, edge=INK)
            text(d, (620, 515), "TIME LEFT", M(26, 800), GREY, "lm")
            text(d, (620, 600), "UNDER 2:00", A(80), INK, "lm")
        if lt > at("fourth", "Kelce") - 0.5:
            polaroid(img, v, "kelce_a", 300, 960, 360, 380, -5, prog, back((lt - at("fourth", "Kelce") + 0.5) / 0.35)); d = ImageDraw.Draw(img)
            text(d, (740, 880), "TARGET:", M(30, 900), GREY, "mm")
            text(d, (740, 960), "KELCE", A(110), KC, "mm")
        stamp(img, "INCOMPLETE", W // 2, 1280, lt, at("fourth", "Incomplete") - 0.15, KC, 96, -6, fill=WHITE); d = ImageDraw.Draw(img)

    elif sid == "drive":
        title(d, 200, [[("THE BACKUP ", "ink"), ("STRIKES", ("box", NAVY))]], 112, a, dy)
        if lt > at("drive", "DeVito") - 0.3:
            pill(d, 70, 360, "Tommy DeVito · in for injured Drake Maye", 32, fg=WHITE, bgc=NAVY)
        y0 = 520; x0, x1 = 60, W - 60
        d.rounded_rectangle((x0, y0, x1, y0 + 320), 20, fill=TURF)
        d.rectangle((x1 - 220, y0, x1 - 20, y0 + 320), fill=NAVY)
        text(d, (x1 - 120, y0 + 60), "END ZONE", A(44), WHITE, "mm")
        for i in range(6):
            x = x1 - 220 - i * 140
            d.line((x, y0, x, y0 + 320), fill=WHITE, width=6 if i == 0 else 3)
            if 0 < i < 5: text(d, (x, y0 + 290), str(i * 2), M(24, 800), WHITE, "mm")
        B = at("drive", "Henry") - 0.4
        start_x = x1 - 220 - int(9 * 70)
        if lt > 0.2:
            k = ease((lt - B) / 0.6) if lt > B else 0
            bx = int(start_x + (x1 - 110 - start_x) * k)
            d.ellipse((bx - 40, y0 + 136, bx + 40, y0 + 184), fill=(124, 62, 30), outline=WHITE, width=3)
            d.line((bx - 16, y0 + 160, bx + 16, y0 + 160), fill=WHITE, width=3)
            if k == 0: text(d, (start_x, y0 + 60), "AT THE 9", A(48), WHITE, "mm")
        if lt > B + 0.3:
            stamp(img, "TOUCHDOWN", W // 2, 960, lt, B + 0.3, NAVY, 90, -4, fill=WHITE); d = ImageDraw.Draw(img)
            pill(d, W // 2, 1060, "DeVito → Hunter Henry, 9 yards", 34, fg=WHITE, bgc=INK, anchor="m")
        C = at("drive", "8") - 0.3
        if lt > C:
            card(d, (240, 1170, W - 240, 1400), fill=INK, outline=INK)
            text(d, (W // 2, 1215), "TIME LEFT", M(26, 800), SILVER, "mm")
            punch(d, (W // 2, 1315), "0:08", 150, lt, C, GOLD)

    elif sid == "kick":
        title(d, 200, [[("ONE LAST ", "ink"), ("KICK", ("box", KC))]], 120, a, dy)
        if lt > 0.3:
            pill(d, 70, 370, "Justin Tucker · Chiefs", 34, fg=INK, bgc=GOLD)
        # goal post
        gx = W // 2
        d.line((gx - 200, 520, gx - 200, 760), fill=GOLD, width=14); d.line((gx + 200, 520, gx + 200, 760), fill=GOLD, width=14)
        d.line((gx - 200, 760, gx + 200, 760), fill=GOLD, width=14); d.line((gx, 760, gx, 900), fill=GOLD, width=16)
        # distance ruler
        y = 1180
        d.rounded_rectangle((80, y, W - 80, y + 60), 10, fill=(226, 232, 242))
        k = min(1.0, max(0.0, (lt - 0.4) / 1.0))
        d.rounded_rectangle((80, y, 80 + int((W - 160) * k), y + 60), 10, fill=KC)
        text(d, (80, y + 90), "0", M(26, 800), GREY, "la"); text(d, (W - 80, y + 90), "68 YARDS", M(26, 800), GREY, "ra")
        punch(d, (W // 2, 1070), "68 YARDS", 130, lt, 0.4, INK)
        # ball arc falling short
        S = at("kick", "short") - 0.5
        if lt > 0.5:
            t = min(1.0, (lt - 0.5) / max(0.4, S - 0.3))
            bx = int(gx + 0 * t); by = int(1000 - 520 * (4 * t * (1 - t)) - 0 * t)
            by = int(1000 - 400 * (4 * t * (1 - t)) * 1.0) if t < 1 else 980
            d.ellipse((bx - 30, by - 20, bx + 30, by + 20), fill=(124, 62, 30), outline=WHITE, width=3)
        stamp(img, "SHORT", W // 2, 640, lt, at("kick", "short") - 0.15, KC, 100, 6, fill=WHITE); d = ImageDraw.Draw(img)
        if lt > at("kick", "Patriots") - 0.2:
            pill(d, W // 2, 1340, "PATRIOTS 23, CHIEFS 20", 44, fg=WHITE, bgc=NAVY, anchor="m")

    elif sid == "table":
        title(d, 200, [[("WHERE IT ", "ink"), ("LEAVES THEM", ("box", INK))]], 112, a, dy)
        rows = [("PATRIOTS", "8-6", NAVY, "Wild-card spot (for now)", at("table", "8-6") - 0.4),
                ("CHIEFS", "9-5", KC, "Next: hosts the 49ers on Sunday", at("table", "9-5") - 0.4)]
        for i, (tm, rec, col, sub, st) in enumerate(rows):
            if lt < st: continue
            y = 460 + i * 360; x = 60 + slide(lt, st, (-1 if i == 0 else 1) * 700)
            card(d, (x, y, x + W - 120, y + 300), fill=WHITE, outline=col, width=5, edge=col)
            text(d, (x + 60, y + 70), tm, A(64), col, "lm")
            text(d, (x + W - 180, y + 150), rec, A(200), col, "rm")
            text(d, (x + 60, y + 230), sub, M(30, 800), GREY, "lm")
        if lt > at("table", "losses") - 0.3:
            punch(d, (W // 2, 1300), "3 LOSSES IN 4", 120, lt, at("table", "losses") - 0.3, KC)
            text(d, (W // 2, 1400), "for Kansas City", M(30, 800), GREY, "mm")

    elif sid == "take":
        y = 200 + dy
        card(d, (60, y, W - 60, y + 700), fill=KC, outline=KC)
        d.rectangle((60, y + 650, W - 60, y + 700), fill=GOLD)
        text(d, (110, y + 85), "THE TAKE:", A(110), GOLD, "lm")
        f = A(78)
        lines = [("NOT A MAHOMES PROBLEM.", WHITE, at("take", "Mahomes")), ("A RECEIVER PROBLEM.", GOLD, at("take", "receiver")),
                 ("32 YARDS FROM THE", WHITE, at("take", "32")), ("WHOLE WR ROOM", WHITE, at("take", "whole")),
                 ("WON'T WIN IN JANUARY.", GOLD, at("take", "win"))]
        for i, (ln, col, st) in enumerate(lines):
            if lt > st - 0.25:
                text(d, (110, y + 210 + i * 88), ln, f, col, "lm")
        m = cut("mahomes_b", 700)
        nice_sticker(img, m, W - m.width + 30 + slide(lt, 0.1, 500), H - m.height - 160, KC); d = ImageDraw.Draw(img)
        if lt > at("take", "January") - 0.4:
            pill(d, 70, 1080, "WRs: 5 catches, 32 yards", 40, fg=WHITE, bgc=INK)

    elif sid == "outro":
        title(d, 200, [[("Who's to blame?", "ink")]], 120, a, dy)
        polaroid(img, v, "mahomes_a", 300, 800, 400, 460, -5, prog, back((lt - 0.1) / 0.35))
        polaroid(img, v, "kelce_b", W - 300, 800, 400, 460, 5, prog, back((lt - 0.3) / 0.35)); d = ImageDraw.Draw(img)
        if lt > 0.6:
            pill(d, 300, 1110, "MAHOMES", 44, fg=WHITE, bgc=KC, anchor="m")
            pill(d, W - 300, 1110, "RECEIVERS", 44, fg=WHITE, bgc=NAVY, anchor="m")
        if lt > at("outro", "Comment") - 0.2:
            text(d, (W // 2, 1290), "Comment below · Follow @sportssauce", M(32, 800), GREY, "mm")

    draw_credits(ImageDraw.Draw(img), sid)
