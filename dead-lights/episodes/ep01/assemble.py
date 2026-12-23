"""ep_tail.py = my_top.py + generic functions taken by name from EUROPA 2031 ep06 + my_scenes.py + subtitle/main block."""
import ast
p='/home/claude/geo-reals-media/europa-2031/episodes/ep06/ep_tail.py'
src=open(p).read(); L=src.split('\n'); tree=ast.parse(src)
def seg(n):
    a=min([n.lineno]+[d.lineno for d in getattr(n,'decorator_list',[])]); return '\n'.join(L[a-1:n.end_lineno])
F={n.name:seg(n) for n in tree.body if isinstance(n,ast.FunctionDef)}
want=['fmt','W_','_load_rivers','scene_map','scene_angle','rotate','fade_in','km_px','dashed','notif_spr','notif_stack','army_panel','big_title','glitch','path_pt','fire','on_screen','x_mark','plane_icon','board','_pairs','draw_subs','main']
G={k:F[k] for k in want}
G['notif_stack']=G['notif_stack'].replace('y = 860 if V','y = 720 if V')
late=['_pairs','draw_subs','main']
early='\n\n\n'.join(G[k] for k in want if k not in late)
out=open('my_top.py').read().replace('#GENERIC#',early)+'\n\n'+open('my_scenes.py').read()+'\n\n_draw_subs_base = draw_subs\n\n\n'+G['_pairs']+'\n\n\nPAIRS = _pairs() if V else []\n\n\n'+G['draw_subs']+'\n\n\n'+G['main']+"\n\n\nif __name__ == '__main__':\n    main()\n"
open('ep_tail.py','w').write(out)
open('ep_render.py','w').write(open('ep_base.py').read()+'\n'+out)
