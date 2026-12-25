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


T_RING = S('n1') + 1.6
T_WR = word_at('n3', 'writes', 0.55)
T_KNOCK = word_at('n7', 'goes', 0.45)
T_BTN = word_at('n9', 'button', 0.35)
T_DOOR = word_at('n9', 'opens', 0.48)
T_PHONE = word_at('n15', 'taken', 0.88)
T_OPENC = word_at('n18', 'red', 0.80)
T_RING2, T_RING3 = S('n24') + 0.4, S('n25') + 0.2
T_SAT = word_at('n33', 'Saturday', 0.92)
T_POST = E('pv2') + 0.15
T_SHELL = word_at('n37', 'shell', 0.72)
T_BELLS = E('n43') + 0.1
T_CEASE = word_at('n44', 'stops', 0.45)
T_FIRE = word_at('n45', 'fires', 0.22)
T_NOANS = word_at('n49', 'does', 0.5)
T_OTHER = word_at('n50', 'other', 0.36)
T_OFF = S('lv1') - 0.5
CARDS = [x for x in TL['lines'] if x['kind'] in ('card', 'chapter')]


def lowpass(x, fc):
    f = np.fft.rfft(x); fr = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(f / (1 + (fr / fc) ** 4), len(x))


def env_steps(points):
    """piecewise-linear envelope from (time, value) points"""
    ts, vs = zip(*points)
    return np.interp(t, ts, vs)


# ---- drone bed (intensity follows escalation)
pts = [(0, .3), (S('c0a'), .25), (S('c0b') - .2, .3), (S('c0b'), .7), (S('c0c'), .85), (S('title') - 0.1, .9), (S('title'), 0.0), (S('n1'), .3), (T_RING, .35), (S('n2'), .5), (S('n3'), .4), (S('n4'), .6), (S('n5'), .25),
       (S('n6'), .3), (T_KNOCK, .6), (S('n8'), .4), (S('n9'), .6), (T_DOOR, .8), (S('n10'), .4), (S('n11'), .55), (S('n14'), .7), (S('n15'), .3), (T_PHONE, .5), (S('n16'), .6), (S('ru1'), .3), (S('n17'), .7),
       (S('n18'), .4), (S('n19'), .35), (word_at('n19', 'nobody', .75), .6), (S('n20'), .85), (word_at('n20', 'falls', .5), .2), (S('n21'), .45), (S('n22'), .7), (S('n23'), .4), (S('ca1'), .25), (S('n24'), .4), (S('n25'), .5), (S('n25b'), .7), (S('tv1a'), .5), (S('n26'), .55), (E('n26'), .8),
       (S('n27'), .5), (S('n28'), .6), (E('n28'), .25), (S('n29'), .55), (E('n29'), .8), (S('n30'), .35), (S('n30b'), .65), (S('n31'), .25), (S('n32'), .4), (E('n32'), .7), (S('n33'), .5), (T_SAT, .9), (S('n34'), .3), (S('so1'), .15), (S('pv2'), .05), (T_POST, .5), (S('n35'), .8), (S('n35b'), .6), (S('n36'), .75),
       (S('n37'), .5), (T_SHELL, .8), (S('n38'), .25), (S('n39'), .2), (S('n40'), .7), (S('n41'), .85), (S('n42'), .6), (S('n43'), .3), (T_BELLS, .05), (S('n44'), .05), (T_FIRE - .1, .1), (T_FIRE, .9), (E('n45'), .1), (S('so2'), 0.03), (S('n46'), .1), (E('n46'), .1),
       (S('n47'), .4), (S('ru2'), .3), (S('n48'), .5), (S('n49'), .1), (E('n49'), .8), (S('n50'), .5), (T_OFF, .4), (T_OFF + .4, 0.0), (E('lv1') + .3, .0), (S('n51'), .7), (S('n52'), .4), (TOTAL - 1.5, .5), (TOTAL, 0)]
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
pad_env = env_steps([(0, 0), (S('c0b'), 0), (S('c0c'), .7), (S('title') - 0.2, .7), (S('title'), 0), (S('n2'), 0), (S('n4'), .5), (S('n5'), 0), (T_KNOCK, .4), (S('n8'), 0), (T_BTN, .4), (T_DOOR, .6), (S('n10'), 0), (S('n12'), .2), (S('n14'), .5), (S('n15'), 0), (S('n16'), .4), (S('n18'), 0), (S('n20'), .5), (word_at('n20', 'falls', .5), 0), (S('n22'), .4), (E('n22'), 0),
                     (S('n25b'), .5), (S('tv1a'), 0), (S('n26'), .2), (E('n26'), .6), (S('n27'), 0), (S('n29'), .2), (E('n29'), .7), (S('n30'), 0), (S('n30b'), .5), (S('n31'), 0), (S('n33'), .3), (T_SAT, .8), (S('n34'), 0), (S('n35'), .3), (S('n36'), .6), (S('n37'), 0), (S('n40'), .5), (S('n41'), .7), (S('n43'), 0), (T_FIRE, .7), (S('so2'), 0), (S('n49'), 0), (E('n49'), .8), (S('n50'), .2), (T_OFF, 0), (S('n51'), .7), (S('n52'), .2), (TOTAL, 0)])
