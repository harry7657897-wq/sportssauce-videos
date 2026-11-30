import random, math
import ss2
ss2.set_theme(bg1=(70, 30, 16), bg2=(16, 6, 4), card=(104, 48, 26), acc=(253, 185, 39),
              neg=(255, 92, 80), white=(252, 246, 236), grey=(222, 180, 150), ink=(22, 10, 6), credit_size=17)
from ss2 import *

NAME = "thanks"
DATE = ""
JERSEY = ""
SOURCE = "Sources: NBA.com · Front Office Sports · Basketball-Reference"

SCENES = [
    ("hook",
     "It's Thanksgiving, and there's not a single NBA game on the schedule. That's sixteen years in a row.",
     "It's Thanksgiving, and there's not a single NBA game on the schedule. That's 16 years in a row."),
    ("last",
     "The last NBA games on Thanksgiving were back in twenty ten. A T N T doubleheader. Wizards at Hawks, and Kings at Clippers.",
     "The last NBA games on Thanksgiving were back in 2010. A TNT doubleheader. Wizards at Hawks, and Kings at Clippers."),
    ("lockout",
     "The league planned games for twenty eleven. Then the lockout wiped out the start of the season, and Thanksgiving never came back.",
     "The league planned games for 2011. Then the lockout wiped out the start of the season, and Thanksgiving never came back."),
    ("nfl",
     "The real reason? The NFL owns this day. Three games, from lunchtime to prime time. Nobody wants to go up against that.",
     "The real reason? The NFL owns this day. Three games, from lunchtime to prime time. Nobody wants to go up against that."),
    ("cba",
     "The NBA has never officially explained it. Its labor deal has holiday rules for Christmas, New Year's, and Good Friday. Thanksgiving isn't even on the list.",
     "The NBA has never officially explained it. Its labor deal has holiday rules for Christmas, New Year's, and Good Friday. Thanksgiving isn't even on the list."),
    ("friday",
     "Instead, the NBA comes right back on Black Friday, with eleven NBA Cup games.",
     "Instead, the NBA comes right back on Black Friday, with 11 NBA Cup games."),
    ("outro",
     "Should the NBA take Thanksgiving back? Tell me in the comments, and follow Sports Sauce for more.",
     "Should the NBA take Thanksgiving back? Tell me in the comments, and follow Sports Sauce for more."),
]

CUES = [("hook", "tick", 0.6), ("hook", "boom", 3.9), ("last", "tick", 0.4), ("last", "tick", 4.2), ("last", "tick", 5.4),
        ("lockout", "boom", 2.6), ("nfl", "tick", 2.2), ("nfl", "tick", 2.7), ("nfl", "tick", 3.2),
        ("cba", "tick", 3.0), ("cba", "tick", 3.8), ("cba", "tick", 4.6), ("cba", "boom", 6.0), ("friday", "tick", 1.5)]

COVER = {
    "photo": None, "big": "0 GAMES", "size": 140,
    "lines": [[("WHY THE NBA", "white")], [("SKIPS ", "white"), ("THANKSGIVING", "acc")]],
    "pill": ("16 YEARS IN A ROW", "neg"),
}


