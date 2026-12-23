"""Original sound design (all synthesized) + mix with the A.I. voices -> audio/mix.wav"""
import json
import numpy as np, soundfile as sf

SR = 24000
TL = json.load(open('timeline.json'))
LN = {x['id']: x for x in TL['lines']}
WORDS = json.load(open('words.json'))
TOTAL = TL['total'] + 0.4
N = int(TOTAL * SR)
t = np.arange(N) / SR
rng = np.random.default_rng(11)


def S(i): return LN[i]['start']
def E(i): return LN[i]['start'] + LN[i]['dur']


def word_at(line, key, frac=0.5, nth=1):
    k = 0
    for w in WORDS:
        if w.get('line') == line and key.lower() in w['w'].lower():
            k += 1
            if k == nth: return w['s']
    return S(line) + frac * LN[line]['dur']


T_BIRTH = S('tv1a') - 0.35
T_SHUT = word_at('n65', 'moment', 0.45)
T_THREE = S('lv1') + 0.4
T_ZERO = word_at('n46', 'Today', 0.7)
T_SIGN = word_at('n53', 'sign', 0.85)
T_HAND, T_ON = word_at('n62', 'switch', 0.45), word_at('n62', 'leaves', 0.65)
T_PHOTO = word_at('n58', 'phone', 0.6)
T_FOUR = word_at('n60', 'four', 0.9)
T_DROP = word_at('n66', 'If', 0.7)
CARDS = [x for x in TL['lines'] if x['kind'] in ('card', 'chapter')]


def lowpass(x, fc):
    f = np.fft.rfft(x); fr = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(f / (1 + (fr / fc) ** 4), len(x))


def env_steps(points):
    """piecewise-linear envelope from (time, value) points"""
    ts, vs = zip(*points)
    return np.interp(t, ts, vs)


# ---- drone bed (intensity follows escalation)
pts = [(0, .6), (S('c0a'), .45), (S('c0d'), .6), (S('title') - 0.1, .7), (S('title'), 0.0), (S('n1'), .28), (S('n5'), .35), (S('n6'), .25), (S('n7'), .35), (S('n10'), .5), (S('n12'), .45), (T_BIRTH, .75),
       (S('n13'), .25), (S('n16'), .4), (S('n19'), .5), (S('n21'), .35), (S('n24'), .45), (S('n27'), .55), (S('n28'), .4), (S('n29'), .3), (S('n32'), .4), (S('n33'), .6), (S('n35'), .5), (T_THREE, .8),
       (S('n36'), .4), (S('n39'), .3), (S('n42'), .3), (S('n43'), .45), (T_ZERO, .7), (S('n47'), .65), (S('n48'), .3), (S('ru1'), .5), (S('n50'), .4), (S('n53'), .05), (T_SIGN, .6), (S('n54'), .35), (S('n56'), .5),
       (S('cl1'), .3), (S('n58'), .55), (S('ru2'), .7), (S('n59'), .28), (S('n60'), .5), (S('n61'), .75), (S('n62'), .3), (S('n63'), .3), (T_SHUT - 0.1, .4), (T_SHUT, .02), (S('n66'), .3), (T_DROP, .75), (S('n67'), .4), (TOTAL - 1.5, .5), (TOTAL, 0)]
for x in CARDS[1:]:
    pts += [(x['start'] - 0.05, None), (x['start'] + 0.2, 0.08), (x['start'] + x['dur'] - 0.1, 0.08)]
pts.sort(key=lambda p: p[0])
fill = []
for i, (tt, v) in enumerate(pts):
    if v is None:
        prev = [q for q in pts[:i] if q[1] is not None][-1][1]; v = prev
    fill.append((tt, v))
