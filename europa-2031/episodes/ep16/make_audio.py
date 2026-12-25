"""Original sound design (all synthesized) + mix with the A.I. voices -> audio/mix.wav"""
import json, math
import numpy as np, soundfile as sf

SR = 24000
TL = json.load(open('timeline.json'))
LN = {x['id']: x for x in TL['lines']}
WORDS = json.load(open('words.json'))
TOTAL = TL['total'] + 0.4
N = int(TOTAL * SR)
t = np.arange(N) / SR
rng = np.random.default_rng(12)


def S(i): return LN[i]['start']
def E(i): return LN[i]['start'] + LN[i]['dur']


def word_at(line, key, frac=0.5, nth=1):
    k = 0
    for w in WORDS:
        if w.get('line') == line and key.lower() in w['w'].lower():
            k += 1
            if k == nth: return w['s']
    return S(line) + frac * LN[line]['dur']


W = word_at
T_LEAVE = W('n2', 'Forty', .35) - .2
T_OFFH = W('n3', 'headphones', .40) - .3
T_HOLE = W('n5', 'captain', .72) - .4
T_SAW = S('n6') + .1
T_CUT = T_SAW + 3.0
T_OUT = W('n6', 'walks', .34) - .2
T_LINE = [W('n9', 'Brussels', .42) - .2, W('n9', 'Washington', .47) - .2, W('n9', 'Beijing', .52) - .2]
T_POT = W('n17', 'second', .55) - .2
T_GIVE = W('n25', 'padlock', .75) - .5
T_ARR = S('n28') + .3
T_LAMP2 = W('n30', 'turns', .55) - .1
T_COUNT = [W('n29', 'counts', .62) - .15 + .17 * _q for _q in range(11)]
T_BOX = W('n33', 'gave', .30) - .4
T_SIX = W('n36', 'Six', .02)
T_LOOK = W('n37', 'flashlight', .65) - .3
T_CLOSE = W('n39', 'closes', .38) - .2
T_CLICK = W('n39', 'click', .72) - .25
T_HELI = W('n40', 'engine', .12) - .3
T_FIND = W('n46', 'camera', .30) - .4
CARDS = [x for x in TL['lines'] if x['kind'] in ('card', 'chapter')]


def lowpass(x, fc):
    f = np.fft.rfft(x); fr = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(f / (1 + (fr / fc) ** 4), len(x))


def env_steps(points):
    """piecewise-linear envelope from (time, value) points"""
    ts, vs = zip(*points)
    return np.interp(t, ts, vs)


# ---- drone bed (intensity follows escalation)
pts = [(0, .3), (S('c0a'), .35), (S('c0b'), .5), (S('c0c'), .85), (S('title') - 0.1, .9), (S('title'), 0.0), (S('n1'), .4), (S('n2'), .35), (S('n3'), .3), (S('lv1'), .1), (S('n4'), .7),
       (S('n5'), .25), (S('n6'), .5), (S('n7'), .3), (S('n8'), .2), (S('n8b'), .5), (S('n9'), .4), (S('n10'), .5), (S('n11'), .6), (S('n12'), .7), (S('ru1'), .4), (E('ru1'), .02), (S('n13'), .02), (E('n13'), .05), (S('n13b') + 1, .4),
       (S('n14'), .4), (S('n16'), .3), (S('n17'), .5), (S('n18'), .4), (S('n19'), .2), (S('n20'), .25), (S('n22'), .3), (S('n23'), .15), (S('n24'), .5), (S('n25'), .4), (S('n26'), .35), (S('n27'), .3), (S('n28'), .6), (E('n28'), .75),
       (S('n29'), .3), (T_COUNT[-1], .5), (S('n30'), .2), (T_LAMP2, .7), (S('n31'), .2), (S('n32'), .55), (S('n33'), .5), (S('n34'), .1), (E('n34'), .1), (S('n34b'), .85), (S('n35'), .3), (S('n36'), .5), (S('n37'), .45), (S('n38'), .5),
       (S('n39'), .25), (T_CLICK - .3, .03), (T_CLICK + .6, .03), (S('n40'), .8), (S('ko2'), .5), (S('n41'), .85), (E('n41'), .15), (S('n42'), .4), (S('ru2'), .6), (S('n43'), .5), (S('n44'), .6), (S('n45'), .4), (S('n46'), .45), (E('n46'), .2), (S('n47'), .8), (S('n48'), .5), (S('n49'), .85), (E('n49'), .6), (S('n50'), .4), (S('end'), .5), (TOTAL, 0)]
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
pad_env = env_steps([(0, 0), (S('c0b'), 0), (S('c0c'), .7), (S('title') - 0.2, .7), (S('title'), 0), (S('n4'), 0), (E('n4'), .5), (S('n5'), 0), (S('n11'), 0), (S('n12'), .5), (S('ru1'), .3), (E('ru1'), 0), (S('n28'), 0), (E('n28'), .5), (S('n29'), 0), (S('n30'), .3), (T_LAMP2 + 1, 0), (S('n32'), .4), (S('n34'), 0), (S('n34b'), .7), (E('n34b'), .4), (S('n35'), 0), (S('n40'), .5), (S('n41'), .7), (E('n41'), 0), (S('n43'), .3), (S('n44'), 0), (S('n47'), .5), (S('n49'), .7), (S('n50'), 0), (TOTAL, 0)])
pad = sum(np.sign(np.sin(2 * np.pi * f * t)) * a for f, a in [(110, .5), (116.5, .35), (164.8, .3), (174.6, .2)])
bed += lowpass(pad, 900) * 0.05 * pad_env

