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


T_K1, T_K2 = word_at('n48', 'turns', 0.15), word_at('n49', 'second', 0.7)
T_ZERO = word_at('n54', 'Zero', 0.85)
T_BUT = word_at('n51', 'But', 0.72)
T_FAIL = word_at('n51', 'failed', 0.35)
T_NOW = word_at('n17', 'Now', 0.85)
T_STOP = word_at('n62', 'stop', 0.6)
T_PHONE = word_at('n67', 'phone', 0.45)
KNOCK = [E('n64') + q for q in (0.30, 0.85, 1.40, 2.45, 3.00, 3.55)]
CARDS = [x for x in TL['lines'] if x['kind'] in ('card', 'chapter')]


def lowpass(x, fc):
    f = np.fft.rfft(x); fr = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(f / (1 + (fr / fc) ** 4), len(x))


def env_steps(points):
    """piecewise-linear envelope from (time, value) points"""
    ts, vs = zip(*points)
    return np.interp(t, ts, vs)


# ---- drone bed (intensity follows escalation)
pts = [(0, .5), (S('c0a'), .6), (S('c0b'), .7), (S('title') - 0.1, .8), (S('title'), 0.0), (S('n1'), .28), (S('n3'), .5), (S('n5'), .6), (word_at('n5', 'sea', 0.95), .25), (S('n6'), .3), (S('n7'), .45), (S('n8'), .28), (S('n10'), .35), (S('n11'), .45),
       (S('n12'), .35), (S('n13'), .28), (S('n15'), .35), (S('n17'), .45), (T_NOW, .75), (S('n18'), .4), (S('cl1'), .3), (S('tv1a'), .55), (S('n21'), .35), (S('n23'), .4), (S('n25'), .5), (S('n26'), .3), (S('n27'), .5), (S('n30'), .3), (S('lt1'), .2), (S('n32'), .45),
       (S('n33'), .5), (S('n34'), .3), (S('n36'), .45), (S('n37'), .25), (S('n38'), .22), (S('n39'), .7), (S('n40'), .4), (S('n43'), .45), (S('n45'), .65), (S('n46'), .3), (S('n47'), .85), (S('n50'), .8), (S('n51'), .55), (T_BUT, .35), (S('n52'), .3), (S('lv1'), .12), (S('n53'), .8), (S('lt2'), .55),
       (S('n54'), .9), (T_ZERO, .9), (T_ZERO + 0.15, 0.0), (S('n55') + 1.5, .05), (S('n56'), .3), (S('n57'), .5), (S('n58'), .4), (S('le1'), .25), (S('n60'), .5), (S('ru1'), .7), (S('n61'), .4), (T_STOP, .4), (T_STOP + 0.6, .08), (S('n63'), .35), (S('n64'), .2), (E('n64'), .05), (KNOCK[-1] + 0.6, .1), (S('n65'), .7),
       (S('n66'), .3), (S('n67'), .35), (S('n68'), .45), (TOTAL - 1.5, .5), (TOTAL, 0)]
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
pad_env = env_steps([(0, .5), (S('c0b'), .6), (S('title') - 0.2, .7), (S('title'), 0), (S('n3'), 0), (S('n3') + 1, .5), (S('n5'), .6), (S('n6'), 0), (S('n39'), 0), (S('n39') + 1, .5), (S('n40'), 0), (S('n47'), 0), (S('n47') + 0.6, .7), (S('n51'), .5), (S('n52'), .1), (S('n53'), .8), (T_ZERO, 1.0), (T_ZERO + 0.1, 0),
                     (S('n57'), 0), (S('n57') + 2, .4), (S('n58'), 0), (S('n60'), 0), (S('ru1'), .6), (S('n61'), 0), (S('n63'), .3), (S('n64'), .1), (E('n64'), 0), (S('n65'), .7), (S('n66'), .1), (S('n68'), .1), (TOTAL, 0)])
pad = sum(np.sign(np.sin(2 * np.pi * f * t)) * a for f, a in [(110, .5), (116.5, .35), (164.8, .3), (174.6, .2)])
bed += lowpass(pad, 900) * 0.05 * pad_env

