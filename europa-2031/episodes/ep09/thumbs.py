import sys,os; os.environ['NOSUBS']='1'
sys.argv=['x',sys.argv[1],'/dev/null']; MO=sys.argv[1]
src=open('ep_render.py').read().replace("if __name__ == '__main__':\n    main()","")
exec(compile(src,'ep_render.py','exec'))
nul=lambda *a,**k: None
draw_hud=draw_subs=big_title=army_panel=legend=status_pill=statement=tally=turnbar=notif_stack=tv_wall=lower_third=voicemsg=pin=nul
def sv(t,p): cv2.imwrite(p, cv2.cvtColor(render(t),cv2.COLOR_RGB2BGR))
if MO=='h': sv(T_WIN+1.6,'thumb_a.png'); sv(S('n48')+0.8,'thumb_b.png'); sv(S('n25')+1.5,'thumb_c.png')
else: sv(T_WIN+1.6,'cover_base.png')
