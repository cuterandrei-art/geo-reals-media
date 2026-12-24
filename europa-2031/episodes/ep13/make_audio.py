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


T_CUTS = [word_at('n11', 'cut,', 0.45), word_at('n11', 'six', 0.52)]
T_TEST = word_at('n20', 'jumps', 0.38)
T_HALT = word_at('n25', 'stops', 0.92)
T_DARK = word_at('n26', 'dark', 0.52)
T_VALVE = word_at('n31', 'valve', 0.25)
T_TUBE = word_at('n43', 'door', 0.80)
T_FLASH = E('n45') + 1.0
T_DOME = word_at('n46', 'white', 0.14)
T_KEYS = [word_at('n50', 'turns', 0.08), word_at('n50', 'turns', 0.40, 2), word_at('n51', 'turns', 0.4)]
T_ANSW = word_at('n52', 'white', 0.22)
T_NZ = word_at('n53', 'jumps', 0.12)
CARDS = [x for x in TL['lines'] if x['kind'] in ('card', 'chapter')]


def lowpass(x, fc):
    f = np.fft.rfft(x); fr = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(f / (1 + (fr / fc) ** 4), len(x))


def env_steps(points):
    """piecewise-linear envelope from (time, value) points"""
    ts, vs = zip(*points)
    return np.interp(t, ts, vs)


# ---- drone bed (intensity follows escalation)
pts = [(0, .5), (S('c0a'), .6), (S('c0b'), .8), (S('title') - 0.1, .9), (S('title'), 0.0), (S('n1'), .25), (S('n2'), .45), (S('cn1'), .35), (S('n3'), .4), (S('n4'), .3), (S('n5'), .35),
       (S('n6'), .25), (S('n7'), .55), (S('n8'), .65), (S('n9'), .4), (S('n10'), .2), (S('n11'), .3), (S('n12'), .25), (S('n13'), .5), (S('n14'), .55), (S('n15'), .3),
       (S('n16'), .3), (S('n17'), .4), (S('tv1a'), .5), (S('n18'), .65), (S('n19'), .8), (S('n20'), .3), (T_TEST - 0.1, .3), (T_TEST + 0.2, .9), (S('n21'), .7), (S('n22'), .35), (S('n23'), .3), (S('n24'), .5), (S('cn2'), .3), (S('n25'), .7), (T_HALT, .3),
       (S('n26'), .5), (T_DARK, .5), (T_DARK + 0.6, .1), (S('n27'), .2), (S('n28'), .25), (S('n29'), .6), (word_at('n29', 'aside', 0.95), .15), (S('n30'), .3), (S('n31'), .2), (word_at('n31', 'ocean', 0.82), .45),
       (S('n32'), .15), (S('n33'), .15), (S('ro1'), .1), (S('n35'), .4), (S('n36'), .6), (S('n37'), .75), (S('n38'), .5), (S('n39'), .65), (S('n40'), .3), (S('n41'), .45), (S('n42'), .6),
       (S('n43'), .5), (T_TUBE, .7), (S('il2'), .75), (S('n44'), .6), (S('n45'), .3), (E('n45'), .15), (T_FLASH - 0.05, .1), (T_FLASH, 0), (S('n46'), 0), (S('n46') + 3, .3), (S('ru1'), .3), (S('n47'), .6),
       (S('n48'), .35), (S('n49'), .5), (S('n50'), .5), (S('lt1'), .15), (S('le1'), .05), (S('n51'), .1), (E('n51'), .4), (S('n52'), .5), (T_ANSW, 0), (T_ANSW + 3, .3), (S('n53'), .5), (T_NZ, .9), (S('n54'), .5), (S('n55'), .15), (S('ro2'), 0.03), (E('ro2') + 0.6, .05), (S('n56'), .4), (TOTAL - 1.5, .5), (TOTAL, 0)]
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
pad_env = env_steps([(0, .5), (S('c0b'), .7), (S('title') - 0.2, .7), (S('title'), 0), (S('n8'), 0), (S('n8') + 1, .5), (S('n9'), .2), (S('n10'), 0), (S('n13'), 0), (S('n14'), .4), (S('n15'), 0), (S('n18'), 0), (S('n19'), .6), (S('n20'), 0), (T_TEST, 0), (T_TEST + 0.3, .8), (S('n22'), 0), (S('n24'), .3), (S('n25'), .6), (T_HALT, 0),
                     (S('n29'), 0), (S('n29') + 1, .4), (word_at('n29', 'aside', 0.95), 0), (S('n36'), 0), (S('n37'), .6), (S('n38'), 0), (S('n39'), .5), (S('n40'), 0), (S('n42'), .4), (S('n43'), .3), (S('il2'), .9), (S('n45'), .2), (E('n45'), 0), (S('n47'), 0), (S('n47') + 1, .4), (S('n48'), 0), (S('n50'), .3), (S('lt1'), 0), (S('n51'), 0), (E('n51'), .5), (T_ANSW - 0.1, .8), (T_ANSW, 0), (T_NZ, 0), (T_NZ + 0.3, .9), (S('n55'), 0), (S('n56'), .2), (TOTAL, 0)])
