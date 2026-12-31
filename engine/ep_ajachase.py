"""A'ja Wilson 11 points from passing Sue Bird; 3,855 from Taurasi's record — milestone countdown,
dark black/wine + Aces red + silver, 'climb the ladder' look."""
import os, json as _json
import ss2
HERE = os.path.dirname(os.path.abspath(__file__))
BG1 = (52, 10, 18); BG2 = (5, 5, 8); RED = (232, 38, 56); SILVER = (206, 212, 222); WHITE = (246, 246, 248)
GREY = (150, 150, 162); CARD = (34, 30, 36); INK = (10, 8, 12); GOLD = (240, 196, 92)
ss2.set_theme(bg1=BG1, bg2=BG2, card=CARD, acc=RED, neg=RED, white=WHITE, grey=GREY, ink=INK,
              bar=RED, handle=SILVER, src=(150, 140, 150), credit_size=17, jersey_alpha=14,
              music="lofi", music_level=0.13, sfx_level=0.22)
from ss2 import *
from PIL import ImageFilter
from cutouts import load_cut, nice_sticker

NAME = "ajachase"
DATE = ""
JERSEY = "22"
SPEED = 1.25
SOURCE = "Sources: Basketball-Reference · ESPN · StatMuse · SI · FOX Sports"

SCENES = [
    ("hook",
     "A'ja Wilson is eleven points from passing Sue Bird on the WNBA's all-time scoring list. And that's just the start.",
     "A'ja Wilson is 11 points from passing Sue Bird on the WNBA's all-time scoring list. And that's just the start."),
    ("ladder",
     "She's eleventh, with six thousand, seven hundred ninety-two. Above her: Bird by eleven, Pondexter by nineteen, Stewart by sixty-eight, Dupree by one hundred three.",
     "She's 11th, with 6,792. Above her: Bird by 11, Pondexter by 19, Stewart by 68, Dupree by 103."),
    ("fast",
     "She's already the fastest ever to six thousand points. Two hundred seventy-eight games. Diana Taurasi needed two hundred ninety-one.",
     "She's already the fastest ever to 6,000 points. 278 games. Diana Taurasi needed 291."),
    ("record",
     "Now the big one. Taurasi's all-time record: ten thousand, six hundred forty-six. A'ja needs three thousand, eight hundred fifty-five more to pass it.",
     "Now the big one. Taurasi's all-time record: 10,646. A'ja needs 3,855 more to pass it."),
    ("math",
     "At last season's twenty-six point two a game: about a hundred forty-eight games. At her career twenty-two point one: about a hundred seventy-five.",
     "At last season's 26.2 a game: about 148 games. At her career 22.1: about 175."),
    ("take",
     "The take: she gets there. Nobody in the all-time top twenty scores more per game. She's played three hundred eight games. Taurasi needed five hundred sixty-five.",
     "The take: she gets there. Nobody in the all-time top 20 scores more per game. She's played 308 games. Taurasi needed 565."),
    ("outro",
     "Which season does A'ja pass Taurasi? Comment your guess, and follow Sports Sauce.",
     "Which season does A'ja pass Taurasi? Comment your guess, and follow Sports Sauce."),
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


CUES = [("hook", "boom", 0.1), ("hook", "boom", at("hook", "Bird")), ("hook", "riser", max(0.0, at("hook", "start") - 1.0)),
        ("ladder", "whoosh", 0.0), ("ladder", "boom", at("ladder", "6,792")),
        ("ladder", "tick", at("ladder", "Bird")), ("ladder", "tick", at("ladder", "Pondexter")),
        ("ladder", "tick", at("ladder", "Stewart")), ("ladder", "tick", at("ladder", "Dupree")),
        ("fast", "boom", at("fast", "fastest")), ("fast", "tick", at("fast", "278")), ("fast", "boom", at("fast", "291")),
        ("record", "riser", max(0.0, at("record", "10,646") - 1.2)), ("record", "boom", at("record", "10,646")),
        ("record", "boom", at("record", "3,855")),
        ("math", "tick", at("math", "26.2")), ("math", "boom", at("math", "148")), ("math", "tick", at("math", "22.1")),
        ("math", "boom", at("math", "175")),
        ("take", "boom", 0.2), ("take", "tick", at("take", "top")), ("take", "boom", at("take", "308")),
        ("take", "boom", at("take", "565")),
        ("outro", "tick", at("outro", "Comment"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["wilson_a"], "ladder": [], "fast": ["wilson_b"], "record": [], "math": [],
                "take": [], "outro": ["wilson_a"]}


def draw_credits(d, sid):
    slots = SCENE_PHOTOS.get(sid, [])
    if not slots: return
    s = f"Photo (A'ja Wilson): {PHOTO_CREDITS[slots[0]]}, via Wikimedia Commons"
    text(d, (W // 2, H - 128), s, M(17, 600), ss2.TH["src"], "mm")


_CUTS = {}
def cut(h):
    if h not in _CUTS:
        _CUTS[h] = load_cut(f"{HERE}/photos_{NAME}/_wilson_a_cut.png", h)
    return _CUTS[h]


def nsticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return nice_sticker(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); nice_sticker(c, layer, x, y, shadow); img.paste(c, (0, 0), c)


def polaroid(img, v, slot, cx, cy, w, h, rot, prog, appear=1.0, caption=None, focus=(0.72, 0.35)):
    if appear <= 0: return
    ph = v.photos.ken(slot, (w, h), prog, focus=focus, zoom=(1.0, 1.08))
    pad, bot = 20, 70
    fr = Image.new("RGBA", (w + pad * 2, h + pad + bot), (255, 255, 255, 255))
    fr.paste(ph, (pad, pad))
    if caption:
        fd = ImageDraw.Draw(fr); fd.text((fr.width // 2, h + pad + bot // 2), caption, font=A(36), fill=INK, anchor="mm")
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


def dcard(d, box, fill=CARD, outline=None, r=18):
    if box[2] - box[0] < 2 * r + 2 or box[3] - box[1] < 2 * r + 2: return
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=5 if outline else 0)


def count(lt, st, dur, a0, a1):
    if lt < st: return a0
    return int(round(a0 + (a1 - a0) * ease((lt - st) / dur)))


def fmt(n): return f"{n:,}"


def rung_side(d, x, y0, y1):
    """Ladder rails (decorative) along the left."""
    d.line((x, y0, x, y1), fill=(90, 70, 80), width=8)
    d.line((x + 40, y0, x + 40, y1), fill=(90, 70, 80), width=8)
    for yy in range(y0 + 30, y1, 70):
        d.line((x, yy, x + 40, yy), fill=(90, 70, 80), width=6)


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        c = cut(1180)
        sx = W - c.width + 40 + slide(lt, 0.0, 520, 0.4)
        nsticker(img, c, sx, H - c.height - 260, RED)
        d = ImageDraw.Draw(img)
        sc = back(min(1.0, lt / 0.35)); s = int(380 * (1.4 - 0.4 * sc))
        text(d, (70, 470), "11", A(min(s, 420)), RED, "lm", stroke=6, sfill=INK)
        if lt > 0.45:
            text(d, (78, 700), "POINTS FROM", A(78), WHITE, "lm", stroke=3, sfill=INK)
        if lt > at("hook", "Bird") - 0.25:
            text(d, (78, 795), "PASSING", A(78), WHITE, "lm", stroke=3, sfill=INK)
            text(d, (78, 890), "SUE BIRD", A(96), SILVER, "lm", stroke=3, sfill=INK)
        if lt > at("hook", "start") - 0.25:
            pill(d, 70, 990, "...and that's just the start", 34, fg=WHITE, bgc=RED)

    elif sid == "ladder":
        big_title(d, 180, [[("CLIMBING ", WHITE), ("THE LIST.", RED)]], 104, a, dy)
        text(d, (80, 330 + dy), "WNBA CAREER POINTS · ALL-TIME", M(28, 900), SILVER, "lm")
        rung_side(d, 64, 400, 1370)
        rows = [("7", "CANDICE DUPREE", 6895, at("ladder", "Dupree")),
                ("8", "BREANNA STEWART", 6860, at("ladder", "Stewart")),
                ("9", "CAPPIE PONDEXTER", 6811, at("ladder", "Pondexter")),
                ("10", "SUE BIRD", 6803, at("ladder", "Bird")),
                ("11", "A'JA WILSON", 6792, 0.3)]
        for i, (rk, nm, pts, st) in enumerate(rows):
            st = max(0.3, st - 0.3)
            if lt < st: continue
            y = 410 + i * 190; x0 = 140 + slide(lt, st, 600)
            me = rk == "11"
            dcard(d, (x0, y, W - 60, y + 160), fill=RED if me else CARD, outline=None if me else (70, 60, 70))
            text(d, (x0 + 30, y + 80), rk, A(70), WHITE if me else RED, "lm")
            text(d, (x0 + 150, y + 58), nm, M(34, 900), WHITE, "lm")
            text(d, (x0 + 150, y + 112), fmt(pts) if not me else fmt(count(lt, st, 0.7, 6000, 6792)), A(48), WHITE if me else SILVER, "lm")
            if not me:
                gap = pts - 6792
                pill(d, W - 90, y + 50, f"+{gap}", 34, fg=INK, bgc=SILVER, anchor="r")
        if lt > at("ladder", "Dupree") + 0.3:
            text(d, (W // 2, 1378), "104 MORE TO PASS ALL FOUR", A(50), SILVER, "mm")

    elif sid == "fast":
        big_title(d, 180, [[("FASTEST ", RED), ("TO", WHITE)], [("6,000 ", WHITE), ("EVER.", SILVER)]], 112, a, dy)
        polaroid(img, v, "wilson_b", 800, 1190, 340, 300, -5, prog, back((lt - 0.3) / 0.35), caption="6,000 CLUB")
        d = ImageDraw.Draw(img)
        text(d, (80, 470), "GAMES NEEDED TO REACH 6,000 POINTS", M(28, 900), SILVER, "lm")
        bars = [("A'JA WILSON", 278, at("fast", "278") - 0.3, RED), ("DIANA TAURASI", 291, at("fast", "291") - 0.3, (110, 100, 112))]
        for i, (nm, g, st, col) in enumerate(bars):
            st = max(0.3, st)
            if lt < st: continue
            y = 530 + i * 170
            k = ease((lt - st) / 0.6)
            wmax = W - 160
            wl = int(wmax * (g / 300) * k)
            d.rounded_rectangle((80, y, 80 + max(40, wl), y + 110), 14, fill=col)
            text(d, (100, y + 55), nm, M(32, 900), WHITE, "lm")
            text(d, (80 + max(40, wl) - 20, y + 55), str(count(lt, st, 0.6, 0, g)), A(64), WHITE, "rm")
        if lt > at("fast", "291") + 0.4:
            d2 = ImageDraw.Draw(img)
            st = at("fast", "291") + 0.4
            k = back((lt - st) / 0.3)
            stamp = Image.new("RGBA", (440, 150), (0, 0, 0, 0)); sd = ImageDraw.Draw(stamp)
            sd.rounded_rectangle((6, 6, 434, 144), 16, outline=SILVER, width=8)
            sd.text((220, 75), "13 GAMES FASTER", font=A(54), fill=SILVER, anchor="mm")
            stamp = stamp.resize((max(10, int(440 * (1.6 - 0.6 * k))), max(10, int(150 * (1.6 - 0.6 * k))))).rotate(8, expand=True)
            img.paste(stamp, (300 - stamp.width // 2, 940 - stamp.height // 2), stamp)

    elif sid == "record":
        big_title(d, 180, [[("THE ", WHITE), ("BIG ONE.", RED)]], 124, a, dy)
        st0 = max(0.3, at("record", "10,646") - 0.3)
        if lt > 0.3:
            text(d, (80, 380), "DIANA TAURASI · ALL-TIME RECORD", M(28, 900), SILVER, "lm")
            text(d, (80, 470), fmt(count(lt, 0.3, max(0.4, st0 - 0.3) + 0.6, 0, 10646)), A(130), GOLD if lt > st0 else WHITE, "lm")
        # vertical thermometer on the right, list on left
        x0, x1, ytop, ybot = 760, 920, 600, 1380
        d.rounded_rectangle((x0, ytop, x1, ybot), 40, fill=CARD, outline=(80, 70, 80), width=4)
        k = ease((lt - 0.6) / 1.0)
        yfill = int(ybot - (ybot - ytop) * (6792 / 10646) * k)
        if yfill < ybot - 80: d.rounded_rectangle((x0 + 12, yfill, x1 - 12, ybot - 12), 30, fill=RED)
        d.line((x0 - 30, ytop + 4, x1 + 30, ytop + 4), fill=GOLD, width=8)
        text(d, (x0 - 40, ytop + 4), "10,646", A(46), GOLD, "rm")
        if lt > 0.8:
            text(d, (x0 - 40, yfill), "6,792", A(46), WHITE, "rm")
            text(d, (x0 - 40, yfill + 50), "A'JA NOW", M(24, 900), SILVER, "rm")
        st = at("record", "3,855") - 0.3
        if lt > st:
            bx = 60 - slide(lt, st, 600)
            dcard(d, (bx, 1110, bx + 560, 1370), fill=RED)
            text(d, (bx + 30, 1160), "TO PASS HER", M(28, 900), WHITE, "lm")
            text(d, (bx + 30, 1280), fmt(count(lt, st, 0.6, 0, 3855)), A(120), WHITE, "lm")

    elif sid == "math":
        big_title(d, 180, [[("DO THE ", WHITE), ("MATH.", RED)]], 124, a, dy)
        cards = [("2026 PACE", "26.2", "PPG", "~148", at("math", "26.2"), at("math", "148"), RED),
                 ("CAREER PACE", "22.1", "PPG", "~175", at("math", "22.1"), at("math", "175"), (80, 74, 84))]
        for i, (lab, ppg, unit, games, st, st2, col) in enumerate(cards):
            st = max(0.3, st - 0.3)
            if lt < st: continue
            y = 400 + i * 470; x0 = 60 + (slide(lt, st, 600) if i == 0 else -slide(lt, st, 600))
            dcard(d, (x0, y, W - 60 + (x0 - 60), y + 420), fill=CARD, outline=col)
            text(d, (x0 + 40, y + 60), lab, M(30, 900), SILVER, "lm")
            text(d, (x0 + 40, y + 200), ppg, A(150), WHITE, "lm")
            text(d, (x0 + 40 + tw(d, ppg, A(150)) + 18, y + 230), unit, M(34, 900), SILVER, "lm")
            if lt > st2 - 0.3:
                text(d, (x0 + 560, y + 200), "→", A(110), col if col == RED else SILVER, "mm")
                text(d, (W - 100 + (x0 - 60), y + 180), games, A(120), RED if i == 0 else WHITE, "rm")
                text(d, (W - 100 + (x0 - 60), y + 290), "GAMES", M(32, 900), SILVER, "rm")
            text(d, (x0 + 40, y + 360), "to pass 10,646", M(26, 700), GREY, "lm")

    elif sid == "take":
        big_title(d, 180, [[("THE ", WHITE), ("TAKE:", RED)]], 130, a, dy)
        if lt > 0.3:
            text(d, (80, 450), "SHE GETS THERE.", A(100), WHITE, "lm")
        st = at("take", "top") - 0.3
        if lt > st:
            x0 = 60 - slide(lt, st, 600)
            dcard(d, (x0, 560, W - 60, 830), fill=CARD, outline=RED)
            text(d, (x0 + 40, 610), "BEST PPG IN THE ALL-TIME TOP 20", M(28, 900), SILVER, "lm")
            text(d, (x0 + 40, 735), "22.1", A(130), RED, "lm")
            text(d, (x0 + 340, 735), "POINTS A GAME", M(34, 900), WHITE, "lm")
        st = at("take", "308") - 0.3
        if lt > st:
            dcard(d, (60, 870, 520, 1300), fill=RED)
            text(d, (290, 930), "A'JA", M(32, 900), WHITE, "mm")
            text(d, (290, 1080), str(count(lt, st, 0.5, 0, 308)), A(160), WHITE, "mm")
            text(d, (290, 1220), "GAMES PLAYED", M(28, 900), WHITE, "mm")
        st = at("take", "565") - 0.3
        if lt > st:
            dcard(d, (560, 870, W - 60, 1300), fill=CARD, outline=GOLD)
            text(d, (790, 930), "TAURASI", M(32, 900), GOLD, "mm")
            text(d, (790, 1080), str(count(lt, st, 0.5, 0, 565)), A(160), WHITE, "mm")
            text(d, (790, 1220), "GAMES FOR 10,646", M(26, 900), SILVER, "mm")

    elif sid == "outro":
        c = cut(1060)
        nsticker(img, c, W - c.width + 60, H - c.height - 280, RED)
        d = ImageDraw.Draw(img)
        big_title(d, 180, [[("WHICH SEASON", WHITE)], [("DOES SHE ", WHITE), ("PASS", RED)], [("TAURASI?", SILVER)]], 108, a, dy)
        opts = ["2029", "2030", "LATER"]
        for i, s in enumerate(opts):
            st = 0.4 + i * 0.25
            if lt < st: continue
            y = 600 + i * 170; x0 = 60 - slide(lt, st, 500)
            dcard(d, (x0, y, x0 + 470, y + 140), fill=CARD, outline=RED if i == 0 else (80, 70, 80))
            text(d, (x0 + 235, y + 70), s, A(80), WHITE, "mm")
        if lt > at("outro", "Comment") - 0.3:
            pill(d, 60, 1140, "Comment your guess", 34, fg=WHITE, bgc=RED)

    draw_credits(ImageDraw.Draw(img), sid)
