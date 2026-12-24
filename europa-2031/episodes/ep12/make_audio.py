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


T_STOP = word_at('n53', 'stop', 0.35)
T_ICE = word_at('n51', 'Big', 0.42)
T_LOCK, T_LOCK2 = word_at('n44', 'locks', 0.3), word_at('n44', 'Three', 0.55)
KNOCK = [word_at('n40', 'three', 0.3) + q for q in (0.0, 0.45, 0.90)]
CARDS = [x for x in TL['lines'] if x['kind'] in ('card', 'chapter')]


def lowpass(x, fc):
    f = np.fft.rfft(x); fr = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(f / (1 + (fr / fc) ** 4), len(x))


def env_steps(points):
    """piecewise-linear envelope from (time, value) points"""
    ts, vs = zip(*points)
    return np.interp(t, ts, vs)


# ---- drone bed (intensity follows escalation)
pts = [(0, .6), (S('c0a'), .65), (S('c0b'), .75), (S('title') - 0.1, .85), (S('title'), 0.0), (S('n1'), .35), (S('n3'), .3), (S('n4'), .4), (S('us1'), .2), (S('n5'), .4),
       (S('n6'), .35), (S('n8'), .28), (S('n9'), .45), (S('n10'), .3), (S('n11'), .3), (S('n12'), .55), (S('n13'), .35), (S('n14'), .55), (S('n15'), .2),
       (S('n16'), .45), (S('n18'), .6), (S('n19'), .65), (S('n20'), .35), (S('n21'), .25), (S('n22'), .5), (S('n23'), .22), (S('n25'), .2), (S('n26'), .25), (S('tv1a'), .45), (S('n27'), .18), (S('n28'), .15),
       (S('n29'), .4), (S('n31'), .5), (S('n32'), .2), (S('ma1'), .12), (S('n33'), .4), (S('n34'), .35), (S('n35'), .5), (S('n36'), .6), (S('cl1'), .3), (S('n37'), .4), (S('n39'), .4), (S('ru1'), .6), (S('n40'), .55),
       (S('n41'), .3), (S('n42'), .5), (S('us2'), .35), (S('n43'), .7), (T_LOCK, .9), (S('n45'), .7), (S('n46'), .6), (S('lt1'), .2), (S('n47'), .95), (S('n48'), .55), (S('n49'), .4), (S('av2'), .2), (S('av4'), .08),
       (S('n50'), .12), (S('n51'), .75), (T_ICE, .85), (S('n52'), .8), (S('n53'), .9), (T_STOP, .9), (T_STOP + 0.4, 0.0), (S('n54'), .15), (S('n55'), .2), (S('n57'), .5), (S('n58'), .3), (S('n59'), .55), (S('n60'), .15), (S('n61'), .5),
       (S('n62'), .45), (TOTAL - 1.5, .5), (TOTAL, 0)]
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
pad_env = env_steps([(0, .5), (S('c0b'), .7), (S('title') - 0.2, .7), (S('title'), 0), (S('n12'), 0), (S('n12') + 1, .4), (S('n13'), 0), (S('n18'), 0), (S('n18') + 1, .5), (S('n20'), 0), (S('n35'), 0), (S('n36'), .5), (S('cl1'), 0),
                     (S('ru1'), .5), (S('n41'), 0), (S('n43'), .5), (T_LOCK, .9), (S('n46'), .5), (S('lt1'), 0), (S('n47'), .9), (S('n48'), .3), (S('av2'), 0), (S('n51'), .5), (S('n53'), 1.0), (T_STOP + 0.2, 0), (S('n59'), 0), (S('n59') + 1, .4), (S('n60'), 0), (S('n61'), .3), (S('n62'), .1), (TOTAL, 0)])
pad = sum(np.sign(np.sin(2 * np.pi * f * t)) * a for f, a in [(110, .5), (116.5, .35), (164.8, .3), (174.6, .2)])
bed += lowpass(pad, 900) * 0.05 * pad_env

# ---- clock pulse: from the cold open to the last department
pulse = np.zeros(N)
k = S('c0a')
while k < T_STOP - 0.4:
    if not any(x['start'] - 0.2 <= k <= x['start'] + x['dur'] for x in TL['lines'] if x['kind'] in ('card', 'chapter')):
        for off, amp in [(0, 1.0), (0.22, 0.6)]:
            i0 = int((k + off) * SR); n = int(0.25 * SR)
            if i0 + n < N:
                tt = np.arange(n) / SR
                pulse[i0:i0 + n] += amp * np.sin(2 * np.pi * (60 - 25 * tt) * tt) * np.exp(-tt * 18)
    k += 1.0 - 0.2 * min(1, (k - S('c0a')) / (T_STOP - S('c0a')))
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


