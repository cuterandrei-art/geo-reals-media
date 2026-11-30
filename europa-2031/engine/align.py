"""Word timings for English lines (per line, with faster-whisper). Foreign lines are timed by line."""
import json
import numpy as np, soundfile as sf
from faster_whisper import WhisperModel

m = WhisperModel('base.en', device='cpu', compute_type='int8')
tl = json.load(open('timeline.json'))
words = []
for x in tl['lines']:
    if x['kind'] in ('card', 'chapter') or x.get('orig'):
        continue
    a, sr = sf.read(f"audio/{x['id']}.wav", dtype='float32')
    a16 = np.interp(np.linspace(0, len(a) - 1, int(len(a) * 16000 / sr)), np.arange(len(a)), a).astype(np.float32)
    segs, _ = m.transcribe(a16, word_timestamps=True, beam_size=5, condition_on_previous_text=False)
    txt = []
    for s in segs:
        txt.append(s.text.strip())
        for w in s.words:
            words.append(dict(w=w.word.strip(), s=round(x['start'] + w.start, 3), e=round(x['start'] + w.end, 3), line=x['id']))
    print(x['id'], '|', ' '.join(txt))
json.dump(words, open('words.json', 'w'), indent=0)