pad = sum(np.sign(np.sin(2 * np.pi * f * t)) * a for f, a in [(110, .5), (116.5, .35), (164.8, .3), (174.6, .2)])
bed += lowpass(pad, 900) * 0.05 * pad_env

# ---- clock pulse: from the cold open to the last department
pulse = np.zeros(N)
k = S('c0a')
while k < T_FLASH - 3.0:
    if not any(x['start'] - 0.2 <= k <= x['start'] + x['dur'] for x in TL['lines'] if x['kind'] in ('card', 'chapter')):
        for off, amp in [(0, 1.0), (0.22, 0.6)]:
            i0 = int((k + off) * SR); n = int(0.25 * SR)
            if i0 + n < N:
                tt = np.arange(n) / SR
                pulse[i0:i0 + n] += amp * np.sin(2 * np.pi * (60 - 25 * tt) * tt) * np.exp(-tt * 18)
    k += 1.0 - 0.2 * min(1, (k - S('c0a')) / (T_FLASH - S('c0a')))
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


# cold open
add(deep(S('title')), 0.0, 0.35); add(torp(S('title') - E('open')), E('open'), 0.16); [add(ping(), 0.2 + 2.4 * q, 0.07) for q in range(3)]; add(boom(2.6, 70, 26, 0.5), word_at('c0a', 'worst', 0.85), 0.45); add(boom(2.4, 70, 26, 0.5), word_at('c0b', 'American', 0.5), 0.45)
# 1 the line of ships
add(river(S('cn1') - S('n1')), S('n1'), 0.14); add(horn(98, 1.8), word_at('n1', 'today,', 0.85), 0.10); add(boom(2.2, 72, 27, 0.5), word_at('n2', 'line', 0.3), 0.45); add(engine(E('n2') - S('n2')), S('n2'), 0.2); add(tick(), word_at('n3', 'three', 0.85), 0.5)
add(buzz(E('n5') - S('n4') + 0.4, 50), S('n4'), 0.05); [add(tick(), word_at('n4', 'tanks', 0.65) + 0.14 * q, 0.35) for q in range(11)]; add(boom(1.8, 80, 30, 0.4), word_at('n5', 'Eleven', 0.95), 0.5)
# 2 the shells
for q in range(26):
    k = word_at('n7', 'fire', 0.35) + 0.9 + 0.36 * q * (0.8 + 0.4 * rng.random())
    if k < S('n8') - 0.2: add(boom(1.0, 110, 42, 1.1), k, 0.10 + 0.10 * rng.random())
add(boom(2.8, 62, 24, 0.6), word_at('n8', 'nuclear', 0.3), 0.55); add(boom(2.2, 70, 27, 0.4), word_at('n8', 'Shanghai', 0.95), 0.5); add(bell(660, 1.4), word_at('n9', 'not', 0.12), 0.08)
def clang():
    n = int(0.9 * SR); tt = np.arange(n) / SR; return sum(np.sin(2 * np.pi * f * tt) * np.exp(-tt * d) for f, d in ((1240, 7), (2130, 9), (3380, 13), (610, 6)))
