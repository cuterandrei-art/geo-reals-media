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



# ---- Moldova: the river, the east, the thick pencil
def _riv(name):
    o = []
    for q in json.load(open(os.path.join(A, 'ne_10m_rivers.geojson')))['features']:
        if name in str(q['properties'].get('name_en') or q['properties'].get('name')):
            gm = shape(q['geometry']); o += [np.asarray(l.coords)[:, :2] for l in getattr(gm, 'geoms', [gm])]
    return o


for _f in json.load(open(os.path.join(A, 'mda_adm1.geojson')))['features']:
    if _f['properties']['name'] in ('Transnistria', 'Stîngă Nistrului', 'Bender', 'Grigoriopol', 'Camenca') or (_f['properties']['name'] == 'Rezina' and shape(_f['geometry']).bounds[0] > 28.8):
        _g = shape(_f['geometry']).buffer(.004); EASTS = globals().get('EASTS', []) + [_g]
from shapely.ops import unary_union as _uu2
EAST = transform(lambda x, y, z=None: merc(x, y), _uu2(EASTS)); COUNTRIES['XTN'] = EAST; polys.cache_clear()
DNI, PRU = _riv('Dniester'), _riv('Prut')
PENCIL = [(24.95, 47.96), (25.35, 47.93), (25.75, 47.99), (26.05, 48.07), (26.27, 48.13), (26.55, 48.21), (26.85, 48.20), (27.15, 47.98), (27.45, 47.75), (27.62, 47.45), (27.80, 47.10), (28.08, 46.80), (28.17, 46.45), (28.12, 46.05), (28.20, 45.50)]
BRIDG = [(29.48, 46.83), (29.45, 46.95), (29.10, 47.08), (29.15, 47.27), (28.98, 47.76), (28.70, 48.03)]


def geoline(fr, glow, c, lines, col, w, gk=.5):
    for l in lines:
        p = np.array([scr(a, b, c) for a, b in l], np.float32); cv2.polylines(fr, [p.astype(np.int32)], False, col, w, cv2.LINE_AA); gk and cv2.polylines(glow, [p.astype(np.int32)], False, mul(col, gk), w + 3)


def bigarrow(fr, glow, p0, p1, u, col, w=16, curv=.12):
    if u <= .04: return p0
    q = bez(p0, p1, curv, 60)[:max(3, int(60 * u))]; cv2.polylines(fr, [q.astype(np.int32)], False, col, w, cv2.LINE_AA); cv2.polylines(glow, [q.astype(np.int32)], False, mul(col, .5), w); d = q[-1] - q[-3]; d = d / (np.hypot(*d) + 1e-6); n = np.array([-d[1], d[0]]); cv2.fillPoly(fr, [np.array([q[-1] + d * w * 2.6, q[-1] + n * w * 1.7, q[-1] - n * w * 1.7]).astype(np.int32)], col, cv2.LINE_AA); return q[-1]


def _planeR(fr, x, y, s, c=(240, 244, 250), ang=0.0):
    q = [(0, -34), (8, -8), (40, 14), (40, 22), (8, 12), (6, 28), (16, 36), (16, 42), (0, 38), (-16, 42), (-16, 36), (-6, 28), (-8, 12), (-40, 22), (-40, 14), (-8, -8)]; a, b = math.cos(ang), math.sin(ang); pg(fr, [(u * a - v * b, u * b + v * a) for u, v in q], c, x, y, s)


# ------------------------------------------------------------------ frame
FACTOR = {'south': 0.42, 'reason': 0.42, 'bess': 0.22, 'pencil': 0.16, 'herta': 0.07, 'bess2': 0.22, 'attack': 0.36, 'call': 0.40, 'vote21': 0.42, 'dn92': 0.22, 'river': 0.12, 'bridges': 0.18, 'strip': 0.18, 'range': 0.32, 'sea2': 0.34, 'keys': 0.30, 'poll': 0.45}
FEDS = ('south', 'reason', 'attack', 'call', 'range', 'sea2', 'keys', 'poll')
REALS = ('bess', 'pencil', 'herta', 'bess2', 'dn92', 'party', 'depot', 'steppe', 'melon', 'rule')
VORD = ['EST', 'LVA', 'LTU', 'POL', 'FIN', 'ROU', 'MDA', 'SWE', 'FRA', 'DEU', 'LUX', 'BEL', 'ITA', 'ESP', 'PRT', 'GRC', 'BGR', 'SVN', 'HRV', 'CYP', 'HUN']


