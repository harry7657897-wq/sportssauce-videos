"""Sports Sauce news-style Facebook photo posts (1080x1350), brand badge top-right.

Run:  python3 post.py spec.json out.png
Spec (JSON) — common keys:
  "template": "headline" | "quote" | "list" | "split" | "boxed"
  "photo": path to a bank photo (full-bleed);  "photo2": second photo (split)
  "focus": [fx, fy] 0-1 crop focus for photo (default [0.5, 0.3]); "focus2" likewise
  "accent": [r,g,b] team colour (default Sports Sauce gold)
  "credit": "Name, licence · Name, licence"   (always required when a photo is used)
Templates:
  headline: "lines": ["LOST 7 STRAIGHT"], "hi": ["7 STRAIGHT"] (words drawn in accent), "sub": "BLEW DOUBLE-DIGIT LEADS IN 4 OF 7"
  boxed:    "lines": ["JAGUARS BEAT TITANS 37-20", "TO MOVE TO 8-3"]  (white boxes, accent text)
  quote:    "quote": "...", "who": "MIKE MACDONALD", "context": "ON A POSSIBLE QB CHANGE"
  list:     "title": "IRON BOWL STREAK", "rows": [["30-23","2026","AUBURN"], ...], "row_colors": [[r,g,b],...], "cut": cut-out PNG for the right side, optional "cut_h" (height, default 1050) / "cut_dx" (right overhang, default 60)
  split:    two photos side by side + "lines"/"hi"/"sub" headline at the bottom
Rules: every number/quote must be verified in 2+ sources the same run; quotes must be exact, short and attributed.
No team or league logos. The brand badge is added automatically.
"""
import json, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1350
GOLD, INK, WHITE = (253, 196, 37), (16, 16, 16), (255, 255, 255)


def font(name, size): return ImageFont.truetype(f"{HERE}/fonts/{name}.ttf", size)
def ANTON(s): return font("Anton", s)
def BARLOW(s, bold=True): return font("BarlowCondensed-Bold" if bold else "BarlowCondensed-SemiBold", s)


def cover(path, size, focus=(0.5, 0.3)):
    im = Image.open(path).convert("RGB"); w, h = size
    s = max(w / im.width, h / im.height); im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    x = int((im.width - w) * focus[0]); y = int((im.height - h) * focus[1])
    return im.crop((x, y, x + w, y + h))


def gradient(img, y0, y1, alpha_max=235, color=(10, 10, 12)):
    g = Image.new("L", (1, H), 0)
    for y in range(H):
        t = 0 if y < y0 else min(1, (y - y0) / max(1, y1 - y0))
        g.putpixel((0, y), int(alpha_max * t ** 1.2))
    g = g.resize((W, H)); ov = Image.new("RGB", (W, H), color)
    img.paste(ov, (0, 0), g)


def badge(img, size=150, pad=36):
    b = Image.open(f"{HERE}/brand/logo_square.png").convert("RGB").resize((size, size), Image.LANCZOS)
    img.paste(b, (W - size - pad, pad))


