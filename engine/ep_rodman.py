import random, math, json as _json, os as _os
import ss2
from ep_thanks import stamp  # sets its own theme on import; ours overrides below
ss2.set_theme(bg1=(46, 20, 48), bg2=(8, 3, 10), card=(66, 34, 70), acc=(253, 185, 39),
              neg=(255, 92, 140), white=(252, 248, 250), grey=(205, 175, 205), ink=(18, 8, 20),
              credit_size=17, jersey_alpha=0)
from ss2 import *

NAME = "rodman"
DATE = ""
JERSEY = ""
SPEED = 1.18
SOURCE = "Sources: Daily Mail (via Yahoo) · Yahoo Sports · The Big Lead"
PINK = (255, 92, 140); NAVY = (24, 40, 92); TENNIS = (206, 232, 60)

SCENES = [
    ("hook",
     "Trinity Rodman and Ben Shelton were one of the most popular couples in sports. Now, it's reportedly over.",
     "Trinity Rodman and Ben Shelton were one of the most popular couples in sports. Now, it's reportedly over."),
    ("who",
     "She's a U.S. soccer star, and Dennis Rodman's daughter. He's one of America's top tennis players. They went public in March twenty twenty-five.",
     "She's a U.S. soccer star, and Dennis Rodman's daughter. He's one of America's top tennis players. They went public in March 2025."),
    ("report",
     "On Tuesday, the Daily Mail reported they'd split, after nearly two years together. Neither of them has officially confirmed it.",
     "On Tuesday, the Daily Mail reported they'd split, after nearly two years together. Neither of them has officially confirmed it."),
    ("week",
     "And it's been a brutal week for Rodman. Her Washington Spirit lost a third straight NWSL final. Then a shoulder injury ruled her out of World Cup qualifying.",
     "And it's been a brutal week for Rodman. Her Washington Spirit lost a third straight NWSL final. Then a shoulder injury ruled her out of World Cup qualifying."),
    ("story",
     "On Wednesday, she posted her first message since the news. Trusting the process. Reset time.",
     "On Wednesday, she posted her first message since the news. \"Trusting the process. Reset time.\""),
    ("ben",
     "Shelton just wrapped his season at the ATP Finals, his first event with Carlos Alcaraz's former coach, Juan Carlos Ferrero.",
     "Shelton just wrapped his season at the ATP Finals, his first event with Carlos Alcaraz's former coach, Juan Carlos Ferrero."),
    ("outro",
     "Do you think they'll get back together? Tell me in the comments, and follow Sports Sauce for more.",
     "Do you think they'll get back together? Tell me in the comments, and follow Sports Sauce for more."),
]


def at(sid, word, nth=1):
    p = _os.path.join(_os.path.dirname(__file__), f"{NAME}_timing.json")
    if not _os.path.exists(p): return 1.0
    tm = {x["id"]: x for x in _json.load(open(p))}
    cap = {s: c for s, _, c in SCENES}[sid]
    ws = cap.split(); tot = sum(len(w) + 2 for w in ws); acc = 0; seen = 0
    for w in ws:
        if word.lower() in w.lower():
            seen += 1
            if seen == nth: return (tm[sid]["end"] - tm[sid]["start"]) * acc / tot
        acc += len(w) + 2
    return 1.0


CUES = [("hook", "boom", at("hook", "reportedly")),
        ("who", "tick", at("who", "She's")), ("who", "tick", at("who", "He's")), ("who", "tick", at("who", "March")),
        ("report", "tick", at("report", "Daily")), ("report", "tick", at("report", "Neither")),
        ("week", "tick", at("week", "Washington")), ("week", "tick", at("week", "shoulder")),
        ("story", "whoosh", at("story", "Trusting") - 0.4),
        ("ben", "tick", at("ben", "ATP")), ("ben", "tick", at("ben", "Juan"))]