pad = sum(np.sign(np.sin(2 * np.pi * f * t)) * a for f, a in [(110, .5), (116.5, .35), (164.8, .3), (174.6, .2)])
bed += lowpass(pad, 900) * 0.05 * pad_env

# ---- clock pulse: from the cold open to the last department
pulse = np.zeros(N)
k = S('c0b')
while k < T_BELLS - 0.5:
    if not any(x['start'] - 0.2 <= k <= x['start'] + x['dur'] for x in TL['lines'] if x['kind'] in ('card', 'chapter')):
        for off, amp in [(0, 1.0), (0.22, 0.6)]:
            i0 = int((k + off) * SR); n = int(0.25 * SR)
            if i0 + n < N:
                tt = np.arange(n) / SR
                pulse[i0:i0 + n] += amp * np.sin(2 * np.pi * (60 - 25 * tt) * tt) * np.exp(-tt * 18)
    k += 1.0 - 0.2 * min(1, (k - S('c0a')) / (T_FIRE - S('c0a')))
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


# cold open: the clock, the ballet, the book
clocktick(0.1, S('c0a'), .35); add(tbell(98), 0.05, 0.16); add(harp(S('c0b') - S('c0a') + .8), S('c0a') - .1, 0.17); add(boom(2.6, 66, 25, 0.5), word_at('c0a', 'dead', .95), 0.5); add(paperfx(.9), word_at('c0b', 'opens', .45) - .3, .25); add(boom(2.8, 60, 23, .6), word_at('c0b', 'dead', .8), .55); add(scrape(1.0), word_at('c0c', 'signed', .5) - .1, .10)
# 1 the call
clocktick(S('n1'), S('n4'), .22); k = T_RING
while k < S('n2') - .25: add(oldring(min(.95, S('n2') - .2 - k)), k, .075); k += 1.5
add(keyturn(), S('n2') - .35, .12); add(scrape(1.5), T_WR - .2, .12); add(boom(1.8, 80, 30, .4), T_WR + 1.0, .4); add(engine(S('n5') - S('n4')), S('n4'), .22); add(wind(S('n5') - S('n4'), 300), S('n4'), .10); add(murmur(S('ch2') - S('n5')), S('n5'), .09)
# 2 Stalin's door, the button
k = S('n6') + 1.5
while k < T_KNOCK: add(tick(), k, .30); k += max(.09, .34 - .02 * (k - S('n6')))
add(keyturn(), T_KNOCK - .3, .32); add(boom(2.6, 62, 24, .6), T_KNOCK + .5, .55); add(tbell(131, 4), S('n8') + .4, .10); add(buzz(1.2, 130), T_BTN, .10); add(boom(1.0, 160, 60, .8), T_DOOR, .55); [add(boom(.2, 190, 90, .8), T_DOOR + .4 + .27 * q, .28) for q in range(8)]; add(boom(2.4, 66, 25, .5), word_at('n9', 'Beria', .85), .45); add(engine(3.0), word_at('n10', 'tanks', .9) - 1.6, .22)
# 3 three men
for q in ('n12', 'n13', 'n14'): add(boom(1.6, 84, 32, .4), S(q), .45); add(keyturn(), S(q) - .25, .12)
add(buzz(S('n15') - S('n11'), 50), S('n11'), .035); [add(bark(1900 + 300 * (q % 3)), S('n15') + .5 + .73 * q, .02) for q in range(9)]; add(wind(S('n16') - S('n15'), 420), S('n15'), .08); add(static(.25), T_PHONE, .18); add(boom(1.8, 78, 30, .4), T_PHONE + .1, .4); add(boom(2.6, 64, 24, .5), word_at('n17', 'three', .7), .5)
# 4 the briefcases
[add(keyturn(), word_at('n18', q, f) - .4, .20) for q, f in (('president', .35), ('minister', .45), ('chief', .6))]; [add(bell(1900 + 120 * q, .2), T_OPENC + .1 * q, .05) for q in range(6)]; add(torp(max(2, word_at('n19', 'Norway', .4) + 2 - word_at('n19', 'rocket', .3))), word_at('n19', 'rocket', .3), .06); [add(ping(), S('n19') + 2 + 2.4 * q, .07) for q in range(4)]
k = S('n20') + .3
while k < word_at('n20', 'falls', .5) - .1: add(tick(), k, .42); k += .5
add(whoosh(1.4), word_at('n20', 'falls', .5), .25); add(river(2.6), word_at('n20', 'falls', .5) + .3, .20); add(static(.3), word_at('n21', 'phones', .6), .2); add(river(S('n22') - S('n21')), S('n21'), .12); add(engine(4.0), word_at('n21', 'briefcase', .75), .16); [add(tick(), S('n22') + .6 + .06 * q, .16) for q in range(36)]; add(boom(3.0, 58, 22, .6), word_at('n22', 'Seventy-three', .3), .55)
# 5 three calls
for a_, b_ in ((S('n23') + 3.0, S('ca1') - .5), (T_RING2, S('ca2') - .5), (T_RING3, S('ca3') - .5)):
    k = a_
    while k < b_ - .2: add(oldring(min(1.05, b_ - k)), k, .085); k += 1.6
