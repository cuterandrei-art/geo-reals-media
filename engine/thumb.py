"""Miniatura 1280x720: imperiul ascuns sub semne de intrebare"""
import sys,numpy as np,cv2; sys.path.insert(0,'/home/claude/mt/engine')
from render import Show; import render; from art import *; from PIL import Image,ImageDraw,ImageFilter
ep,tick,cx,cy,z,o=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5]),sys.argv[6]
s=Show(ep); s.go(tick); s.flags_tr(True); W,H=1920,1080; out=np.zeros((H,W,3),np.float32); P=np.zeros((H,W),np.int16); x,y=cx,cy; fx,fy=1130,560; u0,v0=x-fx/z,min(max(y-fy/z,0),s.GH-H/z-1)
r=640/np.maximum(s.tr[:,2]*z,1e-3); lv=np.clip(np.floor(np.log2(np.maximum(r,1e-3))+.75),0,4).astype(np.int64); LA,l=(s.L15,1.5) if z<1.75 else (s.L3,3.)
render.base(out,P,s.owx,s.tcap,LA,l,s.rel,s.S2,2.,s.tr[:,0],s.tr[:,1],s.tr[:,2],s.tr[:,3],lv,s.atl,s.off,s.lw,s.lh,u0,v0,1/z,tick,-9,s.qm); render.edges(out,P,3)
F=np.clip(out,0,255)/255
# contur alb-auriu gros in jurul imperiului
m=(P==s.winner).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((9,9),np.uint8)); n_,l_,s_,_=cv2.connectedComponentsWithStats(1-m)
for q_ in range(1,n_):
    if s_[q_,4]<2600: m[l_==q_]=1
n_,l_,s_,_=cv2.connectedComponentsWithStats(m)
for q_ in range(1,n_):
    if s_[q_,4]<900: m[l_==q_]=0
d=cv2.distanceTransform(1-m,cv2.DIST_L2,5); g=np.exp(-d/26.)[...,None]*(1-m[...,None]); F=F*(1-.55*g)+np.array([1,.83,.35])*.55*g; M_=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.2)[...,None]; rl=F.mean(2,keepdims=True); F=F*(1-M_)+(np.array([.075,.07,.11])+.10*(rl-.55))*M_; e=((d>0)&(d<9))[...,None].astype(np.float32); e=cv2.GaussianBlur(e,(3,3),0); e=e[...,None] if e.ndim==2 else e; F=F*(1-e)+np.array([1,.97,.88])*e
# contrast si saturatie
gr=F.mean(2,keepdims=True); F=np.clip(gr+(F-gr)*1.18,0,1); F=np.clip((F-.5)*1.1+.52,0,1); F=F.astype(np.float32)
v=np.clip(1-((np.linspace(0,1,W)[None,:]<.34)*(1-np.linspace(0,1,W)[None,:]/.34))*.62,0,1)[...,None]; F*=v.astype(np.float32)
def T(t,x,y,z,c,st=20,rot=0):
    a=text(t,'A',z,c,st,pad=10); blit(F,a,x,y); return a.shape
T("WHO",52,12,300,(255,255,255)); T("IS THIS?",52,312,196,(255,196,40))
n,lb,st_,ce=cv2.connectedComponentsWithStats(m); k=1+int(st_[1:,4].argmax()); dt=cv2.distanceTransform((lb==k).astype(np.uint8),cv2.DIST_L2,5); yy,xx=np.unravel_index(dt.argmax(),dt.shape); R=dt.max(); a=text('?','A',int(R*2.5),(255,196,40),14,(13,20,38),pad=10); blit(F,a,xx-a.shape[1]/2,yy-a.shape[0]*.53)
j=pre(Image.open('/home/claude/mt/assets/judge/3wn.png').convert('RGBA').resize((610,633),Image.LANCZOS)); blit(F,j,30,1080-548)
def sg(t,z):
    f=font('A',z); w=int(f.getlength(t))+70; h=z+58; im=Image.new('RGBA',(w,h),(0,0,0,0)); q=ImageDraw.Draw(im); q.rounded_rectangle((4,4,w-5,h-5),14,outline=(235,48,52,255),width=11,fill=(255,250,240,240)); q.text((34,12),t,font=f,fill=(225,40,46,255)); return pre(im.rotate(5,expand=True,resample=Image.BICUBIC))
q=sg('FIRST ONE OUT',104); blit(F,q,1920-q.shape[1]-34,1080-q.shape[0]-26)
Image.fromarray((np.clip(F,0,1)*255).astype(np.uint8)).resize((1280,720),Image.LANCZOS).save(o,quality=93)
im=Image.open(o); C=Image.new('RGB',(1280+340,720),(24,24,24)); C.paste(im,(0,0)); C.paste(im.resize((320,180),Image.LANCZOS),(1290,20)); C.paste(im.resize((168,94),Image.LANCZOS),(1290,230)); C.save(ep+'/thumb_check.jpg',quality=88)
import os; print(os.path.getsize(o)//1024,'KB')
