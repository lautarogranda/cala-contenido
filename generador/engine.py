import os, subprocess
import music
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
X = 96                     # left margin
XR = W - 96                # right margin
FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")

_fc = {}
def F(name, size):
    k = (name, size)
    if k not in _fc:
        _fc[k] = ImageFont.truetype(f"{FD}/{name}.ttf", size)
    return _fc[k]

SERIF, SERIF_B = "Fraunces-400", "Fraunces-600"
SANS_R, SANS, SANS_B = "Jakarta-400", "Jakarta-500", "Jakarta-700"

# Paleta oficial (design system de Cala, tokens.json)
TINTA = (56, 63, 69)           # tinta: texto sobre papel
TINTAP = (43, 49, 55)          # tinta-profunda: fondos oscuros
ARCILLA = (181, 139, 115)
ARCILLA_CL = (220, 201, 186)
PAPEL = (244, 241, 234)
HUESO = (251, 250, 246)
MUTED = (94, 98, 100)          # tinta suavizada: texto secundario sobre papel
PMUTED = (201, 199, 194)       # papel suavizado: texto secundario sobre tinta-profunda
TRACK = (231, 225, 213)        # bruma
TINTA2 = (84, 91, 97)
TINTA3 = (116, 122, 126)
TINTA4 = (150, 154, 156)

WARN = []

def lerp(a, b, t):
    return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3))

def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))

def ease(x):
    x = clamp(x)
    return 1 - (1 - x) ** 3

def ease_io(x):
    x = clamp(x)
    return 4 * x ** 3 if x < .5 else 1 - (-2 * x + 2) ** 3 / 2

FADE, RISE = 0.45, 34


class Ctx:
    def __init__(self, img, t, bg, out):
        self.img, self.t, self.bg, self.out = img, t, bg, out
        self.d = ImageDraw.Draw(img)


def seg_w(text, font, track):
    if not track:
        return font.getlength(text)
    return sum(font.getlength(ch) for ch in text) + track * (len(text) - 1)


class Text:
    """segs: list of (text, font, color). y is the baseline."""
    def __init__(self, x, y, segs, t0=0.0, anchor="l", rise=RISE, track=0, persist=False):
        self.x, self.y, self.segs, self.t0 = x, y, segs, t0
        self.anchor, self.rise, self.track, self.persist = anchor, rise, track, persist

    def width(self):
        return sum(seg_w(t, f, self.track) for t, f, _ in self.segs)

    def draw(self, c):
        if self.persist:
            a, p = 1.0, 1.0
        else:
            p = ease((c.t - self.t0) / FADE)
            a = p * c.out
        if a <= 0.001:
            return
        dy = (1 - p) * self.rise
        w = self.width()
        x = {"l": self.x, "m": self.x - w / 2, "r": self.x - w}[self.anchor]
        if x + w > XR + 2 or x < X - 2:
            WARN.append(f"overflow: {''.join(s[0] for s in self.segs)!r} x={x:.0f}..{x+w:.0f}")
        for text, font, col in self.segs:
            # Manual: arcilla solo en eyebrows (track), cifras y el punto; nunca en palabras de un titulo
            if col == ARCILLA and not self.track and any(ch.isalpha() for ch in text):
                col = PAPEL if c.bg == TINTAP else TINTA
            fill = lerp(c.bg, col, a)
            if self.track:
                for ch in text:
                    c.d.text((x, self.y + dy), ch, font=font, fill=fill, anchor="ls")
                    x += font.getlength(ch) + self.track
            else:
                c.d.text((x, self.y + dy), text, font=font, fill=fill, anchor="ls")
                x += font.getlength(text)


def T(x, y, text, font, color, t0=0.0, **kw):
    return Text(x, y, [(text, font, color)], t0, **kw)


def words(x, y, items, font, t0, step=0.2):
    """items: list of (word, color). Reveals word by word."""
    out, cx, sp = [], x, font.getlength(" ")
    for i, (w, col) in enumerate(items):
        out.append(Text(cx, y, [(w, font, col)], t0 + i * step, rise=26))
        cx += font.getlength(w) + sp
    return out


# ---------- anti-aliased sprites ----------
_sp = {}
def sprite(key, size, painter, ss=4):
    if key not in _sp:
        big = Image.new("L", (size[0] * ss, size[1] * ss), 0)
        painter(ImageDraw.Draw(big), ss)
        _sp[key] = big.resize(size, Image.LANCZOS)
    return _sp[key]


def paste_color(img, color, mask, pos, a):
    if a <= 0.001:
        return
    m = mask if a >= 0.999 else mask.point(lambda v: int(v * a))
    img.paste(Image.new("RGB", mask.size, color), pos, m)


