# ---- shared widgets (from E10)
def pulse(fr, x, y, t, col, r=70, n=2):
    for k in range(n):
        q = ((t * 45 + k * r / n) % r)
        cv2.circle(fr, (int(x), int(y)), int(q) + 10, tuple(int(v * (1 - q / r)) for v in col), 2, cv2.LINE_AA)


def dot(fr, glow, x, y, r, col, g=1.0):
    cv2.circle(fr, (int(x), int(y)), int(r), col, -1, cv2.LINE_AA)
    if g > 0: cv2.circle(glow, (int(x), int(y)), int(r * 1.7), tuple(int(v * 0.6 * g) for v in col), -1, cv2.LINE_AA)


def _local(p, ang):
    ca, sa = math.cos(ang), math.sin(ang); kx = 111.32 * math.cos(math.radians(p[1]))
    return lambda a, b: (p[0] + (a * ca - b * sa) / kx, p[1] + (a * sa + b * ca) / 110.57)


def wagons(fr, glow, c, path, u, n=9, gap=0.012, sz=7):
    q = [scr(lo, la, c) for lo, la in path]
    cv2.polylines(fr, [np.round(np.array(q)).astype(np.int32)], False, (120, 90, 90), 3, cv2.LINE_AA)
    for k in range(n - 1, -1, -1):
        if u - gap * k < 0: continue
        x, y = scr(*path_pt(path, u - gap * k), c)
        if on_screen(x, y): dot(fr, glow, x, y, sz if k == 0 else sz - 2, (255, 110, 90) if k else (255, 225, 205))
    return scr(*path_pt(path, u), c)


def ring(fr, c, p, km, col, a=1.0):
    x, y = scr(*p, c); r = km * km_px(p[1], c)
    cv2.circle(fr, (int(x), int(y)), int(r), tuple(int(v * a) for v in col), 2, cv2.LINE_AA)


def launcher(fr, x, y, s, col, a=1.0):
    ov = fr.copy() if a < 1 else fr; I = lambda q: np.round(np.array(q) * s + (x, y)).astype(np.int32)
    cv2.fillPoly(ov, [I([(-1.3, -0.3), (0.75, -0.3), (0.75, 0.25), (-1.3, 0.25)])], col, cv2.LINE_AA)
    cv2.fillPoly(ov, [I([(0.82, -0.2), (1.2, -0.2), (1.35, 0.05), (1.35, 0.25), (0.82, 0.25)])], col, cv2.LINE_AA)
    for k in (-1.0, -0.6, 0.45, 1.05): cv2.circle(ov, tuple(I((k, 0.33))), max(1, int(s * 0.17)), col, -1, cv2.LINE_AA)
    if a < 1: cv2.addWeighted(ov, a, fr, 1 - a, 0, fr)


def _fed_sprite(w=480, h=300):
    im = np.zeros((h, w, 4), np.uint8); im[:] = (24, 52, 140, 255)
    cx, cy, R = w / 2, h / 2, h * 0.34
    for k in range(20):
        a = math.tau * k / 20 - math.pi / 2; x, y = cx + R * math.cos(a), cy + R * math.sin(a); q = []
        for j in range(10): r = (h * 0.045) * (1 if j % 2 == 0 else 0.42); b = -math.pi / 2 + j * math.pi / 5; q.append((x + r * math.cos(b), y + r * math.sin(b)))
        cv2.fillPoly(im, [np.round(q).astype(np.int32)], (255, 214, 70, 255), cv2.LINE_AA)
    return im


def fedflag(fr, x, y, w, t, a=1.0):
    """the flag of the Federation (fictional): twenty stars in one circle, waving"""
    if a <= 0: return
    s = cv2.resize(_FED, (int(w), int(w * 0.625)), interpolation=cv2.INTER_AREA); h = s.shape[0]; pad = int(w * 0.04)
    s = cv2.copyMakeBorder(s, pad, pad, 0, 0, cv2.BORDER_CONSTANT, value=(24, 52, 140, 0))
    X, Y = np.meshgrid(np.arange(s.shape[1], dtype=np.float32), np.arange(s.shape[0], dtype=np.float32))
    ph = X / w * 7 - t * 3.2; dy = pad * 0.8 * np.sin(ph) * (0.25 + 0.75 * X / w)
    s = cv2.remap(s, X, (Y + dy).astype(np.float32), cv2.INTER_LINEAR, borderValue=(24, 52, 140, 0)).astype(np.float32)
    s[..., :3] *= (1 + 0.16 * np.cos(ph))[..., None]
    rect(fr, x - 8, y, x, y + h + pad * 2 + w * 0.35, (200, 205, 214), a)
    blit(fr, s.clip(0, 255).astype(np.uint8), x, y, a)


