"""NBA then vs now — team scoring in 2003-04 vs 2025-26.
Then-vs-now format (own look): pale steel-silver paper with faint diagonal pinstripes, Mavericks royal blue (THEN)
vs Nuggets gold + midnight navy (NOW), red for 'worst', Poppins ExtraBold heads, Anton numbers in dark LED
'scoreboard' panels, vertical team-scoring ladders, LeBron cut-out bridge scene, navy THE TAKE card. AI voice."""
import os, json as _json
import ss2
import ep_fake3 as fk
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
BG = (236, 240, 245); INK = (16, 22, 36); MAVS = (0, 83, 188); SILVER = (172, 182, 196); GOLD = (254, 197, 36)
NAVY = (13, 34, 64); RED = (206, 17, 65); WHITE = (255, 255, 255); GREY = (110, 118, 132); PALE = (214, 220, 230)
LED = (255, 214, 80)
POP = f"{HERE}/fonts/Poppins-ExtraBold.ttf"
ss2.set_theme(style="light", bg1=BG, bg2=BG, dots=BG, card=WHITE, acc=MAVS,
              neg=RED, white=WHITE, grey=GREY, ink=INK, logo=INK, bar=GOLD, handle=MAVS,
              src=(110, 118, 132), credit_size=17, font_head=f"{HERE}/fonts/Anton.ttf", font_body=f"{HERE}/fonts/Montserrat.ttf",
              jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.22)
from ss2 import *
from cutouts import load_cut, nice_sticker as _ns


def _bg(jersey):
    bg = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(bg)
    for i in range(-H, W + H, 38):
        d.line((i, 0, i + H * 0.4, H), fill=(228, 233, 240), width=3)
    return bg
ss2.make_bg = _bg


def nice_sticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return _ns(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); _ns(c, layer, x, y, shadow); img.paste(c, (0, 0), c)


_pf = {}
def P(size):
    if size not in _pf: _pf[size] = ImageFont.truetype(POP, size)
    return _pf[size]


NAME = "score04"
DATE = ""
JERSEY = ""
SPEED = 1.38
SOURCE = "Sources: Basketball-Reference · StatMuse · ESPN · NBC Sports · StatsCrew"
GAP = {"hook": 0.3, "then": 0.3, "mavs": 0.3, "now": 0.3, "top": 0.3, "lebron": 0.3, "take": 0.35}