# ---- clock pulse: from the cold open to the last department
pulse = np.zeros(N)
k = S('c0b')
while k < S('n50') - 0.5:
    if not any(x['start'] - 0.2 <= k <= x['start'] + x['dur'] for x in TL['lines'] if x['kind'] in ('card', 'chapter')):
        for off, amp in [(0, 1.0), (0.22, 0.6)]:
            i0 = int((k + off) * SR); n = int(0.25 * SR)
            if i0 + n < N:
                tt = np.arange(n) / SR
                pulse[i0:i0 + n] += amp * np.sin(2 * np.pi * (60 - 25 * tt) * tt) * np.exp(-tt * 18)
    k += 1.0 - 0.2 * min(1, (k - S('c0a')) / (S('n50') - S('c0a')))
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
add(static(0.35), S('open') + 0.05, 0.25)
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


def alarm(dur):                                              # a two-tone room alarm, muffled by concrete
    n = int(dur * SR); tt = np.arange(n) / SR; f = np.where((tt % 1.0) < 0.5, 620, 470)
    return lowpass(np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)), 1100) * np.minimum(1, tt / 0.1) * np.minimum(1, (dur - tt) / 0.5)


def keyturn():                                               # a heavy metal lock: scrape, then clack
    n = int(0.9 * SR); tt = np.arange(n) / SR; o = lowpass(rng.normal(0, 1, n), 2600) * np.exp(-((tt - 0.22) / 0.12) ** 2) * 0.8
    for q, f in ((0.45, 1.0), (0.52, 0.6)): i0 = int(q * SR); m = n - i0; e = np.exp(-np.arange(m) / SR * 38); o[i0:] += f * (np.sin(2 * np.pi * 310 * tt[:m]) + 0.7 * np.sin(2 * np.pi * 743 * tt[:m]) + 0.8 * rng.normal(0, 1, m)) * e
    return o


def honk(f=430):
    n = int(0.26 * SR); tt = np.arange(n) / SR; g = f * (1 + 0.22 * np.sin(np.pi * tt / 0.26)); ph = 2 * np.pi * np.cumsum(g) / SR
    return lowpass(sum(np.sin(h * ph) / h ** 0.6 for h in (1, 2, 3, 4, 5)), 2600) * np.sin(np.pi * tt / 0.26) ** 0.7


def knock():                                                 # a hammer on a steel hull, through water
    n = int(1.8 * SR); tt = np.arange(n) / SR
    s_ = sum(a * np.sin(2 * np.pi * f * tt) * np.exp(-tt * d) for f, a, d in ((74, 1.2, 7), (148, .8, 6), (231, .55, 4.5), (389, .35, 3.4), (612, .16, 2.8)))
    return lowpass(s_ + rng.normal(0, 1, n) * np.exp(-tt * 70) * 0.8, 1100)


