"""Original background score for the combined film, synthesized with numpy (no samples, no third-party music).
D major, 96 BPM, I-vi-IV-V (Dmaj7, Bm7, Gmaj7, A). Arranged to timeline.json:
  Part 1 (what we've done): warm groove · Part 2 (the bottleneck): sparse, tense pulse
  Part 3 (what we're doing): full groove · Part 4 (payoff): full groove + bell arpeggio · close: final swell.
Accents ('hits' in timeline.json) add impacts and ticks on key moments. Writes music.wav (stereo, 44.1 kHz).
Usage: python3 music.py"""
import json, pathlib, wave
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
TL = json.loads((HERE / 'timeline.json').read_text())
SR, BPM = 44100, 96
B = 60 / BPM
TOTAL = TL['total']
P1, P2, P3, P4, END = TL['parts']
N = int((TOTAL + 1) * SR)
L, R = np.zeros(N, np.float32), np.zeros(N, np.float32)
rng = np.random.default_rng(7)

def hz(n):
    names = {'C': 0, 'C#': 1, 'D': 2, 'D#': 3, 'E': 4, 'F': 5, 'F#': 6, 'G': 7, 'G#': 8, 'A': 9, 'A#': 10, 'B': 11}
    return 440 * 2 ** ((names[n[:-1]] + 12 * (int(n[-1]) + 1) - 69) / 12)
def tt(d): return np.arange(int(d * SR)) / SR
def env(d, a, r, curve=1.0):
    t = tt(d); e = np.minimum(1, t / max(a, 1e-3)); rel = np.clip((d - t) / max(r, 1e-3), 0, 1)
    return (e * rel) ** curve
def put(sig, t0, gl=1.0, gr=None):
    i = int(t0 * SR)
    if i >= N or i + len(sig) <= 0: return
    if i < 0: sig = sig[-i:]; i = 0
    n = min(len(sig), N - i)
    L[i:i + n] += sig[:n] * gl; R[i:i + n] += sig[:n] * (gl if gr is None else gr)

PROG = [['D3', 'A3', 'C#4', 'F#4'], ['B2', 'F#3', 'A3', 'D4'], ['G2', 'D3', 'F#3', 'B3'], ['A2', 'E3', 'G3', 'C#4']]
ROOTS = ['D2', 'B1', 'G1', 'A1']
ARP = [['F#5', 'A5', 'D6', 'A5'], ['D5', 'F#5', 'B5', 'F#5'], ['B4', 'D5', 'G5', 'D5'], ['C#5', 'E5', 'A5', 'E5']]

# ── instruments (each rendered once per pitch set, then placed) ──
def saw(f, d, nh=10, det=0.0):
    t = tt(d); s = np.zeros_like(t)
    for h in range(1, nh + 1):
        if f * h > 9000: break
        s += np.sin(2 * np.pi * f * h * (1 + det) * t + h) / h ** 1.35
    return s
def pad_chord(ch, d):
    e = env(d, 1.2, 1.4)
    l = sum(saw(hz(n), d, det=-.003) + .6 * saw(hz(n), d, det=.004) for n in ch)
    r = sum(saw(hz(n), d, det=.003) + .6 * saw(hz(n), d, det=-.002) for n in ch)
    return l * e * .028, r * e * .028
def ep_chord(ch, d=1.6):
    t = tt(d); s = np.zeros_like(t)
    for n in ch:
        f = hz(n) * 2 if hz(n) < 140 else hz(n)
        s += (np.sin(2 * np.pi * f * t) + .25 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 9) + .12 * np.sin(2 * np.pi * 3 * f * t) * np.exp(-t * 14)) * np.exp(-t * 2.6)
    return s * np.minimum(1, t / .006) * .06
def bass_note(n, d):
    t = tt(d); f = hz(n)
    s = np.sin(2 * np.pi * f * t) + .35 * np.sin(2 * np.pi * 2 * f * t) + .12 * np.sin(2 * np.pi * 3 * f * t)
    return s * env(d, .01, .12) * np.exp(-t * 1.2) * .22
def bell(n, d=1.2):
    t = tt(d); f = hz(n)
    s = np.sin(2 * np.pi * f * t + 1.4 * np.sin(2 * np.pi * f * 3.5 * t) * np.exp(-t * 6))
    return s * np.exp(-t * 4.5) * np.minimum(1, t / .003) * .05
def kick(v=1.0):
    t = tt(.45); f = 48 + 80 * np.exp(-t * 28)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 7.5) * .55 * v
def snare(v=1.0):
    t = tt(.22); n = rng.standard_normal(len(t))
    n = np.convolve(n, [1, -1], 'same')  # brighten
    return (n * .5 + np.sin(2 * np.pi * 190 * t) * .6) * np.exp(-t * 20) * .16 * v
def hat(v=1.0):
    t = tt(.06); n = np.diff(rng.standard_normal(len(t) + 1))
    return n * np.exp(-t * 70) * .05 * v
def impact():
    t = tt(2.4); f = 32 + 70 * np.exp(-t * 9)
    boom = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2.2) * .7
    n = rng.standard_normal(len(t)); k = 60
    air = np.convolve(n, np.ones(k) / k, 'same') * np.exp(-t * 3.5) * .5
    return boom + air
def swell(d=1.1):
    t = tt(d); n = rng.standard_normal(len(t))
    lo = np.convolve(n, np.ones(25) / 25, 'same')
    return (n - lo) * (t / d) ** 3 * .07
