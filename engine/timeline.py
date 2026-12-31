"""Leaga vocea de simulare: python3 timeline.py EPDIR -> timeline.json (replici, harta timp->tick, scene)"""
import sys,json,os,soundfile as sf
ep=sys.argv[1]; sys.path.insert(0,ep); from script import L
MAXS=float(os.environ.get('MAXS',40)); FPS=30
def dur(i,t):
    p=f'{ep}/narr/{i}.wav'
    if os.path.exists(p): return sf.info(p).duration
    return len(t.split())/2.55+.35
out=[]; t=.7; seg=[]; prev=None; warn=[]
war0=None
for k,(i,who,at,text,o) in enumerate(L):
    d=dur(i,text); sc=o.get('scene','war' if at>0 else 'roster')
    if i=='r1': title=(t+.1,t+4.3); t=title[1]+.2
    if sc=='war' and war0 is None: war0=(prev[1]+.55); t=max(t,war0+at/MAXS)
    if prev and prev[3]=='war' and sc in('war','verdict') and at>prev[2]:
        need=(at-prev[2])/MAXS; 
        if prev[0]+need>t: warn.append((i,round(prev[0]+need-t,1))); t=prev[0]+need
    out.append(dict(id=i,who=who,start=round(t,3),dur=round(d,3),at=at,text=text,scene=sc,card=o.get('card'),cam=o.get('cam')))
    e=t+d; prev=(t,e,at,sc); t=e+o.get('gap',.42)
total=round(t+.2,2)
cold=[x for x in out if x['scene']=='cold']; A=[(0,cold[0]['at'])]+[(x['start'],x['at']) for x in cold[1:]]+[(title[0],cold[-1]['at']+130)]
C=[(war0,0)]+[(x['start'],x['at']) for x in out if x['scene']=='war' and x['at']>0]
# elimina punctele cu tick egal
D=[C[0]]
for p in C[1:]:
    if p[1]>D[-1][1]: D.append(p)
json.dump(dict(lines=out,total=total,title=title,war0=war0,cold=A,war=D,fps=FPS),open(ep+'/timeline.json','w'),indent=0)
sp=[(round((b[1]-a[1])/(b[0]-a[0]),1),b[1]) for a,b in zip(D,D[1:])]
print('total',total,'s =',round(total/60,2),'min; viteze max',sorted(sp)[-5:],'min',sorted(sp)[:4]); print('pauze adaugate',warn); print('vorbit',round(sum(x['dur'] for x in out)),'s')