add(wind(S('title')), 0.0, 0.28); add(engine(S('title') - S('c0a')), S('c0a'), 0.30); add(boom(2.6, 75, 28, 0.5), word_at('c0a', 'warships', 0.55), 0.5); add(boom(2.4, 70, 26, 0.5), word_at('c0b', 'brother', 0.85), 0.5)
k = S('n1') + 0.6
for q in (0, 0.55, 1.10): add(knock(), k + q, 0.55)
k = word_at('n1', 'ringing', 0.9)
while k < word_at('n3', 'officer', 0.45): add(ring(), k, 0.07); k += 1.7
for q in (0, 0.14, 0.28, 0.42): add(bell(1250, 0.15), word_at('n4', 'dials', 0.35) + q, 0.06)
add(ring(), word_at('n4', 'Washington', 0.6) + 0.1, 0.08); add(boom(2.0, 75, 28, 0.4), S('n5') + 0.1, 0.45)
add(static(0.3), S('n6') + 1.6, 0.2); add(boom(1.8, 80, 30, 0.4), word_at('n6', 'signs', 0.55), 0.4); add(boom(1.4, 90, 38, 0.3), word_at('n7', 'orders', 0.7), 0.35)
add(wind(E('n9') - S('n8') + 0.3), S('n8'), 0.35)
for q in range(9): add(bark(430 + 130 * rng.random()), S('n8') + 0.5 + 0.8 * q + 0.3 * rng.random(), 0.06)
for q in (0.0, 0.35): add(boom(0.5, 160, 60, 1.6), S('n9') + 0.7 + q, 0.30)
for q in range(8): add(bell(1500 + 90 * q, 0.5), word_at('n10', 'gold', 0.62) - 0.4 + 0.09 * q, 0.035)
add(boom(1.8, 80, 30, 0.5), word_at('n10', 'no.', 0.75), 0.5)
add(wind(E('n11') - S('n11')), S('n11'), 0.2); add(buzz(2.4, 60), word_at('n11', 'reactor', 0.8), 0.12)
add(rail(E('n12') - S('n12') + 0.5), S('n12'), 0.30); add(boom(2.6, 65, 25, 0.5), word_at('n12', 'Six', 0.4), 0.45)
for q in range(6): add(crack(), word_at('n13', 'moves', 0.3) + 0.55 * q + 0.2 * rng.random(), 0.16)
t_c = word_at('n14', 'crashes', 0.3); add(buzz(max(1.0, t_c - S('n14') + 0.3), 74), S('n14'), 0.16); add(boom(3.2, 70, 24, 1.0), t_c, 0.75)
k = word_at('n14', 'open', 0.78)
while k < E('n14'): add(static(0.02), k, 0.35); k += 0.05 + 0.16 * rng.random()          # geiger counter
for q in range(2): add(crack(), S('n15') + 0.1 + 0.8 * q, 0.15)
add(boom(2.6, 70, 26, 0.5), word_at('n16', 'military', 0.7), 0.5); add(buzz(E('n17') - S('n17'), 66), S('n17'), 0.10)
for q in range(4): add(tick(), word_at('n18', 'Explosives', 0.45) + 0.35 * q, 0.4)
add(boom(2.6, 65, 25, 0.6), S('n19') + 0.6, 0.5); add(bell(523, 2.2), word_at('n20', 'sign', 0.5), 0.07); add(boom(2.8, 62, 24, 0.5), S('n22') + 0.1, 0.5)
n_ = int(5.5 * SR); add(lowpass(rng.normal(0, 1, n_), 900) * np.sin(np.pi * np.arange(n_) / n_), word_at('n23', 'Fifty-seven', 0.5) - 0.4, 0.42)       # a stadium
add(buzz(1.8, 30), word_at('n25', 'helicopter', 0.3), 0.25); add(horn(131, 1.0), word_at('n25', 'boat', 0.4), 0.06)
for q in range(4): add(bark(450 + 120 * rng.random()), word_at('n25', 'dog', 0.5) + 0.22 * q, 0.07)
add(wind(2.6, 800), word_at('n25', 'storm', 0.85) - 0.6, 0.4)
add(choir(E('n26') - S('n26') + 0.2, 220, 5), S('n26') + 0.8, 0.045)
for q in range(4): add(crackle(), S('n26') + 0.5 + 0.9 * q, 0.16)
add(choir(E('n28') - S('n27'), 247, 8), S('n27'), 0.035)
add(boom(2.2, 72, 27, 0.5), word_at('n29', 'One', 0.4), 0.55)
for q in range(8): add(bell(1500 + 90 * q, 0.5), word_at('n29', 'One', 0.4) + 0.3 + 0.09 * q, 0.03)
add(boom(2.0, 75, 28, 0.5), word_at('n31', 'ninety-nine', 0.85), 0.55)
add(wind(S('ch7') - S('n32'), 380), S('n32'), 0.16)
k = S('n32') + 0.4
while k < S('n33'): add(tick(), k, 0.20); k += 1.0                   # the kitchen clock
add(boom(0.9, 130, 45, 0.9), word_at('n33', 'coat', 0.12) + 0.35, 0.6); add(engine(E('n33') - word_at('n33', 'destroyer', 0.35)), word_at('n33', 'destroyer', 0.35), 0.3)
add(ring(), S('n34') + 0.5, 0.08); add(bell(740, 0.4), word_at('n34', 'picks', 0.6), 0.1)
for q in range(11): add(tick(), word_at('n36', 'Eleven', 0.05) + 0.07 * q, 0.45)
for q in range(10): add(tick(), word_at('n36', 'Ten', 0.35) + 0.07 * q, 0.35)
add(boom(2.4, 70, 26, 0.5), word_at('n36', 'ships', 0.75), 0.5); add(horn(98, 1.8), word_at('n37', 'three', 0.5), 0.10)
add(bell(1047, 1.2), word_at('n39', 'flowers', 0.9), 0.06); add(boom(3.0, 60, 24, 0.6), S('ru1') - 0.1, 0.5)
for q in KNOCK: add(knock(), q, 0.85)
add(wind(E('n42') - S('n41')), S('n41'), 0.25); add(engine(S('n45') - S('n42')), S('n42'), 0.32)
for q in (0.2, 2.0): add(ping(), S('n43') + q, 0.07)
add(locktone(T_LOCK2 - T_LOCK), T_LOCK, 0.035); add(boom(2.6, 68, 25, 0.6), T_LOCK, 0.6); add(locktone(S('n45') - T_LOCK2 + 0.2), T_LOCK2, 0.05); add(boom(2.6, 68, 25, 0.6), T_LOCK2, 0.6)
add(alarm(2.6), S('n45') + 0.1, 0.04); add(boom(2.2, 72, 27, 0.4), word_at('n45', 'west', 0.95), 0.4)
k = S('n46') + 0.3
while k < S('lt1'): add(tick(), k, 0.25); k += 0.5
for w_, f in (('Eight', .05), ('Six', .45), ('Four', .75)): add(boom(2.0, 80, 27, 0.5), word_at('n47', w_, f), 0.6)
add(engine(T_STOP - S("n47") + 0.6), S("n47"), 0.20); add(wind(S('n54') - S('n48'), 420), S('n48'), 0.22); add(static(0.25), S('n48') + 0.1, 0.2)
for q in range(4): add(tick(), S('n50') + 1.2 + 1.0 * q, 0.5)
add(boom(2.6, 65, 25, 0.6), T_ICE, 0.6); add(horn(87, 2.6), S('n52') - 0.2, 0.12)
k = S('n52') + 0.3
while k < S('n53'): add(ping(), k, 0.06); k += 1.6
add(boom(3.4, 52, 21, 0.5), T_STOP + 0.1, 0.55); add(crack(), word_at('n54', 'iceberg', 0.4), 0.12)
add(choir(E('n55') - S('n55') + 0.5, 196, 24), S('n55') + 0.6, 0.05); add(wind(E('n56') - S('n55'), 420), S('n55'), 0.18)
for q in range(3): add(bell(1319, 1.4), S('n55') + 1.4 + 1.2 * q, 0.03)
add(boom(2.8, 60, 24, 0.6), word_at('n57', 'Four', 0.4), 0.5)
for q in range(3): add(bell(1660, 0.18), S('n58') + 1.6 + 0.2 * q, 0.10)
add(engine(E('n59') - word_at('n59', 'leave', 0.3) + 0.4), word_at('n59', 'leave', 0.3), 0.32); add(horn(87, 2.2), E('n59') - 1.6, 0.10)
k = S('n60') + 0.5
while k < S('n61') - 0.3: add(tick(), k, 0.18); k += 1.0
add(boom(3.4, 58, 23, 0.7), word_at('n61', 'Taiwan', 0.96) - 0.05, 0.75)
for w_, f, q in (('One', .55, 2), ('Two', .7, 1), ('Three', .82, 1)): add(boom(1.2, 90, 38, 0.3), word_at('n62', w_, f, q), 0.35)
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