k = math.pi / 3.6 * math.ceil(S('n10') * 3.6 / math.pi)
while k < word_at('n10', 'four', 0.6): add(clang(), k, 0.045); k += math.pi / 3.6
# 3 cables, ships, chips
for q in T_CUTS: add(static(0.3), q, 0.35); add(boom(1.4, 90, 38, 0.6), q, 0.4)
add(static(E('n12') - S('n12')) * 0.2, S('n12'), 0.12); add(engine(E('n14') - S('n13')), S('n13'), 0.24); add(boom(2.8, 62, 24, 0.5), word_at('n13', 'nothing', 0.88), 0.5); add(boom(2.6, 66, 25, 0.5), word_at('n14', 'closing', 0.7), 0.45)
[add(tick(), word_at('n15', 'ninety', 0.3) - 0.3 + 0.09 * q, 0.22) for q in range(18)]; add(boom(2.0, 75, 28, 0.4), word_at('n15', 'made', 0.93, 2), 0.4)
# 4 power cuts
for q in range(6): add(boom(0.5, 150, 60, 0.9), S('n16') + 0.8 + 0.5 * q, 0.16)
add(wind(E('n17') - S('n16'), 380), S('n16'), 0.14); add(engine(E('n18') - S('n18') + 0.3), S('n18'), 0.32); add(horn(87, 2.2), S('n18') + 0.3, 0.10); add(boom(3.0, 60, 23, 0.6), word_at('n19', 'card', 0.5), 0.55)
# 5 the test
add(wind(T_TEST - S('n20'), 420), S('n20'), 0.22); add(quake(5.5), T_TEST, 0.55); add(boom(4.0, 60, 21, 0.9), T_TEST, 0.9)
k = T_TEST + 1.0
while k < E('n21'): add(static(0.02), k, 0.18); k += 0.12 + 0.3 * rng.random()
for q in ('America', 'Soviet', 'China'): add(boom(1.2, 90, 38, 0.3), word_at('n22', q, 0.6), 0.32)
add(boom(3.0, 58, 23, 0.6), S('cn2') - 0.2, 0.5); add(engine(T_HALT - S('n25') + 0.8), S('n25'), 0.32); add(boom(3.0, 55, 22, 0.5), T_HALT, 0.55)
# 6 the dark and the boats
add(boom(2.6, 70, 25, 0.7), T_DARK, 0.6); [add(boom(0.5, 140, 55, 0.9), T_DARK + 0.35 * q, 0.22) for q in range(5)]; add(wind(S('n30') - S('n27'), 460), S('n27'), 0.2); add(river(S('n30') - S('n27')), S('n27'), 0.2)
def putt(d):                                                 # small diesel engines
    n = int(d * SR); tt = np.arange(n) / SR; o = np.zeros(n)
    for v in (5.1, 6.3, 4.4): o += np.sin(2 * np.pi * 62 * tt + v) * np.exp(-((tt * v) % 1) * 7)
    return lowpass(o, 420) * np.minimum(1, tt / 2) * np.minimum(1, (d - tt).clip(0) / 1.5)
add(putt(S('n30') - S('n27')), S('n27'), 0.16); k = word_at('n29', 'six', 0.6)
while k < word_at('n29', 'aside', 0.95) - 0.2: add(tick(), k, 0.4); k += 0.5
add(horn(131, 1.4), word_at('n29', 'aside', 0.95), 0.07); add(valve_(), T_VALVE - 0.2, 0.4); [add(bell(523 * 2 ** (h / 12), 1.4), T_VALVE + 0.9 + 0.35 * i, 0.03) for i, h in enumerate((0, 4, 7, 12, 16))]
add(wind(S('ch7') - word_at('n31', 'other', 0.6), 300), word_at('n31', 'other', 0.6), 0.3)
# 7 the letter
add(rainy(S('n35') - S('n32')), S('n32'), 0.14); add(scrape(4.0), S('n32') + 0.3, 0.10); add(scrape(3.0), word_at('n33', 'sixty', 0.45), 0.10); add(meow(), S('ro1') + 1.5, 0.05); k = S('n32') + 0.4
while k < S('n35'): add(tick(), k, 0.14); k += 1.0
add(deep(S('ch8') - S('n35')), S('n35'), 0.35); [add(ping(), S('n35') + 0.4 + 2.6 * q, 0.05) for q in range(4)]
def screw(d, r):                                             # ship screws heard through water
    n = int(d * SR); tt = np.arange(n) / SR; return lowpass(rng.normal(0, 1, n), 260) * 2.4 * (0.35 + 0.65 * (0.5 + 0.5 * np.sin(2 * np.pi * r * tt)) ** 3) * np.minimum(1, tt / 1.0) * np.minimum(1, (d - tt).clip(0) / 0.8)
