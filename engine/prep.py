"""Date de harta pentru un joc: python3 prep.py -> data/board.npz + data/board.json (proiectie LAEA, 1920x1080 celule)"""
import json, math, numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
D='/home/claude/mt/data/'; A='/home/claude/mt/assets/'
W,H=1920,1080; KM=3.9; LAT0,LON0=52.0,14.0; R=6371.0
X0=-(1060)*KM+0; # km la marginea stanga: pixelul 1060 = x 0
YC=560            # pixelul y al paralelei centrale
def proj(lon,lat):
    lon=np.radians(np.asarray(lon,float)-LON0); lat=np.radians(np.asarray(lat,float)); a=math.radians(LAT0)
    k=np.sqrt(2/(1+math.sin(a)*np.sin(lat)+math.cos(a)*np.cos(lat)*np.cos(lon)))
    x=R*k*np.cos(lat)*np.sin(lon); y=R*k*(math.cos(a)*np.sin(lat)-math.sin(a)*np.cos(lat)*np.cos(lon))
    return (x-X0)/KM, YC-y/KM
def inv(px,py):
    x=px*KM+X0; y=(YC-py)*KM; a=math.radians(LAT0); rho=np.hypot(x,y); c=2*np.arcsin(np.clip(rho/(2*R),0,1))
    with np.errstate(invalid='ignore',divide='ignore'):
        lat=np.arcsin(np.cos(c)*math.sin(a)+np.where(rho>0,y*np.sin(c)*math.cos(a)/rho,0))
        lon=np.arctan2(x*np.sin(c),rho*math.cos(a)*np.cos(c)-y*math.sin(a)*np.sin(c))
    return np.degrees(lon)+LON0,np.degrees(lat)
