src=open('/home/claude/geo-reals-media/europa-2031/episodes/ep02/ep_tail.py').read().split('\n')
def L(a,b): return '\n'.join(src[a-1:b])+'\n'
R=lambda f: open(f'/home/claude/ep06/{f}').read()
card=L(931,953).replace("'EPISODE 2'","'EPISODE 6 · SEASON 2'").replace("wrap('SIX HOURS'","wrap('WHO PAYS?'")
hud=L(49,115).replace("sub = f'WAR DAY {day}' + (f' · {clock}' if clock else '')",
                      "sub = (f'WAR DAY {day}' if isinstance(day, int) else str(day)) + (f' · {clock}' if clock else '')")
out=(R('seg6_top.py')+'\n\n'+hud+'\n\n'+L(154,173)+'\n'+L(196,264)+'\n'+L(290,306)+'\n'+L(380,486)+'\n'+L(514,536)
     +R('seg6_helpers.py')+R('seg6_fx.py')+'\n\n'+L(771,792)+'\n\n'+card+R('seg6_parts.py')+'\n\n'+L(967,1062))
open('/home/claude/ep06/ep_tail.py','w').write(out)
import subprocess; subprocess.run(['python3', '/home/claude/patch_tail.py', '/home/claude/ep06/ep_tail.py'], check=True)
