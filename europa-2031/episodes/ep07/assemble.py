import subprocess
H='/home/claude/ep07/'
src=open('/home/claude/geo-reals-media/europa-2031/episodes/ep06/ep_tail.py').read().split('\n')
def L(a,b): return '\n'.join(src[a-1:b])+'\n'
R=lambda f: open(H+f).read()
card=L(772,793).replace("EPISODE 6 · SEASON 2","EPISODE 7 · SEASON 2").replace("wrap('WHO PAYS?'","wrap('WHO HOLDS THE BUTTON?'")
out=(R('top7.py')+L(71,81)+'\n\n'+R('places7.py')+L(109,476)+'\n\n'+R('fx7.py')+L(748,769)+'\n\n'+card+'\n\n'+R('parts7.py')+'\n\n'+L(809,908))
def r(x,y):
    global out
    assert out.count(x)==1,(x,out.count(x)); out=out.replace(x,y)
r("d.text((28, 60), sub, font=font('mono', 22, 500), fill=red)","d.text((28, 62), sub, font=font('mono', 18, 500), fill=red)")   # the clock no longer runs into DEAD
r("        yy = y + 70 + 76 * i\n        tx = x + 22\n","        yy = y + 70 + 76 * i\n        tx = x + 22\n        a = a_all * fade_in(t, ta - 0.25, 0.25)      # rows appear when they are spoken\n        if a <= 0: continue\n")
r("    for i, (fl, lab, v0, v1, ta, tb, col, suf) in enumerate(rows):\n","    a_all = a\n    for i, (fl, lab, v0, v1, ta, tb, col, suf) in enumerate(rows):\n")
r('    y = 860 if V else 140\n','    y = 860 if V else 206\n')     # below the status pill
open(H+'ep_tail.py','w').write(out)
subprocess.run(['python3',H+'patch_tail.py',H+'ep_tail.py'],check=True)
s=open(H+'ep_tail.py').read(); print('_PUNCH uses', s.count('_PUNCH'), 'n:', 'n % len(_PUNCH)' in s)
