"""Desene: judecatorul (stari), steagurile, textele. python3 art.py -> assets/judge/*.png"""
import sys, json, subprocess, os, numpy as np
sys.path.insert(0,'/home/claude/kit')
from PIL import Image, ImageDraw, ImageFont
A='/home/claude/mt/assets/'
INK='#141B30'; CREAM='#F6F0E1'; SHADE='#D8CDB4'; GOLD='#E8B23A'
def judges():
    import importlib.util
    src=open('/home/claude/kit/make.py').read(); src=src[:src.index("g=b64(globe(500))")]; ns={}; exec(src,ns)
    g=ns['b64'](ns['globe'](500)); base=ns['judge'](g); os.makedirs(A+'judge',exist_ok=True)
    mouth0='<path d="M346 556 Q400 528 454 556" fill="none" stroke="#141B30" stroke-width="15" stroke-linecap="round"/>'; assert mouth0 in base
    M=[mouth0,
       f'<path d="M350 540 Q400 522 450 540 Q440 572 400 574 Q360 572 350 540 Z" fill="#5A1420" stroke="{INK}" stroke-width="11" stroke-linejoin="round"/><path d="M362 543 Q400 531 438 543 L434 550 Q400 540 366 550 Z" fill="{CREAM}"/>',
       f'<path d="M346 532 Q400 512 454 532 Q448 598 400 602 Q352 598 346 532 Z" fill="#5A1420" stroke="{INK}" stroke-width="12" stroke-linejoin="round"/><path d="M360 536 Q400 522 440 536 L436 548 Q400 536 364 548 Z" fill="{CREAM}"/><path d="M370 582 Q400 562 430 582 Q418 596 400 597 Q382 596 370 582 Z" fill="#C4515F"/>',
       f'<ellipse cx="400" cy="558" rx="30" ry="33" fill="#5A1420" stroke="{INK}" stroke-width="12"/>']
    i=base.index('<g transform="translate(606 660) rotate(-32)">'); gav=base[i:]; body=base[:i]
    e0=body.index('<path d="M250 414 A62 62'); e1=body.index('<g fill="none" stroke="#E8B23A" stroke-width="13">'); lids=body[e0:e1]
    shut=''.join(f'<ellipse cx="{c}" cy="414" rx="62" ry="62" fill="#1B4C8C" stroke="{INK}" stroke-width="10"/><path d="M{c-56} 432 Q{c} 452 {c+56} 432" fill="none" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>' for c in (312,488))
    wide=''  # fara pleoape: surprins
    G={'n':gav,'u':gav.replace('translate(606 660) rotate(-32)','translate(648 540) rotate(8)'),'d':gav.replace('translate(606 660) rotate(-32)','translate(560 716) rotate(-64)')}
    for mi,m in enumerate(M):
        for en,el in (('o',lids),('c',shut),('w',wide)):
            b=body.replace(lids,el).replace(mouth0,m)
            if en=='w': b=b.replace('330 Q290 300 372 350 L366 374 Q296 336 236 356','300 Q290 262 372 306 L368 330 Q296 296 236 324').replace('330 Q510 300 428 350 L434 374 Q504 336 564 356','300 Q510 262 428 306 L432 330 Q504 296 564 324')
            for gn,gg in G.items():
                if gn!='n' and mi not in(0,1): continue
                svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 830">{b}{gg}</svg>'; p=f'{A}judge/{mi}{en}{gn}'
                open('/tmp/j.svg','w').write(svg); subprocess.run(['rsvg-convert','--unlimited','-w','900','-o',p+'.png','/tmp/j.svg'],check=True)
    print(len(os.listdir(A+'judge')),'cadre judecator')
F={}
def font(n,s):
    k=(n,s)
    if k not in F: F[k]=ImageFont.truetype(A+{'A':'Anton-Regular.ttf','B':'BarlowCondensed-Bold.ttf','S':'BarlowCondensed-SemiBold.ttf','M':'BarlowCondensed-Medium.ttf'}[n],s)
    return F[k]
def text(s,f='A',size=40,fill=(246,240,225),stroke=0,sfill=(13,20,38),pad=4,ls=0):
    """sprite RGBA premultiplicat (float32 0..1)"""
    ft=font(f,size); w=int(sum(ft.getlength(c)+ls for c in s) if ls else ft.getlength(s))+2*(pad+stroke)+2; a,d=ft.getmetrics(); h=a+d+2*(pad+stroke)
    im=Image.new('RGBA',(max(w,2),h),(0,0,0,0)); dr=ImageDraw.Draw(im)
    if ls:
        x=pad+stroke
        for c in s: dr.text((x,pad+stroke),c,font=ft,fill=fill,stroke_width=stroke,stroke_fill=sfill); x+=ft.getlength(c)+ls
    else: dr.text((pad+stroke,pad+stroke),s,font=ft,fill=fill,stroke_width=stroke,stroke_fill=sfill)
    return pre(im)
def pre(im):
    a=np.asarray(im.convert('RGBA'),np.float32)/255; a=a.copy(); a[...,:3]*=a[...,3:]; return a
def flag(iso,w,h=None,r=6,ring=2):
    h=h or int(w*.7); S=3; f=Image.open(f'{A}flags/{iso}.png').convert('RGB').resize((w*S,h*S),Image.LANCZOS); m=Image.new('L',(w*S,h*S),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w*S-1,h*S-1),r*S,fill=255)
    f.putalpha(m); d=ImageDraw.Draw(f); d.rounded_rectangle((1,1,w*S-2,h*S-2),r*S,outline=(246,240,225,235),width=ring*S); return pre(f.resize((w,h),Image.LANCZOS))
def panel(w,h,fill=(13,20,38,215),r=14,line=None,lw=3):
    S=2; im=Image.new('RGBA',(w*S,h*S),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((0,0,w*S-1,h*S-1),r*S,fill=fill)
    if line: d.rounded_rectangle((lw,lw,w*S-1-lw,h*S-1-lw),r*S-lw,outline=line,width=lw*S)
    return pre(im.resize((w,h),Image.LANCZOS))
def blit(dst,sp,x,y,al=1.):
    """dst float32 HxWx3 0..1"""
    H,W=dst.shape[:2]; h,w=sp.shape[:2]; x=int(round(x)); y=int(round(y)); x0,y0=max(0,x),max(0,y); x1,y1=min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0 or al<=.003: return
    s=sp[y0-y:y1-y,x0-x:x1-x]; d=dst[y0:y1,x0:x1]
    if al>=.999: d*=1-s[...,3:]; d+=s[...,:3]
    else: d*=1-s[...,3:]*al; d+=s[...,:3]*al
def scaled(sp,k):
    import cv2; return cv2.resize(sp,(max(1,int(sp.shape[1]*k)),max(1,int(sp.shape[0]*k))),interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_LINEAR)
if __name__=='__main__': judges()