SCENES = [
    ("hook",
     "One hundred five point two points a game. In two thousand four, that was the best offense in the N B A. Last season, it would have ranked dead last.",
     "105.2 points a game. In 2004, that was the best offense in the NBA. Last season, it would have ranked dead last."),
    ("then",
     "In LeBron's rookie season, the average team scored ninety-three point four a night. The Raptors managed just eighty-five point four.",
     "In LeBron's rookie season, the average team scored 93.4 a night. The Raptors managed just 85.4."),
    ("mavs",
     "The Dallas Mavericks led the whole league at one oh five point two. That was the ceiling.",
     "The Dallas Mavericks led the whole league at 105.2. That was the ceiling."),
    ("now",
     "Now jump to last season. The lowest-scoring team was Brooklyn, at one oh five point nine. The worst offense outscored two thousand four's best.",
     "Now jump to last season. The lowest-scoring team was Brooklyn, at 105.9. The worst offense outscored 2004's best."),
    ("top",
     "The top offense, Denver, put up one twenty-two point one. Almost seventeen more than those Mavs.",
     "The top offense, Denver, put up 122.1. Almost 17 more than those Mavs."),
    ("lebron",
     "LeBron has played in both worlds. Rookie in two thousand four. Now in his twenty-fourth season.",
     "LeBron has played in both worlds. Rookie in 2004. Now in his 24th season."),
    ("take",
     "The take: two thousand four defense wasn't tougher. Offense just got smarter. Worst team then to worst team now, plus twenty point five a night. That's not softness, that's math.",
     "The take: 2004 defense wasn't tougher. Offense just got smarter. Worst team then to worst team now: +20.5 a night. That's not softness, that's math."),
    ("outro",
     "Which era would you rather watch, two thousand four or now? Tell us below, and follow Sports Sauce.",
     "Which era would you rather watch, 2004 or now? Tell us below, and follow Sports Sauce."),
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


CUES = [("hook", "whoosh", 0.0), ("hook", "boom", at("hook", "105.2")), ("hook", "tick", at("hook", "best")),
        ("hook", "boom", at("hook", "last.")),
        ("then", "tick", at("then", "93.4")), ("then", "tick", at("then", "85.4")),
        ("mavs", "whoosh", 0.0), ("mavs", "boom", at("mavs", "105.2")), ("mavs", "tick", at("mavs", "ceiling")),
        ("now", "riser", at("now", "105.9") - 0.7), ("now", "boom", at("now", "105.9")), ("now", "boom", at("now", "outscored")),
        ("top", "whoosh", 0.0), ("top", "boom", at("top", "122.1")), ("top", "tick", at("top", "17")),
        ("lebron", "whoosh", 0.0), ("lebron", "tick", at("lebron", "Rookie")), ("lebron", "boom", at("lebron", "24th")),
        ("take", "boom", 0.15), ("take", "boom", at("take", "+20.5")), ("take", "tick", at("take", "math")),
        ("outro", "tick", at("outro", "Tell"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"lebron": ["lbj_b"]}


def credit_line(sid): return ""


def draw_credits(d, sid):
    names = []
    for s in SCENE_PHOTOS.get(sid, []):
        c = PHOTO_CREDITS.get(s)
        if c and c not in names: names.append(c)
    if not names: return
    text(d, (W // 2, H - 100), "Photo: " + " · ".join(names) + ", via Wikimedia Commons", M(17, 600), ss2.TH["src"], "mm")


def head(d, y, lines, size, dy=0):
    """Poppins head; segments: (str, colour) or (str, ('chip', bg, fg))."""
    f = P(size)
    for line in lines:
        x = 80
        for s, kind in line:
            w = tw(d, s, f)
            if isinstance(kind, tuple) and kind[0] == "chip":
                d.rounded_rectangle((x - 10, y + dy + int(size * 0.18), x + w + 14, y + dy + int(size * 1.2)), 16, fill=kind[1])
                text(d, (x + 2, y + dy), s, f, kind[2]); x += w + 34
            else:
                text(d, (x, y + dy), s, f, kind); x += w
        y += int(size * 1.18)
    return y


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def board(d, box, label, value, lab_col=GOLD, val_col=LED, size=150, edge=None):
    """Dark LED scoreboard panel."""
    x0, y0, x1, y1 = box
    d.rounded_rectangle((x0 + 10, y0 + 12, x1 + 10, y1 + 12), 26, fill=(196, 204, 216))
    d.rounded_rectangle(box, 26, fill=NAVY, outline=edge or NAVY, width=8)
    for yy in range(y0 + 18, y1 - 10, 9):
        d.line((x0 + 18, yy, x1 - 18, yy), fill=(20, 44, 80), width=1)
    text(d, ((x0 + x1) // 2, y0 + 48), label, M(28, 900), lab_col, "mm")
    text(d, ((x0 + x1) // 2, (y0 + y1) // 2 + 28), value, A(size), val_col, "mm")


def era(d, x, y, s, now=False, anchor="l"):
    pill(d, x, y, s, 30, fg=NAVY if now else WHITE, bgc=GOLD if now else MAVS, anchor=anchor)


def ladder(d, x0, y_top, y_bot, lo, hi, marks, lt, t0):
    """Vertical scoring ladder; marks = [(value, label, colour, start_time)]."""
    d.line((x0, y_top, x0, y_bot), fill=SILVER, width=8)
    for v in range(int(lo), int(hi) + 1, 5):
        y = y_bot - (v - lo) / (hi - lo) * (y_bot - y_top)
        d.line((x0 - 18, y, x0 + 18, y), fill=SILVER, width=4)
        text(d, (x0 - 32, y), str(v), M(26, 800), GREY, "rm")
    for mk in marks:
        v, lab, col, st = mk[:4]; off = mk[4] if len(mk) > 4 else 0
        if lt < st: continue
        k = ease((lt - st) / 0.5)
        y = y_bot - (lo + (v - lo) * k - lo) / (hi - lo) * (y_bot - y_top)
        d.ellipse((x0 - 20, y - 20, x0 + 20, y + 20), fill=col, outline=WHITE, width=5)
        d.line((x0 + 24, y, x0 + 70, y + off), fill=col, width=5)
        d.line((x0 + 70, y + off, x0 + 90, y + off), fill=col, width=5)
        pill(d, x0 + 96, int(y + off) - 30, f"{v:.1f}  {lab}", 34, fg=WHITE if col != GOLD else NAVY, bgc=col)


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        text(d, (W // 2, 260 + dy), "BEST OR WORST?", P(70), GREY, "mm")
        T = at("hook", "105.2") - 0.3
        if lt > T:
            o = slide(lt, T, 300)
            board(d, (110, 360 + o, W - 110, 760 + o), "POINTS PER GAME", "105.2", size=230)
        B = at("hook", "best") - 0.3
        if lt > B:
            x = 70 - slide(lt, B, 600)
            d.rounded_rectangle((x, 840, x + 450, 1180), 24, fill=MAVS)
            text(d, (x + 225, 900), "2003-04", M(34, 900), (190, 214, 255), "mm")
            text(d, (x + 225, 1020), "No. 1", A(130), WHITE, "mm")
            text(d, (x + 225, 1130), "BEST IN THE NBA", M(28, 900), WHITE, "mm")
        L = at("hook", "last.") - 0.5
        if lt > L:
            x = W - 520 + slide(lt, L, 600)
            d.rounded_rectangle((x, 840, x + 450, 1180), 24, fill=RED)
            text(d, (x + 225, 900), "2025-26", M(34, 900), (255, 210, 220), "mm")
            text(d, (x + 225, 1020), "No. 30", A(130), WHITE, "mm")
            text(d, (x + 225, 1130), "DEAD LAST", M(28, 900), WHITE, "mm")
            fk.stamp(img, "SAME NUMBER", W // 2, 1300, lt, L + 0.35, NAVY, 70, -5, fill=GOLD)

    elif sid == "then":
        era(d, 80, 200 + dy, "THEN · 2003-04")
        head(d, 290, [[("LEBRON'S ", INK)], [("ROOKIE ", INK), ("YEAR", ("chip", MAVS, WHITE))]], 100, dy)
        T1 = at("then", "93.4") - 0.3; T2 = at("then", "85.4") - 0.3
        if lt > T1:
            o = slide(lt, T1, 600)
            board(d, (70 - o, 600, W // 2 - 20 - o, 960), "AVERAGE TEAM", "93.4", size=150)
        if lt > T2:
            o = slide(lt, T2, 600)
            board(d, (W // 2 + 20 + o, 600, W - 70 + o, 960), "RAPTORS · LOWEST", "85.4", lab_col=(255, 150, 170), val_col=(255, 120, 140), size=150, edge=RED)
        if lt > T1 + 0.4:
            text(d, (W // 2, 1030), "points per team, per game", M(32, 800), GREY, "mm")
        if lt > T2 + 0.4:
            fk.stamp(img, "85 A NIGHT", W // 2, 1250, lt, T2 + 0.4, RED, 80, 5, fill=WHITE)

    elif sid == "mavs":
        era(d, 80, 200 + dy, "THEN · 2003-04")
        head(d, 290, [[("THE ", INK), ("CEILING", ("chip", MAVS, WHITE))]], 100, dy)
        T = at("mavs", "105.2") - 0.3; O = at("mavs", "ceiling") - 0.3
        ladder(d, 300, 520, 1330, 85, 110,
               [(85.4, "RAPTORS · LOW", RED, 0.2), (93.4, "AVERAGE", SILVER, 0.45), (105.2, "MAVERICKS · TOP", MAVS, T)], lt, 0)
        if lt > O:
            pill(d, W // 2, 1380, "No. 1 OFFENSE IN THE NBA", 40, fg=WHITE, bgc=NAVY, anchor="m")

    elif sid == "now":
        era(d, 80, 200 + dy, "NOW · 2025-26", now=True)
        head(d, 290, [[("THE NEW ", INK), ("FLOOR", ("chip", GOLD, NAVY))]], 100, dy)
        T = at("now", "105.9") - 0.3; X = at("now", "outscored") - 0.3
        if lt > T:
            o = slide(lt, T, 600)
            board(d, (70 + o, 470, W - 70 + o, 800), "NETS · LOWEST-SCORING TEAM", "105.9", size=180, edge=GOLD)
        if lt > X:
            k = ease((lt - X) / 0.6)
            for i, (lab, val, col, fg) in enumerate([("2025-26 WORST · NETS", 105.9, GOLD, NAVY), ("2003-04 BEST · MAVS", 105.2, MAVS, WHITE)]):
                y = 900 + i * 170
                text(d, (80, y), lab, M(30, 900), INK, "lm")
                bw = int((val - 95) / (107 - 95) * 820 * k)
                d.rounded_rectangle((80, y + 30, 80 + max(20, bw), y + 110), 14, fill=col)
                if k > 0.6: text(d, (80 + bw - 20, y + 70), f"{val:.1f}", A(60), fg, "rm")
            text(d, (W - 80, 1260), "bars start at 95", M(22, 700), GREY, "rm")
            fk.stamp(img, "WORST > BEST", W // 2, 1370, lt, X + 0.5, RED, 70, -5, fill=WHITE)

    elif sid == "top":
        era(d, 80, 200 + dy, "NOW · 2025-26", now=True)
        head(d, 290, [[("THE NEW ", INK), ("CEILING", ("chip", NAVY, GOLD))]], 100, dy)
        T = at("top", "122.1") - 0.3; S = at("top", "17") - 0.3
        ladder(d, 300, 520, 1330, 100, 125,
               [(105.2, "2004 MAVS · TOP", MAVS, 0.2, 50), (105.9, "2026 NETS · LOW", RED, 0.45, -50), (122.1, "NUGGETS · TOP", GOLD, T)], lt, 0)
        if lt > S:
            gap = round(122.1 - 105.2, 1)
            fk.stamp(img, f"+{gap}", 860, 760, lt, S, NAVY, 90, 6, fill=GOLD)

    elif sid == "lebron":
        m = load_cut(f"{HERE}/photos_{NAME}/_lbj_b_cut.png", 1000)
        nice_sticker(img, m, W - m.width + 140 + slide(lt, 0.05, 500), H - m.height - 300, MAVS); d = ImageDraw.Draw(img)
        head(d, 200, [[("BOTH ", INK), ("WORLDS", ("chip", GOLD, NAVY))]], 110, dy)
        text(d, (80, 380 + dy), "LeBron James", M(38, 800), GREY, "lm")
        R = at("lebron", "Rookie") - 0.3; F = at("lebron", "24th") - 0.3
        if lt > R:
            o = slide(lt, R, 600)
            d.rounded_rectangle((60 - o, 470, 480 - o, 760), 24, fill=MAVS)
            text(d, (270 - o, 525), "ROOKIE", M(32, 900), (190, 214, 255), "mm")
            text(d, (270 - o, 650), "2003-04", A(110), WHITE, "mm")
        if lt > F:
            o = slide(lt, F, 600)
            d.rounded_rectangle((60 - o, 810, 480 - o, 1100), 24, fill=NAVY)
            text(d, (270 - o, 865), "NOW", M(32, 900), GOLD, "mm")
            text(d, (270 - o, 990), "SEASON 24", A(96), LED, "mm")
        if lt > F + 0.3:
            text(d, (270, 1150), "photo: Lakers era", M(22, 700), GREY, "mm")

    elif sid == "take":
        y = 200 + dy
        d.rounded_rectangle((70, y + 12, W - 50, y + 572), 28, fill=(196, 204, 216))
        d.rounded_rectangle((60, y, W - 60, y + 560), 28, fill=NAVY)
        text(d, (110, y + 85), "THE TAKE:", P(84), GOLD, "lm")
        for i, ln in enumerate(["2004 DEFENSE WASN'T", "TOUGHER. OFFENSE", "GOT SMARTER."]):
            text(d, (110, y + 215 + i * 92), ln, P(64), WHITE, "lm")
        text(d, (110, y + 500), "Worst team, then vs now", M(30, 800), GOLD, "lm")
        T = at("take", "+20.5") - 0.3
        if lt > T:
            k = ease((lt - T) / 0.7)
            for j, (lab, val, col) in enumerate([("2003-04 RAPTORS", 85.4, RED), ("2025-26 NETS", 105.9, GOLD)]):
                yy = 880 + j * 170
                text(d, (80, yy), lab, M(30, 900), INK, "lm")
                bw = int(val / 110 * 880 * k)
                d.rounded_rectangle((80, yy + 30, 80 + max(20, bw), yy + 110), 14, fill=col)
                if k > 0.6: text(d, (80 + bw - 20, yy + 70), f"{val:.1f}", A(60), WHITE if col == RED else NAVY, "rm")
            diff = round(105.9 - 85.4, 1)
            fk.stamp(img, f"+{diff} A NIGHT", W // 2, 1300, lt, T + 0.4, NAVY, 70, -4, fill=GOLD)
        Mx = at("take", "math") - 0.4
        if lt > Mx:
            pill(d, W // 2, 1400, "NOT SOFTNESS. MATH.", 40, fg=WHITE, bgc=MAVS, anchor="m")

    elif sid == "outro":
        head(d, 220, [[("WHICH ERA", INK)], [("WOULD YOU", INK)], [("WATCH?", INK)]], 110, dy)
        if lt > 0.4:
            o = slide(lt, 0.4, 600)
            d.rounded_rectangle((70 - o, 680, 510 - o, 960), 26, fill=MAVS)
            text(d, (290 - o, 820), "2004", A(140), WHITE, "mm")
        if lt > 0.7:
            o = slide(lt, 0.7, 600)
            d.rounded_rectangle((570 + o, 680, W - 70 + o, 960), 26, fill=GOLD)
            text(d, (790 + o, 820), "NOW", A(140), NAVY, "mm")
        if lt > at("outro", "Tell") - 0.2:
            pill(d, W // 2, 1080, "TELL US BELOW", 52, fg=WHITE, bgc=NAVY, anchor="m")
            text(d, (W // 2, 1230), "Follow @sportssauce", M(32, 800), GREY, "mm")

    draw_credits(ImageDraw.Draw(img), sid)
