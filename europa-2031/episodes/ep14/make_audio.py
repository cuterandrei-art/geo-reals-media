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


T_PILL = word_at('n3', 'puts', 0.70)
T_LET = word_at('n8', 'will', 0.62)
T_MSG = word_at('n29', 'Then', 0.32)
T_STOP = word_at('n30', 'stop', 0.93)
T_OPENT = word_at('n33', 'opens', 0.70) + 0.4
T_LAST = word_at('n43', 'Leave', 0.28)
T_ENV = word_at('n45', 'opens', 0.90)
T_CARD = word_at('n46', 'card', 0.62)
T_MID = word_at('n49', 'midnight', 0.12)
T_BOAT = word_at('n51', 'boat', 0.72)
T_GM = word_at('n53', 'slowly', 0.70)
T_BALLET = word_at('n54', 'ballet', 0.80)
CARDS = [x for x in TL['lines'] if x['kind'] in ('card', 'chapter')]


def lowpass(x, fc):
    f = np.fft.rfft(x); fr = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(f / (1 + (fr / fc) ** 4), len(x))


def env_steps(points):
    """piecewise-linear envelope from (time, value) points"""
    ts, vs = zip(*points)
    return np.interp(t, ts, vs)


# ---- drone bed (intensity follows escalation)
pts = [(0, .4), (S('c0a'), .6), (S('c0b'), .7), (S('title') - 0.1, .9), (S('title'), 0.0), (S('n1'), .5), (S('n2'), .25), (S('n3'), .35), (T_PILL, .15), (S('hu1'), .15), (S('n4'), .4), (S('n5'), .5),
       (S('n6'), .25), (S('n7'), .2), (S('n8'), .4), (T_LET, .15), (S('n9'), .3), (S('n10'), .5), (S('n11'), .6), (S('n12'), .45), (S('n13'), .3), (S('n14'), .5), (S('n15'), .6),
       (S('n16'), .3), (S('n17'), .4), (S('n18'), .45), (S('n19'), .15), (S('gm1'), .1), (S('n20'), .1), (S('n21'), .4), (S('n22'), .5), (S('n23'), .3), (S('n24'), .55), (S('n25'), .35), (S('n26'), .6),
       (S('n27'), .55), (S('n28'), .7), (S('n29'), .5), (T_MSG, .85), (S('n30'), .8), (T_STOP, .35), (S('n31'), .3), (S('es1'), .2), (S('n32'), .6), (S('n33'), .75), (T_OPENT, .1), (S('le1'), .05), (S('n34'), .3), (E('n34'), .5),
       (S('n35'), .3), (S('n36'), .6), (S('n37'), .35), (S('n38'), .3), (S('n39'), .3), (S('n40'), .12), (S('n41'), .1), (S('n42'), .45), (word_at('n42', 'eleven', 0.80), .75), (S('n43'), .85), (T_LAST - 0.1, .1), (T_LAST, .8), (S('tv1a'), .5), (S('n44'), .25),
       (S('n45'), .3), (T_ENV, .5), (S('n46'), .4), (S('n47'), .55), (S('n48'), .4), (S('n49'), .2), (T_MID, .9), (S('n50'), .6), (S('ru1'), .3),
       (S('n51'), .4), (S('n52'), .55), (S('n53'), .65), (T_GM, .1), (S('gm2'), 0.03), (E('gm2') + .5, .05), (S('n54'), .3), (T_BALLET - .3, .1), (S('n55'), .15), (S('n56'), .4), (TOTAL - 1.5, .5), (TOTAL, 0)]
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
pad_env = env_steps([(0, .3), (S('c0b'), .7), (S('title') - 0.2, .7), (S('title'), 0), (S('n5'), 0), (S('n5') + 1, .4), (E('n5'), 0), (S('n10'), 0), (S('n11'), .5), (S('n12'), .2), (S('n14'), .4), (S('n16'), 0), (S('n17'), .3), (S('n19'), 0), (S('n25'), 0), (S('n26'), .5), (E('n26'), 0),
                     (S('n28'), .3), (T_MSG, .8), (S('n30'), .6), (T_STOP, 0), (S('n32'), .5), (S('n33'), .7), (T_OPENT, 0), (S('n34') + 3, 0), (E('n34'), .4), (S('n35'), 0), (S('n42'), 0), (S('n43'), .7), (T_LAST - 0.1, 0), (T_LAST + .1, .7), (S('n44'), 0), (S('n47'), 0), (S('n48'), .4), (S('n49'), .1), (T_MID, .9), (S('n50'), .5), (S('ru1'), 0), (S('n52'), 0), (S('n53'), .5), (T_GM, 0), (S('n56'), 0), (S('n56') + 1, .2), (TOTAL, 0)])