def ping():
    n = int(1.6 * SR); tt = np.arange(n) / SR
    return np.sin(2 * np.pi * 1180 * tt) * np.exp(-tt * 3.2) * np.minimum(1, tt / 0.01)


def buzz(d, f0=92):
    n = int(d * SR); tt = np.arange(n) / SR
    return lowpass(np.sign(np.sin(2 * np.pi * f0 * tt + 2 * np.sin(2 * np.pi * 0.7 * tt))) + np.sign(np.sin(2 * np.pi * (f0 * 1.07) * tt)), 700) * np.sin(np.pi * tt / d)


def wind(d, f=520):                                          # arctic wind
    n_ = int(d * SR); tt_ = np.arange(n_) / SR
    return lowpass(rng.normal(0, 1, n_), f) * (0.6 + 0.4 * np.sin(2 * np.pi * tt_ / 5.3) * np.sin(2 * np.pi * tt_ / 3.1 + 1)) * np.minimum(1, tt_ / 0.6) * np.minimum(1, (d - tt_).clip(0) / 0.8)


def engine(d):
    n_ = int(d * SR); tt_ = np.arange(n_) / SR
    return (lowpass(rng.normal(0, 1, n_), 110) * 3 + 0.25 * np.sin(2 * np.pi * 36 * tt_)) * np.minimum(1, tt_ / 0.5) * np.minimum(1, (d - tt_).clip(0) / 0.6)


def choir(d, f0, seed):                                      # people singing far away in the snow
    n_ = int(d * SR); tt_ = np.arange(n_) / SR; o = np.zeros(n_); r = np.random.default_rng(seed); sc = [1, 9 / 8, 5 / 4, 3 / 2, 5 / 3]; k = 0.0
    while k < d - 0.9:
        f = f0 * sc[r.integers(5)]; L = 0.9 if r.random() < 0.6 else 1.5; i0 = int(k * SR); m_ = min(int(L * SR), n_ - i0); q = np.arange(m_) / SR
        for v_ in (1, 1.004, 0.5, 1.5): o[i0:i0 + m_] += np.sin(2 * np.pi * f * v_ * q + 0.012 * f * np.sin(2 * np.pi * 5.1 * q) / 5) * np.minimum(1, q / 0.18) * np.minimum(1, (L - q).clip(0) / 0.25) / (1 if v_ != 1.5 else 3)
        k += L * 0.92
    return lowpass(o, 1300) * np.minimum(1, tt_ / 0.8) * np.minimum(1, (d - tt_).clip(0) / 0.9)


def bark(f=480):
    n = int(0.16 * SR); tt = np.arange(n) / SR; ph = 2 * np.pi * np.cumsum(f * (1 + 0.5 * np.exp(-tt * 30))) / SR
    return lowpass(np.sign(np.sin(ph)) + rng.normal(0, 0.5, n), 1700) * np.exp(-((tt - 0.05) / 0.04) ** 2)


def crack():                                                 # ice under pressure
    n = int(1.6 * SR); tt = np.arange(n) / SR
    return (np.sin(2 * np.pi * (1400 * np.exp(-tt * 9) + 120) * tt) * np.exp(-tt * 6) + lowpass(rng.normal(0, 1, n), 2200) * np.exp(-tt * 26) * 1.4)


def locktone(d):                                             # fire-control radar: a fast nervous beep
    n = int(d * SR); tt = np.arange(n) / SR
    return np.sin(2 * np.pi * 1050 * tt) * ((tt % 0.18) < 0.09) * np.minimum(1, tt / 0.05) * np.minimum(1, (d - tt).clip(0) / 0.2)


def torp(d):                                                 # a small fast screw that comes closer
    n = int(d * SR); tt = np.arange(n) / SR; k_ = tt / d; f = 180 + 170 * k_
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * (0.55 + 0.45 * np.sign(np.sin(2 * np.pi * (11 + 9 * k_) * tt))) * 0.5 + lowpass(rng.normal(0, 1, n), 1500) * 0.6) * (0.10 + 0.90 * k_ ** 2) * np.minimum(1, tt / 0.3) * np.minimum(1, (d - tt).clip(0) / 0.05)


