"""NFL then vs now — Super Bowl I (1967) vs Super Bowl LX (2026).
Then-vs-now look for NFL: pale mint-cream 'old ticket' paper, Packers green/gold THEN vs Chiefs red NOW,
Poppins ExtraBold heads w/ gold highlight boxes, Anton numbers, perforated TICKET STUB cards, TV-set graphic w/ blackout,
ad-price bar race, viewers meter, green THE TAKE card. AI voice, typography only."""
import os, json as _json, math
import ss2
import ep_fake3 as fk
HERE = os.path.dirname(os.path.abspath(__file__))
BG = (241, 244, 234); INK = (20, 30, 24); GREEN = (24, 72, 52); GOLD = (255, 184, 28); RED = (214, 24, 50)
WHITE = (255, 255, 255); GREY = (120, 128, 118); PALE = (214, 222, 206); CREAM = (250, 244, 222)
ss2.set_theme(style="light", bg1=BG, bg2=BG, dots=(226, 232, 216), card=WHITE, acc=GREEN,
              neg=RED, white=WHITE, grey=GREY, ink=INK, logo=INK, bar=GOLD, handle=GREEN,
              src=(110, 118, 108), credit_size=17, font_head=f"{HERE}/fonts/Anton.ttf", font_body=f"{HERE}/fonts/Montserrat.ttf",
              jersey_alpha=0, music="lofi", music_level=0.13, sfx_level=0.22)
from ss2 import *

NAME = "sb1now"
DATE = ""
JERSEY = ""
SPEED = 1.32
SOURCE = "Sources: NFL.com · Nielsen · NBC Sports · CBS · Packers.com · NPR"
stamp = fk.stamp
GAP = {"hook": 0.3, "then": 0.3, "tv": 0.3, "ad": 0.3, "adnow": 0.3, "viewers": 0.3, "take": 0.35}
POP = f"{HERE}/fonts/Poppins-ExtraBold.ttf"
def P(size):
    from PIL import ImageFont
    return ImageFont.truetype(POP, size)

