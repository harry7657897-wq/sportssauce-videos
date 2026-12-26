"""LeBron James 380 assists from passing Chris Paul for No. 2 all-time — milestone countdown.
Look: deep midnight-black w/ Sixers royal-blue glow, gold Anton numbers, Sixers red accent.
Distinct elements: horizontal assist 'bar race' w/ gap bracket, passed-stamp cards, APG speedometer,
59-tile games grid vs games left, 6.5 vs 7.5 pace bars, Stockton 'untouchable' stamp."""
import os, math, json as _json
import ss2
HERE = os.path.dirname(os.path.abspath(__file__))
BG1 = (10, 24, 72); BG2 = (1, 3, 14); GOLD = (255, 198, 40); WHITE = (246, 246, 250)
GREY = (150, 162, 192); CARD = (20, 36, 92); RED = (237, 23, 76); BLUE = (0, 107, 182); INK = (6, 10, 24)
ss2.set_theme(bg1=BG1, bg2=BG2, card=CARD, acc=GOLD, neg=RED, white=WHITE, grey=GREY, ink=INK,
              bar=RED, handle=GOLD, src=(125, 140, 175), credit_size=17, jersey_alpha=10,
              music="lofi", music_level=0.13, sfx_level=0.22)
from ss2 import *
from PIL import ImageFilter
from cutouts import load_cut, nice_sticker

NAME = "lbjast"
DATE = ""
JERSEY = ""
SPEED = 1.25
SOURCE = "Sources: NBA.com · TSN/AP · SI · theScore · Heavy · NBC Sports"

