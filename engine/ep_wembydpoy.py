"""Wembanyama debate — 'best defender ever?' Debate format: light silver bg in Spurs black/silver + teal accent, THE TAKE card."""
import os, json as _json
import ss2
import ep_fake3 as fk
HERE = os.path.dirname(os.path.abspath(__file__))
BG = (241, 242, 244); INK = (16, 16, 18); TEAL = (0, 150, 143); SILVER = (196, 202, 208); WHITE = (255, 255, 255)
GREY = (104, 110, 118); SOFT = (220, 240, 238); RED = (214, 40, 57)
ss2.set_theme(style="light", bg1=BG, bg2=BG, dots=(214, 218, 223), card=WHITE, acc=TEAL,
              neg=RED, white=WHITE, grey=GREY, ink=INK, logo=INK, bar=TEAL, handle=TEAL,
              src=(120, 126, 134), credit_size=17, font_head=f"{HERE}/fonts/Anton.ttf", font_body=f"{HERE}/fonts/Montserrat.ttf",
              jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.22)
from ss2 import *
from cutouts import load_cut, nice_sticker as _ns
def nice_sticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return _ns(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); _ns(c, layer, x, y, shadow); img.paste(c, (0, 0), c)

NAME = "wembydpoy"
DATE = ""
JERSEY = ""
SPEED = 1.2
SOURCE = "Sources: ESPN · NBC Sports · theScore · NBA.com · StatMuse · CBS Sports"
fk.FOCUS.update({"w_cup": (0.5, 0.3)})
polaroid, stamp, count = fk.polaroid, fk.stamp, fk.count
GAP = {"hook": 0.3, "unan": 0.25, "young": 0.25, "blocks": 0.3, "spurs": 0.25, "against": 0.3, "take": 0.35}