SCENES = [
    ("hook",
     "The first Super Bowl is still the only one that didn't sell out. About thirty thousand seats sat empty.",
     "The first Super Bowl is still the only one that didn't sell out. About 30,000 seats sat empty."),
    ("then",
     "January nineteen sixty-seven. Packers thirty-five, Chiefs ten. The best seat in the house cost twelve dollars.",
     "January 1967. Packers 35, Chiefs 10. The best seat in the house cost $12."),
    ("tv",
     "And fans in L.A. couldn't even watch at home. Local TV was blacked out.",
     "And fans in L.A. couldn't even watch at home. Local TV was blacked out."),
    ("ad",
     "A thirty-second ad on NBC that day? Thirty-seven thousand, five hundred dollars.",
     "A 30-second ad on NBC that day? $37,500."),
    ("adnow",
     "Super Bowl sixty, on NBC again? About eight million on average. Some topped ten million. Over two hundred times more.",
     "Super Bowl LX, on NBC again? About $8 million on average. Some topped $10 million. Over 200 times more."),
    ("viewers",
     "And the empty seats? Super Bowl sixty averaged one hundred twenty-four point nine million viewers, and peaked at one thirty-seven point eight million. A U.S. TV record.",
     "And the empty seats? Super Bowl LX averaged 124.9 million viewers, and peaked at 137.8 million. A U.S. TV record."),
    ("take",
     "The take: the game barely changed. Same hundred yards. Everything around it exploded. Thirty thousand empty seats today would be the biggest story in sports.",
     "The take: the game barely changed. Same 100 yards. Everything around it exploded. 30,000 empty seats today would be the biggest story in sports."),
    ("outro",
     "Would you have paid twelve dollars to be there? Tell us below, and follow Sports Sauce.",
     "Would you have paid $12 to be there? Tell us below, and follow Sports Sauce."),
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


CUES = [("hook", "whoosh", 0.0), ("hook", "boom", at("hook", "only")), ("hook", "boom", at("hook", "30,000")),
        ("then", "tick", at("then", "35,")), ("then", "tick", at("then", "10.")), ("then", "boom", at("then", "$12")),
        ("tv", "whoosh", 0.0), ("tv", "boom", at("tv", "blacked")),
        ("ad", "tick", at("ad", "30-second")), ("ad", "boom", at("ad", "$37,500")),
        ("adnow", "riser", max(0.0, at("adnow", "$8") - 0.7)), ("adnow", "boom", at("adnow", "$8")),
        ("adnow", "boom", at("adnow", "$10")), ("adnow", "tick", at("adnow", "200")),
        ("viewers", "whoosh", 0.0), ("viewers", "boom", at("viewers", "124.9")), ("viewers", "crowd", at("viewers", "137.8")),
        ("take", "boom", 0.15), ("take", "tick", at("take", "100")), ("take", "boom", at("take", "exploded")),
        ("outro", "tick", at("outro", "Tell"))]

PHOTO_CREDITS = {}
SCENE_PHOTOS = {}


def credit_line(sid): return ""


def title(d, y, lines, size, dy=0):
    f = P(size)
    for line in lines:
        x = 80
        for s, kind in line:
            w = tw(d, s, f)
            if isinstance(kind, tuple) and kind[0] == "box":
                d.rounded_rectangle((x - 10, y + dy + int(size * 0.18), x + w + 14, y + dy + int(size * 1.32)), 14, fill=kind[1])
                text(d, (x + 2, y + dy), s, f, kind[2] if len(kind) > 2 else INK); x += w + 28
            else:
                text(d, (x, y + dy), s, f, INK if kind == "ink" else kind); x += w
        y += int(size * 1.25)
    return y


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def ticket(d, box, fill, edge, stub_col=None):
    """Perforated ticket stub: notched sides + dotted tear line on the right."""
    x0, y0, x1, y1 = box
    d.rounded_rectangle((x0 + 10, y0 + 12, x1 + 10, y1 + 12), 18, fill=PALE)
    d.rounded_rectangle(box, 18, fill=fill, outline=edge, width=5)
    cy = (y0 + y1) // 2; r = 26
    for cx in (x0, x1):
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=BG, outline=edge, width=5)
        d.rectangle((cx - r - 6 if cx == x0 else cx + 1, cy - r - 4, cx - 1 if cx == x0 else cx + r + 6, cy + r + 4), fill=BG)
    sx = x1 - int((x1 - x0) * 0.26)
    for yy in range(y0 + 18, y1 - 14, 26):
        d.ellipse((sx - 5, yy, sx + 5, yy + 10), fill=edge)
    return sx


def era(d, x, y, s, then=True, anchor="l"):
    pill(d, x, y, s, 32, fg=WHITE if then else WHITE, bgc=GREEN if then else RED, anchor=anchor)


def seats(d, x0, y0, cols, rows, frac_empty, k, size=34, gap=10):
    n = cols * rows; filled = int(n * (1 - frac_empty))
    order = [(i * 37) % n for i in range(n)]  # scattered empties
    empty = set(order[:int((n - filled) * k)])
    for i in range(n):
        r_, c_ = divmod(i, cols)
        x = x0 + c_ * (size + gap); y = y0 + r_ * (size + gap)
        if i in empty:
            d.rounded_rectangle((x, y, x + size, y + size), 8, outline=GREY, width=3)
        else:
            d.rounded_rectangle((x, y, x + size, y + size), 8, fill=GREEN)


