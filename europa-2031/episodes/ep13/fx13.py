# ------------------------------------------------------------------ geography: the whole world, not only Europe
for _f in json.load(open(os.path.join(A, 'ne_10m_admin_0_countries.geojson')))['features']:
    _k = _f['properties']['ADM0_A3']
    if _k in COUNTRIES and _k not in ('RUS', 'NOR', 'FRA', 'KAZ', 'IND', 'CHN', 'SAU', 'IRN', 'PAK'): continue
    _g = shape(_f['geometry']).intersection(box(-170, -45, 179.9, 83.5))
    if _g.is_empty: continue
    COUNTRIES[_k] = transform(lambda x, y, z=None: merc(x, y), _g.simplify(0.004, preserve_topology=False))
    if _k not in COUNTRIES_RAW: COUNTRIES_RAW.append(_k)
polys.cache_clear()
ALL = list(COUNTRIES.keys())


def _ice_polys():
    if 'ice' not in _ART:
        o = []
        for f in json.load(open(os.path.join(A, 'glac_50m.geojson')))['features']:
            g = shape(f['geometry'])
            for p in getattr(g, 'geoms', [g]):
                if p.bounds[2] < -10 and p.bounds[3] > 59: q = np.asarray(p.exterior.coords); o.append(np.c_[merc(q[:, 0], q[:, 1])])
        _ART['ice'] = o
    return _ART['ice']


def pulse(fr, x, y, t, col, r=70, n=2):
    for k in range(n):
        q = ((t * 45 + k * r / n) % r)
        cv2.circle(fr, (int(x), int(y)), int(q) + 10, tuple(int(v * (1 - q / r)) for v in col), 2, cv2.LINE_AA)


def dot(fr, glow, x, y, r, col, g=1.0):
    cv2.circle(fr, (int(x), int(y)), int(r), col, -1, cv2.LINE_AA)
    if g > 0: cv2.circle(glow, (int(x), int(y)), int(r * 1.7), tuple(int(v * 0.6 * g) for v in col), -1, cv2.LINE_AA)


def shipicon(fr, x, y, s, col, d=1):
    I = lambda q: np.round(np.array([(a * d, b) for a, b in q]) * s + (x, y)).astype(np.int32)
    cv2.fillPoly(fr, [I([(-1.1, 0), (1.25, 0), (0.95, 0.42), (-0.95, 0.42)])], col, cv2.LINE_AA); cv2.fillPoly(fr, [I([(-0.45, -0.45), (0.3, -0.45), (0.42, 0), (-0.5, 0)])], col, cv2.LINE_AA)
    cv2.line(fr, tuple(I([(-0.05, -0.45)])[0]), tuple(I([(-0.05, -0.95)])[0]), col, max(1, int(s * 0.12)), cv2.LINE_AA)


def subicon(fr, x, y, s, col, d=1):
    cv2.ellipse(fr, (int(x), int(y)), (int(s * 1.35), int(s * 0.32)), 0, 0, 360, col, -1, cv2.LINE_AA); cv2.rectangle(fr, (int(x - s * 0.25), int(y - s * 0.62)), (int(x + s * 0.25), int(y)), col, -1)


def track(fr, glow, c, a, b, u, col, curv=0.14, wd=3, head=7, seg=9):
    """a dashed arc that grows from a to b (geographic points); returns the head"""
    pth = bez(scr(*a, c), scr(*b, c), curv, 90); m = int(89 * min(1, max(0, u)))
    if m < 2: return pth[0]
    dashed(fr, [tuple(q) for q in pth[:m:2]], col, wd, seg)
    if head: dot(fr, glow, *pth[m - 1], head, col, 0.8)
    return pth[m - 1]
# ------------------------------------------------------------------ frame
FACTOR = {'strait': 0.55, 'kinmen': 0.20, 'plan58': 0.32, 'matsu': 0.5, 'silent': 0.45, 'chips': 0.4, 'fleetin': 0.42, 'nineteen': 0.45, 'lopnur': 0.6, 'tally': 0.3, 'sentence': 0.45, 'dark': 0.6, 'deal': 0.5, 'barents': 0.6,
          'cuba62': 0.35, 'coral57': 0.3, 'trace': 0.6, 'room': 0.26, 'novaya': 0.5, 'seven': 0.5, 'poll': 0.55}
FEDS = ('barents', 'trace', 'room', 'novaya', 'seven', 'poll')
REALS = ('kinmen', 'plan58', 'knives', 'cuba62', 'b59', 'coral57')
WCL = ('strait', 'kinmen', 'matsu', 'dark', 'chips')      # close-ups


