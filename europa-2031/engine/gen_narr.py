"""Narrator lines with Chatterbox Turbo (MIT). Run with the tts2 venv. Checks each line with whisper and retries."""
import os, re, sys, time, difflib
import numpy as np, soundfile as sf, torch, librosa
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from script import LINES
from chatterbox.tts_turbo import ChatterboxTurboTTS
from faster_whisper import WhisperModel

torch.set_num_threads(2)
OUT = 'audio/narr'
REF = '/home/claude/tts2/out/ref_kokoro.wav'
os.makedirs(OUT, exist_ok=True)
m = ChatterboxTurboTTS.from_pretrained(device='cpu')
m.prepare_conditionals(REF)
wm = WhisperModel('base.en', device='cpu', compute_type='int8')


def norm(s):
    return re.sub(r'[^a-z0-9 ]', '', s.lower().replace('-', ' ')).split()


def score(a, text, sub=''):
    a16 = librosa.resample(a, orig_sr=m.sr, target_sr=16000)
    segs, _ = wm.transcribe(a16, vad_filter=True, condition_on_previous_text=False)
    heard = ' '.join(s.text for s in segs)
    num = {'0': 'zero', '1': 'one', '2': 'two', '3': 'three', '4': 'four', '5': 'five', '6': 'six', '7': 'seven',
           '8': 'eight', '9': 'nine'}
    h = norm(heard); t = norm(text)
    r = difflib.SequenceMatcher(None, t, h).ratio()
    if sub:
        r = max(r, difflib.SequenceMatcher(None, norm(sub), h).ratio())
    return r, heard


t0 = time.time()
todo = [l for l in LINES if l[1] == 'N' and (len(sys.argv) < 2 or l[0] in sys.argv[1:])]
for lid, role, kind, sub, spoken, orig, meta, gap in todo:
    p = f'{OUT}/{lid}.wav'
    if os.path.exists(p) and len(sys.argv) < 2:
        continue
    best = None
    for k in range(3):
        torch.manual_seed(1000 + k * 17 + len(lid))
        w = m.generate(spoken, temperature=0.7 if k else 0.8).squeeze(0).numpy()
        r, heard = score(w, spoken, sub)
        if best is None or r > best[0]:
            best = (r, w, heard)
        if r >= 0.78:
            break
    r, w, heard = best
    sf.write(p, w, m.sr)
    print(f'{lid} {len(w) / m.sr:5.1f}s score={r:.2f} | {heard.strip()[:90]}  [{time.time() - t0:.0f}s]', flush=True)
print('DONE', round(time.time() - t0))