def tick():
    t = tt(.35); return (np.sin(2 * np.pi * 1568 * t) * np.exp(-t * 18) + .5 * np.sin(2 * np.pi * 2349 * t) * np.exp(-t * 26)) * .05

PADS = [pad_chord(c, 4 * B + 1.6) for c in PROG]
EPS = [ep_chord(c) for c in PROG]
BASS = {(n, d): bass_note(n, d) for n in ROOTS for d in (B * 1.5, B * .9, B * .45)}
BELLS = {n: bell(n) for row in ARP for n in row}
K, SN, HT = kick(), snare(), hat()

# ── arrangement ──
def section(a, b, mode):
    bar0 = int(np.ceil(a / (4 * B)))
    bar = bar0
    while (bar + 1) * 4 * B <= b + 1e-6:
        t0 = bar * 4 * B; i = bar % 4
        if mode == 'tense': i = [1, 2, 1, 3][bar % 4]
        pl, pr = PADS[i]; g = {'warm': .8, 'tense': 1.0, 'full': .75, 'lift': .85}[mode]
        put(pl, t0 - .4, g, 0); put(pr, t0 - .4, 0, g)
        if mode in ('warm', 'full', 'lift'):
            ev = .7 if mode == 'warm' else .85
            put(EPS[i], t0, ev); put(EPS[i], t0 + 2 * B, ev * .8)
            put(BASS[(ROOTS[i], B * 1.5)], t0); put(BASS[(ROOTS[i], B * .9)], t0 + 2.5 * B, .8)
        if mode == 'tense':
            for e8 in range(8): put(BASS[(ROOTS[i], B * .45)], t0 + e8 * B / 2, .55 + .15 * (e8 % 2 == 0))
            put(HT, t0 + B, .5); put(HT, t0 + 3 * B, .5)
        if mode == 'warm':
            for s in range(8): put(HT, t0 + s * B / 2, .55 if s % 2 else .3, .7 if s % 2 else .35)
            put(SN, t0 + 2 * B, .45)
        if mode in ('full', 'lift'):
            for kb in (0, 2, 2.5 if bar % 2 else 0): put(K, t0 + kb * B, .9 if kb in (0, 2) else .6)
            put(SN, t0 + B); put(SN, t0 + 3 * B)
            for s in range(8): put(HT, t0 + s * B / 2, .8 if s % 2 else .45, .55 if s % 2 else .8)
        if mode == 'lift':
            for s, n in enumerate(ARP[i] * 2): put(BELLS[n], t0 + s * B / 2, .8, .55)
        if mode == 'full' and ((bar - bar0) // 8) % 2 == 1:
            for s, n in enumerate(ARP[i]): put(BELLS[n], t0 + s * B, .45, .3)
        if mode in ('full', 'lift') and (bar - bar0) % 8 == 7:
            for s in range(4): put(SN, t0 + 3 * B + s * B / 4, .35 + .15 * s)
        bar += 1
    return bar * 4 * B

intro_end = P1 + 4 * B * 2
pl, pr = PADS[0]; put(pl * .7, 0, 1, 0); put(pr * .7, 0, 0, 1); put(PADS[1][0] * .7, 4 * B, 1, 0); put(PADS[1][1] * .7, 4 * B, 0, 1)
section(intro_end, P2, 'warm')
section(P2, P3, 'tense')
section(P3, P4, 'full')
section(P4, END, 'lift')
# close: big final chord
pl, pr = pad_chord(PROG[0] + ['A4', 'D5'], 6.0)
put(pl * 1.6, END - .3, 1, 0); put(pr * 1.6, END - .3, 0, 1)
put(EPS[0], END, 1.3); put(bass_note('D2', 3.0), END, 1.2); put(K, END, 1.1)
for s, n in enumerate(['D5', 'F#5', 'A5', 'D6']): put(BELLS[n], END + .3 + s * .18, 1.0)

# accents
IMP, SW, TK = impact(), swell(), tick()
for t, kind in TL['hits']:
    if kind in ('impact', 'end'):
        put(SW, t - len(SW) / SR, .9); put(IMP, t, .9 if kind == 'impact' else 1.1)
    else:
        put(TK, t, .8, .6)

# ── reverb (block FFT convolution with a decaying noise impulse) ──
def reverb(x, secs=2.6, mix=.22):
    n = int(secs * SR); t = np.arange(n) / SR
    ir = rng.standard_normal(n) * np.exp(-t * 3.2); ir = np.convolve(ir, np.ones(6) / 6, 'same'); ir /= np.sqrt((ir ** 2).sum())
    blk = 1 << 16; F = 1 << int(np.ceil(np.log2(blk + n)))
    H = np.fft.rfft(ir, F); y = np.zeros(len(x) + F, np.float32)
    for i in range(0, len(x), blk):
        seg = np.fft.irfft(np.fft.rfft(x[i:i + blk], F) * H, F)
        y[i:i + F] += seg.astype(np.float32)
    return x + mix * y[:len(x)]
L, R = reverb(L), reverb(R)

# fade in/out, soft-clip, normalize
fi = np.minimum(1, np.arange(N) / (1.5 * SR)); fo = np.clip((TOTAL - np.arange(N) / SR) / 3.0, 0, 1)
L *= fi * fo; R *= fi * fo
pk = max(np.abs(L).max(), np.abs(R).max())
L, R = np.tanh(L / pk * 1.2) / np.tanh(1.2) * .89, np.tanh(R / pk * 1.2) / np.tanh(1.2) * .89
pcm = (np.stack([L, R], 1) * 32767).astype('<i2')
with wave.open(str(HERE / 'music.wav'), 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print('music.wav', round(N / SR, 1), 's')
