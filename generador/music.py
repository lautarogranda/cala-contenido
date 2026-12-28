"""Musica original, suave, generada por codigo (sin derechos de terceros)."""
import os, subprocess, wave
import numpy as np
SR = 48000
CH = [(45, [57, 60, 64, 67]), (41, [57, 60, 65, 69]), (48, [55, 60, 64, 67]), (43, [55, 59, 62, 67])]
hz = lambda m: 440 * 2 ** ((m - 69) / 12)

def note(m, d, g):
    t = np.arange(int(d * SR)) / SR
    f = hz(m)
    y = sum(a * np.sin(2 * np.pi * f * k * t) * np.exp(-t * (1.3 + k * 1.1)) for k, a in ((1, 1), (2, .35), (3, .12), (4, .05)))
    return g * y * np.minimum(1, t / .008) * np.minimum(1, (d - t) / .05)

RNG = np.random.default_rng(7)
def noise(d, decay, g):
    t = np.arange(int(d * SR)) / SR; n = RNG.standard_normal(len(t)); n = np.diff(n, prepend=0)
    return g * n * np.exp(-t * decay) * np.minimum(1, t / .002)
_t = np.arange(int(.28 * SR)) / SR
KICK = .55 * np.sin(2 * np.pi * (52 * _t + 5 * (1 - np.exp(-_t * 30)))) * np.exp(-_t * 13)
SNAP = noise(.14, 38, .11)
def shaker(weak): return noise(.07, 60, .028 if weak else .045)

def track(dur, workdir):
    n = int(dur * SR); out = np.zeros((n + SR * 6, 2)); bar = 60 / 88 * 4; b = 0
    while b * bar < dur:
        bass, ch = CH[b % 4]; t0 = b * bar
        ev = [(0, bass, 2.6, .34, .5), (bar / 2, bass + 12, 1.4, .24, .5)] + [(i * bar / 8, ch[p] + 12, 2.0, .34, .35 + .1 * (i % 4)) for i, p in enumerate([0, 2, 1, 3, 2, 1, 3, 2])]
        for dt, m, d, g, pan in ev:
            y = note(m, d, g); i = int((t0 + dt) * SR); y = y[:max(0, len(out) - i)]
            out[i:i + len(y), 0] += y * (1 - pan); out[i:i + len(y), 1] += y * pan
        t = np.arange(int((bar + 1) * SR)) / SR; env = np.minimum(1, t / 1.2) * np.minimum(1, (bar + 1 - t) / 1)
        pad = sum(np.sin(2 * np.pi * hz(m) * t + .6 * np.sin(2 * np.pi * .2 * t)) for m in ch) * .045 * env
        i = int(t0 * SR); pad = pad[:max(0, len(out) - i)]; out[i:i + len(pad)] += pad[:, None]
        # Ritmo suave: bombo en 1 y 3, chasquido en 2 y 4, shaker en corcheas (entra en el segundo compas)
        for k in range(8):
            hits = [shaker(k % 2)] if b else []
            if k in (0, 4): hits.append(KICK)
            if b and k in (2, 6): hits.append(SNAP)
            for h in hits:
                i = int((t0 + k * bar / 8) * SR); y = h[:max(0, len(out) - i)]; out[i:i + len(y)] += y[:, None]
        b += 1
    for d, g in ((.11, .25), (.23, .16), (.37, .1)):
        k = int(d * SR); out[k:] += g * out[:-k, ::-1]
    out = out[:n]; f = int(1.5 * SR); out[-f:] *= np.linspace(1, 0, f)[:, None]
    out *= .35 / np.abs(out).max()
    p = os.path.join(workdir, "music.wav")
    with wave.open(p, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype("<i2").tobytes())
    # Volumen de redes: -14 LUFS, pico -1.5 dB
    q = os.path.join(workdir, "music_14.wav")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", p, "-af", "highpass=f=45,equalizer=f=2200:t=q:w=1:g=3,acompressor=threshold=-20dB:ratio=3:attack=15:release=180:makeup=2,loudnorm=I=-14:TP=-1.5:LRA=7", "-ar", "48000", q], check=True)
    return q
