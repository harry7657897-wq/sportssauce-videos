"""Bills 34, Bears 28 (Sat Wk 15) — news reaction: pale ice-blue bg with faint diagonal hash lines, Bills royal blue lead +
red, Bears navy/orange for Chicago, Anton + Montserrat, 'REVENGE GAME' ticket card for DJ Moore (typography only),
14-0 -> 24-0 run tug-of-war bar, Allen 4+4 football rows, 8-W streak tiles ending in an L, 6-of-7 division title tiles, THE TAKE."""
import os, json as _json
import ss2
import ep_fake3 as fk
HERE = os.path.dirname(os.path.abspath(__file__))
BG = (234, 241, 250); INK = (12, 22, 44); RED = (198, 12, 48); BLUE = (0, 51, 141); WHITE = (255, 255, 255)
GREY = (96, 106, 124); NAVY = (11, 22, 42); ORANGE = (222, 82, 18); SOFT = (205, 218, 238); GOLD = (255, 196, 40)
ss2.set_theme(style="light", bg1=BG, bg2=BG, dots=(220, 230, 244), card=WHITE, acc=BLUE,
              neg=ORANGE, white=WHITE, grey=GREY, ink=INK, logo=BLUE, bar=BLUE, handle=BLUE,
              src=(110, 118, 134), credit_size=17, font_head=f"{HERE}/fonts/Anton.ttf", font_body=f"{HERE}/fonts/Montserrat.ttf", jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.22)
from ss2 import *
from cutouts import load_cut, nice_sticker as _ns
def nice_sticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return _ns(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); _ns(c, layer, x, y, shadow); img.paste(c, (0, 0), c)

NAME = "billsbears"
DATE = ""
JERSEY = ""
SPEED = 1.2
SOURCE = "Sources: AP · ESPN · NBC Sports/PFT · Yahoo Sports · CBS Sports"
fk.FOCUS.update({"allen_a": (0.5, 0.3), "allen_b": (0.5, 0.25), "allen_c": (0.5, 0.2)})
polaroid, stamp = fk.polaroid, fk.stamp
GAP = {"hook": 0.3, "score": 0.3, "moore": 0.3, "allen": 0.3, "caleb": 0.3, "clinch": 0.3, "take": 0.35}

