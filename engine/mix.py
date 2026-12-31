"""Sunetul episodului: voci, muzica sub voce, efecte sintetizate. python3 mix.py EPDIR [cues.json]"""
import sys,json,math,os,subprocess,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve,resample_poly
from numba import njit
SR=48000; rng=np.random.default_rng(7)
def bq(x,kind,f,n=2): return sosfilt(butter(n,f,kind,fs=SR,output='sos'),x)
def db(v): return 10**(v/20)
@njit(cache=True)
def follow(x,a,r):
    y=np.empty_like(x); e=0.
    for i in range(len(x)):
        v=x[i]; k=a if v>e else r; e+=(v-e)*k; y[i]=e
    return y
def lufs(x):
    import pyloudnorm as pn; return pn.Meter(SR).integrated_loudness(x)
def comp(x,th=-22,ratio=3.,att=.006,rel=.12):
    e=follow(np.abs(x),1-math.exp(-1/(att*SR)),1-math.exp(-1/(rel*SR))); d=20*np.log10(e+1e-6); g=np.where(d>th,(th-d)*(1-1/ratio),0.); return x*10**(g/20)
def shelf(x,f,g): # intarire usoara de banda
    return x+bq(bq(x,'high',f*.7),'low',f*1.5)*(db(g)-1)
def ir(rt,lp,n=None):
    n=int(rt*SR*1.1); t=np.arange(n)/SR; h=rng.standard_normal((2,n))*np.exp(-6.9*t/rt); h=np.stack([bq(c,'low',lp) for c in h]); h[:,:int(.008*SR)]=0; return h/np.sqrt((h**2).sum(1,keepdims=True))
ROOM=ir(.45,5000); HALL=ir(1.3,3800)
def verb(x,h,w): # mono -> stereo
    d=np.pad(x,(0,h.shape[1]-1)); return np.stack([d+fftconvolve(x,c)*w for c in h])
# ---------- efecte
def tt(d): return np.arange(int(d*SR))/SR
def gavel(v=1.):
    t=tt(.4); x=sum(a*np.exp(-t/q)*np.sin(2*np.pi*f*t+f) for f,q,a in ((172,.07,.9),(395,.05,1),(680,.032,.7),(1190,.018,.5),(2100,.009,.35))); x+=bq(rng.standard_normal(len(t)),'high',1500)*np.exp(-t/.004)*.55; return verb(x*v*.42,HALL,.32)
def stamp(v=1.):
    t=tt(.35); x=bq(rng.standard_normal(len(t)),'low',950)*np.exp(-t/.03)*1.5+np.sin(2*np.pi*(52*t+3.2*(1-np.exp(-t/.05))))*np.exp(-t/.09); return verb(x*v*.45,ROOM,.25)
def bell(notes,gap=.085,v=1.):
    o=np.zeros(int(2.4*SR))
    for k,n in enumerate(notes):
        f=440*2**((n-69)/12); t=tt(2.0); x=sum(a*np.exp(-t/q)*np.sin(2*np.pi*f*r*t) for r,q,a in ((1,.55,1),(2.0,.35,.45),(2.76,.2,.28),(5.4,.08,.14))); i=int(k*gap*SR); o[i:i+len(x)]+=x*.3
    return verb(o*v*.4,HALL,.3)
def horn(v=1.,f0=87.3):
    t=tt(1.9); e=np.minimum(1,t/.16)*np.minimum(1,(1.9-t)/.5); x=0
    for f in (f0,f0*1.26): x=x+sum(np.sin(2*np.pi*f*k*t+k*.7)/k for k in range(1,9))
    return verb(bq(x*e,'low',520)*.16*v,HALL,.45)
def whoosh(d=.6,v=1.,up=True):
    t=tt(d); n=rng.standard_normal(len(t)); p=t/d if up else 1-t/d; x=bq(bq(n,'high',250),'low',700)*(1-p)+bq(bq(n,'high',1200),'low',3800)*p*.8; return verb(x*np.sin(np.pi*np.clip(t/d,0,1))**2*.3*v,ROOM,.2)
