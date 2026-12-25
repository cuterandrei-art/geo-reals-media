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
W_ = word_at
for _l in open('top18.py'):                 # the moments of the scenes
    if _l.startswith('T_') and ' = ' in _l: exec(_l)
CARDS = [x for x in TL['lines'] if x['kind'] in ('card', 'chapter')]


def lowpass(x, fc):
    f = np.fft.rfft(x); fr = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(f / (1 + (fr / fc) ** 4), len(x))


def env_steps(points):
    """piecewise-linear envelope from (time, value) points"""
    ts, vs = zip(*points)
    return np.interp(t, ts, vs)


# ---- drone bed (intensity follows escalation)
pts = [(0, .12), (S('c0a'), .2), (S('c0b'), .25), (T_NOB, .85), (T_MIC0, .5), (S('c0d'), .6), (S('title') - 0.1, .9), (S('title'), 0.0), (S('n1'), .7), (S('n2'), .55), (T_SIL, .2), (S('n3'), .3), (S('md1'), .3), (E('md1'), .7), (S('n4'), .4), (T_LAUGH + .5, .15), (T_FIND, .45), (S('n5'), .35), (E('n5'), .3),
       (S('n6'), .25), (S('n7'), .15), (S('n8'), .4), (T_JULY, .3), (S('n9'), .2), (E('n9'), .5), (S('n10'), .5), (S('n11'), .2), (S('n12'), .12), (S('n13'), .35), (T_MSG, .7), (S('se1'), .3), (S('n14'), .5), (T_CMD, .7), (E('km1'), .9), (S('n15'), .5), (T_STOPW, .7), (S('fr1'), .3), (E('fr1'), .8),
       (S('n16'), .35), (S('n17'), .45), (S('n18'), .5), (E('n18'), .95), (S('n19'), .5), (T_29, .25), (E('n19'), .6), (S('n20'), .5), (T_STORY, .15), (T_MIC, .3), (S('se2'), .1), (S('n22'), .25), (S('n23'), .4), (T_150, .7), (S('n24'), .5), (T_SEM, .6), (S('n25'), .4), (T_DOOR, .2), (S('n26'), .6), (T_KEY3 - 1.4, .9), (T_KEY3, .05), (E('n26') + .7, .5),
       (S('n27'), .35), (S('n28'), .45), (T_WHISP, .1), (S('n29'), .08), (S('n30'), .1), (E('n30'), .3), (S('n31'), .02), (T_WHITE, 0), (T_WHITE + 2.5, .15), (S('n32'), .2), (S('n33'), .3), (T_FAR, .1), (S('se3'), .05), (E('se3'), .1), (S('n34'), .4), (T_VID, .12), (S('n35'), .1), (T_BED, .3), (S('n36'), .08), (T_SECOND, .2), (S('ne1'), .2), (E('ne1'), .5), (S('n37'), .5), (S('n38'), .7), (E('n38'), .9),
       (S('n39'), .15), (S('n40'), .3), (S('n41'), .5), (S('n42'), .4), (E('n42'), .7), (S('n43'), .15), (T_CALLS, .3), (S('n44'), .3), (T_OPEN, .5), (S('n45'), .06), (T_ONEQ, .2), (S('ro1'), .2), (S('n46'), .4), (T_SCALE, .1), (T_SCALE + 1.6, .7), (S('n47'), .7), (T_HUM, .25), (S('nl1'), .5), (S('n48'), .9), (T_MIH, .6), (S('n49'), .15), (T_BLACK, 0), (T_BANG + 2, 0), (S('tv1a'), .5), (S('n50'), .5), (S('n51'), .5), (T_NBODY, .15), (S('n52'), .5), (E('n52'), .85), (S('n53'), .45), (S('end'), .6), (TOTAL, 0)]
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
pad_env = env_steps([(0, 0), (T_NOB, 0), (S('c0d'), .7), (S('title') - .2, .7), (S('title'), 0), (S('n3'), 0), (E('md1'), .5), (S('n4'), 0), (T_CMD, 0), (E('km1'), .7), (S('n15'), 0), (T_STOPW, .5), (E('fr1'), .3), (S('n16'), 0), (T_CHAIN, 0), (E('n18'), .9), (T_29, 0), (S('n23'), 0), (T_150, .5), (S('n24'), 0), (S('n26'), .2), (T_KEY3 - 1, .9), (T_KEY3, 0), (S('n27'), .2), (T_WHISP, 0), (S('n37'), 0), (E('n38'), .7), (S('n39'), 0), (S('n41'), .2), (E('n42'), .5), (S('n43'), 0), (T_SCALE + 1.4, 0), (S('n47'), .5), (S('nl1'), .7), (S('n48'), .8), (S('n49'), 0), (S('n50'), .3), (S('n51'), .2), (S('n52'), .3), (E('n52'), .8), (S('n53'), 0), (TOTAL, 0)])
pad = sum(np.sign(np.sin(2 * np.pi * f * t)) * a for f, a in [(110, .5), (116.5, .35), (164.8, .3), (174.6, .2)])
bed += lowpass(pad, 900) * 0.05 * pad_env

