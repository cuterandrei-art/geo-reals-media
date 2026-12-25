import sys,os; os.environ['NOSUBS']='1'
sys.argv=['x',sys.argv[1],'/dev/null']; MO=sys.argv[1]
src=open('ep_render.py').read().replace("if __name__ == '__main__':\n    main()","")
exec(compile(src,'ep_render.py','exec'))
def sv(fr,p,k=1.25): cv2.imwrite(p, cv2.cvtColor((fr.astype(np.float32)*k).clip(0,255).astype(np.uint8),cv2.COLOR_RGB2BGR))
if MO=='h':
    sv(inwagon(5.0,[-1]*11,.6,0,1),'thumb_a.png',1.15); sv(padlock(9.0,'new',5.0),'thumb_b.png',1.15); sv(petrol(9.0,0),'thumb_c.png',1.1)
else: sv(inwagon(5.0,[-1]*11,.6,0,1),'cover_base.png',1.15)