def vote_t(i): return S('n14') + .7 + i * (max(3.0, E('n14') - S('n14') - 1.3) / 21)


def fills_for(t, sid):
    if sid == 'south': return [({'RUS'}, REDC, 0.20), (FED, BLUE, 0.26)]
    if sid == 'reason': return [({'RUS'}, REDC, 0.20), (FED - {'MDA'}, BLUE, 0.20), ({'MDA'}, GOLD, 0.30 + .16 * math.sin(t * 3))]
    if sid in ('bess', 'bess2'): u = fade_in(t, W_('n6', 'Bessarabia', .62) - .3, .6) if sid == 'bess' else 1; v = fade_in(t, T_CROSS + 1.0, 1.4) if sid == 'bess2' else 0; return [({'ROU'}, GOLD, 0.16), ({'MDA'}, tuple(int(a * (1 - v) + b * v) for a, b in zip(GOLD, REDC)), .06 + .32 * u)]
    if sid in ('pencil', 'herta'): return [({'ROU'}, GOLD, 0.15), ({'MDA'}, REDC, 0.14)]
    if sid == 'attack': return [({'RUS'}, REDC, 0.2), (FED - {'MDA'}, BLUE, 0.20), ({'MDA'}, BLUE, 0.34), ({'XTN'}, REDC, .5 * fade_in(t, T_PLANES + 1, .8))]
    if sid == 'call': return [(FED, BLUE, 0.34), ({'USA'}, (90, 110, 140), 0.34)]
    if sid == 'vote21': return [({k}, (70, 200, 120), .50 * fade_in(t, vote_t(i), .25)) for i, k in enumerate(VORD)] + [({'RUS'}, REDC, .18)]
    if sid == 'dn92': return [({'MDA'}, GOLD, 0.20), ({'XTN'}, REDC, .55 * fade_in(t, W_('n15', 'breaks', .6) - .3, .6))]
    if sid in ('river', 'bridges', 'strip'): return [({'MDA'}, BLUE, 0.24), ({'XTN'}, REDC, 0.42)]
    if sid in ('range', 'sea2'): return [({'RUS'}, REDC, 0.2), (FED, BLUE, 0.26)]
    if sid == 'keys': return [({'LUX'}, BLUE, 0.35)]
    if sid == 'poll': return [(FED, BLUE, 0.30), ({'RUS'}, REDC, 0.22 + 0.12 * math.sin(t * 3))]
    return []


def pushk(t, sid):
    o = next((s for s in SCENES if s['id'] == sid and s['t0'] <= t < s['t1']), None) or next(s for s in SCENES if s['id'] == sid); return ease(min(1, max(0, (t - o['t0']) / (o['t1'] - o['t0']))))


