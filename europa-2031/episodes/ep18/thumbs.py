import sys,os; os.environ['NOSUBS']='1'
sys.argv=['x',sys.argv[1],'/dev/null']; MO=sys.argv[1]
src=open('ep_render.py').read().replace("if __name__ == '__main__':\n    main()","")
exec(compile(src,'ep_render.py','exec'))
def sv(fr,p,k=1.25): cv2.imwrite(p, cv2.cvtColor((fr.astype(np.float32)*k).clip(0,255).astype(np.uint8),cv2.COLOR_RGB2BGR))
wa=lambda f,z,x,y: cv2.warpAffine(f,np.float32([[z,0,x],[0,z,y]]),(f.shape[1],f.shape[0]),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
if MO=='h':
    sv(wa(old18(6.0,'back'),1.28,-300,-330),'thumb_a.png',1.12); sv(wa(desk18(3.0,'mic'),1.12,-60,-60),'thumb_b.png',1.12); sv(wa(port18(9.0,'scale',0,2.0),1.12,-120,-90),'thumb_c.png',1.12)
else: sv(old18(6.0,'bears',0,1.0),'cover_base.png',1.12)