def fills_for(t, sid):
    C, T, U = {'CHN'}, {'TWN'}, {'USA'}
    if sid in ('strait', 'chips'): return [(C, REDC, 0.16), (T, TWC, 0.30)]
    if sid == 'kinmen': return [(C, REDC, 0.18), (T, TWC, 0.55)]
    if sid == 'plan58': return [(C, REDC, 0.20), (T, TWC, 0.42)]
    if sid == 'matsu': return [(C, REDC, 0.16), (T, TWC, 0.36)]
    if sid in ('silent', 'fleetin', 'deal'): return [(C, REDC, 0.24), (T, TWC, 0.50), ({'JPN'}, USC, 0.12)]
    if sid == 'nineteen': return [(C, REDC, 0.24 + 0.16 * fade_in(t, W_('n19', 'card', 0.5), 0.6)), (T, TWC, 0.50)]
    if sid in ('lopnur', 'sentence'): return [(C, REDC, 0.24), (T, TWC, 0.50)]
    if sid == 'tally': return [(C, REDC, 0.16), ({'RUS'}, REDC, 0.12), ({'PRK'}, AMBER, 0.75 * fade_in(t, W_('n23', 'North', 0.85), 0.4))]
    if sid == 'dark': return [(C, REDC, 0.12), (T, TWC, 0.24 * (1 - fade_in(t, T_DARK, 2.0)))]
    if sid in ('barents', 'trace', 'novaya', 'poll'): return [(FED, BLUE, 0.28), ({'RUS'}, REDC, 0.30)]
    if sid == 'cuba62': return [({'USA'}, BLUE, 0.22), ({'CUB'}, REDC, 0.55)]
    if sid == 'coral57': return [({'RUS'}, REDC, 0.22)]
    if sid == 'seven': return [(FED, BLUE, 0.26), ({'RUS'}, REDC, 0.24), (C, REDC, 0.18)]
    if sid == 'room': return [(FED, BLUE, 0.16)]
    return []


def pushk(t, sid):
    o = next(s for s in SCENES if s['id'] == sid); return ease(min(1, max(0, (t - o['t0']) / (o['t1'] - o['t0']))))


def drawn(t, sid):
    p = pushk(t, sid)
    if sid == 'open': return undersea(t, x=0.60 if not V else 0.57, torp=0.05 + 0.62 * ease((t - E('open') + 0.6) / max(4, S('title') - E('open'))), far=1.0, dark=0.72 if not V else 0.95, push=p)
    if sid == 'tanks': return terminal(t, 0.985 - 0.02 * p, p)
    if sid == 'knives': return smithy(t, (t - W_('n10', 'turn', 0.35)) / 4.2, p)
    if sid == 'night7': return city(t, 1.05 - 0.63 * ease((t - S('n16') - 0.4) / 3.5) - 0.22 * ease((t - W_('n17', 'Then', 0.3)) / 3.0), p)
    if sid == 'boats': return boats40(t, 0.05 + 0.95 * ease((t - S('n27')) / max(6, S('n28') + 4 - S('n27'))), ease((t - W_('n29', 'aside', 0.95) + 0.3) / 2.2), 0.30 * ease((t - W_('n29', 'aside', 0.95)) / 2.5), p)
    if sid == 'valve': return city(t, 0.02 + 1.03 * ease((t - T_VALVE - 0.2) / 5.0), p)
    if sid == 'pier': return pier(t, ease((t - S('n32')) / max(5, S('ro1') - S('n32'))), 0.0, 0.5, p)
    if sid == 'antenna':
        u = ease((t - W_('n37', 'up,', 0.4)) / 5.0); return undersea(t, y=(0.66 if not V else 0.60) - (0.245 if not V else 0.10) * u, ang=4.0 * math.sin(math.pi * u), antenna=max(0.001, ease((t - S('n37') - 7.0) / 2.0)) if u > 0.05 else 0.001, tx=fade_in(t, W_('n37', 'They', 0.93), 0.4), dark=0.9, push=p)
    if sid == 'b59':
        u = ease((t - W_('n40', 'comes', 0.55)) / 3.5); return undersea(t, '62', y=(0.62 if not V else 0.56) - 0.14 * u, ang=5.0 * math.sin(math.pi * u), charges=1 if t < W_('n40', 'calms', 0.3) else 0, dark=0.8 + 0.3 * u, push=p)
    if sid == 'nobody': return undersea(t, 'ru', x=0.5, y=0.54, dark=0.55, push=p)
    if sid == 'hunt':
        u = ease((t - W_('n43', 'going', 0.6)) / 3.0); w_ = max(0.0, (t - T_FLASH) / 1.0); run = (t - S('il2') + 0.6) / max(6, T_FLASH - S('il2') + 0.6)
        im = undersea(t, x=0.60 if not V else 0.57, y=0.46 + 0.05 * u, ang=-3.5 * math.sin(math.pi * u), far=fade_in(t, T_TUBE - 0.3, 1.2), torp=min(1, 0.02 + 0.97 * run) if t > S('il2') - 0.6 else None, ping_=0.0, dark=0.72, white=min(1.2, w_), push=p); z = ease((t - T_FLASH - 0.75) / 0.8)
        return (im.astype(np.float32) * (1 - z) + np.array([6, 9, 16], np.float32) * z).astype(np.uint8) if z > 0 else im
    if sid == 'surface': return whitesea(t, t - T_DOME, 0.6, push=p)
    if sid == 'answer': return whitesea(t, t - T_ANSW, 0.25, push=p)
    if sid == 'pier2': return pier(t, ease((t - W_('n55', 'writes', 0.88)) / 2.5), 1.0 if t < W_('n55', 'sits', 0.78) else 0.0, 1.0, p)