def deep(d):                                                 # inside a submarine: low hum and slow water
    n = int(d * SR); tt = np.arange(n) / SR
    return (0.5 * np.sin(2 * np.pi * 50 * tt) + 0.3 * np.sin(2 * np.pi * 75.3 * tt) + lowpass(rng.normal(0, 1, n), 200) * 2.2 * (0.7 + 0.3 * np.sin(2 * np.pi * tt / 6))) * np.minimum(1, tt / 0.6) * np.minimum(1, (d - tt).clip(0) / 0.5)


def quake(d):
    n = int(d * SR); tt = np.arange(n) / SR
    return lowpass(rng.normal(0, 1, n), 70) * 9 * np.minimum(1, tt / 0.05) * np.exp(-tt * 2.2 / d) + 0.25 * lowpass(rng.normal(0, 1, n), 500) * np.exp(-tt * 1.6)


def valve_():
    n = int(2.4 * SR); tt = np.arange(n) / SR
    return lowpass(rng.normal(0, 1, n), 3800) * np.exp(-((tt - 1.0) / 0.55) ** 2)


def rainy(d):
    n = int(d * SR); tt = np.arange(n) / SR
    return lowpass(rng.normal(0, 1, n), 4200) * 0.5 * np.minimum(1, tt / 0.6) * np.minimum(1, (d - tt).clip(0) / 0.8)


def meow():
    n = int(0.55 * SR); tt = np.arange(n) / SR; f = 520 + 260 * np.sin(np.pi * tt / 0.55); ph = 2 * np.pi * np.cumsum(f) / SR
    return lowpass(sum(np.sin(h * ph) / h for h in (1, 2, 3)), 2200) * np.sin(np.pi * tt / 0.55)


def scrape(d):                                               # a pen on paper
    n = int(d * SR); tt = np.arange(n) / SR; g = (np.sin(2 * np.pi * 3.1 * tt) * np.sin(2 * np.pi * 0.7 * tt + 1) > 0.05)
    return (lowpass(rng.normal(0, 1, n), 5200) - lowpass(rng.normal(0, 1, n), 1500)) * lowpass(g.astype(float), 25)


def wheels(d):                                               # a bicycle: a soft freewheel and the road
    n = int(d * SR); tt = np.arange(n) / SR; o = np.zeros(n)
    for k in np.arange(0, d - 0.05, 0.115): i0 = int(k * SR); m = min(int(0.012 * SR), n - i0); o[i0:i0 + m] += np.exp(-np.arange(m) / SR * 420) * np.sin(2 * np.pi * 3100 * np.arange(m) / SR)
    return (o * 0.8 + lowpass(rng.normal(0, 1, n), 700) * 0.7) * np.minimum(1, tt / 0.5) * np.minimum(1, (d - tt).clip(0) / 0.6)


def paperfx(d=0.7):                                          # an envelope, a sheet of paper
    n = int(d * SR); tt = np.arange(n) / SR; g = np.abs(lowpass(rng.normal(0, 1, n), 28)) * 9
    return (rng.normal(0, 1, n) - lowpass(rng.normal(0, 1, n), 2400)) * g * np.sin(np.pi * tt / d)


def murmur(d, lo=0.6):                                       # many people far away
    n = int(d * SR); tt = np.arange(n) / SR; o = np.zeros(n)
    for f in (180, 260, 390, 540, 720): o += (lowpass(rng.normal(0, 1, n), f * 1.2) - lowpass(rng.normal(0, 1, n), f * .8)) * (0.6 + 0.4 * np.sin(2 * np.pi * tt * (0.21 + f / 2900) + f))
    return o * np.minimum(1, tt / 1.0) * np.minimum(1, (d - tt).clip(0) / 1.0)


def camclick():
    n = int(0.09 * SR); tt = np.arange(n) / SR
    return rng.normal(0, 1, n) * (np.exp(-tt * 160) + 0.8 * np.exp(-((tt - 0.055) / 0.006) ** 2))


def phonebuzz():
    n = int(0.5 * SR); tt = np.arange(n) / SR
    return lowpass(np.sign(np.sin(2 * np.pi * 165 * tt)), 900) * ((tt % 0.25) < 0.17)


