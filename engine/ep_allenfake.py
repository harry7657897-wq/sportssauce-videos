"""Josh Allen: 4 stats that sound fake — cream editorial, Bills royal blue + red, AI voice, ends with a take."""
import os, json as _json
import ss2
import ep_rodman2 as ed
HERE = os.path.dirname(os.path.abspath(__file__))
CREAM = (246, 242, 234); INK = (16, 22, 40); ROYAL = (0, 51, 141); RED = (198, 12, 48)
GREY = (112, 114, 124); WHITE = (255, 255, 255); PALE = (226, 228, 236); RAMS = (0, 53, 148); BUCS = (213, 10, 10)
SF = (170, 0, 0); SKY = (214, 226, 246)
ss2.set_theme(style="light", bg1=CREAM, bg2=CREAM, dots=(220, 222, 230), card=WHITE, acc=RED,
              neg=RED, white=WHITE, grey=GREY, ink=INK, logo=ROYAL, bar=ROYAL, handle=INK,
              src=(130, 130, 140), credit_size=17, jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.2,
              font_head=f"{HERE}/fonts/Poppins-ExtraBold.ttf", font_body=f"{HERE}/fonts/Poppins-SemiBold.ttf")
from ss2 import *
from PIL import ImageFilter

NAME = "allenfake"
DATE = ""
JERSEY = ""
SPEED = 1.08
SOURCE = "Sources: NFL.com · ESPN · CBS/AP · SI · Yahoo"
title, card = ed.title, ed.card
from cutouts import load_cut, nice_sticker
GAP = {"hook": 0.3, "one": 0.3, "two": 0.35, "three": 0.35, "four": 0.35, "take": 0.35}