pad = sum(np.sign(np.sin(2 * np.pi * f * t)) * a for f, a in [(110, .5), (116.5, .35), (164.8, .3), (174.6, .2)])
bed += lowpass(pad, 900) * 0.05 * pad_env

# ---- clock pulse: from the cold open to the last department
pulse = np.zeros(N)
k = S('c0a')
while k < T_MID - 0.5:
    if not any(x['start'] - 0.2 <= k <= x['start'] + x['dur'] for x in TL['lines'] if x['kind'] in ('card', 'chapter')):
        for off, amp in [(0, 1.0), (0.22, 0.6)]:
            i0 = int((k + off) * SR); n = int(0.25 * SR)
            if i0 + n < N:
                tt = np.arange(n) / SR
                pulse[i0:i0 + n] += amp * np.sin(2 * np.pi * (60 - 25 * tt) * tt) * np.exp(-tt * 18)
    k += 1.0 - 0.2 * min(1, (k - S('c0a')) / (T_MID - S('c0a')))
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


# cold open
add(murmur(S('c0b') - S('c0a') + .5), S('c0a'), 0.10); add(boom(2.6, 70, 26, 0.5), word_at('c0a', 'three', 0.65), 0.45); add(paperfx(1.0), word_at('c0b', 'opens', 0.45) - 0.2, 0.25); add(boom(2.6, 66, 25, 0.5), E('c0b') - 0.5, 0.45)
# 1 seven votes, the pills
[add(tick(), word_at('n1', 'Seven', 0.72) - 0.2 + 0.13 * q, 0.5) for q in range(6)]; add(boom(2.4, 70, 26, 0.5), word_at('n1', 'Hungary', 0.88), 0.5); add(wheels(E('n2') - S('n2')), S('n2'), 0.16); add(bell(1500, 0.7), S('n2') + 0.3, 0.05); add(bell(1500, 0.7), S('n2') + 0.5, 0.05)
for q, g in ((0.33, 0.5), (0.62, 0.25), (0.78, 0.12)): add(bell(2300, 0.25), T_PILL + q, 0.16 * g); add(boom(0.3, 200, 120, 0.2), T_PILL + q, 0.35 * g)
add(paperfx(0.8), word_at('n4', 'Article', 0.28) - 0.2, 0.2); add(boom(1.8, 80, 30, 0.4), S('n5') + 0.8, 0.5)
# 2 the letter
add(wind(S('n7') - S('n6'), 380), S('n6'), 0.14); add(boom(2.2, 72, 27, 0.5), word_at('n6', 'Two', 0.72), 0.45); add(river(S('n8') - S('n7') + 1), S('n7'), 0.22); add(horn(98, 1.8), S('n7') + 0.5, 0.09)
k = S('n8')
while k < T_LET - 0.3: add(tick(), k, 0.25); k += 1.0
add(bell(660, 1.6), T_LET, 0.10); add(boom(2.4, 70, 26, 0.5), T_LET, 0.45)
# 3 the bombs
for q in range(4): add(keyturn(), word_at('n10', 'Four', 0.42) + 0.18 * q - 0.3, 0.16)
add(buzz(E('n11') - S('n10'), 50), S('n10'), 0.05); add(boom(2.4, 66, 25, 0.5), S('n11') + 0.4, 0.45); add(boom(2.8, 62, 24, 0.5), word_at('n12', 'nineteen', 0.5), 0.5); add(scrape(1.6), word_at('n13', 'signed', 0.45), 0.10); add(rail(max(2.0, S('n14') - word_at('n13', 'last', 0.68))), word_at('n13', 'last', 0.68), 0.30); add(boom(2.6, 64, 24, 0.6), word_at('n14', 'happened', 0.35), 0.5); add(boom(2.0, 72, 28, 0.4), word_at('n14', 'Budapest', 0.92), 0.45)
# 4 forty envelopes
add(phonebuzz(), S('n16') + 1.0, 0.16); add(wheels(S('n18') - S('n16')), S('n16'), 0.17); [add(tick(), word_at('n17', 'forty', 0.18) + 0.07 * q, 0.25) for q in range(12)]
k = S('n18') - 0.1
while k < S('n19') - 1.0: add(doorbell(), k, 0.045); add(paperfx(0.4), k + 0.9, 0.18); k += 2.9
add(engine(4.5), word_at('n19', 'tanks', 0.68) - 0.8, 0.26); k = S('n19')
while k < S('ch5') - 0.3: add(tick(), k, 0.13); k += 1.0
[add(bell(1900 + 160 * (q % 3), 0.35), word_at('n20', 'wash', 0.75) + 0.3 + 0.42 * q, 0.05) for q in range(5)]; add(river(2.4), word_at('n20', 'wash', 0.75), 0.12)
# 5 the money
k = word_at('n22', 'thirty-nine', 0.22)
while k < E('n22'): add(bell(1760, 0.18), k, 0.035); k += 0.16 + 0.2 * rng.random()
add(boom(2.4, 70, 26, 0.5), word_at('n22', 'thirty-nine', 0.22), 0.45); add(murmur(S('n24') - S('n23')), S('n23'), 0.10); add(boom(1.8, 80, 30, 0.4), word_at('n23', 'asking', 0.7), 0.4)
[add(tick(), S('n24') + 0.4 + 0.33 * q, 0.22) for q in range(int((word_at('n24', 'wins', 0.55) - S('n24')) / 0.33))]; add(boom(2.4, 72, 27, 0.4), word_at('n24', 'wins', 0.55), 0.5); add(keyturn(), word_at('n25', 'fine', 0.62) - 0.4, 0.22); add(boom(3.0, 60, 23, 0.6), word_at('n26', 'goes', 0.8), 0.5)
# 6 the convoy and the bridge
add(engine(T_STOP - S('n27') + 0.6), S('n27'), 0.34); [add(phonebuzz(), T_MSG + 0.05 + 0.42 * q + 0.1 * rng.random(), 0.10 + 0.02 * q) for q in range(9)]; add(boom(2.6, 66, 25, 0.5), T_MSG, 0.5); add(murmur(S('n33') - S('n30')), S('n30'), 0.15); add(bark(), S('n30') + 4.6, 0.14); add(bark(520), S('n30') + 4.9, 0.12); add(whoosh(1.6), T_STOP - 0.6, 0.3); add(river(S('ch7') - S('n30')), S('n30'), 0.16)
add(baby(), word_at('n32', 'baby', 0.28) + 0.2, 0.05); k = S('n32')
while k < T_OPENT - 0.4: add(tick(), k, 0.3); k += 0.8
add(boom(0.6, 140, 70, 0.8), word_at('n33', 'climbs', 0.5), 0.4); add(keyturn(), T_OPENT - 0.5, 0.5); add(whoosh(1.2), T_OPENT, 0.35); add(boom(3.2, 56, 22, 0.5), T_OPENT + 0.5, 0.6); add(murmur(S('ch7') - S('n34')), S('n34'), 0.07); add(boom(2.0, 72, 27, 0.4), word_at('n34', 'lied', 0.45), 0.4)
# 7 Quebec
add(concert(E('n36') - S('n35'), 294, 5), S('n35'), 0.022)
for q, f in (('ahead', .1), ('no', .2), ('again', .33)): add(boom(1.0, 100, 42, 0.3), word_at('n36', q, f), 0.32)
add(boom(2.4, 70, 26, 0.5), word_at('n36', 'fifty-four', 0.68), 0.5); [add(tick(), word_at('n37', 'eighty-six', 0.06) + 0.08 * q, 0.3) for q in range(14)]; add(boom(2.0, 74, 28, 0.4), word_at('n38', 'How', 0.70), 0.4); add(bell(660, 1.4), word_at('n39', 'Seventy-five', 0.65), 0.08)
# 8 voting day, the count
add(wheels(word_at('n41', 'One', 0.38) - S('n40')), S('n40'), 0.16); add(bell(1500, 0.6), S('n41') + 0.2, 0.05); [add(paperfx(0.35), word_at('n41', 'One', 0.38) + 0.5 + 1.7 * q, 0.14) for q in range(3)]
k = S('n42') + 0.2
while k < T_LAST - 0.5: add(tick(), k, 0.38); k += max(0.22, 0.62 - 0.4 * (k - S('n42')) / (T_LAST - S('n42')))
add(boom(3.4, 58, 22, 0.7), T_LAST, 0.75); add(boom(2.0, 74, 28, 0.4), word_at('n43', 'Three', 0.62), 0.45); add(murmur(S('ch9') - S('n44')), S('n44'), 0.2); add(concert(max(2.0, word_at('n44', 'other', 0.45) - S('n44') + 0.8), 330, 9), S('n44'), 0.04)
for q in range(8): add(crackle(1.2), S('n44') + 0.2 + 0.5 * q, 0.10 if S('n44') + 0.5 * q < word_at('n44', 'other', 0.45) else 0.03)
# 9 the envelope, the photographs
k = S('n45')
while k < S('n49'): add(tick(), k, 0.16); k += 1.0
add(paperfx(1.0), T_ENV - 0.1, 0.32); add(paperfx(0.6), S('n46') + 0.4, 0.25); add(paperfx(0.4), T_CARD - 0.1, 0.25); add(boom(3.0, 58, 22, 0.6), E('n46') - 0.45, 0.65); a_ = word_at('n47', 'Forty', 0.12); [add(tick(), a_ + 0.09 * q, 0.22) for q in range(int(max(0, word_at('n47', 'hundred', 0.62) - a_) / 0.09))]; add(boom(2.4, 66, 25, 0.5), word_at('n48', 'silent', 0.45), 0.4)
add(bell(262, 3.0), T_MID - 0.1, 0.12); add(boom(3.0, 58, 22, 0.6), T_MID, 0.55)
for j in range(24): add(camclick(), T_MID - 0.15 + 4.5 * (1 - (1 - j / 24) ** 0.55), 0.20)
add(boom(2.6, 64, 24, 0.5), word_at('n50', 'found', 0.25), 0.45); add(boom(3.0, 58, 22, 0.6), word_at('n50', 'doubt', 0.7), 0.6)
# 10 the river, the swans
add(boom(1.6, 90, 36, 0.4), word_at('n51', 'stops', 0.38), 0.45); add(paperfx(1.2), word_at('n51', 'folds', 0.6), 0.25); add(boom(0.4, 170, 100, 0.2), T_BOAT + 0.35, 0.25); add(murmur(T_GM - S('n52') + 0.8), S('n52'), 0.26); add(choir(max(3.0, T_GM - S('n52')), 196, 4), S('n52'), 0.03); add(river(S('n54') - S('n52')), S('n52'), 0.14)
add(boom(2.2, 66, 25, 0.4), word_at('n54', 'stops', 0.2), 0.4); add(static(0.3), T_BALLET - 0.35, 0.2); add(harp(S('n56') + 1.5 - T_BALLET), T_BALLET - 0.25, 0.16)
for q in (('1982', .45), ('1984', .55), ('1985', .65)): add(bell(196, 2.0), word_at('n55', *q), 0.10)
add(boom(3.2, 54, 21, 0.6), E('n55') - 0.3, 0.6)
for q, f in (('One:', .42), ('Two:', .62), ('Three:', .82)): add(boom(1.2, 90, 38, 0.3), word_at('n56', q, f), 0.35)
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
