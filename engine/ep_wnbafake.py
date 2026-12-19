"""WNBA: 3 stats that sound fake — cream editorial, Valkyries violet + gold + USA red, AI voice, ends with a take."""
import os, math, json as _json
import ss2
import ep_rodman2 as ed
HERE = os.path.dirname(os.path.abspath(__file__))
CREAM = (247, 242, 234); INK = (24, 20, 36); VIOLET = (92, 46, 166); GOLD = (214, 160, 36)
GREY = (118, 110, 120); WHITE = (255, 255, 255); PALE = (232, 224, 236); RED = (190, 32, 48); NAVY = (24, 40, 92)
DREAM = (200, 40, 60)
ss2.set_theme(style="light", bg1=CREAM, bg2=CREAM, dots=(226, 216, 226), card=WHITE, acc=VIOLET,
              neg=RED, white=WHITE, grey=GREY, ink=INK, logo=VIOLET, bar=VIOLET, handle=INK,
              src=(140, 128, 140), credit_size=17, jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.2,
              font_head=f"{HERE}/fonts/Poppins-ExtraBold.ttf", font_body=f"{HERE}/fonts/Poppins-SemiBold.ttf")
from ss2 import *
from PIL import ImageFilter

NAME = "wnbafake"
DATE = ""
JERSEY = ""
SPEED = 1.08
SOURCE = "Sources: TSN · KTVU · Front Office Sports · ESPN · PBS/AP · CBS News · SI"
title, card = ed.title, ed.card
from cutouts import load_cut, nice_sticker
GAP = {"hook": 0.3, "one": 0.3, "two": 0.35, "three": 0.35, "four": 0.3, "five": 0.35, "take": 0.35}

