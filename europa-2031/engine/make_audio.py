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


def word_at(line, key, frac=0.5):
    for w in WORDS:
        if w.get('line') == line and key.lower() in w['w'].lower():
            return w['s']
    return S(line) + frac * LN[line]['dur']


T_SUL = word_at('n15', 'hits', 0.45)
T_ZONE = word_at('n17', 'closes', 0.5)
T_MK = word_at('n25', 'hit', 0.2)
T_NUKE = word_at('n36', 'explodes', 0.62)
T_DARK = word_at('n37', 'go', 0.6)
T_CRIMEA = word_at('n30', 'Crimea', 0.85)
T_SIX = word_at('n38', 'six', 0.4)
CARDS = [x for x in TL['lines'] if x['kind'] in ('card', 'chapter')]


def lowpass(x, fc):
    f = np.fft.rfft(x); fr = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(f / (1 + (fr / fc) ** 4), len(x))


def env_steps(points):
    """piecewise-linear envelope from (time, value) points"""
    ts, vs = zip(*points)
    return np.interp(t, ts, vs)


# ---- drone bed (intensity follows escalation)
pts = [(0, .5), (S('title') - 0.1, .55), (S('title'), 0.0), (S('n1'), .22), (S('n6'), .26), (S('n14'), .3),
       (S('n17'), .36), (S('n21'), .45), (S('radar'), .58), (S('tv2a'), .68), (S('n31'), .62), (S('n34'), .75),
       (T_NUKE - 0.05, .85), (T_NUKE, 0.0), (T_NUKE + 2.5, 0.0), (S('n37'), .45), (TOTAL - 1.5, .55), (TOTAL, 0)]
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

# ---- dissonant pad from Article 5 to the detonation
pad_env = env_steps([(0, 0), (S('tv2a'), 0), (S('tv2a') + 3, .5), (T_NUKE - 0.05, .9), (T_NUKE, 0), (TOTAL, 0)])
pad = sum(np.sign(np.sin(2 * np.pi * f * t)) * a for f, a in [(110, .5), (116.5, .35), (164.8, .3), (174.6, .2)])
bed += lowpass(pad, 900) * 0.05 * pad_env

# ---- heartbeat pulse from the radar call to the detonation
pulse = np.zeros(N)
k = S('n34')
while k < T_NUKE - 0.3:
    for off, amp in [(0, 1.0), (0.22, 0.6)]:
        i0 = int((k + off) * SR); n = int(0.25 * SR)
        if i0 + n < N:
            tt = np.arange(n) / SR
            pulse[i0:i0 + n] += amp * np.sin(2 * np.pi * (60 - 25 * tt) * tt) * np.exp(-tt * 18)
    k += 1.0 - 0.25 * min(1, (k - S('n34')) / (T_NUKE - S('n34')))
bed += pulse * 0.35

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


# cold open: radio static, a deep hit as the title arrives
add(static(0.35), S('open') + 0.05, 0.3)
add(boom(4.0, 60, 20, 0.6), S('n0a') - 0.2, 0.7)
add(whoosh(1.4, rev=True), S('title') - 0.9, 0.45)
add(boom(3.0, 75, 28, 0.5), S('title') + 0.1, 0.6)
for x in CARDS[1:]:
    add(whoosh(1.0, rev=True), x['start'] - 0.6, 0.3)
    add(boom(1.4, 90, 40, 0.2), x['start'] + 0.05, 0.35)
add(boom(1.8, 110, 40, 0.5), T_SUL, 0.45)
add(boom(1.0, 70, 30, 0.3), T_ZONE, 0.3)
add(siren(LN['radar']['dur'] + 3.0), S('radar') + 0.2, 0.05)
add(whoosh(1.8), S('radar') + 0.6, 0.25)
add(boom(2.8, 95, 30, 0.8), T_MK, 0.85)
add(boom(2.4, 85, 28, 0.7), T_MK + 0.25, 0.6)
for i in range(3):
    add(boom(1.8, 100, 35, 0.6), T_CRIMEA - 0.2 + 0.2 * i, 0.35)
add(whoosh(2.2), T_NUKE - 2.0, 0.35)
add(boom(7.0, 70, 18, 1.2), T_NUKE, 1.0)
n = int(3.5 * SR); tt = np.arange(n) / SR
add(np.sin(2 * np.pi * 3400 * tt) * np.exp(-tt * 1.1) * np.minimum(1, tt / 0.3), T_NUKE + 0.4, 0.035)
add(static(0.5), T_DARK, 0.25)
add(boom(2.0, 60, 25, 0.4), T_DARK, 0.4)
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
# countdown ticks
k = T_SIX
while k < S('end') + 0.2:
    add(tick(), k, 0.18); k += 1.0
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
print('mix', round(N / SR, 2), 's; nuke at', round(T_NUKE, 2))
