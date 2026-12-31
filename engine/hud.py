"""Tot ce sta peste harta: etichete, clasament, flux, bannere, judecator, cartonase"""
import math, numpy as np, cv2
from art import text, panel, blit, scaled, pre, flag, font
from PIL import Image, ImageDraw
CR=(246,240,225); GO=(232,178,58); RD=(214,58,62); GR=(86,190,120); DK=(13,20,38)
SH={'North Macedonia':'N. Macedonia','United Kingdom':'UK'}
RULES=[("PEOPLE ARE POWER","The more people you rule, the harder you push."),("LOSE YOUR CAPITAL, LOSE THE CASE","Whoever takes it gets your whole country."),("ONE APPEAL EACH","When an empire falls, its prisoners walk free. Once.")]
SPOT={'p3':'SMR','p4':'MCO','a2':'LUX','a2l':'LUX','b1l':'LUX','b7l':'LUX','b7j':'LUX','e1l':'LUX','e1j':'LUX','e2':'LUX','e3':'LUX','e3l':'LUX','g3':'ISL','g4':'ISL'}
def ez(x): x=min(1,max(0,x)); return 1-(1-x)**3
def mil(v): return f'{v:.0f}M' if v>=10 else f'{v:.1f}M' if v>=1 else f'{v*1000:.0f}K' if v>=.0005 else '0'
def frame_state(s,t):
    T=s.TL
    if t<T['title'][0]+.4: k=float(s.fc(min(t,T['title'][0]+.4)))
    elif t<T['war0']: k=0
    else: k=float(np.interp(t,s.wt,s.wk)); k+=max(0,t-s.wt[-1])*45
    s.al=np.ones(s.n,bool)
    for tt,i,up in s.life:
        if tt>k: break
        s.al[i]=up
    new=k<s.tick-1; s.go(k); s.flags_tr(snap=new)
def view(s,t):
    x,y,z=s.cam(t); W,H=s.W,s.H
    if s.vert: fx,fy=W/2,H*.52; z=max(z,H/(s.GH-2))
    else: fx,fy=1010+105*min(1,(z-1)/.3),540
    u0=x-fx/z; v0=y-fy/z; u0=min(max(u0,0),s.GW-W/z-1) if W/z<s.GW-1 else 0; v0=min(max(v0,0),s.GH-H/z-1) if H/z<s.GH-1 else 0
    return u0,v0,z
def ship(s,i):
    def mk():
        S=4; im=Image.new('RGBA',(64*S,64*S),(0,0,0,0)); d=ImageDraw.Draw(im); q=lambda *p:[(a*S,b*S) for a,b in p]
        d.line(q((30,12),(30,44)),fill=(246,240,225),width=4*S); f=Image.open(f"/home/claude/mt/assets/flags/{s.J['iso2'][s.ids[i]]}.png").convert('RGBA').resize((28*S,20*S)); im.paste(f,(32*S,10*S)); d.rectangle((32*S,10*S,60*S,30*S),outline=(13,20,38),width=2*S)
        d.polygon(q((6,42),(58,42),(50,56),(14,56)),fill=(246,240,225),outline=(13,20,38),width=3*S); d.rectangle((16*S,36*S,28*S,42*S),fill=(200,190,170),outline=(13,20,38),width=2*S); return pre(im.resize((64,64),Image.LANCZOS))
    return s.spr(('ship',i),mk)
def stamp(s,t,c=RD,z=44):
    def mk():
        f=font('A',z); w=int(f.getlength(t))+44; h=z+34; im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((3,3,w-4,h-4),10,outline=c+(255,),width=6,fill=(13,20,38,150)); d.text((22,8),t,font=f,fill=c+(255,)); return pre(im.rotate(6,expand=True,resample=Image.BICUBIC))
    return s.spr(('st',t,c,z),mk)
