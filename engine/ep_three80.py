"""NBA then vs now — the 3-point line in 1979-80 vs today.
Then-vs-now format (own look): light off-white paper, RETRO 1980 orange/brown vs MODERN electric blue, Anton,
3-point-arc court motif, ball-dot counters, THEN|NOW split cards, Klay polaroid, Curry cut-out, blue THE TAKE card. AI voice."""
import os, json as _json
import ss2
import ep_fake3 as fk
HERE = os.path.dirname(os.path.abspath(__file__))
BG = (246, 242, 233); INK = (22, 20, 30); RETRO = (226, 104, 28); BROWN = (110, 62, 32); TAN = (240, 214, 170)
BLUE = (22, 86, 226); CYAN = (110, 220, 255); WHITE = (255, 255, 255); GREY = (130, 126, 120); PALE = (222, 216, 204)
ss2.set_theme(style="light", bg1=BG, bg2=BG, dots=(232, 226, 212), card=WHITE, acc=BLUE,
              neg=RETRO, white=WHITE, grey=GREY, ink=INK, logo=INK, bar=RETRO, handle=BLUE,
              src=(120, 116, 110), credit_size=17, font_head=f"{HERE}/fonts/Anton.ttf", font_body=f"{HERE}/fonts/Montserrat.ttf",
              jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.22)
from ss2 import *
from cutouts import load_cut, nice_sticker as _ns
def nice_sticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return _ns(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); _ns(c, layer, x, y, shadow); img.paste(c, (0, 0), c)

NAME = "three80"
DATE = ""
JERSEY = ""
SPEED = 1.3
SOURCE = "Sources: Basketball-Reference · NBA.com · StatMuse · RG.org"
polaroid, stamp = fk.polaroid, fk.stamp
GAP = {"hook": 0.3, "then": 0.3, "lakers": 0.3, "now": 0.3, "klay": 0.3, "curry": 0.3, "take": 0.35}