inten = env_steps(fill)
lfo = 0.75 + 0.25 * np.sin(2 * np.pi * 0.11 * t)
drone = (np.sin(2 * np.pi * 41.2 * t) + 0.7 * np.sin(2 * np.pi * 55.0 * t + 1) + 0.45 * np.sin(2 * np.pi * 82.4 * t)
         + 0.25 * np.sin(2 * np.pi * 110.0 * t * (1 + 0.002 * np.sin(t))))
rumble = lowpass(rng.normal(0, 1, N), 90) * 6
bed = (drone * 0.22 + rumble * 0.18) * lfo * inten

# ---- dissonant pad under the decision and the strike
pad_env = env_steps([(0, .6), (S('c0a'), .1), (S('c0d'), .6), (S('title') - 0.2, .6), (S('title'), 0), (S('n19'), 0), (S('n19') + 0.8, .4), (S('n20'), 0), (S('n33'), 0), (S('n33') + 1, .6), (S('n36'), 0), (S('n46'), 0), (T_ZERO, .6),
                     (S('ch8'), 0), (T_PHOTO, 0), (T_PHOTO + 0.6, .5), (S('ch10'), .1), (S('n60'), .2), (S('n61'), .8), (S('n62'), .3), (S('n63'), 0), (S('n66'), 0), (T_DROP, .7), (S('n67'), .1), (TOTAL, 0)])
pad = sum(np.sign(np.sin(2 * np.pi * f * t)) * a for f, a in [(110, .5), (116.5, .35), (164.8, .3), (174.6, .2)])
bed += lowpass(pad, 900) * 0.05 * pad_env

# ---- clock pulse: from the cold open to the last department
pulse = np.zeros(N)
k = S('c0a')
while k < T_SHUT - 0.6:
    if not any(x['start'] - 0.2 <= k <= x['start'] + x['dur'] for x in TL['lines'] if x['kind'] in ('card', 'chapter')):
        for off, amp in [(0, 1.0), (0.22, 0.6)]:
            i0 = int((k + off) * SR); n = int(0.25 * SR)
            if i0 + n < N:
                tt = np.arange(n) / SR
                pulse[i0:i0 + n] += amp * np.sin(2 * np.pi * (60 - 25 * tt) * tt) * np.exp(-tt * 18)
    k += 1.0 - 0.2 * min(1, (k - S('c0a')) / (T_SHUT - S('c0a')))
bed += pulse * 0.22

sfx = np.zeros(N)


def add(sig, at, gain=1.0):
    i0 = int(at * SR)
    if i0 >= N: return
    n = min(len(sig), N - i0)
    sfx[i0:i0 + n] += sig[:n] * gain


def boom(dur=2.5, f0=90, f1=28, noise=0.6):
    n = int(dur * SR); tt = np.arange(n) / SR
    fr = f1 + (f0 - f1) * np.exp(-tt * 4)
    ph = 2 * np.pi * np.cumsum(fr) / SR
    s = np.sin(ph) * np.exp(-tt * (3.0 / dur))
    nz = lowpass(rng.normal(0, 1, n), 400) * np.exp(-tt * (5.0 / dur)) * noise * 4
    a = np.minimum(1, tt / 0.004)
    return (s + nz) * a


def whoosh(dur=1.2, rev=False):
    n = int(dur * SR); tt = np.arange(n) / SR
    e = np.sin(np.pi * tt / dur) ** 2
    s = lowpass(rng.normal(0, 1, n), 1800) * e
    return s[::-1] if rev else s


def static(dur=0.4):
    n = int(dur * SR)
    return rng.normal(0, 1, n) * (rng.random(n) > 0.4) * 0.5


def siren(dur):
    n = int(dur * SR); tt = np.arange(n) / SR
    f = 520 + 260 * (0.5 + 0.5 * np.sin(2 * np.pi * tt / 3.2 - np.pi / 2))
    s = np.sin(2 * np.pi * np.cumsum(f) / SR)
    return s * np.minimum(1, tt / 0.8) * np.minimum(1, (dur - tt) / 0.8)


