"""Timpii cuvintelor (Whisper) pentru subtitrari: /home/claude/tts2/venv/bin/python words.py DIR -> words.json"""
import sys,json,glob,os,numpy as np,soundfile as sf,librosa
from faster_whisper import WhisperModel
d=sys.argv[1]; m=WhisperModel('base.en',device='cpu',compute_type='int8'); o={}
for p in sorted(glob.glob(d+'/narr/*.wav')):
    a,sr=sf.read(p); a=librosa.resample(a.astype(np.float32),orig_sr=sr,target_sr=16000); o[os.path.basename(p)[:-4]]=[(w.word.strip(),round(w.start,3),round(w.end,3)) for s in m.transcribe(a,word_timestamps=True,condition_on_previous_text=False)[0] for w in s.words]
json.dump(o,open(d+'/words.json','w')); print(len(o))
