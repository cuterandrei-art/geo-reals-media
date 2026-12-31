"""Muzica originala, baroc-ironica: python3 music.py -> music/*.wav (48 kHz mono-compatibil). Fara melodii cunoscute."""
import numpy as np, pretty_midi as pm, subprocess, os, soundfile as sf
O='/home/claude/mt/music/'; SF='/usr/share/sounds/sf2/FluidR3_GM.sf2'; os.makedirs(O,exist_ok=True)
N={'C':0,'C#':1,'Db':1,'D':2,'Eb':3,'E':4,'F':5,'F#':6,'G':7,'G#':8,'Ab':8,'A':9,'Bb':10,'B':11}
def ch(s):
    r=s.rstrip('m7o'); q=s[len(r):]; b=N[r]; t=[0,3,7] if q.startswith('m') else [0,3,6] if q=='o' else [0,4,7]
    if q=='7': t=[0,4,7,10]
    return b,t
class Song:
    def __init__(s,bpm,beats): s.bpm=bpm; s.b=beats; s.m=pm.PrettyMIDI(initial_tempo=bpm); s.i={}; s.sp=60/bpm
    def ins(s,p,name=None,drum=False):
        k=name or p
        if k not in s.i: s.i[k]=pm.Instrument(p,is_drum=drum); s.m.instruments.append(s.i[k])
        return s.i[k]
    def n(s,p,pitch,t,d,v,name=None,drum=False,rng=np.random.default_rng(5)):
        h=rng.normal(0,.006); st=max(0,t*s.sp+h); s.ins(p,name,drum).notes.append(pm.Note(int(np.clip(v+rng.integers(-5,6),8,120)),int(pitch),st,st+d*s.sp))
    def save(s,name,tail=2.5,gain=.5):
        s.m.write(O+name+'.mid'); subprocess.run(['fluidsynth','-ni','-g',str(gain),'-R','1','-C','0','-r','48000','-F',O+name+'_raw.wav',SF,O+name+'.mid'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        a,sr=sf.read(O+name+'_raw.wav'); a=a/np.max(np.abs(a))*.8; sf.write(O+name+'.wav',a.astype(np.float32),sr); os.remove(O+name+'_raw.wav'); print(name,round(len(a)/sr,1),'s',flush=True)
def near(pc,c): return min((pc+12*k for k in range(1,9)),key=lambda x:abs(x-c))
def voicing(c,center): b,t=ch(c); return sorted(near((b+x)%12,center) for x in t)
def melody(prog,beats,rng,center=74,dens=1.):
    """linie simpla: note din acord pe timpi, treceri intre ele, motiv ritmic repetat"""
    out=[]; scale=[2,4,5,7,9,10,1]; last=center; mot=[(0,1),(1,.5),(1.5,.5),(2,1)] if beats==3 else [(0,1.5),(1.5,.5),(2,.5),(2.5,.5),(3,1)]
    for k,c in enumerate(prog):
        b,t=ch(c); tones=[(b+x)%12 for x in t]
        for j,(o,d) in enumerate(mot):
            if k%4==3 and j>1: continue
            if j==0 or rng.random()<.45: q=near(tones[rng.integers(len(tones))],last+rng.choice([-2,0,2,3]))
            else: q=near(scale[(rng.integers(7))],last+rng.choice([-2,-1,1,2]))
            while q>center+11: q-=12
            while q<center-10: q+=12
            if rng.random()<dens: out.append((k*beats+o,d*.92,q))
            last=q
    return out
FOL=['Dm','A','Dm','C','F','C','Dm','A','Dm','A','Dm','C','F','C','A7','Dm']
LAM=['Dm','C','Bb','A','Dm','Gm','A','Dm']; WAR=['Dm','Dm','Bb','C','Dm','F','Gm','A']; MID=['Gm','Dm','Eb','D','Gm','Cm','D7','Gm']; MAJ=['D','A','Bm','F#m','G','D','G','A']
def court():
    s=Song(76,3); rng=np.random.default_rng(1)
    for r in range(2):
        for k,c in enumerate(FOL):
            t=(r*16+k)*3; b,_=ch(c); lo=near(b,40)
            for p in voicing(c,60): s.n(48,p,t,2.9,62)
            for j,p in enumerate(voicing(c,67)): s.n(6,p,t+j*.04,1.4,70); s.n(6,p,t+2,.8,54)
            s.n(43,lo,t,2.8,74); s.n(42,lo+12,t,2.8,60); s.n(47,38 if c!='A' and c!='A7' else 45,t,1,72 if k%4==0 else 46)
            if k%8==7: s.n(47,45,t+2,.5,60); s.n(47,45,t+2.5,.5,70)
        for t,d,q in melody(FOL,3,rng,74,.95): s.n(48 if r else 6,q,t+r*48,d,66,'mel%d'%r)
    s.save('court')
def game(seed=2,bpm=126,name='game'):
    s=Song(bpm,3); rng=np.random.default_rng(seed); P=FOL+[x for x in ['Gm','D7','Gm','F','Bb','F','Gm','D7','Gm','D7','Gm','F','Bb','F','A7','Dm']]
    for r in range(3):
        for k,c in enumerate(P):
            t=(r*32+k)*3; b,_=ch(c); lo=near(b,43); V=voicing(c,64)
            s.n(45,lo,t,.5,82); s.n(45,V[0],t+1,.4,60); s.n(45,V[1],t+1,.4,60); s.n(45,V[1],t+2,.4,62); s.n(45,V[-1],t+2,.4,62)
            if r>0:
                ar=[0,1,2,1,2,1]
                for j,a in enumerate(ar): s.n(6,V[a%len(V)]+12*(j%2 and r==2),t+j*.5,.45,50+6*(j==0))
            if r==2: s.n(70,lo+12,t,.7,66); s.n(70,V[0]-12,t+2,.5,54)
            s.n(0,37,t+1,.2,34,'dr',True); s.n(0,37,t+2,.2,40,'dr',True)
            if k%8==7: s.n(47,45,t+1.5,.4,54); s.n(47,45,t+2,.4,60); s.n(47,45,t+2.5,.4,66)
        for t,d,q in melody(P,3,rng,76 if r%2 else 72,.8): s.n([73,6,68][r],q,t+r*96,d*.7,62,'mel%d'%r)
    s.save(name)
def battle(seed=4,bpm=136,prog=LAM,name='battle'):
    s=Song(bpm,4); rng=np.random.default_rng(seed); L=len(prog)
    for r in range(8):
        for k,c in enumerate(prog):
            t=(r*L+k)*4; b,_=ch(c); lo=near(b,38); V=voicing(c,57)
            for j in range(8):
                s.n(48,V[[0,1,2,1,0,2,1,2][j]%len(V)],t+j*.5,.26,72 if j%4==0 else 52,'st')
                if r%2: s.n(42,lo+12,t+j*.5,.3,64 if j%2==0 else 44,'ce')
            s.n(43,lo,t,1.6,78); s.n(43,lo,t+2,1.4,66); s.n(47,38,t,.8,74); s.n(47,38,t+2.5,.4,52)
            if r>=2:
                for j,v in ((0,60),(1,34),(1.5,40),(2,54),(3,36),(3.5,44)): s.n(0,38,t+j,.1,v,'dr',True)
                s.n(0,36,t,.2,72,'dr',True); s.n(0,36,t+2,.2,60,'dr',True)
            if r in(2,3,6,7):
                for p in voicing(c,60): s.n(60,p,t,3.6,50)
            if k==L-1: 
                for j in range(4): s.n(47,45,t+3+j*.25,.25,50+j*8)
        if r%4==0: s.n(0,49,r*L*4,2,64,'dr',True)
        if r>0:
            for t,d,q in melody(prog,4,rng,74 if r%2 else 69,.85): s.n([48,60,48,61][r%4],q,t+r*L*4,d,70,'mel%d'%(r%4))
    s.save(name)
def tension():
    s=Song(84,4); P=['Dm','Dm','Bb','Bb','Gm','Gm','A','A']; rng=np.random.default_rng(9)
    for r in range(3):
        for k,c in enumerate(P):
            t=(r*8+k)*4; b,_=ch(c); lo=near(b,38)
            for p in voicing(c,58+r*3): s.n(44,p,t,3.95,44+6*r)
            s.n(43,lo,t,3.9,62)
            for j in (0,.5): s.n(47,38,t+j,.4,64-14*(j>0)); s.n(47,38,t+2+j,.4,54-12*(j>0))
            for j in rng.choice(8,3,replace=False): s.n(6,voicing(c,78)[rng.integers(3)],t+j*.5,.4,46)
            if k%4==3: s.n(14,near(b,62),t,3,48)
    s.save('tension')
def triumph():
    s=Song(112,4); rng=np.random.default_rng(12)
    for r in range(2):
        for k,c in enumerate(MAJ):
            t=(r*8+k)*4; b,_=ch(c); lo=near(b,40); V=voicing(c,62)
            for p in V: s.n(61,p,t,1.8,68); s.n(61,p,t+2,.9,60); s.n(61,p,t+3,.9,64); s.n(48,p+12,t,3.9,60)
            s.n(43,lo,t,3.8,78); s.n(47,38 if c in('D','G','Bm') else 45,t,1,84); s.n(47,45,t+3,.4,56); s.n(47,45,t+3.5,.4,64)
            for j in range(8): s.n(6,V[j%len(V)]+12,t+j*.5,.4,46)
        s.n(0,49,r*32,2,72,'dr',True)
        for t,d,q in melody(MAJ,4,rng,76,.95): s.n(56,q,t+r*32,d,72,'mel')
    for p in voicing('D',62)+[38,50]: s.n(61,p,64,4,84); s.n(48,p+12,64,4,70)
    s.n(47,38,64,3,96); s.save('triumph')
if __name__=='__main__':
    court(); game(2,126,'game1'); battle(4,136,LAM,'battle1'); tension(); battle(8,148,WAR,'battle2'); game(21,138,'game2'); battle(15,142,MID,'battle3'); triumph()
