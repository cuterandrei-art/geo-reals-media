# python3 arttest.py h|v out.jpg "expr;;expr"  : drawn scenes without the map engine
import sys,re,os,math,json
import numpy as np, cv2
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
cv2.setNumThreads(1)
MODE,OUT_,EX=sys.argv[1:4]; V=MODE=='v'; W,H=(1080,1920) if V else (1920,1080); HERE='/home/claude/ep18'; EUC=(120,170,255); A=HERE+'/assets'; P=30 if V else 26
b=open('/home/claude/geo-reals-media/europa-2031/engine/ep_base.py').read()
b=b.replace('    f = font(name, size, weight)\n    if track:','    f = font(name, size, weight)\n    if track:');i=b.index('FONTS = {'); j=b.index('def draw_arrow'); src=b[i:j].replace("FONTS = {","FONTS = {'hand':'Caveat.ttf',")
def ease(t): t=min(1,max(0,t)); return t*t*(3-2*t)
def fade_in(t,t0,d=0.3): return min(1,max(0,(t-t0)/d))
exec(src); A16='/home/claude/geo-reals-media/europa-2031/episodes/ep16/'; exec(open(A16+'art16.py').read()); exec(open(A16+'art16n.py').read()); exec(open('/home/claude/geo-reals-media/europa-2031/episodes/ep17/art17n.py').read()); exec(open('art18n.py').read())
S=lambda i:0.0
E=lambda i:10.0
fs=[]
import time
for e in EX.split(';;'):
    t0=time.time(); f=eval(e); f=f[0] if isinstance(f,tuple) else f; eval(e); print(e[:40],round(time.time()-t0,2))
    f=cv2.resize(f,None,fx=.42 if not V else .33,fy=.42 if not V else .33,interpolation=cv2.INTER_AREA); fs.append(f)
n=2 if not V else 5
while len(fs)%n: fs.append(np.zeros_like(fs[0]))
im=np.concatenate([np.concatenate(fs[q:q+n],1) for q in range(0,len(fs),n)],0); cv2.imwrite(OUT_,cv2.cvtColor(im,cv2.COLOR_RGB2BGR),[1,88])