def drawn(t, sid):
    p = pushk(t, sid)
    if sid == 'open':
        if t < S('c0b') - .1: return run17(t, 'many', p)
        if t < W_('c0b', 'Now', .28) - .2: return dance(t, 'street', p)
        if t < W_('c0b', 'Because', .6) - .2: return run17(t, 'many', p)
        if t < S('c0d') - .1: return missile17(t, W_('c0b', 'Because', .6), p)
        return door17(t, 1.0, True, p)
    if sid == 'tvpic': return tvset(t, 'news16' if t < T_PIC else 'icecar', push=p)
    if sid == 'sell': return village(t, 'sell', p)
    if sid == 'cops': return village(t, 'police', p, T_COP)
    if sid == 'cal': return cal17(t, T_FLIP, p)
    if sid == 'plat': return platform(t, T_DARK, p)
    if sid == 'party': return party92(t, 1.0 if t > T_NIGHT + .35 else 0.0, p)
    if sid == 'depot': return depot(t, None, p)
    if sid in ('radar1', 'radar2'): return camp(t, 'radar', 0, p)
    if sid == 'swarm': return swarm(t, T_SWARM, p)
    if sid == 'dud': return depot(t, T_CLK, p)
    if sid == 'dance': return dance(t, 'street', p)
    if sid == 'hanna': return dance(t, 'hanna', p)
    if sid == 'guard': return box4(t, 'guard', 0, p)
    if sid == 'lid': return box4(t, 'lid', W_('n25', 'dog', .38) - .3, p)
    if sid == 'empty': return box4(t, 'open' if t > T_LID else 'guard', T_EMPTY, p)
    if sid in ('tracks', 'tracks2'): return box4(t, 'tracks', T_TRACK if sid == 'tracks' else 0, p)
    if sid == 'radio': return box4(t, 'radio', 0, p)
    if sid == 'cup': return cup(t, T_CUP, p)
    if sid in ('steppe', 'rule'): return test54(t, T_DROP - (0 if t > S('n31') - 1 else 0), T_BOMB, T_WALL, T_FWD, p)
    if sid == 'melon': return melon(t, T_SIGN, p)
    if sid == 'sleep': return camp(t, 'sleep', 0, p)
    if sid == 'rise': return missile17(t, T_SAT + .4, p)
    if sid == 'idea': return camp(t, 'idea', T_IDEA, p)
    if sid == 'cellar': return cellar(t, p, still=0.0)
    if sid == 'how': return camp(t, 'idea', 1e9, p) if t < T_MUS - .1 else run17(t, 'load', p, fade_in(t, T_MUS, .5), T_MUS)
    if sid == 'run': return run17(t, 'many', p)
    if sid == 'gate': return door17(t, 1.0, True, p)
    if sid == 'inside': return cellar(t, p)
    if sid == 'back': return door17(t, .9, True, p) if t < T_TURN else run17(t, 'alone', p)
    if sid == 'listen': return door17(t, song_k(t), False, p)
    if sid == 'load': return run17(t, 'load', p, 1 - fade_in(t, T_STOP - .1, .15), S('n43'))
    if sid == 'white': return white17(t, T_WHITE, p)
    if sid == 'crane': return crane17(t, 'glow', T_WM, p)
    if sid == 'tvgen': return tvset(t, 'news16', push=p)
    if sid == 'phone': return redphone(t, 0, fade_in(t, T_PHONE + .1, .5), p)
    if sid == 'grey': return ash17(t, 'far', T_SONG2, p)
    if sid == 'ditch': return ash17(t, 'ditch', 0, p)
    if sid == 'twelve': return ash17(t, 'twelve', T_NOTH, p)
    if sid == 'dots': return dots17(t, T_871, p)
    if sid == 'lift': return crane17(t, 'truck', T_LIFT, p)
    if sid == 'gone': return crane17(t, 'gone', S('n53') - .1, p)


def song_k(t):
    """how loud the song is at the door: smaller, smaller, bigger again"""
    a, b, c_ = S('n42'), W_('n42', 'smaller', .58, 2), E('n42'); return float(np.interp(t, [a, b, b + .8, c_], [.75, .06, .06, .55]))


def render(t):
    sc = next((s for s in SCENES if s['t0'] <= t < s['t1']), SCENES[-1])
    if sc.get('card'):
        return render_card(t, sc)
    sid = sc['id']; c = sc['a']
    if sid in ART:
        fr = drawn(t, sid)
        if sid in ('rise', 'tracks2', 'load') or (sid == 'open' and W_('c0b', 'Because', .6) < t < S('c0d')):        # alarm: the edges breathe red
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



def trucki(fr, x, y, s, d=1):
    pg(fr, [(-40, 0), (14, 0), (14, -40), (-40, -40)], (240, 242, 244), x, y, s, d); pg(fr, [(16, 0), (40, 0), (40, -16), (32, -32), (16, -32)], (214, 218, 224), x, y, s, d); [ci(fr, q, 2, 8, (20, 22, 26), x, y, s, d) for q in (-24, 24)]; ci(fr, -13, -24, 9, (244, 150, 176), x, y, s, d); pg(fr, [(-20, -20), (-6, -20), (-13, -6)], (226, 170, 96), x, y, s, d)



