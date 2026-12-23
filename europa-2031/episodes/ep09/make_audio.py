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


T_FR, T_WIN = S('n42'), S('n60') + 0.7
T_VOICES = S('n19') + 1.6
T_STAMP = S('n23') + 0.4
T_BOAT = word_at('n5', 'smuggles', 0.65)
T_NO = [word_at('n44', 'Denmark', .05), word_at('n45', 'Netherlands', .05), word_at('n45', 'Austria', .3), word_at('n45', 'Ireland', .4), word_at('n45', 'Malta', .5), word_at('n46', 'Czechia', .1), word_at('n46', 'Slovakia', .6)]
T_YES = [S(x) + 0.4 for x in ('tv1a', 'tv1b', 'tv1c', 'tv1d')] + [word_at('n39', w, f) for w, f in (('Baltic', .5), ('Finland', .65), ('Poland', .75))] + [word_at('n40', w, f) for w, f in (('Spain', .25), ('Portugal', .3), ('Greece', .35), ('Belgium', .55), ('Sweden', .62))]
T_NUM = [S('n59') + 0.9, word_at('n59', 'Forty', .5, 2) + 0.7]
CARDS = [x for x in TL['lines'] if x['kind'] in ('card', 'chapter')]


def lowpass(x, fc):
    f = np.fft.rfft(x); fr = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(f / (1 + (fr / fc) ** 4), len(x))


def env_steps(points):
    """piecewise-linear envelope from (time, value) points"""
    ts, vs = zip(*points)
    return np.interp(t, ts, vs)


# ---- drone bed (intensity follows escalation)
pts = [(0, .5), (S('c0a'), .5), (S('title') - 0.1, .7), (S('title'), 0.0), (S('n1'), .3), (S('n2'), .5), (S('n4'), .35), (S('n6'), .3), (S('n7'), .28), (S('n10'), .45), (S('n12'), .5),
       (S('n13'), .28), (S('n15'), .4), (S('n18'), .6), (S('n19'), .4), (T_VOICES, .6), (S('n21'), .4), (S('fk1'), .6), (S('n23'), .45), (S('n26'), .6), (S('n27'), .25), (S('ro1'), .3), (S('n32'), .4),
       (S('n33'), .28), (S('n35'), .4), (S('n37'), .55), (S('n38'), .5), (S('n40'), .55), (S('n41'), .7), (T_FR - 0.35, .7), (T_FR - 0.25, .05), (T_FR + 0.1, .6), (S('n43'), .35), (S('n48'), .55),
       (S('n49'), .4), (S('n51'), .55), (S('n53'), .5), (S('n55'), .35), (S('hu1'), .3), (S('n57'), .5), (S('n59'), .85), (T_WIN - 1.4, .85), (T_WIN - 1.3, 0.02), (T_WIN + 0.1, .7), (S('n62'), .3), (S('n64'), .4),
       (S('n65'), .7), (S('n66'), .4), (TOTAL - 1.5, .5), (TOTAL, 0)]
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
pad_env = env_steps([(0, .5), (S('title') - 0.2, .6), (S('title'), 0), (S('n19'), 0), (T_VOICES, .5), (S('n21'), .1), (S('fk1') - 0.2, .6), (S('n24b'), .3), (S('n27'), 0), (S('n41'), 0), (T_FR - 0.3, .6), (T_FR, 0),
                     (S('n57'), 0), (S('n59'), .8), (T_WIN - 1.3, 0), (S('n65'), 0), (S('n65') + 1.5, .6), (S('n66'), 0), (TOTAL, 0)])
pad = sum(np.sign(np.sin(2 * np.pi * f * t)) * a for f, a in [(110, .5), (116.5, .35), (164.8, .3), (174.6, .2)])
bed += lowpass(pad, 900) * 0.05 * pad_env

# ---- clock pulse: from the cold open to the last department
pulse = np.zeros(N)
k = S('c0a')
while k < T_WIN - 0.6:
    if not any(x['start'] - 0.2 <= k <= x['start'] + x['dur'] for x in TL['lines'] if x['kind'] in ('card', 'chapter')):
        for off, amp in [(0, 1.0), (0.22, 0.6)]:
            i0 = int((k + off) * SR); n = int(0.25 * SR)
            if i0 + n < N:
                tt = np.arange(n) / SR
                pulse[i0:i0 + n] += amp * np.sin(2 * np.pi * (60 - 25 * tt) * tt) * np.exp(-tt * 18)
    k += 1.0 - 0.2 * min(1, (k - S('c0a')) / (T_WIN - S('c0a')))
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


