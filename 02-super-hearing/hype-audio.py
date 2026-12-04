"""Synthesised 45-second soundtrack for dispatch-4-2-hype.mp4.

120 BPM electronic groove that follows the video's scene changes:
intro (0-4.5s), groove (4.5-22s), breakdown under "Why?" (22-30s),
full groove under the plan (30-39s), resolve and outro (39-45s).
Impact hits land on each scene change. Writes a stereo 44.1 kHz WAV.

Usage: python3 hype-audio.py out.wav
"""
import sys
import wave
import numpy as np

SR = 44100
DUR = 45.0
BEAT = 0.5  # 120 BPM
N = int(SR * DUR)
t = np.arange(N) / SR
L = np.zeros(N)
R = np.zeros(N)
rng = np.random.default_rng(7)


def add(sig, start, gain=1.0, pan=0.0):
    """Mix a mono signal in at `start` seconds, panned -1 (left) to 1 (right)."""
    i = int(start * SR)
    if i >= N:
        return
    sig = sig[: N - i] * gain
    # Fade the last 6 ms so no sound stops abruptly (avoids clicks)
    k = min(len(sig), int(0.006 * SR))
    if k > 1:
        sig = sig.copy()
        sig[-k:] *= np.linspace(1, 0, k)
    L[i:i + len(sig)] += sig * np.sqrt((1 - pan) / 2) * 1.414
    R[i:i + len(sig)] += sig * np.sqrt((1 + pan) / 2) * 1.414


def kick(level=1.0):
    d = np.arange(int(0.35 * SR)) / SR
    freq = 48 + 110 * np.exp(-d * 28)
    phase = 2 * np.pi * np.cumsum(freq) / SR
    return np.sin(phase) * np.exp(-d * 9) * level


def hat(open_=False):
    d = np.arange(int((0.18 if open_ else 0.05) * SR)) / SR
    n = rng.standard_normal(len(d))
    n = n - np.concatenate(([0], n[:-1]))  # crude high-pass
    return n * np.exp(-d * (18 if open_ else 70)) * 0.12


def clap():
    d = np.arange(int(0.25 * SR)) / SR
    n = rng.standard_normal(len(d))
    env = np.exp(-d * 22) + 0.6 * np.exp(-np.maximum(d - 0.012, 0) * 30) * (d > 0.012)
    return n * env * 0.22


def bass(freq, length):
    d = np.arange(int(length * SR)) / SR
    s = np.sin(2 * np.pi * freq * d) + 0.35 * np.sin(2 * np.pi * 2 * freq * d)
    env = np.minimum(1, d / 0.01) * np.exp(-d * 2.2)
    return np.tanh(1.6 * s) * env * 0.42


def pad(freqs, length, level=0.06):
    d = np.arange(int(length * SR)) / SR
    s = np.zeros(len(d))
    for f in freqs:
        for det in (-0.6, 0.6):
            s += np.sin(2 * np.pi * (f + det) * d)
    env = np.minimum(1, d / 0.4) * np.minimum(1, (length - d) / 0.4)
    return s / (2 * len(freqs)) * env * level * 4


def impact():
    d = np.arange(int(1.6 * SR)) / SR
    boom = np.sin(2 * np.pi * (38 + 60 * np.exp(-d * 6)) * d) * np.exp(-d * 2.8)
    noise = rng.standard_normal(len(d)) * np.exp(-d * 9) * 0.25
    return (boom * 0.9 + noise) * 0.9


def riser(length):
    d = np.arange(int(length * SR)) / SR
    n = rng.standard_normal(len(d))
    sweep = np.sin(2 * np.pi * (200 * d + 900 * d ** 2 / length))
    env = (d / length) ** 2
    return (n * 0.18 + sweep * 0.12) * env


# Chords: Am - F - C - G, two seconds each (4 beats)
A, F, C, G = 55.0, 43.65, 65.41, 49.0
prog = [
    (A, [220.0, 261.63, 329.63]),
    (F, [174.61, 220.0, 261.63]),
    (C, [261.63, 329.63, 392.0]),
    (G, [196.0, 246.94, 293.66]),
]

# Pads run the whole piece, quieter in the intro, swelling under the plan
for k in range(int(39 / 2)):
    root, triad = prog[k % 4]
    lvl = 0.045 if k * 2 < 4.5 else (0.075 if 22 <= k * 2 < 30 else 0.06)
    add(pad(triad, 2.05, lvl), k * 2)
# Outro resolves on C major and rings out
add(pad([261.63, 329.63, 392.0, 523.25], 6.0, 0.09), 39.0)

# Drums and bass by section
for b in range(int(DUR / BEAT)):
    st = b * BEAT
    beat_in_bar = b % 4
    chord_root = prog[(b // 4) % 4][0]
    if 1.0 <= st < 4.5:  # intro: soft four-on-the-floor
        add(kick(0.5), st)
    elif 4.5 <= st < 22 or 30 <= st < 38.5:  # full groove
        add(kick(1.0), st)
        add(hat(), st + BEAT / 2, pan=0.35)
        if beat_in_bar in (1, 3):
            add(clap(), st, pan=-0.1)
        add(bass(chord_root, BEAT * 0.9), st + BEAT / 2)
        if 30 <= st:
            add(hat(), st + BEAT * 0.25, 0.6, pan=-0.35)
            add(hat(), st + BEAT * 0.75, 0.6, pan=0.5)
    elif 22 <= st < 30:  # breakdown under "Why?": half-time pulse
        if beat_in_bar == 0:
            add(kick(0.8), st)
            add(bass(chord_root, BEAT * 3), st)
        if beat_in_bar == 2:
            add(hat(open_=True), st, pan=0.2)
    elif 39 <= st < 43.5:  # outro: big kicks, opening hats
        add(kick(1.0), st)
        add(hat(open_=True), st + BEAT / 2, 0.8, pan=0.3)
        if beat_in_bar in (1, 3):
            add(clap(), st)

# Risers into the two big moments, impacts on every scene change
add(riser(2.0), 28.0, 0.9)
add(riser(1.5), 37.5, 1.0)
for at, g in [(4.5, 0.7), (10.0, 0.55), (17.0, 0.55), (22.0, 0.8), (30.0, 0.9), (39.0, 1.0), (44.0, 0.6)]:
    add(impact(), at, g)

# Master: gentle glue, fade the tail, normalise to -4 dBFS (headroom for AAC)
mix = np.stack([L, R])
mix = np.tanh(mix * 1.3)
fade = np.ones(N)
fade[t > 44.2] = np.clip((DUR - t[t > 44.2]) / 0.8, 0, 1)
mix *= fade
mix *= 10 ** (-4 / 20) / np.max(np.abs(mix))

out = sys.argv[1] if len(sys.argv) > 1 else "hype-audio.wav"
pcm = (mix.T * 32767).astype("<i2")
with wave.open(out, "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(pcm.tobytes())
print("wrote", out)
