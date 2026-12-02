"""Guess the Player: Peyton Manning — light editorial style (evergreen)."""
import os, json as _json
import ss2
import ep_rodman2 as ed
import ep_fake3 as fk
from cutouts import load_cut, nice_sticker as _ns


def nice_sticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return _ns(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); _ns(c, layer, x, y, shadow); img.paste(c, (0, 0), c)

HERE = os.path.dirname(os.path.abspath(__file__))
CREAM = (242, 238, 230); INK = (18, 18, 20); RED = (0, 44, 95); GREEN = (251, 79, 20)
GOLD = (251, 79, 20); GREY = (120, 114, 104); WHITE = (255, 255, 255)
ss2.set_theme(style="light", bg1=CREAM, bg2=CREAM, dots=(220, 214, 202), card=WHITE, acc=RED,
              neg=RED, white=WHITE, grey=GREY, ink=INK, logo=GOLD, bar=RED, handle=INK,
              src=(138, 132, 122), credit_size=17, jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.2,
              font_head=f"{HERE}/fonts/Poppins-ExtraBold.ttf", font_body=f"{HERE}/fonts/Poppins-SemiBold.ttf")
from ss2 import *
from PIL import Image

NAME = "guesspeyton"
DATE = ""
JERSEY = ""
SPEED = 1.12
SOURCE = "Sources: Pro Football Hall of Fame · NFL.com · Fox Sports · SI"
fk.FOCUS.update({"peyton_a": (0.5, 0.3), "peyton_b": (0.5, 0.3)})
title, card = ed.title, ed.card
polaroid, stamp = fk.polaroid, fk.stamp
GAP = {"hook": 0.3, "c1": 0.3, "c2": 0.3, "c3": 0.3, "c4": 0.3, "reveal": 0.35}

