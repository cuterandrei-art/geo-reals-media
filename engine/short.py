"""Short vertical: timeline + subtitrari pe cuvinte + sunet. python3 short.py DIR (foloseste sim.npz din episod)"""
import sys,os,json,re,shutil,numpy as np,soundfile as sf
d=os.path.abspath(sys.argv[1]); ep=os.path.dirname(d.rstrip('/')); sys.path.insert(0,d); from script import L,HEAD,CUES,END
if not os.path.exists(d+'/sim.npz'): os.symlink(ep+'/sim.npz',d+'/sim.npz')
def wav(i):
    p=f'{d}/narr/{i}.wav'
    if not os.path.exists(p) and os.path.exists(f'{ep}/narr/{i}.wav'): shutil.copy(f'{ep}/narr/{i}.wav',p)
    return p if os.path.exists(p) else None
MAXS=float(os.environ.get('MAXS',900)); out=[]; t=.12; prev=None
for i,who,at,text,o in L:
    p=wav(i); du=sf.info(p).duration if p else len(text.split())/2.6+.3
    if prev: t=max(t,prev[0]+(at-prev[1])/MAXS)
    out.append(dict(id=i,who=who,start=round(t,3),dur=round(du,3),at=at,text=text,scene='war',card=None,cam=o.get('cam'),spot=o.get('spot'))); prev=(t,at); t+=du+o.get('gap',.35)
total=round(t+.35,2); W=[]
for x in out:
    if not W or x['at']>W[-1][1]: W.append((x['start'] if W else 0,x['at']))
W.append((total,END))
# cuvinte: Whisper pe fiecare replica, aliniat la textul scris
caps=[]
m=json.load(open(d+'/words.json')) if os.path.exists(d+'/words.json') else {}
for x in out:
    ws=x['text'].split(); p=wav(x['id']); tm=None
    if m.get(x['id']):
        q=m[x['id']]
        if len(q)==len(ws): tm=[(w[1],w[2]) for w in q]
        elif q:
            c=np.cumsum([0]+[len(w) for w in ws])/sum(len(w) for w in ws); qc=np.cumsum([0]+[len(w[0]) for w in q]); qc=qc/qc[-1]; tt=[q[0][1]]+[w[2] for w in q]; e=np.interp(c,qc,tt); tm=list(zip(e[:-1],e[1:]))
    if tm is None: c=np.cumsum([0]+[len(w)+1 for w in ws]); c=c/c[-1]*x['dur']; tm=list(zip(c[:-1],c[1:]))
    g=[]
    for k,(w,(a,b)) in enumerate(zip(ws,tm)):
        g.append((w,round(x['start']+float(a),3),round(x['start']+float(b),3)))
        if len(g)>=4 or re.search(r'[.?!,:]$',w) and len(g)>=2 or sum(len(z[0])+1 for z in g)>17 or k==len(ws)-1: caps.append(dict(who=x['who'],w=g)); g=[]
S={x['id']:x['start'] for x in out}; H=[(0 if a==0 else S[a]-.1,total if b is None else S[b]-.1,p,q) for a,b,p,q in HEAD]
json.dump(dict(lines=out,total=total,title=[-9,-8.9],war0=-1,cold=[(-20,0),(-9,1)],war=W,fps=30,caps=caps,head=H,cues=[(S[a] if S[a]>.3 else 0,k,g) for a,k,g in CUES]),open(d+'/timeline.json','w'))
print('total',total,'s; replici',len(out),'subtitrari',len(caps),'viteze',[round((b[1]-a[1])/(b[0]-a[0])) for a,b in zip(W,W[1:])])
if '--mix' in sys.argv:
    from mix import *; T=json.load(open(d+'/timeline.json')); N=int(total*SR); J,V=voices(d,T,N); sf.write(d+'/voice_j.wav',J.astype(np.float32),SR); from render import Show; s=Show(d,1080,1260,True); X=np.zeros((2,N)); last=-9
    put(X,stamp(.8),0.02)
    for h in H[1:]: put(X,whoosh(.4,.7),h[0]-.2); put(X,stamp(.8),h[0]+.1)
    for a,b_,c,v,al in s.falls:
        if v>=20: put(X,drum(.5),a); put(X,gavel(.6),a+.05)
        elif a-last>.18: put(X,pop(.4),a); last=a
    for a,A_,b_ in s.apps:
        if len(A_)>1 or s.ids[A_[0]]=='LUX': put(X,bell((72,76,79,84),v=.6),a+.1)
    M=duck(V,music([tuple(c) for c in T['cues']],N),10); mix=V+M+X*db(-3); f=int(.25*SR); mix[:,-f:]*=np.linspace(1,0,f); master(mix,d+'/mix.wav')
