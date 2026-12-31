"""Simularea: cucerire pe celule. Legea: oamenii sunt armata; cine pierde capitala pierde tot; cine e eliberat are un singur apel.
python3 sim.py scan 1 60   -> clasament de seed-uri;  python3 sim.py run SEED -> ep01/sim.npz"""
import json, sys, time, numpy as np
from numba import njit
D='/home/claude/mt/data/'
FALL,APPEAL,FLEET,LAND,LEAD=1,2,3,4,5
@njit(cache=True)
def sim(home,pop,slow,capy,capx,seed,Tmax,rec,vmax,loyal,gam,conq_wave):
    np.random.seed(seed); H,W=home.shape; n=len(capy); own=home.copy(); NEU=100
    capid=np.full((H,W),-1,np.int16)
    for i in range(n): capid[capy[i],capx[i]]=i
    alive=np.ones(n,np.bool_); used=np.zeros(n,np.int8); P=np.zeros(n); Q=np.zeros(n); 
    for y in range(H):
        for x in range(W):
            o=own[y,x]
            if 0<=o<n: P[o]+=pop[y,x]
    ky=np.zeros(60000,np.int32); kx=np.zeros(60000,np.int32); nk=0
    for y in range(8,H-8):
        for x in range(545,1560):
            if 0<=home[y,x]<n and (home[y,x+1]==-1 or home[y,x-1]==-1 or home[y+1,x]==-1 or home[y-1,x]==-1) and nk<60000: ky[nk]=y; kx[nk]=x; nk+=1
    lock=np.zeros((H,W),np.uint8); L=np.zeros((n+1,n+1)); V=np.zeros((n+1,n+1)); tgt=np.full(n,-1); tn=np.zeros(n); mor=np.ones(n); boost=np.zeros(n)
    MC=9_000_000 if rec else 1; ct=np.zeros(MC,np.int32); ci=np.zeros(MC,np.int32); co=np.zeros(MC,np.int16); nc=0
    ev=np.zeros((4000,6)); ne=0; hist=np.zeros((Tmax//10+2,n),np.float32); nh=0
    pi=np.zeros(H*W,np.int32); pt=np.zeros(H*W,np.int32); pn=np.zeros(H*W,np.int16); npd=0
    fl=np.zeros((64,8)); nf=0; lead=-1; nal=n; nextsea=np.zeros(n)
    for i in range(n): tn[i]=np.random.randint(30,200); nextsea[i]=np.random.randint(250,900)
    dy8=np.array([-1,-1,-1,0,0,1,1,1]); dx8=np.array([-1,0,1,-1,1,-1,0,1]); t=0
    while t<Tmax and nal>1:
        t+=1
        # valuri de predare
        k=0
        while k<npd:
            if pt[k]<=t:
                y=pi[k]//W; x=pi[k]%W; o=own[y,x]; w=pn[k]; p=pop[y,x]
                if o!=w:
                    if 0<=o<n:
                        P[o]-=p
                        if home[y,x]!=o: Q[o]-=p
                    own[y,x]=w; P[w]+=p
                    if home[y,x]!=w: Q[w]+=p
                    if rec and nc<MC: ct[nc]=t; ci[nc]=pi[k]; co[nc]=w; nc+=1
                lock[y,x]=0; npd-=1; pi[k]=pi[npd]; pt[k]=pt[npd]; pn[k]=pn[npd]
            else: k+=1
        if t%5==1:
            for i in range(n):
                mor[i]+= (1-mor[i])*.006+np.random.normal()*.025
                mor[i]=min(1.7,max(.55,mor[i]))
                if boost[i]>t: pass
            S=np.zeros(n)
            for i in range(n):
                if alive[i]: S[i]=max(.02,(P[i]-Q[i]+loyal*Q[i])/1000)**gam*mor[i]*(1.7 if boost[i]>t else 1.)
            tot=L.copy()
            for i in range(n):
                if not alive[i]: continue
                if t>=tn[i] or tgt[i]<0 or not alive[tgt[i]] or L[i,tgt[i]]==0:
                    b=-1; bs=0.
                    for j in range(n):
                        if j!=i and alive[j] and L[i,j]>0:
                            s=(S[i]/S[j])**.55*(P[j]+200)**.3*(.35+1.5*np.random.random())*(1.8 if j==lead else 1.)
                            if s>bs: bs=s; b=j
                    tgt[i]=b; tn[i]=t+np.random.randint(240,760)
            for i in range(n):
                sl=0.
                for j in range(n):
                    if j!=i: sl+=L[i,j]*(S[j]**.5 if j<n else 0)
                for j in range(n): tot[i,j]=0
                if not alive[i]: continue
                for j in range(n):
                    if j==i or L[i,j]==0: continue
                    d=L[i,j]*S[j]**.5/max(sl,1e-9)
                    w=(.55 if tgt[i]==j else 0)+.45*d
                    if tgt[i]<0: w=d
                    tot[i,j]=S[i]*w/(L[i,j]+7)
            grow=vmax*(.5+1.75*min(1,t/9000.))*(1.45 if nal<=4 else 1.)
            for i in range(n):
                for j in range(n):
                    if i!=j and L[i,j]>0:
                        r=(tot[i,j]-1.04*tot[j,i])/(tot[i,j]+tot[j,i]+1e-9); V[i,j]=grow*max(0,r)**.75
                    else: V[i,j]=0
                V[i,n]=grow*.35
        L[:]=0
        start=t>150
        for y in range(4,H-6):
            for x in range(540,1565):
                o=own[y,x]
                if o<0 or o==101: continue
                b=0
                if own[y,x+1]!=o or own[y+1,x]!=o or own[y,x-1]!=o or own[y-1,x]!=o:
                    q=np.random.randint(0,8); ay=y+dy8[q]; ax=x+dx8[q]; i=own[ay,ax]
                    if i<0 or i>=n or i==o: 
                        continue
                    jo=o if o<n else n
                    L[i,jo]+=1.6; 
                    if o<n: L[o,i]+=1.6
                    if not start or lock[y,x]: continue
                    v=V[i,jo]
                    if v<=0: continue
                    c=0
                    for z in range(8):
                        if own[y+dy8[z],x+dx8[z]]==i: c+=1
                    r=v*slow[y,x]*(c*c/14.)
                    if o<n:
                        cy=capy[o]-y; cx=capx[o]-x; dd=(cy*cy+cx*cx)**.5+1; cs=((y-ay)*cy+(x-ax)*cx)/(dd*1.2)
                        r*=max(.25,1+.8*cs)
                        if dd<5: r*=.2
                        elif dd<15: r*=.55
                    if np.random.random()<r:
                        p=pop[y,x]
                        if o<n:
                            P[o]-=p
                            if home[y,x]!=o: Q[o]-=p
                        own[y,x]=i; P[i]+=p
                        if home[y,x]!=i: Q[i]+=p
                        if rec and nc<MC: ct[nc]=t; ci[nc]=y*W+x; co[nc]=i; nc+=1
                        j=capid[y,x]
                        if j>=0 and j==o and alive[j]:
                            # capitala a cazut
                            alive[j]=False; nal-=1; back=0
                            ev[ne,0]=t; ev[ne,1]=1; ev[ne,2]=j; ev[ne,3]=i; ev[ne,4]=P[j]; ne+=1
                            ret=np.zeros(n,np.bool_)
                            for m in range(n):
                                if not alive[m] and m!=j and used[m]==0 and own[capy[m],capx[m]]==j and lock[capy[m],capx[m]]==0:
                                    ret[m]=True; used[m]=1; alive[m]=True; nal+=1; back+=1; boost[m]=t+560; tn[m]=t+120; tgt[m]=-1; mor[m]=1.25
                                    ev[ne,0]=t; ev[ne,1]=2; ev[ne,2]=m; ev[ne,3]=j; ne+=1
                            for yy in range(4,H-6):
                                for xx in range(540,1565):
                                    if own[yy,xx]==j and lock[yy,xx]==0:
                                        h=home[yy,xx]; new=i
                                        if 0<=h<n and ret[h]: new=h
                                        dc=((yy-y)**2+(xx-x)**2)**.5
                                        lock[yy,xx]=1; pi[npd]=yy*W+xx; pt[npd]=t+1+int(dc*conq_wave); pn[npd]=new; npd+=1
        # flote: debarcari peste mare
        if t>500 and t%7==0:
            for i in range(n):
                if not alive[i] or t<nextsea[i]: continue
                nextsea[i]=t+int(np.random.randint(600,1700)*(.45 if nal<7 else 1.))
                land=0
                for j in range(n):
                    if L[i,j]>0: land+=1
                best=0.; by=bx=sy=sx=-1; bj=-1
                R=150 if land==0 else 95
                if nal<14: R=max(R,190)
                if nal<7: R=330
                for tr in range(9000):
                    q=np.random.randint(0,nk); y=ky[q]; x=kx[q]
                    if own[y,x]!=i or lock[y,x]: continue
                    for z in range(14):
                        q=np.random.randint(0,nk); yy=ky[q]; xx=kx[q]; j=own[yy,xx]
                        if j<0 or j>=n or j==i or not alive[j] or lock[yy,xx]: continue
                        d=((yy-y)**2+(xx-x)**2)**.5
                        if d>R or d<6: continue
                        ok=0
                        for u in range(1,20):
                            if own[int(y+(yy-y)*u/20),int(x+(xx-x)*u/20)]==-1: ok+=1
                        if ok<17: continue
                        dc=((yy-capy[j])**2+(xx-capx[j])**2)**.5
                        s=(P[i]/(P[j]+50))**.45/(1+d/80)/(1+dc/45)*(.5+np.random.random())
                        if L[i,j]>0: s*=.4
                        if j==lead: s*=2.4
                        if home[yy,xx]!=j: s*=.6
                        if s>best: best=s; by,bx,sy,sx,bj=yy,xx,y,x,j
                if bj>=0 and best>.1 and nf<63:
                    d=((by-sy)**2+(bx-sx)**2)**.5; fl[nf,0]=t+110+d*2.0; fl[nf,1]=i; fl[nf,2]=by; fl[nf,3]=bx; fl[nf,4]=sy; fl[nf,5]=sx; fl[nf,6]=bj; nf+=1
                    ev[ne,0]=t; ev[ne,1]=3; ev[ne,2]=i; ev[ne,3]=bj; ev[ne,4]=sy*W+sx; ev[ne,5]=by*W+bx; ne+=1
            f=0
            while f<nf:
                if fl[f,0]<=t:
                    i=int(fl[f,1]); by=int(fl[f,2]); bx=int(fl[f,3])
                    if alive[i]:
                        r=5+int(min(6,(P[i]/3000)**.45))
                        for yy in range(by-r,by+r+1):
                            for xx in range(bx-r,bx+r+1):
                                if (yy-by)**2+(xx-bx)**2>r*r or yy<6 or yy>=H-7: continue
                                o=own[yy,xx]
                                if o<0 or o>=n or o==i or lock[yy,xx] or capid[yy,xx]>=0: continue
                                p=pop[yy,xx]; P[o]-=p
                                if home[yy,xx]!=o: Q[o]-=p
                                own[yy,xx]=i; P[i]+=p
                                if home[yy,xx]!=i: Q[i]+=p
                                if rec and nc<MC: ct[nc]=t; ci[nc]=yy*W+xx; co[nc]=i; nc+=1
                        j=int(fl[f,6]); boost[i]=max(boost[i],t+330); tgt[i]=j; tn[i]=t+520
                        if j>=0 and alive[j] and np.random.random()<.45: tgt[j]=i; tn[j]=t+300
                        ev[ne,0]=t; ev[ne,1]=4; ev[ne,2]=i; ev[ne,3]=fl[f,6]; ev[ne,4]=by*W+bx; ne+=1
                    nf-=1; fl[f]=fl[nf]
                else: f+=1
        if t%10==0:
            hist[nh]=P/1000; nh+=1; m=int(np.argmax(P))
            if m!=lead and P[m]>1.03*(P[lead] if lead>=0 else 0): lead=m; ev[ne,0]=t; ev[ne,1]=5; ev[ne,2]=m; ev[ne,4]=P[m]; ne+=1
    return t,alive,ev[:ne],hist[:nh],ct[:nc],ci[:nc],co[:nc],own
def load():
    b=np.load(D+'board.npz'); j=json.load(open(D+'board.json')); c=[j['capxy'][k] for k in j['ids']]
    return b,j,np.array([p[1] for p in c]),np.array([p[0] for p in c])
PAR=dict(vmax=.27,loyal=.5,gam=.85,conq_wave=.9)
def go(seed,rec=False,Tmax=30000,**k):
    b,j,cy,cx=load(); q={**PAR,**k}
    return j,sim(b['home'],b['pop'],b['slow'],cy,cx,seed,Tmax,rec,q['vmax'],q['loyal'],q['gam'],q['conq_wave'])
if __name__=='__main__':
    if sys.argv[1]=='scan':
        for s in range(int(sys.argv[2]),int(sys.argv[3])):
            t0=time.time(); j,(T,al,ev,hist,_,_,_,_)=go(s); ids=j['ids']; w=[ids[i] for i in np.where(al)[0]]
            nm=lambda q: ids[int(q)]
            F=[(int(e[0]),nm(e[2]),nm(e[3]),round(e[4]/1000)) for e in ev if e[1]==1]; ap=int((ev[:,1]==2).sum()); ld=[nm(e[2]) for e in ev if e[1]==5]
            hard={('UKR','BLR'),('BLR','UKR'),('POL','DEU'),('FRA','DEU')}; soft={('BIH','SRB'),('HRV','SRB'),('SRB','HRV'),('SRB','BIH'),('SRB','ALB'),('ALB','SRB'),('BIH','HRV'),('HRV','BIH')}
            nh=sum((a,b) in hard for _,a,b,_ in F); ns=sum((a,b) in soft for _,a,b,_ in F); big=[f for f in F if f[3]>=60]
            ini=[j['pop'][k] for k in ids]; rk=sum(v>j['pop'][w[0]] for v in ini); L2=[(e[0],nm(e[2])) for e in ev if e[1]==5]; und={b for a,b in L2 if j['pop'][b]<13}
            na=42; two=T
            for e in ev:
                if e[1]==1: na-=1
                if e[1]==2: na+=1
                if e[1]==1 and na==2: two=e[0]
            fin=big[-1][0]/T if big else 0
            sc=-8*nh-2*ns+min(rk,16)*.35-(5 if w[0] in('GBR','DEU') else 0)+len(set(ld))+3*len([f for f in big if f[3]>=80 and f[0]>.35*T])+(5 if fin>.92 else 0)+(3 if T-two<.12*T else -3)+3*len(und)-(8 if len(w)>1 else 0)-(4 if not 8500<T<17000 else 0)
            print(f'{s} S={sc:.1f} T={T} {w[:3]} ap={ap} hard={nh} soft={ns} doi={two/T:.2f} lid={" ".join(ld)} | mari={big} {time.time()-t0:.0f}s',flush=True)
    else:
        s=int(sys.argv[2]); j,(T,al,ev,hist,ct,ci,co,own)=go(s,True)
        np.savez_compressed('/home/claude/mt/ep01/sim.npz',T=T,ev=ev,hist=hist,ct=ct,ci=ci,co=co); print(s,T,len(ct),len(ev))