[add(keyturn(), S(q) - .45, .10) for q in ('ca1', 'ca2', 'ca3')]; add(boom(2.8, 60, 23, .6), E('ca3') + .1, .5); [add(phonebuzz(), S('n25b') + .4 + .8 * q, .06) for q in range(6)]; add(buzz(S('ch6') - S('n26'), 50), S('n26'), .03); add(boom(2.4, 66, 25, .5), word_at('n26', 'Whose', .85), .5)
# 6 the march
add(engine(S('n30') - S('n27')), S('n27'), .30); add(whoosh(1.6), word_at('n28', 'turn', .7), .25); add(boom(2.6, 62, 24, .5), word_at('n29', 'nuclear', .9), .55); add(keyturn(), word_at('n30', 'closed', .45), .45); add(boom(1.6, 90, 34, .9), word_at('n30', 'closed', .45) + .4, .4); add(boom(2.8, 58, 23, .6), S('n30b') + .5, .5)
# 7 the book
add(harp(2.7, 5), S('n31'), .12); add(static(.3), S('n31') + 2.5, .16); add(bell(392, 2.5), S('n31') + 2.8, .09); add(paperfx(1.4), word_at('n32', 'opens', .25) - .2, .25); [add(paperfx(.35), word_at('n32', 'turns', .35) + .3 * q, .16) for q in range(3)]; add(boom(2.0, 74, 28, .4), word_at('n32', '3:31', .5), .45); add(boom(2.0, 70, 26, .4), word_at('n32', '3:40', .8), .45); add(scrape(.9), T_SAT - .2, .10); add(boom(3.4, 54, 21, .7), T_SAT + .25, .7)
clocktick(S('n34'), T_POST, .20); add(camclick(), T_POST, .5); add(whoosh(.8), T_POST + .1, .2); k = S('n35') + .3
while k < E('n35') - 1: add(phonebuzz() if rng.random() < .4 else bell(1500 + 500 * rng.random(), .25), k, .045); k += max(.10, .5 - .1 * (k - S('n35')))
add(murmur(S('n35b') - S('n35') - .3), S('n35') + 1, .12); add(boom(2.8, 60, 23, .6), word_at('n35', 'dead', .75), .55); add(boom(1.6, 88, 36, .5), S('n35b') + .3, .4); add(boom(2.8, 58, 22, .6), E('n36') - .3, .5)
# 8 the clock in 1917
[add(shot(), S('n37') + 1.8 + 6 * rng.random(), .10) for q in range(12)]; add(whoosh(.7, rev=True), T_SHELL - .7, .35); add(boom(3.2, 80, 24, 1.0), T_SHELL, .8); add(tbell(98, 4), T_SHELL + .15, .22); add(wind(S('n39') - S('n38'), 420), S('n38'), .12); clocktick(word_at('n38', 'pendulum', .7), S('n39') + .3, .32); [add(tbell(f, 4.5), S('n39') + .5 + .62 * q, .11) for q, f in enumerate((196, 247, 220, 165, 196, 294, 247, 196))]
# 9 the bells
add(engine(S('n42') - S('n40')), S('n40'), .36); k = S('n41') + .6
while k < S('n43'): add(shot(), k, .11 + .06 * rng.random()); k += .12 + .42 * rng.random()
add(murmur(S('n43') - S('n41')), S('n41'), .12); clocktick(S('n43'), T_BELLS - .5, .25); add(keyturn(), T_BELLS - .55, .45); k = S('n43')
while k < T_CEASE - .2: add(shot(), k, .035); k += .25 + .5 * rng.random()
for q in range(9):
    k = T_BELLS + .15 + 1.15 * q
    if k < T_FIRE - .3: add(tbell((104, 104, 139)[q % 3], 5.5), k, .42 if k < S('n44') - .1 else .22); [add(tbell(f, 2.8), k + .25 + .27 * o, .12 if k < S('n44') - .1 else .06) for o, f in enumerate(((311, 262, 233), (262, 208, 233), (349, 311, 262))[q % 3])]
