"""Guess the Player: Giannis Antetokounmpo — light editorial style (evergreen)."""
import os, json as _json
import ss2
import ep_rodman2 as ed
import ep_fake3 as fk
from cutouts import load_cut, nice_sticker as _ns


def nice_sticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return _ns(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); _ns(c, layer, x, y, shadow); img.paste(c, (0, 0), c)

HERE = os.path.dirname(os.path.abspath(__file__))
CREAM = (242, 238, 230); INK = (18, 18, 20); RED = (152, 0, 46); GREEN = (0, 71, 27)
GOLD = (249, 160, 27); GREY = (120, 114, 104); WHITE = (255, 255, 255)
ss2.set_theme(style="light", bg1=CREAM, bg2=CREAM, dots=(220, 214, 202), card=WHITE, acc=RED,
              neg=RED, white=WHITE, grey=GREY, ink=INK, logo=GOLD, bar=RED, handle=INK,
              src=(138, 132, 122), credit_size=17, jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.2,
              font_head=f"{HERE}/fonts/Poppins-ExtraBold.ttf", font_body=f"{HERE}/fonts/Poppins-SemiBold.ttf")
from ss2 import *
from PIL import Image

NAME = "guessgiannis"
DATE = ""
JERSEY = ""
SPEED = 1.12
SOURCE = "Sources: AP · ESPN · Sky Sports · theScore"
fk.FOCUS.update({"giannis_b": (0.5, 0.3), "giannis_a": (0.5, 0.25)})
title, card = ed.title, ed.card
polaroid, stamp = fk.polaroid, fk.stamp
GAP = {"hook": 0.3, "c1": 0.3, "c2": 0.3, "c3": 0.3, "c4": 0.3, "reveal": 0.35}

