"""Guess the WNBA Player from 3 stats: A'ja Wilson — charcoal felt + neon gold + Aces red, playing-card theme
(each clue is a card dealt face-up, corner indices, drifting card-back backdrop), right-side silhouette, silent."""
import os, math, json as _json
import ss2
import ep_fake3 as fk
from cutouts import load_cut, nice_sticker as _ns

HERE = os.path.dirname(os.path.abspath(__file__))
CHAR1 = (28, 30, 36); CHAR2 = (10, 11, 15); NEON = (255, 205, 60); RED = (214, 32, 52); WHITE = (255, 255, 255)
INK = (14, 12, 14); SOFT = (176, 172, 180); PANEL = (38, 40, 50); CARD = (248, 244, 234)
ss2.TH.clear()
ss2.set_theme(style="dark", dots=(0, 0, 0), logo=NEON, card=PANEL, neg=NEON, music="beat", bg1=CHAR1, bg2=CHAR2,
              acc=NEON, white=WHITE, ink=INK, grey=SOFT, bar=NEON, handle=WHITE, src=(140, 138, 150),
              credit_size=18, jersey_alpha=0, music_level=0.35, sfx_level=0.3,
              font_head=f"{HERE}/fonts/Anton.ttf", font_body=f"{HERE}/fonts/Montserrat.ttf")
from ss2 import *
from PIL import Image, ImageDraw, ImageFilter, ImageFont

NAME = "guesswilson"
DATE = ""
JERSEY = ""
SOURCE = "Stats: WNBA.com · AP · ESPN · NBA.com · SI · CBS Sports"
fk.NAME = NAME
fk.FOCUS.update({"wilson_a": (0.45, 0.22)})
GAP = {}
SUIT = lambda s: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", s)


def nice_sticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return _ns(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); _ns(c, layer, x, y, shadow); img.paste(c, (0, 0), c)


SCENES = [
    ("hook", "", "3 cards. 1 WNBA star. Can you name her?"),
    ("c1", "", "Card 1: 53 points in one game. Tied for the WNBA record."),
    ("c2", "", "Card 2: The first player ever to score 1,000 points in a WNBA season."),
    ("c3", "", "Card 3: 5 MVP awards. The most in WNBA history."),
    ("count", "", "Lock it in."),
    ("reveal", "", "It's A'ja Wilson!"),
    ("take", "", "The take: A'ja Wilson is already the WNBA's GOAT. Nobody else has more than 3 MVPs."),
    ("outro", "", "Which card gave it away? Comment 1, 2 or 3."),
]
DUR = {"hook": 3.6, "c1": 6.2, "c2": 6.4, "c3": 6.2, "count": 3.2, "reveal": 5.0, "take": 8.6, "outro": 4.6}
CLUE_T = 4.6

CUES = [("hook", "boom", 0.1), ("hook", "whoosh", 0.9), ("hook", "whoosh", 1.2), ("hook", "whoosh", 1.5)]
for c in ("c1", "c2", "c3"):
    CUES += [(c, "whoosh", 0.05), (c, "boom", 0.6)] + [(c, "tick", 1.0 + i) for i in range(5)]
CUES += [("c3", "crowd", 2.4)]
CUES += [("count", "tick", 0.1), ("count", "tick", 1.1), ("count", "tick", 2.1), ("count", "riser", 1.6)]
CUES += [("reveal", "boom", 0.05), ("reveal", "crowd", 0.25), ("take", "whoosh", 0.1), ("take", "boom", 1.9), ("outro", "tick", 0.4)]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {s: ["wilson_a"] for s in ("hook", "c1", "c2", "c3", "count", "reveal", "take")}


def credit_line(sid): return ""