# ---- clock pulse: from the cold open to the last department
pulse = np.zeros(N)
k = S('c0b')
while k < S('n53') - 0.5:
    if not (T_WHISP < k < S('n33') or T_FAR < k < S('n34') or T_VID < k < S('n37') or S('n45') < k < T_SCALE + 1.5 or T_MIH < k < S('n50') or T_KEY3 < k < S('n27') or S('n11') < k < S('n13')) and not any(x['start'] - 0.2 <= k <= x['start'] + x['dur'] for x in TL['lines'] if x['kind'] in ('card', 'chapter')):
        for off, amp in [(0, 1.0), (0.22, 0.6)]:
            i0 = int((k + off) * SR); n = int(0.25 * SR)
            if i0 + n < N:
                tt = np.arange(n) / SR
                pulse[i0:i0 + n] += amp * np.sin(2 * np.pi * (60 - 25 * tt) * tt) * np.exp(-tt * 18)
    k += 1.0 - 0.2 * min(1, (k - S('c0a')) / (S('n53') - S('c0a')))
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


MEL = [0, 4, 7, 4, 9, 7, 4, None, 2, 5, 9, 5, 7, None, None, None, 4, 7, 12, 11, 9, 5, 2, None, 7, 4, 2, -1, 0, None, None, None]      # an original little tune


