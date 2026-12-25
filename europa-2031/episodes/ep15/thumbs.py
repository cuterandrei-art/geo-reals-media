import sys,os; os.environ['NOSUBS']='1'
sys.argv=['x',sys.argv[1],'/dev/null']; MO=sys.argv[1]
src=open('ep_render.py').read().replace("if __name__ == '__main__':\n    main()","")
src=src.replace('((.92, .60, 985) if not V','((.92, .74, 985) if not V').replace('(W * .36, H * .72, 1.55) if not V','(W * .72, H * .74, 1.75) if not V')
exec(compile(src,'ep_render.py','exec'))
def sv(fr,p,k=1.25): cv2.imwrite(p, cv2.cvtColor((fr.astype(np.float32)*k).clip(0,255).astype(np.uint8),cv2.COLOR_RGB2BGR))
if MO=='h':
    f=square(20.0,10,1e6,1e7,near=True); sv(f,'thumb_a.png',1.15)
    sv(bunker(3.0),'thumb_b.png',1.35)
    sv(redphone(3.02,1.0,0),'thumb_c.png',1.25)
else: sv(square(20.0,10,1e6,1e7,near=True),'cover_base.png',1.15)
