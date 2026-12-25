import subprocess, re, sys
H = '/home/claude/ep18/'; R_ = '/home/claude/geo-reals-media/europa-2031/'
s7 = open(R_ + 'episodes/ep07/ep_tail.py').read(); s11 = open(R_ + 'episodes/ep11/fx11.py').read()
def cut(a, b):
    i = s7.index(a); return s7[i:s7.index(b, i)]
def fn(n): return re.search(r'^def ' + n + r'\(.*?(?=\n\n)', s11, re.S | re.M).group(0) + '\n\n'
R = lambda f: open(H + f).read()
hud = cut('def draw_hud(fr, t):', '# ------------------------------------------------------------------ places')
x_ = "        blit(fr, text_spr('SIMULATION · NOT REAL', 'mono', 18, (240, 170, 70), 500), W - 30, 112, 1, 'rt')\n"; assert x_ in hud
hud = hud.replace(x_, x_.replace("'SIMULATION · NOT REAL'", "'REAL HISTORY · DRAWN' if s['day'] == 'REAL HISTORY' else 'SIMULATION · NOT REAL'"))
mid = cut('def blackout(c, t, sid):', '# ------------------------------------------------------------------ frame')
mid = mid.replace("    y = 500 if V else (150 if side == 'r' else 250)\n", "    y = 500 if V else (206 if side == 'r' else 250)\n")   # below the status pill
mid = mid.replace("val = (f'{v / 1e6:.2f}M' if abs(v1) >= 1e6 else fmt(v)) + suf", "val = (f'{v / 1e6:.0f}M' if abs(v1) >= 1e7 else f'{v / 1e6:.2f}M' if abs(v1) >= 1e6 else f'{v:.1f}' if v1 != int(v1) else fmt(v)) + suf")
mid = mid.replace('xs = [360, 590, 860, 1060]', 'xs = [350, 560, 800, 1050]'); assert '[350, 560' in mid
boa = cut('def board(fr, t, title', '# ------------------------------------------------------------------ TikTok parts')
boa = boa.replace('EPISODE 7 · SEASON 2', 'EPISODE 18 · SEASON 4').replace("wrap('WHO HOLDS THE BUTTON?'", "wrap('THE EUROPEAN ANSWER'")
boa = boa.replace('    draw_hud(fr, t) if V else None\n    return fr', '    draw_hud(fr, t) if V else None\n    part_overlay(fr, t)      # a part may end on a chapter card\n    return fr')
end = s7[s7.index('def part_overlay(fr, t):'):]
wid = ''.join(fn(n) for n in ('_fed_sprite', '_win', 'panel', 'keyglyph', 'keyroom')) + "KEYS3 = [('KEY 1', 'LENA', 'A SOLDIER'), ('KEY 2', 'THE JUDGE', 'NAPLES'), ('KEY 3', 'RŪTA', 'A CIVILIAN')]\n" + "if not os.path.exists(os.path.join(HERE, 'assets/flags/fed.png')): Image.fromarray(_fed_sprite()[:, :, :3]).save(os.path.join(HERE, 'assets/flags/fed.png'))\n"
art16 = open(R_ + 'episodes/ep16/art16.py').read(); x_ = "    elif kind == 'thief': _thief"; assert x_ in art16
art16 = art16.replace(x_, "    elif kind == 'nelu18': _nelutv(sc, t); cv2.rectangle(sc, (0, th - 76), (tw, th), (30, 75, 170), -1); blit_(sc, text_spr('NELU · MOLDOVA', 'osw', 42, (255, 255, 255), 700), tw // 2, th - 66)\n    elif kind == 'icecar': _icecar(sc, t); cv2.rectangle(sc, (0, th - 76), (tw, th), (150, 26, 28), -1); blit_(sc, text_spr('МОЛДАВИЯ · MOLDOVA', 'osw', 42, (255, 255, 255), 700), tw // 2, th - 66)\n" + x_)
out = '\n\n'.join([R('top18.py'), hud, R('places18.py'), mid, art16, open(R_ + 'episodes/ep16/art16n.py').read(), open(R_ + 'episodes/ep17/art17n.py').read(), R('art18n.py'), R('fx18.py'), wid, R('ovl18.py'), boa, R('parts18.py'), end])
open(H + 'ep_tail.py', 'w').write(out)
subprocess.run(['python3', H + 'patch_tail.py', H + 'ep_tail.py'], check=True)
b = open(R_ + 'engine/ep_base.py').read()
def sub(x, y):
    global b
    assert x in b, x; b = b.replace(x, y)