def paper(fr, t, title, sub, items, marks, t0, t1, stamp=None, stamp_t=1e9):
    if t < t0 or t > t1 + 0.4: return
    a = fade_in(t, t0, 0.5) * (1 - fade_in(t, t1, 0.4))
    n = len(items); step = 108 if V else 100
    w, h = (960, 200 + step * n) if V else (860, 190 + step * n)
    x, y = ((W - w) // 2 if V else 80), (510 if V else 206)
    rect(fr, x + 14, y + 14, x + w + 14, y + h + 14, (0, 0, 0), 0.5 * a); rect(fr, x, y, x + w, y + h, (236, 232, 222), a)
    ink, grey = (30, 30, 34), (90, 90, 96)
    blit(fr, text_spr(title, 'osw', 48, ink, 700), x + 50, y + 34, a); blit(fr, text_spr(sub, 'mono', 20, grey, 500), x + 52, y + 104, a)
    for i, it in enumerate(items):
        k = fade_in(t, marks[i], 0.3)
        for j, ln in enumerate(wrap(it, 'mont', 32, w - 110)[:2]): blit(fr, text_spr(ln, 'mont', 32, ink, 800), x + 56, y + 162 + i * step + j * 40, a * k)
    if t >= stamp_t and stamp:
        s_ = Image.new('RGBA', (620, 190), (0, 0, 0, 0)); d = ImageDraw.Draw(s_)
        d.rectangle([12, 12, 608, 178], outline=(200, 25, 25, 255), width=10); d.text((310, 92), stamp, font=font('osw', 84, 700), fill=(200, 25, 25, 255), anchor='mm')
        blit(fr, np.array(s_.rotate(9, expand=True, resample=Image.BICUBIC)), x + w - 330, y + h + 24, a * fade_in(t, stamp_t, 0.2), 'cm')


def calllog(fr, t, t0, t1, rows):
    a = _win(t, t0, t1)
    if a <= 0: return
    w, rh = (1000, 104) if V else (720, 96); h = 84 + rh * max(1, sum(1 for r in rows if t >= r[0])); x, y = (40, 500) if V else (W - w - 40, 206)
    rect(fr, x, y, x + w, y + h, (10, 14, 24), 0.93 * a); rect(fr, x, y, x + w, y + 5, GREEN, a)
    blit(fr, text_spr('EUROPE · ONE PHONE NUMBER', 'osw', 34, (255, 255, 255), 600, track=1), x + 24, y + 18, a); blit(fr, text_spr('SIMULATED', 'mono', 16, (150, 158, 172), 500), x + w - 22, y + 30, a, 'rt')
    for i, (ta, tm, who, note, col) in enumerate(rows):
        k = fade_in(t, ta, 0.3) * a; yy = y + 80 + i * rh
        if k <= 0: continue
        rg = t < ta + 1.4 and int(t * 6) % 2 == 0
        rect(fr, x + 14, yy, x + w - 14, yy + rh - 10, col, (0.34 if rg else 0.14) * k); cv2.circle(fr, (int(x + 52), int(yy + (rh - 10) / 2)), 18, col, -1, cv2.LINE_AA)
        blit(fr, text_spr(who, 'osw', 36, (255, 255, 255), 600), x + 90, yy + 4, k); blit(fr, text_spr(note, 'mono', 20, (205, 210, 220), 500), x + 90, yy + 52, k); blit(fr, text_spr(tm, 'osw', 36, col, 600), x + w - 34, yy + 20, k, 'rt')

if not os.path.exists(os.path.join(HERE, 'assets/flags/fed.png')):
    Image.fromarray(_fed_sprite()[:, :, :3]).save(os.path.join(HERE, 'assets/flags/fed.png'))
_FED = _fed_sprite()
# ------------------------------------------------------------------ frame
FACTOR = {'open': 0.42, 'incoming': 0.7, 'andoya': 0.5, 'radar95': 0.5, 'wait95': 0.5, 'trains': 0.6, 'call': 0.6, 'who': 0.65, 'fig': 0.6, 'ship64': 0.55, 'door68': 0.55, 'now': 0.7, 'paris': 0.16,
          'bombtv': 0.75, 'warsaw': 0.6, 'share': 0.6, 'train1': 0.55, 'lux': 0.28, 'ruta': 0.4, 'poland25': 0.5, 'ukr': 0.5, 'wall': 0.6, 'geese': 0.45, 'swarm': 0.5, 'game25': 0.45, 'game35': 0.6,
          'alarm': 0.65, 'room': 0.26, 'memory': 0.7, 'askwall': 0.55, 'count': 0.6, 'dawn': 0.22, 'file': 0.26, 'norad': 0.5, 'ghost': 0.65, 'answer': 0.6, 'shield': 0.4, 'subs': 0.32, 'vil2': 0.3,
          'phone': 0.7, 'poll': 0.65}
FEDS = ('open', 'incoming', 'trains', 'call', 'who', 'now', 'bombtv', 'warsaw', 'train1', 'lux', 'ruta', 'wall', 'geese', 'swarm', 'game35', 'alarm', 'room', 'askwall', 'count', 'file', 'ghost', 'answer',
        'shield', 'subs', 'phone', 'poll', 'share')
S35 = ('open', 'incoming', 'game35', 'alarm', 'room', 'askwall', 'count', 'file', 'ghost', 'answer', 'shield', 'subs', 'phone', 'poll')      # Moldova is in


def fills_for(t, sid):
    F = FED2 if sid in S35 else FED
    if sid in ('andoya', 'radar95', 'wait95'):
        return [({'NOR'}, BLUE, 0.22), ({'RUS'}, REDC, 0.22 if sid != 'andoya' else 0.10)]
    if sid == 'fig':
        q = 1 - 0.75 * fade_in(t, W_('n12', 'Paris', 0.85), 0.5)
        return [({'FRA'}, BLUE, 0.40 * q * fade_in(t, W_('n12', 'France', 0.45), 0.3)), ({'DEU'}, AMBER, 0.34 * q * fade_in(t, W_('n12', 'Germany', 0.52), 0.3)), ({'ITA'}, (110, 200, 130), 0.34 * q * fade_in(t, W_('n12', 'Italy', 0.58), 0.3))]
    if sid == 'ship64': return [({'DEU', 'ITA', 'GRC', 'GBR', 'NLD', 'TUR'}, BLUE, 0.30 * fade_in(t, W_('n13', 'seven', 0.5), 0.5))]
    if sid == 'door68': return [(FED, BLUE, 0.30 * fade_in(t, S('n16'), 1.0))]
    if sid == 'warsaw': return [(FED, BLUE, 0.24), ({'POL'}, AMBER, 0.34 * (1 - fade_in(t, W_('n21', 'dies', 0.25), 0.6))), ({'GBR'}, (150, 110, 230), 0.30 * fade_in(t, S('n22'), 0.4))]
    if sid == 'share':
        k = fade_in(t, S('n24'), 0.8); return [({'DEU', 'BEL', 'NLD', 'ITA', 'TUR'}, (120, 175, 255), 0.30 * (1 - k)), (FED, BLUE, 0.36 * k)]
    if sid in ('poland25', 'ukr'): return [({'POL'}, BLUE, 0.22), ({'UKR'}, (230, 200, 70), 0.24 if sid == 'ukr' else 0.10), ({'RUS'}, REDC, 0.20), ({'BLR'}, REDC, 0.12)]
    if sid == 'game25': return [({'LTU'}, (110, 200, 130), 0.26), ({'POL'}, BLUE, 0.20), ({'RUS'}, REDC, 0.30), ({'BLR'}, REDC, 0.20)]
    if sid == 'norad': return [({'USA'}, BLUE, 0.16)]
    if sid == 'phone': return [(F, BLUE, 0.30), ({'GRL'}, AMBER, (0.30 + 0.16 * math.sin(t * 5)) * fade_in(t, W_('n67', 'Greenland', 0.95) - 0.1, 0.3))]
    if sid in ('memory', 'ruta', 'vil2'): return [({'LTU'}, BLUE, 0.18)]
    if sid in ('paris', 'dawn'): return []
    if sid in ('open', 'incoming', 'trains', 'train1', 'alarm', 'count', 'ghost', 'answer', 'swarm', 'wall', 'geese', 'askwall'): return [(F, BLUE, 0.28), ({'RUS'}, REDC, 0.22), ({'BLR'}, REDC, 0.16)]
    return [(F, BLUE, 0.36 if sid not in ('lux', 'room', 'file', 'shield', 'subs') else 0.12)]


def render(t):
    sc = next((s for s in SCENES if s['t0'] <= t < s['t1']), SCENES[-1])
    if sc.get('card'):
        return render_card(t, sc)
    sid = sc['id']
    c = shot_cam(sc, t)
    base, lights = scene_map(sc).render(c)
    fr = base.copy()
    draw_rivers(fr, c)
    for isos, col, a in fills_for(t, sid):
        if a <= 0: continue
        ps = scr_polys(isos, c)
        if not ps: continue
        ov = fr.copy(); cv2.fillPoly(ov, ps, col, cv2.LINE_AA)
        cv2.addWeighted(ov, a, fr, 1 - a, 0, fr)
    k_l = FACTOR.get(sid, 0.8)
    if sid == 'memory':                                              # the night when it was real: the lights go out, one after the other, then we are back
        q = fade_in(t, W_('n51', 'failed', 0.35), 0.3) * (1 - fade_in(t, W_('n51', 'But', 0.72), 0.6)); fl = 0.5 + 0.5 * math.sin(t * 41) * math.sin(t * 13)
        k_l *= 1 - 0.96 * q * (1 if q >= 1 else fl)
    L = lights.astype(np.float32) * (k_l / 120.0)
    f = fr.astype(np.float32) / 255 + L
    fr = (np.clip(f, 0, 1) * 255).astype(np.uint8)
    cv2.polylines(fr, scr_polys(ALL, c), True, BORDER, 1, cv2.LINE_AA)
    glow = np.zeros_like(fr)
    if sid in FEDS and not (sid == 'share' and t < S('n24')):         # the border of the Federation
        ps = scr_polys(FED2 if sid in S35 else FED, c)
        cv2.polylines(fr, ps, True, (130, 175, 255), 2, cv2.LINE_AA)
        cv2.polylines(glow, ps, True, (48, 88, 184), 3, cv2.LINE_AA)
    scene_fx(fr, glow, sid, t, c)
    fr = cv2.add(fr, cv2.GaussianBlur(glow, (0, 0), 9 if V else 8))
    fr = rotate(fr, scene_angle(sc, t))
    dim = {'lux': 0.35, 'room': 0.42, 'file': 0.35, 'open': 0.15, 'call': 0.35, 'dawn': 0.10, 'paris': 0.18}.get(sid, 0.0)
    if dim > 0: fr = (fr.astype(np.float32) * (1 - dim)).astype(np.uint8)
    if sid in ('andoya', 'radar95', 'wait95', 'fig', 'ship64', 'door68', 'norad'):     # real history: slightly desaturated
        g = fr.mean(2, keepdims=True); fr = (fr.astype(np.float32) * 0.62 + g * np.array([1.06, 1.0, 0.90], np.float32) * 0.38).clip(0, 255).astype(np.uint8)
    if sid in ('alarm', 'room', 'askwall', 'count') and S('n47') < t < T_ZERO:          # alarm: the edges breathe red
        k = 0.20 * (0.5 + 0.5 * math.sin(t * 4.2)); fr = (fr.astype(np.float32) * (1 - k * (1 - VIG * 0.9)) + np.array([200, 20, 16], np.float32) * k * (1 - VIG * 0.9) * 1.6).clip(0, 255).astype(np.uint8)
    fr = (fr.astype(np.float32) * VIG).astype(np.uint8)
    overlays(fr, t, sid, c)
    return fr


# ---- forty missiles that do not exist
_OR = [(37.0, 65.5), (41.5, 56.5), (37.5, 47.8)]
_TG = [WARSAW, BERLIN, (26.10, 44.43), (24.94, 60.17), VILNIUS, PARIS, (12.5, 41.9), (18.07, 59.33)]


def missiles40(fr, glow, t, c, u, a=1.0, ghost=0.0):
    if a <= 0: return
    rng = np.random.default_rng(40)
    for i in range(40):
        j = rng.normal(0, 1.1, 4); o = _OR[i % 3]; g = _TG[i % 8]
        p0, p1 = scr(o[0] + j[0], o[1] + j[1] * 0.6, c), scr(g[0] + j[2] * 0.4, g[1] + j[3] * 0.25, c)
        pth = bez(p0, p1, 0.16 if i % 2 else -0.12, 70); w = min(1, max(0, u * (0.88 + 0.14 * ((i * 0.618) % 1)))); m = max(2, int(69 * w))
        col = tuple(int(v * a) for v in ((255, 96, 76) if ghost <= 0 else (150, 160, 178)))
        if ghost > 0: dashed(fr, [tuple(q) for q in pth[:m:3]], col, 2, 6)
        else:
            q = np.round(pth[max(0, m - 26):m]).astype(np.int32)
            cv2.polylines(fr, [q], False, tuple(int(v * 0.65) for v in col), 2, cv2.LINE_AA)
        x, y = pth[m - 1]
        if on_screen(x, y): dot(fr, glow, x, y, 5 if V else 4, tuple(int(v * a) for v in (255, 214, 196)), (0.9 - 0.7 * ghost) * a)
    for g in _TG:
        x, y = scr(*g, c)
        if on_screen(x, y): cv2.circle(fr, (int(x), int(y)), 12, tuple(int(v * a) for v in (255, 120, 100)), 2, cv2.LINE_AA)


WALL = [(28.9, 69.0), (29.8, 66.5), (31.2, 62.8), (28.2, 60.7), (28.0, 59.3), (27.5, 57.6), (28.0, 56.2), (26.5, 55.6), (25.7, 54.3), (23.6, 53.9), (23.6, 52.2), (24.0, 50.7), (22.8, 49.2), (22.5, 48.2), (24.9, 47.8), (27.0, 48.1),
        (28.1, 46.4), (28.4, 45.4), (29.6, 44.9), (28.7, 43.8)]


def ears(fr, glow, t, c, u=1.0, n=130, a=1.0):
    q = np.array([scr(lo, la, c) for lo, la in WALL]); cv2.polylines(fr, [np.round(q).astype(np.int32)], False, tuple(int(v * 0.45 * a) for v in (110, 220, 140)), 1, cv2.LINE_AA)
    for i in range(int(n * u)):
        x, y = scr(*path_pt(WALL, i / n), c)
        if not on_screen(x, y): continue
        k = 0.5 + 0.5 * math.sin(t * 5 - i * 0.55); dot(fr, glow, x, y, 3 + 1.5 * k, (120, 235, 150), 0.55 * k * a)


def geese(fr, glow, c, t, seed=0, n=5):
    rng = np.random.default_rng(seed)
    for f in range(n):
        lo, la = 26.6 + 2.0 * rng.random(), 57.3 - 1.2 * rng.random(); d = (t * (0.055 + 0.02 * rng.random()) + rng.random() * 1.2) % 1.6 - 0.8
        cx_, cy_ = scr(lo - d * 0.7, la - d * 0.62, c); an = math.radians(118)
        for i in range(-5, 6):
            b = abs(i) * 21; s_ = 1 if i > 0 else -1; x = cx_ - b * math.cos(an) + s_ * b * 0.62 * math.sin(an); y = cy_ - b * math.sin(an) - s_ * b * 0.62 * math.cos(an)
            if not on_screen(x, y): continue
            w = 9 + 4 * math.sin(t * 9 + i + f); x, y = int(x), int(y)
            cv2.polylines(fr, [np.array([(x - 9, y - int(w * 0.6)), (x, y), (x + 9, y - int(w * 0.6))])], False, (245, 240, 225), 3, cv2.LINE_AA)


def shipicon(fr, x, y, s, col, d=1):
    I = lambda q: np.round(np.array([(a * d, b) for a, b in q]) * s + (x, y)).astype(np.int32)
    cv2.fillPoly(fr, [I([(-1.1, 0), (1.25, 0), (0.95, 0.42), (-0.95, 0.42)])], col, cv2.LINE_AA); cv2.fillPoly(fr, [I([(-0.45, -0.45), (0.3, -0.45), (0.42, 0), (-0.5, 0)])], col, cv2.LINE_AA)
    cv2.line(fr, tuple(I([(-0.05, -0.45)])[0]), tuple(I([(-0.05, -0.95)])[0]), col, max(1, int(s * 0.12)), cv2.LINE_AA)


def subicon(fr, x, y, s, col, d=1):
    cv2.ellipse(fr, (int(x), int(y)), (int(s * 1.35), int(s * 0.32)), 0, 0, 360, col, -1, cv2.LINE_AA)
    rect(fr, x - s * 0.25, y - s * 0.62, x + s * 0.25, y, col, 1)


SHIPS = [(29.05 + 0.22 * (i % 10) + 0.05 * math.sin(i * 2.1), 44.50 - 0.20 * (i // 10) + 0.03 * math.cos(i * 1.7)) for i in range(60)]
SUBS = [(29.35, 44.12), (29.85, 43.86), (30.30, 44.15), (30.62, 43.80)]
B61 = [((5.47, 51.17), 'be'), ((7.06, 50.17), 'de'), ((5.69, 51.66), 'nl'), ((12.6, 46.03), 'it'), ((10.27, 45.43), 'it'), ((35.43, 37.0), 'tr')]


def fleet(fr, glow, t, c, stop=False):
    for i, (lo, la) in enumerate(SHIPS):
        d = 0.012 * (t - S('n61')) if not stop else 0.012 * (W_('n62', 'stop', 0.6) - S('n61'))
        x, y = scr(lo - 0.10 + min(d, 0.012 * (W_('n62', 'stop', 0.6) - S('n61'))), la, c)
        if on_screen(x, y): shipicon(fr, x, y, 12 if V else 11, (165, 200, 255) if i != 47 else (255, 214, 90)); cv2.circle(glow, (int(x), int(y)), 9, (30, 60, 130), -1)


def scene_fx(fr, glow, sid, t, c):
    BL, RD = (60, 130, 245), RED_
    def pt(p, txt, side='r', col=BL, sz=P - 2, a=1.0):
        x, y = scr(*p, c)
        if a > 0 and on_screen(x, y): pin(fr, x, y, txt, sz, side, color=col, alpha=a)
        return x, y
    def forest(p, txt, side, a=1.0, r=110):
        x, y = pt(p, txt, side, RD, P - 2, a)
        if a > 0 and on_screen(x, y): dot(fr, glow, x, y, 8, (255, 120, 100)); pulse(fr, x, y, t, RD, r, 3)
    caps = lambda: [scr(*p, c) for p in CAP.values()]
    if sid in ('open', 'lux', 'room', 'file'):
        col = RD if sid in ('open', 'room') else BL
        x, y = pt(LUXB, 'LUXEMBOURG · KEY ROOM', 'l' if not V else 'b', col, P); pulse(fr, x, y, t, col, 130, 3)
    if sid == 'incoming': missiles40(fr, glow, t, c, 0.30 + 0.42 * (t - S('c0a')) / (S('title') - S('c0a')))
    if sid == 'andoya':
        x, y = pt(ANDOYA, 'ANDØYA · NORWAY', 'l' if not V else 'b', BL, P); u = ease((t - W_('n2', 'rocket', 0.4)) / 3.2)
        rng = np.random.default_rng(3)
        for k in range(3):                                          # northern lights
            q = [(W * (0.05 + 0.95 * s), H * (0.20 + 0.05 * k) + 34 * math.sin(s * 7 + t * 0.7 + k) + 14 * math.sin(s * 17 - t)) for s in np.linspace(0, 1, 60)]
            cv2.polylines(glow, [np.round(np.array(q)).astype(np.int32)], False, [(20, 110, 70), (24, 90, 90), (60, 40, 110)][k], 34, cv2.LINE_AA)
        if u > 0:
            p1 = scr(15.0, 73.4, c); pth = bez((x, y), p1, 0.05, 60); m = max(2, int(59 * u)); cv2.polylines(fr, [np.round(pth[:m]).astype(np.int32)], False, (255, 220, 150), 3, cv2.LINE_AA); dot(fr, glow, *pth[m - 1], 8, (255, 245, 220))
            pin(fr, *pth[m - 1], 'SCIENCE ROCKET', P - 4, 'r' if not V else 't', color=AMBER, alpha=fade_in(t, W_('n2', 'rocket', 0.4) + 0.8, 0.3))
    if sid == 'radar95':
        a, b = scr(*ANDOYA, c), scr(36.0, 57.0, c); pt(MOSCOW, 'MOSCOW', 'b', RD, P - 2); x, y = pt(MURM, 'RUSSIAN RADAR', 'r' if not V else 'b', RD, P - 2); pulse(fr, x, y, t, RD, 260, 4)
        k = W_('n3', 'ten', 0.85); u = 0.35 + 0.5 * ease((t - S('n3')) / 9); pth = bez(a, b, -0.25, 90); m = max(2, int(89 * u))
        dashed(fr, [tuple(w) for w in pth[::3]], (150, 70, 60), 2, 8); cv2.polylines(fr, [np.round(pth[:m]).astype(np.int32)], False, (255, 120, 100), 3, cv2.LINE_AA); dot(fr, glow, *pth[m - 1], 8, (255, 220, 200))
    if sid == 'wait95':
        a, b = scr(*ANDOYA, c), scr(17.0, 75.3 if not V else 76.0, c); pth = bez(a, b, 0.12, 90); u = 0.25 + 0.75 * ease((t - S('n5')) / max(1, W_('n5', 'falls', 0.85) - S('n5') + 0.5)); m = max(2, int(89 * u))
        dashed(fr, [tuple(w) for w in pth[:m:3]], (255, 220, 150), 3, 8); dot(fr, glow, *pth[m - 1], 8, (255, 240, 210)); pt(ANDOYA, 'ANDØYA', 'b', BL, P - 4)
        k = W_('n5', 'sea', 0.95)
        if t > k: pulse(fr, b[0], b[1], t, (150, 200, 255), 120, 3); pin(fr, b[0], b[1], 'IT FALLS INTO THE SEA', P - 4, 'r' if not V else 'b', color=BL, alpha=fade_in(t, k, 0.3))
    if sid in ('trains', 'train1'):
        gone = sid == 'train1'
        forest(F1, 'FOREST 1', 'r' if not V else 't'); forest(F2, 'FOREST 2', 'b')
        if not gone: forest(F3, 'FOREST 3', 'l' if not V else 'b')
        else:
            u = ease((t - W_('n25', 'leaves', 0.45)) / 2.6); wagons(fr, glow, c, [F3, (21.6, 55.2), (24.5, 55.7), (28.5, 55.2), (32.0, 54.8), (36.0, 55.2)], 0.03 + 0.8 * u, 7, 0.012, 7); pt(F3, 'EMPTY', 'l' if not V else 'b', GREEN, P - 4, fade_in(t, W_('n25', 'home', 0.7), 0.3))
        if not gone:
            for i, (p, g) in enumerate(((F1, VILNIUS), (F2, VILNIUS), (F3, WARSAW))):
                k = W_('n7', 'four', 0.85); u = ease((t - k + 0.3) / 1.2)
                if u > 0: pth = bez(scr(*p, c), scr(*g, c), 0.2, 60); dashed(fr, [tuple(w) for w in pth[:max(2, int(60 * u)):2]], (255, 120, 100), 3, 9)
    if sid in ('call', 'who', 'now', 'bombtv', 'game35', 'poll'):
        for i, p in enumerate(caps()):
            dot(fr, glow, *p, 5, (190, 215, 255), 0.7)
            if sid == 'call':
                pth = bez(p, scr(*BRUX, c), 0.14, 40); q = pth[int(39 * ((t * 0.5 + i * 0.13) % 1))]; cv2.polylines(fr, [np.round(pth).astype(np.int32)], False, (60, 96, 170), 1, cv2.LINE_AA); dot(fr, glow, *q, 3, (170, 205, 255), 0.6)
    if sid == 'fig':
        for w_, f_, p, nm, sd in (('France', .45, PARIS, 'PARIS', 'l' if not V else 'b'), ('Germany', .52, (7.1, 50.73), 'BONN', 'r' if not V else 't'), ('Italy', .58, (12.5, 41.9), 'ROME', 'b')): pt(p, nm, sd, AMBER, P - 2, fade_in(t, W_('n12', w_, f_), 0.3))
        k = fade_in(t, W_('n12', 'secretly', 0.62), 0.5); q = fade_in(t, W_('n12', 'Paris', 0.85), 0.3)
        tri = [scr(*p, c) for p in (PARIS, (7.1, 50.73), (12.5, 41.9))]
        if k > 0:
            for i in range(3): dashed(fr, [tuple(w) for w in bez(tri[i], tri[(i + 1) % 3], 0.12, 40)], tuple(int(v * k * (1 - 0.7 * q)) for v in AMBER), 3, 9)
        if q > 0: x_mark(fr, tri[0][0], tri[0][1], 34, RED_, 9)
    if sid == 'ship64':
        rt_ = [(-13.5, 38.0), (-9.8, 36.0), (-5.6, 35.95), (3.0, 38.2), (9.5, 38.0), (14.0, 39.6)]; u = 0.10 + 0.85 * ease((t - S('n13')) / (S('n15') - S('n13'))); q = [scr(*path_pt(rt_, u * s / 50), c) for s in range(51)]
        dashed(fr, [tuple(w) for w in q], (150, 190, 255), 2, 9); x, y = q[-1]; shipicon(fr, x, y, 30 if V else 26, (235, 240, 250)); pulse(fr, x, y, t, BL, 120); pin(fr, x, y + 20, 'USS CLAUDE V. RICKETTS' if not V else 'ONE SHIP, 7 NATIONS', P - 4, 'b', color=BL)
    if sid == 'door68': x, y = pt((-20.0, 46.0) if not V else (-4.0, 46.5), 'WASHINGTON SAYS', 'b', (225, 230, 240), P - 4, 0)
    if sid == 'paris':
        x, y = pt((2.317, 48.870), 'ÉLYSÉE', 'l' if not V else 't', BL, P - 2); pulse(fr, x, y, t, BL, 90); k = fade_in(t, S('n19'), 0.8); rng = np.random.default_rng(8)
        for i in range(int(900 * k)):
            a = rng.random() * math.tau; r = 26 + 120 * rng.random() ** 0.7; cv2.circle(fr, (int(x + r * math.cos(a) + 3 * math.sin(t * 5 + i)), int(y + r * 0.8 * math.sin(a) + 3 * math.cos(t * 6 + i))), 2, (255, 196, 130) if i % 3 else (255, 255, 255), -1, cv2.LINE_AA)
    if sid == 'warsaw':
        k = W_('n21', 'dies', 0.25); x, y = pt(WARSAW, 'POLISH CLOCK' if t < k else 'CLOCK: STOPPED FOR GOOD' if not V else 'STOPPED', 'l' if not V else 'b', AMBER if t < k else GREEN, P - 2)
        u = ease((t - W_('n21', 'engineers', 0.55)) / 2.2)
        if u > 0: pth = bez((x, y), scr(*LUXB, c), 0.16, 60); m = max(2, int(59 * u)); dashed(fr, [tuple(w) for w in pth[:m:2]], (150, 225, 170), 3, 9); dot(fr, glow, *pth[m - 1], 7, (190, 255, 205)); pt(LUXB, 'COMMON LAB', 'b', BL, P - 4, fade_in(t, W_('n21', 'common', 0.9), 0.3))
        k = fade_in(t, S('n22') + 0.2, 0.4)
        if k > 0: a, b = pt(LONDON, 'LONDON', 't', (150, 110, 230), P - 2, k); dashed(fr, [tuple(w) for w in bez((a, b), scr(*LUXB, c), -0.2, 40)], tuple(int(v * k) for v in (170, 135, 245)), 3, 9)
    if sid == 'share':
        k = 1 - fade_in(t, S('n24'), 0.6)
        for i, (p, fl) in enumerate(B61):
            q = fade_in(t, W_('n23', 'hundred', 0.4) + 0.15 * i, 0.25) * k
            if q > 0: x, y = scr(*p, c); dot(fr, glow, x, y, 9, tuple(int(v * q) for v in (255, 214, 120)), q); pulse(fr, x, y, t, tuple(int(v * q) for v in AMBER), 60)
        if t >= S('n24'):
            for i, (lo, la, f_) in enumerate(((10.5, 53.2, 0.0), (19.5, 53.0, 0.33), (15.5, 58.3, 0.66))):
                for j in range(3):
                    a = t * 0.55 + f_ * math.tau + j * 0.32; x, y = scr(lo + 3.4 * math.cos(a), la + 1.6 * math.sin(a), c); plane_icon(fr, glow, x, y, math.atan2(-math.cos(a) * 1.0, -math.sin(a) * 1.3), (190, 220, 255), 20 if V else 18)
    if sid == 'ruta':
        x, y = pt(VILNIUS, 'RŪTA · VILNIUS', 'l' if not V else 'b', GREEN, P); pulse(fr, x, y, t, GREEN, 120)
    if sid == 'poland25':
        rng = np.random.default_rng(21); T0 = W_('n33', 'twenty', 0.40)
        for i in range(20):
            a = (24.6 + 2.4 * rng.random(), 50.8 + 2.8 * rng.random()); b = (a[0] - 3.2 - 2.4 * rng.random(), a[1] + 0.9 * (rng.random() - 0.4)); u = min(1, max(0, (t - T0 + 0.6 - 0.06 * i) / 9.0)); x, y = scr(a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u, c)
            dead_ = i in (3, 8, 12, 17) and t > W_('n33', 'shot', 0.68) + 0.4 * (3, 8, 12, 17).index(i) if i in (3, 8, 12, 17) else False
            if u <= 0: continue
            if dead_: x_mark(fr, x, y, 9, (255, 214, 120), 3)
            else: dot(fr, glow, x, y, 5, (255, 130, 105), 0.8)
        k = W_('n33', 'jets', 0.62)
        for i in range(3):
            if t > k: u = ((t - k) * 0.13 + i * 0.12); x, y = scr(18.4 + 5.2 * u, 52.6 - 1.0 * i + 0.4 * u, c); plane_icon(fr, glow, x, y, -0.08, (190, 220, 255), 22)
    if sid == 'ukr':
        rng = np.random.default_rng(95); n = int(900 * ease((t - S('n34') - 0.4) / 5.0)); U = _ukr_pts(900)
        for i in range(n):
            x, y = scr(*U[i], c)
            if on_screen(x, y): k = 0.5 + 0.5 * math.sin(t * 6 - i * 0.7); cv2.circle(fr, (int(x), int(y)), 3, tuple(int(v * (0.5 + 0.5 * k)) for v in (120, 235, 150)), -1, cv2.LINE_AA)
        if t >= S('n35'):
            for i in range(84):
                j = (i * 0.618) % 1; a = (38.0 + 1.5 * j, 46.6 + 6.0 * ((i * 0.377) % 1)); u = min(1, max(0, (t - W_('n35', 'eighty', 0.25) + 0.3) / 5.0)) * (0.6 + 0.4 * j); x, y = scr(a[0] - 8.5 * u, a[1] + 0.8 * u, c); kill = t > W_('n35', 'shot', 0.72) + 0.012 * i and i < 80
                if kill: x_mark(fr, x, y, 6, (255, 214, 120), 2)
                else: dot(fr, glow, x, y, 4, (255, 130, 105), 0.7)
    if sid in ('wall', 'geese', 'swarm', 'askwall'):
        ears(fr, glow, t, c, ease((t - S('n36') - 0.6) / 4.5) if sid == 'wall' else 1.0, 260 if sid in ('geese', 'swarm') else 130)
    if sid == 'geese':
        x, y = pt(REZ, 'JĀNIS · 21', 'l' if not V else 'b', GREEN, P); pulse(fr, x, y, t, GREEN, 100); k = W_('n37', 'eleven', 0.65)
        if t > k - 1.5: geese(fr, glow, c, t, 5, 6)
    if sid == 'swarm':
        rng = np.random.default_rng(300); T0 = W_('n39', 'three', 0.15); K0 = W_('n39', 'stops', 0.6)
        for i in range(300):
            r = rng.random(4); a = (28.6 + 1.8 * r[0], 52.7 + 2.6 * r[1]); u = max(0, (t - T0 - 0.5 * r[2])) / (K0 - T0 + 1.6) * (0.75 + 0.15 * r[3]); hit = K0 - 1.0 + 2.6 * r[3]; u = min(u, 1.15 if i >= 296 else 1); x, y = scr(a[0] - 3.4 * u, a[1] + 0.35 * u, c)
            if not on_screen(x, y): continue
            if i < 296 and t > hit:
                q = t - hit
                if q < 0.35: cv2.circle(glow, (int(x), int(y)), int(14 * (1 - q / 0.35)), (255, 190, 90), -1, cv2.LINE_AA)
            else: cv2.circle(fr, (int(x), int(y)), 4, (255, 130, 105), -1, cv2.LINE_AA)
    if sid == 'game25':
        x, y = pt(MARI, 'MARIJAMPOLĖ', 'l' if not V else 'b', AMBER, P); pulse(fr, x, y, t, AMBER, 100); u = ease((t - S('n41')) / 2.6)
        if u > 0:
            for a in ((21.9, 54.75), (25.5, 53.95)): pth = bez(scr(*a, c), (x, y), 0.15, 50); draw_arrow(fr, glow, pth, u, (235, 64, 52), 12)
    if sid in ('alarm', 'askwall', 'count', 'ghost'):
        u = 1 - sec_left(t) / 240 * 0.93; a = 1.0; g_ = 0.0
        if sid == 'alarm': a = fade_in(t, W_('n47', 'Forty', 0.2) - 0.4, 0.4)
        if sid == 'count': a = 1 - fade_in(t, T_ZERO + 0.15, 0.5)
        if sid == 'ghost': u, a, g_ = 0.9, 0.9 * (1 - 0.8 * fade_in(t, W_('n58', 'ghost', 0.95) - 0.3, 0.8)), 1.0
        missiles40(fr, glow, t, c, u, a, g_)
    if sid == 'askwall':
        a, b = pt(LUXB, 'RŪTA', 'b', GREEN, P - 2), pt(REZ, 'JĀNIS', 'r' if not V else 't', GREEN, P - 2); pth = bez(a, b, 0.18, 80); dashed(fr, [tuple(w) for w in pth[::2]], (150, 235, 175), 3, 9); q = pth[int(79 * ((t * 0.7) % 1))]; dot(fr, glow, *q, 7, (210, 255, 220))
    if sid == 'memory': x, y = pt(VILNIUS, 'VILNIUS · 2031' if t < W_('n51', 'But', 0.72) else 'VILNIUS · TONIGHT', 'l' if not V else 'b', GREEN, P - 2)
    if sid == 'dawn': x, y = pt(WARSAW, 'WARSAW · STILL HERE', 'l' if not V else 'b', GREEN, P); cv2.circle(glow, (int(x), int(y)), 40, (255, 190, 90), -1, cv2.LINE_AA)
    if sid == 'norad':
        x, y = pt((-104.85, 38.74), 'COLORADO · NORAD', 'l' if not V else 'b', BL, P - 2); pulse(fr, x, y, t, BL, 100); k = fade_in(t, W_('n57', 'massive', 0.45), 0.4) * (1 - fade_in(t, W_('n57', 'six', 0.8), 0.6)); rng = np.random.default_rng(79)
        if k > 0:
            for i in range(60):
                p1 = scr(-122 + 50 * rng.random(), 31 + 16 * rng.random(), c); an = rng.random() * math.pi; p0 = (p1[0] + 900 * math.cos(an), p1[1] - 700 * math.sin(an) - 200); pth = bez(p0, p1, 0.1, 40); m = max(2, int(39 * min(0.92, 0.25 + (t - W_('n57', 'massive', 0.45)) * 0.10))); cv2.polylines(fr, [np.round(pth[max(0, m - 9):m]).astype(np.int32)], False, tuple(int(v * k) for v in (255, 110, 90)), 2, cv2.LINE_AA)
    if sid == 'answer':
        x, y = pt(MOSCOW, 'MOSCOW', 'r' if not V else 'b', RD, P - 2, fade_in(t, S('n60'), 0.4)); a, b = pt(LUXB, 'KEY ROOM', 'b', BL, P - 2)
        if t > S('n60'): pulse(fr, x, y, t, RD, 130, 3); u = ease((t - S('n60')) / 2.5); pth = bez((x, y), (a, b), -0.16, 80); dashed(fr, [tuple(w) for w in pth[:max(2, int(80 * u)):2]], (255, 120, 100), 3, 9)
    if sid in ('shield', 'subs'):
        x, y = pt((28.66, 44.17), 'MIHAI · CONSTANȚA', 'l' if not V else 't', GREEN, P - 2); fleet(fr, glow, t, c, sid == 'subs')
        if sid == 'shield' and W_('n61', 'Moldova', 0.6) < t < S('n62'): mx_, my_ = scr(*SHIPS[47], c); pin(fr, mx_, my_ + 12, 'MOLDOVA', P - 6, 'b', color=(245, 200, 80), alpha=fade_in(t, W_('n61', 'Moldova', 0.6), 0.3))
        if t > W_('n62', 'listening', 0.95):
            for i in range(0, 60, 7): q = (t * 90 + i * 9) % 150; x, y = scr(*SHIPS[i], c); cv2.circle(fr, (int(x), int(y)), int(q), tuple(int(v * (1 - q / 150)) for v in (90, 170, 220)), 1, cv2.LINE_AA)
    if sid == 'subs':
        for i, p in enumerate(SUBS):
            k = fade_in(t, W_('n63', 'Four', 0.4) + 0.35 * i, 0.4); x, y = scr(*p, c); x += 6 * math.sin(t * 0.8 + i)
            if k > 0: subicon(fr, x, y, 30 if V else 28, tuple(int(v * k) for v in (255, 86, 70))); cv2.circle(glow, (int(x), int(y)), 34, tuple(int(v * 0.5 * k) for v in (255, 70, 50)), -1, cv2.LINE_AA)
        x, y = scr(*SUBS[1], c)
        for kt in KNOCK:
            q = t - kt
            if 0 <= q < 2.0:
                for o in (0, 0.12): r = 620 * max(0, q - o) / 2.0; cv2.circle(fr, (int(x), int(y)), int(r), tuple(int(v * (1 - q / 2.0)) for v in (255, 140, 115)), 5, cv2.LINE_AA)
    if sid == 'vil2':
        x, y = pt(VILNIUS, 'RŪTA · KEY 3', 'l' if not V else 'b', GREEN, P); cv2.circle(glow, (int(x), int(y)), 60, (255, 200, 110), -1, cv2.LINE_AA)
    if sid == 'phone':
        b = scr(*BRUX, c); k = fade_in(t, W_('n67', 'Greenland', 0.95) - 0.1, 0.3); x, y = scr(*NUUK, c); pulse(fr, b[0], b[1], t, AMBER, 110, 3); pt(BRUX, 'BRUSSELS', 'b', BL, P - 2)
        t0 = W_('n67', 'phone', 0.45); u = ease((t - t0) / 3.0); pth = bez((x, y), b, -0.14, 90); m = int(89 * u)
        if m > 1: dashed(fr, [tuple(w) for w in pth[:m:2]], (255, 214, 120), 3, 10)
        if k > 0: pin(fr, x, y, 'NUUK · GREENLAND', P, 'r', color=AMBER, alpha=k); pulse(fr, x, y, t, AMBER, 150, 3)


_XG = {f['properties']['ADM0_A3']: shape(f['geometry']) for f in json.load(open(os.path.join(A, 'ne_10m_admin_0_countries.geojson')))['features'] if f['properties']['ADM0_A3'] in ('UKR', 'GRL', 'USA', 'CAN', 'MEX')}
for _k in ('GRL', 'USA', 'CAN', 'MEX'):                              # the base map only loads Europe
    COUNTRIES[_k] = transform(lambda x, y, z=None: merc(x, y), _XG[_k].intersection(box(-179, 10, -10, 83.5)))
ALL = list(COUNTRIES.keys())


def _ukr_pts(n, _c={}):
    if n not in _c:
        rng = np.random.default_rng(9); g = max(getattr(_XG['UKR'], 'geoms', [_XG['UKR']]), key=lambda q: q.area); x0, y0, x1, y1 = g.bounds; out = []
        from shapely.geometry import Point
        while len(out) < n:
            p = (x0 + (x1 - x0) * rng.random(), y0 + (y1 - y0) * rng.random())
            if p[1] > 46.2 and g.contains(Point(p)): out.append(p)
        _c[n] = out
    return _c[n]
# ------------------------------------------------------------------ overlays
def _win(t, t0, t1, d=0.35):
    """fade window; in a TikTok part it waits for the hook card and leaves room for the 'next part' card"""
    if PART:
        p0, p1 = PARTS[PART][0], PARTS[PART][1]
        if t0 < p0 + 2.4: t0 = p0 + 2.4
        if PART < 6: t1 = min(t1, p1 - 2.3)
    return fade_in(t, t0, d) * (1 - fade_in(t, t1 - d, d)) if t1 > t0 else 0


def panel(fr, w, h, a, col, title=None, note=None, y=None):
    x, y = ((W - w) // 2 if V else W - w - 40), (y or (500 if V else 206))
    rect(fr, x, y, x + w, y + h, (6, 9, 15), 0.90 * a); rect(fr, x, y, x + w, y + 5, col, a)
    if title: blit(fr, text_spr(title, 'osw', 36, (255, 255, 255), 600, track=1), x + 24, y + 16, a)
    if note: blit(fr, text_spr(note, 'mono', 18, (150, 158, 172), 500), x + w - 22, y + 30, a, 'rt')
    return x, y


def keyglyph(fr, x, y, s, ang, col, a=1.0):
    ov = fr.copy(); ca, sa = math.cos(ang), math.sin(ang); R = lambda q: np.round([(x + s * (u * ca - v * sa), y + s * (u * sa + v * ca)) for u, v in q]).astype(np.int32)
    b = R([(0, -0.78)])[0]; cv2.circle(ov, tuple(int(v) for v in b), int(s * 0.34), col, max(3, int(s * 0.15)), cv2.LINE_AA)
    cv2.fillPoly(ov, [R([(-0.10, -0.44), (0.10, -0.44), (0.10, 0.80), (-0.10, 0.80)])], col, cv2.LINE_AA)
    for v in (0.38, 0.62): cv2.fillPoly(ov, [R([(0.08, v), (0.36, v), (0.36, v + 0.14), (0.08, v + 0.14)])], col, cv2.LINE_AA)
    cv2.addWeighted(ov, a, fr, 1 - a, 0, fr)


KEYS3 = [('KEY 1', 'LENA', 'A SOLDIER'), ('KEY 2', 'THE JUDGE', 'NAPLES'), ('KEY 3', 'RŪTA', 'A CIVILIAN')]


def keyroom(fr, t, a, turn, shown=(0, 0, 0), timer=None, focus=False, locks=False):
    """three locks; a key turns by 90 degrees and its lamp becomes green"""
    if a <= 0: return
    w, h = (1000, 590) if V else (840, 545); x, y = panel(fr, w, h, a, RED_ if timer is not None else VBLUE, 'THREE KEYS' if timer is None else 'KEY ROOM', 'ALL 3 MUST TURN' if timer is None else None)
    if timer is not None:
        s = int(math.ceil(timer)); blit(fr, text_spr(f'{s // 60}:{s % 60:02d}', 'osw', 84, RED_ if s <= 60 else (255, 255, 255), 700), x + w - 26, y + 4, a, 'rt'); blit(fr, text_spr('IMPACT IN', 'mono', 20, (190, 196, 206), 500), x + w - (225 if s < 600 else 260), y + 46, a, 'rt')
    r = 92 if V else 82
    for i, (n, who, wt) in enumerate(KEYS3):
        kn = fade_in(t, shown[i], 0.35) * a; k = a if locks else kn; cx_, cy_ = int(x + w * (i + 0.5) / 3), y + (290 if V else 268)
        if k <= 0: continue
        u = ease((t - turn[i]) / 0.55); on = u > 0.9; third = timer is not None and not on; bl = 0.55 + 0.45 * math.sin(t * 7)
        lamp = (90, 225, 130) if on else (tuple(int(v * bl) for v in (255, 70, 56)) if third else (92, 100, 116))
        ov = fr.copy(); cv2.circle(ov, (cx_, cy_), r + 26, (20, 26, 40), -1, cv2.LINE_AA); cv2.circle(ov, (cx_, cy_), r + 26, lamp, 5, cv2.LINE_AA)
        for q in range(8): an = math.tau * q / 8; cv2.circle(ov, (int(cx_ + (r + 10) * math.cos(an)), int(cy_ + (r + 10) * math.sin(an))), 4, (70, 80, 100), -1, cv2.LINE_AA)
        cv2.addWeighted(ov, k, fr, 1 - k, 0, fr)
        sh = 2.5 * math.sin(t * 31) if (third and focus and i == 2) else 0
        keyglyph(fr, cx_ + sh, cy_, r * 0.88, math.pi / 2 * u, (255, 214, 110) if not on else (150, 240, 175), k)
        blit(fr, text_spr(n, 'mono', 22, lamp if on or third else (170, 178, 192), 500), cx_, y + (128 if V else 116), k, 'ct')
        blit(fr, text_spr(who, 'osw', 44 if V else 40, (255, 255, 255), 700), cx_, y + h - 150, kn, 'ct'); blit(fr, text_spr(wt, 'mono', 22, (180, 188, 200), 500), cx_, y + h - 84, kn, 'ct')
        if locks and kn < a: blit(fr, text_spr('?', 'osw', 60, (150, 158, 172), 700), cx_, y + h - 160, a - kn, 'ct')


def scope(fr, t, a):
    if a <= 0: return
    w, h = (820, 720) if V else (640, 690); x, y = panel(fr, w, h, a, RED_, 'RUSSIAN RADAR', 'SCHEMATIC'); cx_, cy_, R = int(x + w / 2), int(y + h / 2 + 36), int(min(w, h) * 0.40)
    ov = np.zeros_like(fr); cv2.circle(ov, (cx_, cy_), R, (8, 40, 24), -1, cv2.LINE_AA)
    for q in (0.33, 0.66, 1.0): cv2.circle(ov, (cx_, cy_), int(R * q), (40, 120, 70), 2, cv2.LINE_AA)
    cv2.line(ov, (cx_ - R, cy_), (cx_ + R, cy_), (30, 90, 54), 1); cv2.line(ov, (cx_, cy_ - R), (cx_, cy_ + R), (30, 90, 54), 1)
    an = t * 1.9
    for q in range(26): b = an - q * 0.035; cv2.line(ov, (cx_, cy_), (int(cx_ + R * math.cos(b)), int(cy_ + R * math.sin(b))), (int(40 * (1 - q / 26)), int(200 * (1 - q / 26)), int(100 * (1 - q / 26))), 3, cv2.LINE_AA)
    u = min(1, (t - S('n3')) / 8.5); bx, by = cx_ + R * (-0.72 + 0.62 * u), cy_ - R * (0.30 + 0.35 * u)
    for q in range(6): cv2.circle(ov, (int(bx - q * 20), int(by + q * 11)), 9 - q, tuple(int(v * (1 - q / 7)) for v in (255, 120, 90)), -1, cv2.LINE_AA)
    m = np.zeros(fr.shape[:2], np.float32); cv2.circle(m, (cx_, cy_), R + 2, float(a), -1, cv2.LINE_AA); m = m[..., None]; fr[:] = (fr * (1 - m) + ov * m).astype(np.uint8)
    blit(fr, text_spr('UNKNOWN MISSILE', 'osw', 34, (255, 150, 120), 700), bx + 22, by - 50, a * (0.6 + 0.4 * math.sin(t * 6)))


def videocall(fr, t, t0, t1):
    a = _win(t, t0, t1)
    if a <= 0: return
    w, h = (1000, 690) if V else (860, 640); x, y = panel(fr, w, h, a, AMBER, 'DO WE FIRE BACK?'); mins = float(np.interp(t, [S('n8'), E('n8'), S('n9'), E('n9'), S('n10') + 0.2, W_('n10', 'fifty-one', 0.3) + 0.4], [0, 3, 4, 27, 29, 51]))
    blit(fr, text_spr(f'{int(mins)}:{int(mins * 60) % 60:02d}', 'osw', 70, RED_ if mins > 4 else (255, 255, 255), 700), x + w - 24, y + 2, a, 'rt')
    st = {3: ('ON A PLANE', W_('n9', 'plane', 0.25), (120, 175, 255)), 11: ('AT THE DENTIST', W_('n9', 'dentist', 0.5), AMBER), 17: ('ON MUTE', W_('n9', 'mute', 0.75), RED_)}
    tw, th = (w - 48) / 5, (h - 116) / 4; rng = np.random.default_rng(20)
    for i in range(20):
        px, py = x + 24 + (i % 5) * tw, y + 98 + (i // 5) * th; col = [(38, 58, 96), (34, 66, 70), (58, 48, 84), (44, 52, 66)][int(rng.integers(4))]; s_ = st.get(i); hot = s_ and t >= s_[1]
        rect(fr, px + 4, py + 4, px + tw - 4, py + th - 4, col, a); hx, hy = int(px + tw / 2), int(py + th * 0.40); sk = [(214, 178, 150), (186, 146, 116), (226, 194, 170)][int(rng.integers(3))]; bob = int(2 * math.sin(t * 2 + i))
        if not (hot and i == 3):
            cv2.ellipse(fr, (hx, int(py + th - 6)), (int(tw * 0.27), int(th * 0.30)), 0, 180, 360, tuple(int(v * a) for v in (24, 30, 44)), -1, cv2.LINE_AA); cv2.circle(fr, (hx, hy + bob), int(th * 0.17), tuple(int(v * a) for v in sk), -1, cv2.LINE_AA)
        if hot:
            k = fade_in(t, s_[1], 0.2) * a; cv2.rectangle(fr, (int(px + 4), int(py + 4)), (int(px + tw - 4), int(py + th - 4)), s_[2], 4, cv2.LINE_AA)
            if i == 3: plane_icon(fr, np.zeros_like(fr), hx, hy, -0.3, (235, 240, 250), 30)
            if i == 17: x_mark(fr, hx, hy + int(th * 0.10) + bob, 12, RED_, 5)
            rect(fr, px + 4, py + th - 38, px + tw - 4, py + th - 4, (6, 8, 14), 0.88 * k); blit(fr, text_spr(s_[0], 'osw', 22, (255, 255, 255), 600), px + tw / 2, py + th - 37, k, 'ct')


def flagrow(fr, t, a, title, note, codes, times):
    if a <= 0: return
    w, h = (1000, 250) if V else (800, 230); x, y = panel(fr, w, h, a, VBLUE, title, note)
    for i, c_ in enumerate(codes):
        k = fade_in(t, times(i), 0.2) * a; f = flag(c_, 62 if V else 52); blit(fr, f[:, :int((w - 48) / len(codes)) - 10], x + 24 + i * (w - 40) / len(codes), y + 110, k)


def doorway(fr, t, a, k):
    """the small door of 1968 opens"""
    if a <= 0: return
    w, h = (420, 620) if V else (330, 500); x, y = ((W - w) // 2, 500) if V else (W - 480, 230); ov = fr.copy()
    g = np.zeros_like(fr); cv2.fillPoly(g, [np.array([(x, y), (x + w, y), (x + w + int(90 * k), y + h + int(130 * k)), (x - int(90 * k), y + h + int(130 * k))], np.int32)], tuple(int(v * k * 0.55) for v in (255, 214, 130)), cv2.LINE_AA); g = cv2.GaussianBlur(g, (0, 0), 22)
    cv2.rectangle(ov, (x - 16, y - 16), (x + w + 16, y + h), (52, 58, 72), -1); cv2.rectangle(ov, (x, y), (x + w, y + h), tuple(int(24 + (v - 24) * k) for v in (255, 224, 150)), -1)
    d = int(w * (1 - 0.80 * k)); s = int(46 * k); q = np.array([(x, y), (x + d, y + s), (x + d, y + h - s // 2), (x, y + h)], np.int32); cv2.fillPoly(ov, [q], (74, 58, 44), cv2.LINE_AA); cv2.polylines(ov, [q], True, (128, 104, 80), 4, cv2.LINE_AA)
    cv2.circle(ov, (x + d - 26, y + h // 2), 10, (230, 200, 120), -1, cv2.LINE_AA)
    cv2.addWeighted(ov, a, fr, 1 - a, 0, fr); fr[:] = cv2.add(fr, (g * a).astype(np.uint8))


def waves(fr, t, a):
    if a <= 0: return
    w, h = (1000, 480) if V else (760, 440); x, y = panel(fr, w, h, a, GREEN, 'WHAT THE WALL HEARS', 'SIMULATED')
    for j, (nm, col) in enumerate((('GOOSE', (245, 240, 225)), ('DRONE', (255, 130, 105)))):
        y0 = y + 165 + j * (h - 130) / 2; xs = np.linspace(0, 1, 260); ph = xs * 26 + t * 3
        v = (np.clip(np.sin(ph * 0.55), 0, 1) ** 3 * np.sin(ph * 7) * (0.7 + 0.3 * np.sin(ph * 1.7))) if j == 0 else (0.42 * np.sin(ph * 5) + 0.22 * np.sin(ph * 11 + 1))
        q = np.c_[x + 180 + xs * (w - 210), y0 + v * 66]; cv2.polylines(fr, [np.round(q).astype(np.int32)], False, tuple(int(u * a) for u in col), 3, cv2.LINE_AA)
        blit(fr, text_spr(nm, 'osw', 38, col, 700), x + 28, y0 - 28, a)


def counter(fr, t, a, title, val, tot, note, col):
    if a <= 0: return
    w, h = (1000, 300) if V else (700, 280); x, y = panel(fr, w, h, a, col, title, 'SIMULATED')
    blit(fr, text_spr(f'{val:,}', 'osw', 130, (255, 255, 255), 700), x + 26, y + 62, a); blit(fr, text_spr(f'/ {tot:,}', 'osw', 60, (150, 158, 172), 600), x + 46 + text_spr(f'{val:,}', 'osw', 130, (255, 255, 255), 700).shape[1], y + 128, a)
    rect(fr, x + 26, y + h - 58, x + w - 26, y + h - 40, (46, 52, 66), a); rect(fr, x + 26, y + h - 58, x + 26 + (w - 52) * val / max(1, tot), y + h - 40, col, a); blit(fr, text_spr(note, 'mono', 18, (190, 196, 206), 500), x + 26, y + h - 32, a)


_RNG9 = np.random.default_rng(941); _WAR = set(int(v) for v in _RNG9.permutation(1000)[:59]); _ORD = _RNG9.permutation(1000)


def runs(fr, t, t0, t1):
    a = _win(t, t0, t1)
    if a <= 0: return
    w = 1000 if V else 820; st = (w - 48) / 40; h = int(150 + st * 25 + 70); x, y = panel(fr, w, h, a, VBLUE, '1,000 GAMES', 'SIMULATED'); n = 1000 * ease((t - S('n43') - 0.6) / (E('n43') - S('n43') + 0.8)); wk = fade_in(t, W_('n45', 'fifty', 0.05), 0.4); pk = 0.6 + 0.4 * math.sin(t * 6)
    for r, i in enumerate(_ORD):
        px, py = int(x + 24 + (i % 40 + 0.5) * st), int(y + 92 + (i // 40 + 0.5) * st)
        war = int(i) in _WAR; col = (46, 54, 72) if r > n else ((70, 120, 215) if not war or wk <= 0 else tuple(int(v * (0.5 + 0.5 * pk)) for v in (255, 74, 58)))
        if wk > 0 and not war and r <= n: col = tuple(int(v * (1 - 0.45 * wk)) for v in col)
        cv2.circle(fr, (px, py), int(st * 0.34), tuple(int(v * a) for v in col), -1, cv2.LINE_AA)
    yy = y + h - 96
    blit(fr, text_spr('941  NO ATTACK', 'osw', 44, (130, 175, 255), 700), x + 26, yy + 14, a * fade_in(t, W_('n44', 'nine', 0.05), 0.3)); blit(fr, text_spr('59  WAR', 'osw', 44, (255, 96, 76), 700), x + w - 26, yy + 14, a * wk, 'rt')


def logfile(fr, t, t0, t1):
    a = _win(t, t0, t1)
    if a <= 0: return
    w, h = (1000, 470) if V else (820, 430); x, y = panel(fr, w, h, a, AMBER, 'SYSTEM LOG', 'SIMULATED')
    rows = [(S('n56') + 0.8, '02:58  UPDATE STARTED', (190, 196, 206)), (W_('n56', 'updated', 0.25), '03:04  LOADING LIVE DATA', (190, 196, 206)), (W_('n56', 'wrong', 0.42), '03:04  FILE: WARGAME_JUNE.DAT', (255, 214, 110)), (W_('n56', 'forty', 0.72), '03:12  ALARM: 40 MISSILES', (255, 110, 90)), (W_('n56', 'number', 0.85), 'SOURCE: GAME No. 942 OF 1,000', (255, 255, 255))]
    for i, (ta, tx, col) in enumerate(rows): n = int(len(tx) * min(1, max(0, (t - ta) / 0.6))); blit(fr, text_spr(tx[:n] or ' ', 'mono', 36 if V else 31, col, 500), x + 30, y + 98 + i * (68 if V else 62), a)


NOTE_95 = [(S('n4') + 0.8, 'HISTORY · REAL', 'JANUARY 1995', 'The nuclear briefcase', 'The president says the next day that he used it for the first time. Experts still argue.', RED_)]
NOTE_POL = [(S('n33') + 2.2, 'REAL', '10 SEP 2025', 'Drones over Poland', 'About 20 entered. At least three were shot down by Polish and Dutch jets.', RED_)]
NOTE_UKR = [(S('n34') + 1.6, 'REAL', '2024', 'A microphone, a phone, a pole', 'Almost 10,000 sensors, about 400 to 500 dollars each (US Air Force general).', (110, 200, 130))]
NOTE_GAME = [(S('n40') + 5.0, 'REAL', 'DEC 2025', 'A war game in Germany', '16 former officials and experts. Die Welt and Helmut Schmidt University.', AMBER), (S('n42') + 0.6, 'REAL', 'FEB 2026', 'The Baltic answer', 'An Estonian ambassador: "insulting to frontline countries".', (110, 200, 130))]
NOTE_NORAD = [(S('n57') + 2.0, 'HISTORY · REAL', '9 NOV 1979', 'A test in the live system', 'Declared false in less than six minutes. No nuclear forces were launched.', RED_)]
POLL = [('1', 'YES, I TURN IT', 'An order is an order', RED_), ('2', 'NO', 'First I call the wall', (90, 160, 255)), ('3', 'I WOULD NEVER TAKE IT', 'Give the key to somebody else', AMBER)]


def overlays(fr, t, sid, c):
    global RADIO_TAG
    BLU, RD = (90, 160, 255), RED_
    wall = any(S(ids[0]) - 0.35 <= t <= E(ids[-1]) + 0.35 for ids in GRIDS.values())
    yb = 540 if V else 330
    NEVER, DONE = 1e9, -1e9
    bt = lambda l1, l2, t0, t1, y=None: big_title(fr, l1, l2, _win(t, t0, t1), y or yb)
    ns = lambda items, t1: notif_stack(fr, t, items if not PART else [(max(i[0], PARTS[PART][0] + 2.4),) + i[1:] for i in items], t1)
    if sid == 'incoming':
        bt('40 MISSILES', 'ON THE SCREENS', W_('c0a', 'forty', 0.65), S('c0b') - 0.02)
        keyroom(fr, t, _win(t, S('c0b') + 0.1, S('title') + 0.3), (DONE, DONE, NEVER), (DONE, DONE, DONE), sec_left(t), True)
    if sid == 'andoya': bt('25 JANUARY 1995', 'A ROCKET FOR SCIENCE', S('n2') + 0.3, S('n3') - 0.05)
    if sid == 'radar95':
        scope(fr, t, _win(t, S('n3') + 0.2, S('n4') - 0.05 if V else S('n5') - 0.1))
        if V: ns(NOTE_95, S('n5') - 0.15)
        else: bt('10 MINUTES', 'TO RUSSIA', W_('n3', 'ten', 0.85), S('n4') + 0.3); big_title(fr, 'THE BRIEFCASE', 'OPENED', _win(t, W_('n4', 'briefcase', 0.7), S('n5') - 0.05), yb)
    if sid == 'wait95':
        bt('4 MINUTES', 'NO ORDER COMES', S('n5') + 0.3, S('n6') - 0.05, 900 if V else None)
        bt('A MACHINE', 'CAN SHOW A FAKE WAR', W_('n6', 'machine', 0.5), S('ch2') - 0.05, 900 if V else None)
    if sid == 'trains': bt('3 TRAINS', '4 MINUTES AWAY', S('n7') + 2.2, S('n8') - 0.05)
    if sid == 'call':
        videocall(fr, t, S('n8') + 0.2, W_('n10', 'missiles', 0.5) if V else S('n11') - 0.05)
        bt('51 MINUTES', '47 TOO LATE', W_('n10', 'missiles', 0.5) + 0.1, S('n11') - 0.05)
    if sid == 'who':
        bt('ONE PRESIDENT?', 'ALONE?', W_('n11', 'president', 0.2), W_('n11', 'machine', 0.35) - 0.1)
        bt('A MACHINE?', 'NOBODY AGREES', W_('n11', 'machine', 0.35), W_('n11', 'strange', 0.65))
        bt('SOMEBODY TRIED', 'BEFORE', W_('n11', 'strange', 0.65) + 0.1, S('ch3') - 0.05)
    if sid == 'fig': bt('1957', '12 YEARS AFTER THE WAR' if not V else 'AFTER THE WAR', S('n12') + 1.6, W_('n12', 'France', 0.45) - 0.05); bt('A SECRET DEAL', 'PARIS · BONN · ROME', W_('n12', 'secretly', 0.62), W_('n12', 'few', 0.8)); bt('STOPPED', 'AFTER A FEW MONTHS', W_('n12', 'few', 0.8) + 0.1, S('n13') - 0.05)
    if sid == 'ship64':
        bt('1964', 'ONE WARSHIP', S('n13') + 0.5, W_('n13', 'sailors', 0.45) - 0.05)
        flagrow(fr, t, _win(t, W_('n13', 'sailors', 0.45), S('n15') - 0.05), 'ONE CREW, 7 COUNTRIES', 'REAL · 1964', ['us', 'de', 'it', 'gr', 'gb', 'nl', 'tr'], lambda i: W_('n13', 'seven', 0.5) + 0.12 * i)
        if not V: bt('IT WORKED', 'NEVER BUILT', W_('n14', 'success', 0.75), S('n15') - 0.05)
    if sid == 'door68':
        paper(fr, t, '1968', 'US ANSWER TO ITS ALLIES · REAL', ['The treaty "would not bar succession by a new federated European state"', '"to the nuclear status of one of its former components"'], [S('n16') + 0.4, W_('n16', 'inherit', 0.6)], S('n16') - 0.1, S('n17') - 0.4, 'ONE CONDITION', W_('n16', 'condition', 0.8))
        bt('1968', 'THE NUCLEAR TREATY', S('n15') + 0.5, W_('n15', 'small', 0.8) - 0.6); bt('A SMALL DOOR', 'LEFT OPEN', W_('n15', 'small', 0.8) - 0.5, S('n16') - 0.05)
    if sid == 'now':
        k = ease((t - W_('n17', 'Now', 0.85)) / 1.1); doorway(fr, t, _win(t, S('n17') + 0.1, S('ch4') - 0.05), k)
        if not V: bt('65 YEARS', 'NOBODY COULD USE IT', S('n17') + 0.4, W_('n17', 'Now', 0.85)); bt('NOW', 'THERE IS A COUNTRY', W_('n17', 'Now', 0.85) + 0.1, S('ch4') - 0.05)
    if sid == 'paris': bt('300,000 PEOPLE', '"THE BOMB IS FRENCH"', S('n19') + 0.2, S('cl1') - 0.3); bt('ONE CONDITION', 'NOBODY ALONE', S('cl1') + 0.2, S('tv1a') - 0.4)
    if sid == 'warsaw': bt('THE POLISH CLOCK', 'DEAD', S('n21') + 0.3, W_('n21', 'engineers', 0.5)); bt('BRITAIN', 'A CHAIR IN THE ROOM', S('n22') + 0.3, S('n23') - 0.05)
    if sid == 'share':
        bt('~100 US BOMBS', 'IN EUROPE', W_('n23', 'hundred', 0.4), W_('n23', 'codes', 0.85) - 0.1); bt('THE CODES', 'AMERICAN', W_('n23', 'codes', 0.85), S('n24') - 0.05)
        bt('THE CODES', 'EUROPEAN', W_('n24', 'codes', 0.85), S('n25') - 0.05); 
        if t >= S('n24'): flagrow(fr, t, _win(t, S('n24') + 0.3, W_('n24', 'first', 0.72)), 'EUROPEAN PLANES', 'SIMULATED', ['de', 'pl', 'se'], lambda i: W_('n24', ('German', 'Polish', 'Swedish')[i], 0.25 + 0.1 * i))
    if sid == 'train1': bt('ONE TRAIN', 'GOES HOME', W_('n25', 'leaves', 0.4), W_('n25', 'Two', 0.8)); bt('TWO', 'STAY', W_('n25', 'Two', 0.8) + 0.05, S('ch6') if False else S('ch5') - 0.05)
    if sid == 'lux':
        keyroom(fr, t, _win(t, S('n27') + 0.2, S('n30') - 0.05), (NEVER,) * 3, (S('n28') + 0.2, W_('n28', 'second', 0.7), S('n29') + 0.2) if t >= S('n28') - 0.2 else (NEVER,) * 3, locks=True)
        if not V: bt('3 KEYS', '4 MINUTES', W_('n27', 'Three', 0.5, 1), S('n28') - 0.05); bt('1 KEY MISSING', 'NOTHING FLIES', S('n28') + 0.1, S('n28') + 2.4); bt('11,000', 'VOLUNTEERS', W_('n29', 'Eleven', 0.75), S('n30') - 0.05)
    if sid == 'ruta': bt('RŪTA', 'DID NOT VOLUNTEER', S('n30') + 0.4, S('n31') - 0.05); bt('ONE QUESTION', 'WHY YOU?', S('n31') + 0.3, S('lt1') - 0.3); bt('A BOMB', 'WITH A CONSCIENCE', W_('n32', 'conscience', 0.65) - 0.6, S('ch6') - 0.05)
    if sid == 'poland25': ns(NOTE_POL, S('n34') - 0.2); bt('CHEAP DRONES', 'EXPENSIVE MISSILES', W_('n33', 'missiles', 0.75), S('n34') - 0.05)
    if sid == 'ukr': ns(NOTE_UKR, S('n35') - 0.15); bt('84 DRONES', '80 SHOT DOWN', W_('n35', 'shot', 0.65), S('n36') - 0.05)
    if sid == 'wall': bt('THE WALL', '200,000 EARS', W_('n36', 'hundred', 0.55), S('n37') - 0.05)
    if sid == 'geese':
        bt('JĀNIS, 21', 'STILL LOVES TRAINS', W_('n37', 'twenty', 0.2), W_('n37', 'first', 0.5)); t_a = W_('n37', 'eleven', 0.65)
        counter(fr, t, _win(t, t_a - 1.6, S('n38') - 0.05), 'ALARMS · FIRST NIGHT', int(11000 * ease((t - t_a + 1.6) / 2.4)), 11000, 'DRONES FOUND: 0' if t < W_('n37', 'wild', 0.92) else 'DRONES FOUND: 0 · WILD GEESE: ALL OF THEM', GREEN)
        waves(fr, t, _win(t, S('n38') + 0.2, W_('n38', 'Remember', 0.8) - 0.05)); bt('REMEMBER', 'THE GEESE', W_('n38', 'Remember', 0.8), S('n39') - 0.05)
    if sid == 'swarm':
        k0 = W_('n39', 'stops', 0.6) - 1.0; counter(fr, t, _win(t, W_('n39', 'three', 0.15), S('ch7') - 0.05), 'DRONES STOPPED', int(296 * ease((t - k0) / 2.8)), 300, 'INTERCEPTORS: SMALL, CHEAP, REUSED EVERY NIGHT' if False else 'COST: ABOUT 3 BIG MISSILES', GREEN)
    if sid == 'game25':
        ns(NOTE_GAME[:1] if t < S('n42') - 0.3 else NOTE_GAME[1:], S('n41') - 0.1 if t < S('n42') - 0.3 else S('n43') - 0.2); bt('16 EXPERTS', 'ONE WAR GAME', S('n40') + 1.0, S('n40') + 4.9); bt('A FEW DAYS', 'NOBODY DECIDES', W_('n41', 'few', 0.4), S('n42') - 0.05)
    if sid == 'game35':
        runs(fr, t, S('n43') + 0.3, W_('n45', 'Not', 0.75) if V else S('ch8') - 0.05)
        bt('NOT WITH TANKS', 'WITH A MISTAKE', W_('n45', 'Not', 0.75) + (0.1 if V else 0), S('ch8') - 0.05)
    if sid == 'alarm': bt('03:12', 'THE SAME MINUTE', S('n46') + 1.4, S('n47') - 0.05); bt('40 MISSILES', '4 MINUTES', W_('n47', 'Forty', 0.2), W_('n47', 'president', 0.7)); bt('THE ORDER', 'FIRE BACK', W_('n47', 'president', 0.7) + 0.1, S('n48') - 0.05)
    if sid == 'room': keyroom(fr, t, _win(t, S('n48') - 0.1, S('n51') + 0.05), (T_K1, T_K2, NEVER), (DONE,) * 3, sec_left(t), t >= S('n50'))
    if sid == 'memory': bt('2031', 'EVERYTHING FAILED', W_('n51', 'failed', 0.35), W_('n51', 'But', 0.72)); bt('TONIGHT', 'ONLY ONE SCREEN', W_('n51', 'But', 0.72) + 0.1, S('n52') - 0.05)
    if sid == 'askwall': bt('"WHAT DO YOU', 'HEAR?"', W_('n52', 'question', 0.65), S('lv1') - 0.3); bt('ONLY', 'GEESE', S('lv1') + 0.1, S('n53') - 0.05)
    if sid == 'count':
        keyroom(fr, t, _win(t, S('n53') - 0.1, T_ZERO + 1.6), (DONE, DONE, NEVER), (DONE,) * 3, sec_left(t), True)
    if sid == 'dawn': bt('NOTHING', 'NO FLASH. NO SOUND.', S('n55') + 0.1, S('ch9') - 0.05)
    if sid == 'file': logfile(fr, t, S('n56') + 0.2, S('n57') - 0.05)
    if sid == 'norad': ns(NOTE_NORAD, W_('n57', 'six', 0.8) - 0.2); bt('ALMOST 6 MINUTES', 'TO BE SURE', W_('n57', 'six', 0.8), S('n58') - 0.05)
    if sid == 'ghost': bt('A GHOST', 'ALMOST STARTED A WAR' if not V else 'ALMOST A WAR', W_('n58', 'almost', 0.3), S('n59') - 0.05); bt('MEDAL', 'OR PUNISHMENT?', S('n59') + 0.3, S('tv2a') - 0.4)
    if sid == 'answer': bt('MOSCOW LEARNS', 'WITHOUT A SPY', S('n60') + 0.4, S('ru1') - 0.3); keyroom(fr, t, _win(t, S('ru1') + 0.2, S('ch10') - 0.05) if not V else 0, (DONE, DONE, NEVER), (DONE,) * 3, None)
    if sid == 'shield': bt('BLACK SEA SHIELD' if not V else 'BLACK SEA', 'AN EXERCISE', S('n61') + 0.8, W_('n61', 'Sixty', 0.45) - 0.05); bt('60 SHIPS', 'ONE FLAG', W_('n61', 'Sixty', 0.45), W_('n61', 'Moldova', 0.6)); bt('SILENCE', 'THEY LISTEN', W_('n62', 'stop', 0.6), S('n63') - 0.05)
    if sid == 'subs':
        bt('4 SUBMARINES', 'NOT HIDING', W_('n63', 'Four', 0.4), S('n64') - 0.05)
        for kt in KNOCK:
            if 0 <= t - kt < 0.5: blit(fr, text_spr('KNOCK', 'osw', 190 if V else 170, (255, 255, 255), 700, stroke=5), W // 2 if V else 1480, 560 if V else 330, 1 - (t - kt) / 0.5, 'ct')
        bt('3 KNOCKS', '3 KEYS', S('n65') + 0.2, S('n66') - 0.05, None if V else 640)
    if sid == 'vil2': bt('SHE STILL HAS', 'THE KEY', W_('n66', 'still', 0.5), S('n67') - 0.05)
    if sid == 'phone':
        calllog(fr, t, W_('n67', 'phone', 0.45), S('n68') - 0.05, [(W_('n67', 'phone', 0.45) + 0.2, '23:41', 'UNKNOWN NUMBER' if t < W_('n67', 'Greenland', 0.95) - 0.1 else 'GREENLAND', 'NOBODY PICKS UP', AMBER)])
    if sid == 'poll':
        act = max([i for i, w in enumerate(['One', 'Two', 'Three']) if t >= W_('n68', w, 0.50 + 0.15 * i, 2 if w == 'One' else 1)], default=-1)
        board(fr, t, 'WOULD YOU TURN YOUR KEY?', POLL, S('n68') + 0.5, S('end') + (1.4 if PART else 0.1), act=act, accent=AMBER)
    if t < S('ro1') - 1: RADIO_TAG = 'KEY 3 · 03:15'; lower_third(fr, t, 'open', 'RŪTA · LUXEMBOURG', 'LT')
    else: RADIO_TAG = 'PORT RADIO'; lower_third(fr, t, 'ro1', 'MIHAI · CONSTANȚA', 'RO')
    for lid in ('cl1', 'lt1', 'lv1', 'lt2', 'le1', 'ru1'): statement(fr, t, lid)
    if not wall: legend(fr, t, sid)
    tv_wall(fr, t)
    draw_hud(fr, t)
    if t >= S('end') + 0.3 and not PART: end_card(fr, t)
    draw_subs(fr, t)
    part_overlay(fr, t)


def legend(fr, t, sid):
    items = []
    if sid in ('incoming', 'alarm', 'askwall', 'count'): items = [('SIMULATED ALARM', RED_)]
    if sid == 'ghost': items = [('FALSE TRACKS', (150, 160, 178))]
    if sid == 'share' and t < S('n24'): items = [('US BOMBS (ESTIMATED SITES)', AMBER)]
    if sid in ('trains', 'train1'): items = [('THE FEDERATION', VBLUE), ('SIMULATED SITES', RED_)]
    if sid in ('wall', 'geese', 'swarm'): items = [('THE WALL OF EARS', (120, 235, 150))]
    if sid == 'ukr': items = [('ACOUSTIC SENSORS (SCHEMATIC)', (120, 235, 150))]
    if sid in ('shield', 'subs'): items = [('FEDERATION SHIPS', (165, 200, 255))] + ([('SUBMARINES', (255, 86, 70))] if sid == 'subs' else [])
    if not items: return
    x, y = (44, 1470) if V else (30, 200)
    if V: rect(fr, 24, y - 10, 24 + sum(58 + text_spr(n_, 'mono', 20, (215, 220, 228), 500).shape[1] for n_, _ in items) + 14, y + 40, (6, 9, 15), 0.8)
    for name, col in items:
        rect(fr, x, y + 4, x + 22, y + 26, col, 0.9)
        s_ = text_spr(name, 'mono', 20 if V else 18, (215, 220, 228), 500)
        blit(fr, s_, x + 32, y, 1)
        if V: x += 32 + s_.shape[1] + 26
        else: y += 30


def end_card(fr, t):
    a = fade_in(t, S('end') + 0.3, 0.5)
    rect(fr, 0, int(H * 0.28), W, int(H * 0.28) + (560 if V else 440), (3, 5, 10), 0.86 * a)
    y = int(H * 0.28) + 40
    blit(fr, text_spr('NEXT · EPISODE 12', 'mono', 30, (240, 170, 70), 500), W // 2, y, a, 'ct')
    blit(fr, text_spr('GREENLAND', 'osw', 130 if V else 140, (235, 64, 52), 700), W // 2, y + 40, a, 'ct')
    blit(fr, text_spr('EUROPE vs AMERICA', 'osw', 54 if V else 50, (255, 255, 255), 600), W // 2, y + (250 if V else 220), a, 'ct')
    blit(fr, text_spr("SUBSCRIBE SO YOU DON'T MISS IT", 'mono', 30, (240, 170, 70), 500), W // 2, y + (350 if V else 310), a, 'ct')
