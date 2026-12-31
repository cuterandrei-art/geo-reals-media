"""Randare: python3 render.py EPDIR OUT.mp4 [t0 t1] [--still t1,t2,...] [--v]   (16:9 implicit, --v = 9:16)"""
import sys, json, math, subprocess, time, numpy as np, cv2
from numba import njit
from scipy.interpolate import PchipInterpolator
from scipy import ndimage as ndi
sys.path.insert(0,'/home/claude/mt/engine'); import art
from art import text, flag, panel, blit, scaled, pre
from PIL import Image
D='/home/claude/mt/data/'; A='/home/claude/mt/assets/'; NEU,GREY=100,101
@njit(fastmath=True,cache=True)
def base(out,P,owx,tcap,LA,lsc,rel,seat,ssc,fx,fy,fs,fv,lv,atl,off,lw,lh,u0,v0,du,tick,mask,qm):
    H,W=P.shape; GH,GW=owx.shape; LH,LW=LA.shape; RH,RW=rel.shape; SH,SW=seat.shape[:2]
    for py in range(H):
        v=v0+py*du; v=min(max(v,2.),GH-3.)
        for px in range(W):
            u=u0+px*du; u=min(max(u,2.),GW-3.)
            x=u*lsc-.5; y=v*lsc-.5; ix=int(x); iy=int(y); a=x-ix; b=y-iy; ix=min(max(ix,0),LW-2); iy=min(max(iy,0),LH-2)
            la=((LA[iy,ix]*(1-a)+LA[iy,ix+1]*a)*(1-b)+(LA[iy+1,ix]*(1-a)+LA[iy+1,ix+1]*a)*b)/255.
            r=g=bl=0.
            if la<.995:
                x=u*ssc-.5; y=v*ssc-.5; ix=min(max(int(x),0),SW-2); iy=min(max(int(y),0),SH-2); a=x-ix; b=y-iy
                for c in range(3):
                    q=(seat[iy,ix,c]*(1-a)+seat[iy,ix+1,c]*a)*(1-b)+(seat[iy+1,ix,c]*(1-a)+seat[iy+1,ix+1,c]*a)*b
                    if c==0: r=q
                    elif c==1: g=q
                    else: bl=q
            if la>.02:
                x=u-.5; y=v-.5; ix=int(x); iy=int(y); a=x-ix; b=y-iy
                o0=owx[iy,ix]; o1=owx[iy,ix+1]; o2=owx[iy+1,ix]; o3=owx[iy+1,ix+1]; w0=(1-a)*(1-b); w1=a*(1-b); w2=(1-a)*b; w3=a*b
                best=-1; bw=-1.
                for k in range(4):
                    o=o0 if k==0 else o1 if k==1 else o2 if k==2 else o3
                    if o<0: continue
                    s=0.
                    if o0==o: s+=w0
                    if o1==o: s+=w1
                    if o2==o: s+=w2
                    if o3==o: s+=w3
                    if s>bw: bw=s; best=o
                if best<0: best=GREY
                P[py,px]=best if la>.4 else -1
                x=u*2-.5; y=v*2-.5; ix=min(max(int(x),0),RW-2); iy=min(max(int(y),0),RH-2); a=x-ix; b=y-iy
                h=((rel[iy,ix]*(1-a)+rel[iy,ix+1]*a)*(1-b)+(rel[iy+1,ix]*(1-a)+rel[iy+1,ix+1]*a)*b)/255.
                if best==GREY: cr,cg,cb=58.,66.,84.; m=.62+.76*h
                elif best==NEU: cr,cg,cb=132.,134.,138.; m=.62+.76*h
                elif best==mask:
                    # castigatorul ascuns: auriu cu semne de intrebare
                    qx=int(u*1.0+40*math.floor(v/92.))%92; qy=int(v)%92; q=qm[qy,qx]/255.
                    cr=226-150*q; cg=172-126*q; cb=52-10*q; m=.70+.62*h
                else:
                    l=lv[best]; w=lw[l]; hh=lh[l]; x=((u-fx[best])/fs[best]+.5)*w-.5; y=((v-fy[best])/fv[best]+.5)*hh-.5
                    x=min(max(x,0.),w-1.001); y=min(max(y,0.),hh-1.001); ix=int(x); iy=int(y); a=x-ix; b=y-iy; p=off[l]+(best*hh+iy)*w*3+ix*3; pd=p+w*3
                    cr=(atl[p]*(1-a)+atl[p+3]*a)*(1-b)+(atl[pd]*(1-a)+atl[pd+3]*a)*b; cg=(atl[p+1]*(1-a)+atl[p+4]*a)*(1-b)+(atl[pd+1]*(1-a)+atl[pd+4]*a)*b; cb=(atl[p+2]*(1-a)+atl[p+5]*a)*(1-b)+(atl[pd+2]*(1-a)+atl[pd+5]*a)*b
                    y_=.3*cr+.59*cg+.11*cb; cr=y_+(cr-y_)*.93; cg=y_+(cg-y_)*.93; cb=y_+(cb-y_)*.93; m=.60+.70*h
                cr=min(250.,cr*m); cg=min(250.,cg*m); cb=min(250.,cb*m)
                if best<NEU:
                    d=tick-tcap[int(v),int(u)]
                    if 0<=d<26: f=.5*(1-d/26.)**1.5; cr+=(255-cr)*f; cg+=(255-cg)*f; cb+=(245-cb)*f
                r=r*(1-la)+cr*la; g=g*(1-la)+cg*la; bl=bl*(1-la)+cb*la
            else: P[py,px]=-1
            out[py,px,0]=r; out[py,px,1]=g; out[py,px,2]=bl