NAMES={'ALB':'Albania','AND':'Andorra','AUT':'Austria','BLR':'Belarus','BEL':'Belgium','BIH':'Bosnia','BGR':'Bulgaria','HRV':'Croatia','CZE':'Czechia','DNK':'Denmark','EST':'Estonia','FIN':'Finland','FRA':'France','DEU':'Germany','GRC':'Greece','HUN':'Hungary','ISL':'Iceland','IRL':'Ireland','ITA':'Italy','LVA':'Latvia','LIE':'Liechtenstein','LTU':'Lithuania','LUX':'Luxembourg','MLT':'Malta','MDA':'Moldova','MCO':'Monaco','MNE':'Montenegro','NLD':'Netherlands','MKD':'North Macedonia','NOR':'Norway','POL':'Poland','PRT':'Portugal','ROU':'Romania','SMR':'San Marino','SRB':'Serbia','SVK':'Slovakia','SVN':'Slovenia','ESP':'Spain','SWE':'Sweden','CHE':'Switzerland','UKR':'Ukraine','GBR':'United Kingdom'}
ISO2=dict(zip('ALB AND AUT BLR BEL BIH BGR HRV CZE DNK EST FIN FRA DEU GRC HUN ISL IRL ITA LVA LIE LTU LUX MLT MDA MCO MNE NLD MKD NOR POL PRT ROU SMR SRB SVK SVN ESP SWE CHE UKR GBR'.split(),'al ad at by be ba bg hr cz dk ee fi fr de gr hu is ie it lv li lt lu mt md mc me nl mk no pl pt ro sm rs sk si es se ch ua gb'.split()))
CAP={'ALB':'Tirana','AND':'Andorra','AUT':'Vienna','BLR':'Minsk','BEL':'Brussels','BIH':'Sarajevo','BGR':'Sofia','HRV':'Zagreb','CZE':'Prague','DNK':'København','EST':'Tallinn','FIN':'Helsinki','FRA':'Paris','DEU':'Berlin','GRC':'Athens','HUN':'Budapest','ISL':'Reykjavík','IRL':'Dublin','ITA':'Rome','LVA':'Riga','LIE':'Vaduz','LTU':'Vilnius','LUX':'Luxembourg','MLT':'Valletta','MDA':'Chisinau','MCO':'Monaco','MNE':'Podgorica','NLD':'Amsterdam','MKD':'Skopje','NOR':'Oslo','POL':'Warsaw','PRT':'Lisbon','ROU':'Bucharest','SMR':'San Marino','SRB':'Belgrade','SVK':'Bratislava','SVN':'Ljubljana','ESP':'Madrid','SWE':'Stockholm','CHE':'Bern','UKR':'Kiev','GBR':'London'}
SHOW={'København':'Copenhagen','Kiev':'Kyiv','Chisinau':'Chișinău','Andorra':'Andorra la Vella'}
MERGE={'GIB':'GBR','JEY':'GBR','GGY':'GBR','IMN':'GBR','FRO':'DNK','ALD':'FIN','ALA':'FIN','VAT':'ITA','CYN':'GREY','CNM':'GREY','WSB':'GREY','ESB':'GREY'}
IDS=list(NAMES); IX={k:i for i,k in enumerate(IDS)}; NEU,GREY=100,101
S=3
def main():
    own=Image.new('I',(W*S,H*S),-1); dr=ImageDraw.Draw(own)
    fs=json.load(open(D+'ctry10.json'))['features']
    order=[]
    for f in fs:
        a=f['properties']['ADM0_A3']; a=MERGE.get(a,a); g=f['geometry']
        polys=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
        for p in polys:
            o=np.array(p[0],float)
            if o[:,0].max()<-60 or o[:,0].min()>75 or o[:,1].max()<22: continue
            code=IX.get(a, NEU if a=='KOS' else GREY)
            cx,cy=o.mean(0)
            if a=='RUS' and 32<cx<37 and 44<cy<46.4: code=IX['UKR']   # granitele ONU
            order.append((code,p,np.ptp(o[:,0])*np.ptp(o[:,1])))
    order.sort(key=lambda t:-t[2])
    for code,p,_ in order:
        for i,rg in enumerate(p):
            x,y=proj([q[0] for q in rg],[q[1] for q in rg])
            if np.ptp(x)<.2 and np.ptp(y)<.2: continue
            if i==0: dr.polygon(list(zip(x*S,y*S)),fill=code)
    # golurile (enclavele) sunt acoperite de poligoanele mai mici, desenate la urma; lacurile mari raman apa
    lk=Image.new('L',(W*S,H*S),0); dl=ImageDraw.Draw(lk)
    for f in json.load(open(D+'lakes.json'))['features']:
        if (f['properties'].get('scalerank') or 9)>3: continue
        g=f['geometry']
        for p in (g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]):
            o=np.array(p[0],float)
            if o[:,0].min()<-30 or o[:,0].max()>60 or o[:,1].min()<30: continue
            x,y=proj(o[:,0],o[:,1]); dl.polygon(list(zip(x*S,y*S)),fill=255)
    hi=np.asarray(own,np.int32).astype(np.int16).copy(); lake=np.asarray(lk)>0
    landhi=((hi>=0)&~lake)
    # celula = votul celor 9 subpixeli (centru daca e uscat)
    home=np.full((H,W),-1,np.int16); c=hi[1::3,1::3]; home[:]=c
    frac=landhi.reshape(H,S,W,S).mean((1,3)); home[(frac<.34)]=-1
    miss=(home<0)&(frac>=.34)
    if miss.any():
        idx=ndi.distance_transform_edt(home<0,return_distances=False,return_indices=True); home[miss]=home[tuple(i[miss] for i in idx)]
    # microstate: cel putin un disc
    cj=json.load(open(D+'cities.json'))['features']; caps={}; cities=[]
    want={(k,v) for k,v in CAP.items()}
    for f in cj:
        q=f['properties']; a=MERGE.get(q['adm0_a3'],q['adm0_a3'])
        if a=='RUS' and 32<q['longitude']<37 and 44<q['latitude']<46.4: a='UKR'
        if a not in IX: continue
        x,y=proj(q['longitude'],q['latitude']); x,y=float(x),float(y)
        if not(0<=x<W and 0<=y<H): continue
        nm=q['name']; k=(a,nm) in want or (a==q['adm0_a3'] and q['nameascii']==CAP[a] and q['adm0cap'])
        if k: caps[a]=(x,y)
        cities.append([SHOW.get(nm,nm),IX[a],x,y,int(q['pop_max']),bool(k)])
    lost=[k for k in IDS if k not in caps]; print('capitale lipsa',lost)
    yy,xx=np.mgrid[0:H,0:W]
    for a,r in (('MCO',2.3),('SMR',2.3),('LIE',2.3),('AND',3.2),('MLT',3.0),('LUX',0)):
        x,y=caps[a]
        if r: m=np.hypot(xx-x,yy-y)<=r; home[m]=IX[a]; hm=np.hypot(np.arange(W*S)[None,:]/S-x,np.arange(H*S)[:,None]/S-y)<=r+.3; landhi|=hm
    for a,(x,y) in list(caps.items()):      # capitala pe o celula proprie
        i,j=int(round(y)),int(round(x))
        if home[i,j]!=IX[a]:
            m=home==IX[a]; d=np.where(m,(yy-y)**2+(xx-x)**2,1e9); i,j=np.unravel_index(d.argmin(),d.shape); print('mut',a,round(math.sqrt(d.min()),1))
        caps[a]=(int(j),int(i))
    n=len(IDS); area=np.bincount(home[(home>=0)&(home<n)],minlength=n)
    P=json.load(open(D+'pop2026.json')); pop=np.zeros((H,W),np.float32)
    for k,i in IX.items():
        m=home==i; T=P[k]*1000.
        cs=[c for c in cities if c[1]==i]; tot=sum(c[4] for c in cs)/1000.
        share=min(.62,.0+tot/T*.95) if T else 0; city=np.zeros((H,W),np.float32)
        for c in cs:
            r=3.2+1.1*math.log10(max(c[4],1e4)/1e4); x,y=c[2],c[3]; a0,a1,b0,b1=int(max(0,y-18)),int(min(H,y+19)),int(max(0,x-18)),int(min(W,x+19))
            city[a0:a1,b0:b1]+=c[4]*np.exp(-((yy[a0:a1,b0:b1]-y)**2+(xx[a0:a1,b0:b1]-x)**2)/(2*r*r))/(r*r)
        city*=m; s=city.sum(); base=m/max(m.sum(),1)
        pop+=T*((share*city/s if s>0 else 0)+(1-(share if s>0 else 0))*base)
    # relief
    dem=np.load(D+'dem.npy'); Z=6
    def dsample(px,py):
        lon,lat=inv(px,py); n2=2**Z; tx=(lon+180)/360*n2; la=np.radians(np.clip(lat,-80,80)); ty=(1-np.log(np.tan(la)+1/np.cos(la))/math.pi)/2*n2
        return ndi.map_coordinates(dem,[(ty-12)*256-.5,(tx-24)*256-.5],order=1,mode='nearest')
    K=2; gy,gx=np.mgrid[0:H*K,0:W*K]; e=dsample((gx+.5)/K,(gy+.5)/K).astype(np.float32); e=np.maximum(e,0)
    es=ndi.gaussian_filter(e,.8); dy,dx=np.gradient(es); km=KM/K*1000; sl=np.stack([-dx/km*9,dy/km*9,np.ones_like(es)]); sl/=np.linalg.norm(sl,axis=0)
    l=np.array([-.55,.55,.63]); hs=(sl*l[:,None,None]).sum(0); hs=np.clip((hs-.63)*1.15+.5,0,1)
    eg=e.reshape(H,K,W,K).mean((1,3)); rug=e.reshape(H,K,W,K).std((1,3)); rug=ndi.uniform_filter(rug,3)
    slow=np.clip(1/(1+eg/900+rug/110),.16,1).astype(np.float32)
    sea=ndi.distance_transform_edt(home<0).astype(np.float32)
    np.savez_compressed(D+'board.npz',home=home,landhi=np.packbits(landhi),lshape=np.array(landhi.shape),relief=(hs*255).astype(np.uint8),slow=slow,seadist=np.minimum(sea,255).astype(np.uint8),pop=pop)
    json.dump(dict(ids=IDS,names=NAMES,iso2=ISO2,cap={k:SHOW.get(CAP[k],CAP[k]) for k in IDS},capxy=caps,pop=P,cities=cities,area=area.tolist(),W=W,H=H,KM=KM),open(D+'board.json','w'),ensure_ascii=False)
    print('ok',n,'tari; celule',int(area.sum()),'pop',round(float(pop.sum())/1000,1),'mil'); print(sorted(zip(area.tolist(),IDS))[:9])
    # previzualizare
    rng=np.random.default_rng(3); pal=rng.integers(70,235,(n,3)); im=np.zeros((H,W,3),np.uint8); im[:]=(18,34,64); im[home==GREY]=(70,76,90); im[home==NEU]=(120,120,120)
    for i in range(n): im[home==i]=pal[i]
    hs1=hs.reshape(H,K,W,K).mean((1,3)); im=(im*np.where(home[...,None]>=0,.55+.9*hs1[...,None],1)).clip(0,255).astype(np.uint8)
    I=Image.fromarray(im); d=ImageDraw.Draw(I)
    for k,(x,y) in caps.items(): d.ellipse((x-3,y-3,x+3,y+3),fill=(255,255,255))
    I.resize((1280,720)).save('/home/claude/mt/ep01/board.jpg',quality=80)
if __name__=='__main__': main()
