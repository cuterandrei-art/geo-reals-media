import sys,os; os.environ['NOSUBS']='1'
sys.argv=['x',sys.argv[1],'/dev/null']; MO=sys.argv[1]
src=open('ep_render.py').read().replace("if __name__ == '__main__':\n    main()","")
exec(compile(src,'ep_render.py','exec'))
nul=lambda *a,**k: None
_kr=keyroom
draw_hud=draw_subs=big_title=legend=status_pill=statement=notif_stack=tv_wall=lower_third=calllog=runs=pin=board=counter=waves=videocall=logfile=nul
def keyroom(fr,t,a,turn,shown=(0,0,0),timer=None,focus=False,locks=False): return _kr(fr,t,1.0,turn,shown,timer,focus) if a>0 else None
def sv(t,p): cv2.imwrite(p, cv2.cvtColor(render(t),cv2.COLOR_RGB2BGR))
if MO=='h': sv(S('n53')+1.0,'thumb_a.png'); sv(KNOCK[2]+0.75,'thumb_b.png'); keyroom=nul; sv(S('n53')+1.5,'thumb_c.png')
else: sv(S('n53')+1.0,'cover_base.png')
