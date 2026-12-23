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


T_ASK = word_at('n33', 'missile', 0.1)
T_VOICE = word_at('n38', 'recording', 0.35)
T_FAKE = word_at('n39', 'never', 0.05)
T_BOMBS = word_at('n46', 'emails', 0.45)
T_OUT = word_at('n48', 'table', 0.4)
T_29 = word_at('n56', 'sixty', 0.35)
T_75 = word_at('n57', 'Paris', 0.8)
T_STOP = word_at('n64', 'stops', 0.4)
T_FAKES27 = word_at('n67', 'prepare', 0.4)
T_POLL = [word_at('n30', 'Fifty', 0.35, 1), word_at('n30', 'Fifty', 0.6, 2), word_at('n30', 'Fifty', 0.8, 3), word_at('n36', 'fifty', 0.8)]
T_CITY = [word_at('n54', w, f) for w, f in (('Nantes', .2), ('Strasbourg', .35), ('Toulouse', .5), ('Lyon', .65))]
CARDS = [x for x in TL['lines'] if x['kind'] in ('card', 'chapter')]


def lowpass(x, fc):
    f = np.fft.rfft(x); fr = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(f / (1 + (fr / fc) ** 4), len(x))


def env_steps(points):
    """piecewise-linear envelope from (time, value) points"""
    ts, vs = zip(*points)
    return np.interp(t, ts, vs)


# ---- drone bed (intensity follows escalation)
pts = [(0, .5), (S('c0a'), .5), (S('title') - 0.1, .7), (S('title'), 0.0), (S('n1'), .28), (S('n5'), .42), (S('n7'), .28), (S('n10'), .35),
       (S('n13'), .25), (S('n18'), .4), (S('n19'), .32), (S('n22'), .45), (S('n24'), .3), (S('n27'), .5), (S('n30'), .45), (S('n31'), .3), (T_ASK, .7), (S('n36'), .4),
       (S('n37'), .5), (T_VOICE, .65), (S('n40'), .4), (S('n43'), .3), (S('n45'), .28), (T_BOMBS, .6), (S('n48'), .35), (S('n51'), .5), (S('n53'), .5), (S('n54'), .6), (S('n55'), .75),
       (T_75 - 0.5, .85), (T_75 - 0.4, 0.02), (T_75 + 0.1, .7), (S('n60'), .4), (S('n61'), .28), (T_STOP, .35), (S('n66'), .4), (T_FAKES27, .65), (S('n68'), .4), (TOTAL - 1.5, .5), (TOTAL, 0)]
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
pad_env = env_steps([(0, .5), (S('title') - 0.2, .6), (S('title'), 0), (S('n33'), 0), (T_ASK, .6), (S('pr2'), .3), (S('n36'), 0), (S('n37'), 0), (T_VOICE, .6), (S('n40'), .2), (S('n43'), 0),
                     (S('n55'), 0), (S('n57'), .8), (T_75 - 0.4, 0), (S('n67'), 0), (T_FAKES27 + 1, .5), (S('n68'), 0), (TOTAL, 0)])
pad = sum(np.sign(np.sin(2 * np.pi * f * t)) * a for f, a in [(110, .5), (116.5, .35), (164.8, .3), (174.6, .2)])
bed += lowpass(pad, 900) * 0.05 * pad_env

# ---- clock pulse: from the cold open to the last department
pulse = np.zeros(N)
k = S('c0a')
while k < T_75 - 0.6:
    if not any(x['start'] - 0.2 <= k <= x['start'] + x['dur'] for x in TL['lines'] if x['kind'] in ('card', 'chapter')):
        for off, amp in [(0, 1.0), (0.22, 0.6)]:
            i0 = int((k + off) * SR); n = int(0.25 * SR)
            if i0 + n < N:
                tt = np.arange(n) / SR
                pulse[i0:i0 + n] += amp * np.sin(2 * np.pi * (60 - 25 * tt) * tt) * np.exp(-tt * 18)
    k += 1.0 - 0.2 * min(1, (k - S('c0a')) / (T_75 - S('c0a')))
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
for q in T_POLL + T_CITY: add(tick(), q, 0.3); add(boom(0.9, 95, 45, 0.2), q, 0.28)
add(whoosh(2.4), T_ASK, 0.45); add(boom(2.0, 80, 30, 0.4), S('n33') - 0.05, 0.4)
add(static(0.5), T_VOICE, 0.35); add(static(0.25), T_FAKE, 0.4); add(boom(1.6, 80, 30, 0.5), T_FAKE, 0.5)
add(static(0.3), T_BOMBS, 0.3); add(siren(6.0), T_BOMBS + 0.4, 0.05)
n_ = int((S('ch9') - S('n49') + 0.4) * SR); tt_ = np.arange(n_) / SR                       # rain over the outdoor vote
add(lowpass(rng.normal(0, 1, n_), 5200) * np.minimum(1, tt_ / 1.5) * np.minimum(1, (n_ / SR - tt_) / 0.8), S('n49') - 0.3, 0.10)
k = S('n52') + 0.55 * LN['n52']['dur']                                                     # departments come in: a run of ticks
while k < E('n53'):
    add(tick(), k, 0.10); k += 0.16
add(boom(1.6, 85, 34, 0.3), T_29, 0.45)
k = S('n55') + 1.0
while k < T_75 - 0.5:
    add(tick(), k, 0.22); k += 0.28 + 0.5 * (T_75 - k) / (T_75 - S('n55'))
add(boom(5.0, 60, 24, 0.7), T_75, 0.9)
add(boom(2.6, 75, 28, 0.4), S('cl3') - 0.05, 0.5)
for i in range(6): add(boom(0.7, 120, 50, 0.9), S('n61') + 0.5 + 0.75 * i, 0.10)            # fireworks, far away
add(tick(), T_STOP, 0.6)
add(whoosh(2.4), T_FAKES27, 0.45); add(boom(2.4, 70, 25, 0.6), T_FAKES27 + 0.9, 0.5)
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
