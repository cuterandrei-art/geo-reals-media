"""Vocea judecatorului (Chatterbox Turbo, MIT), verificata cu Whisper: python narr.py EPDIR"""
import sys,os,re,time,difflib,numpy as np,soundfile as sf,torch,librosa
ep=sys.argv[1]; sys.path.insert(0,ep); from script import L
from chatterbox.tts_turbo import ChatterboxTurboTTS
from faster_whisper import WhisperModel
torch.set_num_threads(2); O=ep+'/narr'; os.makedirs(O,exist_ok=True)
m=ChatterboxTurboTTS.from_pretrained(device='cpu'); m.prepare_conditionals('/home/claude/mt/assets/ref_judge.wav'); w=WhisperModel('base.en',device='cpu',compute_type='int8')
W1={'0':'zero','2':'two','3':'three','42':'forty two','13':'thirteen','14':'fourteen','16':'sixteen','27':'twenty seven','28':'twenty eight'}
nm=lambda s:[t for x in re.sub(r'[^a-z0-9 ]',' ',s.lower().replace('-',' ')).split() for t in W1.get(x,x).split()]
def score(a,t):
    h=' '.join(s.text for s in w.transcribe(librosa.resample(a,orig_sr=m.sr,target_sr=16000),vad_filter=True,condition_on_previous_text=False)[0]); return difflib.SequenceMatcher(None,nm(t),nm(h)).ratio(),h.strip()
t0=time.time()
for id_,who,at,text,o in L:
    p=f'{O}/{id_}.wav'
    if who!='J' or os.path.exists(p): continue
    sp=text; best=None
    for k in range(3):
        torch.manual_seed(500+k*31+len(text)); a=m.generate(sp,temperature=.72 if k else .78).squeeze(0).numpy(); r,h=score(a,text)
        if best is None or r>best[0]: best=(r,a,h)
        if r>=.86 or (len(text)<22 and r>=.6): break
    r,a,h=best
    # taie linistea si zgomotele de la capat
    e=np.convolve(np.abs(a),np.ones(480)/480,'same'); on=np.where(e>.012)[0]
    if len(on): a=a[max(0,on[0]-900):min(len(a),on[-1]+2600)]
    sf.write(p,a,m.sr); print(f'{id_} {len(a)/m.sr:.1f}s {r:.2f} | {h[:120] if r<.9 else ""} [{time.time()-t0:.0f}s]',flush=True)
print('NARR_DONE',flush=True)
