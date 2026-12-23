import sys,os; os.environ['NOSUBS']='1'
sys.argv=['x',sys.argv[1],'/dev/null']; MO=sys.argv[1]
src=open('ep_render.py').read().replace("if __name__ == '__main__':\n    main()","")
exec(compile(src,'ep_render.py','exec'))
nul=lambda *a,**k: None
draw_hud=draw_subs=big_title=army_panel=gauge=inset=legend=status_pill=statement=nul
def sv(t,p): cv2.imwrite(p, cv2.cvtColor(render(t),cv2.COLOR_RGB2BGR))
scene_fx_=scene_fx; scene_fx=nul
if MO=='h':
    sv(S('n60')+1,'thumb_a.png'); scene_fx=scene_fx_; sv(E('n34')-.2,'thumb_b.png'); scene_fx=nul; sv(T_WIN+1.5,'thumb_c.png')
else: sv(S('n60')+1,'cover_base.png')