# ---------- drawn icons ----------
def soccer(d, cx, cy, r):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(250, 250, 250), outline=(20, 20, 20), width=max(3, r // 14))
    def pent(x, y, s):
        pts = [(x + s * math.cos(math.radians(-90 + 72 * i)), y + s * math.sin(math.radians(-90 + 72 * i))) for i in range(5)]
        d.polygon(pts, fill=(20, 20, 20))
    pent(cx, cy, r * 0.32)
    for i in range(5):
        a = math.radians(-90 + 72 * i)
        pent(cx + math.cos(a) * r * 0.78, cy + math.sin(a) * r * 0.78, r * 0.2)
        d.line((cx + math.cos(a) * r * 0.32, cy + math.sin(a) * r * 0.32, cx + math.cos(a) * r * 0.62, cy + math.sin(a) * r * 0.62), fill=(20, 20, 20), width=max(2, r // 22))

def tennis(d, cx, cy, r):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=TENNIS, outline=(60, 70, 10), width=max(3, r // 16))
    w = max(4, r // 9)
    d.arc((cx - r * 1.9, cy - r, cx - r * 0.25, cy + r), -55, 55, fill=(255, 255, 255), width=w)
    d.arc((cx + r * 0.25, cy - r, cx + r * 1.9, cy + r), 125, 235, fill=(255, 255, 255), width=w)

def heart(img, cx, cy, s, col, broken=0.0):
    """broken: 0 = whole, 1 = halves split apart."""
    size = int(s * 2.4)
    hm = Image.new("L", (size, size), 0); hd = ImageDraw.Draw(hm)
    r = s * 0.55
    hd.ellipse((size / 2 - 2 * r, size * 0.3 - r, size / 2, size * 0.3 + r), fill=255)
    hd.ellipse((size / 2, size * 0.3 - r, size / 2 + 2 * r, size * 0.3 + r), fill=255)
    hd.polygon([(size / 2 - 2 * r + 4, size * 0.3 + r * 0.35), (size / 2 + 2 * r - 4, size * 0.3 + r * 0.35), (size / 2, size * 0.3 + r * 2.6)], fill=255)
    if broken <= 0:
        img.paste(Image.new("RGB", (size, size), col), (int(cx - size / 2), int(cy - size * 0.45)), hm)
        return
    # zig-zag crack mask
    crack = Image.new("L", (size, size), 0); cd = ImageDraw.Draw(crack)
    pts = [(size / 2, 0), (size / 2 - 18, size * 0.3), (size / 2 + 16, size * 0.45), (size / 2 - 14, size * 0.6), (size / 2, size)]
    left = pts + [(0, size), (0, 0)]
    cd.polygon(left, fill=255)
    from PIL import ImageChops
    lm = ImageChops.multiply(hm, crack); rm = ImageChops.subtract(hm, crack)
    off = int(broken * s * 0.18); rot = broken * 9
    L = Image.new("RGBA", (size, size), col + (0,)); L.putalpha(lm); L = L.rotate(rot, center=(size / 2, size))
    R = Image.new("RGBA", (size, size), col + (0,)); R.putalpha(rm); R = R.rotate(-rot, center=(size / 2, size))
    img.paste(L, (int(cx - size / 2 - off), int(cy - size * 0.45)), L)
    img.paste(R, (int(cx - size / 2 + off), int(cy - size * 0.45)), R)


def draw(v, img, d, sid, lt, dur, a, dy):
    T = ss2.TH

    if sid == "hook":
        headline(d, 230, [[("RODMAN", T["white"]), (" + ", PINK)], [("SHELTON", T["white"])]], 170, a, dy)
        soccer(d, 200, 900, 110); tennis(d, W - 200, 900, 100)
        br = ease((lt - at("hook", "reportedly")) / 0.6) if lt > at("hook", "reportedly") else 0
        heart(img, W // 2, 900, 105, PINK, br)
        d = ImageDraw.Draw(img)
        if lt > at("hook", "reportedly"):
            punch(d, (W // 2, 1200), "REPORTEDLY OVER", 120, lt, at("hook", "reportedly"), PINK)

    elif sid == "who":
        headline(d, 230, [[("THE COUPLE", T["white"])]], 150, a, dy)
        cards = [("TRINITY RODMAN", "USWNT · WASHINGTON SPIRIT", "DENNIS RODMAN'S DAUGHTER", "She's", "soccer"),
                 ("BEN SHELTON", "TENNIS · TOP U.S. PLAYER", "", "He's", "tennis")]
        for i, (nm, l1, l2, key, ic) in enumerate(cards):
            st = at("who", key) - 0.2
            if lt < st: continue
            k = back((lt - st) / 0.3); x0 = 80 + int((1 - min(1, k)) * 300)
            y = 450 + i * 260
            d.rounded_rectangle((x0, y, W - 80, y + 230), 28, fill=T["card"])
            (soccer if ic == "soccer" else tennis)(d, x0 + 110, y + 115, 70)
            text(d, (x0 + 210, y + 55), nm, A(80), T["white"], "lm")
            text(d, (x0 + 210, y + 130), l1, M(32, 900), T["acc"], "lm")
            if l2: text(d, (x0 + 210, y + 180), l2, M(28, 800), T["grey"], "lm")
        if lt > at("who", "March"):
            pill(d, W // 2, 1010, "PUBLIC SINCE MARCH 2025", 46, anchor="m")

    elif sid == "report":
        headline(d, 230, [[("TUESDAY:", T["acc"])], [("THE REPORT", T["white"])]], 150, a, dy)
        heart(img, W // 2, 700, 110, PINK, 1.0); d = ImageDraw.Draw(img)
        if lt > at("report", "nearly"):
            punch(d, (W // 2, 960), "~2 YEARS", 150, lt, at("report", "nearly"), T["white"])
            text(d, (W // 2, 1080), "TOGETHER", M(44, 900), T["grey"], "mm")
        if lt > at("report", "Neither"):
            pill(d, W // 2, 1160, "NOT OFFICIALLY CONFIRMED", 44, fg=T["white"], bgc=T["card"], anchor="m")

    elif sid == "week":
        headline(d, 230, [[("A BRUTAL", T["white"])], [("WEEK", PINK)]], 170, a, dy)
        rows = [("LOST 3RD STRAIGHT NWSL FINAL", "Washington"), ("BREAKUP REPORTED", "brutal"), ("SHOULDER INJURY: OUT OF WC QUALIFYING", "shoulder")]
        order = [0, 1, 2]
        for n, i in enumerate(order):
            txt, key = rows[i]
            st = {"Washington": at("week", "Washington"), "brutal": at("week", "final") + 0.5, "shoulder": at("week", "shoulder")}[key]
            if lt < st: continue
            k = back((lt - st) / 0.3); x0 = 80 + int((1 - min(1, k)) * 300)
            y = 650 + n * 170
            d.rounded_rectangle((x0, y, W - 80, y + 145), 24, fill=T["card"])
            d.ellipse((x0 + 30, y + 37, x0 + 100, y + 107), fill=PINK)
            text(d, (x0 + 65, y + 72), "✕" if False else "!", A(54), T["white"], "mm")
            text(d, (x0 + 130, y + 72), txt, A(54 if len(txt) < 30 else 44), T["white"], "lm")

    elif sid == "story":
        headline(d, 230, [[("HER FIRST", T["white"])], [("WORDS", T["acc"])]], 160, a, dy)
        st = at("story", "Trusting") - 0.4
        if lt > st:
            k = back((lt - st) / 0.35); s = min(1.0, k)
            w, h = int(620 * s), int(740 * s)
            if w > 40:
                x0, y0 = W // 2 - w // 2, 980 - h // 2 + 20
                m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), 40, fill=255)
                g = Image.linear_gradient("L").resize((w, h))
                grad = Image.merge("RGB", (g.point(lambda q: 120 + q // 3), g.point(lambda q: 40 + q // 6), g.point(lambda q: 140 - q // 4)))
                img.paste(grad, (x0, y0), m); d = ImageDraw.Draw(img)
                if s > 0.95:
                    for i in range(3):
                        d.rounded_rectangle((x0 + 30 + i * 190, y0 + 28, x0 + 200 + i * 190, y0 + 36), 4, fill=(255, 255, 255) if i == 0 else (255, 255, 255, 90))
                    text(d, (x0 + 40, y0 + 80), "INSTAGRAM STORY · WEDNESDAY", M(24, 900), (255, 230, 240))
                    text(d, (W // 2, y0 + h // 2 - 50), "\"Trusting the", A(80), T["white"], "mm")
                    text(d, (W // 2, y0 + h // 2 + 40), "process.", A(80), T["white"], "mm")
                    if lt > at("story", "Reset"):
                        punch(d, (W // 2, y0 + h // 2 + 170), "Reset time.\"", 90, lt, at("story", "Reset"), T["acc"])

    elif sid == "ben":
        headline(d, 230, [[("MEANWHILE,", T["white"])], [("SHELTON", TENNIS)]], 160, a, dy)
        tennis(d, W // 2, 720, 120)
        if lt > at("ben", "ATP") - 0.2:
            pill(d, W // 2, 900, "SEASON ENDED AT THE ATP FINALS", 40, fg=T["ink"], bgc=TENNIS, anchor="m")
        if lt > at("ben", "Juan") - 0.3:
            d.rounded_rectangle((80, 1010, W - 80, 1240), 28, fill=T["card"])
            text(d, (W // 2, 1070), "NEW COACH", M(34, 900), T["grey"], "mm")
            text(d, (W // 2, 1150), "JUAN CARLOS FERRERO", A(84), T["white"], "mm")
            text(d, (W // 2, 1215), "CARLOS ALCARAZ'S FORMER COACH", M(28, 900), T["acc"], "mm")

    elif sid == "outro":
        headline(d, 230, [[("BACK", T["white"])], [("TOGETHER?", PINK)]], 180, a, dy)
        heart(img, W // 2, 760, 110, PINK, max(0.0, 1 - ease(lt / 1.5))); d = ImageDraw.Draw(img)
        opts = [("YES", T["acc"]), ("NO", PINK)]
        for i, (s, col) in enumerate(opts):
            if lt < at("outro", "Tell") - 0.6: continue
            x = 120 + i * 440
            d.rounded_rectangle((x, 960, x + 400, 1120), 30, fill=col)
            text(d, (x + 200, 1040), s, A(110), T["ink"], "mm")
        if lt > at("outro", "Tell"):
            text(d, (W // 2, 1190), "COMMENT YES OR NO", M(42, 900), T["white"], "mm")
        if lt > at("outro", "follow"):
            text(d, (W // 2, 1280), "FOLLOW @SPORTSSAUCE FOR MORE", M(40, 900), T["white"], "mm")
