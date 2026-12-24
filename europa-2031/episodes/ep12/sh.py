# python3 sh.py h|v out.jpg fake|real sid[:frac],sid,...   small contact sheet by scene name
import sys,os
mode,out,src,ids=sys.argv[1:5]; scl=float(sys.argv[5]) if len(sys.argv)>5 else .36
sys.argv=['x',mode,'/dev/null']
s=open('ep_fake.py' if src=='fake' else 'ep_render.py').read().replace("if __name__ == '__main__':\n    main()","")
exec(compile(s,'ep','exec'))
fs=[]
for q in ids.split(','):
    if ':' in q: a,f=q.split(':'); f=float(f)
    else: a,f=q,.6
    if a.startswith('@'): t=S(a[1:])+f*LN[a[1:]]['dur']
    elif a.replace('.','').isdigit(): t=float(a)
    else: o=next(o for o in SCENES if o['id']==a); t=o['t0']+f*(min(o['t1'],TOTAL)-o['t0'])
    im=cv2.resize(render(t),None,fx=scl,fy=scl,interpolation=cv2.INTER_AREA); cv2.putText(im,f'{q} {t:.1f}',(6,im.shape[0]-8),0,.5,(0,255,0),1); fs.append(im)
n=3 if mode=='h' else 6
while len(fs)%n: fs.append(np.zeros_like(fs[0]))
im=np.concatenate([np.concatenate(fs[i:i+n],1) for i in range(0,len(fs),n)],0)
cv2.imwrite(out,cv2.cvtColor(im,cv2.COLOR_RGB2BGR),[cv2.IMWRITE_JPEG_QUALITY,85])
