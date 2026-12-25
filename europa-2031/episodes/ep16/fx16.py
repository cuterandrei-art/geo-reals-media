# ------------------------------------------------------------------ geography: the whole world, not only Europe
for _f in json.load(open(os.path.join(A, 'ne_10m_admin_0_countries.geojson')))['features']:
    _k = _f['properties']['ADM0_A3']
    if _k in COUNTRIES and _k not in ('RUS', 'NOR', 'FRA', 'KAZ', 'IND', 'CHN', 'SAU', 'IRN', 'PAK'): continue
    _g = shape(_f['geometry']).intersection(box(-170, -45, 179.9, 83.5))
    if _g.is_empty: continue
    COUNTRIES[_k] = transform(lambda x, y, z=None: merc(x, y), _g.simplify(0.004, preserve_topology=False))
    if _k not in COUNTRIES_RAW: COUNTRIES_RAW.append(_k)
# Crimea: Natural Earth draws it with Russia; the internationally recognised border is the Ukrainian one
from shapely.ops import unary_union as _uu
_q = [merc(32.2, 46.35), merc(36.75, 44.2)]; _bx = box(min(float(p[0]) for p in _q), min(float(p[1]) for p in _q), max(float(p[0]) for p in _q), max(float(p[1]) for p in _q)); _ps = list(getattr(COUNTRIES['RUS'], 'geoms', [COUNTRIES['RUS']])); _cr = [p for p in _ps if _bx.contains(p.centroid) and _bx.buffer(2).contains(p)]
if _cr: print('Crimea parts', len(_cr)); COUNTRIES['RUS'] = _uu([p for p in _ps if p not in _cr]); COUNTRIES['UKR'] = _uu([COUNTRIES['UKR'].buffer(0.02)] + [p.buffer(0.02) for p in _cr])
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
FACTOR = {'line': 0.40, 'kaz': 0.40, 'usa': 0.34, 'search': 0.40, 'south': 0.42, 'army': 0.34, 'keys': 0.30, 'morse': 0.28, 'border': 0.25, 'why': 0.25, 'reach': 0.25, 'poll': 0.45}
FEDS = ('line', 'keys', 'morse', 'border', 'why', 'reach', 'search', 'south', 'army', 'poll')
REALS = ('yard', 'saw', 'yard2', 'garage', 'old', 'kaz', 'barrels', 'planes', 'minot', 'usa', 'look', 'gone')


def fills_for(t, sid):
    if sid == 'line': return [(FED, BLUE, 0.34), ({'RUS'}, REDC, 0.22), ({'USA', 'CHN'}, (90, 110, 140), 0.30)]
    if sid == 'kaz': return [({'KAZ'}, GOLD, 0.30), ({'USA'}, BLUE, 0.30)]
    if sid == 'usa': return [({'USA'}, BLUE, 0.16)]
    if sid == 'keys': return [({'LUX'}, BLUE, 0.35)]
    if sid == 'morse': return [({'RUS'}, REDC, 0.16), (FED, BLUE, 0.18)]
    if sid in ('border', 'why', 'reach'): return [({'RUS'}, REDC, 0.20), (FED, BLUE, 0.20)]
    if sid in ('search', 'south', 'army'): return [({'RUS'}, REDC, 0.20), (FED, BLUE, 0.26)]
    if sid == 'poll': return [(FED, BLUE, 0.30), ({'RUS'}, REDC, 0.22 + 0.12 * math.sin(t * 3))]
    return []


def pushk(t, sid):
    o = next((s for s in SCENES if s['id'] == sid and s['t0'] <= t < s['t1']), None) or next(s for s in SCENES if s['id'] == sid); return ease(min(1, max(0, (t - o['t0']) / (o['t1'] - o['t0']))))


