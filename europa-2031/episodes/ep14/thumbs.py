import sys,os; os.environ['NOSUBS']='1'
sys.argv=['x',sys.argv[1],'/dev/null']; MO=sys.argv[1]
src=open('ep_render.py').read().replace("if __name__ == '__main__':\n    main()","")
exec(compile(src,'ep_render.py','exec'))
def sv(fr,p,k=1.25): cv2.imwrite(p, cv2.cvtColor((fr.astype(np.float32)*k).clip(0,255).astype(np.uint8),cv2.COLOR_RGB2BGR))
if MO=='h':
    sv(river(4.0,1,1,0.9),'thumb_a.png',1.12)
    f=stairs(5.0,1.0,bright=1.5); money(f,5,1,2.4,y=430); sv(f,'thumb_b.png',0.98)
    sv(bridge(20.0,0,99),'thumb_c.png',1.45)
else: sv(doors(12.2,10.0),'cover_base.png',1.35)
