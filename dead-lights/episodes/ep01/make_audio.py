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


T_FALL = E('c0a')
T_STAND = word_at('n9', 'thirty-four', 0.55)
T_CLOSE = word_at('n23', 'closed', 0.55)
T_OPEN = word_at('n31', 'opens', 0.35)
T_BLACK = S('n32') + 2.2
T_FERRY = S('n38') + 0.2
CARDS = [x for x in TL['lines'] if x['kind'] in ('card', 'chapter')]


def lowpass(x, fc):
    f = np.fft.rfft(x); fr = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(f / (1 + (fr / fc) ** 4), len(x))


def env_steps(points):
    """piecewise-linear envelope from (time, value) points"""
    ts, vs = zip(*points)
    return np.interp(t, ts, vs)


# ---- drone bed (intensity follows escalation)
pts = [(0, .1), (T_FALL, .7), (S('title') - .1, .5), (S('title'), 0.0), (S('n1'), .3), (S('n5'), .25), (S('n8'), .5), (S('n9'), .15), (T_STAND, .6),
       (S('n10'), .35), (S('n14'), .3), (S('n17'), .4), (S('n19'), .5), (S('n24'), .3), (S('n28'), .5), (T_OPEN, .8), (S('n32'), .35), (T_BLACK + 6, .15),
       (S('n34'), .5), (S('n36'), .85), (S('n37'), .3), (T_FERRY, .7), (S('n39'), .4), (TOTAL - 1.5, .55), (TOTAL, 0)]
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
pad_env = env_steps([(0, .5), (T_FALL, .9), (S('title'), 0), (S('n8'), .1), (T_STAND, .9), (S('ch3'), 0), (S('n28'), .3), (T_OPEN, .9), (S('ch8'), .1), (T_BLACK, .6),
                     (S('ch9'), .2), (S('n36') + 3, 1.0), (S('n37'), .2), (T_FERRY, .9), (S('n39'), .2), (TOTAL, 0)])
pad = sum(np.sign(np.sin(2 * np.pi * f * t)) * a for f, a in [(110, .5), (116.5, .35), (164.8, .3), (174.6, .2)])
bed += lowpass(pad, 900) * 0.05 * pad_env

# ---- heartbeat: slow at first, faster as the outbreak grows
pulse = np.zeros(N); k = 0.6
while k < S('n39'):
    if not any(x['start'] - .2 <= k <= x['start'] + x['dur'] for x in CARDS) and not (S('n9') - .2 < k < T_STAND):
        for off, amp in [(0, 1.0), (.24, .55)]:
            i0 = int((k + off) * SR); n = int(.25 * SR)
            if i0 + n < N: tt = np.arange(n) / SR; pulse[i0:i0 + n] += amp * np.sin(2 * np.pi * (60 - 25 * tt) * tt) * np.exp(-tt * 18)
    k += 1.25 - .5 * min(1, k / S('n36'))
bed += pulse * .2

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


# cold open: cities switching off one after another
def off():
    n = int(.5 * SR); tt = np.arange(n) / SR
    return np.sin(2 * np.pi * np.cumsum(420 * np.exp(-tt * 9) + 45) / SR) * np.exp(-tt * 9) + static(.5)[:n] * np.exp(-tt * 40) * .5
def horn():
    n = int(3.2 * SR); tt = np.arange(n) / SR
    s_ = sum(np.sin(2 * np.pi * 87 * h * tt + .1 * np.sin(2 * np.pi * 4 * tt)) / h for h in (1, 2, 3, 4, 5)); return lowpass(s_, 700) * np.minimum(1, tt / .5) * np.minimum(1, (3.2 - tt) / 1.0)
def flat(d):
    n = int(d * SR); tt = np.arange(n) / SR; return np.sin(2 * np.pi * 980 * tt) * np.minimum(1, tt / .02) * np.minimum(1, (d - tt) / .1)
for i in range(16): add(off(), .5 + (T_FALL - .3) * (i / 16) ** .8, .22)
add(boom(4.0, 60, 20, .8), T_FALL, .7)
add(whoosh(1.4, rev=True), S('title') - .9, .45); add(boom(3.0, 75, 28, .5), S('title') + .1, .6)
for i in range(5): add(static(.12), S('title') + .5 + .42 * i, .12)
for x in CARDS[1:]:
    add(whoosh(1.0, rev=True), x['start'] - .6, .3); add(boom(1.4, 90, 40, .2), x['start'] + .05, .35); add(whoosh(.45), x['start'] + x['dur'] - .1, .22)
add(horn(), S('n2') - .4, .10); add(boom(1.5, 80, 35, .3), S('n4'), .3)
add(flat(max(.5, T_STAND - S('n9') - 1.6)), S('n9') + 1.4, .05); add(boom(3.0, 70, 24, .8), T_STAND + .2, .8)
add(static(.3), S('il1') - .1, .2)
add(horn()[: int(1.0 * SR)], S('n12') + 1.6, .06); add(boom(1.4, 90, 35, .4), S('n13') + 3, .3)
for w, f in (('Fourteen', .33), ('More', .66)): add(boom(2.0, 85, 28, .5), word_at('n18', w, f), .55)
for i in range(10): add(whoosh(1.6), S('n19') + 1 + 1.7 * i, .07)
for w, f in (('Milan', .05), ('Berlin', .55), ('Madrid', .75)): add(off(), word_at('n22', w, f), .3)
add(boom(2.0, 60, 30, .3), T_CLOSE, .6)
add(static(.4), S('ra1') - .1, .2); add(boom(2.6, 80, 26, .7), T_OPEN, .6)
for i in range(14): add(off(), T_BLACK + .5 * i, .22)
add(boom(4.0, 50, 18, .8), T_BLACK + 6.6, .6); add(static(.6), S('il2') - .2, .2)
for i in range(18): add(off(), S('n34') + 1 + (S('n36') + 3 - S('n34')) * i / 18, .15)
add(boom(4.0, 55, 18, .9), S('n36') + 3.0, .8)
for i in range(3): add(flat(.12), T_FERRY + .8 * i, .08)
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

sf.write('audio/mix_v.wav', (mix * fade).astype(np.float32), SR)
print('mix', round(N / SR, 2), 's')
