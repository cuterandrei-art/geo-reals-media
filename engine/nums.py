"""Ce arata ecranul la inceputul si sfarsitul fiecarei replici: verificarea cifrelor rostite"""
import sys,re; sys.path.insert(0,'/home/claude/mt/engine')
import render,hud; from render import Show; Show.frame_state=hud.frame_state
s=Show(sys.argv[1])
for l in s.TL['lines']:
    o=[]
    for t in (l['start'],l['start']+l['dur']):
        s.frame_state(t); k=sorted([i for i in range(s.n) if s.al[i]],key=lambda i:-s.pw[i])[:5]; o.append(f"{int(s.al.sum())}: "+' '.join(f"{s.ids[i]} {s.pw[i]:.0f}" if s.pw[i]>=10 else f"{s.ids[i]} {s.pw[i]:.2f}" for i in k))
    print(l['id'],round(l['start'],1),int(s.tick),'|',o[0],'→',o[1],'|',l['text'])