SCENES = [
    ("hook",
     "These Josh Allen stats sound fake. Every one of them is real.",
     "These Josh Allen stats sound fake. Every one of them is real."),
    ("one",
     "Six touchdowns in one game. Three thrown, three run in himself. And the Bills still lost to the Rams, forty-four to forty-two.",
     "6 touchdowns in one game. 3 thrown, 3 run in himself. And the Bills still lost to the Rams, 44 to 42."),
    ("two",
     "Nobody in the Super Bowl era had ever done that. Then he did it again. Two games like that, ever. Both Josh Allen.",
     "Nobody in the Super Bowl era had ever done that. Then he did it again. 2 games like that, ever. Both Josh Allen."),
    ("three",
     "In the snow against the Niners, he threw a pass, got it pitched back, and scored. A touchdown pass and a touchdown catch, with zero receptions. First quarterback ever to throw, run and catch a touchdown in one game.",
     "In the snow against the Niners, he threw a pass, got it pitched back, and scored. A touchdown pass AND a touchdown catch, with 0 receptions. First QB ever to throw, run and catch a TD in 1 game."),
    ("four",
     "Most rushing touchdowns by a quarterback, ever. Cam Newton needed one hundred forty-five games to reach seventy-five. Allen got there in one hundred twenty-one.",
     "Most rushing touchdowns by a quarterback, ever. Cam Newton needed 145 games to reach 75. Allen got there in 121."),
    ("take",
     "The take: Josh Allen is the most dangerous goal-line weapon in NFL history. Not just a running QB. Twenty-four fewer games to catch Cam proves it.",
     "The take: Josh Allen is the most dangerous goal-line weapon in NFL history. Not just a running QB. 24 fewer games to catch Cam proves it."),
    ("outro",
     "Which one sounds most fake? One, two, three or four? Comment below, and follow Sports Sauce.",
     "Which one sounds most fake? 1, 2, 3 or 4? Comment below, and follow Sports Sauce."),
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


CUES = [("hook", "tick", at("hook", "fake")), ("hook", "boom", at("hook", "real")),
        ("one", "boom", at("one", "6")), ("one", "tick", at("one", "thrown")), ("one", "tick", at("one", "run")),
        ("one", "boom", at("one", "44")),
        ("two", "tick", at("two", "never")), ("two", "riser", at("two", "Then") - 0.5), ("two", "boom", at("two", "again")),
        ("two", "boom", at("two", "Both")),
        ("three", "tick", at("three", "snow")), ("three", "tick", at("three", "pitched")), ("three", "boom", at("three", "AND")),
        ("three", "tick", at("three", "0")), ("three", "boom", at("three", "first")),
        ("four", "boom", at("four", "Most")), ("four", "tick", at("four", "145")), ("four", "boom", at("four", "121")),
        ("take", "boom", at("take", "dangerous")), ("take", "tick", at("take", "24")),
        ("outro", "tick", at("outro", "Which")), ("outro", "tick", at("outro", "below"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["allen_b"], "one": [], "two": ["allen_a"], "three": [], "four": ["allen_c"],
                "take": ["allen_b"], "outro": ["allen_a"]}


def credit_line(sid):
    return ""


def draw_credits(d, sid):
    s = SCENE_PHOTOS.get(sid)
    if not s: return
    full = "Photo: Josh Allen by " + PHOTO_CREDITS[s[0]] + ", via Wikimedia Commons"
    text(d, (W // 2, H - 100), full, M(17, 600), ss2.TH["src"], "mm")


def polaroid(img, v, slot, cx, cy, w, h, rot, prog, appear=1.0, caption=None):
    if appear <= 0: return
    ph = v.photos.ken(slot, (w, h), prog, focus=(0.5, 0.28), zoom=(1.0, 1.08))
    pad, bot = 20, 70
    fr = Image.new("RGBA", (w + pad * 2, h + pad + bot), (255, 255, 255, 255))
    fr.paste(ph, (pad, pad))
    if caption:
        fd = ImageDraw.Draw(fr); fd.text((fr.width // 2, h + pad + bot // 2), caption, font=M(30, 700), fill=INK, anchor="mm")
    tape = Image.new("RGBA", (130, 40), (236, 222, 180, 210)).rotate(-8, expand=True)
    fr.alpha_composite(tape, ((fr.width - tape.width) // 2, 0))
    sc = 0.85 + 0.15 * min(1.0, appear)
    fr = fr.resize((int(fr.width * sc), int(fr.height * sc)))
    fr = fr.rotate(rot, expand=True, resample=Image.BICUBIC)
    sh = Image.new("RGBA", fr.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 70), (0, 0), fr.split()[3])
    sh = sh.filter(ImageFilter.GaussianBlur(10))
    x, y = cx - fr.width // 2, cy - fr.height // 2
    img.paste(sh, (x + 10, y + 14), sh); img.paste(fr, (x, y), fr)


def stamp(img, s, cx, cy, lt, start, col, size=90, rot=-8, fill=None):
    if lt < start: return
    b = ease((lt - start) / 0.22)
    f = A(size); dd = ImageDraw.Draw(Image.new("RGB", (5, 5)))
    w = tw(dd, s, f) + 70; h = int(size * 1.55)
    st = Image.new("RGBA", (w, h), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
    if fill: sd.rounded_rectangle((6, 6, w - 7, h - 7), 18, fill=fill)
    sd.rounded_rectangle((6, 6, w - 7, h - 7), 18, outline=col, width=10)
    sd.text((w // 2, h // 2 + 4), s, font=f, fill=col, anchor="mm")
    sc = 1.6 - 0.6 * b
    st = st.resize((int(w * sc), int(h * sc))).rotate(rot, expand=True, resample=Image.BICUBIC)
    img.paste(st, (cx - st.width // 2, cy - st.height // 2), st)


def count(lt, start, dur, target):
    if lt < start: return 0
    return int(round(target * ease((lt - start) / dur)))


def cut(slot, h):
    return load_cut(f"{HERE}/photos_{NAME}/_{slot}_cut.png", h)


def nsticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return nice_sticker(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); nice_sticker(c, layer, x, y, shadow); img.paste(c, (0, 0), c)


def football(d, cx, cy, r, col):
    d.ellipse((cx - r, cy - int(r * 0.62), cx + r, cy + int(r * 0.62)), fill=col)
    d.line((cx - r * 0.45, cy, cx + r * 0.45, cy), fill=WHITE, width=3)
    for k in range(-2, 3):
        x = cx + k * r * 0.18; d.line((x, cy - 7, x, cy + 7), fill=WHITE, width=2)


def header(d, n):
    # "drive chart" header: 4 yard segments toward an end zone, the ball marks which stat we're on
    y = 230
    text(d, (60, y + 34), f"STAT {n}", A(64), ROYAL, "lm")
    text(d, (290, y + 38), "of 4 · sounds fake, is real", M(30, 700), GREY, "lm")
    x0, x1, yy = 60, W - 160, y + 120
    d.rounded_rectangle((x0, yy - 16, W - 60, yy + 16), 16, fill=PALE)
    seg = (x1 - x0) / 4
    d.rounded_rectangle((x0, yy - 16, int(x0 + seg * n), yy + 16), 16, fill=ROYAL)
    for i in range(1, 4):
        x = int(x0 + seg * i); d.line((x, yy - 16, x, yy + 16), fill=WHITE, width=4)
    d.rounded_rectangle((x1, yy - 26, W - 60, yy + 26), 10, fill=RED)
    text(d, ((x1 + W - 60) // 2, yy + 2), "TD", M(26, 800), WHITE, "mm")
    football(d, int(x0 + seg * n), yy, 34, (122, 62, 30))


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        title(d, 230, [[("Josh Allen stats", "ink")], [("that sound", "ink")], [("FAKE.", ("box", RED))]], 96, a, dy)
        b = cut("allen_b", 920)
        k = min(1.0, back((lt - 0.1) / 0.45)); y = 1480 - b.height + int((1 - k) * 700) + 60
        nsticker(img, b, W - b.width + 60, y, ROYAL); d = ImageDraw.Draw(img)
        if lt > at("hook", "Every") - 0.2:
            pill(d, 60, 1300, "4 stats · all real", 40, fg=WHITE, bgc=ROYAL)
        stamp(img, "100% REAL", 250, 1090, lt, at("hook", "real") - 0.15, RED, 80, -9, fill=WHITE)

    elif sid == "one":
        header(d, 1)
        s6 = at("one", "6") - 0.3
        if lt > s6:
            punch(d, (60, 560), str(count(lt, max(s6, 0), 0.6, 6)), 250, lt, max(s6, 0), RED, anchor="lm")
            text(d, (260, 520), "TOUCHDOWNS", A(70), INK, "lm"); text(d, (260, 605), "in one game", M(38, 700), GREY, "lm")
        sp, sr = at("one", "thrown") - 0.5, at("one", "run") - 0.5
        card(d, (60, 700, W - 60, 960))
        for j in range(6):
            st = sp + j * 0.18 if j < 3 else sr + (j - 3) * 0.18
            cx = 150 + j * 156
            if lt > st:
                football(d, cx, 800, 58, ROYAL if j < 3 else RED)
        if lt > sp: text(d, (306, 905), "3 PASSING", M(32, 800), ROYAL, "mm")
        if lt > sr: text(d, (774, 905), "3 RUSHING", M(32, 800), RED, "mm")
        g = at("one", "44") - 0.4
        if lt > g:
            kk = back((lt - g) / 0.3); y0 = 1010 + int((1 - min(1, kk)) * 400)
            d.rounded_rectangle((60, y0, W - 60, y0 + 250), 26, fill=INK)
            text(d, (W // 2, y0 + 40), "FINAL", M(28, 800), (180, 186, 200), "mm")
            text(d, (250, y0 + 95), "RAMS", M(38, 800), (150, 180, 255), "mm")
            text(d, (W - 250, y0 + 95), "BILLS", M(38, 800), (255, 120, 130), "mm")
            text(d, (250, y0 + 180), str(count(lt, g, 0.7, 44)), A(110), WHITE, "mm")
            text(d, (W - 250, y0 + 180), str(count(lt, g, 0.7, 42)), A(110), (170, 176, 190), "mm")
            stamp(img, "AND LOST?!", W // 2, 1380, lt, g + 0.6, RED, 80, -6, fill=WHITE)

    elif sid == "two":
        header(d, 2)
        s = at("two", "never") - 0.5
        if lt > s:
            kk = back((lt - s) / 0.3); x0 = 60 + int((1 - min(1, kk)) * -700)
            card(d, (x0, 450, x0 + W - 120, 610), fill=ROYAL, outline=ROYAL)
            text(d, (x0 + 40, 500), "SUPER BOWL ERA · BEFORE ALLEN", M(26, 700), SKY, "lm")
            text(d, (x0 + 40, 565), "3 pass TD + 3 rush TD games: 0", M(36, 800), WHITE, "lm")
        games = [("vs RAMS", "3 + 3", RAMS, at("two", "done") - 0.2), ("vs BUCS", "3 + 3", BUCS, at("two", "again") - 0.3)]
        for i, (opp, sc, col, st) in enumerate(games):
            if lt < st: continue
            kk = back((lt - st) / 0.3); y0 = 660 + i * 210; x0 = 60 + int((1 - min(1, kk)) * 700)
            card(d, (x0, y0, 700, y0 + 180))
            d.rounded_rectangle((x0, y0, x0 + 24, y0 + 180), 10, fill=col)
            text(d, (x0 + 60, y0 + 60), f"GAME {i + 1}", M(28, 700), GREY, "lm")
            text(d, (x0 + 60, y0 + 122), opp, A(56), INK, "lm")
            text(d, (660, y0 + 95), sc, A(64), RED, "rm")
        b = cut("allen_a", 620)
        sb = at("two", "Both") - 0.4
        if lt > sb:
            k = min(1.0, back((lt - sb) / 0.4)); y = 1480 - b.height + int((1 - k) * 700) + 40
            nsticker(img, b, W - b.width + 80, y, RED); d = ImageDraw.Draw(img)
            stamp(img, "BOTH: ALLEN", 330, 1250, lt, sb + 0.2, ROYAL, 66, -6, fill=WHITE)

    elif sid == "three":
        header(d, 3)
        # snowflakes
        for i in range(26):
            x = (i * 137 + int(lt * 40)) % W; y = 420 + (i * 211 + int(lt * 120)) % 1050
            d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=(205, 214, 232))
        s = at("three", "snow") - 0.3
        if lt > s:
            kk = back((lt - s) / 0.3); x0 = 60 + int((1 - min(1, kk)) * 700)
            card(d, (x0, 450, W - 60, 590))
            text(d, (x0 + 40, 520), "BILLS 35 · 49ERS 10 · SNOW GAME", M(34, 800), INK, "lm")
        # play diagram: Allen -> pass -> pitch back -> end zone
        sp = at("three", "threw") - 0.3
        if lt > sp:
            card(d, (60, 630, W - 60, 960), fill=(236, 244, 236))
            d.rectangle((W - 260, 640, W - 70, 950), fill=RED)
            text(d, (W - 165, 795), "END\nZONE", A(44), WHITE, "mm")
            qb, wr = (180, 880), (560, 720)
            d.ellipse((qb[0] - 34, qb[1] - 34, qb[0] + 34, qb[1] + 34), fill=ROYAL); text(d, qb, "17", A(34), WHITE, "mm")
            d.ellipse((wr[0] - 34, wr[1] - 34, wr[0] + 34, wr[1] + 34), fill=GREY); text(d, wr, "WR", M(22, 800), WHITE, "mm")
            k1 = ease((lt - sp) / 0.6)
            d.line((qb[0], qb[1], qb[0] + (wr[0] - qb[0]) * k1, qb[1] + (wr[1] - qb[1]) * k1), fill=ROYAL, width=8)
            text(d, (330, 770), "PASS", M(26, 800), ROYAL, "mm")
            sb = at("three", "pitched") - 0.3
            if lt > sb:
                k2 = ease((lt - sb) / 0.5); p2 = (620, 880)
                for t in range(0, int(12 * k2)):
                    xx = wr[0] + (p2[0] - wr[0]) * t / 12; yy = wr[1] + (p2[1] - wr[1]) * t / 12
                    d.ellipse((xx - 5, yy - 5, xx + 5, yy + 5), fill=RED)
                text(d, (660, 790), "PITCH", M(26, 800), RED, "lm")
            sc = at("three", "scored") - 0.3
            if lt > sc:
                k3 = ease((lt - sc) / 0.5); p2 = (620, 880); end = (W - 165, 880)
                d.line((p2[0], p2[1], p2[0] + (end[0] - p2[0]) * k3, p2[1]), fill=ROYAL, width=8)
        cards = [("PASSING TD", ROYAL, at("three", "touchdown") - 0.3), ("RECEIVING TD", RED, at("three", "AND") - 0.2)]
        for i, (lab, col, st) in enumerate(cards):
            if lt < st: continue
            kk = back((lt - st) / 0.3); x0 = 60 + i * 490; y0 = 1000 + int((1 - min(1, kk)) * 300)
            d.rounded_rectangle((x0, y0, x0 + 470, y0 + 130), 22, fill=col)
            text(d, (x0 + 235, y0 + 65), lab, A(48), WHITE, "mm")
        s0 = at("three", "0") - 0.3
        if lt > s0:
            card(d, (60, 1160, W - 60, 1270))
            text(d, (100, 1215), "Receptions credited:", M(36, 700), INK, "lm")
            punch(d, (W - 110, 1215), "0", 90, lt, s0, RED, anchor="rm")
        stamp(img, "FIRST QB EVER", W // 2, 1390, lt, at("three", "first") - 0.1, ROYAL, 70, -5, fill=WHITE)

    elif sid == "four":
        header(d, 4)
        s = at("four", "Most") - 0.3
        if lt > s:
            title(d, 430, [[("Most rushing TDs", "ink")], [("by a QB, ever", ("box", ROYAL))]], 74, 1.0, 0)
        rows = [("CAM NEWTON", 145, GREY, at("four", "145") - 0.4), ("JOSH ALLEN", 121, RED, at("four", "121") - 0.4)]
        for i, (nm, n, col, st) in enumerate(rows):
            if lt < st: continue
            y0 = 700 + i * 200
            card(d, (60, y0, W - 60, y0 + 170))
            text(d, (100, y0 + 45), nm + " · games to reach 75", M(28, 700), GREY, "lm")
            bw = int(600 * ease((lt - st) / 0.6) * n / 145)
            d.rounded_rectangle((100, y0 + 85, 100 + max(bw, 30), y0 + 140), 14, fill=col)
            text(d, (W - 100, y0 + 112), str(count(lt, st, 0.6, n)), A(80), INK, "rm")
        g0 = at("four", "145") - 0.2
        if lt > g0:
            polaroid(img, v, "allen_c", 250, 1290, 260, 300, -6, prog, back((lt - g0) / 0.35), caption="Bills QB")
        g = at("four", "121") - 0.1
        if lt > g:
            stamp(img, "24 FEWER GAMES", 720, 1250, lt, g, RED, 56, 5, fill=WHITE)
            text(ImageDraw.Draw(img), (720, 1390), "then passed him with No. 76", M(30, 700), INK, "mm")

    elif sid == "take":
        d.rectangle((0, 200, W, 1470), fill=ROYAL)
        d.rounded_rectangle((60, 250, 520, 350), 20, fill=RED)
        text(d, (290, 302), "THE TAKE:", A(64), WHITE, "mm")
        f = A(74)
        lines = ["The most DANGEROUS", "goal-line weapon", "in NFL history."]
        g0 = at("take", "dangerous") - 0.5
        for i, s in enumerate(lines):
            st = g0 + i * 0.12
            if lt < st: continue
            k = min(1.0, ease((lt - st) / 0.25))
            text(d, (60 - int((1 - k) * 80), 430 + i * 100), s, f, WHITE, "lm")
        items = [("6", "TDs in a game · twice", at("take", "Not") - 0.3), ("1st", "QB to pass, run & catch a TD", at("take", "QB") - 0.3),
                 ("-24", "games vs Cam to 75", at("take", "24") - 0.3)]
        for i, (big, small, st) in enumerate(items):
            if lt < st: continue
            k = back((lt - st) / 0.3); y = 780 + i * 150; x0 = 60 + int((1 - min(1, k)) * 600)
            d.rounded_rectangle((x0, y, x0 + 600, y + 130), 20, fill=WHITE)
            text(d, (x0 + 30, y + 65), big, A(64), RED, "lm")
            text(d, (x0 + 170, y + 65), small, M(25, 700), INK, "lm")
        b = cut("allen_b", 560)
        nsticker(img, b, W - b.width + 90, 1470 - b.height, RED)

    elif sid == "outro":
        title(d, 230, [[("Which one sounds", "ink")], [("the most FAKE?", ("box", RED))]], 92, a, dy)
        polaroid(img, v, "allen_a", 300, 840, 380, 470, -5, prog, back(lt / 0.35), caption="Josh Allen")
        rows = [("6 TDs… and lost", RED), ("3+3 games: only him", ROYAL), ("TD pass + TD catch", RED), ("75 in 121 games", ROYAL)]
        for i, (s, col) in enumerate(rows):
            st = 0.4 + i * 0.2
            if lt < st: continue
            k = back((lt - st) / 0.3); y = 560 + i * 160; x0 = 570 + int((1 - min(1, k)) * 500)
            card(d, (x0, y, W - 40, y + 130))
            d.ellipse((x0 + 18, y + 32, x0 + 84, y + 98), fill=col)
            text(d, (x0 + 51, y + 65), str(i + 1), A(38), WHITE, "mm")
            text(d, (x0 + 96, y + 65), s, M(24, 800), INK, "lm")
        if lt > at("outro", "follow") - 0.2:
            text(d, (W // 2, 1290), "Comment 1, 2, 3 or 4 · Follow @sportssauce", M(32, 700), GREY, "mm")

    draw_credits(ImageDraw.Draw(img), sid)