def scene_fx(fr, glow, sid, t, c):
    BL, RD = (60, 130, 245), RED_
    def pt(p, txt, side='r', col=BL, sz=P - 2, a=1.0):
        x, y = scr(*p, c)
        if a > 0 and on_screen(x, y): pin(fr, x, y, txt, sz, side, color=col, alpha=a)
        return x, y
    def lab(p, txt, sz, col, a=.9):
        X, Y = scr(*p, c); on_screen(X, Y) and blit(fr, text_spr(txt, 'osw', sz, col, 700, stroke=3), X, Y, a, 'cm')
    if sid == 'south':
        u = .30 + .52 * ease((t - S('n1')) / 7); pth = way(c, SOUTH, u); cv2.polylines(fr, [pth.astype(np.int32)], False, AMBER, 6, cv2.LINE_AA); cv2.polylines(glow, [pth.astype(np.int32)], False, (120, 70, 20), 8); h = pth[-1]; k = ease((t - W_('n1', 'army', .72) + .5) / 3.0)
        for a_, b_ in ((MOSCOW, (34.6, 51.9)), (VORO, (36.4, 50.2)), (ROST, (37.4, 47.7))): k > 0 and bigarrow(fr, glow, np.array(scr(*a_, c)), np.array(scr(*b_, c)), k, RD, 12)
        pulse(fr, h[0], h[1] - 20, t, RD, 130, 3); trucki(fr, h[0], h[1] - 8, 1.65, 1); pt(FOR1, 'THE TRAIN', 't', RD, P - 2); pt(MOSCOW, 'MOSCOW', 't', RD, P + 2); lab((33.6, 43.4) if not V else (31.9, 45.2), 'BLACK SEA', 50, (150, 190, 240))
    if sid == 'reason':
        x, y = scr(28.7, 47.2, c); lab((28.5, 47.35), 'MOLDOVA', 56 if not V else 62, (255, 240, 200), 1); pulse(fr, x, y, t, GOLD, 170, 3); k = ease((t - S('n5') - .6) / 4.0)
        for a_, b_ in (((36.5, 49.8), (30.8, 47.9)), ((36.2, 46.8), (30.7, 46.9)), ((33.5, 45.2), (30.4, 46.1))): bigarrow(fr, glow, np.array(scr(*a_, c)), np.array(scr(*b_, c)), k, RD, 14)
    if sid in ('bess', 'bess2'):
        geoline(fr, glow, c, DNI, (120, 180, 240), 4); geoline(fr, glow, c, PRU, (120, 180, 240), 4); lab((25.2, 45.9) if not V else (26.4, 45.9), 'ROMANIA', 60, (255, 236, 190)); a = fade_in(t, W_('n6', 'Bessarabia', .62) - .3, .4) if sid == 'bess' else 1; a > 0 and lab((28.55, 47.05), 'BESSARABIA', 44, (255, 255, 255), a); lab((31.3, 48.6) if not V else (30.4, 48.7), 'SOVIET UNION', 50, (255, 170, 160))
        if sid == 'bess2':
            k = ease((t - T_CROSS) / 2.6); [bigarrow(fr, glow, np.array(scr(*a_, c)), np.array(scr(*b_, c)), k, RD, 14) for a_, b_ in (((30.2, 48.5), (28.4, 47.75)), ((30.7, 47.4), (28.7, 47.0)), ((31.0, 46.3), (29.0, 46.1)), ((28.4, 49.2), (26.5, 48.35)))]; pt((26.26, 48.15), 'HERȚA', 'l' if not V else 't', GOLD, P + 2, fade_in(t, W_('n9', 'Her', .35) - .2, .3))
    if sid in ('pencil', 'herta'):
        kmp = c[2] and abs(scr(26.4, 48.0, c)[1] - scr(26.4, 48.0 + 1 / 111.0, c)[1]); th = ease((t - T_THICK) / 1.2) if sid == 'pencil' else 1.0; w = max(4, int((1.2 + 10.0 * th) * kmp)); u = ease((t - T_PEN) / 2.4) if sid == 'pencil' else 1.0; pth = way(c, PENCIL, u, 260).astype(np.int32); ov = fr.copy(); cv2.polylines(ov, [pth], False, (214, 40, 34), w, cv2.LINE_AA); r = art('pn', lambda: (np.random.default_rng(3).random((H, W, 1)) * .5 + .62).astype(np.float32)); m = (np.abs(ov.astype(np.int16) - fr.astype(np.int16)).max(2) > 4)[..., None]; fr[:] = np.where(m, (fr * .30 + ov * .70 * r).clip(0, 255), fr).astype(np.uint8)
        lab((25.8, 47.55) if sid == 'pencil' else (26.02, 47.97), 'ROMANIA', 54, (255, 236, 190)); lab((26.6, 48.55) if sid == 'pencil' else (26.40, 48.31), 'SOVIET UNION', 44, (255, 170, 160))
        if sid == 'pencil':
            if u < .999: x, y = pth[-1]; li(fr, (0, 0), (16, -34), (240, 214, 170), 12, x, y, 2.0); li(fr, (16, -34), (110, -230), (196, 40, 36), 30, x, y, 1.6); li(fr, (110, -230), (118, -246), (60, 60, 66), 30, x, y, 1.6)
            if th > .6: p0, p1 = np.array(scr(26.72, 48.20, c)), None; q = np.array(scr(26.72, 48.20 - 5.6 / 111, c)); q2 = np.array(scr(26.72, 48.20 + 5.6 / 111, c)); cv2.line(fr, tuple(q.astype(int)), tuple(q2.astype(int)), WHT, 5, cv2.LINE_AA); [cv2.line(fr, (int(z[0] - 16), int(z[1])), (int(z[0] + 16), int(z[1])), WHT, 5, cv2.LINE_AA) for z in (q, q2)]; pill(fr, '10 KM', q2[0] + 30, q2[1] - 30, P + 8, (20, 10, 0), (240, 170, 70), fade_in(t, T_THICK + .7, .3), 'lm')
        else:
            x, y = pt((26.26, 48.15), 'HERȚA', 't', GOLD, P + 8); pulse(fr, x, y, t, GOLD, 110, 3); k = ease((t - T_TANKS) / 2.2)
            if k > 0: [tank(fr, x + (560 - 340 * k + 150 * i) * (1 if not V else .62), y - (150 - 90 * k - 26 * i) * (1 if not V else .8), 1.0 if not V else .8, -1, (120, 60, 52)) for i in range(3)]
    if sid in ('dn92', 'river', 'bridges', 'strip'): geoline(fr, glow, c, DNI, (120, 190, 255), 6 if sid != 'river' else 10)
    if sid == 'attack':
        x, y = scr(*CHIS, c); X, Y = scr(*CRIM, c); geoline(fr, glow, c, DNI, (120, 190, 255), 4, .3)
        for i in range(4):
            u = (t - T_HIT - .35 * i) / 1.9
            if 0 < u < 1: pth = bez(np.array((X, Y)), np.array((x + 14 * i - 20, y + 9 * (i % 2))), -.10 - .03 * i, 80); m = int(79 * u); cv2.polylines(fr, [pth[max(0, m - 26):m + 1].astype(np.int32)], False, (255, 150, 90), 4, cv2.LINE_AA); dot(fr, glow, *pth[m], 7, (255, 230, 190), 1.4)
            if 1 <= u < 6: draw_blast(fr, glow, x + 14 * i - 20, y + 9 * (i % 2), (u - 1) * 1.9, 30)
        pt(CHIS, 'CHIȘINĂU', 'l' if not V else 'l', BL, P + 4); tx, ty = scr(*TIRA, c); a = fade_in(t, T_PLANES + .4, .3); a > 0 and pt(TIRA, 'TIRASPOL', 'r', RD, P + 4, a); pt(CRIM, 'CRIMEA', 'b', RD, P)
        for i in range(6):
            u = ((t - T_PLANES) / 3.4 - .16 * i)
            if u > 0: u = min(u, 1) if u < 1 else 1; sx, sy = X + 40, Y - 60; xx, yy = sx + (tx - sx) * u, sy + (ty - sy) * u - 90 * math.sin(u * math.pi); u < 1 and _planeR(fr, xx, yy, 1.05 - .25 * u, (214, 220, 228), math.atan2(ty - sy, tx - sx) + math.pi / 2)
        lab((31.4, 45.4) if not V else (30.9, 45.3), 'BLACK SEA', 48, (150, 190, 240))
    if sid == 'call':
        q0 = scr(*BRUX, c); q1 = scr(*WASH, c) if not V else (150, 1130); pt(BRUX, 'BRUSSELS', 't', BL, P + 2); u = ease((t - S('n13') - .5) / 1.6); pth = bez(np.array(q0), np.array(q1), .18, 80); m = max(2, int(79 * u)); no = t > W_('n13', 'sorry', .75) - .2; col = RD if no else GOLD; dashed(fr, [tuple(v) for v in pth[:m:2]], col, 5, 8); a = fade_in(t, S('n13') + 1.6, .3)
        if not V: pt(WASH, 'WASHINGTON', 'b', BL, P + 2, a)
        elif a > .15: cv2.circle(fr, (150, 1130), 70, mul((24, 34, 56), a), -1, cv2.LINE_AA); cv2.circle(fr, (150, 1130), 70, mul(col, a), 5, cv2.LINE_AA); fl = art('flW', lambda: np.dstack([cv2.resize(np.asarray(Image.open(os.path.join(A, 'flags', 'us.png')).convert('RGB')), (92, 58)), np.full((58, 92), 255, np.uint8)])); blit(fr, fl, 150, 1130, a, 'cm'); blit(fr, text_spr('WASHINGTON', 'osw', 36, (255, 255, 255), 700, stroke=3), 150, 1006, a, 'ct')
        (u > .9 and not no) and pulse(fr, *q1, t, GOLD, 130, 3); b = fade_in(t, W_('n13', 'ships', .85) - .4, .4); sx, sy = scr(131, 21, c) if not V else (900, 1130)
        if b > .1: [shipicon(fr, sx + (i % 3 - 1) * 58, sy + (i // 3) * 44 - 20, 17, mul((190, 210, 240), b)) for i in range(6)]; pulse(fr, sx, sy, t, BL, 150, 3); blit(fr, text_spr('THE AMERICAN FLEET', 'osw', 38 if not V else 34, (255, 255, 255), 700, stroke=3), sx, sy - 100, b, 'cm')
    if sid == 'vote21':
        for i, k in enumerate(VORD):
            a = fade_in(t, vote_t(i), .2); x, y = scr(*CAP[k], c)
            if a > 0 and on_screen(x, y): dot(fr, glow, x, y, 9, (150, 240, 175), 1.4); q = t - vote_t(i); q < .7 and cv2.circle(fr, (int(x), int(y)), int(12 + 60 * q), mul((150, 240, 175), 1 - q / .7), 3, cv2.LINE_AA)
    if sid == 'dn92':
        a = fade_in(t, W_('n15', 'breaks', .6) - .3, .4); lab((28.45, 47.15), 'MOLDOVA', 52, (255, 240, 200)); a > 0 and pt(TIRA, 'TRANSNISTRIA', 'r' if not V else 'b', RD, P + 4, a); lab((29.05, 48.32), 'THE RIVER DNIESTER', 34, (150, 200, 255), .9)
        if a > 0: pulse(fr, *scr(29.48, 46.83, c), t, RD, 120, 3)
    if sid == 'river':
        x, y = scr(*TIRA, c); q = scr(29.02, 46.97, c); k = ease((t - S('n18') - .6) / 3.4); pt(CHIS, 'CHIȘINĂU', 't', BL, P + 6); pt(TIRA, 'TIRASPOL', 'b', RD, P + 6); e = np.array(scr(29.27, 46.93, c)); k > 0 and bigarrow(fr, glow, np.array((x, y)), e, k, RD, 22); pill(fr, '9,000', x + (10 if not V else -30), y - 66, P + 12, (255, 255, 255), (150, 20, 20), 1, 'cm'); b = fade_in(t, W_('n18', 'Between', .42), .4)
        if b > .1: bx, by = scr(29.12, 46.965, c); w = 74 if not V else 62; cv2.rectangle(fr, (int(bx - w), int(by - 44)), (int(bx + w), int(by + 44)), (26, 60, 130), -1); cv2.rectangle(fr, (int(bx - w), int(by - 44)), (int(bx + w), int(by + 44)), (140, 190, 255), 5, cv2.LINE_AA); cv2.line(fr, (int(bx - w), int(by - 44)), (int(bx + w), int(by + 44)), (140, 190, 255), 4, cv2.LINE_AA); cv2.line(fr, (int(bx - w), int(by + 44)), (int(bx + w), int(by - 44)), (140, 190, 255), 4, cv2.LINE_AA); pill(fr, '4,000', bx, by + 84, P + 12, (255, 255, 255), (30, 75, 170), b, 'cm')
    if sid == 'bridges':
        r = np.random.default_rng(3)
        for i in range(90): u = ((t - T_BRID) * .34 + i / 90) % 1; b = BRIDG[i % 6]; x, y = scr(*b, c); sx, sy = x - (560 + 200 * r.random()) * (1 if not V else .8), y + (r.random() - .5) * 420; xx, yy = sx + (x - sx) * u, sy + (y - sy) * u; ci(fr, 0, 0, 4, (150, 200, 255), xx, yy); cv2.circle(glow, (int(xx), int(yy)), 8, (40, 80, 140), -1)
        for i, b in enumerate(BRIDG):
            x, y = scr(*b, c); k = t - (T_BRID + .5 + .42 * i); cv2.rectangle(fr, (int(x - 26), int(y - 7)), (int(x + 26), int(y + 7)), (230, 226, 210) if k < 0 else (90, 86, 80), -1); k > 0 and (draw_blast(fr, glow, x, y, k, 20), x_mark(fr, x, y, 24))
        pt(CHIS, 'CHIȘINĂU', 'b', BL, P + 2); pt(TIRA, 'TIRASPOL', 'r' if not V else 'b', RD, P + 2)
    if sid == 'strip':
        ps = scr_polys({'XTN'}, c); w = .5 + .5 * math.sin(t * 4); cv2.polylines(fr, ps, True, (255, 110, 90), 4 + int(3 * w), cv2.LINE_AA); cv2.polylines(glow, ps, True, (150, 40, 30), 8); [x_mark(fr, *scr(*b, c), 20) for b in BRIDG]; pt(TIRA, '9,000 ALONE', 'r' if not V else 'b', RD, P + 6); pt(CHIS, 'CHIȘINĂU', 'b', BL, P)
    if sid == 'range':
        x, y = pt(CRIM, 'THE MISSILE', 'b', RD, P + 6); q = pt(FIELD, "HANNA'S BRIGADE", 't' if not V else 't', BL, P + 6); pulse(fr, x, y, t, RD, 130, 3); pulse(fr, *q, t, BL, 100, 2); pth = bez(np.array((x, y)), np.array(q), -.22, 60); u = ease((t - T_HAN - .2) / 1.8); m = max(2, int(59 * u)); dashed(fr, [tuple(v) for v in pth[:m:2]], RD, 6, 9); lab((31.2, 45.4) if not V else (30.7, 45.2), 'BLACK SEA', 48, (150, 190, 240))
    if sid == 'sea2':
        a = fade_in(t, S('n50') + .3, .3); b = fade_in(t, S('n50') + 1.6, .3); p1 = (30.45, 44.25)
        if a > 0: x, y = pt(p1, '2031 · 03:12', 'r' if not V else 'b', AMBER, P + 6, a); pulse(fr, x, y, t, AMBER, 170, 3)
        if b > 0: x, y = pt(FIELD, '2036 · 03:12', 'r' if not V else 't', RD, P + 6, b); pulse(fr, x, y, t, RD, 170, 3)
        pt(CONS, 'CONSTANȚA', 'l' if not V else 'l', BL, P)
    if sid == 'keys' and not V: pt(LUXB, 'LUXEMBOURG', 'b', BL, P)
    if sid == 'poll': pt(MOSCOW, 'MOSCOW', 't', RD, P); x, y = pt(FIELD, 'MOLDOVA', 'b', RD, P); pulse(fr, x, y, t, RD, 170, 3)