class Marker:
    """kind: dot | check | num"""
    def __init__(self, x, y, kind, t0, label="", color=ARCILLA, fg=PAPEL):
        self.x, self.y, self.kind, self.t0, self.label = x, y, kind, t0, label
        self.color, self.fg = color, fg

    def draw(self, c):
        p = ease((c.t - self.t0) / FADE)
        a = p * c.out
        if a <= 0.001:
            return
        if self.kind == "sq":
            s = 30
            m = sprite("sq30", (s, s), lambda d, k: d.rounded_rectangle([0, 0, s * k - 1, s * k - 1], 8 * k, fill=255))
            paste_color(c.img, self.color, m, (int(self.x), int(self.y - 17 - s / 2 + (1 - p) * 20)), a)
            return
        if self.kind == "dot":
            s = 18
            m = sprite("dot", (s, s), lambda d, k: d.ellipse([0, 0, s * k - 1, s * k - 1], fill=255))
            paste_color(c.img, self.color, m, (int(self.x), int(self.y - 20 - s / 2)), a)
        elif self.kind == "check":
            s = 52
            disc = sprite("disc52", (s, s), lambda d, k: d.ellipse([0, 0, s * k - 1, s * k - 1], fill=255))
            def ck(d, k):
                d.line([(14 * k, 27 * k), (23 * k, 36 * k), (39 * k, 18 * k)], fill=255, width=5 * k, joint="curve")
            tick = sprite("tick52", (s, s), ck)
            pos = (int(self.x), int(self.y - 18 - s / 2 + (1 - p) * 20))
            paste_color(c.img, self.color, disc, pos, a)
            paste_color(c.img, self.fg, tick, pos, a)


class Strike:
    def __init__(self, x1, x2, y, t0, dur=0.5, th=9, color=ARCILLA):
        self.x1, self.x2, self.y, self.t0, self.dur, self.th, self.color = x1, x2, y, t0, dur, th, color

    def draw(self, c):
        p = ease_io((c.t - self.t0) / self.dur)
        if p <= 0:
            return
        xe = self.x1 + (self.x2 - self.x1) * p
        c.d.rectangle([self.x1, self.y - self.th / 2, xe, self.y + self.th / 2], fill=lerp(c.bg, self.color, c.out))


class Bar:
    """segments: list of (frac, color, t_start, t_end) filled left to right."""
    def __init__(self, x, y, w, h, segments, t0=0.0, r=26):
        self.x, self.y, self.w, self.h, self.segs, self.t0, self.r = x, y, w, h, segments, t0, r

    def draw(self, c):
        a = ease((c.t - self.t0) / FADE) * c.out
        if a <= 0.001:
            return
        patch = Image.new("RGB", (self.w, self.h), TRACK)
        pd = ImageDraw.Draw(patch)
        cx = 0.0
        for frac, col, ts, te in self.segs:
            p = ease_io((c.t - ts) / max(te - ts, 1e-3))
            seg = self.w * frac * p
            if seg > 0:
                pd.rectangle([cx, 0, cx + seg, self.h], fill=col)
            cx += self.w * frac * (1 if p >= 1 else p)
            if p < 1:
                break
        w, h, r = self.w, self.h, self.r
        mask = sprite(("rr", w, h, r), (w, h), lambda d, k: d.rounded_rectangle([0, 0, w * k - 1, h * k - 1], r * k, fill=255), ss=3)
        m = mask if a >= .999 else mask.point(lambda v: int(v * a))
        c.img.paste(patch, (self.x, self.y), m)


class Ring:
    def __init__(self, cx, cy, r, width, value, t0, dur=1.8, num_size=200, num_dy=62, lab_dy=122, start=0, label="ejemplo"):
        self.cx, self.cy, self.r, self.wd, self.value, self.t0, self.dur = cx, cy, r, width, value, t0, dur
        self.num_size, self.num_dy, self.lab_dy, self.start, self.label = num_size, num_dy, lab_dy, start, label

    def draw(self, c):
        a = ease((c.t - self.t0 + 0.3) / FADE) * c.out
        if a <= .001:
            return
        p = ease_io((c.t - self.t0) / self.dur)
        k, R, wd = 2, self.r, self.wd
        S = (R + wd) * 2 + 8
        big = Image.new("L", (S * k, S * k), 0)
        track = Image.new("L", (S * k, S * k), 0)
        bb = [4 * k, 4 * k, (S - 4) * k, (S - 4) * k]
        ImageDraw.Draw(track).ellipse(bb, outline=255, width=wd * k)
        if p > 0 or self.start > 0:
            ImageDraw.Draw(big).arc(bb, -90, -90 + 360 * (self.start + (self.value - self.start) * p) / 100, fill=255, width=wd * k)
        track = track.resize((S, S), Image.LANCZOS)
        big = big.resize((S, S), Image.LANCZOS)
        pos = (int(self.cx - S / 2), int(self.cy - S / 2))
        paste_color(c.img, TRACK, track, pos, a)
        paste_color(c.img, ARCILLA, big, pos, a)
        n = int(round(self.start + (self.value - self.start) * p))
        f = F(SERIF, self.num_size)
        c.d.text((self.cx, self.cy + self.num_dy), str(n), font=f, fill=lerp(c.bg, TINTA, a), anchor="ms")
        c.d.text((self.cx, self.cy + self.lab_dy), self.label, font=F(SANS, 34), fill=lerp(c.bg, MUTED, a), anchor="ms")


