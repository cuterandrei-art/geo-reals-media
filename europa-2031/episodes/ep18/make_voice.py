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
    import librosa
    return librosa.resample(a.astype(np.float32), orig_sr=sr, target_sr=SR, res_type='soxr_hq').astype(np.float32)


def compress_pauses(a, max_gap=0.25, thr_db=-42, fade=0.012):
    """Shorten every silence longer than max_gap to max_gap, with short crossfades (no resampling, no artifacts)."""
    hop = int(0.01 * SR)
    n = len(a) // hop
    if n < 3: return a
    rms = np.sqrt(np.mean(a[:n * hop].reshape(n, hop) ** 2, 1) + 1e-12)
    silent = 20 * np.log10(rms / (np.max(rms) + 1e-9)) < thr_db
    out, i, last = [], 0, 0
    keep = int(max_gap * SR); fd = int(fade * SR)
    while i < n:
        if silent[i]:
            j = i
            while j < n and silent[j]: j += 1
            s0, s1 = i * hop, j * hop
            if s1 - s0 > keep and i > 0 and j < n:
                out.append(a[last:s0 + keep // 2])
                last = s1 - keep // 2
            i = j
        else:
            i += 1
    out.append(a[last:])
    res = out[0]
    for seg in out[1:]:
        if len(res) > fd and len(seg) > fd:
            r = np.linspace(1, 0, fd)
            res = np.concatenate([res[:-fd], res[-fd:] * r + seg[:fd] * (1 - r), seg[fd:]])
        else:
            res = np.concatenate([res, seg])
    return res.astype(np.float32)


def synth(role, text, lid=None):
    eng, voice, lang, speed = VOICES[role]
    if eng == 'chatterbox':
        a, sr = sf.read(f'audio/narr/{lid}.wav', dtype='float32')
        return resample(a, sr)
    if eng == 'kokoro':
        a, sr = kok.create(text, voice=voice, speed=speed, lang=lang)
        return resample(a, sr)
    voice, _, spk = voice.partition('#')          # 'fr_FR-upmc-medium#1' = speaker 1 of a multi-speaker model
    if voice not in _piper:
        _piper[voice] = PiperVoice.load(f'models/piper/{voice}.onnx')
    pv = _piper[voice]
    from piper import SynthesisConfig
    cfg = SynthesisConfig(length_scale=1.0 / speed, speaker_id=int(spk) if spk else (1 if 'ukrainian' in voice else (0 if 'upmc' in voice else None)))
    parts = [c.audio_float_array for c in pv.synthesize(text, syn_config=cfg)]
    a = resample(np.concatenate(parts), pv.config.sample_rate)
    st = {'NE': -2.2, 'MD': 1.3, 'CN': -3.5, 'SE': -0.8}.get(role)   # same voice model for Nelu, Mihai and the minister; Beijing and Semyon a little lower
    if st:
        import librosa
        a = librosa.effects.pitch_shift(a, sr=SR, n_steps=st)
    return a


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
        a = trim(synth(role, spoken, lid), 0.012 if role == 'N' else 0.008); a = compress_pauses(a)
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
    with open('phrases.csv', 'w') as f:   # start/end of every phrase: scenes and subtitles sync to this
        f.write('id,kind,start,end,text\n')
        for x in timeline:
            if x['kind'] in ('card', 'chapter'): continue
            f.write(f"{x['id']},{x['kind']},{x['start']:.3f},{x['start'] + x['dur']:.3f},\"{x['text']}\"\n")
    for x in timeline:
        print(f"{x['start']:6.2f} {x['dur']:5.2f} {x['kind']:9} {x['text'][:60]}")
    print('TOTAL', round(len(voice) / SR, 2))


if __name__ == '__main__':
    main()