def tick():
    n = int(0.05 * SR); tt = np.arange(n) / SR
    return np.sin(2 * np.pi * 2200 * tt) * np.exp(-tt * 120)


# cold open: the second sun, then the dark
add(static(0.35), S('open') + 0.05, 0.3)
add(whoosh(1.4, rev=True), S('title') - 0.9, 0.45)
add(boom(3.0, 75, 28, 0.5), S('title') + 0.1, 0.6)
for x in CARDS[1:]:   # chapter cut: whoosh in, soft drum on the card, whoosh out into the whip-pan
    add(whoosh(1.0, rev=True), x['start'] - 0.6, 0.3)
    add(boom(1.4, 90, 40, 0.2), x['start'] + 0.05, 0.35)
    add(whoosh(0.45), x['start'] + x['dur'] - 0.1, 0.22)
def bell(f=1320, dur=1.2):
    n = int(dur * SR); tt = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * tt) + 0.5 * np.sin(2 * np.pi * f * 2.01 * tt)) * np.exp(-tt * 5)


def horn(f, dur):
    n = int(dur * SR); tt = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * f * k * tt + k) / k for k in (1, 2, 3, 4)) * (1 + 0.04 * np.sin(2 * np.pi * 5 * tt))
    return s * np.minimum(1, tt / 0.25) * np.minimum(1, (dur - tt) / 0.5)


def ring():
    n = int(0.9 * SR); tt = np.arange(n) / SR
    return (np.sin(2 * np.pi * 740 * tt) + np.sin(2 * np.pi * 880 * tt)) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 22 * tt))) * np.minimum(1, tt / 0.02) * np.minimum(1, (0.9 - tt) / 0.1)


def crackle(dur=1.4):
    n = int(dur * SR); tt = np.arange(n) / SR
    return lowpass((rng.random(n) > 0.9985) * rng.normal(0, 1, n) * 9, 5200) * np.exp(-tt * 2.2) + boom(dur, 95, 38, 0.5)[:n] * 0.55


def rail(d):
    n_ = int(d * SR); tt_ = np.arange(n_) / SR; clack = np.zeros(n_)
    for k in np.arange(0.3, d - 0.3, 0.72):
        for o in (0, 0.14):
            i0 = int((k + o) * SR); m_ = min(int(0.08 * SR), n_ - i0); clack[i0:i0 + m_] += np.exp(-np.arange(m_) / SR * 60) * rng.normal(0, 1, m_)
    return (lowpass(clack, 900) * 1.6 + lowpass(rng.normal(0, 1, n_), 160) * 1.2) * np.minimum(1, tt_ / 0.4) * np.minimum(1, (d - tt_) / 0.6)


def concert(d, f0, seed):                                   # a brass band far away, across the water
    n_ = int(d * SR); tt_ = np.arange(n_) / SR; o = np.zeros(n_); r = np.random.default_rng(seed); notes = np.array([1, 9 / 8, 5 / 4, 4 / 3, 3 / 2, 5 / 3, 2]); k = 0.0
    while k < d - 0.6:
        f = f0 * notes[r.integers(7)]; L = 0.42 if r.random() < 0.7 else 0.84; i0 = int(k * SR); m_ = min(int(L * SR), n_ - i0); q = np.arange(m_) / SR
        o[i0:i0 + m_] += sum(np.sin(2 * np.pi * f * h * q) / h for h in (1, 2, 3)) * np.minimum(1, q / 0.03) * np.minimum(1, (L - q).clip(0) / 0.08); k += L
    return lowpass(o, 1500) * np.minimum(1, tt_ / 0.8)


def river(d):
    n_ = int(d * SR); tt_ = np.arange(n_) / SR
    return lowpass(rng.normal(0, 1, n_), 900) * (0.7 + 0.3 * np.sin(2 * np.pi * tt_ / 4.1)) * np.minimum(1, tt_ / 0.8) * np.minimum(1, (d - tt_) / 0.8)


