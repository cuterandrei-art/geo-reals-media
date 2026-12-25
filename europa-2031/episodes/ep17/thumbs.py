import sys,os; os.environ['NOSUBS']='1'
sys.argv=['x',sys.argv[1],'/dev/null']; MO=sys.argv[1]
src=open('ep_render.py').read().replace("if __name__ == '__main__':\n    main()","")
exec(compile(src,'ep_render.py','exec'))
def sv(fr,p,k=1.25): cv2.imwrite(p, cv2.cvtColor((fr.astype(np.float32)*k).clip(0,255).astype(np.uint8),cv2.COLOR_RGB2BGR))
wa=lambda f,z,x,y: cv2.warpAffine(f,np.float32([[z,0,x],[0,z,y]]),(f.shape[1],f.shape[0]),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
if MO=='h':
    sv(wa(run17(4.0,'many'),1.35,-430,-330),'thumb_a.png',1.15); sv(wa(box4(5.0,'open',2.0),1.55,-420,-560),'thumb_b.png',1.08); sv(wa(crane17(4.6,'truck',1.0),1.25,-330,-120),'thumb_c.png',1.1)
else: sv(run17(4.0,'many'),'cover_base.png',1.15)