add(boom(3.6, 100, 24, 1.3), T_FIRE, 1.0); add(boom(3.0, 70, 22, 1.0), T_FIRE + .25, .8); add(tbell(87, 5), T_FIRE + .3, .30); [add(boom(.3, 260, 120, .9), T_FIRE + .7 + 1.6 * rng.random(), .14) for q in range(10)]; add(wind(S('ch10') - S('so2') + .5, 260), S('so2') - .4, .14); [add(boom(.12, 420, 260, .9), S('so2') + .3 + .9 * q, .08) for q in range(5)]
# 10 no answer
add(wind(S('n48') - S('n47'), 360), S('n47'), .12); add(engine(S('n48') - S('n47')), S('n47'), .12); [add(boom(.2, 170, 90, .7), word_at('n47', 'general', .85) - .6 + .55 * q, .30) for q in range(6)]; a_, b_ = word_at('n48', 'One', .55), S('n49') - .4; [add(bell(990 + 30 * q, .45), a_ + (b_ - a_) * q / 12, .075) for q in range(12)]; add(boom(3.4, 52, 20, .7), T_NOANS, .65); add(static(.8), T_NOANS + .3, .05); add(gen(T_OFF - S('n50')), S('n50'), .10); add(rainy(0.1), S('n50'), 0.0); add(boom(.9, 60, 26, .4), T_OFF, .35); [add(ping(), E('lv1') + .2 + 1.1 * q, .035) for q in range(2)]; add(boom(3.4, 52, 20, .7), word_at('n51', 'order', .75), .65)
for q, f in (('One:', .40), ('Two:', .62), ('Three:', .84)): add(boom(1.2, 90, 38, 0.3), word_at('n52', q, f), 0.35)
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
