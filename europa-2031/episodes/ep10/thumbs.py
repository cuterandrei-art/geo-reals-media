import sys,os; os.environ['NOSUBS']='1'
sys.argv=['x',sys.argv[1],'/dev/null']; MO=sys.argv[1]
src=open('ep_render.py').read().replace("if __name__ == '__main__':\n    main()","")
exec(compile(src,'ep_render.py','exec'))
nul=lambda *a,**k: None
draw_hud=draw_subs=big_title=army_panel=legend=status_pill=statement=notif_stack=tv_wall=lower_third=versus=calllog=clocks=fourmin=pin=board=nul
def sv(t,p): cv2.imwrite(p, cv2.cvtColor(render(t),cv2.COLOR_RGB2BGR))
if MO=='h': sv(W_('c0b','thirty',.35)+1.1,'thumb_a.png'); sv(S('n24')+1.5,'thumb_b.png'); sv(S('n61')+0.8,'thumb_c.png')
else: sv(S('tv1b')+0.3,'cover_base.png')
