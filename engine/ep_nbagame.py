"""3 NBA single-game records (blocks, assists, rebounds) — records format: dark midnight-teal gradient + gold,
Anton counters, ICE-blue accent, block-tile grid, assist timeline, Wilt polaroid + rebound gauge with a '40' line. AI voice."""
import os, json as _json
import ss2
import ep_fake3 as fk
HERE = os.path.dirname(os.path.abspath(__file__))
NAV1 = (10, 38, 62); NAV2 = (3, 10, 20); GOLD = (248, 192, 48); WHITE = (246, 248, 250)
GREY = (148, 170, 192); CARD = (20, 58, 88); ICE = (112, 206, 255); INK = (8, 12, 20)
ss2.TH.clear()
ss2.set_theme(style="dark", dots=(26, 62, 92), logo=GOLD, font_head=f"{HERE}/fonts/Anton.ttf", font_body=f"{HERE}/fonts/Montserrat.ttf", bg1=NAV1, bg2=NAV2, card=CARD, acc=GOLD, neg=ICE, white=WHITE, grey=GREY, ink=INK,
              bar=GOLD, handle=GOLD, src=(118, 144, 170), credit_size=17, jersey_alpha=0,
              music="lofi", music_level=0.13, sfx_level=0.22)
from ss2 import *
from cutouts import load_cut, nice_sticker as _ns


def nice_sticker(img, layer, x, y, shadow):
    if img.mode == "RGBA": return _ns(img, layer, x, y, shadow)
    c = Image.new("RGBA", img.size, (0, 0, 0, 0)); _ns(c, layer, x, y, shadow); img.paste(c, (0, 0), c)


NAME = "nbagame"
DATE = ""
JERSEY = ""
SPEED = 1.15
SOURCE = "Sources: Basketball-Reference · NBA.com · Wikipedia"
fk.NAME = NAME
fk.FOCUS.update({"wilt": (0.5, 0.3)})
polaroid = fk.polaroid
GAP = {"hook": 0.3, "blocks": 0.3, "assists": 0.3, "rebounds": 0.3, "take": 0.3}