SCENES = [
    ("hook",
     "Guess the NFL player from four clues. Lock in your answer before the reveal.",
     "Guess the NFL player from 4 clues. Lock in your answer before the reveal."),
    ("c1",
     "Clue one. He was the number one overall pick in the nineteen ninety-eight NFL draft.",
     "Clue 1. He was the No. 1 overall pick in the 1998 NFL draft."),
    ("c2",
     "Clue two. He won five MVP awards, the most in NFL history.",
     "Clue 2. He won 5 MVP awards, the most in NFL history."),
    ("c3",
     "Clue three. In twenty thirteen he threw fifty-five touchdown passes, still the single-season record.",
     "Clue 3. In 2013 he threw 55 touchdown passes, still the single-season record."),
    ("c4",
     "Clue four. He was the first starting quarterback to win a Super Bowl with two different teams.",
     "Clue 4. He was the first starting quarterback to win a Super Bowl with two different teams."),
    ("reveal",
     "It's Peyton Manning! The Sheriff. Colts and Broncos legend, and a Hall of Famer.",
     "It's Peyton Manning! The Sheriff. Colts and Broncos legend, and a Hall of Famer."),
    ("outro",
     "Which clue gave it away? Comment one, two, three, or four, and follow Sports Sauce for more.",
     "Which clue gave it away? Comment 1, 2, 3, or 4, and follow Sports Sauce for more."),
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


CUES = [("hook", "boom", at("hook", "player")), ("hook", "riser", at("hook", "reveal") - 0.8),
        ("c1", "tick", 0.05), ("c1", "boom", at("c1", "1998")),
        ("c2", "tick", 0.05), ("c2", "boom", at("c2", "5")), ("c2", "tick", at("c2", "history")),
        ("c3", "tick", 0.05), ("c3", "boom", at("c3", "55")), ("c3", "tick", at("c3", "record")),
        ("c4", "tick", 0.05), ("c4", "boom", at("c4", "two")), ("c4", "crowd", at("c4", "teams") - 0.2),
        ("reveal", "boom", 0.05), ("reveal", "crowd", 0.3), ("reveal", "whoosh", at("reveal", "Hall") - 0.3),
        ("outro", "tick", at("outro", "1,")), ("outro", "tick", at("outro", "2,")), ("outro", "tick", at("outro", "3,")),
        ("outro", "tick", at("outro", "4,"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["peyton_c"], "c1": ["peyton_c"], "c2": ["peyton_c"], "c3": ["peyton_c"],
                "c4": ["peyton_c"], "reveal": ["peyton_c"], "outro": ["peyton_a"]}


def credit_line(sid): return ""


def draw_credits(d, sid):
    names = [PHOTO_CREDITS[s] for s in SCENE_PHOTOS.get(sid, [])]
    if not names: return
    extra = ""
    text(d, (W // 2, H - 100), "Photo: " + " · ".join(names) + ", via Wikimedia Commons" + extra, M(17, 600),
         ss2.TH["src"], "mm")


CUT = f"{HERE}/photos_{NAME}/_peyton_c_cut.png"
_sil = {}
def silhouette(height):
    if height not in _sil:
        c = load_cut(CUT, height)
        s = Image.new("RGBA", c.size, INK + (255,)); s.putalpha(c.split()[3])
        s.info["cropped"] = c.info.get("cropped", set())
        _sil[height] = s
    return _sil[height]


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def mystery(img, height, x_right, lt):
    s = silhouette(height)
    x = W - s.width + x_right
    nice_sticker(img, s, x, 1440 - s.height, GOLD)
    d = ImageDraw.Draw(img)
    cx = x + int(s.width * 0.45); cy = 1440 - int(s.height * 0.58)
    text(d, (cx, cy), "?", A(240), GOLD, "mm")
    return ImageDraw.Draw(img)


def clue_title(d, n, a, dy):
    title(d, 230, [[("CLUE ", "ink"), (f"#{n}", ("box", RED))]], 104, a, dy)


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        title(d, 230, [[("Guess the", "ink")], [("PLAYER", ("box", RED))]], 112, a, dy)
        d = mystery(img, 900, 0 - 200, lt)
        if lt > at("hook", "4") - 0.2:
            x0 = 60 - slide(lt, at("hook", "4") - 0.2, 500)
            card(d, (x0, 560, x0 + 400, 760))
            punch(d, (x0 + 40, 660), "4", 150, lt, at("hook", "4") - 0.2, RED, anchor="lm")
            text(d, (x0 + 150, 640), "CLUES", M(40, 800), INK, "lm")
            text(d, (x0 + 150, 690), "1 player", M(28, 700), GREY, "lm")
        stamp(img, "LOCK IT IN", 330, 1000, lt, at("hook", "Lock") , RED, 64, -6, fill=WHITE)

    elif sid in ("c1", "c2", "c3", "c4"):
        n = int(sid[1])
        clue_title(d, n, a, dy)
        d = mystery(img, 820, 140, lt)
        st = 0.35
        x0 = 60 - slide(lt, st, 600)
        if sid == "c1" and lt > st:
            card(d, (x0, 470, x0 + 560, 760))
            text(d, (x0 + 40, 520), "NFL DRAFT 1998", M(28, 700), GREY, "lm")
            punch(d, (x0 + 40, 650), "PICK #1", 110, lt, at("c1", "1998") - 0.4, RED, anchor="lm")
            text(d, (x0 + 40, 725), "No. 1 overall", M(26, 700), INK, "lm")
        elif sid == "c2" and lt > st:
            card(d, (x0, 470, x0 + 560, 760))
            text(d, (x0 + 40, 520), "NFL MVP AWARDS", M(28, 700), GREY, "lm")
            punch(d, (x0 + 40, 640), "5x MVP", 110, lt, at("c2", "5") - 0.2, RED, anchor="lm")
            if lt > at("c2", "most") - 0.2:
                pill(d, x0, 800, "Most in NFL history", 34, fg=WHITE, bgc=GOLD)
        elif sid == "c3" and lt > st:
            card(d, (x0, 470, x0 + 560, 760))
            text(d, (x0 + 40, 520), "2013 SEASON", M(28, 700), GREY, "lm")
            punch(d, (x0 + 40, 640), "55 TD", 110, lt, at("c3", "55") - 0.2, RED, anchor="lm")
            text(d, (x0 + 40, 725), "passing touchdowns", M(26, 700), INK, "lm")
            if lt > at("c3", "record") - 0.4:
                pill(d, x0, 800, "Still the single-season record", 32, fg=WHITE, bgc=GOLD)
        elif sid == "c4" and lt > st:
            card(d, (x0, 470, x0 + 560, 760))
            text(d, (x0 + 40, 520), "SUPER BOWL CHAMPION", M(26, 700), GREY, "lm")
            punch(d, (x0 + 40, 640), "2 TEAMS", 110, lt, at("c4", "two") - 0.2, RED, anchor="lm")
            text(d, (x0 + 40, 725), "as starting QB", M(26, 700), INK, "lm")
            if lt > at("c4", "first") - 0.3:
                pill(d, x0, 800, "The FIRST to do it", 34, fg=WHITE, bgc=GOLD)

    elif sid == "reveal":
        c = load_cut(CUT, 980)
        nice_sticker(img, c, W - c.width + 60, 1440 - c.height, GOLD)
        d = ImageDraw.Draw(img)
        stamp(img, "IT'S PEYTON!", 400, 380, lt, 0.05, RED, 80, -6, fill=WHITE)
        d = ImageDraw.Draw(img)
        if lt > 0.6:
            x0 = 60 - slide(lt, 0.6, 600)
            card(d, (x0, 560, x0 + 470, 800))
            text(d, (x0 + 36, 615), "PEYTON", A(70), INK, "lm")
            text(d, (x0 + 36, 690), "MANNING", M(40, 800), INK, "lm")
            text(d, (x0 + 36, 750), "\"The Sheriff\"", M(26, 700), GREY, "lm")
        if lt > at("reveal", "Hall") - 0.3:
            pill(d, 60, 850, "Hall of Fame · 2021", 38, fg=WHITE, bgc=RED)
        if lt > 1.2:
            for i, s in enumerate(["#1 pick 1998", "5x MVP", "55 TD in 2013", "2x Super Bowl champ"]):
                if lt > 1.2 + i * 0.25:
                    pill(d, 60, 950 + i * 80, s, 30, fg=INK, bgc=WHITE)

    elif sid == "outro":
        title(d, 230, [[("Which clue", "ink")], [("gave it away?", ("box", RED))]], 92, a, dy)
        polaroid(img, v, "peyton_a", 780, 1000, 380, 470, 6, prog, back((lt - 0.1) / 0.35))
        d = ImageDraw.Draw(img)
        clues = [("1", "#1 overall pick"), ("2", "5 MVP awards"), ("3", "55 TD season"), ("4", "SB with 2 teams")]
        for i, (n, s) in enumerate(clues):
            st = 0.2 + i * 0.2
            if lt < st: continue
            y = 540 + i * 170
            x0 = 60 - slide(lt, st, 400)
            card(d, (x0, y, x0 + 520, y + 140))
            d.ellipse((x0 + 24, y + 30, x0 + 104, y + 110), fill=RED if i % 2 == 0 else GREEN)
            text(d, (x0 + 64, y + 72), n, A(44), WHITE, "mm")
            text(d, (x0 + 130, y + 70), s, M(32, 800), INK, "lm")
        if lt > at("outro", "follow") - 0.2:
            text(d, (W // 2, 1340), "Comment 1-4 · Follow @sportssauce", M(32, 700), GREY, "mm")

    draw_credits(ImageDraw.Draw(img), sid)
