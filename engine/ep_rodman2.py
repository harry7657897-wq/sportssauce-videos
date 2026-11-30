"""Rodman & Shelton, editorial light style (cream paper, Poppins, highlight boxes, sticker cut-outs)."""
import os, math
import ss2
import ep_rodman as base  # reuse script, timing helper and sound cues (same voiceover)
HERE = os.path.dirname(os.path.abspath(__file__))
CREAM = (241, 237, 228); INK = (20, 20, 22); PINK = (232, 64, 122); NAVY = (28, 52, 120)
TEN = (196, 222, 40); GOLD = (253, 185, 39)
ss2.set_theme(style="light", bg1=CREAM, bg2=CREAM, dots=(219, 213, 200), card=(255, 255, 255), acc=PINK,
              neg=PINK, white=(255, 255, 255), grey=(120, 114, 104), ink=INK, logo=GOLD, bar=INK,
              handle=INK, src=(140, 134, 122), credit_size=17, jersey_alpha=0,
              font_head=f"{HERE}/fonts/Poppins-ExtraBold.ttf", font_body=f"{HERE}/fonts/Poppins-SemiBold.ttf")
from ss2 import *
from PIL import ImageFilter, ImageChops

NAME = "rodman"
DATE = ""
JERSEY = ""
SOURCE = base.SOURCE
SCENES = base.SCENES
CUES = base.CUES
at = base.at

# ---------------- light-style helpers ----------------
def title(d, y, lines, size, a=1.0, dy=0):
    """lines: list of lists of (text, kind). kind: 'ink' | 'box:<rgb>' | rgb tuple"""
    f = A(size)
    for line in lines:
        x = 80
        for s, kind in line:
            w = tw(d, s, f)
            if isinstance(kind, str) and kind.startswith("box"):
                col = kind[1] if False else None
            if isinstance(kind, tuple) and len(kind) == 2 and kind[0] == "box":
                bx = kind[1]
                d.rectangle((x - 6, y + dy + int(size * 0.12), x + w + 18, y + dy + int(size * 1.18)), fill=bx)
                text(d, (x + 6, y + dy), s, f, (255, 255, 255))
                x += w + 30
            else:
                text(d, (x, y + dy), s, f, INK if kind == "ink" else kind)
                x += w
        y += int(size * 1.12)
    return y

def sticker(img, layer, x, y, shadow=NAVY, outline=14, off=(16, 14)):
    """layer: RGBA image with transparent background → white outline + coloured offset shadow."""
    a = layer.split()[3]
    o = a.filter(ImageFilter.MaxFilter(outline | 1))
    white = Image.new("RGBA", layer.size, (0, 0, 0, 0)); white.paste((255, 255, 255, 255), (0, 0), o)
    sh = Image.new("RGBA", layer.size, (0, 0, 0, 0)); sh.paste(shadow + (255,), (0, 0), o)
    img.paste(sh, (x + off[0], y + off[1]), sh); img.paste(white, (x, y), white); img.paste(layer, (x, y), layer)

