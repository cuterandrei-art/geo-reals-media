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
for _l in open('top17.py'):                 # the moments of the scenes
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
pts = [(0, .15), (S('c0a'), .22), (S('c0b'), .35), (W_('c0b', 'Because', .6), .85), (S('c0d'), .6), (S('title') - 0.1, .9), (S('title'), 0.0), (S('n1'), .6), (S('n2'), .5), (S('ru1'), .7), (S('n3'), .15), (S('n4'), .12), (S('n5'), .4), (E('n5'), .8),
       (S('n6'), .35), (S('n7'), .3), (T_THICK, .5), (S('n8'), .35), (T_TANKS, .6), (S('n9'), .5), (E('n9'), .3), (S('n10'), .3), (S('n11'), .85), (S('n12'), .5), (T_DARK, .7), (S('n13'), .3), (S('n14'), .55), (E('n14'), .8), (S('fr1'), .5),
       (S('n15'), .3), (S('n16'), .4), (T_NIGHT, .15), (S('n17'), .25), (E('n17'), .4), (S('n18'), .75), (S('n19'), .4), (S('n20'), .8), (S('n21'), .6), (T_CLK - .5, .15), (T_CLK + .8, .03), (S('n22'), .15), (S('n23'), .35), (S('pl1'), .6), (E('pl1'), .7),
       (S('n24'), .3), (S('n25'), .15), (S('n26'), .3), (T_EMPTY - .4, .03), (T_EMPTY + .7, .5), (S('n27'), .5), (E('n27'), .8), (S('n28'), .6), (S('n29'), .3), (T_ONLY, .3), (E('n29'), .85), (S('n30'), .4), (S('n31'), .6), (S('n32'), .5), (T_FWD, .7), (S('n33'), .15), (S('n34'), .5),
       (S('n35'), .4), (T_SAT, .8), (S('n36'), .6), (S('n37'), .3), (S('n38'), .5), (T_MUS, .12), (S('ne1'), .25), (S('n39'), .4), (S('n40'), .5), (T_LASTC, .6), (S('n41'), .25), (S('n42'), .12), (S('n43'), .1), (T_STOP, 0), (T_WHITE + 1, 0), (T_WHITE + 2, .3), (S('n45'), .3), (S('tv1a'), .6), (S('n46'), .5), (S('ru2'), .8), (E('ru2'), .85),
       (S('n47'), .15), (S('n48'), .12), (S('n49'), .15), (S('n50'), .5), (T_KEYS, .7), (S('n51'), .75), (S('n52'), .5), (E('n52'), .7), (S('n53'), .3), (S('n54'), .45), (S('end'), .6), (TOTAL, 0)]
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
pad_env = env_steps([(0, 0), (W_('c0b', 'Because', .6), 0), (S('c0d'), .7), (S('title') - 0.2, .7), (S('title'), 0), (S('n5'), 0), (E('n5'), .5), (S('n6'), 0), (S('n11'), 0), (T_HIT + 1, .6), (S('n12'), .2), (S('n14'), 0), (S('n18'), .3), (S('n19'), 0), (S('pl1'), 0), (E('pl1'), .6), (S('n24'), 0), (T_EMPTY, 0), (E('n26'), .5), (E('n27'), .7), (S('n29'), 0), (T_ONLY, .2), (E('n29'), .7), (S('n30'), 0), (T_SAT, .3), (S('n36'), .5), (S('n37'), 0), (S('n43'), 0), (T_WHITE + 2, 0), (S('ru2'), .5), (E('ru2'), .7), (S('n47'), 0), (T_KEYS, .2), (E('n51'), .6), (E('n52'), .6), (S('n54'), 0), (TOTAL, 0)])
pad = sum(np.sign(np.sin(2 * np.pi * f * t)) * a for f, a in [(110, .5), (116.5, .35), (164.8, .3), (174.6, .2)])
bed += lowpass(pad, 900) * 0.05 * pad_env