add(whoosh(2.4), S('n2') + 0.4, 0.35); add(boom(2.0, 80, 30, 0.4), S('n2') + 0.6, 0.35)
n_ = int((S('n6') - S('n3')) * SR); tt_ = np.arange(n_) / SR                                 # the sea around the island
sea = lowpass(rng.normal(0, 1, n_), 700) * (0.55 + 0.45 * np.sin(2 * np.pi * tt_ / 6.5)) * np.minimum(1, tt_ / 1.5) * np.minimum(1, (n_ / SR - tt_) / 1.0)
add(sea, S('n3'), 0.35); add(whoosh(3.0), T_BOAT, 0.25)
add(boom(2.0, 80, 30, 0.4), S('n10'), 0.35); add(boom(1.8, 75, 28, 0.5), S('n12') + 0.1, 0.5)
add(boom(1.6, 85, 34, 0.3), S('n16'), 0.35); add(boom(2.2, 70, 25, 0.5), S('n18'), 0.45)
for k in range(3): add(ring(), S('n19') + 1.5 + 1.5 * k, 0.07)                               # phones, far away
add(ring(), S('fk1') - 1.0, 0.10); add(static(0.3), S('fk1') - 0.1, 0.3)
add(static(0.25), T_STAMP, 0.4); add(boom(1.6, 80, 30, 0.5), T_STAMP, 0.5)
add(boom(2.0, 70, 26, 0.4), S('n26'), 0.4)
n_ = int((S('ch6') - S('n32') + 0.4) * SR); tt_ = np.arange(n_) / SR                         # rain
add(lowpass(rng.normal(0, 1, n_), 5200) * np.minimum(1, tt_ / 0.6) * np.minimum(1, (n_ / SR - tt_) / 0.5), S('n32') - 0.2, 0.10)
for k in range(4): add(bell(523, 2.4), S('n33') + 0.2 + 1.3 * k, 0.05)                       # Sunday bells
for k in range(3): add(bell(392, 2.0), S('n38') + 0.1 + 0.9 * k, 0.07)                       # eleven o'clock
for q in T_YES: add(bell(1047, 0.8), q, 0.08); add(boom(0.8, 95, 45, 0.2), q, 0.2)
for q in T_NO: add(boom(1.1, 70, 32, 0.4), q, 0.32)
add(boom(4.0, 65, 25, 0.6), T_FR, 0.7); add(bell(1047, 1.6), T_FR, 0.12)
add(boom(1.8, 70, 26, 0.5), S('n51'), 0.4)
k = S('n53') + 0.8
while k < E('n53'): add(tick(), k, 0.18); k += 0.22
k = S('n58') + 1.0
while k < T_WIN - 1.4: add(tick(), k, 0.24); k += 0.62
for q in T_NUM: add(boom(1.4, 85, 34, 0.3), q, 0.45)
add(boom(5.0, 60, 24, 0.7), T_WIN, 0.9); add(boom(2.6, 75, 28, 0.4), S('n61') - 0.03, 0.55); add(bell(1047, 2.0), S('n61'), 0.12)
for k, f in enumerate((98, 73.4, 110, 82.4, 123.5)): add(horn(f, 2.6 + 0.3 * k), S('n62') + 0.5 + 0.8 * k, 0.085)
n_ = int((S('n66') - S('n65')) * SR); tt_ = np.arange(n_) / SR                               # the train
clack = np.zeros(n_)
for k in np.arange(0.3, n_ / SR - 0.3, 0.72):
    for o in (0, 0.14):
        i0 = int((k + o) * SR); m_ = min(int(0.08 * SR), n_ - i0); clack[i0:i0 + m_] += np.exp(-np.arange(m_) / SR * 60) * rng.normal(0, 1, m_)
add(lowpass(clack, 900) * 1.6 + lowpass(rng.normal(0, 1, n_), 160) * 1.2, S('n65'), 0.30)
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
