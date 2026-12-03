"""Statistical Twins: SGA 2024-25 vs Michael Jordan 1990-91 — split screen, Barlow Condensed, silent."""
import os, json as _json
import ss2
HERE = os.path.dirname(os.path.abspath(__file__))
BLUE = (0, 92, 160); BLUE_D = (0, 52, 100); ORANGE = (239, 59, 36)
RED = (186, 12, 47); RED_D = (100, 6, 24); GOLD = (255, 198, 41); WHITE = (255, 255, 255)
INK = (14, 14, 18); SOFT = (225, 230, 240)

from ss2 import *
from PIL import Image, ImageDraw, ImageFilter
import ep_fake3 as fk
ss2.TH.clear()
ss2.set_theme(style="dark", dots=(0,0,0), logo=GOLD, card=WHITE, neg=RED, music="beat", bg1=(20, 20, 26), bg2=(8, 8, 12), acc=GOLD, white=WHITE, ink=INK, grey=SOFT, bar=GOLD,
              handle=WHITE, src=(200, 205, 215), credit_size=18, jersey_alpha=0, music_level=0.35, sfx_level=0.3,
              font_head=f"{HERE}/fonts/BarlowCondensed-Bold.ttf", font_body=f"{HERE}/fonts/BarlowCondensed-SemiBold.ttf")

NAME = "twinsmj"
DATE = ""
JERSEY = ""
SOURCE = "Stats: NBA.com · Basketball-Reference · StatMuse · RealGM · SI · Fox Sports"
fk.FOCUS.update({"sga_a": (0.45, 0.3), "mj_97": (0.6, 0.3)})
GAP = {}

SCENES = [
    ("hook", "", "Two MVP seasons. Almost identical stats. Can you name both players?"),
    ("stats", "", "Per game, regular season. Player A vs Player B."),
    ("troph", "", "Both won the scoring title, MVP, the NBA title AND Finals MVP."),
    ("count", "", "Lock in your guess..."),
    ("revA", "", "Player A: Shai Gilgeous-Alexander, 2024-25 Thunder."),
    ("revB", "", "Player B: Michael Jordan, 1990-91 Bulls."),
    ("club", "", "Only 4 players ever swept the scoring title, MVP and Finals MVP in one season."),
    ("take", "", "The take: SGA's 2025 was a Jordan-level season. Same sweep, and 7 more team wins."),
    ("outro", "", "Whose season was better? Comment A or B and follow Sports Sauce."),
]
DUR = {"hook": 4.0, "stats": 8.6, "troph": 6.6, "count": 3.4, "revA": 4.6, "revB": 4.6,
       "club": 7.2, "take": 6.6, "outro": 4.4}

ROWS = [("PTS", "32.7", "31.5"), ("REB", "5.0", "6.0"), ("AST", "6.4", "5.5"),
        ("STL", "1.7", "2.7"), ("BLK", "1.0", "1.0"), ("FG%", "51.9", "53.9")]
TROPH = ["SCORING TITLE", "MVP", "NBA CHAMPION", "FINALS MVP"]

CUES = [("hook", "boom", 0.1), ("hook", "whoosh", 1.2)]
CUES += [("stats", "tick", 0.5 + i * 0.95) for i in range(len(ROWS))]
CUES += [("troph", "tick", 0.5 + i * 0.8) for i in range(len(TROPH))] + [("troph", "boom", 0.5 + 4 * 0.8)]
CUES += [("count", "tick", 0.2), ("count", "tick", 1.2), ("count", "tick", 2.2), ("count", "riser", 1.8)]
CUES += [("revA", "boom", 0.05), ("revB", "boom", 0.05), ("revB", "crowd", 0.3)]
CUES += [("club", "tick", 0.9 + i * 0.7) for i in range(4)] + [("take", "whoosh", 0.1), ("outro", "tick", 0.4)]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"revA": ["sga_a"], "revB": ["sga_a", "mj_97"], "take": ["sga_a", "mj_97"], "outro": ["sga_a", "mj_97"]}
def credit_line(sid): return ""


def B(size): return A(size)  # Barlow Condensed Bold via font_head


def fit(d, s, size, maxw):
    while size > 20 and tw(d, s, B(size)) > maxw: size -= 2
    return B(size)


