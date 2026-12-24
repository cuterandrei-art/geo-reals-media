import sys,os; os.environ['NOSUBS']='1'
sys.argv=['x',sys.argv[1],'/dev/null']; MO=sys.argv[1]
src=open('ep_render.py').read().replace("if __name__ == '__main__':\n    main()","")
exec(compile(src,'ep_render.py','exec'))
nul=lambda *a,**k: None
draw_hud=draw_subs=big_title=legend=status_pill=statement=notif_stack=tv_wall=lower_third=calllog=paper=pin=board=counter=dist_tag=msgcard=nul
def sv(fr,p): cv2.imwrite(p, cv2.cvtColor(fr,cv2.COLOR_RGB2BGR))
def sea(d,lock,aur): fr=seascape(40.0,d,aur,0.25,lock=lock,foam=0.5); return (fr.astype(np.float32)*1.25).clip(0,255).astype(np.uint8)
if MO=='h':
    sv(sea(90,0,1.5),'thumb_a.png'); sv(sea(260,2,0.5),'thumb_c.png')
    fills_for=lambda t,sid: [({'GRL'},(255,200,70),0.72)]; sv((render(S('n30')).astype(np.float32)*1.2).clip(0,255).astype(np.uint8),'thumb_b.png')
else: sv(sea(90,0,1.5),'cover_base.png')