def doorbell():
    n = int(1.3 * SR); tt = np.arange(n) / SR; o = np.sin(2 * np.pi * 659 * tt) * np.exp(-tt * 4); i0 = int(0.42 * SR); o[i0:] += np.sin(2 * np.pi * 523 * tt[:n - i0]) * np.exp(-tt[:n - i0] * 3.6); return o


def baby(d=1.6):
    n = int(d * SR); tt = np.arange(n) / SR; f = 430 + 90 * np.sin(np.pi * ((tt * 1.6) % 1)); ph = 2 * np.pi * np.cumsum(f) / SR
    return lowpass(sum(np.sin(h * ph) / h for h in (1, 2, 3, 4)), 2400) * np.sin(np.pi * ((tt * 1.6) % 1)) ** 0.6 * np.minimum(1, (d - tt).clip(0) / 0.2)


def harp(d, seed=3):                                         # an original slow waltz for harp and strings, for the ballet on television
    n = int(d * SR); o = np.zeros(n); r = np.random.default_rng(seed); ch = [(220, 261.6, 329.6), (174.6, 220, 261.6), (146.8, 174.6, 220), (164.8, 207.7, 246.9)]; k = 0.0; b = 0
    while k < d - 0.5:
        c_ = ch[(b // 3) % 4]
        for j, f in enumerate((c_[0] / 2,) if b % 3 == 0 else c_[1:]):
            i0 = int((k + 0.03 * j) * SR); m = min(int(1.8 * SR), n - i0); q = np.arange(m) / SR; o[i0:i0 + m] += (np.sin(2 * np.pi * f * q) + .4 * np.sin(4 * np.pi * f * q)) * np.exp(-q * 2.6)
        if b % 3 == 0 and k < d - 2:
            f = c_[int(r.integers(3))] * 2; m = min(int(1.5 * SR), n - int(k * SR)); q = np.arange(m) / SR; o[int(k * SR):int(k * SR) + m] += 0.45 * np.sin(2 * np.pi * f * q + 0.35 * np.sin(2 * np.pi * 5.2 * q)) * np.minimum(1, q / 0.35) * np.minimum(1, (1.5 - q).clip(0) / 0.4)
        k += 0.48; b += 1
    tt = np.arange(n) / SR; return lowpass(o, 2600) * np.minimum(1, tt / 0.05) * np.minimum(1, (d - tt).clip(0) / 1.2)


def tbell(f=104, dur=6.0):                                    # a big tower bell
    n = int(dur * SR); tt = np.arange(n) / SR
    return sum(a_ * np.sin(2 * np.pi * f * m_ * tt + m_) * np.exp(-tt * d_) for m_, a_, d_ in ((.5, .5, .45), (1, 1.0, .7), (1.19, .65, 1.0), (1.5, .35, 1.2), (2.0, .6, 1.5), (2.52, .25, 2.2), (3.01, .22, 2.8), (4.1, .12, 4))) * np.minimum(1, tt / .004)


def oldring(d=1.0):                                          # the bell of an old telephone
    n = int(d * SR); tt = np.arange(n) / SR
    return (np.sin(2 * np.pi * 1180 * tt) + .8 * np.sin(2 * np.pi * 1475 * tt) + .3 * np.sin(2 * np.pi * 2950 * tt)) * (.35 + .65 * np.abs(np.sin(2 * np.pi * 12 * tt))) * np.minimum(1, tt / .01) * np.minimum(1, (d - tt).clip(0) / .15)


def shot():
    n = int(.5 * SR); tt = np.arange(n) / SR
    return lowpass(rng.normal(0, 1, n), 1500) * np.exp(-tt * 26) * 2.4 + np.sin(2 * np.pi * 92 * tt) * np.exp(-tt * 20)


def gen(d):                                                  # a diesel generator in the forest
    n = int(d * SR); tt = np.arange(n) / SR
    return lowpass(np.sign(np.sin(2 * np.pi * 47 * tt)) * (.6 + .4 * np.sin(2 * np.pi * 11.7 * tt)) + rng.normal(0, .5, n), 420) * np.minimum(1, tt / .5)


def clocktick(a, b, g=.2):                                   # the slow movement of the Kremlin clock
    k = a
    while k < b: add(boom(.16, 260, 150, .5), k, g); add(tick(), k + .02, g * .7); k += 1.5


def sting0():
    n = int(0.35 * SR); tt = np.arange(n) / SR
    return (np.sin(2 * np.pi * 880 * tt) + 0.6 * np.sin(2 * np.pi * 1320 * tt)) * np.exp(-tt * 14)


def saw(d):                                                  # a hacksaw on steel, back and forth
    n = int(d * SR); tt = np.arange(n) / SR; g = np.abs(np.sin(2 * np.pi * 2.07 * tt)) ** .7
    return ((rng.normal(0, 1, n) - lowpass(rng.normal(0, 1, n), 2000)) * .5 + .5 * np.sin(2 * np.pi * (2300 + 500 * g) * tt) * lowpass(rng.normal(0, 1, n), 60) * 9) * g * np.minimum(1, tt / .05) * np.minimum(1, (d - tt).clip(0) / .1)


def lockclick():                                             # a small brass padlock
    n = int(.5 * SR); tt = np.arange(n) / SR; o = rng.normal(0, 1, n) * np.exp(-tt * 240) * .7 + np.sin(2 * np.pi * 2650 * tt) * np.exp(-tt * 34) + .6 * np.sin(2 * np.pi * 4130 * tt) * np.exp(-tt * 46)
    i0 = int(.055 * SR); m = n - i0; o[i0:] += 1.3 * (np.sin(2 * np.pi * 1820 * tt[:m]) * np.exp(-tt[:m] * 30) + rng.normal(0, 1, m) * np.exp(-tt[:m] * 200)); return o


def heli(d):                                                 # helicopters
    n = int(d * SR); tt = np.arange(n) / SR; g = (np.sin(2 * np.pi * 11.3 * tt) * .5 + .5) ** 4 + .6 * (np.sin(2 * np.pi * 10.4 * tt + 1) * .5 + .5) ** 4
    return (lowpass(rng.normal(0, 1, n), 260) * 3.2 * g + .25 * np.sin(2 * np.pi * 74 * tt) * g) * np.minimum(1, tt / 1.2) * np.minimum(1, (d - tt).clip(0) / .8)


def pump(a, b, every, g):                                    # the bar of the handcar and the joints of the rail
    k = a
    while k < b: add(boom(.18, 210, 110, .6), k, g); add(tick(), k + .05, g * .5); add(boom(.14, 320, 200, .7), k + every * .52, g * .6); k += every


def steps(a, b, every, g):
    k = a
    while k < b: add(boom(.12, 150, 90, .9), k, g * (.8 + .4 * rng.random())); k += every


# cold open: the train, the boxes, the list
add(wind(S('c0b') - .2, 340), 0.05, .12); add(boom(2.6, 66, 25, .5), .1, .4); [add(bell(990 + 25 * q, .3), S('c0b') - .9 + .16 * q, .05) for q in range(11)]; add(scrape(.6), W('c0b', 'twelve', .9) - .2, .12); add(boom(3.2, 56, 22, .7), W('c0b', 'twelve', .9) + .1, .65); add(engine(E('c0c') - S('c0c')), S('c0c'), .28); add(lockclick(), S('c0d') + .85, .35)
# 1 the bomb is alone
a_, b_ = W('n1', 'every', .55), W('n1', 'Only', .78) - .3; [add(bell(990 + 30 * q, .4), a_ + (b_ - a_) * q / 12, .055) for q in range(12)]; add(boom(3.0, 54, 21, .7), W('n1', 'Only', .78), .6); add(static(.6), W('n1', 'Only', .78) + .3, .05)
steps(S('n2') + .5, S('n3') - .2, .19, .085); add(wind(S('n3') - S('n2'), 420), S('n2'), .10); [add(bark(2100 + 260 * (q % 3)), S('n3') + .4 + .81 * q, .018) for q in range(11)]; add(static(.25), T_OFFH, .16); add(phonebuzz(), W('n3', 'calls', .8) - .2, .07); add(boom(2.8, 58, 22, .6), E('lv1') + .05, .55); add(boom(2.6, 62, 24, .6), W('n4', 'twelve', .85), .5)
# 2 potatoes
add(wind(T_SAW - S('n5'), 420), S('n5'), .16); steps(T_HOLE, T_SAW - .3, .42, .16); add(saw(2.7), T_SAW + .3, .085); add(lockclick(), T_CUT, .35); add(boom(.8, 130, 60, .8), T_CUT + .1, .4); steps(T_OUT, W('n6', 'garage', .95) - .9, .40, .14); add(wind(S('n8') - S('n7'), 420), S('n7'), .14); add(boom(1.8, 82, 30, .4), W('n7', 'close', .25), .4); add(boom(1.4, 96, 40, .4), W('n8', 'potatoes', .15), .4); add(lockclick(), W('n8', 'potatoes', .15) + .3, .22); add(boom(2.8, 58, 23, .6), W('n8b', 'padlock', .92), .5)
# 3 three cities
[add(phonebuzz(), q, .09) for q in T_LINE]; [add(ping(), q + .3, .05) for q in T_LINE]; add(buzz(S('ch4') - S('n9'), 50), S('n9'), .03); [add(boom(1.2, 96, 42, .4), S(q), .35) for q in ('n10', 'n11', 'n12')]
k = W('n12', 'answers', .7) - 1.2
while k < S('ru1') - .3: add(tick(), k, .5); k += .5
add(boom(3.4, 50, 20, .7), E('n13') - .2, .7); [add(bell(660 * q, 1.4), S('n13b') + 2.4 + .25 * i, .06) for i, q in enumerate((1, 1.25, 1.5))]
# 4 soup
add(wind(S('n16') - S('n14'), 420), S('n14'), .07); add(boom(1.8, 80, 30, .4), W('n15', 'phone', .7), .4); [add(bark(1900 + 300 * (q % 3)), S('n16') + .3 + .9 * q, .02) for q in range(11)]; steps(S('n16'), S('n16') + 3.2, .46, .12); add(whoosh(.7), T_POT, .2); add(phonebuzz(), W('n17', 'phone', .95) - .1, .13); add(boom(2.0, 74, 28, .4), W('n17', 'phone', .95), .4)
k = S('n18') + 1.5
while k < S('pm1') - .2: add(tick(), k, .30); k += 1.0
add(boom(2.8, 58, 23, .5), E('n19') - .4, .45)
# 5 the old padlock
add(lockclick(), W('n20', 'padlock', .97), .28); add(boom(2.0, 74, 28, .4), W('n20', 'uranium', .6), .35); add(phonebuzz(), S('n21') + .3, .06); add(bell(784, 1.4), W('n21', 'no', .9), .06)
k = S('n22') + .4
while k < W('n22', 'three', .72) - .6: add(boom(.4, 150, 90, .5), k, .16); add(bell(410 + 60 * rng.random(), .3), k + .02, .03); k += .5
add(engine(S('ch6') - W('n22', 'three', .72) + .5), W('n22', 'three', .72) - .5, .34); add(whoosh(2.0), W('n22', 'three', .72) - .2, .2)
# 6 thirty kilometres
add(boom(1.8, 80, 30, .4), S('n24') + 1.2, .35); add(wind(S('n26') - S('n25'), 380), S('n25'), .12); add(engine(3.0), S('n25'), .16); add(lockclick(), T_GIVE + .4, .22); add(bell(1980, .8), E('n25') - .5, .05); pump(S('n26') + .1, S('n28'), 1.366 / 2, .20); add(wind(S('ch7') - S('n26'), 420), S('n26'), .12); pump(S('n28') + .1, S('n28') + 3.2, .8, .16); add(boom(3.0, 55, 22, .6), W('n28', 'light', .8), .5)
# 7 eleven
add(buzz(S('n30') - S('n29'), 60), S('n29'), .025); [add(bell(880 + 28 * q, .35), k, .07) for q, k in enumerate(T_COUNT)]; add(boom(2.6, 60, 23, .6), W('n29', 'list', .82), .5); add(lockclick(), T_LAMP2, .4); add(boom(2.0, 90, 34, .6), T_LAMP2 + .02, .65); [add(bark(430 + 30 * q), E('n31') - 1.3 + .34 * q, .20) for q in range(3)]; add(engine(S('n34') - S('n32')), S('n32'), .24); add(paperfx(.8), W('n32', 'order', .5) - .2, .22); add(scrape(.8), W('n32', 'signed', .9) - .2, .12); add(boom(1.0, 120, 60, .8), T_BOX + 4.0, .3); add(boom(3.4, 50, 20, .7), E('n34') - .3, .7); add(boom(2.8, 58, 22, .6), W('n34b', 'nuclear', .85), .5)
# 8 thirty-six hours
add(wind(W('n36', 'morning', .55) - S('n35'), 360), S('n35'), .10); [add(lockclick(), T_SIX + .22 * q, .10) for q in range(6)]; add(engine(S('n37') - W('n36', 'morning', .55) + .6), W('n36', 'morning', .55) - .5, .36); add(wind(S('ch9') - S('n37'), 320), S('n37'), .10); steps(S('n37') + .4, T_LOOK, .52, .12); add(tick(), T_LOOK, .5); add(boom(2.4, 66, 25, .5), T_LOOK + .3, .5); [add(tick(), S('n38') + .3 + .09 * q, .16) for q in range(36)]; add(boom(2.8, 56, 22, .6), E('n38') - .4, .5)
# 9 eleven euros
add(camclick(), W('n39', 'photo', .25), .40); add(boom(1.4, 110, 50, .9), T_CLOSE + 1.1, .45); add(lockclick(), T_CLICK, .85); add(heli(S('n42') - T_HELI - .4), T_HELI, .30); add(boom(2.4, 66, 25, .6), T_HELI + .2, .5); [add(bark(450 + 25 * q), S('ko2') - .9 + .3 * q, .16) for q in range(2)]; pump(S('n41') + .05, W('n41', 'seven', .5), .42, .24); pump(W('n41', 'seven', .5), W('n41', 'hands', .6), .8, .14); add(boom(1.6, 90, 40, .5), W('n42', 'picture', .62), .4); add(sting0(), S('n42') + .1, .09); add(paperfx(.8), S('n43') + .3, .16); add(boom(2.6, 60, 23, .5), E('n43') - .4, .45)
# 10 number twelve
[add(ping(), S('n44') + .5 + 1.9 * q, .05) for q in range(3)]; k = S('n44') + 1
while k < S('n45') - .3: add(camclick(), k, .05); k += .22 + .3 * rng.random()
add(static(.4), S('n45') + .2, .07); add(bell(1568, .8), T_FIND + .3, .09); add(engine(3.4), T_FIND, .22); [add(bell(f, .55), W('n46', 'ice', .55) + .24 * q, .06) for q, f in enumerate((1047, 1319, 1175, 988, 1047, 784, 988, 1047, 1319, 1047))]; add(engine(S('n48') - S('n47')), S('n47'), .30); add(boom(3.0, 54, 21, .7), W('n47', 'Black', .7), .6); add(buzz(S('n49') - S('n48'), 50), S('n48'), .03)
k = S('n48') + 1
while k < W('n48', 'not', .45): add(tick(), k, .34); k += .5
add(boom(2.8, 58, 22, .6), E('n48') - .3, .5); add(engine(S('n50') - S('n49')), S('n49'), .40); add(murmur(S('n50') - S('n49')), S('n49'), .07); add(boom(3.2, 52, 20, .7), E('n49') - .2, .6)
for q, f in (('One:', .40), ('Two:', .60), ('Three:', .80)): add(boom(1.2, 90, 38, 0.3), word_at('n50', q, f), 0.35)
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
mix = v * 1.0 + music * 0.9 + sfx * 0.55 * (1 - 0.42 * np.clip(venv / 0.08, 0, 1))      # effects step back under a voice
mix = np.tanh(mix * 1.1) / np.tanh(1.1)
mix = mix / np.max(np.abs(mix)) * 0.95
fade = np.minimum(1, (N - np.arange(N)) / (0.8 * SR))
sf.write('audio/mix.wav', (mix * fade).astype(np.float32), SR)

# 9:16 parts use the same mix: since E6 the vertical camera has no cuts inside a scene, so there is no drum tick to match
sf.write('audio/mix_v.wav', (mix * fade).astype(np.float32), SR)
print('mix', round(N / SR, 2), 's')