def render(t):
    sc = next((s for s in SCENES if s['t0'] <= t < s['t1']), SCENES[-1])
    if sc.get('card'):
        return render_card(t, sc)
    sid = sc['id']; c = sc['a']
    if sid in ART:
        fr = drawn(t, sid)
        if sid == 'open' or (sid == 'hunt' and S('il2') < t < T_FLASH):      # alarm: the edges breathe red
            k = 0.20 * (0.5 + 0.5 * math.sin(t * 4.2)); fr = (fr.astype(np.float32) * (1 - k * (1 - VIG * 0.9)) + np.array([200, 20, 16], np.float32) * k * (1 - VIG * 0.9) * 1.6).clip(0, 255).astype(np.uint8)
    else:
        c = shot_cam(sc, t)
        base, lights = scene_map(sc).render(c)
        fr = base.copy()
        for isos, col, a in fills_for(t, sid):
            if a <= 0: continue
            ps = scr_polys(isos, c)
            if not ps: continue
            ov = fr.copy(); cv2.fillPoly(ov, ps, col, cv2.LINE_AA)
            cv2.addWeighted(ov, a, fr, 1 - a, 0, fr)
        L = lights.astype(np.float32) * (FACTOR.get(sid, 0.6) / 120.0)
        if sid in ('dark', 'deal'):                                 # the island goes dark, block by block
            k = 0.35 + 0.65 * (1 - ease((t - T_DARK) / 2.2)) if sid == 'dark' else 0.45
            if sid == 'dark' and t > T_DARK: k *= max(0.02, 1 - ease((t - T_DARK) / 2.2)) if True else 1
            m = poly_mask({'TWN'}, c); m = cv2.resize(cv2.GaussianBlur(cv2.dilate(m, np.ones((5, 5))), (0, 0), 2), (W, H))[..., None]; L *= 1 - m * (1 - k)
        fr = (np.clip(fr.astype(np.float32) / 255 + L, 0, 1) * 255).astype(np.uint8)
        cv2.polylines(fr, scr_polys(ALL, c), True, BORDER, 1, cv2.LINE_AA)
        glow = np.zeros_like(fr)
        if sid in FEDS:                                              # the border of the Federation
            ps = scr_polys(FED, c)
            cv2.polylines(fr, ps, True, (130, 175, 255), 2, cv2.LINE_AA); cv2.polylines(glow, ps, True, (48, 88, 184), 3, cv2.LINE_AA)
        scene_fx(fr, glow, sid, t, c)
        fr = cv2.add(fr, cv2.GaussianBlur(glow, (0, 0), 9 if V else 8))
        fr = rotate(fr, scene_angle(sc, t))
    dim = {'room': 0.35, 'chips': 0.25, 'tally': 0.40}.get(sid, 0.0)
    if dim > 0: fr = (fr.astype(np.float32) * (1 - dim)).astype(np.uint8)
    if sid in REALS:                                                 # real history: slightly desaturated
        g = fr.mean(2, keepdims=True); fr = (fr.astype(np.float32) * 0.70 + g * np.array([1.06, 1.0, 0.90], np.float32) * 0.30).clip(0, 255).astype(np.uint8)
    fr = (fr.astype(np.float32) * VIG).astype(np.uint8)
    overlays(fr, t, sid, c)
    if sid == 'surface' and t < T_DOME: fr = (fr.astype(np.float32) * (1 - 0.0)).astype(np.uint8)
    return fr


_R13 = np.random.default_rng(13)
LINE1 = [(119.62 + 0.10 * math.sin(i * 1.7) - 0.0, 25.55 - 0.40 * i) if i < 8 else (120.05, 22.2) for i in range(8)]      # the white line west of the island
LINE1 = [(120.55 - 0.115 * i - (0.25 if i > 5 else 0) * (i - 5) * 0, 25.55 - 0.42 * i) for i in range(8)]
LINE2 = [(x - 0.42, y + 0.06) for x, y in LINE1]
TRAFF = [((118.6 + 0.35 * i, 21.6 + 0.30 * (i % 3)), (119.3 + 0.14 * i, 23.0 + 0.36 * i)) for i in range(5)]
PLA = [(121.0 + 2.3 * math.cos(a) * (1.0 + 0.25 * (i % 3)), 23.7 + 2.5 * math.sin(a) * (1.0 + 0.2 * (i % 2))) for i, a in enumerate(np.linspace(0, math.tau, 46, endpoint=False))] + [(126 + 13 * q[0], 14.5 + 12 * q[1]) for q in _R13.random((44, 2))] + [(116.5 + 3.5 * q[0], 18 + 3 * q[1]) for q in _R13.random((14, 2))]
AIRB = [(118.0, 24.7), (119.3, 26.0), (117.6, 26.4), (120.6, 27.9), (116.6, 23.5), (118.9, 28.9)]
ROUTES = [((5.0, 72.6), 0), ((8.0, 73.6), 1), ((3.0, 71.4), 2), ((10.0, 71.0), 3), ((1.0, 70.3), 4), ((6.0, 69.7), 5), ((12.0, 74.6), 6), ((-1.0, 73.2), 7), ((14.0, 72.4), 8), ((-3.0, 71.6), 9), ((16.0, 73.6), 10)]
SEVEN = [((30.7, 43.75), 'BLACK SEA', 'b'), ((23.9, 55.6), 'LITHUANIA', 'l'), ((39.0, 74.3), 'BARENTS · FRANCE', 't'), (LOPN, 'LOP NUR', 'b'), ((36.0, 72.3), 'CALYPSO', 'l'), ((37.5, 70.6), 'THE ANSWER', 'r'), (NZ, 'NOVAYA ZEMLYA', 'r')]