sub("f\"OFFICIAL STATEMENT · {m['lang']}\"", "f\"{m.get('tag', 'OFFICIAL STATEMENT')} · {m['lang']}\"") if "OFFICIAL STATEMENT · {m['lang']}" in b else None
b = b.replace("f'RADIO INTERCEPT · {lang}'", "f\"{globals().get('RADIO_TAG', 'RADIO INTERCEPT')} · {lang}\"")
# ---- polar fixes: north of 59° and west of 12.5° W the night-light layer shows moonlit ice, the built-up layer shows gaps and the country outline is coarse
sub("        bmL = bm.max(2).astype(np.float32) * (1 / 255.0); del bm\n", """        k_ = 2.0 ** (zf - 8); ax_ = (tx0 * 256 + np.arange(wm)) / k_; ay_ = (ty0 * 256 + np.arange(hm)) / k_; X_, Y_ = merc(-12.5, 66.0)
        arc = (ax_ < float(X_))[None, :] & (ay_ < float(Y_))[:, None]; has_arc = bool(arc.any())
        bmr = np.clip((bm[..., 2].astype(np.float32) - 105) / 150.0, 0, 1) if has_arc else None
        bmL = bm.max(2).astype(np.float32) * (1 / 255.0); del bm
""")
sub("        bmL = np.clip((bmL - 0.12) / 0.88, 0, 1)\n", "        bmL = np.clip((bmL - 0.12) / 0.88, 0, 1)\n        if has_arc: bmL = np.where(arc, bmr, bmL).astype(np.float32); del bmr\n")
sub("a = imp[..., 3] > 0; del imp\n", "a = imp[..., 3] > 0\n        if has_arc: a &= ~arc | ((imp[..., 0].astype(np.int16) - imp[..., 2].astype(np.int16)) > 60)\n        del imp\n")
sub("        landf = cv2.GaussianBlur(land, (0, 0), 0.8).astype(np.float32)[..., None] / 255\n        r = cv2.cvtColor(rel, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255.0\n", """        r = cv2.cvtColor(rel, cv2.COLOR_BGR2GRAY); ice = np.zeros((hm, wm), np.uint8); edge = None
        if has_arc:
            for p in _ice_polys(): cv2.fillPoly(ice, [np.round(np.c_[p[:, 0] * fz - ox, p[:, 1] * fz - oy]).astype(np.int32)], 255, cv2.LINE_AA)
            if zf >= 9:                                     # real coast: the sea is one flat grey value in the relief
                m_ = cv2.medianBlur((np.abs(r.astype(np.int16) - SEA_GREY) > 4).astype(np.uint8) * 255, 5); nc, lb, st_, _ = cv2.connectedComponentsWithStats((m_ > 127).astype(np.uint8), connectivity=8); m_ = np.where((st_[:, 4] > 260)[lb] & (lb > 0), 255, 0).astype(np.uint8); del lb; m_ = cv2.max(m_, ice); land = np.where(arc, m_, land).astype(np.uint8)
                edge = cv2.morphologyEx(land, cv2.MORPH_GRADIENT, np.ones((3, 3), np.uint8)).astype(np.float32)[..., None] / 255 * arc[..., None]
        landf = cv2.GaussianBlur(land, (0, 0), 0.8).astype(np.float32)[..., None] / 255
        r = r.astype(np.float32) / 255.0
""")
sub("        landc = np.array([25, 30, 42], np.float32) * shade\n", """        landc = np.array([25, 30, 42], np.float32) * shade
        if has_arc:
            i_ = cv2.GaussianBlur(ice, (0, 0), 1.2).astype(np.float32)[..., None] / 255; landc = np.where(arc[..., None], np.array([44, 56, 74], np.float32) * shade * (1 - i_) + np.array([112, 134, 160], np.float32) * (0.55 + 0.45 * shade) * i_, landc); del i_
""")
sub("        base = landc * landf + seac * (1 - landf)\n", "        base = landc * landf + seac * (1 - landf)\n        if edge is not None: base = base + edge * np.array([60, 78, 100], np.float32)\n        del ice, edge, arc\n")
b = b.replace("# ------------------------------------------------------------------ countries\n", "SEA_GREY = 88\n# ------------------------------------------------------------------ countries\n", 1)
# ---- Chinese text: Oswald, Montserrat and Plex Mono have no Chinese characters
sub("FONTS = {'osw': 'Oswald.ttf',", "FONTS = {'cjk': 'NotoSansSC.ttf', 'hand': 'Caveat.ttf', 'osw': 'Oswald.ttf',")
sub("    f = font(name, size, weight)\n    if track:", "    if any('\\u2e80' <= ch <= '\\u9fff' or '\\uff00' <= ch <= '\\uffef' for ch in txt): name = 'cjk'\n    f = font(name, size, weight)\n    if track:")
open(H + 'ep_base.py', 'w').write(b)
fake = len(sys.argv) > 1
o = b + '\n' + open(H + 'ep_tail.py').read()
open(H + 'ep_render.py', 'w').write(o)
if fake: open(H + 'ep_fake.py', 'w').write(o.replace("'timeline.json'", "'fake/timeline.json'").replace("'words.json'", "'fake/words.json'"))
t = open(H + 'ep_tail.py').read(); print(len(t), 'punch in shot_cam:', 'n % len(_PUNCH)' in t)