def drawn(t, sid):
    p = pushk(t, sid); all11 = [-1] * 11
    if sid == 'open':
        a = W_('c0a', 'Inside', .70) - .2
        if t < S('c0a') - .1: return inwagon(t, all11, 0, p, 0)
        if t < a: return trainsc(t, 'cold', 0, p)
        if t < W_('c0b', 'list', .70) - .2: return inwagon(t, [S('c0b') - .9 + .16 * q for q in range(11)], 0, p, 0)
        if t < S('c0c') - .1: return inwagon(t, all11, 0, p, ease((t - W_('c0b', 'twelve', .9) + .2) / .5))
        if t < S('c0d') - .1: return trainsc(t, 'truck', S('c0c') - .8, p)
        return padlock(t, 'new', S('c0d') + .5, p)
    if sid == 'leave': return trainsc(t, 'leave', S('n2') - 1, p)
    if sid == 'phone16': return headset(t, T_OFFH, p)
    if sid == 'yard': return yard(t, T_HOLE, 1e9, p)
    if sid == 'saw': return padlock(t, 'saw', T_SAW + .3, p)
    if sid == 'yard2': return yard(t, 0, T_OUT + .2, p)
    if sid == 'garage': return garage(t, W_('n8', 'potatoes', .15) - .2, p)
    if sid == 'rule': return padlock(t, 'old', 0, p)
    if sid == 'gate': return gate(t, S('n16') - .3, p)
    if sid == 'pot': return soup(t, T_POT, p)
    if sid == 'pm':
        if t < S('n16'): return dacha(t, S('n15') - 5, p)
        return pmroom(t, S('n18'), p)
    if sid == 'old': return barrels(t, 0, p) if t < W_('n20', 'door', .88) - .3 else padlock(t, 'old', 0, p)
    if sid == 'barrels': return barrels(t, (t - S('n22')) / max(2, W_('n22', 'three', .72) - S('n22') - .8), p)
    if sid == 'planes': return planes3(t, W_('n22', 'three', .72) - .4, p)
    if sid == 'give': return bordercar(t, T_GIVE, p) if not (E('n25') - 2.3 < t < S('le1') - .3) else padlock(t, 'new', E('n25') - 1.6, .5)
    if sid == 'ride': return handcar(t - S('n26'), False, p)
    if sid == 'arrive': return trainsc(t, 'arrive', T_ARR - 1.2, p)
    if sid == 'inside': return inwagon(t, T_COUNT, 0, p, ease((t - W_('n29', 'list', .82)) / .5))
    if sid == 'kostya': return inwagon(t, all11, fade_in(t, T_LAMP2, .25), p, 1, ease((t - T_LAMP2 + .1) / .4))
    if sid == 'truck': return trainsc(t, 'truck', T_BOX, p)
    if sid == 'dead2': return tvset(t, 'order', t - S('n34') + .2, p) if t < S('n34b') - .1 else inwagon(t, all11, 1, p, 1, 1)
    if sid == 'minot': return bomber(t, 'night', T_SIX, p)
    if sid in ('look', 'gone'): return bomber(t, 'look', T_LOOK, p)
    if sid == 'lock': return trainsc(t, 'close', T_CLOSE, p) if t < W_('n39', 'padlock', .55) - .3 else padlock(t, 'new', T_CLICK - .35, p)
    if sid == 'run': return trainsc(t, 'run', S('ko2') - .3 if t > S('ko2') - .3 else t, p)
    if sid == 'chase':
        m = ease((t - W_('n41', 'seven', .48) + .6) / 1.6); return handcar(t - S('n41'), True, p, m * .8)
    if sid == 'speech': return tvset(t, 'news16' if t < W_('n42', 'picture', .62) - .2 else 'thief', push=p)
    if sid == 'twopics': return twopics(t, W_('n43', 'half', .62) - .3, p)
    if sid == 'petrol': return petrol(t, T_FIND, p)


def render(t):
    sc = next((s for s in SCENES if s['t0'] <= t < s['t1']), SCENES[-1])
    if sc.get('card'):
        return render_card(t, sc)
    sid = sc['id']; c = sc['a']
    if sid in ART:
        fr = drawn(t, sid)
        if sid in ('run', 'chase') or (sid == 'open' and S('c0c') < t < S('c0d')):        # alarm: the edges breathe red
            k = 0.15 * (0.5 + 0.5 * math.sin(t * 4.2)); fr = (fr.astype(np.float32) * (1 - k * (1 - VIG * 0.9)) + np.array([200, 20, 16], np.float32) * k * (1 - VIG * 0.9) * 1.6).clip(0, 255).astype(np.uint8)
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
        fr = (np.clip(fr.astype(np.float32) / 255 + L, 0, 1) * 255).astype(np.uint8)
        cv2.polylines(fr, scr_polys(ALL, c), True, BORDER, 1, cv2.LINE_AA)
        glow = np.zeros_like(fr)
        if sid in FEDS:                                              # the border of the Federation
            ps = scr_polys(FED, c)
            cv2.polylines(fr, ps, True, (130, 175, 255), 2, cv2.LINE_AA); cv2.polylines(glow, ps, True, (48, 88, 184), 3, cv2.LINE_AA)
        scene_fx(fr, glow, sid, t, c)
        fr = cv2.add(fr, cv2.GaussianBlur(glow, (0, 0), 9 if V else 8))
        fr = rotate(fr, scene_angle(sc, t))
    dim = 0.0
    if dim > 0: fr = (fr.astype(np.float32) * (1 - dim)).astype(np.uint8)
    if sid in REALS:                                                 # real history: slightly desaturated
        g = fr.mean(2, keepdims=True); fr = (fr.astype(np.float32) * 0.70 + g * np.array([1.06, 1.0, 0.90], np.float32) * 0.30).clip(0, 255).astype(np.uint8)
    fr = (fr.astype(np.float32) * VIG).astype(np.uint8)
    overlays(fr, t, sid, c)
    return fr