add(screw(E('n36') - word_at('n36', 'engines', 0.2), 2.6), word_at('n36', 'engines', 0.2), 0.3); add(screw(E('n36') - word_at('n36', 'Eleven', 0.45), 3.4), word_at('n36', 'Eleven', 0.45), 0.4); add(boom(2.6, 66, 25, 0.5), word_at('n36', 'Eleven', 0.45), 0.5)
for q in range(5): add(bell(1660, 0.12), word_at('n37', 'They', 0.93) + 0.3 + 0.13 * q, 0.06)
# 8 1962 and 1957
for q in range(7):
    k = word_at('n38', 'drop', 0.5) + 0.9 * q
    if k < S('n40') + 2: add(boom(1.5, 80, 32, 0.9), k, 0.24)
add(deep(S('n41') - S('n39')), S('n39'), 0.3); add(boom(2.8, 60, 23, 0.6), word_at('n39', 'nuclear', 0.3), 0.5); add(river(2.5), word_at('n40', 'comes', 0.55), 0.35)
k = word_at('n41', 'fired', 0.62); add(torp(max(1.5, word_at('n41', 'sank', 0.85) - k)), k, 0.16); add(boom(3.4, 62, 22, 0.9), k + max(1.5, word_at('n41', 'sank', 0.85) - k), 0.65); add(deep(E('n42') - S('n42') + 0.4), S('n42'), 0.35); add(boom(2.4, 66, 25, 0.5), word_at('n42', 'nobody', 0.85), 0.45)
# 9 the hit
add(deep(T_FLASH - S('n43')), S('n43'), 0.36); add(keyturn(), T_TUBE - 0.1, 0.4); add(torp(T_FLASH - S('il2')), S('il2'), 0.22); add(alarm(3.0), S('cp1') - 0.2, 0.03); k = S('n44')
while k < T_FLASH - 0.6: add(ping(), k, 0.045); k += max(0.35, 1.5 - 1.2 * (k - S('n44')) / (T_FLASH - S('n44')))
add(boom(5.0, 50, 18, 0.7), T_FLASH, 0.8); add(quake(5.0), T_DOME, 0.4); add(river(5.0), T_DOME + 1.5, 0.5); add(wind(S('n47') - S('n46'), 420), S('n46'), 0.26)
add(buzz(E('n47') - S('n47'), 74), S('n47'), 0.08); k = word_at('n47', 'traces', 0.35)
while k < E('n47'): add(static(0.02), k, 0.30); k += 0.04 + 0.14 * rng.random()
# 10 the keys, the answer, the island
k = S('n48') + 0.3
while k < S('n50') - 0.3: add(tick(), k, 0.25); k += 1.0
[add(tick(), word_at('n49', 'Fourteen', 0.88) + 0.07 * q, 0.45) for q in range(14)]
for q in T_KEYS: add(keyturn(), q - 0.45, 0.55)
add(boom(3.0, 58, 22, 0.6), T_KEYS[2] + 0.1, 0.65); add(wind(E('n52') - S('n52'), 420), S('n52'), 0.22); add(boom(4.5, 52, 19, 0.8), T_ANSW, 0.85); add(river(5.0), T_ANSW + 1.5, 0.4)
add(quake(7.0), T_NZ, 0.6); add(boom(5.0, 52, 18, 0.9), T_NZ, 0.95)
for q in range(3): add(boom(1.4, 85, 34, 0.5), S('n54') + 0.2 + 0.35 * q, 0.35)
for q in range(4): add(boom(1.8, 75, 28, 0.6), word_at('n54', 'Now,', 0.45) + 0.45 * q, 0.45)
add(rainy(S('n56') - S('n55')), S('n55'), 0.16); k = 1.7 * math.ceil((S('n55')) / 1.7)
while k < word_at('n55', 'sits', 0.78): add(buzz(0.85, 118), k, 0.16); k += 1.7
add(scrape(max(1.0, S('ro2') - word_at('n55', 'writes', 0.88) + 0.4)), word_at('n55', 'writes', 0.88), 0.12); add(static(0.4), E('ro2') + 0.1, 0.14); add(static(0.25), E('ro2') + 0.7, 0.10)
for q, f in (('One:', .5), ('Two:', .65), ('Three:', .85)): add(boom(1.2, 90, 38, 0.3), word_at('n56', q, f), 0.35)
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
