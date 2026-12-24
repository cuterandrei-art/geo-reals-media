import subprocess
H = '/home/claude/ep11/'
s7 = open('/home/claude/geo-reals-media/europa-2031/episodes/ep07/ep_tail.py').read()
def cut(a, b):
    i = s7.index(a); return s7[i:s7.index(b, i)]
R = lambda f: open(H + f).read()
hud = cut('def draw_hud(fr, t):', '# ------------------------------------------------------------------ places')
mid = cut('def blackout(c, t, sid):', '# ------------------------------------------------------------------ frame')
mid = mid.replace("    y = 500 if V else (150 if side == 'r' else 250)\n", "    y = 500 if V else (206 if side == 'r' else 250)\n")   # below the status pill
mid = mid.replace("val = (f'{v / 1e6:.2f}M' if abs(v1) >= 1e6 else fmt(v)) + suf", "val = (f'{v / 1e6:.0f}M' if abs(v1) >= 1e7 else f'{v / 1e6:.2f}M' if abs(v1) >= 1e6 else f'{v:.1f}' if v1 != int(v1) else fmt(v)) + suf")
boa = cut('def board(fr, t, title', '# ------------------------------------------------------------------ TikTok parts')
boa = boa.replace('EPISODE 7 · SEASON 2', 'EPISODE 11 · SEASON 3').replace("wrap('WHO HOLDS THE BUTTON?'", "wrap('THE EUROPEAN BOMB'")
boa = boa.replace('    draw_hud(fr, t) if V else None\n    return fr', '    draw_hud(fr, t) if V else None\n    part_overlay(fr, t)      # a part may end on a chapter card\n    return fr')
end = cut('def part_overlay(fr, t):', '\n\x00') if False else s7[s7.index('def part_overlay(fr, t):'):]
out = R('top11.py') + '\n' + hud + '\n\n' + R('places11.py') + '\n\n' + mid + '\n\n' + R('fx11.py') + '\n\n' + boa + '\n\n' + R('parts11.py') + '\n\n' + end
open(H + 'ep_tail.py', 'w').write(out)
subprocess.run(['python3', H + 'patch_tail.py', H + 'ep_tail.py'], check=True)
b = open(H + 'ep_base.py').read()
b = b.replace("f\"OFFICIAL STATEMENT · {m['lang']}\"", "f\"{m.get('tag', 'OFFICIAL STATEMENT')} · {m['lang']}\"").replace("f'RADIO INTERCEPT · {lang}'", "f\"{globals().get('RADIO_TAG', 'RADIO INTERCEPT')} · {lang}\"")
open(H + 'ep_base.py', 'w').write(b)
open(H + 'ep_render.py', 'w').write(b + '\n' + open(H + 'ep_tail.py').read())
t = open(H + 'ep_tail.py').read(); print(len(t), 'punch in shot_cam:', 'n % len(_PUNCH)' in t)