def credit(d, text, y=H - 22, color=(200, 200, 200)):
    if text: d.text((W // 2, y), "Photo: " + text + ", via Wikimedia Commons", font=BARLOW(19, False), fill=color, anchor="ms")


def fit_lines(d, lines, maxw, start, fnt=ANTON, minsize=50):
    s = start
    while s > minsize and max(d.textlength(l, font=fnt(s)) for l in lines) > maxw: s -= 4
    return s


def draw_hi_line(d, x, y, line, hi, size, base=WHITE, acc=GOLD, anchor="mm"):
    """Draw a line centred at x where any phrase in `hi` is coloured with acc."""
    f = ANTON(size); total = d.textlength(line, font=f); cx = x - total / 2
    segs = [(line, base)]
    for h in hi or []:
        out = []
        for t, c in segs:
            if c == base and h in t:
                a, b = t.split(h, 1); out += [(a, base), (h, acc), (b, base)]
            else: out.append((t, c))
        segs = out
    for t, c in segs:
        if t: d.text((cx, y), t, font=f, fill=c, anchor="lm"); cx += d.textlength(t, font=f)


def headline_block(img, d, sp, top_y):
    lines = [l.upper() for l in sp.get("lines", [])]; hi = [h.upper() for h in sp.get("hi", [])]
    acc = tuple(sp.get("accent", GOLD)); acc = acc if sum(acc) > 200 else GOLD
    size = fit_lines(d, lines, W - 80, 150)
    y = top_y
    for l in lines:
        draw_hi_line(d, W // 2, y + size // 2, l, hi, size, WHITE, acc); y += int(size * 1.02)
    if sp.get("sub"):
        ss = fit_lines(d, [sp["sub"].upper()], W - 80, 64, BARLOW, 30)
        d.text((W // 2, y + 18), sp["sub"].upper(), font=BARLOW(ss), fill=WHITE, anchor="mt"); y += ss + 30
    return y


def t_headline(sp):
    img = cover(sp["photo"], (W, H), sp.get("focus", (0.5, 0.25))); d = ImageDraw.Draw(img)
    lines = sp.get("lines", []); size = fit_lines(d, [l.upper() for l in lines], W - 80, 150)
    block = len(lines) * size * 1.02 + (90 if sp.get("sub") else 0)
    top = int(H - 70 - block)
    gradient(img, top - 360, top + 60); d = ImageDraw.Draw(img)
    headline_block(img, d, sp, top)
    return img


def t_split(sp):
    img = Image.new("RGB", (W, H), INK)
    a = cover(sp["photo"], (W // 2 - 4, H), sp.get("focus", (0.5, 0.2))); b = cover(sp["photo2"], (W // 2 - 4, H), sp.get("focus2", (0.5, 0.2)))
    img.paste(a, (0, 0)); img.paste(b, (W // 2 + 4, 0)); d = ImageDraw.Draw(img)
    lines = sp.get("lines", []); size = fit_lines(d, [l.upper() for l in lines], W - 80, 150)
    top = int(H - 70 - (len(lines) * size * 1.02 + (90 if sp.get("sub") else 0)))
    gradient(img, top - 360, top + 60, color=tuple(int(c * 0.35) for c in sp.get("accent", (20, 30, 90)))); d = ImageDraw.Draw(img)
    headline_block(img, d, sp, top)
    return img


def t_boxed(sp):
    img = cover(sp["photo"], (W, H), sp.get("focus", (0.5, 0.2))); d = ImageDraw.Draw(img)
    acc = tuple(sp.get("accent", (0, 101, 118)))
    lines = [l.upper() for l in sp["lines"]]; size = fit_lines(d, lines, W - 140, 104)
    y = H - 110 - len(lines) * int(size * 1.18)
    for i, l in enumerate(lines):
        tw = d.textlength(l, font=ANTON(size)); x = 60 + (i % 2) * min(120, W - 120 - tw - 60)
        d.rectangle((x - 22, y, x + tw + 22, y + int(size * 1.18)), fill=WHITE)
        d.text((x, y + int(size * 0.59)), l, font=ANTON(size), fill=acc, anchor="lm"); y += int(size * 1.18)
    return img


def t_quote(sp):
    img = cover(sp["photo"], (W, H), sp.get("focus", (0.5, 0.15))); d = ImageDraw.Draw(img)
    acc = tuple(sp.get("accent", GOLD))
    q = sp["quote"].upper(); words = q.split()
    size = 96
    while True:
        lines, cur = [], ""
        for w_ in words:
            t = (cur + " " + w_).strip()
            if d.textlength(t, font=ANTON(size)) > W - 200: lines.append(cur); cur = w_
            else: cur = t
        lines.append(cur)
        if len(lines) * size * 1.05 < 520 or size < 56: break
        size -= 6
    ph = int(len(lines) * size * 1.05) + 260
    y0 = H - 40 - ph
    d.rounded_rectangle((40, y0, W - 40, H - 40), 22, fill=WHITE)
    d.rectangle((80, y0 + 30, 140, y0 + 90), fill=(60, 60, 60)); d.text((110, y0 + 66), "“", font=ANTON(80), fill=WHITE, anchor="mm")
    y = y0 + 110
    for l in lines: d.text((80, y), l, font=ANTON(size), fill=INK); y += int(size * 1.05)
    who = sp["who"].upper(); tw = d.textlength(who, font=BARLOW(40))
    y += 22
    d.rectangle((80, y + 14, 80 + tw + 24, y + 64), fill=acc); d.text((92, y + 39), who, font=BARLOW(40), fill=INK if sum(acc) > 380 else WHITE, anchor="lm")
    if sp.get("context"): d.text((80, y + 80), sp["context"].upper(), font=BARLOW(30, False), fill=(40, 40, 40))
    return img


def t_list(sp):
    img = Image.new("RGBA", (W, H), (246, 244, 240, 255)); d = ImageDraw.Draw(img)
    for yy in range(30, H, 40):
        for xx in range(30, W, 40): d.ellipse((xx - 2, yy - 2, xx + 2, yy + 2), fill=(225, 220, 212))
    acc = tuple(sp.get("accent", (24, 44, 104)))
    if sp.get("cut"):
        sys.path.insert(0, HERE); from cutouts import load_cut, nice_sticker
        c = load_cut(sp["cut"], int(sp.get("cut_h", 1050))); nice_sticker(img, c, W - c.width + int(sp.get("cut_dx", 60)), H - 60 - c.height, acc); d = ImageDraw.Draw(img)
    d.rectangle((40, 40, 40 + d.textlength("SPORTS SAUCE", font=BARLOW(44)) + 30, 92), fill=GOLD)
    d.text((55, 66), "SPORTS SAUCE", font=BARLOW(44), fill=INK, anchor="lm")
    t = sp["title"].upper(); ts = fit_lines(d, [t], W - 300, 76, ANTON, 40)
    d.rectangle((40, 96, 40 + d.textlength(t, font=ANTON(ts)) + 30, 96 + int(ts * 1.3)), fill=acc)
    d.text((55, 96 + int(ts * 0.65)), t, font=ANTON(ts), fill=WHITE, anchor="lm")
    rows = sp["rows"]; colors = sp.get("row_colors") or [acc] * len(rows)
    y = 96 + int(ts * 1.3) + 50; rh = min(150, (H - 120 - y) // max(1, len(rows)))
    for i, r in enumerate(rows):
        big = r[0]; bw = max(250, int(d.textlength(big, font=ANTON(int(rh * 0.62))) + 40))
        d.rectangle((40, y, 40 + bw, y + rh - 26), fill=tuple(colors[i % len(colors)]))
        d.text((40 + bw // 2, y + (rh - 26) // 2), big, font=ANTON(int(rh * 0.62)), fill=WHITE, anchor="mm")
        if len(r) > 1: d.text((60 + bw, y + (rh - 26) // 2 - (14 if len(r) > 2 else 0)), r[1], font=BARLOW(int(rh * 0.3)), fill=INK, anchor="lm")
        if len(r) > 2: d.text((60 + bw, y + (rh - 26) // 2 + 24), r[2], font=BARLOW(int(rh * 0.22), False), fill=(90, 90, 90), anchor="lm")
        d.line((40, y + rh - 12, 640, y + rh - 12), fill=(210, 205, 196), width=2); y += rh
    return img.convert("RGB")


def main(spec_path, out):
    sp = json.load(open(spec_path))
    sp = {k: (os.path.join(HERE, v) if k in ("photo", "photo2", "cut") and not os.path.isabs(v) else v) for k, v in sp.items()}
    img = {"headline": t_headline, "quote": t_quote, "list": t_list, "split": t_split, "boxed": t_boxed}[sp["template"]](sp)
    d = ImageDraw.Draw(img)
    if sp["template"] != "list": badge(img)
    credit(d, sp.get("credit", ""), color=(110, 110, 110) if sp["template"] in ("list", "quote") else (210, 210, 210))
    img.save(out, quality=92)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
