import sys,os; os.environ['NOSUBS']='1'
sys.argv=['x',sys.argv[1],'/dev/null']; MO=sys.argv[1]
src=open('ep_render.py').read().replace("if __name__ == '__main__':\n    main()","")
src = src.replace("'CAM 07 · 22 JUN 2036 · 06:42'", "' '").replace('(int(t * 1.6) % 2) and', 'False and')
exec(compile(src,'ep_render.py','exec'))
def sv(fr,p,k=1.25): cv2.imwrite(p, cv2.cvtColor((fr.astype(np.float32)*k).clip(0,255).astype(np.uint8),cv2.COLOR_RGB2BGR))
wa=lambda f,z,x,y: cv2.warpAffine(f,np.float32([[z,0,x],[0,z,y]]),(f.shape[1],f.shape[0]),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
if MO=='h':
    sv(wa(inwagon(5.0,[-1]*11,.6,0,1),1.3,-150,-160),'thumb_a.png',1.15); sv(wa(padlock(9.0,'new',5.0),1.0,330,0),'thumb_b.png',1.15); sv(petrol(9.0,0),'thumb_c.png',1.1)
else: sv(inwagon(5.0,[-1]*11,.6,0,1),'cover_base.png',1.15)