def banners(s):
    """coada: nu se suprapun"""
    if hasattr(s,'bn'): return s.bn
    q=[]; L=s.ids.index('LUX'); say={'a2':0}
    for (t,a,b,v,al) in s.falls:
        if v>=24 or (a==L and t<200): q.append((t+.05,2.7,'fall',(a,b,v)))
    for (t,A,b) in s.apps:
        if len(A)>=2 or L in A: q.append((t+.3,3.4,'app',(A,b)))
    q.sort(key=lambda x:x[0]); out=[]; e=0
    for t,d,k,x in q:
        t=max(t,e); 
        out.append((t,t+d,k,x)); e=t+d+.12
    s.bn=out; return out
def labels(s,u0,v0,z,t,force):
    f=round(t*30)
    if f%5==0 or not s.lab:
        d=s.own[::4,::4]
        for i in range(s.n):
            if s.cnt[i]<9: s.lab.pop(i,None); continue
            m=(d==i).astype(np.uint8); ys=np.flatnonzero(m.any(1)); xs=np.flatnonzero(m.any(0))
            if len(ys)==0: s.lab.pop(i,None); continue
            y0,y1,x0,x1=ys[0],ys[-1]+1,xs[0],xs[-1]+1; c=np.pad(m[y0:y1,x0:x1],1); dt=cv2.distanceTransform(c,cv2.DIST_L2,3); 
            old=s.lab.get(i)
            if old: # preferam sa ramanem aproape de vechea pozitie
                yy=int(np.clip(old[4]/4-y0+1,0,c.shape[0]-1)); xx=int(np.clip(old[3]/4-x0+1,0,c.shape[1]-1)); keep=dt[yy,xx]
            else: keep=0
            j=int(dt.argmax()); r=dt.ravel()[j]; yy2,xx2=divmod(j,c.shape[1])
            if old and keep>.78*r: tx,ty=old[3],old[4]; r=max(keep,.5*r)
            else: tx,ty=(xx2+x0-1)*4+2,(yy2+y0-1)*4+2
            if old: s.lab[i]=[old[0],old[1],old[2],tx,ty,r*4]
            else: s.lab[i]=[tx,ty,r*4,tx,ty,r*4]
    for v in s.lab.values():
        for a,b,k in ((0,3,.1),(1,4,.1),(2,5,.12)): v[a]+=(v[b]-v[a])*k