SCENES = [
    ("hook",
     "LeBron James is three hundred eighty assists from passing Chris Paul for number two all-time. Yes, the NBA's all-time leading scorer.",
     "LeBron James is 380 assists from passing Chris Paul for No. 2 all-time. Yes, the NBA's all-time leading scorer."),
    ("ladder",
     "The list. John Stockton, fifteen thousand eight hundred six. Chris Paul, twelve thousand five hundred fifty-two, and he retired in February. LeBron, twelve thousand one hundred seventy-two. That leaves a gap of three hundred eighty.",
     "The list: John Stockton, 15,806. Chris Paul, 12,552, and he retired in February. LeBron, 12,172. That leaves a gap of 380."),
    ("passed",
     "He passed Jason Kidd for third in November, with eleven assists against Indiana. And on Christmas, he passed Oscar Robertson for the most Christmas Day assists ever.",
     "He passed Jason Kidd for 3rd in November, with 11 assists against Indiana. And on Christmas, he passed Oscar Robertson for the most Christmas Day assists ever."),
    ("math",
     "Now the math. He's averaging about six and a half assists a game. At that pace, he needs about fifty-nine more games. The Sixers have fewer than fifty-two left.",
     "Now the math. He's averaging about 6.5 assists a game. At that pace, he needs about 59 more games. The Sixers have fewer than 52 left."),
    ("need",
     "To do it this season, he'd need about seven and a half a night, every single game, at forty-two years old.",
     "To do it this season, he'd need about 7.5 a night, every single game, at 42 years old."),
    ("take",
     "The take: he gets there, just not this season. If he comes back for year twenty-five, Chris Paul falls early. Stockton, though? Still three thousand six hundred thirty-four ahead. Untouchable.",
     "The take: he gets there, just not this season. If he comes back for year 25, Chris Paul falls early. Stockton, though? Still 3,634 ahead. Untouchable."),
    ("outro",
     "This season or next? Comment below, and follow Sports Sauce.",
     "This season or next? Comment below, and follow Sports Sauce."),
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


CUES = [("hook", "boom", 0.1), ("hook", "boom", at("hook", "No.")), ("hook", "riser", max(0.0, at("hook", "scorer") - 1.2)),
        ("hook", "boom", at("hook", "scorer")),
        ("ladder", "whoosh", 0.0), ("ladder", "tick", at("ladder", "Stockton")), ("ladder", "tick", at("ladder", "Paul")),
        ("ladder", "tick", at("ladder", "retired")), ("ladder", "tick", at("ladder", "12,172")), ("ladder", "boom", at("ladder", "gap")),
        ("passed", "boom", at("passed", "Kidd")), ("passed", "tick", at("passed", "11")),
        ("passed", "boom", at("passed", "Oscar")),
        ("math", "tick", at("math", "6.5")), ("math", "riser", max(0.0, at("math", "59") - 1.2)), ("math", "boom", at("math", "59")),
        ("math", "boom", at("math", "fewer")),
        ("need", "boom", at("need", "7.5")), ("need", "tick", at("need", "every")), ("need", "boom", at("need", "42")),
        ("take", "boom", 0.2), ("take", "tick", at("take", "25")), ("take", "boom", at("take", "3,634")),
        ("take", "boom", at("take", "Untouchable")),
        ("outro", "tick", at("outro", "Comment"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["allstar"], "ladder": [], "passed": ["closeup"], "math": [], "need": [],
                "take": ["allstar"], "outro": ["allstar"]}
NOTE = {"allstar": "All-Star Game", "closeup": "Lakers era"}


def draw_credits(d, sid):
    slots = SCENE_PHOTOS.get(sid, [])
    if not slots: return
    s = f"Photo (LeBron James, {NOTE[slots[0]]}): {PHOTO_CREDITS[slots[0]]}, via Wikimedia Commons"
    text(d, (W // 2, H - 128), s, M(17, 600), ss2.TH["src"], "mm")


_CUTS = {}
def cut(slot, h):
    k = (slot, h)
    if k not in _CUTS:
        fn = {"allstar": "_allstar_cut.png", "closeup": "_closeup_cut.png"}[slot]
        _CUTS[k] = load_cut(f"{HERE}/photos_{NAME}/{fn}", h)
    return _CUTS[k]


def nsticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return nice_sticker(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); nice_sticker(c, layer, x, y, shadow); img.paste(c, (0, 0), c)


def polaroid(img, v, slot, cx, cy, w, h, rot, prog, appear=1.0, caption=None):
    if appear <= 0: return
    ph = v.photos.ken(slot, (w, h), prog, focus=(0.5, 0.3), zoom=(1.0, 1.08))
    pad, bot = 20, 70
    fr = Image.new("RGBA", (w + pad * 2, h + pad + bot), (255, 255, 255, 255))
    fr.paste(ph, (pad, pad))
    if caption:
        fd = ImageDraw.Draw(fr); fd.text((fr.width // 2, h + pad + bot // 2), caption, font=A(34), fill=INK, anchor="mm")
    tape = Image.new("RGBA", (130, 40), (236, 222, 180, 210)).rotate(-8, expand=True)
    fr.alpha_composite(tape, ((fr.width - tape.width) // 2, 0))
    sc = 0.85 + 0.15 * min(1.0, appear)
    fr = fr.resize((int(fr.width * sc), int(fr.height * sc)))
    fr = fr.rotate(rot, expand=True, resample=Image.BICUBIC)
    sh = Image.new("RGBA", fr.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 120), (0, 0), fr.split()[3])
    sh = sh.filter(ImageFilter.GaussianBlur(10))
    x, y = cx - fr.width // 2, cy - fr.height // 2
    img.paste(sh, (x + 10, y + 14), sh); img.paste(fr, (x, y), fr)


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def big_title(d, y, lines, size, a, dy, x=80):
    f = A(size)
    for line in lines:
        xx = x
        for s, c in line:
            c = tuple(int(q * a + BG1[i] * (1 - a)) for i, q in enumerate(c))
            text(d, (xx, y + dy), s, f, c); xx += tw(d, s, f)
        y += int(size * 1.05)
    return y


def dcard(d, box, fill=CARD, outline=None, r=22):
    if box[2] - box[0] < 2 * r + 2 or box[3] - box[1] < 2 * r + 2: return
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=5 if outline else 0)


def count(lt, st, dur, a0, a1):
    if lt < st: return a0
    return int(round(a0 + (a1 - a0) * ease((lt - st) / dur)))


def fmt(n): return f"{n:,}"


def stamp(img, s, cx, cy, rot, col, size=64, k=1.0):
    if k <= 0: return
    f = A(size); dd = ImageDraw.Draw(Image.new("RGB", (4, 4)))
    w = int(tw(dd, s, f)) + 60; h = int(size * 1.45)
    lay = Image.new("RGBA", (w, h), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    ld.rounded_rectangle((4, 4, w - 4, h - 4), 12, outline=col + (255,), width=7)
    ld.text((w // 2, h // 2), s, font=f, fill=col + (255,), anchor="mm")
    sc = 1.0 + 0.6 * (1 - min(1.0, k))
    lay = lay.resize((max(2, int(w * sc)), max(2, int(h * sc)))).rotate(rot, expand=True, resample=Image.BICUBIC)
    img.paste(lay, (cx - lay.width // 2, cy - lay.height // 2), lay)


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        c = cut("allstar", 1180)
        sx = W - c.width - 10 + slide(lt, 0.0, 500, 0.4)
        nsticker(img, c, sx, H - c.height - 330, RED)
        d = ImageDraw.Draw(img)
        n = count(lt, 0.05, 0.9, 0, 380)
        sc = back(min(1.0, lt / 0.35)); s = max(40, int(330 * (1.3 - 0.3 * sc)))
        text(d, (60, 450), str(n), A(min(s, 330)), GOLD, "lm", stroke=5, sfill=INK)
        if lt > 0.45:
            text(d, (66, 640), "ASSISTS FROM", A(74), WHITE, "lm", stroke=3, sfill=INK)
        if lt > at("hook", "No.") - 0.2:
            text(d, (66, 730), "No. 2 ALL-TIME", A(74), GOLD, "lm", stroke=3, sfill=INK)
        if lt > at("hook", "Paul") - 0.2:
            pill(d, 60, 830, "Passing Chris Paul", 34, fg=WHITE, bgc=BLUE)
        if lt > at("hook", "scorer") - 0.2:
            pill(d, 60, 910, "...and he's the No. 1 scorer ever", 30, fg=INK, bgc=GOLD)

    elif sid == "ladder":
        big_title(d, 190, [[("CAREER ", WHITE), ("ASSISTS.", GOLD)]], 108, a, dy)
        text(d, (82, 340), "REGULAR SEASON · ALL-TIME", M(26, 900), GREY, "lm")
        x0, x1 = 70, W - 70
        def X(val): return int(x0 + (x1 - x0) * val / 16000)
        rows = [("1", "JOHN STOCKTON", 15806, at("ladder", "Stockton") - 0.3, GREY, "RETIRED"),
                ("2", "CHRIS PAUL", 12552, at("ladder", "Paul") - 0.3, BLUE, "RETIRED FEB. 2026"),
                ("3", "LEBRON JAMES", 12172, at("ladder", "LeBron") - 0.3, GOLD, "ACTIVE · AGE 41")]
        for i, (rk, nm, val, st, col, tag) in enumerate(rows):
            st = max(0.2, st)
            if lt < st: continue
            y = 420 + i * 250
            k = ease((lt - st) / 0.7)
            text(d, (x0, y), f"{rk}. {nm}", M(36, 900), WHITE, "lm")
            d.rounded_rectangle((x0, y + 36, x1, y + 106), 16, fill=(16, 28, 70))
            d.rounded_rectangle((x0, y + 36, max(x0 + 40, X(val * k)), y + 106), 16, fill=col)
            text(d, (x0 + 22, y + 71), fmt(int(val * k)), A(48), INK if col != BLUE else WHITE, "lm")
            if (i != 1 or lt > at("ladder", "retired") - 0.3) and k > 0.9:
                text(d, (x0, y + 140), tag, M(24, 900), RED if i == 1 else GREY, "lm")
        st = at("ladder", "gap") - 0.3
        if lt > st:
            y = 920
            xa, xb = X(12172), X(12552)
            k = ease((lt - st) / 0.5)
            d.rounded_rectangle((xa - 6, y + 36, xa + int((xb - xa + 6) * k), y + 106), 10, fill=RED)
            for yy in range(670 + 20, y + 126, 26):
                d.line((xb, yy, xb, yy + 14), fill=RED, width=6)
            if k > 0.6:
                pill(d, W // 2, 1180, "GAP: 380 ASSISTS", 52, fg=WHITE, bgc=RED, anchor="m")

    elif sid == "passed":
        big_title(d, 190, [[("ON THE ", WHITE), ("WAY UP.", GOLD)]], 112, a, dy)
        polaroid(img, v, "closeup", 820, 1150, 300, 340, 5, prog, back((lt - 0.2) / 0.35), caption="LAKERS ERA")
        d = ImageDraw.Draw(img)
        st = at("passed", "Kidd") - 0.4
        if lt > st:
            x0 = 60 - slide(lt, st, 700)
            dcard(d, (x0, 380, x0 + 960, 640), fill=CARD, outline=BLUE)
            text(d, (x0 + 36, 425), "NOVEMBER · VS INDIANA", M(26, 900), GOLD, "lm")
            text(d, (x0 + 36, 520), "PASSED JASON KIDD", A(64), WHITE, "lm")
            text(d, (x0 + 36, 595), "12,091  →  No. 3 ALL-TIME", M(30, 800), GREY, "lm")
            if lt > at("passed", "11") - 0.2:
                d.ellipse((x0 + 770, 420, x0 + 930, 580), fill=GOLD)
                text(d, (x0 + 850, 490), "11", A(70), INK, "mm"); text(d, (x0 + 850, 548), "AST", M(22, 900), INK, "mm")
        st = at("passed", "Oscar") - 0.4
        if lt > st:
            x0 = 60 + slide(lt, st, 700)
            dcard(d, (x0, 680, x0 + 620, 960), fill=RED)
            text(d, (x0 + 36, 725), "CHRISTMAS DAY RECORD", M(26, 900), WHITE, "lm")
            text(d, (x0 + 36, 830), f"{count(lt, st + 0.2, 0.6, 100, 146)}", A(120), WHITE, "lm")
            text(d, (x0 + 290, 840), "ASSISTS", A(46), WHITE, "lm")
            text(d, (x0 + 36, 918), "Oscar Robertson: 145", M(28, 800), WHITE, "lm")
        if lt > at("passed", "ever") - 0.2:
            stamp(img, "PASSED", 330, 1080, 8, GOLD, 70, (lt - at("passed", "ever") + 0.2) / 0.25)

    elif sid == "math":
        big_title(d, 190, [[("NOW THE ", WHITE), ("MATH.", GOLD)]], 120, a, dy)
        # speedometer
        st = at("math", "6.5") - 0.4
        if lt > st:
            cx, cy, r = 300, 610, 190
            d.arc((cx - r, cy - r, cx + r, cy + r), 180, 360, fill=(30, 48, 110), width=34)
            k = ease((lt - st) / 0.7)
            ang = 180 + 180 * (6.5 / 12) * k
            d.arc((cx - r, cy - r, cx + r, cy + r), 180, ang, fill=GOLD, width=34)
            ex = cx + (r - 50) * math.cos(math.radians(ang)); ey = cy + (r - 50) * math.sin(math.radians(ang))
            d.line((cx, cy, ex, ey), fill=WHITE, width=8); d.ellipse((cx - 16, cy - 16, cx + 16, cy + 16), fill=WHITE)
            text(d, (cx, cy + 60), f"{6.5 * k:.1f}", A(76), GOLD, "mm")
            text(d, (cx, cy + 120), "ASSISTS / GAME", M(24, 900), GREY, "mm")
        st = at("math", "59") - 0.4
        if lt > st:
            x0 = 560 + slide(lt, st, 500)
            dcard(d, (x0, 430, W - 60, 740), fill=CARD, outline=GOLD)
            text(d, (x0 + 30, 480), "380 ÷ 6.5 =", M(30, 900), GREY, "lm")
            text(d, (x0 + 30, 590), f"~{count(lt, st, 0.6, 0, 59)}", A(120), GOLD, "lm")
            text(d, (x0 + 30, 690), "GAMES NEEDED", M(28, 900), WHITE, "lm")
        # 59 tiles; 51 fit in the season (blue), 8 don't (red)
        st = at("math", "59") - 0.1
        if lt > st:
            for i in range(59):
                sti = st + i * 0.018
                if lt < sti: continue
                col_i, row = i % 10, i // 10
                x = 80 + col_i * 94; y = 830 + row * 82
                late = lt > at("math", "fewer") + 0.3
                fill = (40, 60, 120) if not late else (BLUE if i < 51 else RED)
                d.rounded_rectangle((x, y, x + 80, y + 66), 10, fill=fill)
                if late and i >= 51:
                    d.line((x + 24, y + 18, x + 56, y + 48), fill=WHITE, width=6); d.line((x + 56, y + 18, x + 24, y + 48), fill=WHITE, width=6)
        if lt > at("math", "fewer") - 0.2:
            pill(d, 80, 1350, "LESS THAN 52 GAMES LEFT", 36, fg=WHITE, bgc=RED)

    elif sid == "need":
        big_title(d, 190, [[("TO DO IT ", WHITE), ("THIS SEASON:", GOLD)]], 100, a, dy)
        bars = [("NOW", 6.5, 0.3, GREY), ("NEEDED", 7.5, at("need", "7.5") - 0.3, GOLD)]
        for i, (lab, val, st, col) in enumerate(bars):
            st = max(0.2, st)
            if lt < st: continue
            y = 420 + i * 220
            k = ease((lt - st) / 0.6)
            text(d, (80, y), lab, M(32, 900), WHITE, "lm")
            wmax = W - 160
            d.rounded_rectangle((80, y + 40, 80 + wmax, y + 150), 18, fill=(16, 28, 70))
            d.rounded_rectangle((80, y + 40, 80 + max(40, int(wmax * val / 9 * k)), y + 150), 18, fill=col)
            text(d, (110, y + 95), f"{val * k:.1f}", A(80), INK, "lm")
            text(d, (80 + int(wmax * val / 9 * k) - 20, y + 95), "AST/G", M(26, 900), INK, "rm")
        if lt > at("need", "every") - 0.2:
            dcard(d, (60, 900, W - 60, 1060), fill=CARD, outline=BLUE)
            text(d, (W // 2, 980), "EVERY. SINGLE. GAME.", A(72), WHITE, "mm")
        if lt > at("need", "42") - 0.3:
            k = back((lt - at("need", "42") + 0.3) / 0.3)
            r = int(110 * min(1.2, k))
            d.ellipse((W // 2 - r, 1230 - r, W // 2 + r, 1230 + r), fill=RED)
            text(d, (W // 2, 1215), "42", A(int(110 * min(1.2, k))), WHITE, "mm")
            text(d, (W // 2, 1290), "YEARS OLD", M(int(20 * min(1.2, k)) + 1, 900), WHITE, "mm")

    elif sid == "take":
        c = cut("allstar", 900)
        nsticker(img, c, W - c.width + 40, H - c.height - 330, BLUE)
        d = ImageDraw.Draw(img)
        big_title(d, 190, [[("THE ", WHITE), ("TAKE:", GOLD)]], 130, a, dy)
        if lt > 0.3:
            text(d, (80, 450), "HE GETS THERE.", A(84), WHITE, "lm")
            text(d, (80, 535), "Just not this season.", M(40, 900), GOLD, "lm")
        st = at("take", "25") - 0.3
        if lt > st:
            x0 = 60 - slide(lt, st, 600)
            dcard(d, (x0, 610, x0 + 640, 830), fill=BLUE)
            text(d, (x0 + 30, 655), "IF HE PLAYS SEASON", M(26, 900), WHITE, "lm")
            text(d, (x0 + 30, 755), "25 →  PAUL FALLS", A(66), WHITE, "lm")
        st = at("take", "Stockton") - 0.3
        if lt > st:
            x0 = 60 - slide(lt, st, 600)
            dcard(d, (x0, 870, x0 + 640, 1130), fill=CARD, outline=GOLD)
            text(d, (x0 + 30, 915), "STOCKTON 15,806", M(28, 900), GOLD, "lm")
            text(d, (x0 + 30, 1030), f"+{fmt(count(lt, at('take', '3,634') - 0.2, 0.7, 0, 3634))}", A(110), WHITE, "lm")
            text(d, (x0 + 30, 1105), "AHEAD OF LEBRON", M(24, 900), GREY, "lm")
        if lt > at("take", "Untouchable") - 0.2:
            stamp(img, "UNTOUCHABLE", 380, 1230, -6, RED, 64, (lt - at("take", "Untouchable") + 0.2) / 0.25)

    elif sid == "outro":
        c = cut("allstar", 1000)
        nsticker(img, c, W - c.width + 20, H - c.height - 330, RED)
        d = ImageDraw.Draw(img)
        big_title(d, 190, [[("WHEN DOES HE", WHITE)], [("PASS CP3?", GOLD)]], 120, a, dy)
        opts = [("A", "THIS", "SEASON"), ("B", "NEXT", "SEASON")]
        for i, (l, s1, s2) in enumerate(opts):
            st = 0.4 + i * 0.3
            if lt < st: continue
            y = 520 + i * 200; x0 = 60 - slide(lt, st, 500)
            dcard(d, (x0, y, x0 + 560, y + 170), outline=GOLD if i == 1 else None)
            d.ellipse((x0 + 24, y + 45, x0 + 104, y + 125), fill=GOLD)
            text(d, (x0 + 64, y + 86), l, A(48), INK, "mm")
            text(d, (x0 + 130, y + 60), s1, A(52), WHITE, "lm")
            text(d, (x0 + 130, y + 118), s2, M(30, 900), GREY, "lm")
        if lt > at("outro", "Comment") - 0.3:
            pill(d, 60, 960, "Comment A or B", 34, fg=INK, bgc=GOLD)

    draw_credits(ImageDraw.Draw(img), sid)