def pop(v=1.):
    t=tt(.09); return verb(np.sin(2*np.pi*(520*t+9*(1-np.exp(-t/.02))))*np.exp(-t/.022)*.5*v,ROOM,.15)
def drum(v=1.):
    t=tt(1.1); x=np.sin(2*np.pi*(46*t+4.5*(1-np.exp(-t/.06))))*np.exp(-t/.33)+bq(rng.standard_normal(len(t)),'low',300)*np.exp(-t/.06)*.8; return verb(x*.55*v,HALL,.3)
def put(o,x,t,g=1.):
    i=int(t*SR)
    if i<0: x=x[:,-i:]; i=0
    n=min(x.shape[1],o.shape[1]-i)
    if n>0: o[:,i:i+n]+=x[:,:n]*g
def voices(ep,T,N):
    J=np.zeros(N); A=np.zeros((2,N))
    for l in T['lines']:
        x,sr=sf.read(f"{ep}/narr/{l.get('wav',l['id'])}.wav"); x=resample_poly(x,SR,sr); j=l['who']=='J'
        x=bq(x,'high',72 if j else 110); x=shelf(x,3400,2.2 if j else 1.2); x=shelf(x,170,1.5) if j else x; x=comp(x); f=x[:len(x)//480*480].reshape(-1,480); r=np.sqrt((f**2).mean(1)); a=r>max(r.max()*.12,1e-4); x*=db(-19.5 if j else -20.5)/np.sqrt((r[a]**2).mean()); x=np.tanh(x*1.05)
        k=min(len(x),400); x[:k]*=np.linspace(0,1,k); x[-k:]*=np.linspace(1,0,k); i=int(l['start']*SR); n=min(len(x),N-i)
        if j: J[i:i+n]+=x[:n]
        put(A,verb(x,ROOM,.055 if j else .11),l['start'])
    return J,A
def music(cues,N,dirm='/home/claude/mt/music/'):
    """cues: [(timp, piesa, castig dB)]"""
    M=np.zeros((2,N)); X=1.3; C=cues+[(N/SR+X,None,0)]
    for (a,k,g),(b,_,_) in zip(C,C[1:]):
        if not k: continue
        x,sr=sf.read(f'{dirm}{k}.wav'); x=(x if x.ndim==2 else np.stack([x,x],1)).T; h_=SR//4; r_=np.sqrt((x[:,:x.shape[1]//h_*h_].reshape(2,-1,h_)**2).mean((0,2))); x=x[:,:(np.flatnonzero(r_>db(-46))[-1]+1)*h_]; x=x*db(-21-lufs(x.T)+g); a0=max(0,a-X/2); L=int((min(b+X/2,N/SR)-a0)*SR); f=int(1.6*SR); y=x[:,:L]
        while y.shape[1]<L: w=np.linspace(0,1,f); y=np.concatenate([y[:,:-f],y[:,-f:]*np.sqrt(1-w)+x[:,:f]*np.sqrt(w),x[:,f:]],1)
        y=y[:,:L].copy(); n=min(int(X*SR),L//2); w=np.linspace(0,1,n)
        if a>.5: y[:,:n]*=np.sqrt(w)
        y[:,-n:]*=np.sqrt(1-w); put(M,y,a0)
    return M
def duck(V,M,deep=11.):
    h=480; v=np.abs(V).max(0); k=len(v)//h; r=np.sqrt((v[:k*h].reshape(k,h)**2).mean(1)); act=(r>db(-42)).astype(float); act=np.convolve(act,np.ones(18),'same')>0; e=follow(act.astype(float),1-math.exp(-h/(.10*SR)),1-math.exp(-h/(.55*SR))); g=10**(-deep*np.interp(np.arange(M.shape[1]),np.arange(k)*h+h/2,e)/20); return M*g
def master(mix,out):
    x=np.tanh(mix*.92)/.92; pk=np.abs(x).max(); x=x/max(1,pk/.98); w=out[:-4]+'_raw.wav'; sf.write(w,x.T,SR,subtype='PCM_24')
    r=subprocess.run(['ffmpeg','-hide_banner','-i',w,'-af','loudnorm=I=-14:TP=-1.2:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr; j=json.loads(r[r.rindex('{'):r.rindex('}')+1])
    subprocess.run(['ffmpeg','-y','-v','error','-i',w,'-af',f"loudnorm=I=-14:TP=-1.2:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true",'-ar',str(SR),out],check=True); os.remove(w); print('masterizat',{k:j[k] for k in('input_i','input_tp','input_lra','output_i','output_tp')})
CUES=[('c1','tension',0),('T','court',1),('p1','game1',0),('a7','battle1',0),('a15','tension',0),('a18','battle2',0),('b4','game2',0),('d1','battle3',0),('d9','tension',0),('d11','battle1',0),('e2','game1',0),('e7','battle2',0),('f1','battle3',0),('f5','tension',0),('f7','battle1',0),('g3','tension',0),('v1','triumph',1),('v5','court',1)]
if __name__=='__main__':
    ep=sys.argv[1]; T=json.load(open(ep+'/timeline.json')); N=int(T['total']*SR); L={l['id']:l for l in T['lines']}; J,V=voices(ep,T,N); sf.write(ep+'/voice_j.wav',J.astype(np.float32),SR)
    sys.path.insert(0,'/home/claude/mt/engine'); from render import Show; import hud; s=Show(ep); X=np.zeros((2,N)); a=T['title'][0]
    put(X,whoosh(.7),a-.45); [put(X,gavel(v),a+d) for d,v in ((.55,.85),(1.05,.85),(1.55,1.15))]; put(X,drum(.7),a+1.55); put(X,whoosh(.5,.7),T['title'][1]-.3)
    for l in T['lines']:
        if l.get('card'): put(X,stamp(.55),l['start']+.25)
        if l.get('hit'): put(X,gavel(1.),l['start']+l['hit'])
    bg=L['bg']; put(X,gavel(1.15),bg['start']+bg['dur']+.05); put(X,drum(.9),bg['start']+bg['dur']+.05)
    B=hud.banners(s); last=-9
    for b0,b1,k,x in B:
        if k=='fall': put(X,whoosh(.35,.5),b0-.1); put(X,stamp(.95),b0+.42); put(X,drum(.55+min(.4,x[2]/400)),b0+.02)
        else: put(X,bell((72,76,79,84),v=.8),b0+.12)
    for tt_,a_,b_,v_,al in s.falls:
        if tt_-last>.22 and v_<24: put(X,pop(.5),tt_); last=tt_
    for tt_,A_,b_ in s.apps:
        if len(A_)==1: put(X,bell((79,84),v=.42),tt_+.05)
    for i,(tt_,c) in enumerate(s.leads):
        if tt_>T['war0']+2: put(X,bell((67,74),.07,.4),tt_)
    for id_ in ('a15','d9','f3','f5'): put(X,horn(.8),L[id_]['start']-.15)
    put(X,drum(.8),L['v1']['start']+.1); put(X,gavel(1.1),L['v6']['start']-.25+0.02)
    M=music([(0 if c=='c1' else a if c=='T' else L[c]['start']-.3,k,g) for c,k,g in CUES],N); M=duck(V,M); mix=V+M+X*db(-3); f=int(.8*SR); mix[:,-f:]*=np.linspace(1,0,f); print('voce',round(lufs(V.T),1),'muzica',round(lufs(M.T),1),'efecte',round(lufs(X.T),1)); master(mix,ep+'/mix.wav')
