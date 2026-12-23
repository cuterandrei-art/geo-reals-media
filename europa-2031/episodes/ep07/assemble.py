import subprocess
H='/home/claude/ep07/'
src=open('/home/claude/geo-reals-media/europa-2031/episodes/ep06/ep_tail.py').read().split('\n')
def L(a,b): return '\n'.join(src[a-1:b])+'\n'
R=lambda f: open(H+f).read()
card=L(772,793).replace("EPISODE 6 · SEASON 2","EPISODE 7 · SEASON 2").replace("wrap('WHO PAYS?'","wrap('WHO HOLDS THE BUTTON?'")
out=(R('top7.py')+L(71,81)+'\n\n'+R('places7.py')+L(109,476)+'\n\n'+R('fx7.py')+L(748,769)+'\n\n'+card+'\n\n'+R('parts7.py')+'\n\n'+L(809,908))
open(H+'ep_tail.py','w').write(out)
subprocess.run(['python3',H+'patch_tail.py',H+'ep_tail.py'],check=True)
s=open(H+'ep_tail.py').read(); print('_PUNCH uses', s.count('_PUNCH'), 'n:', 'n % len(_PUNCH)' in s)
