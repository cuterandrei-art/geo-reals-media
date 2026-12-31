import json, math, base64, io, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw
D='/home/claude/kitdata/'; O='/home/claude/kit/'
INK='#141B30'; CREAM='#F6F0E1'; SHADE='#D8CDB4'; GOLD='#E8B23A'; ROBE='#8E1F33'

def rings(geom):
    P=geom['coordinates'] if geom['type']=='MultiPolygon' else [geom['coordinates']]
    for poly in P: yield poly

# ---- glob ortografic, din harta reala
def globe(R, lon0=8, lat0=22, ss=2):
    W,H=5400,2700
    m=Image.new('L',(W,H),0); d=ImageDraw.Draw(m)
    for f in json.load(open(D+'land.json'))['features']:
        for poly in rings(f['geometry']):
            for i,r in enumerate(poly):
                d.polygon([((x+180)/360*W,(90-y)/180*H) for x,y in r],fill=255 if i==0 else 0)
    M=np.asarray(m,dtype=np.float32)/255
    r=R*ss; n=2*r
    yy,xx=np.mgrid[0:n,0:n]; x=(xx+.5-r)/r; y=-(yy+.5-r)/r; rho=np.sqrt(x*x+y*y); ins=rho<=1
    c=np.arcsin(np.clip(rho,0,1)); la0=math.radians(lat0); lo0=math.radians(lon0)
    with np.errstate(divide='ignore',invalid='ignore'):
        lat=np.arcsin(np.clip(np.cos(c)*math.sin(la0)+np.where(rho>0,y*np.sin(c)*math.cos(la0)/rho,0),-1,1))
        lon=lo0+np.arctan2(x*np.sin(c),rho*math.cos(la0)*np.cos(c)-y*math.sin(la0)*np.sin(c))
    lon=(np.degrees(lon)+540)%360-180; lat=np.degrees(lat)
    land=M[np.clip(((90-lat)/180*H).astype(int),0,H-1),np.clip(((lon+180)/360*W).astype(int),0,W-1)]
    oc=np.array([38,98,160],float); oc2=np.array([20,56,110],float); la=np.array([240,205,128],float); la2=np.array([206,158,84],float)
    sh=np.clip(((x+.45)**2+(y-.5)**2)**.5/1.65,0,1)[...,None]
    col=(oc*(1-sh)+oc2*sh)*(1-land[...,None])+(la*(1-sh)+la2*sh)*land[...,None]
    im=np.dstack([col,np.where(ins,255,0)]).astype(np.uint8)
    return Image.fromarray(im,'RGBA').resize((2*R,2*R),Image.LANCZOS)

def b64(im):
    b=io.BytesIO(); im.save(b,'PNG'); return base64.b64encode(b.getvalue()).decode()

def curl_roll(cx,cy,w=128,h=70,flip=1):
    x=cx-w/2; o=cx+flip*(w/2-h/2)
    return (f'<rect x="{x}" y="{cy-h/2}" width="{w}" height="{h}" rx="{h/2}" fill="{CREAM}" stroke="{INK}" stroke-width="11"/>'
            f'<circle cx="{o}" cy="{cy}" r="{h*.2}" fill="none" stroke="{SHADE}" stroke-width="9"/>'
            f'<path d="M{cx-flip*w*.3} {cy+h*.1} H{o-flip*h*.42}" stroke="{SHADE}" stroke-width="8" stroke-linecap="round"/>')