def way(c, pts, u, n=140):
    q = np.array([scr(*p, c) for p in pts], float); d_ = np.r_[0, np.cumsum(np.hypot(*(q[1:] - q[:-1]).T))]; s_ = np.linspace(0, d_[-1] * min(1, max(0, u)), n); return np.c_[np.interp(s_, d_, q[:, 0]), np.interp(s_, d_, q[:, 1])]


MINO, BARK, SEME, OAKR = (-101.36, 48.42), (-93.66, 32.50), (82.6, 49.95), (-84.3, 36.0); CONS, KISH = (28.64, 44.17), (28.86, 47.01)


def trucki(fr, x, y, s, d=1):
    pg(fr, [(-40, 0), (14, 0), (14, -40), (-40, -40)], (240, 242, 244), x, y, s, d); pg(fr, [(16, 0), (40, 0), (40, -16), (32, -32), (16, -32)], (214, 218, 224), x, y, s, d); [ci(fr, q, 2, 8, (20, 22, 26), x, y, s, d) for q in (-24, 24)]; ci(fr, -13, -24, 9, (244, 150, 176), x, y, s, d); pg(fr, [(-20, -20), (-6, -20), (-13, -6)], (226, 170, 96), x, y, s, d)


def scene_fx(fr, glow, sid, t, c):
    BL, RD = (60, 130, 245), RED_
    def pt(p, txt, side='r', col=BL, sz=P - 2, a=1.0):
        x, y = scr(*p, c)
        if a > 0 and on_screen(x, y): pin(fr, x, y, txt, sz, side, color=col, alpha=a)
        return x, y
    if sid == 'line':
        N_ = ((BRUX, 'BRUSSELS', 'l' if not V else 't'), (WASH, 'WASHINGTON', 't' if V else 'b'), (BEIJ, 'BEIJING', 't' if V else 'b')); q = [scr(*p, c) for p, _, _ in N_] if not V else [scr(*BRUX, c), (150, 1130), (930, 1130)]; talk = (S('us1') - .2 < t < E('us1') + .3, S('cn1') - .2 < t < E('cn1') + .3, S('ru1') - .3 < t < E('ru1') + .3); k3 = fade_in(t, T_ANS - 9 if False else S('n12') + .4, .5)
        for i, j, cv in ((0, 1, .18), (0, 2, -.18), (1, 2, .34)):
            u = min(fade_in(t, T_LINE[i], .8), ease((t - T_LINE[j]) / 1.0)); pth = bez(q[i], q[j], cv, 80); m = int(79 * u); lit = t > S('n13b') + 2.5; col = GREEN if lit else GOLD
            if m > 2: dashed(fr, [tuple(v) for v in pth[:m:2]], col, 5 if lit else 4, 8); k = (t * .5 + .3 * i + .2 * j) % 1; (S('n13') > t or t > S('n13b') + 2) and dot(fr, glow, *pth[int(m * k)], 6, col, 1.2)
        for i, (p, n, sd) in enumerate(N_):
            if V and i:
                a = fade_in(t, T_LINE[i], .3); x, y = q[i]; 
                if a < .15: continue
                cv2.circle(fr, (int(x), int(y)), 70, mul((24, 34, 56), a), -1, cv2.LINE_AA); cv2.circle(fr, (int(x), int(y)), 70, mul(GOLD if (talk[0] if i == 1 else talk[1]) else (120, 170, 255), a), 5, cv2.LINE_AA); fl = art('flg' + n, lambda: np.dstack([cv2.resize(np.asarray(Image.open(os.path.join(A, 'flags', 'us.png' if n == 'WASHINGTON' else 'cn.png')).convert('RGB')), (92, 58)), np.full((58, 92), 255, np.uint8)])); blit(fr, fl, x, y, a, 'cm'); blit(fr, text_spr(n, 'osw', 36, (255, 255, 255), 700, stroke=3), x if i == 1 else x, y - 124, a, 'ct')
            else: pt(p, n, sd, BL, P + 2, fade_in(t, T_LINE[i], .3))
            on = i == (1 if talk[0] else 2 if talk[1] else -1); on and pulse(fr, *q[i], t, GOLD, 130, 3)
        if k3 > 0:
            x, y = scr(*MOSCOW, c); dashed(fr, [tuple(v) for v in bez(q[0], (x, y), .12, 40)[::2]], mul(RD, k3), 4, 8); pt(MOSCOW, 'THE GENERAL', 'r' if not V else 'b', RD, P + 2, k3); (talk[2] or S('n12') < t < S('ru1')) and pulse(fr, x, y, t, RD, 130, 3)
    if sid == 'keys' and not V: pt(LUXB, 'LUXEMBOURG', 'b', BL, P)
    if sid == 'morse':
        x0, y0 = scr(*MOSCOW, c); T0 = W_('n1', 'every', .55); n = len(SITES); D_ = max(2.0, W_('n1', 'Only', .78) - T0 - .3)
        for i, p in enumerate(SITES):
            a = fade_in(t, S('n1') + 1.0 + .10 * i, .3); k = fade_in(t, T0 + D_ * i / n, .25); x, y = scr(*p, c)
            if a <= 0: continue
            pth = bez((x0, y0), (x, y), .12, 40); cv2.polylines(fr, [pth.astype(np.int32)], False, mul(GREEN if k > 0 else GREY, .35 + .3 * k), 2, cv2.LINE_AA); dot(fr, glow, x, y, 11, GREEN if k > .5 else GREY, 1.2 * k)
        x, y = scr(*FOR1, c); a = fade_in(t, S('n1') + 1.4, .3)
        if a > 0: bad = t > W_('n1', 'Only', .78) - .2; dot(fr, glow, x, y, 13 if bad else 11, RD if bad else GREY, 1.6 if bad else 0); bad and (pulse(fr, x, y, t, RD, 170, 4), pin(fr, x, y, 'NO ANSWER', P + 4, 'l' if not V else 'b', color=RD, alpha=1))
        pt(MOSCOW, 'MOSCOW', 'b', RD, P)
    if sid in ('border', 'why', 'reach'):
        x, y = pt(FOR1, '12 BOMBS' if sid == 'border' else 'THE OPEN DOOR', 't', RD, P + 2); pulse(fr, x, y, t, RD, 120, 3); ps = scr_polys({'LVA'}, c); p = np.concatenate(ps) if ps else None
        if p is not None:
            q = p[np.argmin(np.hypot(p[:, 0] - x, p[:, 1] - y))]; dashed(fr, [(x + (q[0] - x) * i / 16, y + (q[1] - y) * i / 16) for i in range(17)], WHT, 4, 8); pill(fr, '30 KM', (x + q[0]) / 2, (y + q[1]) / 2 + 46, P + 8, (20, 10, 0), (240, 170, 70), 1, 'cm')
            if sid == 'why': k = ease((t - S('n14')) / .8) * (1 - fade_in(t, W_('n14', 'person', .75), .5)); [(li(fr, (-16 * d, -16), (16 * d, 16), mul(RD, k), 6, q[0] - 20 - 0 * j, q[1] + (j - 1) * 64, 1.2)) for d in (-1, 1) for j in range(3)] if k > .05 else None; a = fade_in(t, W_('n14', 'person', .75), .4); a > 0 and (dot(fr, glow, q[0] - 24, q[1], 13, GOLD, 1.6), pulse(fr, q[0] - 24, q[1], t, GOLD, 90, 2))
        X, Y = scr(27.55 if not V else 27.42, 56.62 if not V else 57.22, c); blit(fr, text_spr('LATVIA', 'osw', 54, (190, 212, 255), 700, stroke=3), X, Y, .9, 'cm'); X, Y = scr(28.75 if not V else 28.55, 56.62 if not V else 57.22, c); blit(fr, text_spr('RUSSIA', 'osw', 54, (255, 170, 160), 700, stroke=3), X, Y, .9, 'cm')
    if sid == 'kaz': pt(WASH, 'WASHINGTON', 't' if V else 'b', BL, P); pt(SEME, 'KAZAKHSTAN', 't' if V else 'b', GOLD, P); track(fr, glow, c, WASH, SEME, ease((t - S('n21') - .3) / 2.2), GOLD, 0.2, 5, 8); u = ease((t - W_('n21', 'president', .55)) / 1.8); u > 0 and track(fr, glow, c, SEME, WASH, u, GREEN, 0.2, 5, 8)
    if sid == 'usa':
        t0 = W_('n36', 'morning', .55); h = track(fr, glow, c, MINO, BARK, .5 * 0 + ease((t - t0 - .3) / 3.4), RD, 0.12, 5, 0); pt(MINO, 'NORTH DAKOTA', 't', BL, P + 2); pt(BARK, 'LOUISIANA', 'b', BL, P + 2); u = (t - t0 - .3) / 3.4
        if u > .02: pg(fr, [(0, -34), (8, -8), (40, 14), (40, 22), (8, 12), (6, 28), (16, 36), (16, 42), (0, 38), (-16, 42), (-16, 36), (-6, 28), (-8, 12), (-40, 22), (-40, 14), (-8, -8)][::1], (240, 244, 250), h[0], h[1], -1.25, -1); pulse(fr, *h, t, RD, 90, 2)
    if sid == 'search':
        x0, y0 = scr(*FOR1, c); r = np.random.default_rng(77); pts = [(FOR1[0] + r.normal() * 5.5, FOR1[1] - 2.6 + r.normal() * 3.0) for _ in range(90)]
        for i, p in enumerate(pts):
            x, y = scr(*p, c); a = fade_in(t, S('n44') + .8 + .03 * i, .3)
            if a <= 0 or not on_screen(x, y): continue
            hot = (int(t * 3) * 7 + i * 13) % 90 < 9; cv2.rectangle(fr, (int(x) - 9, int(y) - 6), (int(x) + 9, int(y) + 6), GOLD if hot else (120, 140, 160), -1); cv2.circle(fr, (int(x) + 12, int(y)), 4, WHT if hot else (90, 100, 116), -1); hot and cv2.circle(glow, (int(x), int(y)), 30, (130, 100, 40), -1)
        q = (t * .35) % 1; cv2.circle(fr, (int(x0), int(y0)), int(W * .6 * q), mul(RD, 1 - q), 3, cv2.LINE_AA); pt(FOR1, 'THE TRAIN', 't', RD, P + 2)
    if sid in ('south', 'army'):
        u = .22 + .60 * ease((t - S('n47') + .4) / 4.5) if sid == 'south' else .82; pth = way(c, SOUTH, u); cv2.polylines(fr, [pth.astype(np.int32)], False, AMBER, 6, cv2.LINE_AA); cv2.polylines(glow, [pth.astype(np.int32)], False, (120, 70, 20), 8); h = pth[-1]
        if sid == 'south': pulse(fr, h[0], h[1] - 20, t, RD, 130, 3); trucki(fr, h[0], h[1] - 8, 1.6 if not V else 1.7, 1)
        else: blit(fr, text_spr('?', 'osw', 84, RD, 700, stroke=4), h[0], h[1], 1, 'cm'); pulse(fr, *h, t, RD, 120, 3)
        X, Y = scr(33.6 if not V else 31.9, 43.4 if not V else 45.2, c); on_screen(X, Y) and blit(fr, text_spr('BLACK SEA', 'osw', 50, (150, 190, 240), 700, stroke=3), X, Y, .85, 'cm'); pt(FOR1, 'THE TRAIN', 't', RD, P - 2)
    if sid == 'army':
        k = ease((t - S('n49') - 1.2) / 5.0)
        for i, (a_, b_) in enumerate(((MOSCOW, (34.6, 51.9)), (VORO, (36.4, 50.2)), (ROST, (37.4, 47.7)))):
            p = way(c, [a_, b_], max(.05, k)); cv2.polylines(fr, [p.astype(np.int32)], False, RD, 12, cv2.LINE_AA); cv2.polylines(glow, [p.astype(np.int32)], False, (130, 26, 20), 14); d = p[-1] - p[0]; d = d / (np.hypot(*d) + 1e-6); n = np.array([-d[1], d[0]]); cv2.fillPoly(fr, [np.array([p[-1] + d * 34, p[-1] + n * 24, p[-1] - n * 24]).astype(np.int32)], RD, cv2.LINE_AA)
        pt(MOSCOW, 'MOSCOW', 't', RD, P + 2)
    if sid == 'poll':
        pt(MOSCOW, 'MOSCOW', 't', RD, P); r = np.random.default_rng(int(t * 1.2)); q = ((28.0, 45.6), (30.7, 46.5), (24.1, 56.9), (13.4, 54.4), (12.4, 41.9), (4.5, 51.9), (18.6, 54.4), (23.6, 37.9)); p = q[int(t * 1.2) % len(q)]; x, y = scr(*p, c); pulse(fr, x, y - 16, t, RD, 110, 3); trucki(fr, x, y, 1.5)
