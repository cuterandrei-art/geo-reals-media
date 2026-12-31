"""Verifica scenariul dupa formula canalului: python3 formula.py EPDIR   (iese cu 1 daca ceva nu trece)
Timpii vin din timeline.json sau din wav-uri; daca lipsesc, se estimeaza la ritmul masurat al judecatorului (150 cuvinte/min)."""
import sys,os,re,json; ep=sys.argv[1]; sys.path.insert(0,ep); from script import L
import soundfile as sf
WPS=2.5; TJ={}
if os.path.exists(ep+'/timeline.json'): TJ={x['id']:x for x in json.load(open(ep+'/timeline.json'))['lines']}
t=0; R=[]
for i,who,at,text,o in L:
    p=f'{ep}/narr/{i}.wav'; d=TJ[i]['dur'] if i in TJ else sf.info(p).duration if os.path.exists(p) else len(re.findall(r"[\w'-]+",text))/WPS+.15
    s=TJ[i]['start'] if i in TJ else t+(1.6 if o.get('sec') else 0); R.append(dict(id=i,who=who,left=at,s=s,e=s+d,text=text,o=o)); t=s+d+o.get('gap',.42)
T=R[-1]['e']+.5; mm=lambda x:f'{int(x)//60}:{int(x)%60:02d}'; ok=True
def ck(n,v,why):
    global ok; ok&=bool(v); print(('  OK   ' if v else '  NU   ')+n+' | '+why)
S=[k for k,r in enumerate(R) if 'sec' in r['o']]; secs=[(R[a],R[b-1],R[a:b]) for a,b in zip(S,S[1:]+[len(R)])]
print(f"{os.path.basename(ep.rstrip('/'))}: {mm(T)}, {sum(len(r['text'].split()) for r in R)} cuvinte, {len(R)} replici"); n=R[0]['left']
for a,b,x in secs: print(f"  {mm(a['s'])}-{mm(b['e'])}  {a['o']['sec'] or ('INTRAREA' if a is R[0] else 'IESIREA')}  [{a['left']} -> {b['left']}]")
f=[r for r in R if r['left']<n]; ck('prima eliminare in 30 s',f and f[0]['e']<=30,mm(f[0]['e']) if f else 'nicio eliminare')
ck('prima propozitie, cel mult 14 cuvinte',len(R[0]['text'].split('.')[0].split())<=14,R[0]['text'])
mid=[x for x in secs if x[0]['o']['sec']]; ln=[(x[0]['o']['sec'].split(':')[0],round(x[1]['e']-x[0]['s'])) for x in mid]; ck('6-9 sectiuni cu cartonas',6<=len(mid)<=9,str(len(mid))); ck('fiecare sectiune 20-110 s',all(20<=d<=110 for _,d in ln),str(ln))
bad=[x[0]['id'] for x in secs[:-1] if not (any(r['o'].get('q') for r in x[2][:2]) and any(r['o'].get('pay') for r in x[2]) and any(r['o'].get('link') for r in x[2][-2:]))]; ck('fiecare sectiune: intrebare, verdict, legatura',not bad,'lipsesc la '+str(bad) if bad else 'toate')
tw=[r['s'] for r in R if r['o'].get('tw')]; ck('rasturnare la 25-36% (minutul ~3)',any(.25<=x/T<=.36 for x in tw),str([f'{mm(x)} ({x/T:.0%})' for x in tw])); ck('rasturnare la 55-70% (minutul ~6)',any(.55<=x/T<=.70 for x in tw),'vezi mai sus')
v=[r['s'] for r in R if r['o'].get('vote')]; ck('vot in comentarii pana la 40%',v and v[0]/T<=.4,mm(v[0]) if v else 'lipseste')
en=[r for r in R if r['o'].get('end')]; ck('iesirea, cel mult 25 s',en and T-en[0]['s']<=25,f"{T-en[0]['s']:.0f} s" if en else 'lipseste marcajul end')
g=max((b['s']-a['e'],a['id']) for a,b in zip(R,R[1:])); ck('nicio pauza peste 4 s',g[0]<=4,f'{g[0]:.1f} s dupa {g[1]}')
at=[r['id'] for r in R if re.search(r'\band then\b',r['text'].lower())]; ck('fara „and then”',not at,str(at))
st=[len(s.split()) for r in R for s in re.split(r'[.?!]',r['text']) if s.strip()]; ck('propozitii scurte (media sub 11 cuvinte)',sum(st)/len(st)<11,f'media {sum(st)/len(st):.1f}, maxim {max(st)}')
num=re.compile(r"\b(hundred|thousand|million|billion|degree|nineteen|twenty|percent|half an hour|longest|biggest|most|only)\b",re.I); ns=[r['id'] for r in R if r['who']=='J' and num.search(r['text']) and not r['o'].get('src') and not (r['o'].get('vote') or r['o'].get('pay') or r['o'].get('link'))]; ck('cifrele au sursa in facts.md',not ns,str(ns))
print('REZULTAT:','trece' if ok else 'NU trece'); sys.exit(0 if ok else 1)