add(rail(S('c0a') - 0.1), 0.05, 0.30); add(whoosh(1.6), E('open') - 0.6, 0.2)
k = S('c0a') + 0.4
while k < S('c0b') + 3: add(crackle(), k, 0.16); k += 0.85                                     # twenty capitals
add(boom(2.6, 75, 28, 0.5), word_at('c0b', 'thirty', 0.35), 0.55)
add(boom(1.8, 80, 30, 0.4), S('n2') + 0.2, 0.35); add(bell(523, 2.4), S('n3') + 0.2, 0.05); add(boom(1.8, 80, 30, 0.4), word_at('n5', 'Federation', 0.35), 0.4)
d_ = T_BIRTH - S('n8'); add(concert(d_, 220, 4), S('n8'), 0.045); add(concert(T_BIRTH - S('n10'), 294, 8), S('n10'), 0.02)
add(river(S('n8') - S('n7')), S('n7'), 0.18)
for k in range(3): add(bell(392, 2.0), word_at('n10', 'Brussels', 0.45) + 0.9 * k, 0.06)          # midnight
add(boom(4.0, 65, 25, 0.6), T_BIRTH + 0.1, 0.7); add(bell(1047, 1.6), T_BIRTH + 0.1, 0.12)
k = T_BIRTH + 0.5
while k < E('tv1d'): add(crackle(), k, 0.13); k += 0.8
for q in (S('n16') + 1.2, S('n18') + 0.1, S('n20') + 0.7): add(ring(), q, 0.11); add(ring(), q + 1.2, 0.08)
add(static(0.12), E('n20') - 0.5, 0.25); add(boom(1.6, 75, 28, 0.4), S('n19') + 0.2, 0.4)
for l_, ws in (('n22', ('Three', 'United', 'Russia')), ('n23', ('Nineteen', 'thirty-two', 'China', 'Russia')), ('n25', ('One', 'America')), ('n26', ('three', 'America', 'China', 'Russia')), ('n27', ('four', 'two'))):
    for q, w_ in enumerate(ws): add(boom(1.0, 95, 42, 0.2), word_at(l_, w_, (q + 0.5) / len(ws)), 0.32); add(bell(1047, 0.5), word_at(l_, w_, (q + 0.5) / len(ws)), 0.04)
