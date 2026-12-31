"""Se aude vocea peste muzica? Whisper pe mixul final, comparat cu textul: venv/python hear.py DIR"""
import sys,json,re,difflib,numpy as np,soundfile as sf,librosa
from faster_whisper import WhisperModel
d=sys.argv[1]; T=json.load(open(d+'/timeline.json')); a,sr=sf.read(d+'/mix.wav'); a=librosa.resample(a.mean(1).astype(np.float32),orig_sr=sr,target_sr=16000); m=WhisperModel('base.en',device='cpu',compute_type='int8')
N={'0':'zero','2':'two','3':'three'}; nm=lambda s:re.sub(r'[^a-z ]',' ',re.sub(r'\d[\d,]*',' ',s.lower().replace('-',' '))).split()
num=set('zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty thirty forty fifty sixty seventy eighty ninety hundred thousand million and'.split()); bad=[]
for l in T['lines']:
    x=a[int(max(0,l['start']-.25)*16000):int((l['start']+l['dur']+.3)*16000)]; h=' '.join(s.text for s in m.transcribe(x,condition_on_previous_text=False)[0]); p=[w for w in nm(l['text']) if w not in num]; q=[w for w in nm(h) if w not in num]; r=difflib.SequenceMatcher(None,p,q).ratio() if p else 1
    if r<.85: bad.append((l['id'],round(r,2),h.strip()[:120]))
print('replici',len(T['lines']),'neclare',len(bad)); [print(b) for b in bad]
