"""Harta lumii pentru ecranul NEXT TRIAL (episodul 2: 12 fusuri orare)"""
import json,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H=864,486; S=2; w,h=W*S,H*S; im=Image.new('RGB',(w,h),(15,26,52)); d=ImageDraw.Draw(im,'RGBA')
X=lambda lo:(lo+180)/360*w; Y=lambda la:h*(.5-(la-14)/152)
land=Image.new('L',(w,h),0); dl=ImageDraw.Draw(land); bo=Image.new('L',(w,h),0); db=ImageDraw.Draw(bo)
for f in json.load(open('/home/claude/mt/data/ctry10.json'))['features']:
    if f['properties']['ADMIN']=='Antarctica': continue
    g=f['geometry']; P=[g['coordinates']] if g['type']=='Polygon' else g['coordinates']
    for p in P:
        r=[(X(a),Y(b)) for a,b in p[0][::4 if len(p[0])>60 else 1]]
        if len(r)>2: dl.polygon(r,fill=255); db.line(r+[r[0]],fill=255,width=2)
m=np.asarray(land,np.float32)/255; b=np.asarray(bo,np.float32)/255; Z=np.zeros(w,np.float32)
for z in (-10,-9,-8,-4,-3,1,3,4,5,11,12):
    a,c=X(z*15-7.5),X(z*15+7.5); xs=np.arange(w); Z=np.maximum(Z,((xs>=a+2)&(xs<=c-2)).astype(np.float32))
    if z==12: Z=np.maximum(Z,(xs<=X(-172.5)-2).astype(np.float32))
A=np.asarray(im,np.float32); g=np.array([232,178,58.]); sea=A*(1-.16*Z[None,:,None])+g*.16*Z[None,:,None]; ld=np.array([74,86,116.])*(1-Z[None,:,None])+g*Z[None,:,None]; o=sea*(1-m[...,None])+ld*m[...,None]; o=o*(1-.55*(b*m)[...,None])+np.array([15,26,52.])*.55*(b*m)[...,None]
im=Image.fromarray(np.clip(o,0,255).astype(np.uint8)); d=ImageDraw.Draw(im,'RGBA')
for k in range(-12,13): d.line((X(k*15-7.5),0,X(k*15-7.5),h),fill=(246,240,225,34),width=2)
f=ImageFont.truetype([p for p in __import__('glob').glob('/home/claude/mt/assets/**/*.ttf',recursive=True) if 'Anton' in p][0],300*S); d.text((w/2,h/2-10*S),'?',font=f,fill=(246,240,225,235),anchor='mm',stroke_width=9*S,stroke_fill=(13,20,38,255))
im.resize((W,H),Image.LANCZOS).save('/home/claude/mt/ep01/next.png'); print('ok')
