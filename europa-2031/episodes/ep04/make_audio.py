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


def word_at(line, key, frac=0.5):
    for w in WORDS:
        if w.get('line') == line and key.lower() in w['w'].lower():
            return w['s']
    return S(line) + frac * LN[line]['dur']


T_OFF0 = word_at('c0a', 'ninety', 0.3)
T_DRONE = S('n11') + 0.8
T_HIT = word_at('n12', 'targets', 0.4)
T_BURN = word_at('n15', 'burn', 0.4)
T_FORTY = word_at('n18', 'forty', 0.3)
T_TRAIN = word_at('n19', 'stops', 0.3)
T_SHELL = word_at('n27', 'artillery', 0.3)
T_TRIP = word_at('n32', 'trip', 0.4)
T_SHED = word_at('n34', 'lights', 0.3)
T_MISS = S('n41') + 0.4
T_FIRE = word_at('n44', 'fires', 0.4)
T_SIX = word_at('n46', 'six', 0.3)
T_NUKE = T_OFF0
CARDS = [x for x in TL['lines'] if x['kind'] in ('card', 'chapter')]


def lowpass(x, fc):
    f = np.fft.rfft(x); fr = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(f / (1 + (fr / fc) ** 4), len(x))


def env_steps(points):
    """piecewise-linear envelope from (time, value) points"""
    ts, vs = zip(*points)
    return np.interp(t, ts, vs)


# ---- drone bed (intensity follows escalation)
pts = [(0, .15), (T_OFF0, 0.3), (T_OFF0 + 4.0, .5), (S('title') - 0.1, .55), (S('title'), 0.0), (S('n1'), .35),
       (S('n6'), .35), (S('n11'), .5), (S('n16'), .5), (S('n21'), .42), (S('n26'), .55), (S('n31'), .45),
       (T_SHED, .8), (S('n35'), .3), (S('n36'), .3), (S('n40'), .55), (T_FIRE, .75), (S('n45'), .4),
       (T_SIX, .65), (S('n48'), .45), (TOTAL - 1.5, .55), (TOTAL, 0)]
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
pad_env = env_steps([(0, 0), (S('n31'), 0), (T_TRIP, .5), (T_SHED, .9), (S('ch8'), .3), (S('n40'), .2), (T_FIRE, .7),
                     (S('ch10'), .2), (T_SIX, .8), (S('n48'), 0), (TOTAL, 0)])
pad = sum(np.sign(np.sin(2 * np.pi * f * t)) * a for f, a in [(110, .5), (116.5, .35), (164.8, .3), (174.6, .2)])
bed += lowpass(pad, 900) * 0.05 * pad_env

# ---- clock pulse (the six hours running) from the cold open to the deadline
pulse = np.zeros(N)
k = S('c0a')
while k < T_SHED - 0.3:
    if not any(x['start'] - 0.2 <= k <= x['start'] + x['dur'] for x in TL['lines'] if x['kind'] in ('card', 'chapter')):
        for off, amp in [(0, 1.0), (0.22, 0.6)]:
            i0 = int((k + off) * SR); n = int(0.25 * SR)
            if i0 + n < N:
                tt = np.arange(n) / SR
                pulse[i0:i0 + n] += amp * np.sin(2 * np.pi * (60 - 25 * tt) * tt) * np.exp(-tt * 18)
    k += 1.0 - 0.2 * min(1, (k - S('c0a')) / (T_SHED - S('c0a')))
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
add(static(0.8), T_OFF0 + 4.5, 0.3)
add(whoosh(1.4, rev=True), S('title') - 0.9, 0.45)
add(boom(3.0, 75, 28, 0.5), S('title') + 0.1, 0.6)
for x in CARDS[1:]:   # chapter cut: whoosh in, soft drum on the card, whoosh out into the whip-pan
    add(whoosh(1.0, rev=True), x['start'] - 0.6, 0.3)
    add(boom(1.4, 90, 40, 0.2), x['start'] + 0.05, 0.35)
    add(whoosh(0.45), x['start'] + x['dur'] - 0.1, 0.22)
for i in range(11):
    add(boom(0.9, 70, 30, 0.2), T_OFF0 + 0.45 * i, 0.12)
for i in range(9):
    add(whoosh(0.8), T_DRONE + 0.25 * i, 0.08)
    add(boom(1.4, 95, 35, 0.5), T_HIT + 0.3 * i, 0.3)
add(static(0.6), T_BURN, 0.2)
for i in range(12):
    add(boom(0.8, 110, 50, 0.3), T_FORTY + 0.25 * i, 0.12)
add(static(0.4), T_TRAIN, 0.2)
for i in range(6):
    add(boom(1.6, 90, 35, 0.5), T_SHELL + 1.1 * i, 0.25)
for i in range(3):
    add(static(0.3), T_TRIP + 0.35 * i, 0.25)
    add(boom(1.2, 80, 30, 0.3), T_TRIP + 0.35 * i, 0.3)
add(boom(5.0, 55, 18, 0.9), T_SHED, 0.8)
add(static(1.2), T_SHED + 0.2, 0.3)
for i in range(10):
    add(whoosh(1.0), T_MISS + 0.6 * i, 0.10)
    add(boom(1.1, 120, 50, 0.4), T_MISS + 2.0 + 0.7 * i, 0.18)
add(boom(2.4, 95, 30, 0.7), T_FIRE, 0.5)
add(boom(2.0, 80, 30, 0.4), T_SIX, 0.5)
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

# 9:16 parts: same mix plus a discreet drum tick on every camera cut (renderer cuts every 3.0 s inside each map scene)
SHOT = 3.0
_ids = [x['id'] for x in TL['lines']]
_chs = [x['id'] for x in TL['lines'] if x['kind'] == 'chapter']      # map scenes start on the line after each chapter card
scene_starts = [0.0] + [S(_ids[_ids.index(c) + 1]) for c in _chs]
ends = [S('title')] + [S(c) for c in _chs[1:]] + [TOTAL]
def drum():
    n = int(0.18 * SR); tt = np.arange(n) / SR
    return (np.sin(2 * np.pi * (140 - 60 * tt) * tt) * np.exp(-tt * 30) + lowpass(rng.normal(0, 1, n), 2500) * np.exp(-tt * 60) * 0.3)
cut = np.zeros(N)
for s0, e0 in zip(scene_starts, ends):
    k = s0 + SHOT
    while k < e0 - 0.5:
        i0 = int(k * SR); d = drum()
        if i0 + len(d) < N: cut[i0:i0 + len(d)] += d
        k += SHOT
mixv = mix * fade + cut * 0.10
mixv = mixv / max(1.0, np.max(np.abs(mixv)) / 0.95)
sf.write('audio/mix_v.wav', mixv.astype(np.float32), SR)
print('mix', round(N / SR, 2), 's')