# ---------- drawn icons ----------
def basketball(d, cx, cy, r):
    T = ss2.TH
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(232, 112, 36), outline=T["ink"], width=max(3, r // 14))
    w = max(3, r // 16)
    d.line((cx - r, cy, cx + r, cy), fill=T["ink"], width=w)
    d.line((cx, cy - r, cx, cy + r), fill=T["ink"], width=w)
    d.arc((cx - r * 1.6, cy - r, cx - r * 0.35, cy + r), -60, 60, fill=T["ink"], width=w)
    d.arc((cx + r * 0.35, cy - r, cx + r * 1.6, cy + r), 120, 240, fill=T["ink"], width=w)

def ban(d, cx, cy, r, col):
    w = max(8, r // 7)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=col, width=w)
    a = math.radians(45)
    d.line((cx - r * math.cos(a), cy - r * math.sin(a), cx + r * math.cos(a), cy + r * math.sin(a)), fill=col, width=w)

def football(d, cx, cy, rx, ry):
    T = ss2.TH
    d.ellipse((cx - rx, cy - ry, cx + rx, cy + ry), fill=(130, 62, 30), outline=T["ink"], width=6)
    d.line((cx - rx * 0.35, cy, cx + rx * 0.35, cy), fill=T["white"], width=6)
    for i in range(-2, 3):
        x = cx + i * rx * 0.13
        d.line((x, cy - ry * 0.22, x, cy + ry * 0.22), fill=T["white"], width=5)
    d.arc((cx - rx * 0.95, cy - ry * 0.8, cx - rx * 0.6, cy + ry * 0.8), 90, 270, fill=T["white"], width=5)
    d.arc((cx + rx * 0.6, cy - ry * 0.8, cx + rx * 0.95, cy + ry * 0.8), -90, 90, fill=T["white"], width=5)

def check(d, x, y, s, col):
    d.line((x, y + s * 0.5, x + s * 0.38, y + s * 0.88, x + s, y + s * 0.1), fill=col, width=max(6, s // 7), joint="curve")

def cross(d, x, y, s, col):
    w = max(6, s // 7)
    d.line((x, y, x + s, y + s), fill=col, width=w); d.line((x + s, y, x, y + s), fill=col, width=w)

def stamp(img, text_, cx, cy, lt, start, col, size=110, rot=-8):
    if lt < start: return
    b = ease((lt - start) / 0.25)
    f = A(size); dd = ImageDraw.Draw(Image.new("RGB", (5, 5)))
    w = tw(dd, text_, f) + 80; h = int(size * 1.5)
    st = Image.new("RGBA", (w, h), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
    sd.rectangle((6, 6, w - 7, h - 7), outline=col, width=12)
    sd.text((w // 2, h // 2), text_, font=f, fill=col, anchor="mm")
    sc = 1.5 - 0.5 * b
    st = st.resize((int(w * sc), int(h * sc))).rotate(rot, expand=True, resample=Image.BICUBIC)
    img.paste(st, (cx - st.width // 2, cy - st.height // 2), st)


def draw(v, img, d, sid, lt, dur, a, dy):
    T = ss2.TH

    if sid == "hook":
        headline(d, 230, [[("NO NBA ON", T["white"])], [("THANKSGIVING", T["acc"])]], 150, a, dy)
        k = back(lt / 0.4)
        r = int(170 * min(1.05, k))
        basketball(d, W // 2, 800, max(10, r))
        if lt > 0.6:
            ban(d, W // 2, 800, 215, T["neg"])
        if lt > 1.4:
            pill(d, W // 2, 1060, "0 GAMES ON THE SCHEDULE", 44, fg=T["white"], bgc=T["card"], anchor="m")
        if lt > 3.9:
            sh = 0 if lt > 4.4 else int(14 * (1 - (lt - 3.9) / 0.5)); ox = random.randint(-sh, sh) if sh else 0
            punch(d, (W // 2 + ox, 1270), "16 YEARS IN A ROW", 120, lt, 3.9, T["acc"])

    elif sid == "last":
        headline(d, 230, [[("THE LAST ONE:", T["white"])]], 140, a, dy)
        punch(d, (W // 2, 600), "2010", 280, lt, 0.4, T["acc"])
        if lt > 1.8:
            pill(d, W // 2, 780, "TNT DOUBLEHEADER", 44, fg=T["ink"], bgc=T["white"], anchor="m")
        games = [("WIZARDS", "HAWKS", 4.2), ("KINGS", "CLIPPERS", 5.4)]
        for i, (aw, hm, st) in enumerate(games):
            if lt < st - 0.1: continue
            k = back((lt - st) / 0.3); x0 = 80 + int((1 - min(1, k)) * 300)
            y = 900 + i * 190
            d.rounded_rectangle((x0, y, W - 80, y + 160), 22, fill=T["card"])
            text(d, (x0 + 50, y + 80), aw, A(90), T["white"], "lm")
            text(d, (W // 2 + 20, y + 80), "@", M(56, 900), T["acc"], "mm")
            text(d, (W - 130, y + 80), hm, A(90), T["white"], "rm")

    elif sid == "lockout":
        headline(d, 230, [[("2011:", T["acc"]), (" THE PLAN", T["white"])]], 140, a, dy)
        games = [("76ERS", "HAWKS"), ("HORNETS", "CLIPPERS")]
        for i, (aw, hm) in enumerate(games):
            if lt < 0.3 + i * 0.6: continue
            y = 470 + i * 190
            d.rounded_rectangle((80, y, W - 80, y + 160), 22, fill=T["card"])
            text(d, (130, y + 80), aw, A(90), T["white"], "lm")
            text(d, (W // 2 + 20, y + 80), "vs", M(52, 900), T["acc"], "mm")
            text(d, (W - 130, y + 80), hm, A(90), T["white"], "rm")
        stamp(img, "LOCKOUT", W // 2, 640, lt, 2.6, T["neg"], 140)
        d = ImageDraw.Draw(img)
        if lt > 4.2:
            text(d, (W // 2, 960), "THANKSGIVING", A(120), T["white"], "mm")
            text(d, (W // 2, 1090), "NEVER CAME BACK", A(120), T["neg"], "mm")

    elif sid == "nfl":
        headline(d, 230, [[("THE NFL", T["acc"])], [("OWNS THIS DAY", T["white"])]], 150, a, dy)
        k = back(lt / 0.4)
        football(d, W // 2, 720, max(10, int(230 * min(1.05, k))), max(6, int(130 * min(1.05, k))))
        slots = [("GAME 1", "LUNCH"), ("GAME 2", "AFTERNOON"), ("GAME 3", "PRIME TIME")]
        for i, (g, t) in enumerate(slots):
            st = 2.2 + i * 0.5
            if lt < st: continue
            x = 80 + i * 315
            d.rounded_rectangle((x, 900, x + 290, 1130), 22, fill=T["acc"] if i == 2 else T["card"])
            punch(d, (x + 145, 985), g, 70, lt, st, T["ink"] if i == 2 else T["white"])
            text(d, (x + 145, 1080), t, M(34, 900), T["ink"] if i == 2 else T["grey"], "mm")
        if lt > 4.6:
            pill(d, W // 2, 1200, "NOBODY WANTS THAT FIGHT", 44, fg=T["white"], bgc=T["neg"], anchor="m")

    elif sid == "cba":
        headline(d, 230, [[("THE RULEBOOK", T["white"])]], 140, a, dy)
        d.rounded_rectangle((110, 420, W - 110, 1260), 26, fill=(246, 236, 220))
        text(d, (W // 2, 500), "NBA LABOR DEAL", M(40, 900), (120, 80, 60), "mm")
        text(d, (W // 2, 580), "§ HOLIDAYS", A(90), T["ink"], "mm")
        rows = [("CHRISTMAS", True, 3.0), ("NEW YEAR'S", True, 3.8), ("GOOD FRIDAY", True, 4.6), ("THANKSGIVING", False, 6.0)]
        for i, (lab, ok, st) in enumerate(rows):
            y = 680 + i * 140
            col = (60, 40, 30) if ok else T["neg"]
            if lt > st - 0.6:
                text(d, (200, y + 50), lab, A(84), col, "lm")
            if lt > st:
                if ok: check(d, W - 290, y + 10, 80, (40, 150, 70))
                else: cross(d, W - 290, y + 10, 80, T["neg"])
        if lt > 6.6:
            stamp(img, "NOT LISTED", W // 2, 1330, lt, 6.6, T["neg"], 80, rot=-5)

    elif sid == "friday":
        headline(d, 230, [[("BLACK", T["white"])], [("FRIDAY", T["acc"])]], 190, a, dy)
        punch(d, (W // 2, 880), "11", 340, lt, 1.5, T["acc"])
        if lt > 1.9:
            text(d, (W // 2, 1110), "NBA CUP GAMES", A(120), T["white"], "mm")
        if lt > 2.8:
            basketball(d, 190, 880, 80); basketball(d, W - 190, 880, 80)

    elif sid == "outro":
        headline(d, 230, [[("TAKE IT", T["white"])], [("BACK?", T["acc"])]], 190, a, dy)
        basketball(d, 300, 780, 110); football(d, 770, 780, 160, 95)
        text(d, (535, 780), "vs", A(110), T["white"], "mm")
        if lt > 1.6:
            k = back((lt - 1.6) / 0.35); hh = int(240 * min(1.0, k))
            d.rounded_rectangle((80, 940, W - 80, 940 + max(10, int(hh * 1.17))), 26, fill=T["acc"])
            if lt > 1.8:
                text(d, (W // 2, 1005), "SHOULD THE NBA PLAY ON", A(66), T["ink"], "mm")
                text(d, (W // 2, 1085), "THANKSGIVING?", A(66), T["ink"], "mm")
                text(d, (W // 2, 1170), "COMMENT BELOW", M(40, 900), T["ink"], "mm")
        if lt > 3.4:
            text(d, (W // 2, 1290), "FOLLOW @SPORTSSAUCE FOR MORE", M(42, 900), T["white"], "mm")