SCENES = [
    ("hook",
     "Is Victor Wembanyama already the best defender in the N B A? Maybe ever?",
     "Is Victor Wembanyama already the best defender in the NBA? Maybe ever?"),
    ("unan",
     "Last season he became the first unanimous Defensive Player of the Year in history. All one hundred voters put him first.",
     "Last season he became the first unanimous Defensive Player of the Year in history. All 100 voters put him first."),
    ("young",
     "He was twenty-two. That made him the youngest winner ever.",
     "He was 22. That made him the youngest winner ever."),
    ("blocks",
     "He led the league with three point one blocks a game, and one hundred ninety-seven total.",
     "He led the league with 3.1 blocks a game, and 197 total."),
    ("spurs",
     "He's only the fourth Spur to win it, after Alvin Robertson, David Robinson and Kawhi Leonard.",
     "He's only the fourth Spur to win it, after Alvin Robertson, David Robinson and Kawhi Leonard."),
    ("against",
     "The case against? He has one. Dikembe Mutombo, Ben Wallace and Rudy Gobert have four each.",
     "The case against? He has one. Dikembe Mutombo, Ben Wallace and Rudy Gobert have 4 each."),
    ("take",
     "The take: he won't just tie that record. He'll break it. One down, at twenty-two, with nobody even close.",
     "The take: he won't just tie that record. He'll break it. One down, at 22, with nobody even close."),
    ("outro",
     "So, greatest defender ever, or too soon? Comment below, and follow Sports Sauce.",
     "So, greatest defender ever, or too soon? Comment below, and follow Sports Sauce."),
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


CUES = [("hook", "tick", at("hook", "best")), ("hook", "boom", at("hook", "ever")),
        ("unan", "whoosh", 0.0), ("unan", "boom", at("unan", "unanimous")), ("unan", "tick", at("unan", "100")),
        ("young", "boom", at("young", "22")), ("young", "tick", at("young", "youngest")),
        ("blocks", "riser", 0.0), ("blocks", "boom", at("blocks", "3.1")), ("blocks", "tick", at("blocks", "197")),
        ("spurs", "tick", at("spurs", "Robertson")), ("spurs", "tick", at("spurs", "Robinson")), ("spurs", "tick", at("spurs", "Kawhi")),
        ("against", "whoosh", 0.0), ("against", "boom", at("against", "one.")), ("against", "boom", at("against", "4")),
        ("take", "boom", 0.15), ("take", "tick", at("take", "break")), ("take", "crowd", at("take", "nobody") - 0.2),
        ("outro", "tick", at("outro", "greatest"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["w_cup"], "unan": ["w_close"], "young": [], "blocks": ["w_cup"], "spurs": [],
                "against": [], "take": ["w_close"], "outro": ["w_cup"]}


def credit_line(sid): return ""


def draw_credits(d, sid):
    names = []
    for s in SCENE_PHOTOS.get(sid, []):
        c = PHOTO_CREDITS.get(s)
        if c and c not in names: names.append(c)
    if not names: return
    text(d, (W // 2, H - 100), "Photos: " + " · ".join(names) + ", via Wikimedia Commons", M(17, 600), ss2.TH["src"], "mm")


def cut(slot, height):
    return load_cut(f"{HERE}/photos_{NAME}/_{slot}_cut2.png", height)


def title(d, y, lines, size, a=1.0, dy=0):
    f = A(size)
    for line in lines:
        x = 80
        for s, kind in line:
            w = tw(d, s, f)
            if isinstance(kind, tuple) and kind[0] == "box":
                d.rectangle((x - 8, y + dy + int(size * 0.1), x + w + 16, y + dy + int(size * 1.22)), fill=kind[1])
                text(d, (x + 4, y + dy), s, f, WHITE); x += w + 30
            else:
                text(d, (x, y + dy), s, f, INK if kind == "ink" else kind); x += w
        y += int(size * 1.2)
    return y


def card(d, box, r=26, fill=WHITE, outline=INK, width=5):
    d.rounded_rectangle((box[0] + 10, box[1] + 12, box[2] + 10, box[3] + 12), r, fill=(206, 210, 216))
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        title(d, 220, [[("BEST ", "ink"), ("DEFENDER", ("box", TEAL))]], 128, a, dy)
        title(d, 380, [[("IN THE NBA?", "ink")]], 128, a, dy)
        m = cut("w_cup", 900)
        nice_sticker(img, m, W - m.width + 20 + slide(lt, 0.05, 500), 1500 - m.height, TEAL); d = ImageDraw.Draw(img)
        E = at("hook", "ever") - 0.15
        if lt > E:
            stamp(img, "...EVER?", 300, 820, lt, E, RED, 92, -8, fill=WHITE); d = ImageDraw.Draw(img)
        if lt > 0.4:
            pill(d, 70, 1380, "Victor Wembanyama", 38, fg=WHITE, bgc=INK)

    elif sid == "unan":
        title(d, 220, [[("Last ", "ink"), ("season.", ("box", INK))]], 110, a, dy)
        m = cut("w_close", 760)
        nice_sticker(img, m, W - m.width + 90, 1500 - m.height, TEAL); d = ImageDraw.Draw(img)
        S = at("unan", "unanimous") - 0.3
        if lt > S:
            x0 = 60 - slide(lt, S, 600)
            card(d, (x0, 470, x0 + 640, 760), outline=TEAL, width=7)
            text(d, (x0 + 36, 530), "DEFENSIVE PLAYER OF THE YEAR", M(25, 900), GREY, "lm")
            text(d, (x0 + 36, 640), "1ST UNANIMOUS", A(84), TEAL, "lm")
            text(d, (x0 + 36, 720), "since the award began (1982-83)", M(26, 700), GREY, "lm")
        V = at("unan", "100") - 0.3
        if lt > V:
            x0 = 60 - slide(lt, V, 600)
            card(d, (x0, 820, x0 + 520, 1120), fill=INK, outline=INK)
            text(d, (x0 + 36, 880), "FIRST-PLACE VOTES", M(26, 900), SILVER, "lm")
            text(d, (x0 + 36, 1010), f"{count(lt, V, 0.8, 100)}/100", A(130), WHITE, "lm")

    elif sid == "young":
        title(d, 220, [[("And he was…", "ink")]], 110, a, dy)
        Y = at("young", "22") - 0.25
        if lt > Y:
            card(d, (60, 450, W - 60, 1000), fill=WHITE, outline=INK, width=6)
            text(d, (W // 2, 520), "AGE WHEN HE WON", M(32, 900), GREY, "mm")
            punch(d, (W // 2, 760), "22", 330, lt, Y, INK)
        Z = at("young", "youngest") - 0.2
        if lt > Z:
            stamp(img, "YOUNGEST EVER", W // 2, 1150, lt, Z, TEAL, 84, -5, fill=WHITE)

    elif sid == "blocks":
        title(d, 220, [[("The ", "ink"), ("blocks.", ("box", TEAL))]], 110, a, dy)
        m = cut("w_cup", 940)
        nice_sticker(img, m, -60 - slide(lt, 0.05, 500), 1500 - m.height, INK); d = ImageDraw.Draw(img)
        rows = [("BLOCKS PER GAME", "3.1", TEAL, at("blocks", "3.1") - 0.3), ("TOTAL BLOCKS", "197", INK, at("blocks", "197") - 0.3)]
        for i, (lab, val, col, st) in enumerate(rows):
            if lt < st: continue
            y = 500 + i * 300; x0 = W - 480 + slide(lt, st, 500)
            card(d, (x0, y, x0 + 420, y + 250), outline=col)
            text(d, (x0 + 34, y + 55), lab, M(27, 900), GREY, "lm")
            if val == "197": text(d, (x0 + 34, y + 160), str(count(lt, st, 0.5, 197)), A(130), col, "lm")
            else: punch(d, (x0 + 34, y + 160), val, 130, lt, st, col, anchor="lm")
        if lt > at("blocks", "197"):
            pill(d, W - 470, 1150, "No. 1 in the NBA · 2025-26", 32, fg=WHITE, bgc=TEAL)

    elif sid == "spurs":
        title(d, 220, [[("Spurs ", "ink"), ("DPOYs", ("box", INK))]], 110, a, dy)
        rows = [("1", "ALVIN ROBERTSON", "Spurs DPOY", at("spurs", "Robertson") - 0.3),
                ("2", "DAVID ROBINSON", "Spurs DPOY", at("spurs", "Robinson") - 0.3),
                ("3", "KAWHI LEONARD", "Won it twice", at("spurs", "Kawhi") - 0.3),
                ("4", "VICTOR WEMBANYAMA", "2025-26", at("spurs", "fourth") - 0.2)]
        order = [3, 0, 1, 2]
        for j, i in enumerate(order):
            n, who, yr, st = rows[i]
            if lt < st: continue
            y = 460 + i * 215; x0 = 60 - slide(lt, st, 600)
            hl = i == 3
            card(d, (x0, y, x0 + W - 120, y + 180), fill=TEAL if hl else WHITE, outline=TEAL if hl else INK)
            d.ellipse((x0 + 26, y + 40, x0 + 126, y + 140), fill=WHITE if hl else INK)
            text(d, (x0 + 76, y + 92), n, A(60), TEAL if hl else WHITE, "mm")
            text(d, (x0 + 160, y + 68), who, M(36, 900), WHITE if hl else INK, "lm")
            text(d, (x0 + 160, y + 125), yr, M(30, 700), WHITE if hl else GREY, "lm")

    elif sid == "against":
        title(d, 220, [[("The case ", "ink"), ("against.", ("box", RED))]], 110, a, dy)
        O = at("against", "one.") - 0.3
        if lt > O:
            card(d, (60, 450, W - 60, 680), fill=SOFT, outline=TEAL)
            text(d, (100, 515), "WEMBY'S DPOY AWARDS", M(28, 900), GREY, "lm")
            punch(d, (100, 610), "1", 120, lt, O, TEAL, anchor="lm")
        F = at("against", "Mutombo") - 0.3
        if lt > F:
            card(d, (60, 740, W - 60, 1240), fill=WHITE, outline=INK)
            text(d, (100, 800), "MOST EVER (RECORD)", M(28, 900), GREY, "lm")
            for i, nm in enumerate(["DIKEMBE MUTOMBO", "BEN WALLACE", "RUDY GOBERT"]):
                st = at("against", nm.split()[1].title()) - 0.3 if i else F
                if lt < st: continue
                yy = 890 + i * 110
                text(d, (100, yy), nm, M(40, 900), INK, "lm")
                F4 = at("against", "4") - 0.3
                if lt > F4: punch(d, (W - 110, yy), "4", 90, lt, F4, RED, anchor="rm")

    elif sid == "take":
        m = cut("w_close", 700)
        nice_sticker(img, m, W - m.width + 100, 1500 - m.height, TEAL); d = ImageDraw.Draw(img)
        y = 220 + dy
        card(d, (60, y, W - 60, y + 560), fill=INK, outline=INK)
        text(d, (110, y + 80), "THE TAKE:", A(96), TEAL, "lm")
        f = A(80)
        for i, ln in enumerate(["HE WON'T JUST TIE", "THE RECORD.", "HE'LL BREAK IT."]):
            col = WHITE if i < 2 else (120, 230, 220)
            if i == 2 and lt < at("take", "break") - 0.2: continue
            text(d, (110, y + 210 + i * 100), ln, f, col, "lm")
        rows = [("1 DPOY AT 22", at("take", "One") - 0.2), ("RECORD: 4", at("take", "One") + 0.4), ("5 = NO. 1 EVER", at("take", "nobody") - 0.1)]
        for i, (s, t0) in enumerate(rows):
            if lt < t0: continue
            pill(d, 70 - slide(lt, t0, 300), 860 + i * 120, s, 44, fg=INK if i < 2 else WHITE, bgc=SILVER if i < 2 else TEAL)

    elif sid == "outro":
        title(d, 220, [[("Greatest ", "ink"), ("ever", ("box", TEAL))], [("or too soon?", "ink")]], 110, a, dy)
        polaroid(img, v, "w_cup", W // 2, 860, 520, 600, -4, prog, back((lt - 0.1) / 0.35)); d = ImageDraw.Draw(img)
        if lt > 0.6:
            pill(d, 300, 1260, "GREATEST", 48, fg=WHITE, bgc=TEAL, anchor="m")
            pill(d, 780, 1260, "TOO SOON", 48, fg=WHITE, bgc=INK, anchor="m")
        if lt > at("outro", "Comment") - 0.2:
            text(d, (W // 2, 1400), "Comment below · Follow @sportssauce", M(32, 800), GREY, "mm")

    draw_credits(ImageDraw.Draw(img), sid)