@njit(fastmath=True,cache=True)
def edges(out,P,w):
    H,W=P.shape
    for y in range(w,H-w):
        for x in range(w,W-w):
            o=P[y,x]; c=0; s=0
            if o>=0:
                for k in range(8):
                    d=w if k<4 else max(1,w-1); dy=(d if k in(0,4,5) else -d if k in(1,6,7) else 0); dx=(d if k in(2,4,6) else -d if k in(3,5,7) else 0)
                    q=P[y+dy,x+dx]
                    if q!=o:
                        if q>=0: c+=1
                        else: s+=1
                if c>0: a=min(1.,c/3.)*.86
                elif s>0: a=min(1.,s/3.)*.55
                else: continue
                out[y,x,0]=out[y,x,0]*(1-a)+12*a; out[y,x,1]=out[y,x,1]*(1-a)+18*a; out[y,x,2]=out[y,x,2]*(1-a)+34*a
def ease(x): x=min(1,max(0,x)); return x*x*x*(x*(6*x-15)+10)
WIDE={'e3','e10','d3','a15','f3','e5','x6','y5'}
class Show:
    def __init__(s,ep,W=1920,H=1080,vert=False):
        s.ep=ep; s.W,s.H=W,H; s.vert=vert; b=np.load(D+'board.npz'); s.J=json.load(open(D+'board.json')); s.ids=s.J['ids']; s.n=len(s.ids); s.TL=json.load(open(ep+'/timeline.json'))
        s.home=b['home']; s.pop=b['pop'].astype(np.float64)/1000; s.GH,s.GW=s.home.shape; hi=np.unpackbits(b['landhi'])[:int(np.prod(b['lshape']))].reshape(b['lshape'])*255
        s.L3=hi; s.L15=cv2.resize(hi,(2880,1620),interpolation=cv2.INTER_AREA); s.L1=cv2.resize(hi,(1920,1080),interpolation=cv2.INTER_AREA); s.rel=b['relief']; sd=b['seadist'].astype(np.float32)
        sd=ndi.gaussian_filter(sd,2.0); k=np.exp(-sd/16.)[...,None]; k2=np.exp(-sd/70.)[...,None]; yy=np.linspace(0,1,s.GH)[:,None,None]
        sea=np.array([13,27,54.])*(1.08-.22*yy)+np.array([20,36,62.])*k2+np.array([18,40,62.])*k
        s.S1=np.clip(sea,0,255).astype(np.uint8); s.S2=cv2.resize(s.S1,(s.GW*2,s.GH*2),interpolation=cv2.INTER_CUBIC)
        land=s.home>=0; dst,idx=ndi.distance_transform_edt(~land,return_indices=True); m=(dst>0)&(dst<4.5); s.sea_i=np.flatnonzero(m); s.sea_n=(idx[0][m]*s.GW+idx[1][m])
        z=np.load(ep+'/sim.npz'); s.Tend=int(z['T']); s.ev=z['ev']; s.fix(z['ct'],z['ci'].astype(np.int64),z['co'])
        lw,lh,off,buf=[],[],[],[]; o=0
        for w in (640,320,160,80,40):
            h=w*3//4; lw.append(w); lh.append(h); off.append(o)
            for k in s.ids: buf.append(np.asarray(Image.open(f"{A}flags/{s.J['iso2'][k]}.png").convert('RGB').resize((w,h),Image.LANCZOS)).ravel())
            o+=w*h*3*s.n
        s.atl=np.concatenate(buf).astype(np.float32); s.lw=np.array(lw); s.lh=np.array(lh); s.off=np.array(off)
        q=Image.new('L',(92,92),0); from PIL import ImageDraw; ImageDraw.Draw(q).text((24,4),'?',font=art.font('A',58),fill=200); s.qm=np.asarray(q)
        s.cap=np.array([s.J['capxy'][k] for k in s.ids]); s.sp={}; s.reset(); s.setup()
    def fix(s,ct,ci,co):
        """celulele care trec la o tara deja eliminata copiaza istoria vecinului bun cel mai apropiat; ce ramane la final trece la castigator in val"""
        s.life=[]; up={}; D=[]
        for e in s.ev:
            if e[1]==1: up[int(e[2])]=int(e[0]); s.life.append((int(e[0]),int(e[2]),False))
            if e[1]==2: D.append((int(e[2]),up.pop(int(e[2])),int(e[0]))); s.life.append((int(e[0]),int(e[2]),True))
        D+=[(k,x,1<<30) for k,x in up.items()]; s.winner=w=[i for i in range(s.n) if i not in up][0]
        o=np.lexsort((ct,ci)); t,c,v=ct[o].astype(np.int64),ci[o],co[o]; te=np.where(np.append(c[1:]==c[:-1],False),np.append(t[1:],0),1<<30); late=np.zeros(len(t),bool)
        for a,td,tr in D: late|=(v==a)&(t>=td)&(t<tr)
        hh=s.home.ravel(); pl=(hh>=0)&(hh!=GREY); bc=np.unique(c[late]); g=pl.copy(); g[bc]=False; i=ndi.distance_transform_edt(~g.reshape(s.GH,s.GW),return_distances=False,return_indices=True); src=(i[0]*s.GW+i[1]).ravel()
        A1,A2,A3=[],[],[]
        for k in np.flatnonzero(late):
            z=src[c[k]]; a,b=np.searchsorted(c,z),np.searchsorted(c,z,side='right'); q=a+np.searchsorted(t[a:b],t[k],side='right'); A1.append(t[k]); A2.append(c[k]); A3.append(v[q-1] if q>a else hh[z])
            while q<b and t[q]<te[k]: A1.append(t[q]); A2.append(c[k]); A3.append(v[q]); q+=1
        t=np.concatenate([t[~late],np.array(A1,np.int64)]); c=np.concatenate([c[~late],np.array(A2,np.int64)]); v=np.concatenate([v[~late],np.array(A3,np.int16)]); k=np.lexsort((c,t)); t,c,v=t[k],c[k],v[k]
        fin=hh.copy(); fin[c]=v; r=np.flatnonzero(pl&(fin!=w)); cp=s.J['capxy']; d=np.array([math.hypot(q%s.GW-cp[s.ids[fin[q]]][0],q//s.GW-cp[s.ids[fin[q]]][1]) if fin[q]<s.n else 0 for q in r])
        print('celule corectate',int(late.sum()),'in',len(bc),'locuri; valul final',len(r),'castigator',s.ids[w],flush=True)
        t=np.concatenate([t,(s.Tend+2+d/.9).astype(np.int64)]); c=np.concatenate([c,r]); v=np.concatenate([v,np.full(len(r),w,np.int16)]); k=np.argsort(t,kind='stable'); s.ct,s.ci,s.co=t[k].astype(np.int32),c[k],v[k].astype(np.int16)
    def reset(s):
        s.own=s.home.copy(); s.of=s.own.ravel(); s.tcap=np.full((s.GH,s.GW),-9999,np.int32); s.tf=s.tcap.ravel(); s.p=0; s.pw=np.bincount(s.of[(s.of>=0)&(s.of<s.n)],weights=s.pop.ravel()[(s.of>=0)&(s.of<s.n)],minlength=s.n); s.tr=None; s.lab={}; s.tick=0; s.owx=s.own.copy()
    def go(s,tick):
        if tick<s.tick-1: s.reset()
        e=int(np.searchsorted(s.ct,tick,side='right'))
        if e>s.p:
            c=s.ci[s.p:e]; o=s.co[s.p:e]; tt=s.ct[s.p:e]
            # ultima schimbare per celula
            u,ix=np.unique(c[::-1],return_index=True); ix=len(c)-1-ix; new=o[ix]; old=s.of[u]; pp=s.pop.ravel()[u]
            m=(old>=0)&(old<s.n); s.pw-=np.bincount(old[m],weights=pp[m],minlength=s.n); s.pw+=np.bincount(new,weights=pp,minlength=s.n); s.of[u]=new; s.tf[u]=tt[ix]; s.p=e
        s.tick=tick; s.owx[:]=s.own; s.owx.ravel()[s.sea_i]=s.of[s.sea_n]
    def flags_tr(s,snap=False):
        d=s.own[::3,::3]; m=(d>=0)&(d<s.n); y,x=np.nonzero(m); o=d[m]; c=np.bincount(o,minlength=s.n).astype(float); c1=np.maximum(c,1); mx=np.bincount(o,weights=x,minlength=s.n)/c1; my=np.bincount(o,weights=y,minlength=s.n)/c1
        sx=np.sqrt(np.maximum(np.bincount(o,weights=(x-mx[o])**2,minlength=s.n)/c1,.2)); sy=np.sqrt(np.maximum(np.bincount(o,weights=(y-my[o])**2,minlength=s.n)/c1,.2))
        fw=np.maximum(sx*3.7*3,7); fh=np.maximum(sy*3.7*3,5); q=fw/fh/(4/3); fw=np.where(q<.5,fh*4/3*.5,fw); fh=np.where(q>2.1,fw/(4/3)/2.1,fh)
        t=np.stack([mx*3+1.5,my*3+1.5,fw,fh],1)
        if s.tr is None: s.tr=t.copy(); s.seen=c>0
        else:
            f=(~s.seen)&(c>0); s.tr[f]=t[f]; k=np.where(c>0,.09,0)[:,None]; s.tr+= (t-s.tr)*(1 if snap else k); s.seen=c>0
        s.cnt=c*9
    # ---------------------------------------------------------------- pregatirea elementelor
    def spr(s,k,f):
        if k not in s.sp:
            if len(s.sp)>2600: s.sp.clear()
            s.sp[k]=f()
        return s.sp[k]
    def T(s,t,f='A',z=40,c=(246,240,225),st=0,ls=0): return s.spr(('t',t,f,z,c,st,ls),lambda: text(t,f,z,c,st,ls=ls))
    def F(s,i,w): return s.spr(('f',i,w),lambda: flag(s.J['iso2'][s.ids[i]],w))
    def setup(s):
        T=s.TL; C=T['cold']; W=T['war']; s.fc=PchipInterpolator([a[0] for a in C],[a[1] for a in C]); s.fw=PchipInterpolator([a[0] for a in W],[a[1] for a in W])
        s.wt=np.linspace(W[0][0],W[-1][0],20000); s.wk=np.maximum.accumulate(s.fw(s.wt)); s.vt=lambda k: float(np.interp(k,s.wk,s.wt))
        nm=s.J['names']; s.nm=[nm[k] for k in s.ids]; s.capn=[s.J['cap'][k] for k in s.ids]
        # evenimente in timp video
        s.falls=[]; s.apps=[]; s.leads=[]; s.fleets=[]; al=s.n; s.count=[(0,al)]
        for e in s.ev:
            t,k,a,b,v,w=e; a,b=int(a),int(b)
            if k==1: al-=1; s.falls.append((s.vt(t),a,b,v/1000,al)); s.count.append((s.vt(t),al))
            elif k==2:
                al+=1; s.count.append((s.vt(t),al)); vt=s.vt(t)
                if s.apps and abs(s.apps[-1][0]-vt)<.05: s.apps[-1][1].append(a)
                else: s.apps.append((vt,[a],b))
            elif k==5: s.leads.append((s.vt(t),a))
            elif k==3:
                d=math.hypot(int(v)//s.GW-int(w)//s.GW,int(v)%s.GW-int(w)%s.GW); s.fleets.append((t,t+110+d*2.0,a,(int(v)%s.GW,int(v)//s.GW),(int(w)%s.GW,int(w)//s.GW)))
        # camera
        sys.path.insert(0,'/home/claude/mt/engine'); from prep import proj
        s.shots=[]
        for l in T['lines']:
            if l['cam']:
                x,y=proj(l['cam'][0],l['cam'][1]); z=l['cam'][2]
                if z<=1.001 and not s.vert: x,y=1010,540
                s.shots.append((l['start']-.35,float(x),float(y),z))
        s.nar=None
        try:
            import soundfile as sf; v,sr=sf.read(s.ep+'/voice_j.wav'); hop=sr//30; k=len(v)//hop; s.nar=np.sqrt((v[:k*hop].reshape(k,hop)**2).mean(1)+1e-9)
        except Exception as e: print('fara voce inca',e)
        import glob,os; s.jd={}
        for f in glob.glob(A+'judge/*.png'):
            im=Image.open(f); k=os.path.basename(f)[:-4]; s.jd[k]=(pre(im.resize((250,259),Image.LANCZOS)),pre(im.resize((720,747) if not s.vert else (440,457),Image.LANCZOS)))
        S=3; m=Image.new('L',(236*S,236*S),0); from PIL import ImageDraw; ImageDraw.Draw(m).ellipse((0,0,236*S-1,236*S-1),fill=255); s.cm=np.asarray(m.resize((236,236),Image.LANCZOS),np.float32)/255
        g=Image.new('RGBA',(252*S,252*S),(0,0,0,0)); ImageDraw.Draw(g).ellipse((4*S,4*S,248*S,248*S),outline=(232,178,58,255),width=7*S); s.ring=pre(g.resize((252,252),Image.LANCZOS))
        yy,xx=np.mgrid[0:236,0:236]/118.-1; r=np.sqrt(xx**2+(yy+.2)**2)[...,None]; s.cbg=(np.array([232,178,58.])*(1-.45*np.clip(r,0,1))/255*.92).astype(np.float32)
    def cam(s,t):
        a=None
        for k,(ts,x,y,z) in enumerate(s.shots):
            if t<ts: break
            if a is None: a=(x,y,z)
            else:
                nx=s.shots[k+1][0] if k+1<len(s.shots) else 1e9; d=min(2.6,max(1.5,(nx-ts)*.7)); e=ease((t-ts)/d); a=(a[0]+(x-a[0])*e,a[1]+(y-a[1])*e,math.exp(math.log(a[2])*(1-e)+math.log(z)*e))
        return a or (1010,540,1.)
    def line(s,t):
        for l in s.TL['lines']:
            if l['start']<=t<l['start']+l['dur']: return l
    def scene(s,t):
        T=s.TL
        if s.vert: return 'war'
        if t<T['title'][0]: return 'cold'
        if t<T['title'][1]: return 'title'
        sc='rules'
        for l in T['lines']:
            if l['start']-.4<=t and l['scene']!='cold': sc=l['scene']
        return sc
    def judge(s,t,big=0,hit=None):
        l=s.line(t); f=int(t*30); m=0
        if l and l['who']=='J' and s.nar is not None and f<len(s.nar):
            v=s.nar[min(f//2*2,len(s.nar)-1)]; m=0 if v<.012 else 1 if v<.05 else 2
            if m==2 and (f//5)%4==0: m=3
        b=((f+60)%131)<4 or ((f+200)%307)<4; g='n'
        if hit is not None: g='u' if hit<-.02 else 'd' if hit<.35 else 'n'
        e='c' if b else 'w' if l and l['id'] in WIDE else 'o'; k=f'{m}{e}{g}'
        if k not in s.jd: k=f'{min(m,1)}{e}{g}'
        return s.jd[k][big]
from hud import draw, frame_state
Show.frame_state=frame_state; Show.B=staticmethod(base); Show.E=staticmethod(edges)
def main():
    ep=sys.argv[1]; av=[a for a in sys.argv if not a.startswith('--')]; vert='--v' in sys.argv; W,H=(1080,1260) if vert else (1920,1080); OH=1920 if vert else 1080
    s=Show(ep,W,H,vert); out=np.zeros((H,W,3),np.float32); P=np.zeros((H,W),np.int16); FPS=30
    st=[a for a in sys.argv if a.startswith('--still=')]
    if st: ts=[float(x) for x in st[0][8:].split(',')]
    else:
        t0=float(av[3]) if len(av)>3 else 0; t1=float(av[4]) if len(av)>4 else s.TL['total']; f0,f1=round(t0*FPS),round(t1*FPS); ts=[f/FPS for f in range(f0,f1)]
        ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{OH}','-r',str(FPS),'-i','-',*([] if vert else ['-vf','scale=2560:1440:flags=lanczos']),'-c:v','libx264','-preset','veryfast','-crf','18' if vert else '20','-pix_fmt','yuv420p','-threads','2',av[2]],stdin=subprocess.PIPE)
        pre_t=[f/FPS for f in range(max(0,f0-75),f0)]
        for t in pre_t[:-30]: s.frame_state(t)
        for t in pre_t[-30:]: draw(s,t,out,P)
    T0=time.time()
    for k,t in enumerate(ts):
        if st:
            s.lab={}; s.ry={}
            for q in range(60): s.frame_state(t-2.7+q/30)
            for q in range(21): draw(s,t-.7+q/30,out,P)
        im=draw(s,t,out,P)
        if st: Image.fromarray(im).save(f'{ep}/still_{k:02d}.png')
        else: ff.stdin.write(im.tobytes())
        if k%300==299: print(f'{k+1}/{len(ts)} {(k+1)/(time.time()-T0):.1f} fps',flush=True)
    if not st: ff.stdin.close(); ff.wait()
    print('RENDER_OK',round(time.time()-T0),'s',flush=True)
if __name__=='__main__': main()