def split_bg(img, lt):
    """Left half Thunder blue, right half Bulls red, vertical gradients + diagonal sheen."""
    if not hasattr(split_bg, "cache"):
        im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
        for y in range(H):
            k = y / H
            l = tuple(int(BLUE[i] * (1 - k) + BLUE_D[i] * k) for i in range(3))
            r = tuple(int(RED[i] * (1 - k) + RED_D[i] * k) for i in range(3))
            d.line((0, y, W // 2, y), fill=l); d.line((W // 2, y, W, y), fill=r)
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
        for i in range(-H, W, 120):
            od.line((i, H, i + H * 0.4, 0), fill=(255, 255, 255, 9), width=34)
        im = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")
        d = ImageDraw.Draw(im); d.rectangle((W // 2 - 4, 0, W // 2 + 4, H), fill=WHITE)
        split_bg.cache = im
    img.paste(split_bg.cache)


def vs(d, y, r=62):
    d.ellipse((W // 2 - r, y - r, W // 2 + r, y + r), fill=WHITE, outline=INK, width=6)
    text(d, (W // 2, y + 4), "VS", B(int(r * 1.15)), INK, "mm")


def check(d, cx, cy, s, col=WHITE, w=12):
    d.line((cx - s, cy, cx - s * 0.3, cy + s * 0.7, cx + s, cy - s * 0.8), fill=col, width=w, joint="curve")


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def headers(d, a, dy, y=250):
    text(d, (W // 4, y + dy), "PLAYER A", B(84), WHITE, "mm", stroke=4, sfill=INK)
    text(d, (3 * W // 4, y + dy), "PLAYER B", B(84), WHITE, "mm", stroke=4, sfill=INK)


def qcard(d, cx, y0, lt, st):
    if lt < st: return
    k = back((lt - st) / 0.35); w = int(380 * (0.7 + 0.3 * min(1.2, k))); h = int(w * 1.3)
    d.rounded_rectangle((cx - w // 2, y0, cx + w // 2, y0 + h), 30, outline=WHITE, width=10)
    text(d, (cx, y0 + h // 2), "?", B(int(w * 0.75)), WHITE, "mm")


def draw_credits(d, sid):
    names = [PHOTO_CREDITS[s] for s in SCENE_PHOTOS.get(sid, [])]
    if names:
        text(d, (W // 2, 1700), "Photos: " + " · ".join(names) + ", via Wikimedia Commons", M(25, 600), SOFT, "mm",
             stroke=2, sfill=INK)


def namecard(d, cx, y, l1, l2, l3, col):
    text(d, (cx, y), l1, B(58), WHITE, "mm", stroke=3, sfill=INK)
    text(d, (cx, y + 62), l2, fit(d, l2, 80, W // 2 - 50), GOLD, "mm", stroke=3, sfill=INK)
    pill(d, cx, y + 110, l3, 34, fg=INK, bgc=WHITE, anchor="m")


def draw(v, img, d, sid, lt, dur, a, dy):
    split_bg(img, lt); d = ImageDraw.Draw(img)
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        k = back(lt / 0.4)
        text(d, (W // 2, 300 + dy), "STATISTICAL", B(int(150 * min(1, 0.6 + 0.4 * k))), WHITE, "mm", stroke=6, sfill=INK)
        text(d, (W // 2, 440 + dy), "TWINS", B(int(210 * min(1, 0.6 + 0.4 * k))), GOLD, "mm", stroke=6, sfill=INK)
        qcard(d, W // 4, 640, lt, 0.5); qcard(d, 3 * W // 4, 640, lt, 0.75)
        if lt > 0.75: vs(d, 890)
        if lt > 1.6:
            text(d, (W // 4, 1220), "PLAYER A", B(64), WHITE, "mm", stroke=3, sfill=INK)
            text(d, (3 * W // 4, 1220), "PLAYER B", B(64), WHITE, "mm", stroke=3, sfill=INK)
        if lt > 2.2:
            pill(d, W // 2, 1300, "Both seasons ended with an MVP", 44, fg=INK, bgc=GOLD, anchor="m")

    elif sid == "stats":
        headers(d, a, dy)
        y0 = 360; rh = 150
        for i, (lab, va, vb) in enumerate(ROWS):
            st = 0.4 + i * 0.95
            if lt < st: continue
            y = y0 + i * rh
            ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
            od.rounded_rectangle((40, y, W - 40, y + rh - 18), 22, fill=(0, 0, 0, 70))
            img.paste(ov, (0, 0), ov); d = ImageDraw.Draw(img)
            punch(d, (W // 4, y + 64), va, 116, lt, st, WHITE)
            punch(d, (3 * W // 4, y + 64), vb, 116, lt, st + 0.12, WHITE)
            d.rounded_rectangle((W // 2 - 70, y + 34, W // 2 + 70, y + 98), 32, fill=GOLD)
            text(d, (W // 2, y + 66), lab, B(46), INK, "mm")
        if lt > 6.2:
            pill(d, W // 2, 1290, "Per game · regular season", 36, fg=INK, bgc=WHITE, anchor="m")

    elif sid == "troph":
        text(d, (W // 2, 260 + dy), "SAME SEASON, THEY ALSO WON...", fit(d, "SAME SEASON, THEY ALSO WON...", 90, W - 120), WHITE, "mm", stroke=4, sfill=INK)
        for i, lab in enumerate(TROPH):
            st = 0.5 + i * 0.8
            if lt < st: continue
            y = 380 + i * 190; x0 = slide(lt, st, 900)
            d.rounded_rectangle((60 + x0, y, W - 60 + x0, y + 160), 26, fill=WHITE)
            text(d, (W // 2 + x0, y + 80), lab, B(70), INK, "mm")
            for cx, col in ((150, BLUE), (W - 150, RED)):
                d.ellipse((cx - 52 + x0, y + 28, cx + 52 + x0, y + 132), fill=col)
                check(d, cx + x0, y + 82, 26)
        if lt > 0.5 + 4 * 0.8:
            fk.stamp(img, "BOTH. EVERY ONE.", W // 2, 1250, lt, 0.5 + 4 * 0.8, GOLD, 70, -4, fill=INK)

    elif sid == "count":
        text(d, (W // 2, 330 + dy), "LOCK IN", B(170), WHITE, "mm", stroke=6, sfill=INK)
        text(d, (W // 2, 480 + dy), "YOUR GUESS", B(130), GOLD, "mm", stroke=6, sfill=INK)
        n = max(1, 3 - int(lt))
        k = back((lt % 1.0) / 0.3)
        d.ellipse((W // 2 - 200, 650, W // 2 + 200, 1050), fill=INK, outline=WHITE, width=12)
        text(d, (W // 2, 850), str(n), B(int(320 * min(1.1, 0.5 + 0.5 * k))), GOLD, "mm")
        bw = int((W - 200) * min(1, lt / 3.0))
        d.rounded_rectangle((100, 1140, W - 100, 1180), 20, fill=(0, 0, 0))
        if bw > 20: d.rounded_rectangle((100, 1140, 100 + bw, 1180), 20, fill=GOLD)

    elif sid in ("revA", "revB"):
        headers(d, 1, 0, 230)
        # player A side
        if sid == "revA":
            fk.polaroid(img, v, "sga_a", W // 4, 640, 400, 500, -4, prog, back((lt - 0.05) / 0.35))
            fk.stamp(img, "SGA!", W // 4, 890, lt, 0.4, GOLD, 80, -8, fill=INK)
            d = ImageDraw.Draw(img)
            if lt > 0.8: namecard(d, W // 4, 1010, "SHAI", "GILGEOUS-ALEXANDER", "2024-25 · THUNDER", BLUE)
            qcard(d, 3 * W // 4, 420, lt, 0.0)
            if lt > 1.6: pill(d, W // 4, 1220, "Team: 68-14", 34, fg=WHITE, bgc=ORANGE, anchor="m")
        else:
            fk.polaroid(img, v, "sga_a", W // 4, 640, 400, 500, -4, 1.0, 1.0)
            fk.polaroid(img, v, "mj_97", 3 * W // 4, 640, 400, 500, 4, prog, back((lt - 0.05) / 0.35))
            fk.stamp(img, "MJ!", 3 * W // 4, 890, lt, 0.4, GOLD, 80, 8, fill=INK)
            d = ImageDraw.Draw(img)
            namecard(d, W // 4, 1010, "SHAI", "GILGEOUS-ALEXANDER", "2024-25 · THUNDER", BLUE)
            pill(d, W // 4, 1220, "Team: 68-14", 34, fg=WHITE, bgc=ORANGE, anchor="m")
            if lt > 0.8: namecard(d, 3 * W // 4, 1010, "MICHAEL", "JORDAN", "1990-91 · BULLS", RED)
            if lt > 1.6: pill(d, 3 * W // 4, 1220, "Team: 61-21", 34, fg=WHITE, bgc=INK, anchor="m")
        vs(d, 640, 54)

    elif sid == "club":
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
        od.rectangle((0, 0, W, H), fill=(8, 8, 12, 200)); img.paste(ov, (0, 0), ov); d = ImageDraw.Draw(img)
        text(d, (W // 2, 270 + dy), "ONLY 4 PLAYERS EVER", fit(d, "ONLY 4 PLAYERS EVER", 130, W - 120), GOLD, "mm")
        text(d, (W // 2, 375 + dy), "Scoring title + MVP + Finals MVP, same season", M(44, 600), WHITE, "mm")
        rows = [("KAREEM ABDUL-JABBAR", "1971", (0, 71, 27)), ("MICHAEL JORDAN", "1991 · 92 · 96 · 98", RED),
                ("SHAQUILLE O'NEAL", "2000", (85, 37, 130)), ("SHAI GILGEOUS-ALEXANDER", "2025", BLUE)]
        for i, (nm, yr, col) in enumerate(rows):
            st = 0.9 + i * 0.7
            if lt < st: continue
            y = 480 + i * 200; x0 = slide(lt, st, -900)
            d.rounded_rectangle((60 + x0, y, W - 60 + x0, y + 170), 24, fill=col)
            text(d, (100 + x0, y + 62), nm, B(64), WHITE, "lm")
            text(d, (100 + x0, y + 128), yr, B(52), GOLD, "lm")
        if lt > 4.2:
            pill(d, W // 2, 1300, "Jordan did it 4 times", 38, fg=INK, bgc=GOLD, anchor="m")

    elif sid == "take":
        fk.polaroid(img, v, "sga_a", 250, 1160, 300, 370, -6, 1.0, 1.0)
        fk.polaroid(img, v, "mj_97", W - 250, 1160, 300, 370, 6, 1.0, 1.0)
        d = ImageDraw.Draw(img)
        x0 = slide(lt, 0.1, 900)
        d.rounded_rectangle((60 + x0, 220, W - 60 + x0, 900), 30, fill=WHITE)
        d.rounded_rectangle((100 + x0, 260, 420 + x0, 360), 18, fill=INK)
        text(d, (260 + x0, 312), "THE TAKE:", B(72), GOLD, "mm")
        lines = ["SGA'S 2025 WAS A", "JORDAN-LEVEL SEASON."]
        for i, s in enumerate(lines):
            text(d, (100 + x0, 440 + i * 95), s, fit(d, lines[1], 104, W - 220), INK, "lm")
        if lt > 1.6:
            text(d, (100 + x0, 660), "Same sweep as MJ in 1991:", M(44, 700), INK, "lm")
            text(d, (100 + x0, 720), "scoring title, MVP, ring, Finals MVP.", M(44, 700), INK, "lm")
        if lt > 2.8:
            d.rounded_rectangle((100 + x0, 780, W - 100 + x0, 868), 16, fill=GOLD)
            text(d, (W // 2 + x0, 824), "And his team won 7 more games (68 vs 61)", fit(d, "And his team won 7 more games (68 vs 61)", 50, W - 260), INK, "mm")

    elif sid == "outro":
        text(d, (W // 2, 280 + dy), "WHOSE SEASON", fit(d, "WHOSE SEASON", 160, W - 120), WHITE, "mm", stroke=6, sfill=INK)
        text(d, (W // 2, 420 + dy), "WAS BETTER?", B(150), GOLD, "mm", stroke=6, sfill=INK)
        fk.polaroid(img, v, "sga_a", W // 4, 820, 360, 440, -4, prog, back((lt - 0.1) / 0.35))
        fk.polaroid(img, v, "mj_97", 3 * W // 4, 820, 360, 440, 4, prog, back((lt - 0.25) / 0.35))
        d = ImageDraw.Draw(img)
        pill(d, W // 4, 1110, "A · SGA 2025", 44, fg=WHITE, bgc=INK, anchor="m")
        pill(d, 3 * W // 4, 1110, "B · MJ 1991", 44, fg=WHITE, bgc=INK, anchor="m")
        vs(d, 820, 54)
        if lt > 0.8:
            pill(d, W // 2, 1250, "Comment A or B · Follow @sportssauce", 36, fg=INK, bgc=GOLD, anchor="m")

    draw_credits(ImageDraw.Draw(img), sid)
