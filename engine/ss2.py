"""Sports Sauce v2 engine: themed colours, Anton/Montserrat fonts, flash transitions,
punch-in numbers, pop captions, Ken Burns photos, music bed + SFX."""
import json, os, sys, subprocess, importlib, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageEnhance

W, H, FPS = 1080, 1920, 30
HERE = os.path.dirname(os.path.abspath(__file__))
ANTON = f"{HERE}/fonts/Anton.ttf"
MONT = f"{HERE}/fonts/Montserrat.ttf"

# theme (episodes may override via set_theme)
TH = dict(bg1=(12, 24, 58), bg2=(3, 7, 20), card=(24, 42, 88), acc=(253, 185, 39),
          neg=(255, 90, 90), white=(248, 248, 245), grey=(150, 165, 200), ink=(10, 12, 20))

def set_theme(**kw): TH.update(kw)

_fc = {}
def A(size):  # headline font (Anton by default)
    p = TH.get("font_head", ANTON); k = ("A", p, size)
    if k not in _fc: _fc[k] = ImageFont.truetype(p, size)
    return _fc[k]
def M(size, w=800):  # body font (Montserrat by default)
    p = TH.get("font_body", MONT); k = ("M", p, size, w)
    if k not in _fc:
        f = ImageFont.truetype(p, size)
        try: f.set_variation_by_axes([w])
        except Exception: pass
        _fc[k] = f
    return _fc[k]

def ease(x):
    x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
def back(x):  # overshoot ease
    x = max(0.0, min(1.0, x)); c = 1.9
    return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2

def tw(d, s, f):
    b = d.textbbox((0, 0), s, font=f); return b[2] - b[0]
def text(d, xy, s, f, fill, anchor="la", stroke=0, sfill=(0, 0, 0)):
    d.text(xy, s, font=f, fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=sfill)

def punch(d, xy, s, base, lt, start, fill, anchor="mm", dur=0.35):
    """Number/word that slams in with overshoot."""
    if lt < start: return
    k = back((lt - start) / dur)
    size = max(8, int(base * (1.6 - 0.6 * k)))
    text(d, xy, s, A(size), fill, anchor)

def make_bg(jersey):
    if TH.get("style") == "light":
        bg = Image.new("RGB", (W, H), TH["bg1"]); d = ImageDraw.Draw(bg)
        for x in range(30, W, 44):
            for yy in range(30, H, 44): d.ellipse((x - 2, yy - 2, x + 2, yy + 2), fill=TH["dots"])
        return bg
    y = np.linspace(0, 1, H)[:, None]; x = np.linspace(-1, 1, W)[None, :]
    r = np.sqrt(x ** 2 + ((y - 0.35) * 1.6) ** 2)
    t = np.clip(r, 0, 1)[..., None]
    c1 = np.array(TH["bg1"]); c2 = np.array(TH["bg2"])
    arr = (c1 * (1 - t) + c2 * t).astype(np.uint8)
    bg = Image.fromarray(arr, "RGB")
    noise = Image.effect_noise((W, H), 10).convert("L")
    bg = Image.blend(bg, Image.merge("RGB", (noise,) * 3), 0.035)
    d = ImageDraw.Draw(bg, "RGBA")
    for i in range(-H, W, 160):
        d.line((i, H, i + H * 0.55, 0), fill=(255, 255, 255, 7), width=40)
    if jersey:
        m = Image.new("L", (W, H), 0)
        ImageDraw.Draw(m).text((W + 40, 1050), jersey, font=A(1000), fill=TH.get("jersey_alpha", 16), anchor="rm")
        bg = Image.composite(Image.new("RGB", (W, H), (255, 255, 255)), bg, m)
    return bg