SCENES = [
    ("hook",
     "In nineteen eighty, the Atlanta Hawks made thirteen threes. Not in a game. All season.",
     "In 1980, the Atlanta Hawks made 13 threes. Not in a game. All season."),
    ("then",
     "It was the N B A's first year with a three-point line. Teams took two point eight a game. Made zero point eight.",
     "It was the NBA's first year with a three-point line. Teams took 2.8 a game. Made 0.8."),
    ("lakers",
     "Even the champs ignored it. Magic's Lakers made twenty all year, and won the title.",
     "Even the champs ignored it. Magic's Lakers made 20 all year, and won the title."),
    ("now",
     "Last season? Thirty-seven attempts and thirteen point three makes a game. A full nineteen eighty Hawks season, every night.",
     "Last season? 37 attempts and 13.3 makes a game. A full 1980 Hawks season, every night."),
    ("klay",
     "Klay Thompson made fourteen in one game in twenty eighteen. One more than those Hawks all year.",
     "Klay Thompson made 14 in one game in 2018. One more than those Hawks all year."),
    ("curry",
     "Steph Curry made four hundred two in one season. More than double nineteen eighty's best team, the Clippers, with one seventy-seven.",
     "Steph Curry made 402 in one season. More than double 1980's best team, the Clippers, with 177."),
    ("take",
     "The take: the three isn't a weapon anymore. It is the offense. Three in a hundred shots in nineteen eighty. About two in five now. Nobody wins a title the old way again.",
     "The take: the three isn't a weapon anymore. It IS the offense. 3 in 100 shots in 1980. About 2 in 5 now. Nobody wins a title the old way again."),
    ("outro",
     "Good for the game, or ruining it? Tell us below, and follow Sports Sauce.",
     "Good for the game, or ruining it? Tell us below, and follow Sports Sauce."),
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


CUES = [("hook", "whoosh", 0.0), ("hook", "boom", at("hook", "13")), ("hook", "tick", at("hook", "Not")),
        ("hook", "boom", at("hook", "season")),
        ("then", "tick", at("then", "2.8")), ("then", "tick", at("then", "0.8")),
        ("lakers", "tick", at("lakers", "20")), ("lakers", "crowd", at("lakers", "title") - 0.1),
        ("now", "riser", at("now", "37") - 0.7), ("now", "boom", at("now", "37")), ("now", "boom", at("now", "13.3")),
        ("now", "tick", at("now", "every")),
        ("klay", "whoosh", 0.0), ("klay", "boom", at("klay", "14")), ("klay", "tick", at("klay", "One")),
        ("curry", "whoosh", 0.0), ("curry", "boom", at("curry", "402")), ("curry", "tick", at("curry", "177")),
        ("take", "boom", 0.15), ("take", "tick", at("take", "100")), ("take", "boom", at("take", "about")),
        ("outro", "tick", at("outro", "Tell"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"klay": ["k_gsw"], "curry": ["curry"]}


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
    d.rounded_rectangle((box[0] + 12, box[1] + 12, box[2] + 12, box[3] + 12), r, fill=(226, 218, 200))
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def ball(d, cx, cy, r, col=RETRO, line=INK):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col, outline=line, width=max(2, r // 10))
    w = max(2, r // 12)
    d.line((cx - r, cy, cx + r, cy), fill=line, width=w)
    d.line((cx, cy - r, cx, cy + r), fill=line, width=w)


def arc_court(d, cx, cy, r, col, width=10, prog=1.0):
    """Half-court 3-point arc motif (top view): baseline, corner lines, arc."""
    d.line((cx - r - 120, cy, cx + r + 120, cy), fill=col, width=width)
    d.line((cx - r, cy, cx - r, cy - int(r * 0.35)), fill=col, width=width)
    d.line((cx + r, cy, cx + r, cy - int(r * 0.35)), fill=col, width=width)
    sweep = 180 * max(0.0, min(1.0, prog))
    d.arc((cx - r, cy - int(r * 0.35) - r, cx + r, cy - int(r * 0.35) + r), 180, 180 + sweep, fill=col, width=width)
    d.ellipse((cx - 22, cy - 60, cx + 22, cy - 16), outline=col, width=6)


def era_tag(d, x, y, s, then=True):
    pill(d, x, y, s, 32, fg=WHITE if not then else INK, bgc=TAN if then else BLUE)


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        era_tag(d, 80, 200 + dy, "1979-80 · ATLANTA HAWKS", True)
        T = at("hook", "13") - 0.3
        if lt > T:
            punch(d, (W // 2, 640), "13", 520, lt, T, RETRO)
            text(d, (W // 2, 930), "THREES MADE", A(110), INK, "mm")
        N = at("hook", "Not") - 0.2
        if lt > N:
            text(d, (W // 2, 1060), "not in a game...", M(44, 800), GREY, "mm")
        S = at("hook", "season") - 0.35
        stamp(img, "ALL SEASON", W // 2, 1250, lt, S, BLUE, 120, -6, fill=WHITE)

    elif sid == "then":
        title(d, 200, [[("YEAR ", "ink"), ("ONE", ("box", RETRO))], [("OF THE 3", "ink")]], 125, dy)
        arc_court(d, W // 2, 980, 300, BROWN, 10, ease(lt / 1.2))
        text(d, (W // 2, 1015), "1979-80 · first NBA season with the line", M(30, 800), GREY, "mm")
        T1 = at("then", "2.8") - 0.3; T2 = at("then", "0.8") - 0.3
        if lt > T1:
            x0 = 60 - slide(lt, T1, 600)
            card(d, (x0, 1070, x0 + 460, 1400), fill=WHITE, outline=BROWN)
            text(d, (x0 + 230, 1120), "3PA PER TEAM GAME", M(28, 900), BROWN, "mm")
            text(d, (x0 + 230, 1255), "2.8", A(170), RETRO, "mm")
        if lt > T2:
            x0 = W - 520 + slide(lt, T2, 600)
            card(d, (x0, 1070, x0 + 460, 1400), fill=TAN, outline=BROWN)
            text(d, (x0 + 230, 1120), "3PM PER TEAM GAME", M(28, 900), BROWN, "mm")
            text(d, (x0 + 230, 1255), "0.8", A(170), BROWN, "mm")

    elif sid == "lakers":
        title(d, 200, [[("THE ", "ink"), ("CHAMPS", ("box", BROWN))], [("DIDN'T CARE", "ink")]], 125, dy)
        text(d, (80, 545), "1979-80 Lakers · Magic's rookie year", M(36, 800), GREY, "lm")
        T = at("lakers", "20") - 0.3
        if lt > T:
            card(d, (60, 590, W - 60, 1110), fill=WHITE, outline=PALE)
            text(d, (W // 2, 640), "3-POINTERS MADE · WHOLE SEASON", M(30, 900), BROWN, "mm")
            n = min(20, int(20 * ease((lt - T) / 0.8)) + 1)
            for i in range(n):
                r_, c_ = divmod(i, 5)
                ball(d, 230 + c_ * 155, 730 + r_ * 100, 38)
            text(d, (W // 2, 1150), "", M(10), INK, "mm")
        if lt > T + 0.3:
            punch(d, (W // 2, 1235), "20", 170, lt, T + 0.3, RETRO)
        C = at("lakers", "title") - 0.3
        if lt > C:
            pill(d, W // 2, 1340, "🏆 1980 NBA CHAMPIONS".replace("🏆 ", ""), 46, fg=WHITE, bgc=BROWN, anchor="m")

    elif sid == "now":
        title(d, 200, [[("THEN ", BROWN), ("VS", ("box", BLUE)), (" NOW", "ink")]], 140, dy)
        T1 = at("now", "37") - 0.3; T2 = at("now", "13.3") - 0.3
        rows = [("3PA PER TEAM GAME", 2.8, 37.0, T1), ("3PM PER TEAM GAME", 0.8, 13.3, T2)]
        for i, (lab, a0, b0, t0) in enumerate(rows):
            y0 = 470 + i * 420
            if lt < t0 - 0.4: continue
            text(d, (W // 2, y0), lab, M(32, 900), GREY, "mm")
            card(d, (60, y0 + 40, W // 2 - 20, y0 + 360), fill=TAN, outline=BROWN)
            pill(d, (60 + W // 2 - 20) // 2, y0 + 65, "1979-80", 28, fg=WHITE, bgc=BROWN, anchor="m")
            text(d, ((60 + W // 2 - 20) // 2, y0 + 235), f"{a0:.1f}", A(140), BROWN, "mm")
            if lt > t0:
                o = slide(lt, t0, 500)
                card(d, (W // 2 + 20 + o, y0 + 40, W - 60 + o, y0 + 360), fill=BLUE, outline=BLUE)
                cx = (W // 2 + 20 + W - 60) // 2 + o
                pill(d, cx, y0 + 65, "2025-26", 28, fg=BLUE, bgc=CYAN, anchor="m")
                k = ease((lt - t0) / 0.7); val = a0 + (b0 - a0) * k
                text(d, (cx, y0 + 235), f"{val:.1f}", A(140), WHITE, "mm")
                d.polygon([(W // 2 - 24, y0 + 175), (W // 2 + 28, y0 + 205), (W // 2 - 24, y0 + 235)], fill=RETRO)
        E = at("now", "every") - 0.3
        if lt > E:
            pill(d, W // 2, 1340, "= A FULL 1980 HAWKS SEASON, NIGHTLY", 38, fg=WHITE, bgc=RETRO, anchor="m")

    elif sid == "klay":
        polaroid(img, v, "k_gsw", 330, 760, 460, 560, 4, prog, ease(lt / 0.3)); d = ImageDraw.Draw(img)
        text(d, (330, 1135), "Klay Thompson · 2018 Warriors", M(26, 800), GREY, "mm")
        title(d, 200, [], 100, dy)
        T = at("klay", "14") - 0.3
        if lt > T:
            x0 = 640 + slide(lt, T, 500)
            text(d, (x0 + 180, 470), "ONE GAME", M(34, 900), BLUE, "mm")
            punch(d, (x0 + 180, 650), "14", 300, lt, T, BLUE)
            text(d, (x0 + 180, 820), "NBA RECORD", M(28, 900), INK, "mm")
        O = at("klay", "One") - 0.3
        if lt > O:
            card(d, (60, 1200, W - 60, 1440), fill=WHITE, outline=PALE)
            mx = 15
            for i, (lab, n, col) in enumerate([("KLAY · 1 GAME", 14, BLUE), ("1980 HAWKS · SEASON", 13, RETRO)]):
                y = 1250 + i * 100; k = ease((lt - O - i * 0.2) / 0.5)
                text(d, (90, y + 20), lab, M(26, 900), INK, "lm")
                bw = int(520 * n / mx * k)
                d.rounded_rectangle((470, y, 470 + max(10, bw), y + 44), 10, fill=col)
                text(d, (480 + bw + 10, y + 22), str(n), A(46), col, "lm")

    elif sid == "curry":
        m = cut("curry", 980)
        nice_sticker(img, m, W - m.width + 160 + slide(lt, 0.05, 500), H - m.height - 330, BLUE); d = ImageDraw.Draw(img)
        title(d, 200, [[("ONE ", "ink"), ("MAN", ("box", BLUE))], [("VS 1980", "ink")]], 125, dy)
        T = at("curry", "402") - 0.3
        if lt > T:
            x0 = 60 - slide(lt, T, 600)
            card(d, (x0, 530, x0 + 500, 850), fill=BLUE, outline=BLUE)
            text(d, (x0 + 30, 580), "CURRY · 2015-16", M(28, 900), CYAN, "lm")
            text(d, (x0 + 30, 710), str(int(402 * ease((lt - T) / 0.7))), A(150), WHITE, "lm")
            text(d, (x0 + 30, 815), "threes · still the record", M(26, 800), WHITE, "lm")
        C = at("curry", "177") - 0.3
        if lt > C:
            x0 = 60 - slide(lt, C, 600)
            card(d, (x0, 900, x0 + 500, 1220), fill=TAN, outline=BROWN)
            text(d, (x0 + 30, 950), "BEST TEAM · 1979-80", M(28, 900), BROWN, "lm")
            text(d, (x0 + 30, 1080), "177", A(150), BROWN, "lm")
            text(d, (x0 + 30, 1185), "San Diego Clippers", M(26, 800), BROWN, "lm")
        if lt > C + 0.25:
            stamp(img, "2.3x", 330, 1340, lt, C + 0.25, RETRO, 90, -6, fill=WHITE)

    elif sid == "take":
        y = 200 + dy
        card(d, (60, y, W - 60, y + 560), fill=BLUE, outline=BLUE)
        text(d, (110, y + 85), "THE TAKE:", A(100), CYAN, "lm")
        for i, ln in enumerate(["THE 3 ISN'T A WEAPON.", "IT IS THE OFFENSE."]):
            text(d, (110, y + 225 + i * 105), ln, A(80), WHITE, "lm")
        text(d, (110, y + 475), "Share of all shots that were threes", M(30, 800), CYAN, "lm")
        T1 = at("take", "100") - 0.3; T2 = at("take", "about") - 0.3
        # 100-dot grids: then 3/100, now ~2/5 (41.5%)
        for j, (lab, n, col, t0) in enumerate([("1979-80", 3, RETRO, T1), ("2025-26", 41, BLUE, T2)]):
            if lt < t0: continue
            x0 = 90 + j * 480; y0 = 860
            text(d, (x0 + 200, y0), lab, M(32, 900), col, "mm")
            k = ease((lt - t0) / 0.8)
            for i in range(100):
                r_, c_ = divmod(i, 10)
                fill = col if i < int(n * k + 0.5) else (222, 216, 204)
                d.ellipse((x0 + 20 + c_ * 38, y0 + 40 + r_ * 38, x0 + 46 + c_ * 38, y0 + 66 + r_ * 38), fill=fill)
            text(d, (x0 + 200, y0 + 450), "3 in 100" if j == 0 else "about 2 in 5", A(56), col, "mm")
        G = at("take", "title") - 0.4
        if lt > G:
            pill(d, W // 2, 1420, "NO TITLE THE OLD WAY AGAIN", 40, fg=WHITE, bgc=INK, anchor="m")

    elif sid == "outro":
        title(d, 200, [[("GOOD FOR THE", "ink")], [("GAME", ("box", BLUE)), ("OR ", "ink"), ("RUINING", ("box", RETRO))], [("IT?", "ink")]], 120, dy)
        arc_court(d, W // 2, 1180, 300, BLUE, 10, ease(lt / 1.0))
        if lt > at("outro", "Tell") - 0.2:
            pill(d, W // 2, 1260, "TELL US BELOW", 52, fg=WHITE, bgc=BLUE, anchor="m")
            text(d, (W // 2, 1410), "Follow @sportssauce", M(32, 800), GREY, "mm")

    draw_credits(ImageDraw.Draw(img), sid)
