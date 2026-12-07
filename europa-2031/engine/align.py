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

# Subtitle words come from Whisper, which mishears names and writes numbers its own way ("rooted screens" for
# "Rūta's screens", "Savalki" for "Suwałki"). Map every line's heard words back onto the script's subtitle text,
# keeping Whisper's timings.
import difflib, re
def _n(s): return re.sub(r'[^a-z0-9]', '', s.lower())
by = {}
for w in words: by.setdefault(w['line'], []).append(w)
fixed = []
for x in tl['lines']:
    ws = by.get(x['id'])
    if not ws: continue
    sub = x['text'].split()
    sm = difflib.SequenceMatcher(None, [_n(w['w']) for w in ws], [_n(s) for s in sub], autojunk=False)
    out = []
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == 'equal':
            out += [dict(ws[i1 + k], w=sub[j1 + k]) for k in range(i2 - i1)]
        elif op == 'delete':
            continue
        elif i2 > i1:                   # replace: spread the script words over the heard span
            s0, e0, n = ws[i1]['s'], ws[i2 - 1]['e'], j2 - j1
            out += [dict(w=sub[j1 + k], s=round(s0 + (e0 - s0) * k / n, 3), e=round(s0 + (e0 - s0) * (k + 1) / n, 3), line=x['id'])
                    for k in range(n)]
        else:                           # insert: script words Whisper missed, squeezed after the previous word
            prev = out[-1]['e'] if out else ws[0]['s']
            nxt = ws[i1]['s'] if i1 < len(ws) else prev + 0.3 * (j2 - j1)
            n = j2 - j1
            out += [dict(w=sub[j1 + k], s=round(prev + (nxt - prev) * k / n, 3), e=round(prev + (nxt - prev) * (k + 1) / n, 3), line=x['id'])
                    for k in range(n)]
    fixed += out
json.dump(fixed, open('words.json', 'w'), indent=0)
print('subtitle words mapped to script text:', len(fixed))
