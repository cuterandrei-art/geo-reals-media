"""A.I. voices (Kokoro ONNX for English/French, Piper for RO/RU/PL/DE/UA) -> audio/*.wav, voice.wav, timeline.json"""
import json, wave, io
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
from piper import PiperVoice
from script import LINES, VOICES

SR = 24000
kok = Kokoro('models/model.onnx', 'models/voices.npz')
_piper = {}


def resample(a, sr):
    if sr == SR:
        return a.astype(np.float32)
    n = int(len(a) * SR / sr)
    return np.interp(np.linspace(0, len(a) - 1, n), np.arange(len(a)), a).astype(np.float32)


def synth(role, text, lid=None):
    eng, voice, lang, speed = VOICES[role]
    if eng == 'chatterbox':
        a, sr = sf.read(f'audio/narr/{lid}.wav', dtype='float32')
        return resample(a, sr)
    if eng == 'kokoro':
        a, sr = kok.create(text, voice=voice, speed=speed, lang=lang)
        return resample(a, sr)
    if voice not in _piper:
        _piper[voice] = PiperVoice.load(f'models/piper/{voice}.onnx')
    pv = _piper[voice]
    from piper import SynthesisConfig
    cfg = SynthesisConfig(length_scale=1.0 / speed, speaker_id=1 if 'ukrainian' in voice else None)
    parts = [c.audio_float_array for c in pv.synthesize(text, syn_config=cfg)]
    return resample(np.concatenate(parts), pv.config.sample_rate)


def trim(a, thr=0.008):
    idx = np.where(np.abs(a) > thr)[0]
    return a if len(idx) == 0 else a[max(idx[0] - 240, 0): idx[-1] + 480]


def bandpass(a, lo, hi, width):
    f = np.fft.rfft(a); fr = np.fft.rfftfreq(len(a), 1 / SR)
    g = np.exp(-((np.log(np.maximum(fr, 1) / np.sqrt(lo * hi))) ** 2) / (2 * width ** 2))
    return np.fft.irfft(f * g, len(a))


def radio(a):
    b = bandpass(a, 280, 3600, 0.75)
    b = np.tanh(b * 2.0) / np.tanh(2.0)
    rng = np.random.default_rng(7)
    hiss = bandpass(rng.normal(0, 1, len(b)), 280, 3600, 0.75) * 0.03
    click = np.zeros(int(0.06 * SR)); click[:200] = rng.normal(0, 0.3, 200)
    return np.concatenate([click, (b + hiss) * 0.9, click])


def broadcast(a):  # TV feed: slightly band-limited, light compression
    b = bandpass(a, 120, 7000, 1.3)
    return np.tanh(b * 1.4) / np.tanh(1.4)


def main():
    timeline, track, t = [], [], 0.35
    for lid, role, kind, sub, spoken, orig, meta, gap in LINES:
        if kind in ('card', 'chapter'):
            timeline.append(dict(id=lid, role=None, kind=kind, text=sub, start=round(t, 3), dur=gap, meta=meta))
            track.append(np.zeros(int(gap * SR))); t += gap
            continue
        a = trim(synth(role, spoken, lid))
        if kind == 'radio':
            a = radio(a)
        elif kind in ('tv', 'statement'):
            a = broadcast(a)
        a = a / (np.max(np.abs(a)) + 1e-9) * (0.8 if kind == 'radio' else 0.9)
        dur = len(a) / SR
        sf.write(f'audio/{lid}.wav', a, SR)
        timeline.append(dict(id=lid, role=role, kind=kind, text=sub, orig=orig, start=round(t, 3), dur=round(dur, 3),
                             meta=meta))
        track += [a, np.zeros(int(gap * SR))]
        t += dur + gap
    voice = np.concatenate([np.zeros(int(0.35 * SR))] + track)
    sf.write('audio/voice.wav', voice, SR)
    json.dump(dict(total=round(len(voice) / SR, 3), lines=timeline), open('timeline.json', 'w'), indent=1,
              ensure_ascii=False)
    for x in timeline:
        print(f"{x['start']:6.2f} {x['dur']:5.2f} {x['kind']:9} {x['text'][:60]}")
    print('TOTAL', round(len(voice) / SR, 2))


if __name__ == '__main__':
    main()
