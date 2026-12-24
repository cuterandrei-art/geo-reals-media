import sys,os; os.environ['NOSUBS']='1'
sys.argv=['x',sys.argv[1],'/dev/null']; MO=sys.argv[1]
src=open('ep_render.py').read().replace("if __name__ == '__main__':\n    main()","")
exec(compile(src,'ep_render.py','exec'))
def sv(fr,p,k=1.25): cv2.imwrite(p, cv2.cvtColor((fr.astype(np.float32)*k).clip(0,255).astype(np.uint8),cv2.COLOR_RGB2BGR))
if MO=='h':
    sv(undersea(3.0,x=0.64,y=0.60,torp=0.80,far=1.0,dark=1.1,size=0.60),'thumb_a.png',1.35); sv(city(3.0,0.16),'thumb_b.png',1.3); sv(whitesea(3.0,1.7,0.5),'thumb_c.png',1.1)
else: sv(undersea(3.0,x=0.60,y=0.52,torp=0.86,far=1.0,dark=1.1),'cover_base.png',1.35)