SCENES = [
    ("hook",
     "Seventeen blocks. Thirty assists. Fifty-five rebounds. Three NBA single-game records, and the newest one is thirty-five years old.",
     "17 blocks. 30 assists. 55 rebounds. 3 NBA single-game records, and the newest one is 35 years old."),
    ("blocks",
     "Record one. Elmore Smith blocked seventeen shots for the Lakers in nineteen seventy-three, the first season blocks were counted. Since two thousand, nobody has blocked more than twelve.",
     "Record 1. Elmore Smith blocked 17 shots for the Lakers in 1973, the first season blocks were counted. Since 2000, nobody has blocked more than 12."),
    ("assists",
     "Record two. Scott Skiles dished thirty assists for Orlando in nineteen ninety. Only one player has topped twenty-five since: John Stockton, with twenty-eight, just sixteen days later.",
     "Record 2. Scott Skiles dished 30 assists for Orlando in 1990. Only one player has topped 25 since: John Stockton, with 28, just 16 days later."),
    ("rebounds",
     "Record three. Wilt Chamberlain grabbed fifty-five rebounds against Bill Russell's Celtics in nineteen sixty. Since nineteen eighty, the most anyone has grabbed is thirty-five.",
     "Record 3. Wilt Chamberlain grabbed 55 rebounds against Bill Russell's Celtics in 1960. Since 1980, the most anyone has grabbed is 35."),
    ("take",
     "The take: Wilt's fifty-five is the safest record in basketball. In the last fifty years, nobody has even reached forty.",
     "The take: Wilt's 55 is the safest record in basketball. In the last 50 years, nobody has even reached 40."),
    ("outro",
     "Which record falls first? Blocks, assists, or rebounds? Comment below, and follow Sports Sauce for more.",
     "Which record falls first? Blocks, assists, or rebounds? Comment below, and follow Sports Sauce for more."),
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


CUES = [("hook", "boom", 0.1), ("hook", "boom", at("hook", "30")), ("hook", "boom", at("hook", "55")),
        ("hook", "riser", max(0.0, at("hook", "newest") - 1.0)), ("hook", "boom", at("hook", "35")),
        ("blocks", "boom", at("blocks", "17")), ("blocks", "tick", at("blocks", "first")), ("blocks", "boom", at("blocks", "12.")),
        ("assists", "boom", at("assists", "30")), ("assists", "tick", at("assists", "Stockton")), ("assists", "boom", at("assists", "16")),
        ("rebounds", "boom", at("rebounds", "55")), ("rebounds", "tick", at("rebounds", "Since")), ("rebounds", "boom", at("rebounds", "35.")),
        ("take", "whoosh", 0.0), ("take", "boom", at("take", "safest")), ("take", "crowd", at("take", "40.") - 0.2),
        ("outro", "tick", at("outro", "Blocks")), ("outro", "tick", at("outro", "assists,")), ("outro", "tick", at("outro", "rebounds?"))]

PHOTO_CREDITS = _json.load(open(f"{HERE}/photos_{NAME}/credits.json"))
SCENE_PHOTOS = {"rebounds": ["wilt"], "take": ["wilt"]}


def draw_credits(d, sid):
    names = [PHOTO_CREDITS[s] for s in SCENE_PHOTOS.get(sid, []) if s in PHOTO_CREDITS]
    if not names: return
    text(d, (W // 2, H - 128), "Photo: Wilt Chamberlain · " + " · ".join(names) + ", via Wikimedia Commons", M(17, 600), ss2.TH["src"], "mm")


def slide(lt, st, dist=400, dur=0.3):
    return int((1 - min(1.0, back((lt - st) / dur))) * dist)


def big_title(d, y, lines, size, a, dy, x=80):
    f = A(size)
    for line in lines:
        xx = x
        for s, c in line:
            c = tuple(int(v * a + NAV1[i] * (1 - a)) for i, v in enumerate(c))
            text(d, (xx, y + dy), s, f, c); xx += tw(d, s, f)
        y += int(size * 1.05)
    return y


def dcard(d, box, fill=CARD, outline=None, r=26):
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=5 if outline else 0)


def count(lt, st, dur, a0, a1):
    if lt < st: return a0
    return int(round(a0 + (a1 - a0) * ease((lt - st) / dur)))


def rec_head(d, n, label, a, dy):
    big_title(d, 190, [[("RECORD ", WHITE), (f"#{n}", GOLD)]], 120, a, dy)
    if a > 0.5: pill(d, 80, 350, label, 32, fg=INK, bgc=ICE)


def bars(d, x0, y0, rows, lt, sb, vmax, wmax=470, lx=300):
    for i, (nm, sub, val, col) in enumerate(rows):
        y = y0 + i * 130; k = ease((lt - sb - i * 0.25) / 0.5)
        if k <= 0: continue
        text(d, (x0 + 40, y + 28), nm, M(30, 900), WHITE, "lm")
        text(d, (x0 + 40, y + 66), sub, M(22, 700), GREY, "lm")
        bw = int(wmax * val / vmax * k)
        d.rounded_rectangle((x0 + lx, y + 10, x0 + lx + max(bw, 20), y + 84), 16, fill=col)
        if k > 0.9: text(d, (x0 + lx + bw + 18, y + 47), str(val), A(62), col, "lm")


def draw(v, img, d, sid, lt, dur, a, dy):
    prog = lt / max(dur, 0.1)

    if sid == "hook":
        rows = [("17", "BLOCKS", 0.0), ("30", "ASSISTS", at("hook", "30") - 0.3), ("55", "REBOUNDS", at("hook", "55") - 0.3)]
        for i, (big, lab, st) in enumerate(rows):
            if lt < st: continue
            y = 250 + i * 240; x0 = 60 - slide(lt, st, 600)
            dcard(d, (x0, y, W - 60, y + 205))
            punch(d, (x0 + 50, y + 105), big, 160, lt, st, GOLD, anchor="lm")
            text(d, (x0 + 270, y + 80), lab, A(78), WHITE, "lm")
            text(d, (x0 + 272, y + 150), "IN ONE NBA GAME", M(28, 800), GREY, "lm")
        st = at("hook", "newest") - 0.3
        if lt > st:
            sc = back(min(1.0, (lt - st) / 0.3))
            text(d, (W // 2, 1060), "THE NEWEST IS", M(40, 900), GREY, "mm")
            text(d, (W // 2, 1170), "35 YEARS OLD", A(int(130 * (0.6 + 0.4 * sc))), ICE, "mm")

    elif sid == "blocks":
        rec_head(d, 1, "BLOCKS · ELMORE SMITH · LAKERS", a, dy)
        st = at("blocks", "17") - 0.4
        if lt > st:
            n = count(lt, st, 1.2, 0, 17)
            cols, sz, gap = 6, 120, 20
            x0 = (W - (cols * sz + (cols - 1) * gap)) // 2
            for j in range(17):
                if j >= n: break
                cx = x0 + (j % cols) * (sz + gap); cy = 440 + (j // cols) * (sz + gap)
                d.rounded_rectangle((cx, cy, cx + sz, cy + sz), 20, fill=GOLD)
                text(d, (cx + sz // 2, cy + sz // 2), str(j + 1), A(64), INK, "mm")
            text(d, (W - 90, 440 + 2 * (sz + gap) + sz // 2), "1973", A(90), ICE, "rm") if False else None
        if lt > at("blocks", "first") - 0.3:
            text(d, (W // 2, 925), "1973-74: the 1st season blocks were counted", M(30, 800), GREY, "mm")
        sb = at("blocks", "Since") - 0.4
        if lt > sb:
            x0 = 60 - slide(lt, sb, 600)
            dcard(d, (x0, 990, W - 60, 1310), outline=ICE)
            bars(d, x0, 1030, [("SMITH", "Oct 28, 1973", 17, GOLD), ("BEST SINCE 2000", "", 12, ICE)], lt, sb, 17, wmax=380, lx=420)

    elif sid == "assists":
        rec_head(d, 2, "ASSISTS · SCOTT SKILES · MAGIC", a, dy)
        st = at("assists", "30") - 0.4
        if lt > st:
            x0 = 60 - slide(lt, st, 600)
            dcard(d, (x0, 440, W - 60, 720), fill=GOLD)
            text(d, (x0 + 40, 490), "DEC 30, 1990 · VS DENVER", M(30, 900), INK, "lm")
            text(d, (x0 + 40, 620), str(count(lt, st, 1.0, 0, 30)), A(190), INK, "lm")
            text(d, (x0 + 290, 630), "ASSISTS", A(90), INK, "lm")
        sb = at("assists", "Only") - 0.4
        if lt > sb:
            # timeline
            y = 1000; k = ease((lt - sb) / 0.8)
            d.line((100, y, 100 + int((W - 200) * k), y), fill=GREY, width=6)
            pts = [(0.0, "SKILLES", "30", "Dec 30 '90", GOLD), (0.33, "STOCKTON", "28", "Jan 15 '91", ICE),
                   (1.0, "EVERYONE SINCE", "≤25", "35 years", GREY)]
            for j, (fx, nm, val, dt, col) in enumerate(pts):
                tt = sb + 0.2 + j * 0.35 if j < 2 else at("assists", "16") - 0.2
                if lt < tt: continue
                x = 100 + int((W - 200) * fx)
                d.ellipse((x - 20, y - 20, x + 20, y + 20), fill=col)
                anc = "lm" if j == 0 else ("rm" if j == 2 else "mm")
                xx = x - 10 if j == 0 else (x + 10 if j == 2 else x)
                text(d, (xx, y - 110), val, A(90), col, anc)
                text(d, (xx, y + 60), nm, M(28, 900), WHITE, anc)
                text(d, (xx, y + 100), dt, M(24, 700), GREY, anc)
        if lt > at("assists", "16") - 0.2:
            pill(d, W // 2, 1250, "16 days later — then nobody over 25", 34, fg=INK, bgc=ICE, anchor="m")

    elif sid == "rebounds":
        rec_head(d, 3, "REBOUNDS · WILT CHAMBERLAIN", a, dy)
        polaroid(img, v, "wilt", 300, 700, 360, 460, 4, prog, ease(lt / 0.3)); d = ImageDraw.Draw(img)
        st = at("rebounds", "55") - 0.4
        if lt > st:
            x0 = 560 + slide(lt, st, 500)
            dcard(d, (x0, 470, W - 60, 900), fill=GOLD)
            text(d, (x0 + 30, 520), "NOV 24, 1960", M(26, 900), INK, "lm")
            text(d, (x0 + 30, 680), str(count(lt, st, 1.0, 0, 55)), A(220), INK, "lm")
            text(d, (x0 + 30, 840), "vs Russell's Celtics", M(26, 900), INK, "lm")
        sb = at("rebounds", "Since") - 0.4
        if lt > sb:
            x0 = 60 - slide(lt, sb, 600)
            dcard(d, (x0, 1000, W - 60, 1320), outline=ICE)
            bars(d, x0, 1040, [("WILT", "1960", 55, GOLD), ("BEST SINCE 1980", "Oakley, 1988", 35, ICE)], lt, sb, 55, wmax=400, lx=400)

    elif sid == "take":
        big_title(d, 190, [[("THE ", WHITE), ("TAKE:", GOLD)]], 130, a, dy)
        if lt > 0.3:
            text(d, (80, 380), "Wilt's 55 is the safest", M(48, 900), WHITE, "lm")
            text(d, (80, 444), "record in basketball.", M(48, 900), GOLD, "lm")
        polaroid(img, v, "wilt", 820, 1010, 330, 420, -5, prog, ease((lt - 0.2) / 0.3)); d = ImageDraw.Draw(img)
        sb = at("take", "last") - 0.4
        if lt > sb:
            # vertical gauge 0-55 with a 40 line
            gx0, gx1, gy0, gy1 = 130, 330, 560, 1320
            d.rounded_rectangle((gx0, gy0, gx1, gy1), 24, fill=CARD)
            k = ease((lt - sb) / 0.9)
            fill_h = int((gy1 - gy0) * 55 / 60 * k)
            d.rounded_rectangle((gx0 + 14, gy1 - fill_h, gx1 - 14, gy1 - 14), 18, fill=GOLD)
            if k > 0.9: text(d, ((gx0 + gx1) // 2, gy1 - fill_h + 60), "55", A(80), INK, "mm")
            y40 = gy1 - int((gy1 - gy0) * 40 / 60)
            d.line((gx0 - 30, y40, gx1 + 210, y40), fill=ICE, width=6)
            text(d, (gx1 + 30, y40 - 40), "40", A(70), ICE, "lm")
            st2 = at("take", "nobody") - 0.3
            if lt > st2:
                text(d, (gx1 + 30, y40 + 50), "Nobody in", M(30, 900), WHITE, "lm")
                text(d, (gx1 + 30, y40 + 90), "50 years", M(30, 900), ICE, "lm")

    elif sid == "outro":
        big_title(d, 190, [[("WHICH FALLS", WHITE)], [("FIRST?", GOLD)]], 120, a, dy)
        opts = [("17", "BLOCKS · SMITH 1973"), ("30", "ASSISTS · SKILLES 1990"), ("55", "REBOUNDS · WILT 1960")]
        for i, (l, s) in enumerate(opts):
            st = 0.3 + i * 0.25
            if lt < st: continue
            y = 500 + i * 170; x0 = 60 - slide(lt, st, 500)
            dcard(d, (x0, y, W - 60, y + 140), outline=GOLD if i == 2 else None)
            d.rounded_rectangle((x0 + 22, y + 22, x0 + 152, y + 118), 18, fill=GOLD)
            text(d, (x0 + 87, y + 71), l, A(64), INK, "mm")
            text(d, (x0 + 180, y + 71), s, A(50), WHITE, "lm")
        if lt > at("outro", "Comment") - 0.3:
            pill(d, W // 2, 1080, "Comment below · Follow @sportssauce", 34, fg=INK, bgc=GOLD, anchor="m")

    draw_credits(ImageDraw.Draw(img), sid)