# ---- clock pulse: from the cold open to the last department
pulse = np.zeros(N)
k = S('c0b')
while k < S('n54') - 0.5:
    if not (S('n42') < k < S('n45') or S('n47') - .2 < k < S('n50') or T_DANCE < k < S('n23') or T_NIGHT < k < S('n17')) and not any(x['start'] - 0.2 <= k <= x['start'] + x['dur'] for x in TL['lines'] if x['kind'] in ('card', 'chapter')):
        for off, amp in [(0, 1.0), (0.22, 0.6)]:
            i0 = int((k + off) * SR); n = int(0.25 * SR)
            if i0 + n < N:
                tt = np.arange(n) / SR
                pulse[i0:i0 + n] += amp * np.sin(2 * np.pi * (60 - 25 * tt) * tt) * np.exp(-tt * 18)
    k += 1.0 - 0.2 * min(1, (k - S('c0a')) / (S('n54') - S('c0a')))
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


# cold open: the song and the boots
d_ = W_('c0b', 'Because', .6) - .2; add(box(S('c0b') - .1), 0.02, .22); run_(.1, S('c0b') - .2, .11); add(crackle(), S('c0b') + .1, .25); add(murmur(1.8), S('c0b'), .10); q_ = W_('c0b', 'Now', .28) - .2; add(box(d_ - q_, q_), q_, .20); run_(q_, d_, .11); add(boom(3.2, 56, 22, .7), W_('c0b', 'nuclear', .75), .6); add(engine(3.5), W_('c0b', 'Because', .6), .3); run_(S('c0d'), S('title') - .5, .10); add(box(S('title') - S('c0d') - .3, S('c0d')), S('c0d'), .10)
# 1 the wrong truck
add(engine(S('n2') - S('n1')), S('n1'), .30); add(murmur(S('n2') - W_('n1', 'army', .72)), W_('n1', 'army', .72), .06); add(sting0(), S('n2') + .1, .09); add(boom(1.6, 90, 40, .5), T_PIC, .4); add(boom(2.6, 60, 23, .5), E('ru1') - .1, .45); add(box(S('n4') - S('n3') + .6, 0), S('n3') + .1, .13); [add(bark(2100 + 260 * (q % 3)), S('n3') + .6 + .83 * q, .014) for q in range(8)]; add(boom(.7, 130, 70, .7), S('n4') + .5, .3); [add(bell(1200 + 180 * q, .5), T_COP + .55 * q, .06) for q in range(4)]; add(paperfx(.8), S('n5') + .3, .16); add(boom(3.0, 54, 21, .7), T_WANT + .4, .6)
# 2 the red pencil
add(wind(S('n7') - S('n6'), 380), S('n6'), .07); [add(tick(), S('n6') + 1 + .5 * q, .16) for q in range(20) if S('n6') + 1 + .5 * q < S('n7')]; add(paperfx(.8), W_('n6', 'paper', .5) - .3, .2); add(scrape(2.4), T_PEN, .26); add(scrape(1.4), T_THICK, .34); add(boom(2.2, 70, 26, .5), T_THICK + .7, .45); add(engine(S('n9') - T_TANKS), T_TANKS, .38); add(shot(), W_('n8', 'dies', .85) - .1, .22); add(engine(3.2), T_CROSS, .3); add(murmur(3.2), T_CROSS, .06); add(scrape(.5), E('n9') - .5, .2)
# 3 the same date
add(paperfx(.9), T_FLIP, .34); add(boom(2.4, 64, 25, .5), T_FLIP + .5, .5); [add(whoosh(1.5), T_HIT + .35 * q, .16) for q in range(4)]; [add(boom(2.0, 84, 30, .9), T_HIT + 1.9 + .35 * q, .5) for q in range(4)]; add(engine(S('n12') - T_PLANES), T_PLANES, .40); add(river(S('n13') - S('n12')), S('n12'), .10); [add(boom(.3, 180, 80, .6), T_DARK + .10 * q, .10) for q in range(12)]; add(boom(2.6, 60, 23, .5), T_DARK + 1.3, .5); add(oldring(.9), S('n13') + .5, .05); add(oldring(.9), S('n13') + 1.9, .05); add(lockclick(), W_('n13', 'sorry', .75), .2)
_n0, _n1 = S('n14') + .7, E('n14') - S('n14') - 1.3; [add(bell(523 * 2 ** ([0, 2, 4, 7, 9][q % 5] / 12 + q // 5 * .5), .5), _n0 + q * max(3.0, _n1) / 21, .06) for q in range(21)]; add(boom(2.8, 58, 22, .6), E('fr1') + .02, .5)
# 4 drinking with the enemy
add(river(T_NIGHT - S('n15')), S('n15'), .07); [add(shot(), T_NIGHT - 3.0 + .37 * q + .1 * rng.random(), .12) for q in range(8)]; add(crackle(1.4), T_NIGHT + .3, .06); add(cricket(S('n17') - T_NIGHT), T_NIGHT + .2, .012); [add(bell(2300 + 160 * (q % 3), .35), T_NIGHT + 1.0 + 1.15 * q, .05) for q in range(6) if T_NIGHT + 1.0 + 1.15 * q < S('n17')]; add(murmur(S('n17') - T_NIGHT), T_NIGHT, .09); add(buzz(S('ch5') - S('n17'), 50), S('n17'), .025); add(boom(2.4, 66, 25, .5), W_('n17', 'Fourteen', .68), .4)
# 5 twenty-two hours
add(engine(S('n19') - S('n18')), S('n18'), .34); add(boom(1.6, 90, 40, .4), W_('n18', 'Between', .42), .35); add(cricket(S('n20') - S('n19')), S('n19'), .010); [add(ping(), S('n19') + .8 + 1.9 * q, .035) for q in range(4)]; add(buzz(T_BRID - T_SWARM + 1.5, 118), T_SWARM, .10); add(buzz(T_BRID - T_SWARM, 163), T_SWARM + .4, .07); [add(boom(1.6, 92, 34, .9), T_BRID + .5 + .42 * q, .42) for q in range(6)]; add(wind(T_OLD - S('n21') + .3, 380), S('n21'), .14); add(boom(.8, 130, 60, .8), T_OLD + .3, .3); add(lockclick(), T_CLK, .75); [add(crackle(), S('n22') + .4 + 1.3 * q, .20) for q in range(10) if S('n22') + .4 + 1.3 * q < S('n23')]; add(murmur(S('n23') - S('n22')), S('n22'), .12); add(box(S('n23') - T_DANCE, 0), T_DANCE, .16); add(cricket(S('ch6') - S('n23')), S('n23'), .010); [add(crackle(), S('n23') + .8 + 2.1 * q, .05) for q in range(4)]; add(boom(3.0, 54, 21, .7), E('pl1') - .1, .6)
# 6 box number four
add(wind(S('ch7') - S('n24'), 360), S('n24'), .10); add(cricket(S('n26') - S('n24')), S('n24'), .008); add(bark(480), E('n24') - .5, .12); add(scrape(1.6), W_('n25', 'dog', .38) - .3, .16); add(boom(.9, 140, 70, .8), T_LID, .3); add(boom(3.2, 52, 20, .7), T_EMPTY + .1, .7); steps(S('n27') + .8, E('n27') - .6, .5, .12); add(boom(2.8, 58, 22, .6), W_('n27', 'missile', .92), .55); add(static(.3), S('ko1') - .35, .12); add(static(.25), E('ko1') + .05, .10)
k = S('n28') + 1.4
while k < S('ko1') - .4: add(tick(), k, .30); k += .5
add(crack(), T_CUP + .75, .22); add(phonebuzz(), W_('n29', 'Brussels', .22) - .2, .06); add(boom(3.2, 52, 20, .7), E('n29') - .3, .7)
# 7 watermelon
add(wind(T_BOMB - S('n30'), 420), S('n30'), .09); add(engine(T_BOMB - S('n31') + .4), S('n31') - .2, .22); add(boom(4.6, 70, 20, 1.0), T_BOMB + .5, .8); add(quake(5.0), T_BOMB + .6, .30); add(wind(S('n33') - T_WALL, 700), T_WALL, .26); run_(T_FWD, S('n33') - .2, .10); add(rainy(1.6), S('n33') + .6, .16); add(crack(), W_('n33', 'watermelon', .48), .12); add(scrape(1.3), T_SIGN, .2); add(boom(2.8, 58, 22, .6), E('n34') - .4, .55)
# 8 the little song
add(cricket(T_SAT - S('n35')), S('n35'), .012); add(static(.3), T_SAT, .08); add(engine(T_HAN - T_SAT), T_SAT + .2, .34); add(ping(), T_SAT + .6, .06); add(boom(2.8, 58, 22, .6), T_HAN + .1, .5); add(cricket(S('n37') - S('n36')), S('n36'), .010); add(bell(988, 1.2), T_IDEA + .3, .06); add(buzz(S('n38') - S('n37'), 47), S('n37'), .02); run_(S('n37') + .2, S('n38') - .2, .045); [add(tick(), S('n38') + .5 * q, .26) for q in range(40) if S('n38') + .5 * q < T_MUS - .3]; add(lockclick(), T_MUS, .2); add(box(S('ch9') - T_MUS - .1, 0), T_MUS + .1, .30); run_(S('ne1') + .6, S('ch9') - .1, .12)
# 9 03:12
run_(S('n40'), T_LASTC, .07); add(buzz(T_LASTC - S('n40'), 47), S('n40'), .02); [add(ping(), T_LASTC + .4 + 1.5 * q, .06) for q in range(3)]; add(box(S('n42') - S('n41'), 0), S('n41'), .17); add(engine(S('n42') - T_TURN), T_TURN, .22)
_a, _b, _c = S('n42'), W_('n42', 'smaller', .58, 2), E('n42') + .2; _x = box(T_STOP - _a, _a - S('n41'), far=.35); _t = _a + np.arange(len(_x)) / SR; add(_x * np.interp(_t, [_a, _b, _b + .8, _c, S('n43'), T_STOP - .05, T_STOP], [.8, .06, .06, .5, .9, 1.0, 0]), _a, .30); add(cricket(T_STOP - S('n42')), S('n42'), .006)
add(np.sin(2 * np.pi * 3150 * np.arange(int(2.6 * SR)) / SR) * np.hanning(int(2.6 * SR)), T_WHITE - .1, .035); add(boom(5.2, 62, 17, 1.1), T_WHITE + .9, 1.25); add(quake(5.5), T_WHITE + 1.0, .55); add(wind(4.6, 800), T_WHITE + 1.1, .42)
add(river(S('tv1a') - S('n45')), S('n45'), .10); add(boom(3.6, 48, 18, .6), T_WM + 1.0, .45); add(sting0(), S('n46') + .1, .06); add(lockclick(), T_PHONE, .3); add(boom(3.4, 50, 20, .7), E('ru2') - .1, .7)
# 10 six hours
add(wind(S('n49') - S('n47'), 460), S('n47'), .20); add(boom(1.2, 110, 50, .9), W_('n47', 'door', .3), .3); add(box(S('n49') - T_SONG2 + .5, 0, step=.36, det=.9, far=.25) * np.interp(np.arange(int((S('n49') - T_SONG2 + .5) * SR)) / SR, [0, .8, S('n49') - T_SONG2 - .6, S('n49') - T_SONG2 + .5], [.2, 1, .8, 0]), T_SONG2, .20); add(bell(392, 2.4), T_NOTH + .8, .06); [add(tick(), T_871 + .065 * q, .10) for q in range(40)]; add(boom(3.0, 54, 21, .6), E('n49') - .3, .5)
add(river(T_KEYS - S('n50')), S('n50'), .06); [add(boom(1.8, 84, 30, .5), S('n50') + q, .4) for q in (.3, 1.6)]; add(buzz(S('n52') - T_KEYS, 50), T_KEYS, .03); k = T_KEYS + .3
while k < S('n52') - .2: add(tick(), k, .32); k += .5
add(river(S('n54') - S('n52')), S('n52'), .11); add(horn(98, 2.4), S('n52') + .6, .07); add(engine(3.6), T_LIFT, .22); add(boom(1.0, 120, 55, .9), T_LIFT + 4.4, .4); add(horn(82, 3.2), S('n53') + 1.4, .10); add(boom(3.2, 52, 20, .7), E('n53') + .1, .6)
for q, f in (('One:', .40), ('Two:', .60), ('Three:', .80)): add(boom(1.2, 90, 38, 0.3), word_at('n54', q, f), 0.35)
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
