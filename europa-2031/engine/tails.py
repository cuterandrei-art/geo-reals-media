"""cut stray noises after the last word of a narrator line (Chatterbox sometimes adds a breath or half a syllable)"""
import soundfile as sf,numpy as np,glob,os,re,shutil,sys
from faster_whisper import WhisperModel
from script import LINES
m=WhisperModel('base.en',device='cpu',compute_type='int8'); os.makedirs('audio/narr_raw',exist_ok=True)
nz=lambda s: re.sub(r'[^a-z0-9 ]','',s.lower().replace('-',' ')).split()
def hear(a,sr):
    b=np.interp(np.linspace(0,len(a)-1,int(len(a)*16000/sr)),np.arange(len(a)),a).astype('float32'); b=np.concatenate([b,np.zeros(4000,'float32')])
    return nz(''.join(s.text for s in m.transcribe(b,beam_size=5,condition_on_previous_text=False)[0]))
for l in LINES:
    if l[1]!='N' or (len(sys.argv)>1 and l[0] not in sys.argv[1:]): continue
    p=f'audio/narr/{l[0]}.wav'; q=f'audio/narr_raw/{l[0]}.wav'
    if not os.path.exists(q) or len(sys.argv)>1: shutil.copy(p,q)
    a,sr=sf.read(q,dtype='float32'); h=int(.01*sr); n=len(a)//h; r=np.sqrt((a[:n*h].reshape(n,h)**2).mean(1)); db=20*np.log10(r/r.max()+1e-9); on=db>-38; segs=[]; i=0
    while i<n:
        if on[i]:
            j=i
            while j<n and (on[j] or on[j:j+5].any()): j+=1
            segs.append((i,j)); i=j
        else: i+=1
    exp=nz(l[3])[-1]; exp2=nz(l[4])[-1]; cut=None
    for k in range(1,3):
        if len(segs)<=k: break
        s,e=segs[-1]
        if e-s>45 or db[s:e].max()>-9: break
        c=(segs[-2][1]+3)*h; w=hear(a[:c],sr)
        if w and w[-1] in (exp,exp2,exp.rstrip('s')) and (w[-1]!=exp.rstrip('s') or exp==w[-1]): cut=c; segs.pop()
        else: break
    if cut: b=a[:cut].copy(); f=int(.02*sr); b[-f:]*=np.linspace(1,0,f); sf.write(p,b,sr); print(l[0],'cut',round((len(a)-cut)/sr,2),'last word',exp)