def icon_layer(fn, size, *args):
    pad = 30
    L = Image.new("RGBA", (size + pad * 2, size + pad * 2), (0, 0, 0, 0))
    fn(ImageDraw.Draw(L), (size + pad * 2) // 2, (size + pad * 2) // 2, size // 2, *args)
    return L

def heart_layer(s, broken):
    L = Image.new("RGBA", (int(s * 3), int(s * 3)), (0, 0, 0, 0))
    base.heart(L, L.width // 2, int(L.height * 0.42), s, PINK, broken)
    return L

_cut = {}
def cutout(slot, height):
    """Cut a supplied photo out of its background (rembg), cached."""
    key = (slot, height)
    if key in _cut: return _cut[key]
    folder = f"{HERE}/photos_{NAME}"
    src = next((f"{folder}/{f}" for f in (os.listdir(folder) if os.path.isdir(folder) else [])
                if os.path.splitext(f)[0] == slot), None)
    if not src: _cut[key] = None; return None
    cache = f"{folder}/_{slot}_cut.png"
    if not os.path.exists(cache):
        from rembg import remove, new_session
        im = Image.open(src).convert("RGB"); im.thumbnail((1400, 1400))
        remove(im, session=new_session("u2net_human_seg")).save(cache)
    c = Image.open(cache); bb = c.getbbox(); c = c.crop(bb)
    c = c.resize((int(c.width * height / c.height), height))
    _cut[key] = c; return c

def card(d, box, r=24, fill=(255, 255, 255), outline=INK):
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=4)


def draw(v, img, d, sid, lt, dur, a, dy):
    T = ss2.TH
    P = v.photos

    if sid == "hook":
        title(d, 260, [[("Rodman", "ink")], [("& Shelton.", "ink")]], 120, a, dy)
        tr, bn = cutout("trinity", 620), cutout("ben", 620)
        if tr is not None and bn is not None:
            sticker(img, tr, 60, 760, PINK); sticker(img, bn, W - bn.width - 60, 760, NAVY)
        else:
            sticker(img, icon_layer(base.soccer, 230), 70, 760, NAVY)
            sticker(img, icon_layer(base.tennis, 210), W - 340, 780, PINK)
        br = ease((lt - at("hook", "reportedly")) / 0.6) if lt > at("hook", "reportedly") else 0
        sticker(img, heart_layer(110, br), W // 2 - 165, 740, INK)
        d = ImageDraw.Draw(img)
        if lt > at("hook", "reportedly"):
            k = back((lt - at("hook", "reportedly")) / 0.3)
            title(d, 1230, [[("Reportedly over.", ("box", PINK))]], int(96 * min(1.06, max(0.6, k))))

    elif sid == "who":
        title(d, 260, [[("The ", "ink"), ("couple.", ("box", NAVY))]], 120, a, dy)
        rows = [("Trinity Rodman", "USWNT · Washington Spirit", "Dennis Rodman's daughter", "She's", base.soccer, "trinity", PINK),
                ("Ben Shelton", "Tennis · Top U.S. player", "", "He's", base.tennis, "ben", NAVY)]
        for i, (nm, l1, l2, key, ic, slot, col) in enumerate(rows):
            st = at("who", key) - 0.2
            if lt < st: continue
            k = back((lt - st) / 0.3); x0 = 80 + int((1 - min(1, k)) * 300)
            y = 520 + i * 300
            card(d, (x0, y, W - 80, y + 260))
            ph = cutout(slot, 240)
            if ph is not None:
                img.paste(ph, (x0 + 20, y + 260 - ph.height), ph); d = ImageDraw.Draw(img)
            else:
                sticker(img, icon_layer(ic, 150), x0 + 10, y + 30, col); d = ImageDraw.Draw(img)
            text(d, (x0 + 250, y + 70), nm, A(62), INK, "lm")
            text(d, (x0 + 250, y + 140), l1, M(30, 700), col, "lm")
            if l2: text(d, (x0 + 250, y + 192), l2, M(26, 600), T["grey"], "lm")
        if lt > at("who", "March"):
            pill(d, W // 2, 1150, "Public since March 2025", 42, fg=INK, bgc=GOLD, anchor="m")

    elif sid == "report":
        title(d, 260, [[("Tuesday:", ("box", PINK))], [("the report.", "ink")]], 120, a, dy)
        sticker(img, heart_layer(100, 1.0), W // 2 - 150, 620, INK); d = ImageDraw.Draw(img)
        if lt > at("report", "nearly"):
            punch(d, (W // 2, 1040), "~2 years", 150, lt, at("report", "nearly"), INK)
            text(d, (W // 2, 1170), "together", M(40, 700), T["grey"], "mm")
        if lt > at("report", "Neither"):
            pill(d, W // 2, 1240, "Not officially confirmed", 40, fg=(255, 255, 255), bgc=INK, anchor="m")

    elif sid == "week":
        title(d, 260, [[("A brutal", "ink")], [("week.", ("box", PINK))]], 120, a, dy)
        rows = [("Lost a 3rd straight NWSL final", at("week", "Washington")),
                ("Breakup reported", at("week", "final") + 0.5),
                ("Shoulder injury: out of qualifiers", at("week", "shoulder"))]
        for i, (txt, st) in enumerate(rows):
            if lt < st: continue
            k = back((lt - st) / 0.3); x0 = 80 + int((1 - min(1, k)) * 300)
            y = 620 + i * 190
            card(d, (x0, y, W - 80, y + 160))
            d.ellipse((x0 + 30, y + 40, x0 + 110, y + 120), fill=PINK)
            text(d, (x0 + 70, y + 80), str(i + 1), A(52), (255, 255, 255), "mm")
            f = A(46 if len(txt) <= 34 else 38)
            text(d, (x0 + 140, y + 80), txt, f, INK, "lm")

    elif sid == "story":
        title(d, 260, [[("Her first", "ink")], [("words.", ("box", NAVY))]], 120, a, dy)
        st = at("story", "Trusting") - 0.4
        if lt > st:
            k = back((lt - st) / 0.35); s = min(1.0, k)
            w, h = int(600 * s), int(720 * s)
            if w > 40:
                x0, y0 = W // 2 - w // 2, 620
                m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), 40, fill=255)
                g = Image.linear_gradient("L").resize((w, h))
                grad = Image.merge("RGB", (g.point(lambda q: 150 + q // 3), g.point(lambda q: 60 + q // 5), g.point(lambda q: 170 - q // 3)))
                lay = Image.new("RGBA", (w, h), (0, 0, 0, 0)); lay.paste(grad, (0, 0), m)
                sticker(img, lay, x0, y0, INK, outline=10, off=(14, 14)); d = ImageDraw.Draw(img)
                if s > 0.95:
                    for i in range(3):
                        d.rounded_rectangle((x0 + 30 + i * 185, y0 + 28, x0 + 195 + i * 185, y0 + 36), 4, fill=(255, 255, 255))
                    text(d, (x0 + 40, y0 + 80), "INSTAGRAM STORY · WEDNESDAY", M(22, 700), (255, 235, 245))
                    text(d, (W // 2, y0 + h // 2 - 40), "“Trusting the", A(62), (255, 255, 255), "mm")
                    text(d, (W // 2, y0 + h // 2 + 40), "process.", A(62), (255, 255, 255), "mm")
                    if lt > at("story", "Reset"):
                        punch(d, (W // 2, y0 + h // 2 + 150), "Reset time.”", 72, lt, at("story", "Reset"), GOLD)

    elif sid == "ben":
        title(d, 260, [[("Meanwhile,", "ink")], [("Shelton.", ("box", NAVY))]], 120, a, dy)
        ph = cutout("ben", 560)
        if ph is not None:
            sticker(img, ph, W - ph.width - 40, 620, NAVY)
        else:
            sticker(img, icon_layer(base.tennis, 240), W - 400, 600, NAVY)
        d = ImageDraw.Draw(img)
        if lt > at("ben", "ATP") - 0.2:
            pill(d, 80, 650, "Season ended at the ATP Finals", 34, fg=INK, bgc=TEN)
        if lt > at("ben", "Juan") - 0.3:
            card(d, (80, 980, W - 80, 1260))
            text(d, (120, 1040), "NEW COACH", M(28, 700), T["grey"], "lm")
            text(d, (120, 1120), "Juan Carlos Ferrero", A(64), INK, "lm")
            text(d, (120, 1200), "Carlos Alcaraz's former coach", M(30, 700), NAVY, "lm")

    elif sid == "outro":
        title(d, 260, [[("Back", "ink")], [("together?", ("box", PINK))]], 130, a, dy)
        sticker(img, heart_layer(100, max(0.0, 1 - ease(lt / 1.5))), W // 2 - 150, 600, INK); d = ImageDraw.Draw(img)
        if lt > at("outro", "Tell") - 0.6:
            for i, (s, col) in enumerate([("YES", GOLD), ("NO", PINK)]):
                x = 120 + i * 440
                card(d, (x, 1000, x + 400, 1160), fill=col)
                text(d, (x + 200, 1078), s, A(90), INK if i == 0 else (255, 255, 255), "mm")
        if lt > at("outro", "Tell"):
            text(d, (W // 2, 1240), "Comment YES or NO", M(38, 700), INK, "mm")
        if lt > at("outro", "follow"):
            text(d, (W // 2, 1310), "Follow @sportssauce for more", M(36, 700), T["grey"], "mm")