def box(d, start=0.0, step=.235, det=0.0, far=0.0):          # the ice cream truck: a music box through an old loudspeaker
    n = int(d * SR); o = np.zeros(n); r = np.random.default_rng(5); k = -(start % (step * 32)); i = 0
    while k < d - .02:
        m = MEL[i % 32]
        if k >= 0:
            for f0, g, dl in (() if m is None else ((523.25 * 2 ** (m / 12), 1.0, 0), (1046.5 * 2 ** (m / 12), .35, .004))) + (((261.6 * 2 ** ((0, 5, 7, 0)[(i // 8) % 4] / 12), .55, 0),) if i % 4 == 0 else ()):
                f = f0 * 2 ** (det * (r.random() - .5) / 12); i0 = int((k + dl) * SR); m_ = min(int(1.1 * SR), n - i0); q = np.arange(max(0, m_)) / SR; o[i0:i0 + len(q)] += g * (np.sin(2 * np.pi * f * q) + .45 * np.sin(2 * np.pi * f * 2.76 * q) * np.exp(-q * 9) + .25 * np.sin(2 * np.pi * f * 5.4 * q) * np.exp(-q * 22)) * np.exp(-q * 4.6)
        k += step * (1 + det * .22 * (r.random() - .3)); i += 1
    o = lowpass(o, 3600 - 2700 * far); o = np.tanh(o * 1.3) / 1.3; tt = np.arange(n) / SR; return o * np.minimum(1, tt / .03)


def run_(a, b, g):                                           # many boots on a dirt road
    k = a
    while k < b: add(boom(.10, 170 + 60 * rng.random(), 90, 1.2), k, g * (.5 + .5 * rng.random())); k += .045 + .05 * rng.random()


def cricket(d):
    n = int(d * SR); tt = np.arange(n) / SR; return np.sin(2 * np.pi * 4300 * tt) * (np.sin(2 * np.pi * 23 * tt) > .2) * ((tt % 1.1) < .55) * np.minimum(1, tt / .4) * np.minimum(1, (d - tt).clip(0) / .4)


def fadein(x, a, b):                                          # gain ramp for one sound
    return x * np.linspace(a, b, len(x))


def skid(a, b, g=.16):                                       # a crowd of snowmobiles
    d = b - a
    if d <= .1: return
    n = int(d * SR); tt = np.arange(n) / SR; o = np.zeros(n)
    for i, f in enumerate((92, 104, 121, 137)): q = f * (1 + .10 * np.sin(2 * np.pi * (.21 + .07 * i) * tt + i)); o += lowpass(np.sign(np.sin(2 * np.pi * np.cumsum(q) / SR)), 900) * (.6 + .4 * np.sin(2 * np.pi * (.15 + .05 * i) * tt + 2 * i))
    add((o * .35 + lowpass(rng.normal(0, 1, n), 1200) * .5) * np.minimum(1, tt / .5) * np.minimum(1, (d - tt).clip(0) / .6), a, g)


def alarm18(d):                                              # port sirens, low
    return lowpass(siren(d), 1500)


def growl(d=.5, f=120):                                      # a small bear
    n = int(d * SR); tt = np.arange(n) / SR; ph = 2 * np.pi * np.cumsum(f * (1 + .25 * np.sin(np.pi * tt / d))) / SR; return lowpass(np.sign(np.sin(ph)) * (.6 + .4 * np.sin(2 * np.pi * 27 * tt)), 700) * np.sin(np.pi * tt / d)


def laugh(a, b, g=.10): add(murmur(max(.6, b - a)), a, g); [add(bark(260 + 60 * (q % 4)), a + .17 * q + .04 * rng.random(), g * .20) for q in range(int((b - a) / .17))]


# cold open: the loudspeaker, the snowmobiles, silence, the bomb
add(static(.3), .02, .16); add(wind(S('title') - S('c0a'), 520), S('c0a'), .10); skid(S('c0a') - .2, S('c0b') - .1); add(growl(.6, 100), W_('c0a', 'bears', .95), .05); add(boom(3.2, 56, 22, .7), W_('c0b', 'nuclear', .5), .6); add(buzz(S('c0d') - T_MIC0, 50), T_MIC0, .03); skid(S('c0d') - .1, S('title') - .4, .12)
# 1 ten against ten
add(wind(S('n2') - S('n1'), 420), S('n1'), .10); add(boom(3.4, 58, 22, .8), S('n1') + .5, .5); [add(boom(.35, 180, 90, .4), W_('n1', 'ten', .55) - .3 + .08 * q, .14) for q in range(10)]
[add(bell(523 * 2 ** (([0, 2, 4, 7, 9][q % 5] + 12 * (q // 5)) / 12), .5), T_VOTE + .16 * q, .06) for q in range(10)]; [add(boom(.4, 150, 70, .5), T_NO + .16 * q, .18) for q in range(10)]; [add(tick(), T_SIL + .3 + .5 * q, .34) for q in range(5)]
add(wind(S('n4') - S('n3'), 340), S('n3'), .06); add(boom(2.6, 60, 23, .5), E('md1') + .02, .5); laugh(T_LAUGH, T_LAUGH + 1.1); add(paperfx(.9), T_FIND, .2); [add(ping(), T_FIND + .12 * q, .025) for q in range(10)]; add(bell(784, 1.6), T_FIND + 2.2, .07); add(wind(S('ch2') - S('n5'), 560), S('n5'), .16)
# 2 the cook and the bear
add(wind(S('ch3') - S('n6'), 480), S('n6'), .11); [add(tick(), W_('n6', 'code', .8) + .11 * q, .10) for q in range(14) if q % 5]; add(growl(.9, 88), T_BEARM + .5, .10); add(shot(), T_BEARM + 1.1, .28); add(murmur(T_JULY - T_BEARM - 1.9), T_BEARM + 1.9, .09); [add(bell(2300 + 160 * (q % 3), .3), T_BEARM + 2.4 + .8 * q, .035) for q in range(9) if T_BEARM + 2.4 + .8 * q < S('n8')]; add(bell(988, 1.2), T_VEG + .3, .06); add(boom(1.8, 84, 34, .5), S('n8') + .3, .4)
add(engine(S('n9') - T_JULY), T_JULY, .34); add(crack(), T_WHEEL, .34); add(boom(1.2, 110, 50, .9), T_WHEEL + .05, .5); add(boom(.5, 150, 80, .6), T_WHEEL + .75, .22); add(growl(.8, 96), W_('n9', 'bear', .8), .07); add(boom(2.4, 66, 25, .5), E('n9') - .2, .5)
# 3 one move a day
add(buzz(S('n11') - S('n10'), 50), S('n10'), .03); [add(lockclick(), S('n10') + .6 + .3 * q, .12) for q in range(3)]; add(static(.4), S('n11') + .3, .06); [add(ping(), S('n11') + 1.2 + 1.7 * q, .02) for q in range(4)]; [add(boom(.12, 420, 260, .5), T_CHESS + .6 + 1.3 * q, .30) for q in range(4)]
add(wind(S('n13') - S('n12'), 420), S('n12'), .09); [add(scrape(.35), S('n12') + 1.2 + .8 * q, .12) for q in range(5)]; add(static(.35), T_MSG - .35, .12); add(buzz(S('se1') - T_MSG, 60), T_MSG, .03); add(static(.25), S('se1') - .3, .10); add(static(.2), E('se1') + .05, .08); steps(S('n14') + .8, T_CMD, .27, .16); add(boom(.5, 150, 70, .8), T_CMD, .3); add(lockclick(), T_CMD + 1.2, .25); add(boom(2.8, 58, 22, .6), T_MNO + .1, .55); add(lockclick(), E('km1') + .1, .3)
# 4 the same word
for tm, f in ((S('n15') + .3, .10), (T_WA, .07), (T_BE, .07)): add(oldring(.9), tm, f)
add(oldring(.9) , S('n15') + .55, .06); add(boom(2.6, 60, 23, .5), T_STOPW + .1, .55); add(boom(2.4, 64, 25, .5), E('cn1') + .02, .4); add(boom(3.0, 54, 21, .7), E('fr1') + .1, .6)
# 5 the game
add(murmur(S('n17') - S('n16')), S('n16'), .08); [add(boom(.10, 380, 240, .5), S('n16') + 1.0 + 1.1 * q, .18) for q in range(9) if S('n16') + 1.0 + 1.1 * q < S('n17')]; [add(boom(1.4, 110, 44, .8), T_FIRE + .35 * q, .34) for q in range(3)]
_d = E('n18') - T_CHAIN; [add(boom(1.5, 104 - 3 * q, 36, .9), T_CHAIN + _d * (1 - .80 ** q) / (1 - .80 ** 16), .20 + .02 * q) for q in range(16)]; add(boom(4.4, 60, 18, 1.0), T_HALF, .7); add(wind(T_29 - T_HALF, 600), T_HALF, .12); add(boom(.5, 200, 90, .9), T_29 - .2, .34); add(paperfx(.8), T_29 + .7, .2); add(boom(2.8, 58, 22, .6), T_TWICE + .1, .5)
# 6 three little bears
add(wind(T_STORY - S('n20'), 420), S('n20'), .10); [add(tick(), S('n20') + .5 * q, .26) for q in range(40) if S('n20') + .5 * q < T_STORY]; add(wind(T_MIC - T_STORY, 520), T_STORY, .10); add(growl(.8, 96), T_STORY + .5, .07); add(lockclick(), T_MIC + .1, .3); add(static(.4), S('se2') - .45, .16); add(static(.2), E('se2') + .05, .1); run_(S('n22') + .2, T_RIDE, .10); skid(T_RIDE - .3, S('n23') + .3, .17); add(bark(420), W_('n22', 'sausage', .8), .04)
add(buzz(S('n24') - S('n23'), 47), S('n23'), .025); [add(ping(), S('n23') + .8 + .22 * q, .022) for q in range(int((T_148 + .6 - S('n23') - .8) / .22))]; add(boom(2.6, 60, 23, .5), T_150 + .2, .5); [add(tick(), S('n24') + .5 * q, .24) for q in range(60) if S('n24') + .5 * q < E('n24')]; add(boom(.4, 140, 70, .7), T_SEM, .25); add(boom(.7, 130, 60, .9), T_DOOR - .1, .35); skid(T_DOOR, T_DOOR + 1.6, .12); add(bell(784, 1.6), T_DOOR + 1.8, .08)
k = S('n26') + .3
while k < T_KEY3 - 1.2: add(tick(), k, .30); k += .5
for q in (T_KEY1, T_KEY2, T_KEY3): add(keyturn(), q, .5)
add(boom(4.0, 50, 18, .8), T_KEY3 + .15, .9)
# 7 nine twelve
add(wind(T_WHITE - S('n27'), 520), S('n27'), .16); add(murmur(S('n28') - S('n27')), S('n27'), .05); [add(tick(), S('n28') + .5 * q, .26) for q in range(20) if S('n28') + .5 * q < T_WHISP - .3]; add(growl(1.0, 90), T_BEAR + .5, .09); [add(growl(.35, 230 + 30 * q), T_BEAR + 1.5 + .55 * q, .05) for q in range(3)]; run_(T_TURN, T_TURN + 1.1, .05)
add(np.sin(2 * np.pi * 3150 * np.arange(int(2.6 * SR)) / SR) * np.hanning(int(2.6 * SR)), T_WHITE - .1, .035); add(boom(5.2, 62, 17, 1.1), T_WHITE + 1.6, 1.1); add(quake(5.0), T_WHITE + 1.7, .45); add(wind(S('n33') - T_WHITE - 2, 700), T_WHITE + 2.0, .26); [add(growl(.3, 220 + 40 * q), T_RUN + .2 + .25 * q, .04) for q in range(4)]; run_(T_RUN, T_COL2, .05)
add(static(.5), S('n33') + .6, .05); [add(tick(), S('n33') + 1.0 + .5 * q, .24) for q in range(20) if S('n33') + 1.0 + .5 * q < T_FAR - .2]; add(static(.7), T_FAR, .10); [add(ping(), T_FAR + .5 + .4 * q, .035) for q in range(4)]; add(static(.25), S('se3') - .3, .10); add(boom(.14, 420, 250, .5), T_KNIGHT + .9, .5); add(bell(523, 2.0), E('se3') + .1, .08); add(bell(784, 2.0), E('se3') + .3, .07)
# 8 nine quiet days
add(sting0(), S('n34') + .1, .08); [add(phonebuzz(), T_VID + .1 + .8 * q, .035) for q in range(3)]; [add(bell(1300 + 120 * (q % 4), .25), T_VID + .5 + .37 * q, .03) for q in range(12) if T_VID + .5 + .37 * q < S('n35')]; add(murmur(T_BED - T_PARIS), T_PARIS, .09); [add(bark(2100 + 260 * (q % 3)), T_PARIS + .4 + .83 * q, .012) for q in range(8) if T_PARIS + .4 + .83 * q < T_BED]; add(box(T_BED - T_PARIS, 0, far=.8), T_PARIS, .05); add(cricket(S('n36') - T_BED), T_BED, .010)
add(river(T_NTV - S('n36')), S('n36'), .04); [add(bell(2100, .25), S('n36') + 1.0 + 1.1 * q, .04) for q in range(3)]; add(meow(), S('n36') + 2.6, .06); add(sting0(), T_NTV + .1, .07); add(box(T_SECOND - T_NTV, 0), T_NTV + .1, .09); add(boom(2.8, 58, 22, .6), E('ne1') + .1, .6); add(boom(.4, 200, 110, .7), S('n37') + .5, .22); add(river(S('n38') - T_FLASHB), T_FLASHB, .10); add(engine(3.6), T_FLASHB, .22); add(horn(98, 2.4), T_FLASHB + .8, .07); add(boom(1.0, 120, 55, .9), T_FLASHB + 3.9, .35); add(river(S('ch9') - S('n38')), S('n38'), .10); add(engine(S('ch9') - S('n38')), S('n38'), .14); add(boom(3.4, 50, 20, .7), E('n38') - .1, .7)
# 9 a letter about a boat
add(river(T_PAGE - S('n39')), S('n39'), .08); [add(bark(2300), S('n39') + .8 + 1.9 * q, .012) for q in range(4)]; add(scrape(1.6), W_('n39', 'writes', .6), .16); [add(boom(.05, 900, 500, 1.2), T_PAGE + .4 + .13 * q + .05 * rng.random(), .16) for q in range(int((S('n41') - T_PAGE - .6) / .13))]; [add(boom(.05, 900, 500, 1.2), T_QUOTE + .3 + .085 * q, .18) for q in range(64) if T_QUOTE + .3 + .085 * q < E('n41')]; add(boom(2.8, 58, 22, .6), W_('n41', 'port,', .55), .5); add(river(S('ch10') - T_BOAT), T_BOAT, .12); add(engine(S('ch10') - T_BOAT), T_BOAT, .12); add(horn(82, 3.0), T_BOAT + 1.6, .09); add(boom(3.0, 54, 21, .7), E('n42') - .1, .6)
# 10 the scale
add(river(T_CALLS - S('n43')), S('n43'), .09); add(horn(98, 2.2), S('n43') + .7, .06); [add(bark(1900 + 200 * (q % 3)), S('n43') + 1.0 + 1.6 * q, .012) for q in range(5)]; add(phonebuzz(), T_CALLS + .1, .06); add(phonebuzz(), T_CALLS + .9, .06); add(lockclick(), S('n44') + .3, .2); run_(T_FOUND, T_FOUND + 1.4, .05); add(engine(T_LAUGH2 - T_FOUND), T_FOUND, .10); add(boom(.7, 130, 70, .7), T_OPEN + .5, .35); [add(bell(1200 + 180 * q, .5), W_('n44', 'Vanilla', .88) + .4 * q, .06) for q in range(3)]; laugh(T_LAUGH2, T_BACK, .13); [add(tick(), T_ONEQ + .5 * q, .30) for q in range(8) if T_ONEQ + .5 * q < S('ro1') - .2]; add(boom(2.2, 70, 26, .5), E('ro1') + .05, .45)
add(engine(1.8), S('n46') + .2, .16); [add(tick(), T_SCALE + .055 * q, .20) for q in range(28)]; add(boom(3.0, 54, 21, .7), T_SCALE + 1.6, .75); add(scrape(1.0), T_WALL, .25); add(boom(1.0, 120, 50, .9), T_WALL + 1.0, .35); add(buzz(S('nl1') - T_WALL - 1.0 + 1.0, 62), T_WALL + 1.0, .09); add(buzz(S('nl1') - T_HUM + .5, 93), T_HUM - .2, .08)
add(alarm18(S('n49') - S('nl1') + 1.2), S('nl1') - .3, .075); run_(S('n48'), T_COUNT, .12); run_(T_COUNT, S('n49'), .04); add(murmur(T_COUNT - S('n48')), S('n48'), .14); add(engine(T_COUNT - S('n48') + 1), S('n48') + 1, .2); add(horn(98, 2.0), S('n48') + 2.2, .06)
k = T_COUNT + .2
while k < T_BLACK: add(tick(), k, .26); k += .36 if k < S('n49') else .62
add(static(.35), T_BLACK - .05, .20); add(np.sin(2 * np.pi * 3150 * np.arange(int(2.2 * SR)) / SR) * np.hanning(int(2.2 * SR)), T_BANG - .1, .03); add(boom(5.2, 58, 16, 1.1), T_BANG + .5, 1.15); add(quake(4.6), T_BANG + .6, .5)
add(wind(S('n51') - S('n50'), 480), S('n50'), .14); add(boom(3.0, 54, 21, .6), T_FOURK + .1, .5); add(sting0(), S('n51') + .1, .07); add(boom(2.0, 74, 30, .5), S('n52') + .2, .35); [add(bell(392 * 2 ** (q / 12), .6), T_NATO + .4 + .3 * q, .05) for q in (0, 4, 7)]; [add(oldring(1.1), T_RING + .1 + 2.4 * q, .12) for q in range(4) if T_RING + .1 + 2.4 * q < S('n53') + 1]
for q, f in (('One:', .40), ('Two:', .60), ('Three:', .80)): add(boom(1.2, 90, 38, 0.3), word_at('n53', q, f), 0.35)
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