def judge(g):
    """desenul judecatorului intr-un sistem 800x800"""
    s=[]
    # roba si guler
    s.append(f'<path d="M96 830 C112 690 220 628 400 628 C580 628 688 690 704 830 Z" fill="{ROBE}" stroke="{INK}" stroke-width="14"/>')
    s.append(f'<path d="M262 648 L400 806 L538 648 L486 632 L400 730 L314 632 Z" fill="#6B1526" stroke="{INK}" stroke-width="10" stroke-linejoin="round"/>')
    # glob
    s.append(f'<circle cx="400" cy="392" r="262" fill="{INK}"/><image x="{400-250}" y="{392-250}" width="500" height="500" href="data:image/png;base64,{g}"/>')
    # bavete
    s.append(f'<path d="M392 640 L330 770 L384 786 L400 664 Z M408 640 L470 770 L416 786 L400 664 Z" fill="{CREAM}" stroke="{INK}" stroke-width="11" stroke-linejoin="round"/>')
    # peruca: calota
    s.append(f'<path d="M136 372 C120 190 250 92 400 92 C550 92 680 190 664 372 C640 330 610 300 566 284 C520 268 470 270 430 236 C416 224 408 214 400 200 C392 214 384 224 370 236 C330 270 280 268 234 284 C190 300 160 330 136 372 Z" fill="{CREAM}" stroke="{INK}" stroke-width="14" stroke-linejoin="round"/>')
    for (a,b,c,d,e,f) in ((206,232,262,150,376,140),(594,232,538,150,424,140),(188,290,250,206,372,190),(612,290,550,206,428,190)):
        s.append(f'<path d="M{a} {b} Q{c} {d} {e} {f}" fill="none" stroke="{SHADE}" stroke-width="11" stroke-linecap="round"/>')
    for k,cy in enumerate((392,462,532,602)):
        dx=[0,4,16,36][k]
        s.append(curl_roll(142+dx,cy,flip=-1)); s.append(curl_roll(658-dx,cy,flip=1))
    # ochi
    for cx,px in ((312,322),(488,478)):
        s.append(f'<ellipse cx="{cx}" cy="414" rx="62" ry="62" fill="#fff" stroke="{INK}" stroke-width="11"/>')
        s.append(f'<circle cx="{px}" cy="424" r="27" fill="{INK}"/><circle cx="{px+9}" cy="414" r="8" fill="#fff"/>')
    s.append(f'<path d="M250 414 A62 62 0 0 1 374 414 L374 402 Q312 384 250 396 Z" fill="#1B4C8C" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>')
    s.append(f'<path d="M550 414 A62 62 0 0 0 426 414 L426 402 Q488 384 550 396 Z" fill="#1B4C8C" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>')
    # ochelari aurii
    s.append(f'<g fill="none" stroke="{GOLD}" stroke-width="13"><circle cx="312" cy="414" r="74"/><circle cx="488" cy="414" r="74"/><path d="M382 396 Q400 380 418 396"/></g>')
    # sprancene
    for sg in (1,-1):
        p=lambda x:400+sg*(x-400)
        s.append(f'<path d="M{p(228)} 330 Q{p(290)} 300 {p(372)} 350 L{p(366)} 374 Q{p(296)} 336 {p(236)} 356 Z" fill="{CREAM}" stroke="{INK}" stroke-width="10" stroke-linejoin="round"/>')
    # gura
    s.append(f'<path d="M346 556 Q400 528 454 556" fill="none" stroke="{INK}" stroke-width="15" stroke-linecap="round"/>')
    # ciocanel
    s.append(f'<g transform="translate(606 660) rotate(-32)"><rect x="-14" y="10" width="28" height="170" rx="12" fill="#B06A35" stroke="{INK}" stroke-width="11"/>'
             f'<rect x="-92" y="-52" width="184" height="88" rx="16" fill="#8A4A26" stroke="{INK}" stroke-width="12"/>'
             f'<rect x="-62" y="-52" width="20" height="88" fill="{GOLD}" stroke="{INK}" stroke-width="7"/><rect x="42" y="-52" width="20" height="88" fill="{GOLD}" stroke="{INK}" stroke-width="7"/></g>')
    return ''.join(s)

def render(svg,out,w):
    open(O+out+'.svg','w').write(svg)
    subprocess.run(['rsvg-convert','--unlimited','-w',str(w),'-o',O+out+'.png',O+out+'.svg'],check=True)