def draw_credits(d, sid):
    names = [PHOTO_CREDITS[s] for s in SCENE_PHOTOS.get(sid, [])]
    if names:
        text(d, (W // 2, 1700), "Photo: " + " · ".join(names) + ", via Wikimedia Commons", M(24, 600), SOFT, "mm")


CUT = f"{HERE}/photos_{NAME}/_wilson_a_cut.png"
_sil = {}


def silhouette(height):
    if height not in _sil:
        c = load_cut(CUT, height)
        a = c.split()[3]
        pad = 44
        L = Image.new("RGBA", (c.width + pad * 2, c.height + pad * 2), (0, 0, 0, 0))
        g = Image.new("RGBA", L.size, RED + (0,)); ga = Image.new("L", L.size, 0); ga.paste(a, (pad, pad))
        ga = ga.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(16))
        g.putalpha(ga); L = Image.alpha_composite(L, g)
        s = Image.new("RGBA", c.size, (18, 17, 22, 255)); s.putalpha(a)
        L.alpha_composite(s, (pad, pad))
        _sil[height] = L
    return _sil[height]


def mystery(img, height, cx, lt):
    s = silhouette(height)
    x = cx - s.width // 2; y = H - s.height + 60
    img.paste(s, (x, y), s)
    d = ImageDraw.Draw(img)
    pulse = 1 + 0.05 * math.sin(lt * 6)
    text(d, (cx, y + int(s.height * 0.2)), "?", A(int(190 * pulse)), NEON, "mm", stroke=6, sfill=INK)
    return d


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def felt(img, lt):
    """faint diagonal felt weave + a few drifting card backs."""
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    for k in range(-H, W, 70):
        od.line((k, 0, k + H, H), fill=(255, 255, 255, 6), width=2)
    for i, (bx, by, rot) in enumerate([(120, 1380, -18), (930, 1180, 14), (980, 160, -10)]):
        cb = Image.new("RGBA", (220, 310), (0, 0, 0, 0)); cd = ImageDraw.Draw(cb)
        cd.rounded_rectangle((4, 4, 216, 306), 22, outline=NEON + (36,), width=5)
        cd.rounded_rectangle((24, 24, 196, 286), 14, outline=RED + (40,), width=4)
        cd.text((110, 155), "♠", font=SUIT(90), fill=NEON + (30,), anchor="mm")
        cb = cb.rotate(rot + 4 * math.sin(lt * 0.7 + i), expand=True, resample=Image.BICUBIC)
        ov.paste(cb, (bx - cb.width // 2, by - cb.height // 2 + int(10 * math.sin(lt * 0.5 + i))), cb)
    img.paste(ov, (0, 0), ov)
    return ImageDraw.Draw(img)


def play_card(img, lt, n, label, big, sub, tag=None, tag_at=1.8, big_size=200):
    """a big playing card dealt in from the top-left with a spin, corner indices n + suit."""
    k = min(1.0, back((lt - 0.15) / 0.4)) if lt > 0.15 else 0
    cw, ch = 860, 660
    card = Image.new("RGBA", (cw + 40, ch + 40), (0, 0, 0, 0)); cd = ImageDraw.Draw(card)
    cd.rounded_rectangle((26, 30, cw + 26, ch + 30), 40, fill=(0, 0, 0, 120))
    cd.rounded_rectangle((14, 14, cw + 14, ch + 14), 40, fill=CARD, outline=NEON, width=8)
    suit = "♠♥♦"[n - 1]; scol = INK if n == 1 else RED
    cd.text((70, 64), str(n), font=A(70), fill=scol, anchor="mm")
    cd.text((70, 130), suit, font=SUIT(52), fill=scol, anchor="mm")
    cd.text((cw - 42, ch - 36), str(n), font=A(70), fill=scol, anchor="mm")
    cd.text((cw - 42, ch - 102), suit, font=SUIT(52), fill=scol, anchor="mm")
    cd.text((cw // 2 + 14, 96), label, font=M(34, 800), fill=(110, 100, 96), anchor="mm")
    cd.text((cw // 2 + 14, 300), big, font=A(big_size), fill=INK, anchor="mm")
    cd.text((cw // 2 + 14, 490), sub, font=M(40, 800), fill=RED, anchor="mm")
    rot = (1 - k) * -28 + 2.5
    card = card.rotate(rot, expand=True, resample=Image.BICUBIC)
    cx = int(W // 2 - (1 - k) * 700); cy = int(620 - (1 - k) * 500)
    img.paste(card, (cx - card.width // 2, cy - card.height // 2), card)
    d = ImageDraw.Draw(img)
    if tag and lt > tag_at:
        pill(d, W // 2, 995, tag, 38, fg=INK, bgc=NEON, anchor="m")
    return d


def hand_strip(d, n, dy):
    """top: 'CARD n/3' chip + three mini cards (face-up once dealt)."""
    d.rounded_rectangle((80, 150 + dy, 390, 236 + dy), 18, fill=NEON)
    text(d, (235, 194 + dy), f"CARD {n}/3", A(58), INK, "mm")
    for i in range(3):
        x = W - 330 + i * 86
        if i < n:
            d.rounded_rectangle((x, 140 + dy, x + 68, 246 + dy), 10, fill=CARD, outline=NEON, width=3)
            d.text((x + 34, 194 + dy), "♠♥♦"[i], font=SUIT(40), fill=INK if i == 0 else RED, anchor="mm")
        else:
            d.rounded_rectangle((x, 140 + dy, x + 68, 246 + dy), 10, fill=(60, 30, 40), outline=(110, 70, 80), width=3)


def countdown(d, lt, st, y):
    k = max(0.0, min(1.0, (lt - st) / CLUE_T))
    d.rounded_rectangle((110, y, W - 110, y + 22), 11, fill=(62, 58, 70))
    w = int((W - 220) * (1 - k))
    if w > 22: d.rounded_rectangle((110, y, 110 + w, y + 22), 11, fill=NEON)
    secs = max(0, int(math.ceil(CLUE_T * (1 - k))))
    text(d, (W - 110, y + 58), f"{secs}s", A(48), NEON, "rm")
    text(d, (110, y + 58), "YOUR GUESS?", M(30, 800), SOFT, "lm")


def stamp2(img, s, cx, cy, lt, start, col, size=90, rot=-4):
    if lt < start: return
    b = ease((lt - start) / 0.22)
    f = A(size); dd = ImageDraw.Draw(Image.new("RGB", (5, 5)))
    w = tw(dd, s, f) + 70; h = int(size * 1.9)
    st = Image.new("RGBA", (w, h), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
    sd.rounded_rectangle((6, 6, w - 7, h - 7), 18, fill=INK)
    sd.rounded_rectangle((6, 6, w - 7, h - 7), 18, outline=col, width=10)
    sd.text((w // 2, h // 2 + int(size * 0.12)), s, font=f, fill=col, anchor="mm")
    sc = 1.6 - 0.6 * b
    st = st.resize((int(w * sc), int(h * sc))).rotate(rot, expand=True, resample=Image.BICUBIC)
    img.paste(st, (cx - st.width // 2, cy - st.height // 2), st)


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)
    d = felt(img, lt)

    if sid == "hook":
        k = min(1.0, back(lt / 0.4))
        d = mystery(img, 1180, W // 2 + 180, lt)
        text(d, (90, 260 + dy), "3 CARDS.", A(int(130 * (0.6 + 0.4 * k))), WHITE, "lm", stroke=4, sfill=INK)
        text(d, (90, 410 + dy), "1 WNBA STAR.", A(int(130 * (0.6 + 0.4 * k))), NEON, "lm", stroke=4, sfill=INK)
        # three face-down cards fanned in one by one
        for i in range(3):
            st = 0.9 + i * 0.3
            if lt < st: continue
            kk = min(1.0, back((lt - st) / 0.3))
            cb = Image.new("RGBA", (190, 270), (0, 0, 0, 0)); cd = ImageDraw.Draw(cb)
            cd.rounded_rectangle((4, 4, 186, 266), 18, fill=(120, 18, 34), outline=NEON, width=6)
            cd.rounded_rectangle((20, 20, 170, 250), 12, outline=(255, 205, 60, 120), width=3)
            cd.text((95, 135), "?", font=A(110), fill=NEON, anchor="mm")
            cb = cb.rotate(-14 + i * 14, expand=True, resample=Image.BICUBIC)
            x = 170 + i * 150; y = int(720 + abs(i - 1) * 24 + (1 - kk) * 600)
            img.paste(cb, (x - cb.width // 2, y - cb.height // 2), cb)
        d = ImageDraw.Draw(img)

    elif sid in ("c1", "c2", "c3"):
        n = int(sid[1])
        d = mystery(img, 760, W - 230, lt)
        hand_strip(d, n, dy)
        if sid == "c1":
            d = play_card(img, lt, 1, "ONE GAME · 2023", "53 POINTS", "tied for the WNBA record", "ONLY 3 PLAYERS HAVE EVER SCORED 53")
        elif sid == "c2":
            d = play_card(img, lt, 2, "ONE SEASON · 2024", "1,000 PTS", "the first player ever", "THE OLD RECORD WAS 939", 1.8, 210)
        else:
            d = play_card(img, lt, 3, "CAREER AWARDS", "5 MVPs", "the most in WNBA history", "FIRST TO WIN 3 IN A ROW", 1.8, 230)
        countdown(d, lt, 0.6, 1080)

    elif sid == "count":
        d = mystery(img, 1000, W // 2 + 160, lt)
        text(d, (90, 260 + dy), "LOCK IT", A(140), WHITE, "lm")
        text(d, (90, 410 + dy), "IN.", A(140), NEON, "lm")
        nn = max(1, 3 - int(lt))
        kk = back((lt % 1.0) / 0.3)
        d.rounded_rectangle((110, 560, 330, 870), 24, fill=CARD, outline=NEON, width=10)
        text(d, (220, 715), str(nn), A(int(200 * min(1.1, 0.5 + 0.5 * kk))), RED, "mm")

    elif sid == "reveal":
        c = load_cut(CUT, 1200)
        nice_sticker(img, c, (W - c.width) // 2 + 120, H - c.height + 40, RED)
        fade = Image.new("RGBA", (W, 380), (0, 0, 0, 0)); fd = ImageDraw.Draw(fade)
        for i in range(380): fd.line((0, i, W, i), fill=CHAR2 + (int(235 * min(1, i / 260)),))
        img.paste(fade, (0, H - 380), fade)
        d = ImageDraw.Draw(img)
        stamp2(img, "A'JA WILSON!", W // 2, 300, lt, 0.05, NEON, 100, -4)
        d = ImageDraw.Draw(img)
        if lt > 0.9:
            pill(d, 300, 490, "LAS VEGAS ACES · No. 22", 40, fg=WHITE, bgc=RED, anchor="m")
        if lt > 1.6:
            pill(d, 300, 575, "5x MVP · 2020-22-24-25-26", 36, fg=INK, bgc=NEON, anchor="m")

    elif sid == "take":
        fk.polaroid(img, v, "wilson_a", W - 250, 1260, 300, 390, 5, prog, back((lt - 0.2) / 0.35))
        x0 = slide(lt, 0.1, 900)
        d = ImageDraw.Draw(img)
        d.rounded_rectangle((60 + x0, 190, W - 60 + x0, 990), 30, fill=PANEL, outline=NEON, width=6)
        d.rounded_rectangle((100 + x0, 230, 430 + x0, 325), 16, fill=RED)
        text(d, (265 + x0, 278), "THE TAKE:", A(66), WHITE, "mm")
        text(d, (100 + x0, 400), "A'JA WILSON IS", A(84), WHITE, "lm")
        text(d, (100 + x0, 500), "ALREADY THE", A(84), WHITE, "lm")
        text(d, (100 + x0, 600), "WNBA'S G.O.A.T.", A(96), NEON, "lm")
        # MVP count bars
        rows = [("SWOOPES", 3), ("LESLIE", 3), ("L. JACKSON", 3), ("WILSON", 5)]
        for i, (nm, cnt) in enumerate(rows):
            st = 1.6 + i * 0.35
            if lt < st: continue
            y = 680 + i * 72
            hi = nm == "WILSON"
            text(d, (100 + x0, y + 26), nm, M(32, 800), NEON if hi else SOFT, "lm")
            kk = min(1.0, ease((lt - st) / 0.4))
            for j in range(cnt):
                if j > kk * cnt: break
                bx = 360 + x0 + j * 92
                d.rounded_rectangle((bx, y, bx + 78, y + 52), 10, fill=NEON if hi else (90, 92, 108))
            if kk >= 1: text(d, (360 + x0 + cnt * 92 + 14, y + 26), f"{cnt} MVPs", A(42), NEON if hi else WHITE, "lm")
        if lt > 5.4:
            pill(d, 300, 1080, "Agree or disagree?", 36, fg=INK, bgc=WHITE, anchor="m")

    elif sid == "outro":
        text(d, (W // 2, 250 + dy), "WHICH CARD", A(130), WHITE, "mm")
        text(d, (W // 2, 380 + dy), "GAVE IT AWAY?", A(130), NEON, "mm")
        rows = [("1", "♠", "53 points in one game"), ("2", "♥", "First 1,000-point season"), ("3", "♦", "5 MVPs, most ever")]
        for i, (nn, su, s) in enumerate(rows):
            st = 0.2 + i * 0.25
            if lt < st: continue
            y = 490 + i * 150; x0 = slide(lt, st, 700)
            d.rounded_rectangle((90 + x0, y, W - 90 + x0, y + 124), 24, fill=PANEL)
            d.rounded_rectangle((90 + x0, y, 220 + x0, y + 124), 24, fill=CARD, outline=NEON, width=4)
            text(d, (135 + x0, y + 62), nn, A(56), INK if i == 0 else RED, "mm")
            d.text((185 + x0, y + 62), su, font=SUIT(40), fill=INK if i == 0 else RED, anchor="mm")
            text(d, (255 + x0, y + 62), s, M(44, 800), WHITE, "lm")
        if lt > 1.2:
            pill(d, W // 2, 1030, "Comment 1, 2 or 3 · Follow @sportssauce", 38, fg=INK, bgc=WHITE, anchor="m")

    draw_credits(ImageDraw.Draw(img), sid)