def tv_set(d, cx, cy, w, h, on=True, lt=0.0):
    d.rounded_rectangle((cx - w // 2 - 30, cy - h // 2 - 30, cx + w // 2 + 30, cy + h // 2 + 60), 30, fill=(120, 84, 52), outline=INK, width=6)
    scr = (cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2)
    d.rounded_rectangle(scr, 26, fill=(30, 34, 32) if not on else (200, 210, 196))
    if not on:
        for i in range(14):
            yy = scr[1] + 20 + ((i * 47 + int(lt * 300)) % (h - 40))
            d.line((scr[0] + 20, yy, scr[2] - 20, yy), fill=(70, 76, 72), width=3)
    d.line((cx - 60, cy - h // 2 - 30, cx - 140, cy - h // 2 - 140), fill=INK, width=6)
    d.line((cx + 60, cy - h // 2 - 30, cx + 140, cy - h // 2 - 140), fill=INK, width=6)
    for j in range(2):
        d.ellipse((cx + w // 2 - 70 + j * 0, cy + h // 2 + 8, cx + w // 2 - 40, cy + h // 2 + 38), fill=GOLD)


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        era(d, 80, 200 + dy, "SUPER BOWL I · 1967", True)
        title(d, 290, [[("COULDN'T ", "ink")], [("SELL ", "ink"), ("OUT", ("box", GOLD))]], 120, dy)
        S = at("hook", "30,000") - 0.3
        seats(d, 110, 690, 12, 8, 0.33, ease((lt - S) / 0.9) if lt > S else 0.0, 58, 14)
        text(d, (W // 2, 1300), "1 square ≈ 1,000 seats", M(28, 700), GREY, "mm")
        if lt > S:
            stamp(img, "~30,000 EMPTY", W // 2, 1420, lt, S + 0.3, RED, 90, -5, fill=WHITE)

    elif sid == "then":
        title(d, 200, [[("JAN. ", "ink"), ("1967", ("box", GOLD))]], 120, dy)
        text(d, (80, 400), "Los Angeles Memorial Coliseum", M(34, 800), GREY, "lm")
        T1 = at("then", "35,") - 0.3
        if lt > T1:
            x0 = 60 - slide(lt, T1, 700)
            d.rounded_rectangle((x0, 460, x0 + W - 120, 700), 24, fill=GREEN)
            text(d, (x0 + 60, 535), "PACKERS", A(64), GOLD, "lm")
            text(d, (x0 + 60, 625), "CHIEFS", A(64), WHITE, "lm")
            text(d, (x0 + W - 200, 535), "35", A(80), GOLD, "rm")
            text(d, (x0 + W - 200, 625), "10", A(80), WHITE, "rm")
        T2 = at("then", "10.") + 0.1
        if lt > T2:
            text(d, (W // 2, 760), "CROWD", M(30, 900), GREY, "mm")
            n = int(61946 * ease((lt - T2) / 0.8))
            text(d, (W // 2, 860), f"{n:,}", A(130), INK, "mm")
        T3 = at("then", "$12") - 0.3
        if lt > T3:
            o = slide(lt, T3, 700)
            sx = ticket(d, (90 + o, 1010, W - 90 + o, 1380), CREAM, GREEN)
            text(d, (140 + o, 1075), "ADMIT ONE · BEST SEAT", M(28, 900), GREEN, "lm")
            punch(d, ((140 + sx) // 2 + o, 1230), "$12", 210, lt, T3, GREEN)
            text(d, ((sx + W - 90) // 2 + o, 1195), "SB", A(60), GOLD, "mm")
            text(d, ((sx + W - 90) // 2 + o, 1265), "I", A(60), GOLD, "mm")

    elif sid == "tv":
        title(d, 200, [[("BLACKED ", "ink"), ("OUT", ("box", GOLD))]], 120, dy)
        text(d, (80, 400), "Local TV in L.A. didn't show the game", M(34, 800), GREY, "lm")
        B = at("tv", "blacked") - 0.3
        tv_set(d, W // 2, 760, 560, 360, on=lt < B, lt=lt)
        if lt > B:
            text(d, (W // 2, 760), "NO SIGNAL", A(80), (200, 200, 190), "mm")
        O = at("tv", "blacked") + 0.4
        if lt > O:
            o = slide(lt, O, 700)
            d.rounded_rectangle((60 + o, 1090, W - 60 + o, 1400), 24, fill=WHITE, outline=GREEN, width=5)
            text(d, (W // 2 + o, 1160), "SUPER BOWLS NOT SOLD OUT", M(32, 900), GREEN, "mm")
            punch(d, (W // 2 + o, 1290), "ONLY 1", 150, lt, O, RED)

    elif sid == "ad":
        era(d, 80, 200 + dy, "THEN · 1967 · NBC", True)
        title(d, 290, [[("30 ", "ink"), ("SECONDS", ("box", GOLD))], [("OF TV", "ink")]], 120, dy)
        T = at("ad", "$37,500") - 0.3
        if lt > T:
            o = slide(lt, T, 700)
            ticket(d, (80 + o, 720, W - 80 + o, 1100), CREAM, GREEN)
            text(d, (130 + o, 790), "30-SECOND AD", M(30, 900), GREEN, "lm")
            n = int(37500 * ease((lt - T) / 0.7))
            text(d, (130 + o, 950), f"${n:,}", A(150), GREEN, "lm")
        if lt > T + 0.5:
            text(d, (W // 2, 1200), "Super Bowl I", M(34, 800), GREY, "mm")

    elif sid == "adnow":
        era(d, 80, 200 + dy, "NOW · SUPER BOWL LX · NBC", False)
        title(d, 290, [[("SAME ", "ink"), ("30", ("box", GOLD)), ("SECONDS", "ink")]], 92, dy)
        T1 = at("adnow", "$8") - 0.3; T2 = at("adnow", "$10") - 0.3
        # bar race: 1967 vs 2026
        text(d, (90, 520), "1967", A(54), GREEN, "lm")
        d.rounded_rectangle((260, 495, 272, 545), 4, fill=GREEN)
        text(d, (300, 520), "$37,500", M(34, 900), GREEN, "lm")
        if lt > T1:
            k = ease((lt - T1) / 0.8)
            text(d, (90, 680), "2026", A(54), RED, "lm")
            d.rounded_rectangle((260, 600, 260 + int(700 * k), 760), 18, fill=RED)
            if k > 0.6: text(d, (300, 680), "~$8,000,000", A(70), WHITE, "lm")
            text(d, (W // 2, 810), "average 30-second spot (reported)", M(28, 700), GREY, "mm")
        if lt > T2:
            o = slide(lt, T2, 700)
            d.rounded_rectangle((60 + o, 880, W - 60 + o, 1110), 24, fill=WHITE, outline=RED, width=5)
            text(d, (110 + o, 945), "A HANDFUL OF SPOTS", M(30, 900), RED, "lm")
            text(d, (110 + o, 1040), "$10 MILLION+", A(100), INK, "lm")
        X = at("adnow", "200") - 0.3
        if lt > X:
            stamp(img, "200x+", W // 2, 1290, lt, X, RED, 130, -6, fill=WHITE)

    elif sid == "viewers":
        era(d, 80, 200 + dy, "NOW · SUPER BOWL LX · FEB. 2026", False)
        title(d, 290, [[("WHO'S ", "ink"), ("WATCHING", ("box", GOLD))]], 92, dy)
        T1 = at("viewers", "124.9") - 0.3; T2 = at("viewers", "137.8") - 0.3
        if lt > T1:
            x0 = 60 - slide(lt, T1, 700)
            d.rounded_rectangle((x0, 480, x0 + 470, 840), 24, fill=WHITE, outline=GREEN, width=5)
            text(d, (x0 + 235, 540), "AVERAGE", M(30, 900), GREEN, "mm")
            val = 124.9 * ease((lt - T1) / 0.7)
            text(d, (x0 + 235, 680), f"{val:.1f}M", A(120), GREEN, "mm")
            text(d, (x0 + 235, 790), "viewers", M(28, 800), GREY, "mm")
        if lt > T2:
            x0 = W - 530 + slide(lt, T2, 700)
            d.rounded_rectangle((x0, 480, x0 + 470, 840), 24, fill=RED)
            text(d, (x0 + 235, 540), "PEAK", M(30, 900), WHITE, "mm")
            val = 137.8 * ease((lt - T2) / 0.7)
            text(d, (x0 + 235, 680), f"{val:.1f}M", A(120), WHITE, "mm")
            text(d, (x0 + 235, 790), "2nd quarter", M(28, 800), WHITE, "mm")
        R = at("viewers", "record") - 0.6
        if lt > R:
            # meter of TV records
            d.rounded_rectangle((90, 960, W - 90, 1020), 30, fill=PALE)
            k = ease((lt - R) / 0.7)
            d.rounded_rectangle((90, 960, 90 + int((W - 180) * k), 1020), 30, fill=RED)
            text(d, (W // 2, 1100), "HIGHEST PEAK", A(80), INK, "mm")
            text(d, (W // 2, 1190), "IN U.S. TV HISTORY", A(80), RED, "mm")

    elif sid == "take":
        y = 200 + dy
        d.rounded_rectangle((70, y + 12, W - 50, y + 600), 28, fill=(14, 44, 32))
        d.rounded_rectangle((60, y, W - 60, y + 588), 28, fill=GREEN)
        text(d, (110, y + 90), "THE TAKE:", P(96), GOLD, "lm")
        for i, ln in enumerate(["THE GAME BARELY", "CHANGED. EVERYTHING", "AROUND IT EXPLODED."]):
            text(d, (110, y + 220 + i * 92), ln, A(80), WHITE, "lm")
        text(d, (110, y + 520), "Same 100 yards. 1967 → 2026:", M(32, 800), GOLD, "lm")
        T1 = at("take", "100") - 0.3; T2 = at("take", "exploded") - 0.3
        rows = [("BEST TICKET", "$12", "—", T1), ("30-SEC AD", "$37,500", "$8M+", T2), ("EMPTY SEATS", "~30,000", "SOLD OUT", T2 + 0.4)]
        for i, (lab, a0, b0, t0) in enumerate(rows):
            if lt < t0: continue
            yy = 880 + i * 150; o = slide(lt, t0, 700)
            d.rounded_rectangle((60 + o, yy, W - 60 + o, yy + 120), 20, fill=WHITE, outline=PALE, width=4)
            text(d, (100 + o, yy + 60), lab, M(30, 900), GREY, "lm")
            text(d, (620 + o, yy + 60), a0, A(58), GREEN, "mm")
            text(d, (880 + o, yy + 60), b0 if i else "", A(58 if len(b0) < 6 else 44), RED, "mm")
        if lt > at("take", "today") - 0.3:
            pill(d, W // 2, 1370, "TODAY = BIGGEST STORY IN SPORTS", 38, fg=INK, bgc=GOLD, anchor="m")

    elif sid == "outro":
        title(d, 200, [[("WOULD YOU", "ink")], [("PAY ", "ink"), ("$12", ("box", GOLD))], [("TO BE THERE?", "ink")]], 120, dy)
        ticket(d, (140, 820, W - 140, 1100), CREAM, GREEN)
        text(d, (200, 900), "SUPER BOWL I · ADMIT ONE", M(28, 900), GREEN, "lm")
        text(d, (200, 1010), "$12", A(110), GREEN, "lm")
        if lt > at("outro", "Tell") - 0.2:
            pill(d, W // 2, 1250, "TELL US BELOW", 52, fg=WHITE, bgc=RED, anchor="m")
            text(d, (W // 2, 1400), "Follow @sportssauce", M(32, 800), GREY, "mm")
