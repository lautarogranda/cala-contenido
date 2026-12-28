"""Musica original, suave, generada por codigo (sin derechos de terceros)."""
import os, wave
import numpy as np
SR = 48000
CH = [(45, [57, 60, 64, 67]), (41, [57, 60, 65, 69]), (48, [55, 60, 64, 67]), (43, [55, 59, 62, 67])]
hz = lambda m: 440 * 2 ** ((m - 69) / 12)

def note(m, d, g):
    t = np.arange(int(d * SR)) / SR
    f = hz(m)
    y = sum(a * np.sin(2 * np.pi * f * k * t) * np.exp(-t * (1.3 + k * 1.1)) for k, a in ((1, 1), (2, .35), (3, .12), (4, .05)))
    return g * y * np.minimum(1, t / .008) * np.minimum(1, (d - t) / .05)

def track(dur, workdir):
    n = int(dur * SR); out = np.zeros((n + SR * 6, 2)); bar = 60 / 76 * 4; b = 0
    while b * bar < dur:
        bass, ch = CH[b % 4]; t0 = b * bar
        ev = [(0, bass, 3.2, .5, .5)] + [(i * bar / 8, ch[p] + 12, 2.4, .20, .35 + .1 * (i % 4)) for i, p in enumerate([0, 2, 1, 3, 2, 1, 3, 2])]
        for dt, m, d, g, pan in ev:
            y = note(m, d, g); i = int((t0 + dt) * SR); y = y[:max(0, len(out) - i)]
            out[i:i + len(y), 0] += y * (1 - pan); out[i:i + len(y), 1] += y * pan
        t = np.arange(int((bar + 1) * SR)) / SR; env = np.minimum(1, t / 1.2) * np.minimum(1, (bar + 1 - t) / 1)
        pad = sum(np.sin(2 * np.pi * hz(m) * t + .6 * np.sin(2 * np.pi * .2 * t)) for m in ch) * .045 * env
        i = int(t0 * SR); pad = pad[:max(0, len(out) - i)]; out[i:i + len(pad)] += pad[:, None]
        b += 1
    for d, g in ((.11, .25), (.23, .16), (.37, .1)):
        k = int(d * SR); out[k:] += g * out[:-k, ::-1]
    out = out[:n]; f = int(1.5 * SR); out[-f:] *= np.linspace(1, 0, f)[:, None]
    out *= .35 / np.abs(out).max()
    p = os.path.join(workdir, "music.wav")
    with wave.open(p, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype("<i2").tobytes())
    return p