class Pill:
    def __init__(self, cx, cy, segs, t0, pad_x=56, h=124, bg=TINTA):
        self.cx, self.cy, self.segs, self.t0, self.px, self.h, self.bgc = cx, cy, segs, t0, pad_x, h, bg

    def draw(self, c):
        p = ease((c.t - self.t0) / FADE)
        a = p * c.out
        if a <= .001:
            return
        tw = sum(f.getlength(t) for t, f, _ in self.segs)
        w, h = int(tw + 2 * self.px), self.h
        mask = sprite(("pill", w, h), (w, h), lambda d, k: d.rounded_rectangle([0, 0, w * k - 1, h * k - 1], h * k // 2, fill=255), ss=3)
        dy = (1 - p) * 24
        x0, y0 = int(self.cx - w / 2), int(self.cy - h / 2 + dy)
        paste_color(c.img, self.bgc, mask, (x0, y0), a)
        under = lerp(c.bg, self.bgc, a)
        x = x0 + self.px
        for t, f, col in self.segs:
            c.d.text((x, y0 + h / 2), t, font=f, fill=lerp(under, col, a), anchor="lm")
            x += f.getlength(t)


def header(bg, eyebrow=None):
    fg = TINTA if bg == PAPEL else PAPEL
    els = [Text(X, 206, [("cala", F(SERIF_B, 50), fg), (".", F(SERIF_B, 50), ARCILLA)], persist=True)]
    if eyebrow:
        els.append(Text(XR, 200, [(eyebrow, F(SANS_B, 24), ARCILLA)], anchor="r", track=3, persist=True))
    return els


def wordmark(cx, y, size, t0, fg=TINTA):
    return Text(cx, y, [("cala", F(SERIF_B, size), fg), (".", F(SERIF_B, size), ARCILLA)], t0, anchor="m")


class Scene:
    def __init__(self, dur, bg, els, eyebrow=None, head=True, fade_out=True):
        bg = TINTAP if bg == TINTA else bg   # los fondos oscuros van en tinta-profunda
        self.dur, self.bg, self.fade_out = dur, bg, fade_out
        self.els = (header(bg, eyebrow) if head else []) + els

    def frame(self, t):
        img = Image.new("RGB", (W, H), self.bg)
        out = 1.0
        if self.fade_out:
            out = 1 - ease((t - (self.dur - 0.32)) / 0.32)
        c = Ctx(img, t, self.bg, out)
        for e in self.els:
            e.draw(c)
        return img


def render(scenes, outpath, workdir):
    os.makedirs(workdir, exist_ok=True)
    parts = []
    for i, sc in enumerate(scenes):
        final = os.path.join(workdir, f"s{i:02d}.mp4")
        tmp = os.path.join(workdir, f"s{i:02d}.part.mp4")
        n = int(round(sc.dur * FPS))
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                              "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast",
                              "-crf", "18", "-pix_fmt", "yuv420p", "-r", str(FPS), tmp], stdin=subprocess.PIPE)
        for k in range(n):
            p.stdin.write(sc.frame(k / FPS).tobytes())
        p.stdin.close()
        if p.wait() != 0:
            raise SystemExit(f"ffmpeg failed on scene {i}")
        os.replace(tmp, final)
        parts.append(final)
    lst = os.path.join(workdir, "list.txt")
    with open(lst, "w") as f:
        f.writelines(f"file '{os.path.abspath(pp)}'\n" for pp in parts)
    silent = os.path.join(workdir, "joined.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", silent], check=True)
    tmp = outpath[:-4] + ".part.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", silent, "-i", music.track(sum(x.dur for x in scenes), workdir),
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-shortest", "-movflags", "+faststart", tmp], check=True)
    os.replace(tmp, outpath)


def preview(scenes, times, prefix):
    """times: list of absolute seconds."""
    starts, acc = [], 0
    for s in scenes:
        starts.append(acc); acc += s.dur
    outs = []
    for t in times:
        i = max(j for j, st in enumerate(starts) if st <= t)
        img = scenes[i].frame(t - starts[i])
        fn = f"{prefix}_{t:05.2f}.png"
        img.save(fn); outs.append(fn)
    return outs, acc