SCENES = [
    ("hook",
     "The Bears traded D J Moore. On Saturday, he came back to haunt them.",
     "The Bears traded DJ Moore. On Saturday, he came back to haunt them."),
    ("score",
     "Chicago led fourteen to nothing. Then Buffalo scored twenty-four straight, and won thirty-four to twenty-eight.",
     "Chicago led 14 to 0. Then Buffalo scored 24 straight, and won 34 to 28."),
    ("moore",
     "Moore had six catches, one hundred thirteen yards and two touchdowns, including the go-ahead score.",
     "Moore had 6 catches, 113 yards and 2 touchdowns, including the go-ahead score."),
    ("allen",
     "Josh Allen threw for two hundred ninety-six yards and four touchdowns. That's back-to-back four-touchdown games.",
     "Josh Allen threw for 296 yards and 4 touchdowns. That's back-to-back four-touchdown games."),
    ("caleb",
     "Caleb Williams threw for a career-high three hundred ninety-one. Chicago's eight-game win streak is over.",
     "Caleb Williams threw for a career-high 391. Chicago's 8-game win streak is over."),
    ("clinch",
     "Buffalo is twelve and two: sixth AFC East title in seven years, eighth straight playoff trip.",
     "Buffalo is 12-2: sixth AFC East title in seven years, eighth straight playoff trip."),
    ("take",
     "The take: down seventeen, then down fourteen, and they won both. This team doesn't panic. Buffalo is the best team in the AFC.",
     "The take: down 17, then down 14, and they won both. This team doesn't panic. Buffalo is the best team in the AFC."),
    ("outro",
     "Can anyone stop Buffalo? Comment below, and follow Sports Sauce.",
     "Can anyone stop Buffalo? Comment below, and follow Sports Sauce."),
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


CUES = [("hook", "whoosh", 0.0), ("hook", "boom", at("hook", "traded")), ("hook", "boom", at("hook", "haunt")),
        ("score", "tick", at("score", "14")), ("score", "riser", at("score", "Then")), ("score", "boom", at("score", "24")), ("score", "boom", at("score", "34")),
        ("moore", "whoosh", 0.0), ("moore", "tick", at("moore", "6")), ("moore", "tick", at("moore", "113")), ("moore", "boom", at("moore", "2")), ("moore", "boom", at("moore", "go-ahead")),
        ("allen", "whoosh", 0.0), ("allen", "tick", at("allen", "296")), ("allen", "boom", at("allen", "4")), ("allen", "boom", at("allen", "back-to-back")),
        ("caleb", "tick", at("caleb", "391")), ("caleb", "boom", at("caleb", "over")),
        ("clinch", "tick", at("clinch", "12-2")), ("clinch", "boom", at("clinch", "sixth")), ("clinch", "tick", at("clinch", "eighth")),
        ("take", "boom", 0.15), ("take", "tick", at("take", "17")), ("take", "tick", at("take", "14")), ("take", "boom", at("take", "Buffalo")),
        ("outro", "tick", at("outro", "Comment"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["allen_b"], "score": [], "moore": [], "allen": ["allen_a"], "caleb": [],
                "clinch": [], "take": ["allen_c"], "outro": ["allen_b"]}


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


def hashes(d):
    for k in range(-H, W, 90):
        d.line((k, H, k + H, 0), fill=(226, 235, 247), width=3)


def title(d, y, lines, size, a=1.0, dy=0, x0=80):
    f = A(size)
    for line in lines:
        x = x0
        for s, kind in line:
            w = tw(d, s, f)
            if isinstance(kind, tuple) and kind[0] == "tag":
                # slanted tag box
                c = kind[1]; t0 = y + dy + int(size * 0.12); t1 = y + dy + int(size * 1.2)
                d.polygon([(x - 4, t1), (x + 12, t0), (x + w + 30, t0), (x + w + 14, t1)], fill=c)
                text(d, (x + 9, y + dy), s, f, WHITE); x += w + 44
            else:
                text(d, (x, y + dy), s, f, INK if kind == "ink" else kind); x += w
        y += int(size * 1.2)
    return y


def card(d, box, r=18, fill=WHITE, outline=INK, width=5, edge=None):
    d.rounded_rectangle((box[0] + 8, box[1] + 10, box[2] + 8, box[3] + 10), r, fill=SOFT)
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)
    if edge:  # coloured left edge
        d.rounded_rectangle((box[0], box[1], box[0] + 22, box[3]), r, fill=edge)
        d.rectangle((box[0] + 12, box[1] + width, box[0] + 22, box[3] - width), fill=edge)


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def football(d, cx, cy, s, fill):
    d.ellipse((cx - s, cy - int(s * 0.6), cx + s, cy + int(s * 0.6)), fill=fill)
    d.line((cx - s // 2, cy, cx + s // 2, cy), fill=WHITE, width=max(2, s // 10))
    for k in (-2, -1, 0, 1, 2):
        x = cx + k * s // 6
        d.line((x, cy - s // 6, x, cy + s // 6), fill=WHITE, width=max(2, s // 14))


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)
    hashes(d)

    if sid == "hook":
        title(d, 180, [[("THE BEARS", NAVY)], [("TRADED HIM.", ("tag", ORANGE))]], 130, a, dy)
        T = at("hook", "traded") - 0.25
        if lt > T:
            y = 560 + slide(lt, T, -160)
            # ticket-style card, typography only (Moore not in photo bank)
            card(d, (60, y, 640, y + 330), fill=NAVY, outline=NAVY)
            for k in range(6): d.ellipse((622, y + 25 + k * 52, 658, y + 61 + k * 52), fill=BG)
            text(d, (100, y + 60), "REVENGE GAME", M(30, 900), ORANGE, "lm")
            text(d, (100, y + 160), "DJ MOORE", A(110), WHITE, "lm")
            text(d, (100, y + 265), "Bears → Bills", M(34, 800), (170, 190, 230), "lm")
        Hn = at("hook", "haunt") - 0.25
        if lt > Hn:
            stamp(img, "HE HAUNTED THEM", 330, 1010, lt, Hn, RED, 56, -5, fill=WHITE); d = ImageDraw.Draw(img)
        m = cut("allen_b", 700)
        nice_sticker(img, m, W - m.width + 40 + slide(lt, 0.05, 500), H - m.height - 170, BLUE); d = ImageDraw.Draw(img)
        if lt > 0.6:
            pill(d, 70, 1130, "Bills 34 · Bears 28", 40, fg=WHITE, bgc=BLUE)

    elif sid == "score":
        title(d, 190, [[("DOWN ", "ink"), ("0-14", ("tag", ORANGE))], [("WON ", "ink"), ("34-28", ("tag", BLUE))]], 120, a, dy)
        # tug-of-war bar: Bears lead -> Bills run
        S = at("score", "14") - 0.3
        R = at("score", "24") - 0.3
        F = at("score", "34") - 0.3
        y = 560
        if lt > S:
            card(d, (60, y, W - 60, y + 360), fill=WHITE, outline=INK)
            text(d, (W // 2, y + 45), "EARLY: BEARS FIRST TWO DRIVES", M(26, 800), GREY, "mm")
            text(d, (180, y + 160), "CHI", M(40, 900), ORANGE, "mm"); text(d, (W - 180, y + 160), "BUF", M(40, 900), BLUE, "mm")
            punch(d, (360, y + 160), "14", 110, lt, S, ORANGE)
            text(d, (W - 360, y + 160), "0", A(110), (170, 176, 190), "mm")
            # run meter
            x0, x1, by = 110, W - 110, y + 280
            d.rounded_rectangle((x0, by - 22, x1, by + 22), 22, fill=(228, 232, 240))
            if lt > R:
                k = min(1.0, (lt - R) / 1.2)
                xe = x0 + int((x1 - x0) * k)
                d.rounded_rectangle((x0, by - 22, max(x0 + 44, xe), by + 22), 22, fill=BLUE)
                pts = int(24 * k)
                text(d, (W // 2, y + 225), f"BUFFALO RUN: {pts}-0", M(30, 900), BLUE, "mm")
        if lt > F:
            y2 = 1010 + slide(lt, F, 300)
            card(d, (60, y2, W - 60, y2 + 330), fill=BLUE, outline=BLUE)
            d.rectangle((60, y2 + 290, W - 60, y2 + 312), fill=RED)
            text(d, (W // 2, y2 + 50), "FINAL · ORCHARD PARK", M(28, 900), GOLD, "mm")
            text(d, (250, y2 + 115), "BILLS", M(40, 900), WHITE, "mm"); text(d, (W - 250, y2 + 115), "BEARS", M(40, 900), (255, 170, 120), "mm")
            punch(d, (250, y2 + 210), "34", 130, lt, F, WHITE)
            punch(d, (W - 250, y2 + 210), "28", 130, lt, F + 0.15, (190, 200, 225))
            text(d, (W // 2, y2 + 210), "–", A(100), (150, 165, 210), "mm")

    elif sid == "moore":
        title(d, 190, [[("VS. HIS ", "ink"), ("OLD TEAM", ("tag", NAVY))]], 120, a, dy)
        text(d, (80, 380), "DJ MOORE · traded by Chicago, now a Bill", M(32, 800), GREY, "lm")
        rows = [("CATCHES", "6", "6", BLUE), ("YARDS", "113", "113", BLUE), ("TOUCHDOWNS", "2", "2", RED)]
        for j, (lab, val, w, col) in enumerate(rows):
            st = at("moore", w) - 0.25
            if lt < st: continue
            y = 470 + j * 210
            x = 80 + slide(lt, st, -600)
            card(d, (x, y, x + W - 160, y + 180), fill=WHITE, outline=col, edge=col)
            text(d, (x + 60, y + 90), lab, M(36, 900), GREY, "lm")
            text(d, (x + W - 200, y + 90), val, A(120), col, "rm")
        G = at("moore", "go-ahead") - 0.25
        if lt > G:
            y = 1140 + slide(lt, G, 250)
            card(d, (80, y, W - 80, y + 230), fill=NAVY, outline=NAVY)
            text(d, (W // 2, y + 55), "THE GO-AHEAD TD · 4 YARDS", M(30, 900), ORANGE, "mm")
            punch(d, (W // 2, y + 150), "BUF 17 · CHI 14", 90, lt, G, WHITE)

    elif sid == "allen":
        title(d, 190, [[("ALLEN: ", "ink"), ("4 + 4", ("tag", BLUE))]], 130, a, dy)
        m = cut("allen_a", 880)
        nice_sticker(img, m, W - m.width + 70 + slide(lt, 0.05, 500), H - m.height - 160, RED); d = ImageDraw.Draw(img)
        Y = at("allen", "296") - 0.25
        if lt > Y:
            x = 70 - slide(lt, Y, 500)
            card(d, (x, 430, x + 500, 620), fill=WHITE, outline=BLUE, edge=BLUE)
            text(d, (x + 50, 480), "PASS YARDS", M(28, 900), GREY, "lm")
            text(d, (x + 50, 565), "296", A(100), BLUE, "lm")
        T4 = at("allen", "4") - 0.25
        B2 = at("allen", "back-to-back") - 0.25
        for row, (lab, st) in enumerate((("vs BEARS", T4), ("at PACKERS (week before)", B2))):
            if lt < st: continue
            y = 700 + row * 250
            card(d, (70, y, 590, y + 210), fill=WHITE if row == 0 else (245, 248, 253), outline=RED if row == 0 else BLUE)
            text(d, (100, y + 45), lab, M(26, 900), GREY, "lm")
            for k in range(4):
                if lt > st + k * 0.12:
                    football(d, 140 + k * 118, y + 135, 46, RED if row == 0 else BLUE)
        if lt > B2 + 0.5:
            pill(d, 70, 1240, "4 TDs · 2 straight games", 34, fg=WHITE, bgc=RED)

    elif sid == "caleb":
        title(d, 190, [[("CALEB'S BEST", NAVY)], [("WASN'T ENOUGH", ("tag", ORANGE))]], 112, a, dy)
        C = at("caleb", "391") - 0.25
        if lt > C:
            y = 500 + slide(lt, C, -200)
            card(d, (80, y, W - 80, y + 300), fill=NAVY, outline=NAVY)
            text(d, (W // 2, y + 50), "CALEB WILLIAMS · CAREER HIGH", M(28, 900), ORANGE, "mm")
            punch(d, (W // 2, y + 170), "391", 160, lt, C, WHITE)
            text(d, (W // 2, y + 262), "passing yards", M(28, 800), (170, 190, 230), "mm")
        S = at("caleb", "8-game") - 0.3
        if lt > S:
            text(d, (W // 2, 930), "BEARS' WIN STREAK", A(60), INK, "mm")
            for i in range(9):
                st = S + 0.1 + i * 0.1
                if lt < st: continue
                x = 62 + i * 108; y = 1000 + slide(lt, st, -60, 0.2)
                last = i == 8
                d.rounded_rectangle((x, y, x + 94, y + 130), 14, fill=RED if last else WHITE, outline=RED if last else NAVY, width=4)
                text(d, (x + 47, y + 65), "L" if last else "W", A(70), WHITE if last else NAVY, "mm")
            O = at("caleb", "over") - 0.25
            if lt > O:
                stamp(img, "STREAK OVER AT 8", W // 2, 1250, lt, O, RED, 58, -4, fill=WHITE); d = ImageDraw.Draw(img)

    elif sid == "clinch":
        title(d, 190, [[("AFC EAST: ", "ink"), ("CLINCHED", ("tag", BLUE))]], 116, a, dy)
        R = at("clinch", "12-2") - 0.25
        if lt > R:
            card(d, (80, 380, W - 80, 560), fill=WHITE, outline=BLUE, edge=BLUE)
            text(d, (140, 470), "RECORD", M(32, 900), GREY, "lm")
            punch(d, (W - 230, 470), "12-2", 110, lt, R, BLUE)
        S = at("clinch", "sixth") - 0.3
        if lt > S:
            text(d, (W // 2, 650), "DIVISION TITLES · LAST 7 SEASONS", M(30, 900), INK, "mm")
            for i in range(7):
                st = S + 0.15 + i * 0.12
                if lt < st: continue
                x = 75 + i * 135; y = 700 + slide(lt, st, -60, 0.2)
                won = i != 5
                d.rounded_rectangle((x, y, x + 115, y + 150), 16, fill=BLUE if won else WHITE, outline=BLUE, width=4)
                if won:
                    # simple trophy glyph
                    cx = x + 57
                    d.pieslice((cx - 30, y + 30, cx + 30, y + 95), 0, 180, fill=GOLD)
                    d.rectangle((cx - 30, y + 30, cx + 30, y + 62), fill=GOLD)
                    d.rectangle((cx - 6, y + 92, cx + 6, y + 112), fill=GOLD)
                    d.rectangle((cx - 22, y + 112, cx + 22, y + 124), fill=GOLD)
                else:
                    text(d, (x + 57, y + 75), "—", A(60), (180, 186, 200), "mm")
            if lt > S + 1.1:
                text(d, (W // 2, 905), "6 of 7", A(70), BLUE, "mm")
        E = at("clinch", "eighth") - 0.25
        if lt > E:
            y = 1010 + slide(lt, E, 250)
            card(d, (80, y, W - 80, y + 250), fill=RED, outline=RED)
            punch(d, (W // 2, y + 105), "8 STRAIGHT", 100, lt, E, WHITE)
            text(d, (W // 2, y + 195), "playoff trips", M(32, 800), WHITE, "mm")

    elif sid == "take":
        y = 190 + dy
        card(d, (60, y, W - 60, y + 640), fill=BLUE, outline=BLUE)
        d.rectangle((60, y + 600, W - 60, y + 620), fill=RED)
        text(d, (110, y + 80), "THE TAKE:", A(96), GOLD, "lm")
        f = A(62)
        lines = [("FELL WAY BEHIND. TWICE.", WHITE, 0.2),
                 ("DOWN 17 · DOWN 14 · WON BOTH.", (255, 200, 210), at("take", "17")),
                 ("THIS TEAM DOESN'T PANIC.", WHITE, at("take", "doesn't")),
                 ("BEST TEAM IN THE AFC.", GOLD, at("take", "Buffalo"))]
        for i, (ln, col, st) in enumerate(lines):
            if lt > st - 0.25:
                text(d, (110, y + 200 + i * 95), ln, f, col, "lm")
        m = cut("allen_c", 720)
        nice_sticker(img, m, W - m.width + 40 + slide(lt, 0.1, 500), H - m.height - 170, RED); d = ImageDraw.Draw(img)
        if lt > at("take", "17") - 0.3:
            pill(d, 70, 1000, "at GB: down 17 → won 40-37", 34, fg=WHITE, bgc=NAVY)
        if lt > at("take", "14") - 0.3:
            pill(d, 70, 1080, "vs CHI: down 14 → won 34-28", 34, fg=WHITE, bgc=ORANGE)

    elif sid == "outro":
        title(d, 190, [[("Can anyone", "ink")], [("stop Buffalo?", ("tag", BLUE))]], 116, a, dy)
        polaroid(img, v, "allen_b", W // 2, 860, 470, 530, -4, prog, back((lt - 0.1) / 0.35)); d = ImageDraw.Draw(img)
        pill(d, W // 2 - 230, 1180, "Next: at Denver · Dec. 25", 36, fg=WHITE, bgc=NAVY)
        if lt > at("outro", "Comment") - 0.2:
            text(d, (W // 2, 1290), "Comment below · Follow @sportssauce", M(32, 800), GREY, "mm")

    draw_credits(ImageDraw.Draw(img), sid)
