"""Guess the NBA Player from 3 stats: Nikola Jokic — charcoal + neon ice blue, drifting mountain-ridge backdrop (Mile High),
CENTRED silhouette low in frame, clue cards on top that collapse into a 'clue rail' of chips, circular ring timer + thin bar, silent."""
import os, json as _json
import ss2
import ep_fake3 as fk
from cutouts import load_cut, nice_sticker as _ns

HERE = os.path.dirname(os.path.abspath(__file__))
CHAR1 = (30, 33, 40); CHAR2 = (10, 12, 16); NEON = (92, 206, 255); WHITE = (255, 255, 255)
INK = (10, 14, 20); SOFT = (168, 176, 190); PANEL = (40, 45, 56); GOLD = (255, 198, 39)
ss2.TH.clear()
ss2.set_theme(style="dark", dots=(0, 0, 0), logo=NEON, card=PANEL, neg=NEON, music="beat", bg1=CHAR1, bg2=CHAR2,
              acc=NEON, white=WHITE, ink=INK, grey=SOFT, bar=NEON, handle=WHITE, src=(140, 146, 158),
              credit_size=18, jersey_alpha=0, music_level=0.35, sfx_level=0.3,
              font_head=f"{HERE}/fonts/Anton.ttf", font_body=f"{HERE}/fonts/Montserrat.ttf")
from ss2 import *
from PIL import Image, ImageDraw, ImageFilter

NAME = "guessjokic"
DATE = ""
JERSEY = ""
SOURCE = "Stats: NBA.com · CBS Sports · SI · StatMuse · NBC"
fk.FOCUS.update({"jokic_b": (0.5, 0.3), "jokic_ft": (0.5, 0.3)})
GAP = {}


def nice_sticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return _ns(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); _ns(c, layer, x, y, shadow); img.paste(c, (0, 0), c)


SCENES = [
    ("hook", "", "Name this NBA star in 3 clues."),
    ("c1", "", "Clue 1: picked 41st in the 2014 draft. TV was showing a commercial."),
    ("c2", "", "Clue 2: averaged a triple-double for a whole season. Only the 3rd player ever."),
    ("c3", "", "Clue 3: 3 MVP awards, plus a Finals MVP."),
    ("count", "", "Lock in your answer..."),
    ("reveal", "", "It's Nikola Jokić!"),
    ("take", "", "The take: the greatest draft steal in NBA history."),
    ("outro", "", "Which clue gave it away? Comment 1, 2 or 3."),
]
DUR = {"hook": 3.6, "c1": 6.2, "c2": 6.4, "c3": 6.0, "count": 3.2, "reveal": 5.0, "take": 8.4, "outro": 4.6}
CLUE_T = 5.0

CUES = [("hook", "boom", 0.1), ("hook", "whoosh", 1.0)]
for c in ("c1", "c2", "c3"):
    CUES += [(c, "whoosh", 0.05), (c, "boom", 0.55)] + [(c, "tick", 1.0 + i) for i in range(5)]
CUES += [("c1", "whoosh", 2.4), ("c2", "tick", 2.3), ("c3", "crowd", 2.4)]
CUES += [("count", "tick", 0.1), ("count", "tick", 1.1), ("count", "tick", 2.1), ("count", "riser", 1.6)]
CUES += [("reveal", "boom", 0.05), ("reveal", "crowd", 0.25), ("take", "whoosh", 0.1), ("take", "boom", 2.0), ("outro", "tick", 0.4)]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["jokic_ft"], "c1": ["jokic_ft"], "c2": ["jokic_ft"], "c3": ["jokic_ft"], "count": ["jokic_ft"],
                "reveal": ["jokic_ft"], "take": ["jokic_b"]}


def credit_line(sid): return ""