def logo(d, x, y, size=40):
    bp = os.path.join(HERE, "brand", "logo_square.png")
    if TH.get("style") == "light" and os.path.exists(bp) and getattr(d, "_image", None) is not None:
        b = Image.open(bp).convert("RGB").resize((112, 112), Image.LANCZOS)
        d._image.paste(b, (x, y - 24)); return
    if TH.get("style") == "light":
        f = M(30, 900); w = tw(d, "SPORTS SAUCE", f)
        d.rounded_rectangle((x, y - 4, x + w + 36, y + 50), 10, fill=TH["logo"])
        text(d, (x + 18 + w // 2, y + 23), "SPORTS SAUCE", f, TH["ink"], "mm"); return
    f = M(size, 900); wS, wA = tw(d, "SPORTS", f), tw(d, "SAUCE", f); pad = int(size * 0.35)
    h = size + pad * 2
    d.rectangle((x, y, x + wS + pad * 2, y + h), fill=TH["acc"])
    text(d, (x + pad, y + h // 2), "SPORTS", f, TH["ink"], "lm")
    x2 = x + wS + pad * 2
    d.rectangle((x2, y, x2 + wA + pad * 2, y + h), fill=TH["ink"], outline=TH["acc"], width=4)
    text(d, (x2 + pad, y + h // 2), "SAUCE", f, TH["acc"], "lm")

def pill(d, x, y, s, size=40, fg=None, bgc=None, anchor="l"):
    fg = fg or TH["ink"]; bgc = bgc or TH["acc"]
    f = M(size, 900); w = tw(d, s, f); h = int(size * 1.7)
    if anchor == "m": x = x - (w + size * 1.2) // 2
    elif anchor == "r": x = x - (w + size * 1.2)
    d.rounded_rectangle((x, y, x + w + size * 1.2, y + h), h // 2, fill=bgc)
    text(d, (x + size * 0.6, y + h // 2), s, f, fg, "lm")

def headline(d, y, lines, size, alpha, dy):
    f = A(size)
    for line in lines:
        x = 80
        for s, c in line:
            c = tuple(int(v * alpha + TH["bg1"][i] * (1 - alpha)) for i, v in enumerate(c))
            text(d, (x, y + dy), s, f, c); x += tw(d, s, f)
        y += int(size * 1.08)
    return y

class Photos:
    def __init__(self, folder):
        self.p, self.credits = {}, {}
        if os.path.exists(f"{folder}/credits.json"): self.credits = json.load(open(f"{folder}/credits.json"))
        if os.path.isdir(folder):
            for fn in os.listdir(folder):
                s, ext = os.path.splitext(fn)
                if ext.lower() in (".jpg", ".jpeg", ".png", ".webp"):
                    im = Image.open(f"{folder}/{fn}").convert("RGB")
                    im = ImageEnhance.Contrast(im).enhance(1.08); im = ImageEnhance.Color(im).enhance(1.1)
                    self.p[s] = im
    def ken(self, slot, size, prog, focus=(0.5, 0.35), zoom=(1.0, 1.12)):
        """Slow zoom crop of photo into size=(w,h)."""
        im = self.p[slot]; w, h = size
        prog = max(0.0, min(1.0, prog)); z = zoom[0] + (zoom[1] - zoom[0]) * prog
        base = ImageOps.fit(im, (int(w * 1.0), int(h * 1.0)), centering=focus, method=Image.BILINEAR) if False else None
        sw, sh = im.size; scale = max(w / sw, h / sh) * z
        cw, ch = w / scale, h / scale
        cx = min(max(focus[0] * sw, cw / 2), sw - cw / 2); cy = min(max(focus[1] * sh, ch / 2), sh - ch / 2)
        box = (max(0.0, cx - cw / 2), max(0.0, cy - ch / 2), min(float(sw), cx + cw / 2), min(float(sh), cy + ch / 2))
        return im.resize((w, h), Image.BILINEAR, box=box)
    def credit(self, d, slot, x1, y1):
        c = self.credits.get(slot)
        if not c: return
        cs = TH.get("credit_size", 24); f = M(cs, 600); s = "Photo: " + c; w = tw(d, s, f)
        h = int(cs * 1.55)
        d.rectangle((x1 - w - 16, y1 - h, x1, y1), fill=(0, 0, 0))
        text(d, (x1 - 8, y1 - h // 2), s, f, (200, 200, 200), "rm")

# ---------- audio ----------
SR = 24000
def _env(n, a, r):
    e = np.ones(n); a = int(a * SR); r = int(r * SR)
    if a: e[:a] = np.linspace(0, 1, a)
    if r: e[-r:] *= np.linspace(1, 0, r)
    return e
def kick():
    n = int(0.35 * SR); t = np.arange(n) / SR
    f = 120 * np.exp(-t * 18) + 45
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9)
def hat():
    n = int(0.06 * SR); x = np.random.randn(n); x = np.diff(np.concatenate([[0], x]))
    return x * np.exp(-np.arange(n) / SR * 60) * 0.35
def whoosh(dur=0.45):
    n = int(dur * SR); x = np.random.randn(n)
    k = np.linspace(0.02, 0.4, n); y = np.zeros(n); acc = 0
    for i in range(n): acc += k[i] * (x[i] - acc); y[i] = acc
    return y * np.sin(np.linspace(0, np.pi, n)) ** 2 * 1.4
def boom():
    n = int(1.2 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * (60 * np.exp(-t * 2) + 30) * t) * np.exp(-t * 3) + np.random.randn(n) * np.exp(-t * 25) * 0.4)
def tick():
    n = int(0.09 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * 1700 * t) * np.exp(-t * 55) * 0.6
def _lp(x, k):
    y = np.zeros_like(x); acc = 0.0; kk = np.broadcast_to(np.asarray(k, float), x.shape)
    for i in range(len(x)): acc += kk[i] * (x[i] - acc); y[i] = acc
    return y
def crowd(dur=2.6):
    n = int(dur * SR); t = np.arange(n) / SR
    x = _lp(np.random.randn(n), 0.18) - _lp(np.random.randn(n), 0.01) * 0.5
    mod = 1 + 0.25 * np.sin(2 * np.pi * 3.1 * t) * np.random.rand()
    env = np.minimum(1, t / 0.25) * np.exp(-np.maximum(0, t - 0.8) * 1.4)
    return x * env * mod * 2.2
def riser(dur=1.4):
    n = int(dur * SR); t = np.arange(n) / SR
    f = 200 + 1400 * (t / dur) ** 2
    tone = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.25
    nz = _lp(np.random.randn(n), 0.05 + 0.4 * t / dur)
    return (tone + nz) * (t / dur) ** 2
def snare():
    n = int(0.2 * SR); t = np.arange(n) / SR
    return (np.random.randn(n) * np.exp(-t * 22) * 0.5 + np.sin(2 * np.pi * 190 * t) * np.exp(-t * 30) * 0.4)
def bass(freq, dur):
    n = int(dur * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * freq * t) + 0.3 * np.sin(4 * np.pi * freq * t)) * _env(n, 0.01, 0.08) * 0.5

def pad_chord(freqs, dur):
    n = int(dur * SR); t = np.arange(n) / SR
    x = sum(np.sin(2 * np.pi * f * t) * 0.6 + np.sin(2 * np.pi * f * 2.003 * t) * 0.15 for f in freqs)
    env = np.minimum(1, t / 0.6) * np.minimum(1, (dur - t) / 0.8)
    return x * env * 0.25
def piano(f, dur=1.6):
    n = int(dur * SR); t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * t) + 0.4 * np.sin(4 * np.pi * f * t) + 0.15 * np.sin(6 * np.pi * f * t)
    return x * np.exp(-t * 2.6) * np.minimum(1, t / 0.005) * 0.35
def soft_kick():
    return kick() * 0.55

def build_lofi(total):
    n = int(total * SR); mus = np.zeros(n)
    def put(s, t):
        i = int(t * SR)
        if i < 0 or i >= n: return
        j = min(n, i + len(s)); mus[i:j] += s[: j - i]
    bpm = 78; beat = 60 / bpm; bar = beat * 4
    prog = [[220.0, 261.63, 329.63], [174.61, 220.0, 261.63], [261.63, 329.63, 392.0], [196.0, 246.94, 293.66]]  # Am F C G
    t = 0; k = 0
    while t < total:
        ch = prog[k % 4]
        put(pad_chord(ch, bar + 0.3), t)
        put(bass(ch[0] / 2, bar * 0.9) * 0.6, t)
        for b in range(4):
            tb = t + b * beat
            if b in (0, 2): put(soft_kick(), tb)
            if b in (1, 3): put(snare() * 0.25, tb)
            put(hat() * 0.5, tb + beat / 2)
            put(piano(ch[(b + k) % 3] * 2, 1.4), tb + (beat / 2 if b % 2 else 0))
        t += bar; k += 1
    crackle = (np.random.rand(n) > 0.9993) * np.random.randn(n) * 0.5
    mus += crackle
    fade = np.minimum(1, np.linspace(0, total / 1.2, n)) * np.minimum(1, np.linspace(total / 1.5, 0, n) + 0.0001)
    return mus * fade

def build_audio(voice, total, scene_starts, cues):
    n = int(total * SR); mus = np.zeros(n); sfx = np.zeros(n)
    if TH.get("music") == "lofi":
        mus = build_lofi(total)
    def put(buf, s, t):
        i = int(t * SR)
        if i < 0 or i >= len(buf): return
        j = min(len(buf), i + len(s)); buf[i:j] += s[: j - i]
    bpm = 96; beat = 60 / bpm; notes = [55, 55, 65.4, 49]
    t = 0 if TH.get("music") != "lofi" else 10 ** 9; b = 0
    while t < total - 0.5:
        put(mus, kick() * 0.9, t)
        put(mus, hat(), t + beat / 2)
        if b % 2 == 1: put(mus, snare() * 0.6, t)
        if b % 2 == 0: put(mus, bass(notes[(b // 4) % 4], beat * 1.8), t)
        t += beat; b += 1
    if TH.get("music") != "lofi":
        mus *= np.minimum(1, np.linspace(0, 6, n)) * np.minimum(1, np.linspace(6, 0, n) * 3 + 0.0001)
    for s in scene_starts[1:]: put(sfx, whoosh() * 0.5, s - 0.3)
    for kind, tt in cues:
        gain = {"tick": 0.55, "boom": 0.8, "whoosh": 0.55, "crowd": 0.75, "riser": 0.5}[kind]
        put(sfx, {"tick": tick, "boom": boom, "whoosh": whoosh, "crowd": crowd, "riser": riser}[kind]() * gain, tt)
    v = np.zeros(n); v[: min(n, len(voice))] = voice[:n]
    mlev = TH.get("music_level", 0.11)
    mix = v * 1.0 + mus / max(1e-6, np.abs(mus).max()) * mlev + sfx / max(1e-6, np.abs(sfx).max()) * TH.get("sfx_level", 0.22)
    return mix / np.abs(mix).max() * 0.92

# ---------- voice ----------
def make_voice(ep, voice="am_michael", speed=None):
    speed = speed or getattr(ep, "SPEED", 1.17)
    import soundfile as sf
    from kokoro_onnx import Kokoro
    k = Kokoro(f"{HERE}/kokoro.onnx", f"{HERE}/voices.bin")
    parts = [np.zeros(int(SR * 0.2), np.float32)]; t = 0.2; timing = []
    for sid, spoken, _ in ep.SCENES:
        a, sr = k.create(spoken, voice=voice, speed=speed, lang="en-us"); a = a.astype(np.float32)
        dur = len(a) / sr
        timing.append({"id": sid, "start": round(t, 3), "end": round(t + dur, 3)})
        gp = getattr(ep, "GAP", {}).get(sid, 0.12)
        parts += [a, np.zeros(int(SR * gp), np.float32)]; t += dur + gp
    parts.append(np.zeros(int(SR * 1.2), np.float32))
    full = np.concatenate(parts); full = full / np.abs(full).max() * 0.9
    sf.write(f"{HERE}/{ep.NAME}_voice.wav", full, SR)
    json.dump(timing, open(f"{HERE}/{ep.NAME}_timing.json", "w"))
    print(f"voice {len(full)/SR:.1f}s")

def make_silent(ep):
    """No-narration video (music + sfx + on-screen captions only). Scene length comes from ep.DUR[sid]
    if given, else reading time of the caption: 1.2 s + 0.36 s per word (min 2.2 s)."""
    import soundfile as sf
    durs = getattr(ep, "DUR", {}); t = 0.2; timing = []
    for sid, _, cap in ep.SCENES:
        d = durs.get(sid, max(2.2, 1.2 + 0.36 * len(cap.split())))
        timing.append({"id": sid, "start": round(t, 3), "end": round(t + d, 3)})
        t += d + getattr(ep, "GAP", {}).get(sid, 0.12)
    sf.write(f"{HERE}/{ep.NAME}_voice.wav", np.zeros(int(SR * (t + 1.2)), np.float32), SR)
    json.dump(timing, open(f"{HERE}/{ep.NAME}_timing.json", "w"))
    print(f"silent {t + 1.2:.1f}s")

# ---------- video ----------
class Video:
    def __init__(self, ep):
        self.ep = ep
        self.timing = json.load(open(f"{HERE}/{ep.NAME}_timing.json"))
        self.total = self.timing[-1]["end"] + 1.2
        self.bg = make_bg(getattr(ep, "JERSEY", ""))
        self.photos = Photos(f"{HERE}/photos_{ep.NAME}")
        caps = {sid: cap for sid, _, cap in ep.SCENES}
        self.words = []; cid = 0
        meas = ImageDraw.Draw(Image.new("RGB", (10, 10))); fb = M(70, 900)
        MAXW = W - 160
        for s in self.timing:
            ws = caps[s["id"]].split(); tot = sum(len(w) + 2 for w in ws)
            dur = s["end"] - s["start"]; t0 = s["start"]
            cid += 1; cur_w = 0; n_in = 0
            for i, w in enumerate(ws):
                ww = tw(meas, w.upper(), fb) * 1.12
                if n_in and (n_in >= 3 or cur_w + 34 + ww > MAXW):
                    cid += 1; cur_w = 0; n_in = 0
                cur_w += (34 if n_in else 0) + ww; n_in += 1
                dd = dur * (len(w) + 2) / tot
                self.words.append((t0, t0 + dd, w, cid)); t0 += dd

    def scene_at(self, t):
        for i, s in enumerate(self.timing):
            last = i == len(self.timing) - 1
            if s["start"] - 0.05 <= t < (999 if last else self.timing[i + 1]["start"] - 0.05):
                return s["id"], t - s["start"], s["end"] - s["start"]
        return self.timing[0]["id"], t, 1

    def captions(self, d, t):
        if TH.get("style") == "light": return self.captions_light(d, t)
        cur = next((i for i, w in enumerate(self.words) if w[0] <= t < w[1] + 0.12), None)
        if cur is None: return
        chunk = [(i, w) for i, w in enumerate(self.words) if w[3] == self.words[cur][3]]
        base = 70
        while True:
            fb = M(base, 900)
            widths = [tw(d, w[2].upper(), fb) for _, w in chunk]
            total = sum(widths) + 34 * (len(chunk) - 1)
            if total * 1.12 <= W - 120 or base <= 40: break
            base -= 4
        x = (W - total) // 2; y = 1500
        for (i, w), wd in zip(chunk, widths):
            s = w[2].upper()
            if i == cur:
                k = back((t - w[0]) / 0.18); f = M(int(base * (0.9 + 0.16 * k)), 900)
                cw = tw(d, s, f)
                text(d, (x + wd // 2, y), s, f, TH["acc"], "ms", stroke=9)
            elif i < cur:
                text(d, (x, y), s, fb, TH["white"], "ls", stroke=9)
            else:
                text(d, (x, y), s, fb, TH["white"], "ls", stroke=9)
            x += wd + 34

    def captions_light(self, d, t):
        cur = next((i for i, w in enumerate(self.words) if w[0] <= t < w[1] + 0.12), None)
        if cur is None: return
        chunk = [(i, w) for i, w in enumerate(self.words) if w[3] == self.words[cur][3]]
        base = 54
        while True:
            f = M(base, 900); widths = [tw(d, w[2], f) for _, w in chunk]
            total = sum(widths) + 22 * (len(chunk) - 1)
            if total <= W - 160 or base <= 34: break
            base -= 3
        x = (W - total) // 2; y = 1560
        for (i, w), wd in zip(chunk, widths):
            if i == cur:
                d.rounded_rectangle((x - 10, y - base * 0.95, x + wd + 10, y + base * 0.3), 10, fill=TH["acc"])
                text(d, (x, y), w[2], f, TH["white"], "ls")
            else:
                text(d, (x, y), w[2], f, TH["ink"], "ls")
            x += wd + 22

    def frame(self, t):
        img = self.bg.copy(); d = ImageDraw.Draw(img)
        sid, lt, dur = self.scene_at(t)
        a = ease(lt / 0.3); dy = int((1 - a) * 80)
        self.ep.draw(self, img, d, sid, lt, dur, a, dy)
        d = ImageDraw.Draw(img)
        logo(d, 70, 96, 38)
        if getattr(self.ep, "DATE", ""):
            text(d, (W - 70, 120), self.ep.DATE, M(34, 800), TH["grey"], "rm")
        text(d, (W - 70, H - 175), "@sportssauce", M(40 if TH.get("style") != "light" else 32, 900), TH.get("handle", TH["acc"]), "rm")
        light = TH.get("style") == "light"
        text(d, (W // 2, H - (95 if not light else 62)), self.ep.SOURCE, M(28 if not light else 20, 600), TH.get("src", (120, 130, 160)), "mm")
        if hasattr(self.ep, "credit_line"):
            cl = self.ep.credit_line(sid)
            if cl: text(d, (W // 2, H - 100), cl, M(19, 600), TH.get("src", (120, 130, 160)), "mm")
        d.rectangle((0, 0, int(W * t / self.total), 12), fill=TH.get("bar", TH["acc"]))
        if sid not in getattr(self.ep, "NOCAP", ()):
            self.captions(d, t)
        if lt < 0.14 and sid != self.timing[0]["id"]:
            fl = Image.new("RGB", (W, H), (255, 255, 255))
            img = Image.blend(img, fl, (0.25 if TH.get("style") == "light" else 0.55) * (1 - lt / 0.14))
        return img

    def render(self, out):
        import soundfile as sf
        voice, _ = sf.read(f"{HERE}/{self.ep.NAME}_voice.wav")
        starts = [s["start"] for s in self.timing]
        S = {s["id"]: s["start"] for s in self.timing}
        cues = [(k, S[sid] + off) for sid, k, off in getattr(self.ep, "CUES", [])]
        mix = build_audio(voice, self.total, starts, cues)
        sf.write(f"{HERE}/{self.ep.NAME}_mix.wav", mix, SR)
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
            "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", f"{HERE}/{self.ep.NAME}_mix.wav",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p",
            "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k",
            "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
        for i in range(int(self.total * FPS)):
            p.stdin.write(self.frame(i / FPS).tobytes())
        p.stdin.close(); p.wait()

if __name__ == "__main__":
    sys.path.insert(0, HERE)
    ep = importlib.import_module(sys.argv[1]); cmd = sys.argv[2]
    import ss2 as _m
    Video, make_voice = _m.Video, _m.make_voice
    if cmd == "voice": make_voice(ep)
    elif cmd == "silent": _m.make_silent(ep)
    elif cmd == "stills":
        v = Video(ep); ims = [v.frame(float(t)).resize((360, 640)) for t in sys.argv[3:]]
        c = Image.new("RGB", (360 * min(4, len(ims)), 640 * ((len(ims) + 3) // 4)))
        for i, im in enumerate(ims): c.paste(im, ((i % 4) * 360, (i // 4) * 640))
        c.save(f"{HERE}/{ep.NAME}_stills.png")
    elif cmd == "render": Video(ep).render(sys.argv[3])


def make_cover(ep, out):
    """Cover image 1080x1920. Key content kept inside the centre 1080x1350 (Instagram grid crop)."""
    C = ep.COVER; T = TH
    img = make_bg(getattr(ep, "JERSEY", ""))
    P = Photos(f"{HERE}/photos_{ep.NAME}")
    slot = C.get("photo")
    if slot in P.p:
        ph = P.ken(slot, (W, 1300), 0.4, focus=C.get("focus", (0.5, 0.3)), zoom=(1.0, 1.1))
        g = Image.linear_gradient("L").resize((W, 1300)).point(lambda q: 255 if q < 130 else max(0, int(255 - (q - 130) * 3.0)))
        img.paste(ph, (0, 0), g)
    d = ImageDraw.Draw(img)
    logo(d, 70, 300, 38)
    if slot in P.p: P.credit(d, slot, W - 20, 860)
    elif C.get("big"):
        text(d, (W // 2, 640), C["big"], A(300), T["acc"], "mm")
    y = 900
    for line in C["lines"]:
        x = 70
        for s, c in line:
            text(d, (x, y), s, A(C.get("size", 150)), T[c] if isinstance(c, str) else c, stroke=0); x += tw(d, s, A(C.get("size", 150)))
        y += int(C.get("size", 150) * 1.05)
    if C.get("pill"):
        s, col = C["pill"]
        pill(d, 70, y + 45, s, 46, fg=T["white"] if col != "acc" else T["ink"], bgc=T[col])
    img.save(out)
    return img