# ---- clock pulse: from the cold open to the last department
pulse = np.zeros(N)
k = S('c0a')
while k < T_ZERO - 0.4:
    if not any(x['start'] - 0.2 <= k <= x['start'] + x['dur'] for x in TL['lines'] if x['kind'] in ('card', 'chapter')):
        for off, amp in [(0, 1.0), (0.22, 0.6)]:
            i0 = int((k + off) * SR); n = int(0.25 * SR)
            if i0 + n < N:
                tt = np.arange(n) / SR
                pulse[i0:i0 + n] += amp * np.sin(2 * np.pi * (60 - 25 * tt) * tt) * np.exp(-tt * 18)
    k += 1.0 - 0.2 * min(1, (k - S('c0a')) / (T_ZERO - S('c0a')))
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


add(alarm(S('title') - 0.4), 0.1, 0.055); add(boom(2.6, 75, 28, 0.5), word_at('c0a', 'forty', 0.65), 0.5); add(keyturn(), word_at('c0b', 'turned', 0.6) - 0.3, 0.5)
k = word_at('c0b', 'fifty-one', 0.9)
while k < S('title') - 0.6: add(tick(), k, 0.5); k += 0.5
add(whoosh(3.0), word_at('n2', 'rocket', 0.4), 0.5); add(boom(2.0, 80, 30, 0.7), word_at('n2', 'rocket', 0.4), 0.35)
k = S('n3') + 0.3
while k < S('n5'): add(ping(), k, 0.07); k += 1.65
add(boom(2.0, 75, 28, 0.5), word_at('n4', 'briefcase', 0.7), 0.4)
k = S('n5') + 0.2
while k < word_at('n5', 'falls', 0.85): add(tick(), k, 0.32); k += 0.5
add(lowpass(rng.normal(0, 1, SR * 2), 700) * np.exp(-np.arange(SR * 2) / SR * 2.2), word_at('n5', 'sea', 0.95), 0.6)
for q in (S('n8') + 0.1, S('n8') + 1.3): add(ring(), q, 0.07)
for l_, w_, f in (('n9', 'plane', .25), ('n9', 'dentist', .5), ('n9', 'mute', .75)): add(bell(740, 0.5), word_at(l_, w_, f), 0.09)
add(boom(2.2, 75, 27, 0.5), word_at('n10', 'fifty-one', 0.3), 0.5)
add(static(0.2), word_at('n12', 'few', 0.8), 0.3); add(boom(1.8, 80, 30, 0.4), word_at('n12', 'few', 0.8), 0.4)
add(horn(110, 1.8), S('n13') + 0.4, 0.10)
for q in range(7): add(tick(), word_at('n13', 'seven', 0.5) + 0.12 * q, 0.35)
add(boom(3.4, 65, 25, 0.6), T_NOW, 0.6); add(bell(1047, 1.8), T_NOW, 0.10)
n_ = int((S('cl1') - S('n19') + 0.6) * SR); add(lowpass(rng.normal(0, 1, n_), 800) * (0.7 + 0.3 * np.sin(2 * np.pi * 0.9 * np.arange(n_) / SR)) * np.sin(np.pi * np.arange(n_) / n_), S('n19'), 0.35)      # the crowd
add(bell(523, 2.4), S('cl1') - 0.3, 0.07)
for q in range(4): add(tick(), S('n21') + 0.3 + 0.5 * q, 0.4)
add(boom(1.8, 80, 30, 0.4), word_at('n21', 'dies', 0.25), 0.4)
add(boom(1.6, 85, 32, 0.4), word_at('n24', 'codes', 0.85), 0.4); add(rail(E('n25') - S('n25') + 0.4), S('n25'), 0.24)
add(boom(1.4, 90, 38, 0.3), word_at('n27', 'Three', 0.5), 0.4)
for q in (S('n28') + 0.2, word_at('n28', 'second', 0.7), S('n29') + 0.2): add(keyturn(), q - 0.3, 0.35)
add(bell(392, 2.6), S('lt1') - 0.3, 0.07); add(boom(1.8, 80, 30, 0.4), S('n32') + 0.1, 0.4)
add(buzz(E('n33') - S('n33')), S('n33'), 0.10); add(whoosh(1.6), word_at('n33', 'jets', 0.62), 0.4)
for q in range(4): add(boom(0.9, 110, 42, 0.8), word_at('n33', 'shot', 0.68) + 0.4 * q, 0.35)
add(buzz(E('n35') - S('n35'), 104), S('n35'), 0.12); add(boom(1.6, 85, 32, 0.6), word_at('n35', 'shot', 0.72), 0.45)
t_h = word_at('n37', 'eleven', 0.65)
for q in range(16): add(honk(380 + 90 * rng.random()), t_h + 0.2 + 0.24 * q + 0.1 * rng.random(), 0.05)
for q in range(7): add(honk(400 + 80 * rng.random()), S('n38') + 0.7 * q, 0.035)
for q in range(3): add(honk(420 + 30 * q), E('n38') - 0.15 + 0.13 * q, 0.07)
add(buzz(E('n39') - S('n39') + 0.4, 98), S('n39'), 0.15); k0 = word_at('n39', 'stops', 0.6) - 1.0
for q in range(22): add(boom(0.6, 130, 50, 0.9), k0 + 2.6 * rng.random(), 0.12)
add(boom(2.0, 75, 28, 0.5), S('n41') + 0.3, 0.4)
for q in range(40): add(tick(), S('n43') + 0.6 + (E('n43') - S('n43') + 0.8) * q / 40, 0.18)
add(boom(3.0, 65, 24, 0.6), word_at('n45', 'fifty', 0.05), 0.5); add(boom(2.4, 70, 26, 0.5), word_at('n45', 'mistake', 0.95), 0.5)
t_a = word_at('n47', 'alarm', 0.08); add(alarm(S('n51') - t_a), t_a, 0.048); add(boom(3.0, 65, 25, 0.6), t_a, 0.6); add(boom(2.4, 70, 26, 0.5), word_at('n47', 'fire', 0.93), 0.5)
add(keyturn(), T_K1 - 0.3, 0.75); add(keyturn(), T_K2 - 0.3, 0.75); add(boom(2.6, 70, 26, 0.4), S('n50') + 0.1, 0.5)
add(static(0.4), T_FAIL + 0.7, 0.2); add(boom(2.4, 70, 26, 0.6), T_FAIL + 0.7, 0.4); add(horn(294, 1.4)[::-1], T_FAIL + 0.1, 0.05)
for q in range(3): add(ring(), S('n52') + 0.4 + 1.2 * q, 0.06)
for q in range(4): add(honk(400 + 60 * rng.random()), S('lv1') + 0.1 + 0.5 * q, 0.05)
add(alarm(T_ZERO - S('n53')), S('n53'), 0.05); k = S('n53')
while k < T_ZERO - 0.1: add(tick(), k, 0.42); k += 0.5 if k < S('n54') - 0.2 else 0.25
add(boom(3.6, 55, 22, 0.4), S('lt2') - 0.15, 0.45)
# after zero: silence, one second of nothing, then a bell on a bakery door
add(bell(1568, 1.0), word_at('n55', 'opens', 0.85), 0.09)
for q in range(5): add(tick(), S('n56') + 0.8 + 0.9 * q, 0.3)
add(boom(2.2, 72, 27, 0.5), word_at('n56', 'number', 0.85), 0.5)
add(alarm(3.0), S('n57') + 1.4, 0.03); add(boom(2.0, 75, 28, 0.5), word_at('n58', 'ghost', 0.95), 0.45)
add(boom(3.0, 60, 24, 0.6), S('ru1') - 0.1, 0.55)
add(river(T_STOP - S('n61')), S('n61'), 0.2); add(horn(98, 2.0), S('n61') + 0.4, 0.12); add(horn(196, 0.7), word_at('n61', 'Moldova', 0.6) + 2.2, 0.06)
add(lowpass(rng.normal(0, 1, int((T_STOP - S('n61') + 0.8) * SR)), 120) * np.linspace(1, 1, int((T_STOP - S('n61') + 0.8) * SR)), S('n61'), 0.7)          # engines, until they stop
for q in (S('n63') + 0.2, S('n63') + 2.4, S('n63') + 4.6): add(ping(), q, 0.09)
for q in KNOCK: add(knock(), q, 1.0)
for q in range(3): add(knock(), S('ro1') + 0.2 + 0.55 * q, 0.25)
add(boom(3.0, 60, 24, 0.6), S('n65') + 0.1, 0.5)
k = T_PHONE + 0.1
while k < S('n68') - 0.4: add(ring(), k, 0.075); k += 2.2
add(boom(2.6, 70, 26, 0.5), word_at('n67', 'Greenland', 0.95), 0.55)
for w_, f, q in (('One', .55, 2), ('Two', .7, 1), ('Three', .82, 1)): add(boom(1.2, 90, 38, 0.3), word_at('n68', w_, f, q), 0.35)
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