g=b64(globe(500))
avatar=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 800"><defs><radialGradient id="bg" cx="50%" cy="42%" r="70%"><stop offset="0" stop-color="#F2C24E"/><stop offset="1" stop-color="#C98A1B"/></radialGradient></defs>
<rect width="800" height="800" fill="url(#bg)"/>{judge(g)}</svg>'''
render(avatar,'avatar',800)

# ---- banner: harta reala, tarile taiate de meridianul zero in auriu
def banner():
    S=9.4; X0=742; LATC=27; Yc=720
    mer=lambda la: math.degrees(math.log(math.tan(math.pi/4+math.radians(max(-78,min(83,la)))/2)))
    y=lambda la: Yc-(mer(la)-mer(LATC))*S*.98
    zero={'GBR','FRA','ESP','DZA','MLI','BFA','TGO','GHA'}
    out=[]
    for f in json.load(open(D+'ctry.json'))['features']:
        a=f['properties']['ADM0_A3']
        if a=='ATA': continue
        d=''
        for poly in rings(f['geometry']):
            for r in poly:
                xs=[p[0] for p in r]
                if max(xs)-min(xs)<.35: continue
                d+='M'+'L'.join(f'{X0+p[0]*S:.1f} {y(p[1]):.1f}' for p in r)+'Z'
        if not d: continue
        fill=GOLD if a in zero else '#2B3F66'
        for k in (0,360*S):
            t=f' transform="translate({k:.1f} 0)"' if k else ''
            out.append(f'<path d="{d}" fill="{fill if not k else "#2B3F66"}" stroke="#131C33" stroke-width="2.2"{t}/>')
    j=.545; jx=X0-400*j; jy=Yc-398*j+2
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2560 1440"><defs>
<radialGradient id="v" cx="50%" cy="50%" r="65%"><stop offset="0" stop-color="#1A2747"/><stop offset="1" stop-color="#0B1224"/></radialGradient>
<linearGradient id="k" x1="0" x2="1"><stop offset="0" stop-color="#0E1730" stop-opacity="0"/><stop offset=".18" stop-color="#0E1730" stop-opacity=".62"/><stop offset=".86" stop-color="#0E1730" stop-opacity=".62"/><stop offset="1" stop-color="#0E1730" stop-opacity="0"/></linearGradient></defs>
<rect width="2560" height="1440" fill="url(#v)"/>{''.join(out)}
<path d="M{X0} 0V1440" stroke="{GOLD}" stroke-width="7" stroke-dasharray="2 20" stroke-linecap="round"/>
<rect x="850" y="0" width="1500" height="1440" fill="url(#k)"/>
<g transform="translate({jx} {jy}) scale({j})">{judge(g)}</g>
<rect x="0" y="934" width="2560" height="506" fill="#0B1224"/><rect x="0" y="934" width="2560" height="8" fill="{GOLD}"/>
<text x="1000" y="758" font-family="Anton" font-size="206" fill="{CREAM}" letter-spacing="4">MAP TRIALS</text>
<text x="1005" y="846" font-family="Barlow Condensed" font-weight="600" font-size="60" fill="{GOLD}" letter-spacing="2">193 COUNTRIES. REAL DATA. ONE VERDICT.</text></svg>'''
render(banner(),'banner',2560)

# plansa de control: avatar mare, rotund la 98 si 48 px, bannerul intreg si fasia de desktop
a=Image.open(O+'avatar.png').convert('RGB'); b=Image.open(O+'banner.png').convert('RGB')
W=Image.new('RGB',(1500,1130),'#ffffff'); W.paste(a.resize((520,520),Image.LANCZOS),(10,10))
def rnd(n):
    k=a.resize((n*4,n*4),Image.LANCZOS); m=Image.new('L',(n*4,n*4),0); ImageDraw.Draw(m).ellipse((0,0,n*4,n*4),fill=255)
    return k.resize((n,n),Image.LANCZOS),m.resize((n,n),Image.LANCZOS)
yy=20
for n in (176,98,48,24):
    k,m=rnd(n); W.paste(k,(550,yy),m); yy+=n+20
W.paste(b.resize((740,416),Image.LANCZOS),(750,10))
W.paste(b.crop((0,508,2560,931)).resize((1480,245),Image.LANCZOS),(10,560))
W.paste(b.crop((507,508,2053,931)).resize((1100,301),Image.LANCZOS),(10,815))
W.save(O+'check.jpg',quality=88)