def scene_fx(fr, glow, sid, t, c):
    BL, RD = (60, 130, 245), RED_
    def pt(p, txt, side='r', col=BL, sz=P - 2, a=1.0):
        x, y = scr(*p, c)
        if a > 0 and on_screen(x, y): pin(fr, x, y, txt, sz, side, color=col, alpha=a)
        return x, y
    def ln(p, a_, s=16, d=1):
        x, y = scr(*p, c); shipicon(fr, x, y, s, a_, d)
    if sid == 'strait':
        pt(TAIC, 'TAICHUNG · MEI', 'r', TWC, P); k = fade_in(t, W_('n2', 'line', 0.3), 0.6); g = fade_in(t, W_('n2', 'grey', 0.78), 0.6)
        for i, (a, b) in enumerate(TRAFF):
            u = min(1, 0.25 + 0.10 * (t - S('n1'))) if True else 1; u = 0.62 * ease((t - S('n1') + 2) / 8.0) + 0.05 * i; x, y = scr(a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u, c); shipicon(fr, x, y, 15 if not V else 17, GOLD, 1); t > S('n3') and int(t * 2 + i) % 2 and blit(fr, text_spr('WAIT', 'mono', 18, (255, 214, 120), 500), x, y + 14, 1, 'ct')
        for i, p in enumerate(LINE1):
            q = fade_in(t, W_('n2', 'line', 0.3) - 0.3 + 0.08 * i, 0.3)
            if q > 0: x, y = scr(p[0] - 0.55, p[1], c); shipicon(fr, x, y, 18 if not V else 20, tuple(int(v * q) for v in WHT), -1); cv2.circle(glow, (int(x), int(y)), 14, tuple(int(v * q * 0.35) for v in WHT), -1, cv2.LINE_AA)
        if k > 0: dashed(fr, [scr(p[0] - 0.55, p[1], c) for p in LINE1], tuple(int(v * k * 0.7) for v in WHT), 2, 7)
        if g > 0:
            for i, p in enumerate(LINE2): x, y = scr(p[0] - 0.75, p[1], c); shipicon(fr, x, y, 22, tuple(int(v * g) for v in (126, 136, 152)), -1)
        if t > S('n3'): x, y = scr(119.75, 24.1, c); 
    if sid == 'kinmen':
        a, b = pt(XIAM, 'CHINA', 'l' if not V else 't', RD, P), pt((118.38, 24.44), 'KINMEN · TAIWAN', 'r' if not V else 'b', TWC, P)
        if S('n6') < t < S('n7'): k = fade_in(t, W_('n6', 'kilometres', 0.9) - 0.4, 0.4); q0, q1 = scr(118.165, 24.47, c), scr(118.285, 24.45, c); k > 0 and (cv2.line(fr, tuple(map(int, q0)), tuple(map(int, q1)), (255, 255, 255), 3, cv2.LINE_AA), blit(fr, text_spr('A FEW KM', 'osw', 30, (255, 255, 255), 600, stroke=3), (q0[0] + q1[0]) / 2, q0[1] - 50, k, 'ct'))
        if t > W_('n7', 'fire', 0.35):
            T0 = W_('n7', 'fire', 0.35); rng = np.random.default_rng(23)
            for i in range(150):
                ta = T0 + i * 0.055; u = (t - ta) / 1.1; s0 = [(118.05, 24.60), (118.22, 24.62), (118.42, 24.62), (118.02, 24.42)][i % 4]; e0 = (118.32 + 0.13 * rng.random(), 24.41 + 0.075 * rng.random())
                if 0 < u < 1: pth = bez(scr(*s0, c), scr(*e0, c), 0.22 if s0[0] < e0[0] else -0.2, 24); m = int(23 * u); cv2.line(fr, tuple(map(int, pth[max(0, m - 3)])), tuple(map(int, pth[m])), (255, 210, 130), 3, cv2.LINE_AA); cv2.circle(glow, tuple(map(int, pth[m])), 7, (200, 100, 40), -1, cv2.LINE_AA)
                elif 1 <= u < 2.4: x, y = scr(*e0, c); q = (u - 1) / 1.4; cv2.circle(fr, (int(x), int(y)), int(4 + 12 * q), tuple(int(v * (1 - q)) for v in (255, 190, 90)), 2, cv2.LINE_AA); cv2.circle(glow, (int(x), int(y)), int(12 + 10 * q), tuple(int(v * (1 - q)) for v in (230, 110, 30)), -1, cv2.LINE_AA)
    if sid == 'plan58':
        pt((118.36, 24.45), 'KINMEN', 'b' if V else 'l', TWC, P - 4); off = fade_in(t, W_('n9', 'not', 0.12), 0.4)
        for i, p in enumerate(AIRB):
            k = fade_in(t, W_('n8', 'air', 0.45) + 0.12 * i, 0.3) * (1 - 0.75 * off); x, y = scr(*p, c)
            if k > 0: cv2.circle(fr, (int(x), int(y)), int(26 + 4 * math.sin(t * 4 + i)), tuple(int(v * k) for v in RD), 3, cv2.LINE_AA); cv2.line(fr, (int(x) - 36, int(y)), (int(x) + 36, int(y)), tuple(int(v * k) for v in RD), 2); cv2.line(fr, (int(x), int(y) - 36), (int(x), int(y) + 36), tuple(int(v * k) for v in RD), 2)
        k = fade_in(t, W_('n8', 'Shanghai', 0.95) - 0.3, 0.3); x, y = pt(SHANG, 'SHANGHAI', 'r' if not V else 't', RD, P, k)
        if k > 0 and off < 1: pulse(fr, x, y, t, RD, 120, 3)
        if off > 0: x, y = scr(118.6, 27.2 if not V else 30.4, c); blit(fr, text_spr('NOT YET', 'osw', 120, (255, 255, 255), 700, stroke=6), int(x), int(y), off * (1 - fade_in(t, W_('n9', 'secret', 0.45), 0.4)), 'cm')
    if sid == 'matsu':
        a = pt(MATSU, 'MATSU ISLANDS', 't' if V else 'l', TWC, P); pt(TAIPEI, 'TAIPEI', 'r' if not V else 'b', TWC, P - 4)
        for i, (e, cv_) in enumerate((((121.42, 25.18), 0.16), ((121.05, 25.05), -0.10))):
            pth = bez(scr(*MATSU, c), scr(*e, c), cv_, 80); cut = t > T_CUTS[i]; m = 34 + 10 * i; col = (110, 220, 255) if not cut else (92, 100, 116)
            if not cut: cv2.polylines(fr, [pth.astype(np.int32)], False, col, 4, cv2.LINE_AA); [cv2.circle(glow, tuple(map(int, pth[int((t * 30 + 20 * j) % 80)])), 9, (60, 150, 190), -1, cv2.LINE_AA) for j in range(4)]
            else: cv2.polylines(fr, [pth[:m - 2].astype(np.int32)], False, col, 4, cv2.LINE_AA); cv2.polylines(fr, [pth[m + 2:].astype(np.int32)], False, col, 4, cv2.LINE_AA); x_mark(fr, *pth[m], 24, RD, 7)
            x, y = pth[m]; s_ = -1 if i else 1; X_ = x - s_ * (130 * (1 - ease((t - S('n11') - 1.5) / max(1, T_CUTS[i] - S('n11') - 1.5))) - 60 * ease((t - T_CUTS[i]) / 4)); shipicon(fr, X_, y - 26, 24, (255, 150, 130), s_)
    if sid == 'silent':
        n = int(len(PLA) * ease((t - W_('n13', 'hundred', 0.35) + 0.8) / 3.2)); pt((121.0, 23.7), 'TAIWAN', 'l', TWC, P - 2); pt(GUAM, 'GUAM · US BASE', 'l' if not V else 'b', USC, P - 4)
        for i, p in enumerate(PLA[:n]): x, y = scr(p[0] + 0.12 * math.sin(t * 0.4 + i), p[1] + 0.10 * math.cos(t * 0.5 + i * 2), c); shipicon(fr, x, y, 12 if not V else 13, WHT if i % 3 == 0 else (255, 130, 110), 1 if i % 2 else -1)
        k = fade_in(t, W_('n14', 'closing', 0.7), 0.8)
        if k > 0: x, y = scr(121.0, 23.7, c); r = km_px(23.7, c) * 330; cv2.circle(fr, (int(x), int(y)), int(r), tuple(int(v * k) for v in RD), 4, cv2.LINE_AA); cv2.circle(glow, (int(x), int(y)), int(r), tuple(int(v * k * .5) for v in RD), 7, cv2.LINE_AA)
    if sid == 'chips' and not V: pt((120.95, 24.78), 'TAIWAN', 'b', TWC, P - 2)
    if sid == 'fleetin':
        pt((121.0, 23.7), 'TAIWAN', 'l' if not V else 'b', TWC, P - 2); u0 = S('n18')
        for i, p in enumerate(PLA[:46]): x, y = scr(*p, c); cv2.circle(fr, (int(x), int(y)), 4, (255, 130, 110), -1, cv2.LINE_AA)
        for i, (a, w, f, nm, cv_, sd) in enumerate(((YOKO, 'Japan', 0.30, 'JAPAN', 0.10, 'r' if not V else 't'), ((158.0, 20.5), 'Hawaii', 0.38, 'HAWAII', -0.08, 't'), ((103.0, 2.0), 'Atlantic', 0.46, 'ATLANTIC', 0.10, 'b'))):
            q = W_('n18', w, f); u = ease((t - q) / 4.0)
            if t > q - 0.2:
                h_ = track(fr, glow, c, a, (FLT[0] - 1.5 + i * 1.2, FLT[1] - 1.2 * i), u * 0.94, USC, cv_, 4, 0, 10); [shipicon(fr, h_[0] - 24 * j, h_[1] + 16 * (j % 2), 20, (255, 220, 195), -1) for j in range(3)]; x, y = scr(*a, c)
                if on_screen(x, y): pin(fr, x, y, nm, P - 4, sd, color=USC, alpha=fade_in(t, q, 0.3))
        k = fade_in(t, W_('n18', 'gas', 0.72), 0.3); x, y = scr(126.4, 22.0, c); k > 0 and (dot(fr, glow, x, y, 9, GOLD), pin(fr, x, y, 'GAS SHIP', P - 6, 'b', color=GOLD, alpha=k))
    if sid == 'nineteen':
        x, y = pt(BEIJ, 'BEIJING', 't', RD, P); pulse(fr, x, y, t, RD, 130, 3); k = fade_in(t, W_('n19', 'card', 0.5), 0.5); x, y = scr(*LOPN, c); k > 0 and (pulse(fr, x, y, t, GOLD, 150, 3), dot(fr, glow, x, y, 10, GOLD, k)); track(fr, glow, c, BEIJ, LOPN, ease((t - W_('n19', 'card', 0.5)) / 2.0), RD, 0.14)
    if sid in ('lopnur', 'sentence'):
        x, y = scr(*LOPN, c); q = t - T_TEST
        if sid == 'lopnur':
            if q > 0:
                sh = 9 * math.exp(-q * 1.6) * math.sin(q * 60); fr[:] = np.roll(fr, int(sh), 1)
                for j in range(7):
                    r = (q - 0.30 * j) * 210
                    if 0 < r < W: cv2.ellipse(fr, (int(x), int(y)), (int(r), int(r * 0.80)), 0, 0, 360, tuple(int(v * max(0, 1 - r / (W * 0.7))) for v in (255, 170, 90)), 4 if j < 2 else 2, cv2.LINE_AA)
                b_ = max(0.35, 1 - q / 3); cv2.circle(glow, (int(x), int(y)), int(70 * b_), tuple(int(v * b_) for v in (255, 130, 40)), -1, cv2.LINE_AA); cv2.circle(fr, (int(x), int(y)), 12, (255, 235, 190), -1, cv2.LINE_AA)
            pt(LOPN, 'LOP NUR', 'r' if not V else 'b', RD, P + 2)
        else:
            pt(LOPN, 'LOP NUR', 'l' if not V else 't', RD, P - 2); pulse(fr, x, y, t, GOLD, 120, 3); pt((121.0, 23.7), 'TAIWAN', 'l' if not V else 'b', TWC, P - 4)
            u = ease((t - S('n24')) / max(3, T_HALT - S('n24'))); a = scr(FLT[0] + 13 * (1 - u), FLT[1] - 3 * (1 - u), c); k = fade_in(t, W_('n24', 'reader', 0.72), 0.3); track(fr, glow, c, LOPN, (FLT[0] + 13 * (1 - u), FLT[1] - 3 * (1 - u)), ease((t - W_('n24', 'reader', 0.72)) / 1.4), RD, -0.20, 3, 0)
            for i in range(7): shipicon(fr, a[0] + (28 + 15 * (i // 2)) * (0 if i == 0 else 1) * (1 if i % 2 else 0.6), a[1] + (18 * (i // 2) * (1 if i % 2 else -1)), 20 if i == 0 else 15, (255, 220, 195), -1)
            if on_screen(*a): pin(fr, a[0], a[1] + 44, 'AMERICAN FLEET' if t < T_HALT else 'STOP', P - 4, 'b', color=USC if t < T_HALT else RD, alpha=1)
            if t > S('n25'): q0 = scr(121.6, 23.6, c); dashed(fr, [q0, a], (255, 255, 255), 2, 9); blit(fr, text_spr('900 KM', 'osw', 34, (255, 255, 255), 600, stroke=3), (q0[0] + a[0]) / 2, (q0[1] + a[1]) / 2 - 56, fade_in(t, S('n25') + 0.2, 0.3), 'ct')
    if sid == 'tally':
        for i, (p, col) in enumerate(((LOPN, RD), (NZ, RD), ((78.0, 50.1), RD), ((129.1, 41.3), AMBER))): x, y = scr(*p, c); on_screen(x, y) and (dot(fr, glow, x, y, 8, col), pulse(fr, x, y, t + i, col, 70, 2))
    if sid == 'dark': pt(TAIPEI, 'TAIPEI', 'r', TWC, P - 2, 1 - fade_in(t, T_DARK, 1.0)); pt(KAOH, 'KAOHSIUNG', 'l' if not V else 'b', TWC, P - 2, 1 - fade_in(t, T_DARK, 1.0)); pt((118.1, 24.6), 'CHINA', 'l' if not V else 't', RD, P - 4)
    if sid == 'deal':
        pt((121.0, 23.8), 'TAIWAN', 'l' if not V else 'b', TWC, P - 2); u = ease((t - W_('n30', 'one', 0.3)) / 4.5); p0, p1 = (126.5, 20.6), (120.45, 22.5); track(fr, glow, c, p0, p1, 1, (90, 80, 50), -0.12, 2, 0); pth = bez(scr(*p0, c), scr(*p1, c), -0.12, 90); q = pth[int(89 * u)]; shipicon(fr, *q, 24, GOLD, -1); cv2.circle(glow, tuple(map(int, q)), 24, (120, 90, 30), -1, cv2.LINE_AA)
        for i, p in enumerate(LINE1): x, y = scr(p[0] - 0.75, p[1], c); shipicon(fr, x, y, 15, WHT, -1)
        k = fade_in(t, W_('n30', 'American', 0.62), 0.5)
        if k > 0:
            for i in range(9): x, y = scr(128.6 + 0.9 * (i % 3), 25.4 - 0.95 * (i // 3) - 0.3 * (i % 2), c); shipicon(fr, x, y, 17, tuple(int(v * k) for v in (255, 200, 165)), -1)
            x, y = scr(129.5, 23.0, c); pin(fr, x, y, 'THE FLEET STAYS', P - 4, 'b', color=USC, alpha=k)
    if sid in ('barents', 'trace', 'poll'):
        pt(KOLA, 'RUSSIAN SUBMARINE BASES', 'r' if not V else 'b', RD, P - 4)
        if sid == 'barents':
            x, y = pt(CALY, 'CALYPSO', 't', EUC, P); subicon(fr, x, y, 22, (205, 225, 255)); pulse(fr, x, y, t, (90, 210, 230), 150, 3); k = fade_in(t, W_('n36', 'Eleven', 0.45), 0.5)
            if t > W_('n36', 'engines', 0.2):
                for p, i in ROUTES[:11]:
                    ta = W_('n36', 'engines', 0.2) if i == 0 else W_('n36', 'Eleven', 0.45) + 0.12 * i; u = ease((t - ta) / 5.5) * (0.72 + 0.03 * (i % 4))
                    if t > ta: h_ = track(fr, glow, c, (KOLA[0] + 0.3 * (i % 3), KOLA[1] + 0.3), p, u + 0.04, RD, 0.10 + 0.018 * i, 2, 0, 8); subicon(fr, *h_, 15, (255, 140, 120)); cv2.circle(glow, tuple(map(int, h_)), 14, (130, 30, 20), -1, cv2.LINE_AA)
            q = scr(4.0, 70.0, c); k = fade_in(t, W_('n36', 'empty', 0.93), 0.3); k > 0 and on_screen(*q) and blit(fr, text_spr('EMPTY OCEAN', 'osw', 44, (160, 180, 210), 600, track=6), int(q[0]), int(q[1]), k, 'cm')
        else:
            x, y = scr(*CALY, c); u = t - S('n47')
            for j in range(3): r = (t * 30 + 50 * j) % 150; cv2.circle(fr, (int(x), int(y)), int(r), tuple(int(v * (1 - r / 150)) for v in (255, 214, 120)), 3, cv2.LINE_AA)
            dot(fr, glow, x, y, 10, GOLD); pin(fr, x, y, 'CALYPSO', P, 't' if not V else 'r', color=EUC, alpha=1)
            if sid == 'trace':
                rng = np.random.default_rng(47); k = ease(u / 5)
                for i in range(420): z = rng.random(); d_ = k * z; X_ = x - (90 + 620 * d_) * z * (0.8 if V else 1.0) + 60 * rng.normal() * z; Y_ = y + 180 * d_ * z + 70 * rng.normal() * (0.3 + z); cv2.circle(fr, (int(X_), int(Y_)), 2, (210, 240, 120) if i % 3 else (255, 220, 110), -1, cv2.LINE_AA)
                pth = bez(scr(17.5, 66.5, c), scr(28.5, 72.8, c), -0.16, 90); m = int(89 * ease(u / max(3, W_('n47', 'traces', 0.35) - S('n47') + 0.5))); q = pth[m]; b = pth[max(0, m - 3)]; dashed(fr, [tuple(v) for v in pth[:m + 1:2]], EUC, 2, 8); plane_icon(fr, glow, *q, math.atan2(q[1] - b[1], q[0] - b[0] + 1e-6), (210, 230, 255), 26); pin(fr, *scr(18.07, 65.6, c), 'SWEDEN', P - 6, 'b', color=BL, alpha=1)
    if sid == 'cuba62':
        pt((-79.5, 21.8), 'CUBA', 'b' if not V else 'l', RD, P); b = pt((-66.0, 27.0), 'SOVIET SUBMARINE', 'b', RD, P - 2, fade_in(t, W_('n38', 'Soviet', 0.42), 0.3)); T0 = W_('n38', 'ships', 0.38)
        if t > T0 - 0.3:
            for i in range(11): an = math.tau * i / 11 + t * 0.05; r = 150 + 420 * (1 - ease((t - T0) / 4)); x, y = b[0] + r * math.cos(an), b[1] + r * 0.75 * math.sin(an); shipicon(fr, x, y, 19, (170, 200, 255), 1 if x < b[0] else -1)
            if t > W_('n38', 'drop', 0.5): rng = np.random.default_rng(int(t * 3)); an = math.tau * rng.random(); q = (t * 3) % 1; x, y = b[0] + 70 * math.cos(an), b[1] + 50 * math.sin(an); cv2.circle(fr, (int(x), int(y)), int(10 + 40 * q), tuple(int(v * (1 - q)) for v in (200, 225, 240)), 3, cv2.LINE_AA)
    if sid == 'coral57':
        a = scr(54.2, 70.15, c); b = scr(*CHB, c); T0 = W_('n41', 'fired', 0.62); u = min(1, max(0, (t - T0) / max(1.5, W_('n41', 'sank', 0.85) - T0))); subicon(fr, *a, 26, (255, 170, 150)); pin(fr, a[0], a[1] + 22, 'SUBMARINE', P - 6, 'b', color=RD, alpha=1); pt(CHB, 'OLD SHIPS', 'r' if not V else 't', GREY, P - 4)
        for i in range(5): x, y = b[0] + 34 * (i - 2), b[1] - 14 * (i % 2); (u < 1 or i > 2) and shipicon(fr, x, y, 14, (170, 178, 190), 1)
        if 0 < u < 1: q = (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u); dashed(fr, [a, q], (255, 230, 190), 3, 8); dot(fr, glow, *q, 8, RD)
        if u >= 1: draw_blast(fr, glow, b[0], b[1], t - T0 - max(1.5, W_('n41', 'sank', 0.85) - T0), 26); q = fade_in(t, W_('n41', 'sank', 0.85), 0.4); blit(fr, text_spr('10 KM', 'osw', 34, (255, 255, 255), 600, stroke=3), (a[0] + b[0]) / 2 + 60, (a[1] + b[1]) / 2, q, 'lm')
    if sid == 'room':
        x, y = pt(LUXB, 'LUXEMBOURG · KEY ROOM', 'l' if not V else 'b', RD, P); pulse(fr, x, y, t, RD, 130, 3)
    if sid == 'novaya':
        x, y = scr(*NZ, c); q = t - T_NZ
        if q > 0:
            fr[:] = np.roll(fr, int(16 * math.exp(-q * 1.2) * math.sin(q * 55)), 0)
            for j in range(9):
                r = (q - 0.28 * j) * 260
                if 0 < r < W: cv2.ellipse(fr, (int(x), int(y)), (int(r), int(r * 0.85)), 0, 0, 360, tuple(int(v * max(0, 1 - r / (W * 0.8))) for v in (255, 120, 70)), 6 if j < 3 else 2, cv2.LINE_AA)
            b_ = max(0.4, 1 - q / 4); cv2.circle(glow, (int(x), int(y)), int(130 * b_), tuple(int(v * b_) for v in (255, 110, 40)), -1, cv2.LINE_AA)
        pt(NZ, 'NOVAYA ZEMLYA', 'l' if not V else 'b', RD, P + 2); X_ = scr(*CALY, c); on_screen(*X_) and dot(fr, glow, *X_, 6, GOLD, 0.5)
    if sid == 'seven':
        T0 = S('n54') + 0.2; T1 = W_('n54', 'Now,', 0.45)
        for i, (p, nm, sd) in enumerate(SEVEN):
            q = T0 + 0.35 * i if i < 3 else T1 + 0.45 * (i - 3); k = fade_in(t, q, 0.25); x, y = scr(*p, c)
            if k > 0: dot(fr, glow, x, y, 12, GOLD if i < 3 else (255, 110, 80), 1.2); pulse(fr, x, y, t + i * 0.4, GOLD if i < 3 else RD, 80, 2); draw_blast(fr, glow, x, y, (t - q) * 1.5, 12); blit(fr, text_spr(str(i + 1), 'osw', 46, (255, 255, 255), 700, stroke=4), x + (-34 if i == 4 else 30), y - 34, k, 'cm')
    if sid == 'poll':
        x, y = scr(*NZ, c); on_screen(x, y) and pulse(fr, x, y, t, RD, 130, 3)