def draw_credits(d, sid):
    names = [PHOTO_CREDITS[s] for s in SCENE_PHOTOS.get(sid, [])]
    if names:
        text(d, (W // 2, 1690), "Photo: " + " · ".join(names) + ", via Wikimedia Commons", M(24, 600), SOFT, "mm")


CUT = f"{HERE}/photos_{NAME}/_jokic_ft_cut2.png"
_sil = {}


def silhouette(height):
    if height not in _sil:
        c = load_cut(CUT, height)
        a = c.split()[3]
        pad = 40
        L = Image.new("RGBA", (c.width + pad * 2, c.height + pad), (0, 0, 0, 0))
        g = Image.new("RGBA", L.size, NEON + (0,)); ga = Image.new("L", L.size, 0); ga.paste(a, (pad, pad))
        ga = ga.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(16))
        g.putalpha(ga); L = Image.alpha_composite(L, g)
        s = Image.new("RGBA", c.size, (16, 20, 28, 255)); s.putalpha(a)
        L.alpha_composite(s, (pad, pad))
        _sil[height] = L
    return _sil[height]


def floor_fade(img, h=380, top=None):
    fade = Image.new("RGBA", (W, h), (0, 0, 0, 0)); fd = ImageDraw.Draw(fade)
    for i in range(h):
        fd.line((0, i, W, i), fill=CHAR2 + (int(255 * min(1, i / (h * 0.75))),))
    img.paste(fade, (0, (H - 230 - h + 80) if top is None else top), fade)


def mystery(img, height, lt, cx=W // 2):
    s = silhouette(height)
    x = cx - s.width // 2; y = H - 150 - s.height
    img.paste(s, (x, y), s)
    floor_fade(img)
    d = ImageDraw.Draw(img)
    pulse = 1 + 0.06 * math.sin(lt * 5)
    text(d, (cx, y + int(s.height * 0.2)), "?", A(int(200 * pulse)), NEON, "mm", stroke=6, sfill=INK)
    return d


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def mountains(img, lt):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    layers = ((1180, 230, 0.6, 18, 120), (1320, 170, 1.0, 26, 90), (1460, 120, 1.6, 34, 60))
    for base, amp, spd, alpha, step in layers:
        off = (lt * 22 * spd) % (step * 4)
        pts = []
        x = -step * 4 - off; i = 0
        while x < W + step * 4:
            h = amp * (0.45 + 0.55 * abs(math.sin(i * 1.7 + base)))
            pts.append((x, base - (h if i % 2 else h * 0.25)))
            x += step; i += 1
        od.line(pts, fill=NEON + (alpha + 20,), width=4)
        od.polygon(pts + [(pts[-1][0], H), (pts[0][0], H)], fill=NEON + (alpha // 3,))
    # drifting snow specks
    for k in range(40):
        sx = (k * 263 + lt * (20 + k % 5 * 6)) % W
        sy = (k * 157 + lt * (60 + k % 7 * 9)) % 1200
        od.ellipse((sx, sy, sx + 5, sy + 5), fill=(255, 255, 255, 40))
    img.paste(ov, (0, 0), ov)
    return ImageDraw.Draw(img)


def ring_timer(d, lt, st, cx=W - 150, cy=290, r=78):
    k = max(0.0, min(1.0, (lt - st) / CLUE_T))
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(64, 70, 84), width=14)
    if k < 1:
        d.arc((cx - r, cy - r, cx + r, cy + r), -90, -90 + 360 * (1 - k), fill=NEON, width=14)
    secs = max(0, int(math.ceil(CLUE_T * (1 - k))))
    text(d, (cx, cy + 4), str(secs), A(84), WHITE, "mm")
    # thin countdown bar under the card too
    x0, x1, y = 70, W - 70, 860
    d.rectangle((x0, y, x1, y + 10), fill=(60, 66, 80))
    d.rectangle((x0, y, x0 + (x1 - x0) * (1 - k), y + 10), fill=NEON)


RAIL = [("1", "No. 41 PICK"), ("2", "TRIPLE-DOUBLE YEAR"), ("3", "3x MVP")]


def clue_rail(d, upto):
    # earlier clues shrink into chips along the left edge
    for i in range(upto):
        y = 960 + i * 76
        d.rounded_rectangle((60, y, 470, y + 60), 30, fill=(24, 28, 36), outline=NEON, width=3)
        d.ellipse((66, y + 6, 114, y + 54), fill=NEON)
        text(d, (90, y + 31), RAIL[i][0], A(34), INK, "mm")
        text(d, (130, y + 31), RAIL[i][1], M(26, 800), WHITE, "lm")


def clue_card(img, lt, n, label, big, sub, tag=None, tag_at=1.8, big_size=200):
    y0 = slide(lt, 0.25, -700)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((60, 170 + y0, W - 60, 830 + y0), 36, fill=PANEL)
    d.rounded_rectangle((60, 170 + y0, W - 60, 196 + y0), 12, fill=NEON)
    text(d, (110, 290 + y0), f"CLUE {n}", A(96), NEON, "lm")
    for i in range(3):
        d.ellipse((380 + i * 44, 278 + y0, 406 + i * 44, 304 + y0), fill=NEON if i < n else (70, 76, 90))
    text(d, (110, 420 + y0), label, M(34, 800), SOFT, "lm")
    punch(d, (110, 560 + y0), big, big_size, lt, 0.5, WHITE, anchor="lm")
    text(d, (110, 700 + y0), sub, M(38, 800), NEON, "lm")
    if tag and lt > tag_at:
        pill(d, 110, 775 + y0, tag, 34, fg=INK, bgc=GOLD, anchor="l")
    return ImageDraw.Draw(img)


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)
    d = mountains(img, lt)

    if sid == "hook":
        d = mystery(img, 1080, lt)
        k = min(1.0, back(lt / 0.4))
        text(d, (W // 2, 250 + dy), "NAME THIS", A(int(120 * (0.6 + 0.4 * k))), WHITE, "mm")
        text(d, (W // 2, 400 + dy), "NBA GIANT", A(int(180 * (0.6 + 0.4 * k))), NEON, "mm")
        if lt > 1.0:
            x0 = slide(lt, 1.0, 700)
            pill(d, W // 2 + x0, 560, "3 CLUES · 5 SECONDS EACH", 44, fg=INK, bgc=WHITE, anchor="m")

    elif sid in ("c1", "c2", "c3"):
        n = int(sid[1])
        d = mystery(img, 760, lt, cx=W // 2 + 230)
        clue_rail(d, n - 1)
        if sid == "c1":
            d = clue_card(img, lt, 1, "2014 NBA DRAFT", "No. 41", "a 2nd-round pick", "TV WAS SHOWING A TACO BELL AD", 2.4)
        elif sid == "c2":
            d = clue_card(img, lt, 2, "2024-25 SEASON AVERAGES (PTS · REB · AST)", "29.6 · 12.7 · 10.2", "a triple-double for a full season",
                          "ONLY 3RD EVER (OSCAR, WESTBROOK)", 2.2, big_size=124)
        else:
            d = clue_card(img, lt, 3, "MVP AWARDS", "3x MVP", "2021 · 2022 · 2024", "+ 2023 FINALS MVP", 2.2)
        ring_timer(d, lt, 0.6)

    elif sid == "count":
        d = mystery(img, 900, lt)
        text(d, (W // 2, 250 + dy), "LOCK IT IN", A(140), WHITE, "mm")
        nn = max(1, 3 - int(lt))
        kk = back((lt % 1.0) / 0.3)
        cx, cy, r = W // 2, 560, 150
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=PANEL, outline=NEON, width=12)
        text(d, (cx, cy + 6), str(nn), A(int(230 * min(1.1, 0.5 + 0.5 * kk))), NEON, "mm")

    elif sid == "reveal":
        c = load_cut(CUT, 1180)
        nice_sticker(img, c, W // 2 - c.width // 2, H - 150 - c.height + 40, NEON)
        floor_fade(img, 300)
        d = ImageDraw.Draw(img)
        fk.stamp(img, "NIKOLA JOKIĆ!", W // 2, 270, lt, 0.05, NEON, 110, -3, fill=INK)
        d = ImageDraw.Draw(img)
        if lt > 0.9:
            pill(d, W // 2, 430, "3x MVP · 2023 CHAMPION", 42, fg=INK, bgc=WHITE, anchor="m")
        if lt > 1.6:
            pill(d, W // 2, 520, "DRAFTED 41ST BY DENVER", 38, fg=INK, bgc=GOLD, anchor="m")

    elif sid == "take":
        fk.polaroid(img, v, "jokic_b", W - 290, 1170, 360, 420, 5, prog, back((lt - 0.2) / 0.35))
        y0 = slide(lt, 0.1, -900)
        d = ImageDraw.Draw(img)
        d.rounded_rectangle((60, 170 + y0, W - 60, 900 + y0), 36, fill=PANEL)
        d.rounded_rectangle((100, 220 + y0, 440, 312 + y0), 20, fill=NEON)
        text(d, (270, 266 + y0), "THE TAKE:", A(64), INK, "mm")
        text(d, (100, 390 + y0), "THE GREATEST", A(100), WHITE, "lm")
        text(d, (100, 500 + y0), "DRAFT STEAL EVER.", A(100), NEON, "lm")
        cards = (("PICKS 1-40 IN 2014", "1 MVP", "EMBIID (No. 3)", WHITE), ("PICK No. 41", "3 MVPs", "JOKIĆ", NEON))
        for k, (lab, val, who, col) in enumerate(cards):
            if lt < 1.6 + k * 0.6: continue
            cx = 100 + k * 450
            d.rounded_rectangle((cx, 580 + y0, cx + 410, 760 + y0), 20, fill=(22, 26, 34), outline=col, width=4)
            text(d, (cx + 26, 615 + y0), lab, M(26, 800), SOFT, "lm")
            text(d, (cx + 26, 680 + y0), val, A(70), col, "lm")
            text(d, (cx + 26, 735 + y0), who, M(26, 800), WHITE, "lm")
        if lt > 3.4:
            text(d, (100, 820 + y0), "40 players went before him.", M(36, 700), SOFT, "lm")
            text(d, (100, 864 + y0), "He has more MVPs than all of them combined.", M(34, 700), SOFT, "lm")

    elif sid == "outro":
        text(d, (W // 2, 250 + dy), "WHEN DID", A(130), WHITE, "mm")
        text(d, (W // 2, 380 + dy), "YOU GET IT?", A(130), NEON, "mm")
        rows = [("1", "No. 41 pick, 2014"), ("2", "Triple-double season"), ("3", "3x MVP")]
        for i, (nn, s_) in enumerate(rows):
            st = 0.2 + i * 0.25
            if lt < st: continue
            y = 500 + i * 150; x0 = slide(lt, st, -700)
            d.rounded_rectangle((90 + x0, y, W - 90 + x0, y + 124), 62, fill=PANEL)
            d.ellipse((100 + x0, y + 10, 204 + x0, y + 114), fill=NEON)
            text(d, (152 + x0, y + 64), nn, A(60), INK, "mm")
            text(d, (240 + x0, y + 62), s_, M(46, 800), WHITE, "lm")
        if lt > 1.2:
            pill(d, W // 2, 1040, "Comment 1, 2 or 3 · Follow @sportssauce", 38, fg=INK, bgc=WHITE, anchor="m")

    draw_credits(ImageDraw.Draw(img), sid)