SCENES = [
    ("hook",
     "Guess the player from four clues. Lock in your answer before the reveal.",
     "Guess the player from 4 clues. Lock in your answer before the reveal."),
    ("c1",
     "Clue one. He was the fifteenth pick in the twenty thirteen NBA draft.",
     "Clue 1. He was the 15th pick in the 2013 NBA draft."),
    ("c2",
     "Clue two. He won back-to-back MVP awards, in twenty nineteen and twenty twenty.",
     "Clue 2. He won back-to-back MVP awards, in 2019 and 2020."),
    ("c3",
     "Clue three. That second MVP season, he was also Defensive Player of the Year, joining Michael Jordan and Hakeem Olajuwon.",
     "Clue 3. That second MVP season, he was also Defensive Player of the Year, joining Michael Jordan and Hakeem Olajuwon."),
    ("c4",
     "Clue four. He dropped fifty points in a title-clinching Finals game, ending his team's fifty-year championship drought.",
     "Clue 4. He dropped 50 points in a title-clinching Finals game, ending his team's 50-year championship drought."),
    ("reveal",
     "It's Giannis Antetokounmpo! The Greek Freak, now with the Miami Heat.",
     "It's Giannis Antetokounmpo! The Greek Freak, now with the Miami Heat."),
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
        ("c1", "tick", 0.05), ("c1", "boom", at("c1", "15th")),
        ("c2", "tick", 0.05), ("c2", "tick", at("c2", "2019")), ("c2", "boom", at("c2", "2020")),
        ("c3", "tick", 0.05), ("c3", "boom", at("c3", "Defensive")), ("c3", "tick", at("c3", "Jordan")),
        ("c3", "tick", at("c3", "Olajuwon")),
        ("c4", "tick", 0.05), ("c4", "boom", at("c4", "50")), ("c4", "crowd", at("c4", "drought") - 0.2),
        ("reveal", "boom", 0.05), ("reveal", "crowd", 0.3), ("reveal", "whoosh", at("reveal", "Miami") - 0.3),
        ("outro", "tick", at("outro", "1,")), ("outro", "tick", at("outro", "2,")), ("outro", "tick", at("outro", "3,")),
        ("outro", "tick", at("outro", "4,"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"hook": ["giannis_a"], "c1": ["giannis_a"], "c2": ["giannis_a"], "c3": ["giannis_a"],
                "c4": ["giannis_a"], "reveal": ["giannis_a"], "outro": ["giannis_b"]}


def credit_line(sid): return ""


def draw_credits(d, sid):
    names = [PHOTO_CREDITS[s] for s in SCENE_PHOTOS.get(sid, [])]
    if not names: return
    extra = " (Bucks photo)" if sid in ("reveal", "outro") else ""
    text(d, (W // 2, H - 100), "Photo: " + " · ".join(names) + ", via Wikimedia Commons" + extra, M(17, 600),
         ss2.TH["src"], "mm")


CUT = f"{HERE}/photos_{NAME}/_giannis_a_cut.png"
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
            text(d, (x0 + 40, 520), "NBA DRAFT 2013", M(28, 700), GREY, "lm")
            punch(d, (x0 + 40, 650), "PICK #15", 110, lt, at("c1", "15th") - 0.2, RED, anchor="lm")
            text(d, (x0 + 40, 725), "Not a top-10 pick", M(26, 700), INK, "lm")
        elif sid == "c2" and lt > st:
            card(d, (x0, 470, x0 + 560, 760))
            text(d, (x0 + 40, 520), "BACK-TO-BACK", M(28, 700), GREY, "lm")
            text(d, (x0 + 40, 610), "MVP", A(90), INK, "lm")
            for i, (yr, w) in enumerate([("2019", "2019"), ("2020", "2020")]):
                t0 = at("c2", w) - 0.2
                if lt > t0:
                    pill(d, x0 + 40 + i * 230, 700, yr, 44, fg=WHITE, bgc=RED if i else GREEN, anchor="m" if False else "l")
        elif sid == "c3" and lt > st:
            card(d, (x0, 470, x0 + 580, 640))
            text(d, (x0 + 40, 520), "SAME SEASON", M(28, 700), GREY, "lm")
            text(d, (x0 + 40, 590), "MVP + DPOY", A(64), RED, "lm")
            rows = [("Michael Jordan", "1988", "Jordan"), ("Hakeem Olajuwon", "1994", "Olajuwon"), ("??? ", "2020", "Defensive")]
            if lt > at("c3", "Defensive") - 0.3:
                card(d, (x0, 670, x0 + 580, 1010))
                for i, (nm, yr, w) in enumerate(rows):
                    t0 = at("c3", w) - 0.2
                    if lt < t0: continue
                    y = 730 + (i if i < 2 else 2) * 100
                    text(d, (x0 + 40, y), nm, M(34, 800), INK if i < 2 else RED, "lm")
                    text(d, (x0 + 540, y), yr, A(40), GREY, "rm")
        elif sid == "c4" and lt > st:
            card(d, (x0, 470, x0 + 560, 760))
            text(d, (x0 + 40, 520), "FINALS · CLINCHING GAME", M(26, 700), GREY, "lm")
            punch(d, (x0 + 40, 640), "50 PTS", 110, lt, at("c4", "50") - 0.2, RED, anchor="lm")
            text(d, (x0 + 40, 725), "for the title", M(26, 700), INK, "lm")
            if lt > at("c4", "drought") - 0.4:
                pill(d, x0, 800, "Ended a 50-year drought", 34, fg=INK, bgc=GOLD)

    elif sid == "reveal":
        c = load_cut(CUT, 980)
        nice_sticker(img, c, W - c.width + 60, 1440 - c.height, RED)
        d = ImageDraw.Draw(img)
        stamp(img, "IT'S GIANNIS!", 400, 380, lt, 0.05, RED, 80, -6, fill=WHITE)
        d = ImageDraw.Draw(img)
        if lt > 0.6:
            x0 = 60 - slide(lt, 0.6, 600)
            card(d, (x0, 560, x0 + 470, 800))
            text(d, (x0 + 36, 615), "GIANNIS", A(70), INK, "lm")
            text(d, (x0 + 36, 690), "ANTETOKOUNMPO", M(32, 800), INK, "lm")
            text(d, (x0 + 36, 750), "\"The Greek Freak\"", M(26, 700), GREY, "lm")
        if lt > at("reveal", "Miami") - 0.3:
            pill(d, 60, 850, "Now: Miami Heat", 38, fg=WHITE, bgc=RED)
        if lt > 1.2:
            for i, s in enumerate(["#15 pick 2013", "2x MVP", "2020 DPOY", "2021 champion"]):
                if lt > 1.2 + i * 0.25:
                    pill(d, 60, 950 + i * 80, s, 30, fg=INK, bgc=WHITE)

    elif sid == "outro":
        title(d, 230, [[("Which clue", "ink")], [("gave it away?", ("box", RED))]], 92, a, dy)
        polaroid(img, v, "giannis_b", 780, 1000, 380, 470, 6, prog, back((lt - 0.1) / 0.35))
        d = ImageDraw.Draw(img)
        clues = [("1", "#15 pick"), ("2", "Back-to-back MVP"), ("3", "MVP + DPOY"), ("4", "50 in the clincher")]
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
