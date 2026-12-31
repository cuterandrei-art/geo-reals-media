"""Reface replici neclare: python fixline.py EPDIR id:cuvant[,cuvant] ... (cuvintele trebuie auzite de Whisper)"""
import sys,re,numpy as np,soundfile as sf,torch,librosa
ep=sys.argv[1]; sys.path.insert(0,ep); from script import L
from chatterbox.tts_turbo import ChatterboxTurboTTS
from faster_whisper import WhisperModel
torch.set_num_threads(2); m=ChatterboxTurboTTS.from_pretrained(device='cpu'); m.prepare_conditionals('/home/claude/mt/assets/ref_judge.wav'); w=WhisperModel('base.en',device='cpu',compute_type='int8'); T={l[0]:l[3] for l in L}
for a in sys.argv[2:]:
    i,k=a.split(':'); k=k.lower().split(','); t=T[i]
    for s in range(6):
        torch.manual_seed(900+s*57); x=m.generate(t,temperature=.7).squeeze(0).numpy(); h=' '.join(z.text for z in w.transcribe(librosa.resample(x,orig_sr=m.sr,target_sr=16000),vad_filter=True,condition_on_previous_text=False)[0]); q=re.sub(r'[^a-z ]',' ',h.lower()).split(); ok=all(z in q for z in k); print(i,s,round(len(x)/m.sr,1),ok,h[:130],flush=True)
        if ok:
            e=np.convolve(np.abs(x),np.ones(480)/480,'same'); on=np.where(e>.012)[0]; x=x[max(0,on[0]-900):min(len(x),on[-1]+2600)]; sf.write(f'{ep}/narr/{i}.wav',x,m.sr); break