add(boom(2.0, 75, 27, 0.5), S('n28') + 0.3, 0.45)
add(rail(E('n30') - S('n30')), S('n30'), 0.22); add(rail(E('n32') - S('n32')), S('n32'), 0.18)
for q in range(5): add(tick(), S('n32') + (E('n32') - S('n32')) * (0.08 + 0.24 * q), 0.4)
add(boom(3.0, 65, 25, 0.6), S('n33') + 0.2, 0.55)
for q in range(4): add(ring(), S('n35') - 0.2 + 0.7 * q, 0.05)
for q in (0, 0.9, 1.8): add(boom(2.2, 75, 27, 0.5), T_THREE + q, 0.5)
add(lowpass(rng.normal(0, 1, int(6 * SR)), 140) * np.sin(np.pi * np.arange(int(6 * SR)) / (6 * SR)), S('n38'), 1.0)          # engines
add(static(0.3), word_at('n39', 'nothing', 0.25), 0.3); add(boom(1.6, 80, 30, 0.4), word_at('n39', 'nothing', 0.25), 0.4)
for q in range(11): add(tick(), word_at('n40', 'eleven', 0.45) + 0.12 * q, 0.35)
add(bell(880, 0.9), word_at('n42', 'works', 0.65), 0.12)
add(concert(S('n46') - S('n43'), 175, 12), S('n43'), 0.05)
for q in range(12): add(tick(), word_at('n46', 'twelve', 0.45) + 0.05 * q, 0.3)
add(boom(3.0, 65, 24, 0.6), T_ZERO + 0.4, 0.6); add(boom(2.4, 70, 26, 0.5), S('n47') + 3, 0.4)
add(boom(1.8, 80, 30, 0.4), S('n51') + 0.4, 0.35); add(static(0.15), word_at('n52', 'names', 0.8), 0.35); add(boom(1.4, 85, 34, 0.3), word_at('n52', 'names', 0.8), 0.45)
k = S('n53') + 0.2
while k < T_SIGN - 0.2: add(tick(), k, 0.35); k += 0.5
add(bell(1047, 1.8), T_SIGN, 0.12); add(boom(2.6, 75, 28, 0.4), T_SIGN, 0.5)
for w_, f, q in (('One', .2, 1), ('Two', .5, 1), ('Three', .75, 2)): add(boom(1.2, 90, 38, 0.3), word_at('n55', w_, f, q), 0.38)
for q in range(3): add(static(0.08), T_PHOTO - 0.3 + 0.25 * q, 0.45); add(boom(1.0, 90, 40, 0.3), T_PHOTO - 0.3 + 0.25 * q, 0.4)
add(boom(3.4, 60, 24, 0.6), S('ru2') - 0.1, 0.55)
add(boom(3.0, 60, 24, 0.6), T_FOUR - 0.4, 0.6)
k = T_FOUR
while k < E('n61') + 0.4: add(tick(), k, 0.32); k += 0.25
add(static(0.05), T_HAND, 0.3); add(bell(784, 2.0), T_ON, 0.08)
k = S('n63') + 0.2
while k < E('n63'): add(crackle(1.6), k, 0.18); k += 1.0
add(bell(1047, 1.4), word_at('n64', 'Moldova', 0.3), 0.08)
for q in range(3): add(boom(0.6, 130, 70, 0.6), S('n64') + 0.05 + 0.28 * q, 0.35)               # a knock on the door
add(concert(T_SHUT - S('n65') + 0.1, 220, 4), S('n65'), 0.05); add(concert(T_SHUT - S('n65') + 0.1, 294, 8), S('n65'), 0.025)
add(river(S('n66') - T_SHUT + 0.6), T_SHUT, 0.40)
add(boom(4.0, 60, 24, 0.7), T_DROP, 0.7)
# TV wall: a short news sting at every channel switch, a soft hit when official statements start
def sting():
    n = int(0.35 * SR); tt = np.arange(n) / SR
    return (np.sin(2 * np.pi * 880 * tt) + 0.6 * np.sin(2 * np.pi * 1320 * tt)) * np.exp(-tt * 14)


for x in TL['lines']:
    if x['kind'] == 'tv':
        add(sting(), x['start'] - 0.18, 0.12)
        add(whoosh(0.5), x['start'] - 0.3, 0.12)
    if x['kind'] == 'statement':
        add(boom(1.2, 90, 45, 0.2), x['start'] - 0.25, 0.25)
# end card hit
add(boom(3.0, 75, 28, 0.5), S('end') + 0.3, 0.6)

voice, sr = sf.read('audio/voice.wav')
assert sr == SR
v = np.zeros(N); v[:min(len(voice), N)] = voice[:N]
venv = np.convolve(np.abs(v), np.ones(int(0.25 * SR)) / int(0.25 * SR), 'same')
duck = 1 - 0.5 * np.clip(venv / 0.08, 0, 1)
music = bed * duck
mix = v * 1.0 + music * 0.9 + sfx * 0.55
mix = np.tanh(mix * 1.1) / np.tanh(1.1)
mix = mix / np.max(np.abs(mix)) * 0.95
fade = np.minimum(1, (N - np.arange(N)) / (0.8 * SR))
sf.write('audio/mix.wav', (mix * fade).astype(np.float32), SR)

# 9:16 parts use the same mix: since E6 the vertical camera has no cuts inside a scene, so there is no drum tick to match
sf.write('audio/mix_v.wav', (mix * fade).astype(np.float32), SR)
print('mix', round(N / SR, 2), 's')