def draw(s,t,out,P):
    frame_state(s,t); W,H=s.W,s.H; sc=s.scene(t); T=s.TL; u0,v0,z=view(s,t); LUX=s.ids.index('LUX')
    LA,l=(s.L1,1.) if z<1.25 else (s.L15,1.5) if z<1.75 else (s.L3,3.); sea,ss=(s.S1,1.) if z<1.4 else (s.S2,2.)
    r=640/np.maximum(s.tr[:,2]*z,1e-3); lv=np.clip(np.floor(np.log2(np.maximum(r,1e-3))+.75),0,4).astype(np.int64)
    s.B(out,P,s.owx,s.tcap,LA,l,s.rel,sea,ss,s.tr[:,0],s.tr[:,1],s.tr[:,2],s.tr[:,3],lv,s.atl,s.off,s.lw,s.lh,u0,v0,1/z,s.tick,s.winner if sc=='cold' or (sc=='title' and t<T['title'][0]+.4) else -5,s.qm)
    s.E(out,P,2); im=np.clip(out,0,255).astype(np.uint8).copy(); to=lambda x,y:((x-u0)*z,(y-v0)*z); ln=s.line(t); lid=ln['id'] if ln else None; war=sc in('war','roster')
    # flote
    if sc in('war','cold') or t>T['war0']:
        for (a,b,i,p,q) in s.fleets:
            if not a<=s.tick<=b+10: continue
            f=min(1,(s.tick-a)/(b-a)); mx,my=(p[0]+q[0])/2,(p[1]+q[1])/2; dx,dy=q[0]-p[0],q[1]-p[1]; c=(mx-dy*.2,my+dx*.2) if dx<0 else (mx+dy*.2,my-dx*.2)
            pt=lambda w:((1-w)**2*p[0]+2*w*(1-w)*c[0]+w*w*q[0],(1-w)**2*p[1]+2*w*(1-w)*c[1]+w*w*q[1]); n=26
            for k in range(n):
                w0,w1=k/n,(k+.55)/n
                if w0>f: break
                x0,y0=to(*pt(w0)); x1,y1=to(*pt(min(w1,f))); cv2.line(im,(int(x0*8),int(y0*8)),(int(x1*8),int(y1*8)),(246,240,225),3,cv2.LINE_AA,3)
    if sc!='cold' and z*1.<9:
        for i in range(s.n):
            if s.own[s.cap[i][1],s.cap[i][0]]!=i: continue
            x,y=to(s.cap[i][0]+.5,s.cap[i][1]+.5)
            if not(0<x<W and 0<y<H) or s.cnt[i]*z*z<260: continue
            r_=4.2+1.2*(z-1); cv2.circle(im,(int(x*8),int(y*8)),int((r_+1.8)*8),DK,-1,cv2.LINE_AA,3); cv2.circle(im,(int(x*8),int(y*8)),int(r_*8),(255,255,255),-1,cv2.LINE_AA,3); cv2.circle(im,(int(x*8),int(y*8)),int(r_*3.6),RD,-1,cv2.LINE_AA,3)
    sp=(ln or {}).get('spot') or SPOT.get(lid)
    if sp and war:
        i=s.ids.index(sp); x,y=to(s.cap[i][0]+.5,s.cap[i][1]+.5); r0=16 if sp!='ISL' else 70*z/1.6; 
        for k in range(2):
            q=((t*1.1+k*.5)%1); cv2.circle(im,(int(x*8),int(y*8)),int((r0+26*q)*8),tuple(int(c) for c in np.array(GO)),max(1,int(5*(1-q))),cv2.LINE_AA,3)
    F=im.astype(np.float32)/255
    for (a,b,i,p,q) in s.fleets:
        if a<=s.tick<=b and t>T['war0']:
            f=min(1,(s.tick-a)/(b-a)); mx,my=(p[0]+q[0])/2,(p[1]+q[1])/2; dx,dy=q[0]-p[0],q[1]-p[1]; c=(mx-dy*.2,my+dx*.2) if dx<0 else (mx+dy*.2,my-dx*.2); w=f
            x,y=to((1-w)**2*p[0]+2*w*(1-w)*c[0]+w*w*q[0],(1-w)**2*p[1]+2*w*(1-w)*c[1]+w*w*q[1]); blit(F,ship(s,i),x-32,y-46+2*math.sin(t*5))
    labels(s,u0,v0,z,t,sp)
    if sc not in('title','rules','next','verdict'):
        for i,(x,y,r_,*_) in sorted(s.lab.items(),key=lambda k:k[1][2]):
            if sc=='cold' and i==s.winner: continue
            X,Y=to(x,y); R=r_*z
            if not(-60<X<W+60 and -40<Y<H+40): continue
            fc=s.ids[i]==sp
            if not s.al[i] and not fc: continue
            if war and not s.vert and Y<770 and t>T['war0']-29:
                k_=min(R*.5,60)*.21*len(s.nm[i])
                if X-k_<414:
                    if 414+k_-X>R*1.25: continue
                    X=414+k_
            if war and not s.vert:
                k_=min(R*.5,60)*.21*len(s.nm[i])
                if X+k_>1636 and X-k_<1910 and Y+min(R*.5,60)>800:
                    y_=786-min(R*.5,60); x_=1630-k_
                    if X-x_<R*1.1: X=x_
                    elif Y-y_<R*1.1: Y=y_
                    else: continue
            if R<15 and not fc: continue
            if s.vert and Y<500: continue
            k_=max(min(R*.5,60),12)*.21*len(s.nm[i])
            if X<k_+8 and X>-20: X=k_+8
            if X>W-k_-8 and X<W+20: X=W-k_-8
            nm=s.nm[i].upper(); fs=min(R*.5,60); f0=font('A',40).getlength(nm)/40; fs=min(fs,2.75*R/f0)
            if fs<12.5 and not fc: continue
            fs=int(max(fs,24 if fc else 12)//2*2); dy=-30 if fc and R<30 else 0
            a=s.T(nm,'A',fs,CR,max(2,fs//9)); blit(F,a,X-a.shape[1]/2,Y-a.shape[0]*.78+dy)
            if fs>=15 or fc: b=s.T(mil(s.J['pop'][s.ids[i]] if fc and lid in('p3','p4') else s.pw[i]),'A',int(max(13,fs*.8)//2*2),GO,max(2,fs//10)); blit(F,b,X-b.shape[1]/2,Y-b.shape[0]*.12+dy)
        if sp and s.cnt[s.ids.index(sp)]<9 and war:   # martorul eliminat
            i=s.ids.index(sp); X,Y=to(*s.cap[i]); a=s.T(s.nm[i].upper(),'A',28,CR,4); blit(F,a,X-a.shape[1]/2,Y-72)
    if s.vert: return vhud(s,F,t,sc,ln)
    if war: hud(s,F,t,ln,sc)
    if sc=='cold': cold(s,F,t,ln)
    if sc=='title': title(s,F,t)
    if sc=='rules': rules(s,F,t,ln)
    if sc in('verdict','next'): verdict(s,F,t,ln,sc)
    # trecere scurta intre scene
    for c in (T['title'][0],T['title'][1]):
        d=abs(t-c)
        if d<.22: F*=(d/.22)
    if t>T['total']-.8: F*=max(0,(T['total']-t)/.8)
    return (np.clip(F,0,1)*255).astype(np.uint8)
def cam_circle(s,F,t,ln,x=1658,y=806,hit=None):
    sp=s.judge(t,0,hit); c=s.cbg.copy(); blit(c,sp,-7,8+2*math.sin(t*1.7)); m=s.cm[...,None]; reg=F[y:y+236,x:x+236]; reg*=1-m; reg+=c*m; blit(F,s.ring,x-8,y-8)
    a=s.T('JUDGE MERIDIAN','B',25,DK); w=a.shape[1]+22; blit(F,s.spr('jn',lambda:panel(w,36,GO+(255,),8)),x+118-w/2,y+214); blit(F,a,x+118-a.shape[1]/2,y+215)
    if ln and ln['who']!='J': bubble(s,F,t,ln,x-26,y-34)
def bubble(s,F,t,ln,xr,y):
    q=ez((t-ln['start']+.05)/.18); i=s.ids.index(ln['who']); tx=s.T(ln['text'],'B',42,DK); w=tx.shape[1]+44; b=s.spr(('bb',w),lambda:panel(w,80,CR+(255,),16)); al=q
    x=xr-w-96; blit(F,b,x,y,al); blit(F,tx,x+22,y+12,al); f=s.F(i,96); blit(F,f,xr-90,y+6,al); n=s.T(s.nm[i].upper(),'B',24,CR,3); blit(F,n,xr-42-n.shape[1]/2,y+76,al)
def hitphase(s,t,falls=True):
    for (tt,a,b,v,al) in s.falls:
        if -.25<t-tt<.5 and (v>=20 or tt<s.vt(700)): return t-tt
def hud(s,F,t,ln,sc):
    T=s.TL; r0=[l for l in T['lines'] if l['id']=='p1'][0]['start']; A=ez((t-r0+.3)/.6); cam_circle(s,F,t,ln,hit=hitphase(s,t))
    if A<=0: return
    # contor
    x=36-60*(1-A); n=s.n
    ch=-9; up=False
    for a,b in zip(s.count,s.count[1:]):
        if b[0]<=t: ch=b[0]; up=b[1]>a[1]; n=b[1]
    q=max(0,1-(t-ch)/.7); blit(F,s.spr('cb',lambda:panel(372,112,(13,20,38,225),14,GO+(110,),2)),x,30,A)
    a=s.T('COUNTRIES','B',34,CR); blit(F,a,x+20,46,A); a=s.T('STILL STANDING','S',28,(170,182,206)); blit(F,a,x+20,84,A)
    c=tuple(int(CR[k]+( (GR if up else RD)[k]-CR[k])*q) for k in range(3)); a=s.T(str(n),'A',76,tuple(v//8*8 for v in c)); k=1+.22*q
    if q>0: a=scaled(a,k)
    blit(F,a,x+352-a.shape[1],86-a.shape[0]/2-2,A)
    # clasament
    N=8; o=np.argsort(-np.where(s.al,s.pw+1e-6,-1))[:min(N,int(s.al.sum()))]; top=max(s.pw[o[0]],1); 
    if not hasattr(s,'ry'): s.ry={}; s.rt=t
    k_=60+max(4,len(o))*58; s.lbh=getattr(s,'lbh',k_); s.lbh+=(k_-s.lbh)*.12; k_=int(s.lbh)//4*4; blit(F,s.spr(('lb',k_),lambda:panel(372,k_,(13,20,38,215),14,GO+(110,),2)),x,158,A); a=s.T('PEOPLE UNDER COMMAND','B',28,GO,ls=1); blit(F,a,x+18,166,A)
    lead=-9
    for (tt,i) in s.leads:
        if tt<=t: lead=tt
    if 0<=t-lead<1.6 and t>T['war0']+1: g=.5*(1-(t-lead)/1.6); R=F[214:270,int(x)+6:int(x)+366]; R+=(np.array(GO,np.float32)/255-R)*g
    for k,i in enumerate(o):
        ty=214+k*58; y=s.ry.get(int(i),ty+30); y+=(ty-y)*.16; s.ry[int(i)]=y
        if s.pw[i]<.0005: continue
        blit(F,s.F(i,60),x+16,y+7,A); a=s.T(s.nm[i] if len(s.nm[i])<15 else s.nm[i][:13]+'.','B',28,CR); blit(F,a,x+86,y-2,A); w=int(150*s.pw[i]/top); 
        if w>2: yy=int(y+37); xx=int(x+90); F[yy:yy+9,xx:xx+w]=np.array(GO,np.float32)/255 if k==0 else (.55,.62,.74)
        a=s.T(mil(s.pw[i]),'A',30,GO if k==0 else CR); blit(F,a,x+356-a.shape[1],y+4,A)
    for i in list(s.ry):
        if i not in o: s.ry.pop(i)
    # flux de evenimente
    ev=[(tt,0,a,b) for tt,a,b,v,al in s.falls if 0<=t-tt<5.2]+[(tt+.02,1,A_[0],len(A_)) for tt,A_,b in s.apps if 0<=t-tt<5.2 and len(A_)==1]
    ev.sort(key=lambda e:-e[0]); y=34
    for tt,k,a,b in ev[:6]:
        q=ez((t-tt)/.28); f=min(1,(5.2-(t-tt))/.5); X=1890-318*q
        if k==0:
            blit(F,s.spr('fp',lambda:panel(312,58,(13,20,38,220),12,RD+(150,),2)),X,y,f); blit(F,s.F(b,58),X+10,y+9,f); ar=s.T('takes','S',25,(170,182,206)); blit(F,ar,X+76,y+11,f); nm=SH.get(s.nm[a],s.nm[a]); w=s.T(nm,'B',28,CR); k_=min(1,126/w.shape[1]); w=scaled(w,k_) if k_<1 else w; blit(F,w,X+132,y+29-w.shape[0]/2-1,f); blit(F,s.F(a,40),X+264,y+15,f*.8)
        else: blit(F,s.spr('ap',lambda:panel(312,58,(16,52,40,230),12,GR+(190,),2)),X,y,f); blit(F,s.F(a,58),X+10,y+9,f); w=s.T('Appeal: '+SH.get(s.nm[a],s.nm[a]),'B',26,CR); blit(F,w,X+80,y+9,f)
        y+=66
    # banner mare
    for (b0,b1,k,x_) in banners(s):
        if not b0<=t<b1: continue
        q=ez((t-b0)/.25)*min(1,(b1-t)/.2); Y=1080-150*q; cx=1010
        if k=='fall':
            a,b,v=x_; w=900; blit(F,s.spr('b1',lambda:panel(900,124,(13,20,38,240),16,RD+(255,),3)),cx-450,Y,q); blit(F,s.F(a,132),cx-432,Y+16,q); blit(F,s.F(b,132),cx+300,Y+16,q)
            m=s.T(f'{s.capn[a].upper()} FALLS','A',50,CR); 
            if m.shape[1]>560: m=scaled(m,560/m.shape[1])
            blit(F,m,cx-m.shape[1]/2,Y+4,q); u=s.T(f'{s.nm[a]} goes to {s.nm[b]}  +{mil(v)}','S',32,GO); blit(F,u,cx-u.shape[1]/2,Y+70,q)
            g=(t-b0-.32)/.12
            if g>0: st=stamp(s,'CASE CLOSED',RD,31); g=min(1,g); e=scaled(st,1.8-.8*g) if g<1 else st; blit(F,e,cx-366-e.shape[1]/2,Y+18-e.shape[0]/2,q*g)
        else:
            A_,b=x_; n=len(A_); Y=1080-172*q; w=max(560,60+n*132); blit(F,s.spr(('b2',w),lambda:panel(w,166,(14,48,38,240),16,GR+(255,),3)),cx-w/2,Y-14,q); m=s.T('APPEAL GRANTED','A',38,CR,ls=1); blit(F,m,cx-m.shape[1]/2,Y-12,q)
            for j,i in enumerate(A_): g=ez((t-b0-.15-.09*j)/.2); X=cx-n*66+j*132+20; blit(F,s.F(i,92),X,Y+38+14*(1-g),q*g); nm=s.nm[i].upper(); u=s.T(nm if len(nm)<13 else nm.replace('NORTH ','N. ').replace('UNITED KINGDOM','UK'),'B',19,CR); blit(F,u,X+46-u.shape[1]/2,Y+101,q*g)
def cold(s,F,t,ln):
    cam_circle(s,F,t,ln); q=ez((t-.3)/.5); a=s.T('WHO IS THIS?','A',120,GO,8); blit(F,a,60,70-20*(1-q),q); w=s.pw[s.winner]; b=s.T(f'{w:.0f} MILLION PEOPLE','A',58,CR,5); q=ez((t-1.6)/.5); blit(F,b,66,228,q)
    c=[l for l in s.TL['lines'] if l['id']=='c2'][0]['start']; q=ez((t-c-2.6)/.4); st=stamp(s,'ELIMINATED IN THE FIRST MINUTES',RD,40); blit(F,st,56,312,q); c=[l for l in s.TL['lines'] if l['id']=='c3'][0]['start']; q=ez((t-c-.3)/.4); a=s.T('LOCK IN YOUR VERDICT','A',52,CR,5); blit(F,a,66,430,q); a=s.T('in the comments, now','S',44,GO,4); blit(F,a,68,500,q)
def title(s,F,t):
    a,b=s.TL['title']; F*=.30; q=ez((t-a-.15)/.35); h=[a+.55,a+1.05,a+1.55]; ph=min((t-x for x in h),key=abs); hit=ph if -.2<ph<.3 else None; j=s.judge(t,1,hit); blit(F,j,1130,1080-747*q); sh=6*max(0,1-abs(ph)/.12)*(1 if ph>=0 else 0)
    x=120; m=s.T('MAP TRIALS','B',52,GO,ls=6); blit(F,m,x,250,q); m=s.T('TRIAL BY','A',150,CR); blit(F,m,x-4-30*(1-q),300+sh,q); m=s.T('COMBAT','A',210,GO); blit(F,m,x-6-60*(1-q),452+sh,q); q2=ez((t-a-1.7)/.4); m=s.T('EUROPE, BUT POPULATION IS POWER','B',56,CR); blit(F,m,x,730,q2)
def rules(s,F,t,ln):
    F*=.42; L=s.TL['lines']; r=[l for l in L if l['scene']=='rules']; q=ez((t-r[0]['start']+.4)/.5); e=ez((r[-1]['start']+r[-1]['dur']+.45-t)/.35); q=min(q,e); blit(F,s.judge(t,1),1140,1080-747*q)
    m=s.T('THE LAW OF THIS COURT','B',50,GO,ls=3); blit(F,m,96,120,q)
    for k,(a,b) in enumerate(RULES):
        ts=[l['start'] for l in r if l.get('card')==k+1][0]; g=min(ez((t-ts-.2)/.35),e)
        if g<=0: continue
        y=215+k*222; blit(F,s.spr('rc',lambda:panel(960,196,(13,20,38,240),18,GO+(160,),3)),90-50*(1-g),y,g); m=s.T(str(k+1),'A',130,GO); blit(F,m,122,y-2,g); m=s.T(a,'A',56,CR); blit(F,m if m.shape[1]<740 else scaled(m,740/m.shape[1]),232,y+22,g); m=s.T(b,'S',38,(190,200,220)); blit(F,m,236,y+108,g)
def verdict(s,F,t,ln,sc):
    L={l['id']:l for l in s.TL['lines']}; t0=L['v2']['start']; q=ez((t-t0+.4)/.5); F*=1-.45*q-(.25*ez((t-L['v5']['start']+.4)/.5) if sc=='next' else 0); hit=t-L['v6']['start']+.25; hit=hit if -.2<hit<.35 else None; blit(F,s.judge(t,1,hit),1150,1080-747*q)
    if ln and ln['who']!='J': bubble(s,F,t,ln,1800,196)
    if sc=='verdict':
        w=s.winner; m=s.T('THE VERDICT','B',52,GO,ls=5); blit(F,m,96,150,q); blit(F,s.spr('wf',lambda:flag(s.J['iso2'][s.ids[w]],330,220,14,4)),96,226,q); m=s.T(s.nm[w].upper(),'A',118,CR,4); blit(F,m,92,452,q); p0=s.J['pop'][s.ids[w]]; m=s.T(f'FROM {p0*1000:.0f} THOUSAND TO {s.pw[w]:.0f} MILLION','A',46,GO,3); blit(F,m,98,610,q); g=ez((t-t0-4.2)/.3); blit(F,stamp(s,'FIRST ONE ELIMINATED',RD,46),470,250,g)
        g=ez((t-L['v3']['start']-5.2)/.4)*ez((L['v4']['start']+.2-t)/.3); blit(F,s.spr('rf',lambda:panel(960,130,(14,48,38,240),16,GR+(255,),3)),92,730,g); m=s.T('REAL FACT','A',34,GR); blit(F,m,118,740,g); m=s.T('Free buses, trams and trains nationwide since 2020','B',42,CR); blit(F,m,118,790,g)
        g=ez((t-L['v4']['start']-.6)/.4); m=s.T('WHO DID YOU PICK?','A',74,CR,4); blit(F,m,96,740,g)
    else:
        g=ez((t-L['v5']['start'])/.4); m=s.T('NEXT TRIAL','B',52,GO,ls=5); blit(F,m,100,120,g); m=s.T('WHO TOOK 12 TIME ZONES?','A',88,CR,4); blit(F,m,96,176,g); m=s.T('193 countries accused. It is not Russia.','S',46,(200,208,226)); blit(F,m,100,300,g)
        blit(F,s.spr('nx',lambda:pre(Image.open(s.ep+'/next.png').convert('RGBA'))),96,410,g); blit(F,s.spr('es',lambda:panel(872,494,(0,0,0,0),12,GO+(230,),5)),92,406,g)

def bench():
    """masa judecatorului, sub personaj"""
    S=2; W,H=1080*S,300*S; y=np.linspace(0,1,H)[:,None,None]; rng=np.random.default_rng(3); g=cv2.GaussianBlur(rng.standard_normal((H,W)).astype(np.float32),(0,0),sigmaX=90,sigmaY=1.6); g=(g/np.abs(g).max())[...,None]; b=(np.array([104,58,34.])*(1-y)+np.array([44,24,18.])*y)*(1+.16*g); im=Image.fromarray(np.clip(b,0,255).astype(np.uint8)).convert('RGBA'); d=ImageDraw.Draw(im); d.rectangle((0,0,W,34*S),fill=(146,86,48)); d.rectangle((0,0,W,5*S),fill=(196,128,74)); d.rectangle((0,34*S,W,42*S),fill=(34,18,14))
    for k in range(3): x0=(40+k*340)*S; d.rounded_rectangle((x0,74*S,x0+320*S,300*S),14*S,outline=(34,18,14),width=6*S); d.rounded_rectangle((x0+8*S,82*S,x0+312*S,310*S),10*S,outline=(142,84,50),width=2*S)
    return pre(im.resize((1080,300),Image.LANCZOS))
def vhud(s,F,t,sc,ln):
    """cadrul vertical 1080x1920: harta sus, judecatorul si subtitrarea jos"""
    H_=s.H
    if not hasattr(s,'vbg'):
        y=np.linspace(0,1,1920)[:,None,None]; s.vbg=(np.array([17,28,56.])*(1-y)+np.array([9,14,30.])*y).astype(np.float32)/255*np.ones((1920,1080,1),np.float32); s.vtop=np.interp(np.arange(H_),[0,330,470],[.30,.55,1]).astype(np.float32)[:,None,None]; s.vbot=np.interp(np.arange(H_),[H_-190,H_],[1,0]).astype(np.float32)[:,None,None]
    O=s.vbg.copy(); O[:H_]=F*s.vtop*s.vbot+O[:H_]*(1-s.vbot)
    for a,b,p,q in s.TL['head']:
        if a<=t<b:
            g=ez((t-a)/.22) if a>0 else 1; m=s.T(p,'A',104 if len(p)<19 else 92,GO,8); m=scaled(m,min(1,960/m.shape[1])*(1.18-.18*g)); blit(O,m,540-m.shape[1]/2,104,g); n=s.T(q,'B',50,CR,4); blit(O,n,540-n.shape[1]/2,254,g)
    n=int(s.al.sum()); ch=max([c[0] for c in s.count if c[0]<=t] or [-9]); q=max(0,1-(t-ch)/.5) if ch>.05 else 0; o=np.argsort(-np.where(s.al,s.pw+1e-6,-1))[:min(3,n)]; y=372
    blit(O,s.spr('vc',lambda:panel(210,92,(13,20,38,235),14,GO+(150,),3)),42,y); a=s.T(str(n),'A',60,CR if q<.3 else RD); blit(O,a,60,y+1); a=s.T('LEFT','B',34,(170,182,206)); blit(O,a,140,y+22)
    for k,i in enumerate(o): x=266+k*262; blit(O,s.spr(('vl',k==0),lambda:panel(250,92,(13,20,38,235),14,(GO if k==0 else (90,104,136))+(190,),3)),x,y); blit(O,s.F(i,84),x+14,y+17); a=s.T(mil(s.pw[i]),'A',46,GO if k==0 else CR); blit(O,a,x+108,y+10)
    j=s.judge(t,1,None); blit(O,j,6,H_-28+4*math.sin(t*1.7))
    blit(O,s.spr('bench',bench),0,H_+372)
    for c in s.TL['caps']:
        w=c['w']; a,b=w[0][1],w[-1][2]
        nx=[d['w'][0][1] for d in s.TL['caps'] if d['w'][0][1]>a]; b=min(b+.35,min(nx) if nx else 1e9)
        if not a-.03<=t<b: continue
        wit=c['who']!='J'; z=78; S=[s.T(x[0].upper(),'A',z,((150,214,255) if wit else CR) if not x[1]<=t<x[2]+.05 else GO,8) for x in w]; W_=sum(x.shape[1]-14 for x in S)+18*(len(S)-1); k=min(1,960/W_); x=540-W_*k/2; y=H_-166; g=ez((t-a+.05)/.12)
        for q_,(m,x_) in enumerate(zip(S,w)):
            m2=scaled(m,k) if k<1 else m; blit(O,m2,x,y+14*(1-g),g); x+=(m.shape[1]-14+18)*k
    if ln and ln['who']!='J':
        i=s.ids.index(ln['who']); g=ez((t-ln['start']+.03)/.15); X=510; b=s.spr('vb',lambda:panel(420,176,CR+(255,),20)); Y_=H_+40; blit(O,b,X+30*(1-g),Y_,g); blit(O,s.F(i,170),X+22+30*(1-g),Y_+28,g); a=s.T('WITNESS','B',34,(150,60,60)); blit(O,a,X+212,Y_+24,g); a=s.T(s.nm[i].upper(),'A',44,DK); a=scaled(a,min(1,196/a.shape[1])); blit(O,a,X+208,Y_+66,g)
    d=s.TL['total']-t
    return (np.clip(O,0,1)*255).astype(np.uint8)
