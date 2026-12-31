import numpy as np, json, sys
z=np.load('/home/claude/mt/ep01/sim.npz'); j=json.load(open('/home/claude/mt/data/board.json')); ids=j['ids']; ev=z['ev']; H=z['hist']; ini=np.array([j['pop'][k] for k in ids])
out=[]; al=set(range(42))
for e in ev:
    t,k,a,b,v,w=e; a=int(a); b=int(b); h=H[min(int(t)//10,len(H)-1)]; top=np.argsort(-h)[:3]; tp=' '.join(f'{ids[i]}{h[i]:.0f}' for i in top)
    if k==1: al.discard(a); out.append(f'{int(t)} FALL {ids[a]}({v/1000:.1f}) -> {ids[b]} | raman {len(al)} | {tp}')
    elif k==2: al.add(a); out.append(f'{int(t)}   APEL {ids[a]} (de la {ids[b]})')
    elif k==3: out.append(f'{int(t)}     flota {ids[a]} -> {ids[b]}')
    elif k==5: out.append(f'{int(t)}  LIDER {ids[a]} {v/1000:.0f}')
fl=[o for o in out if 'flota' not in o]
# apelurile de la aceeasi cadere pe un rand
r=[]; 
for o in fl:
    if 'APEL' in o and r and r[-1].startswith('  ap'): r[-1]+=' '+o.split()[2]
    elif 'APEL' in o: r.append('  ap '+o.split()[2])
    else: r.append(o)
print('\n'.join(r)); print('flote',sum('flota' in o for o in out))
