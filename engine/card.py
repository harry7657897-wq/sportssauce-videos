"""Branded 1080x1350 Facebook photo-post graphic in the Sports Sauce light editorial style.

Example:
    python3 card.py --out /tmp/post.png --title "Klay is" --box "9 threes" --title2 "from history." \
        --stat "2,965" --stat-label "career 3PM (Ray Allen: 2,973)" --cut photos_klayray/_k_rio_cut.png \
        --credit "Agência Brasil Fotografias, CC BY 2.0" --accent 152,0,46 --pill "How many games? 👇"
Every number on the card must be verified (2+ sources) in the same run.
"""
import argparse, os
from PIL import Image, ImageDraw, ImageFont
from cutouts import load_cut, nice_sticker

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1350
CREAM, INK, GOLD, GREY, WHITE = (242, 238, 230), (18, 18, 20), (253, 185, 39), (120, 114, 104), (255, 255, 255)


def F(size, bold=True):
    return ImageFont.truetype(f"{HERE}/fonts/{'Poppins-ExtraBold' if bold else 'Poppins-SemiBold'}.ttf", size)


def rgb(s): return tuple(int(x) for x in s.split(","))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True); ap.add_argument("--title", default=""); ap.add_argument("--box", default="")
    ap.add_argument("--title2", default=""); ap.add_argument("--stat", default=""); ap.add_argument("--stat-label", default="")
    ap.add_argument("--cut", default=""); ap.add_argument("--cut2", default=""); ap.add_argument("--credit", default="")
    ap.add_argument("--accent", default="200,16,46"); ap.add_argument("--accent2", default="24,44,104"); ap.add_argument("--pill", default="")
    a = ap.parse_args()
    acc, acc2 = rgb(a.accent), rgb(a.accent2)
    img = Image.new("RGBA", (W, H), CREAM + (255,)); d = ImageDraw.Draw(img)
    for y in range(20, H, 36):
        for x in range(20, W, 36): d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=(220, 214, 202))
    # photo(s)
    if a.cut and a.cut2:
        c1, c2 = load_cut(a.cut, 640), load_cut(a.cut2, 640)
        nice_sticker(img, c1, 20, H - 150 - c1.height, acc); nice_sticker(img, c2, W - c2.width - 20, H - 150 - c2.height, acc2)
    elif a.cut:
        c = load_cut(a.cut, 760)
        nice_sticker(img, c, W - c.width + 40, H - 150 - c.height, acc)
    d = ImageDraw.Draw(img)
    # logo
    d.rounded_rectangle((60, 50, 330, 100), 12, fill=GOLD); d.text((195, 76), "SPORTS SAUCE", font=F(28), fill=INK, anchor="mm")
    # title
    y = 150; fs = 92
    def fit(t, size):
        while size > 50 and d.textlength(t, font=F(size)) > W - 120: size -= 4
        return size
    if a.title:
        s = fit(a.title, fs); d.text((60, y), a.title, font=F(s), fill=INK); y += int(s * 1.15)
    if a.box:
        s = fit(a.box, fs); tw = d.textlength(a.box, font=F(s))
        d.rectangle((52, y + 8, 68 + tw, y + int(s * 1.12)), fill=acc); d.text((60, y), a.box, font=F(s), fill=WHITE); y += int(s * 1.2)
    if a.title2:
        s = fit(a.title2, fs); d.text((60, y), a.title2, font=F(s), fill=INK); y += int(s * 1.15)
    # stat card
    if a.stat:
        cy = y + 30
        lw = max(d.textlength(a.stat, font=F(120)) + 80, d.textlength(a.stat_label, font=F(28, False)) + 80, 380)
        d.rounded_rectangle((60, cy, 60 + lw, cy + 230), 24, fill=WHITE, outline=INK, width=4)
        d.text((100, cy + 20), a.stat, font=F(120), fill=acc)
        d.text((100, cy + 180), a.stat_label, font=F(28, False), fill=GREY)
    if a.pill:
        tw = d.textlength(a.pill, font=F(38)); x0 = (W - tw) // 2 - 30
        d.rounded_rectangle((x0, H - 220, x0 + tw + 60, H - 150), 35, fill=GOLD); d.text((W // 2, H - 185), a.pill, font=F(38), fill=INK, anchor="mm")
    d.text((W - 60, H - 95), "@sportssauce", font=F(30), fill=INK, anchor="rm")
    if a.credit:
        d.text((W // 2, H - 45), "Photo: " + a.credit + ", via Wikimedia Commons", font=F(18, False), fill=GREY, anchor="mm")
    img.convert("RGB").save(a.out, quality=92)


if __name__ == "__main__":
    main()