SCENES = [
    ("hook",
     "Three WNBA stats that sound fake. Every one of them is real.",
     "3 WNBA stats that sound fake. Every one of them is real."),
    ("one",
     "In twenty twenty-five, the Golden State Valkyries played their first season ever, and became the first expansion team to make the playoffs in year one.",
     "In 2025, the Golden State Valkyries played their first season ever, and became the first expansion team to make the playoffs in year 1."),
    ("two",
     "In year two, they won the whole thing. Sixty-eight to sixty-three in Game Seven, against the Atlanta Dream. No WNBA expansion team has ever won a title faster.",
     "In year 2, they won the whole thing. 68 to 63 in Game 7, against the Atlanta Dream. No WNBA expansion team has ever won a title faster."),
    ("three",
     "Diana Taurasi won six Olympic gold medals. No basketball player in history has more.",
     "Diana Taurasi won 6 Olympic gold medals. No basketball player in history has more."),
    ("four",
     "Team USA's women have won sixty-one Olympic games in a row, and eight straight gold medals.",
     "Team USA's women have won 61 Olympic games in a row, and 8 straight gold medals."),
    ("five",
     "Their last Olympic loss? Nineteen ninety-two. The WNBA hadn't even played a game yet.",
     "Their last Olympic loss? 1992. The WNBA hadn't even played a game yet."),
    ("take",
     "The take: the Valkyries' title is the wildest of the three. Team USA picks from the best players on the planet. Golden State built a champion from nothing, in two years.",
     "The take: the Valkyries' title is the wildest of the three. Team USA picks from the best players on the planet. Golden State built a champion from nothing, in 2 years."),
    ("outro",
     "Which stat sounds the most fake to you? Tell us below, and follow Sports Sauce.",
     "Which stat sounds the most fake to you? Tell us below, and follow Sports Sauce."),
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
        ("one", "tick", at("one", "2025")), ("one", "boom", at("one", "first", 2)),
        ("two", "riser", 0.0), ("two", "boom", at("two", "68")), ("two", "tick", at("two", "faster")),
        ("three", "boom", at("three", "6")), ("three", "tick", at("three", "No")),
        ("four", "boom", at("four", "61")), ("four", "tick", at("four", "8")),
        ("five", "riser", 0.0), ("five", "boom", at("five", "1992")),
        ("take", "boom", at("take", "wildest")), ("take", "tick", at("take", "nothing")),
        ("outro", "tick", at("outro", "Which")), ("outro", "tick", at("outro", "below"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": [], "one": [], "two": [], "three": [], "four": ["wilson_a"],
                "five": [], "take": [], "outro": ["wilson_a"]}


def credit_line(sid):
    return ""


def draw_credits(d, sid):
    if not SCENE_PHOTOS.get(sid): return
    full = "Photo: A'ja Wilson (Aces) by " + PHOTO_CREDITS["wilson_a"] + ", via Wikimedia Commons"
    text(d, (W // 2, H - 100), full, M(17, 600), ss2.TH["src"], "mm")


def polaroid(img, v, slot, cx, cy, w, h, rot, prog, appear=1.0, caption=None):
    if appear <= 0: return
    ph = v.photos.ken(slot, (w, h), prog, focus=(0.5, 0.3), zoom=(1.0, 1.08))
    pad, bot = 20, 70
    fr = Image.new("RGBA", (w + pad * 2, h + pad + bot), (255, 255, 255, 255))
    fr.paste(ph, (pad, pad))
    if caption:
        fd = ImageDraw.Draw(fr); fd.text((fr.width // 2, h + pad + bot // 2), caption, font=M(28, 700), fill=INK, anchor="mm")
    tape = Image.new("RGBA", (130, 40), (230, 214, 236, 215)).rotate(-8, expand=True)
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


def medal(d, cx, cy, r, on, col=GOLD):
    rib = VIOLET if on else PALE
    d.polygon([(cx - r * 0.55, cy - r * 2.0), (cx - r * 0.1, cy - r * 2.0), (cx + r * 0.25, cy - r * 0.6), (cx - r * 0.2, cy - r * 0.6)], fill=rib)
    d.polygon([(cx + r * 0.55, cy - r * 2.0), (cx + r * 0.1, cy - r * 2.0), (cx - r * 0.25, cy - r * 0.6), (cx + r * 0.2, cy - r * 0.6)], fill=RED if on else PALE)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col if on else PALE)
    if on:
        d.ellipse((cx - r * 0.68, cy - r * 0.68, cx + r * 0.68, cy + r * 0.68), outline=(250, 224, 140), width=4)


def header(d, n, sub):
    # right-aligned violet tab "STAT n/3" + three gold diamonds (new header style)
    y = 222
    d.polygon([(W, y), (W - 400, y), (W - 370, y + 44), (W - 400, y + 88), (W, y + 88)], fill=VIOLET)
    text(d, (W - 60, y + 46), f"STAT {n}/3", A(54), WHITE, "rm")
    for i in range(3):
        cx = 80 + i * 62; cy = y + 44
        d.polygon([(cx, cy - 24), (cx + 24, cy), (cx, cy + 24), (cx - 24, cy)], fill=GOLD if i < n else PALE)
    text(d, (60, y + 140), sub, M(36, 700), GREY, "lm")


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        title(d, 230, [[("3 WNBA stats", "ink")], [("that sound", "ink")], [("FAKE.", ("box", VIOLET))]], 100, a, dy)
        tiles = [("Year 2", "champions", VIOLET), ("6", "Olympic golds", GOLD), ("61", "wins in a row", RED)]
        for i, (big, small, col) in enumerate(tiles):
            st = 0.35 + i * 0.22
            if lt < st: continue
            k = back((lt - st) / 0.3); y = 700 + i * 190; x0 = 60 + int((1 - min(1, k)) * -800)
            card(d, (x0, y, x0 + 640, y + 160))
            d.rounded_rectangle((x0 + 18, y + 18, x0 + 250, y + 142), 18, fill=col)
            text(d, (x0 + 134, y + 80), big, A(62 if len(big) > 3 else 80), WHITE, "mm")
            text(d, (x0 + 280, y + 80), small, M(36, 800), INK, "lm")
        stamp(img, "REAL", 820, 1010, lt, at("hook", "real") - 0.15, VIOLET, 96, -9, fill=WHITE)

    elif sid == "one":
        header(d, 1, "Golden State Valkyries")
        s = at("one", "2025") - 0.3
        if lt > -1:
            kk = back((lt - max(s, 0)) / 0.3) if lt > s else 0
            x0 = 60 + int((1 - min(1, kk)) * -900)
            card(d, (x0, 450, x0 + W - 120, 700), fill=VIOLET, outline=VIOLET)
            text(d, (x0 + 40, 505), "SEASON 1", M(30, 800), (220, 205, 245), "lm")
            text(d, (x0 + 40, 615), "2025", A(140), WHITE, "lm")
            text(d, (x0 + W - 170, 600), "brand-new team", M(34, 800), GOLD, "rm")
        # staircase: built → playoffs → ?
        steps = [("FIRST GAMES", "2025", at("one", "first") - 0.3, PALE, INK),
                 ("PLAYOFFS", "2025", at("one", "playoffs") - 0.3, GOLD, INK),
                 ("TITLE?", "2026", at("one", "year", 1) + 0.2, (236, 230, 244), GREY)]
        for i, (lab, yr, st, col, tc) in enumerate(steps):
            if lt < st: continue
            k = back((lt - st) / 0.3)
            x = 60 + i * 330; top = 1160 - i * 150; h = 1360 - top
            yo = int((1 - min(1, k)) * 300)
            d.rounded_rectangle((x, top + yo, x + 310, 1360 + yo), 22, fill=col, outline=INK if col != (236, 230, 244) else GREY, width=4)
            text(d, (x + 155, top + 60 + yo), lab, M(30, 800), tc, "mm")
            text(d, (x + 155, top + 110 + yo), yr, M(26, 700), tc, "mm")
        stamp(img, "FIRST EVER", 640, 800, lt, at("one", "first", 2) - 0.05, VIOLET, 70, -6, fill=WHITE)

    elif sid == "two":
        header(d, 1, "Golden State Valkyries · 2026")
        s = at("two", "68") - 0.5
        if lt > s:
            kk = back((lt - s) / 0.3); y0 = 460 + int((1 - min(1, kk)) * 600)
            d.rounded_rectangle((60, y0, W - 60, y0 + 480), 28, fill=INK, outline=GOLD, width=6)
            text(d, (W // 2, y0 + 64), "WNBA FINALS · GAME 7 · FINAL", M(32, 800), (200, 190, 215), "mm")
            g = at("two", "68") - 0.2
            gs = count(lt, g, 0.8, 68); at_ = count(lt, g, 0.8, 63)
            text(d, (300, y0 + 170), "VALKYRIES", M(38, 800), (190, 160, 245), "mm")
            text(d, (W - 300, y0 + 170), "DREAM", M(38, 800), (240, 120, 130), "mm")
            text(d, (300, y0 + 320), str(gs), A(200), WHITE, "mm")
            text(d, (W - 300, y0 + 320), str(at_), A(200), (150, 145, 160), "mm")
            text(d, (W // 2, y0 + 320), "–", A(120), (120, 110, 130), "mm")
        c = at("two", "Atlanta") + 0.2
        if lt > c:
            pill(d, 60, 1030, "CHAMPIONS in year 2", 44, fg=WHITE, bgc=VIOLET)
        stamp(img, "FASTEST EVER", W // 2, 1240, lt, at("two", "faster") - 0.2, VIOLET, 84, -5, fill=WHITE)

    elif sid == "three":
        header(d, 2, "Diana Taurasi · Team USA")
        s = at("three", "6") - 0.3
        n = 0
        if lt > s:
            n = min(6, int((lt - s) / 0.18) + 1)
        card(d, (60, 450, W - 60, 900))
        text(d, (100, 500), "OLYMPIC GOLD MEDALS", M(30, 800), GREY, "lm")
        for j in range(6):
            cx = 160 + j * 152; cy = 690
            medal(d, cx, cy, 56, j < n)
        if lt > s:
            punch(d, (W // 2, 1080), str(n), 260, lt, s, GOLD)
        st = at("three", "No") - 0.3
        stamp(img, "MOST IN BASKETBALL HISTORY", W // 2, 1300, lt, st, VIOLET, 50, -4, fill=WHITE)

    elif sid == "four":
        header(d, 3, "Team USA women · Olympics")
        s = at("four", "61") - 0.4
        nfill = 0
        if lt > s:
            nfill = min(61, int((lt - s) / 0.03) + 1)
        card(d, (60, 450, 700, 1010))
        text(d, (100, 500), "STRAIGHT OLYMPIC WINS", M(28, 800), GREY, "lm")
        for j in range(66):
            r, c = divmod(j, 6)
            if r >= 11: break
            cx = 130 + c * 56 + (r % 2) * 0; cy = 560 + r * 40
            # 6 per row, 11 rows => fill up to 61
            col = VIOLET if j < nfill else PALE
            if j >= 61 and j < 66: col = (246, 242, 246)
            d.ellipse((cx - 17, cy - 17, cx + 17, cy + 17), fill=col)
        if lt > s:
            text(d, (520, 800), str(nfill), A(130), VIOLET, "mm")
            text(d, (520, 890), "in a row", M(30, 800), INK, "mm")
        g = at("four", "8") - 0.3
        if lt > g:
            card(d, (60, 1040, 700, 1250))
            text(d, (100, 1085), "STRAIGHT GOLDS", M(28, 800), GREY, "lm")
            k = min(8, int((lt - g) / 0.12) + 1)
            for j in range(8):
                medal(d, 110 + j * 76, 1200, 26, j < k)
        b = cut("wilson_a", 900)
        kk = min(1.0, back(lt / 0.45)); y = 1440 - b.height + int((1 - kk) * 700)
        nsticker(img, b, W - b.width + 150, y, VIOLET); d = ImageDraw.Draw(img)
        if lt > 0.8:
            pill(d, 560, 1330, "A'ja Wilson: 21 pts in 2024 final", 28, fg=WHITE, bgc=RED)

    elif sid == "five":
        header(d, 3, "Team USA women · Olympics")
        s = at("five", "1992") - 0.3
        if lt > 0.1:
            text(d, (W // 2, 520), "LAST OLYMPIC LOSS", M(40, 800), GREY, "mm")
        if lt > s:
            punch(d, (W // 2, 680), "1992", 230, lt, s, RED)
        # timeline 1992 -> 2024
        tl = at("five", "WNBA") - 0.4
        if lt > tl:
            k = ease((lt - tl) / 0.8)
            x0, x1, y = 100, W - 100, 1000
            d.line((x0, y, x0 + int((x1 - x0) * k), y), fill=INK, width=8)
            marks = [(1992, "Last loss", RED), (1997, "WNBA's 1st season", VIOLET), (2024, "61-0 since", GOLD)]
            for yr, lab, col in marks:
                fx = (yr - 1992) / (2024 - 1992)
                if fx > k + 0.001: continue
                x = x0 + int((x1 - x0) * fx)
                d.ellipse((x - 22, y - 22, x + 22, y + 22), fill=col)
                up = yr == 1997
                text(d, (x, y - 70 if up else y + 70), str(yr), A(54), col, "mm")
                anc = "lm" if yr == 1992 else ("rm" if yr == 2024 else "mm")
                xx = x - 22 if yr == 1992 else (x + 22 if yr == 2024 else x)
                text(d, (xx, y - 125 if up else y + 125), lab, M(28, 800), INK, anc)
        stamp(img, "BEFORE THE WNBA EXISTED", W // 2, 1320, lt, at("five", "game") - 0.3, VIOLET, 52, -4, fill=WHITE)

    elif sid == "take":
        d.rectangle((0, 200, W, H - 200), fill=VIOLET)
        d.rounded_rectangle((60, 250, 520, 350), 20, fill=GOLD)
        text(d, (290, 302), "THE TAKE:", A(64), INK, "mm")
        lines = ["Valkyries' title", "is the WILDEST", "of the three."]
        g0 = at("take", "Valkyries") - 0.4
        for i, s in enumerate(lines):
            st = g0 + i * 0.12
            if lt < st: continue
            k = min(1.0, ease((lt - st) / 0.25))
            text(d, (60 - int((1 - k) * 80), 440 + i * 105), s, A(86), GOLD if i == 1 else WHITE, "lm")
        u = at("take", "USA") - 0.3
        if lt > u:
            card(d, (60, 800, W - 60, 960), fill=(70, 34, 128), outline=(70, 34, 128))
            text(d, (100, 850), "TEAM USA", M(28, 800), (210, 195, 240), "lm")
            text(d, (100, 910), "picks from the best on the planet", M(34, 800), WHITE, "lm")
        items = [("YEAR 1", "first expansion team in the playoffs", at("take", "built") - 0.3),
                 ("YEAR 2", "champions · 68-63 in Game 7", at("take", "nothing") - 0.2)]
        for i, (big, small, st) in enumerate(items):
            if lt < st: continue
            k = back((lt - st) / 0.3); y = 1000 + i * 170; x0 = 60 + int((1 - min(1, k)) * 900)
            d.rounded_rectangle((x0, y, x0 + W - 120, y + 145), 22, fill=WHITE)
            text(d, (x0 + 30, y + 72), big, A(60), VIOLET, "lm")
            text(d, (x0 + 290, y + 72), small, M(30, 800), INK, "lm")

    elif sid == "outro":
        title(d, 230, [[("Which one sounds", "ink")], [("MOST fake?", ("box", VIOLET))]], 96, a, dy)
        polaroid(img, v, "wilson_a", 300, 860, 380, 470, -5, prog, back(lt / 0.35), caption="A'ja Wilson")
        rows = [("Valkyries: champs in year 2", VIOLET), ("Taurasi: 6 Olympic golds", GOLD), ("USA: 61 straight wins", RED)]
        for i, (s, col) in enumerate(rows):
            st = 0.4 + i * 0.2
            if lt < st: continue
            k = back((lt - st) / 0.3); y = 600 + i * 170; x0 = 560 + int((1 - min(1, k)) * 400)
            card(d, (x0, y, W - 40, y + 140))
            d.ellipse((x0 + 18, y + 37, x0 + 84, y + 103), fill=col)
            text(d, (x0 + 51, y + 70), str(i + 1), A(38), WHITE, "mm")
            ws = s.split(": ")
            text(d, (x0 + 100, y + 48), ws[0], M(24, 800), GREY, "lm")
            text(d, (x0 + 100, y + 95), ws[1], M(24, 800), INK, "lm")
        if lt > at("outro", "follow") - 0.2:
            text(d, (W // 2, 1290), "Comment below · Follow @sportssauce", M(32, 700), GREY, "mm")

    draw_credits(ImageDraw.Draw(img), sid)
