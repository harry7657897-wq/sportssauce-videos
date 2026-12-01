"""Clean cut-out stickers.

Photos are often cropped by their frame (a hand, an elbow or the waist hits the photo border).
Pasted as-is, those body parts end in a hard straight line in mid-air, which looks bad.
`nice_sticker` detects every side where the cut-out touches the original photo border and
fades that side out softly, then draws the white outline + coloured shadow from the faded alpha,
so cropped limbs melt away instead of ending in a straight cut.

Usage in an episode:
    from cutouts import load_cut, nice_sticker
    c = load_cut(path_to_cut_png, height=900)
    nice_sticker(img, c, x, y, shadow=(200, 16, 46))
Rules: anchor the main figure's cropped side to a screen edge (or behind a card) when you can;
otherwise the fade handles it. Always check the stills image.
"""
from PIL import Image, ImageFilter, ImageChops
import numpy as np

_cache = {}


def cropped_sides(rgba, depth=3, thr=0.08):
    a = np.asarray(rgba.split()[3], dtype=np.float32) / 255.0
    sides = {}
    for name, strip in (("top", a[:depth, :]), ("bottom", a[-depth:, :]), ("left", a[:, :depth]), ("right", a[:, -depth:])):
        sides[name] = float((strip > 0.5).mean())
    return {k for k, v in sides.items() if v > thr}


def soften(rgba, sides, frac=0.14):
    if not sides: return rgba
    w, h = rgba.size
    a = np.asarray(rgba.split()[3], dtype=np.float32)
    g = np.ones((h, w), dtype=np.float32)
    fy, fx = max(1, int(h * frac)), max(1, int(w * frac))
    ramp_y = np.linspace(0, 1, fy) ** 1.3
    ramp_x = np.linspace(0, 1, fx) ** 1.3
    if "bottom" in sides: g[-fy:, :] *= ramp_y[::-1, None]
    if "top" in sides: g[:fy, :] *= ramp_y[:, None]
    if "left" in sides: g[:, :fx] *= ramp_x[None, :]
    if "right" in sides: g[:, -fx:] *= ramp_x[::-1][None, :]
    out = rgba.copy()
    out.putalpha(Image.fromarray(np.clip(a * g, 0, 255).astype(np.uint8)))
    return out


def load_cut(path, height, fade=True):
    """Load a cut-out PNG, trimmed and scaled. Records which sides were cropped by the photo frame."""
    key = (path, height)
    if key not in _cache:
        c = Image.open(path).convert("RGBA")
        c = c.crop(c.getbbox())
        c = c.resize((max(1, int(c.width * height / c.height)), height), Image.LANCZOS)
        c.info["cropped"] = cropped_sides(c) if fade else set()
        _cache[key] = c
    return _cache[key]


def _ramp(n):
    return (np.linspace(0, 1, max(1, n)) ** 1.6).astype(np.float32)


def nice_sticker(img, layer, x, y, shadow=(24, 44, 104), outline=14, off=(16, 14)):
    """White outline + coloured offset shadow; sides cropped by the photo frame fade out cleanly."""
    pad = outline + max(off) + 4
    W, H = layer.width + pad * 2, layer.height + pad * 2
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); L.paste(layer, (pad, pad), layer)
    o = L.split()[3].filter(ImageFilter.MaxFilter(outline | 1))
    comp = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sh = Image.new("RGBA", (W, H), shadow + (0,)); sh.putalpha(o)
    comp.alpha_composite(sh, (off[0], off[1]))
    white = Image.new("RGBA", (W, H), (255, 255, 255, 0)); white.putalpha(o)
    comp.alpha_composite(white); comp.alpha_composite(L)
    sides = layer.info.get("cropped", cropped_sides(layer))
    if sides:
        a = np.asarray(comp.split()[3], dtype=np.float32)
        g = np.ones((H, W), dtype=np.float32)
        fb, fs = int(layer.height * 0.16) + pad, int(layer.width * 0.12) + pad
        if "bottom" in sides: g[-fb:, :] *= _ramp(fb)[::-1, None]
        if "top" in sides: g[:fb, :] *= _ramp(fb)[:, None]
        if "left" in sides: g[:, :fs] *= _ramp(fs)[None, :]
        if "right" in sides: g[:, -fs:] *= _ramp(fs)[::-1][None, :]
        comp.putalpha(Image.fromarray(np.clip(a * g, 0, 255).astype(np.uint8)))
    X, Y = x - pad, y - pad
    img.alpha_composite(comp, (max(0, X), max(0, Y)), (max(0, -X), max(0, -Y)))
