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


# ---- parts of countries: Western Australia, Quebec, Alberta, the counties of Hungary
def _adm(fn, want):
    o = {}
    for f in json.load(open(os.path.join(A, fn)))['features']:
        n = f['properties']['name']
        if want(f['properties']):
            g = shape(f['geometry']); o[n] = o.get(n, []) + [np.c_[merc(np.asarray(p.exterior.coords)[:, 0], np.asarray(p.exterior.coords)[:, 1])] for p in getattr(g, 'geoms', [g]) if p.area > 0.002]
    return o


ADM = _adm('adm1_50.geojson', lambda p: p['name'] in ('Western Australia', 'Alberta') or p['name'].startswith('Qu\u00e9bec')); ADM['Quebec'] = ADM.pop('Qu\u00e9bec')
HUC = _adm('hun_adm1.geojson', lambda p: True)
AUSS = _adm('adm1_50.geojson', lambda p: p['adm0_a3'] in ('AUS', 'CAN'))


def scr_arr(arrs, c):
    return [np.round(np.c_[(q[:, 0] - c[0]) * c[2] + W / 2, (q[:, 1] - c[1]) * c[2] + H * FY]).astype(np.int32) for q in arrs]


def fill_arr(fr, glow, arrs, c, col, a, edge=2):
    ps = scr_arr(arrs, c); ov = fr.copy(); cv2.fillPoly(ov, ps, col, cv2.LINE_AA); cv2.addWeighted(ov, a, fr, 1 - a, 0, fr)
    if edge: cv2.polylines(fr, ps, True, col, edge, cv2.LINE_AA); cv2.polylines(glow, ps, True, tuple(int(v * .45) for v in col), edge + 1, cv2.LINE_AA)
# ------------------------------------------------------------------ frame
FACTOR = {'seven': 0.55, 'article': 0.30, 'waus': 0.8, 'voyage': 0.5, 'base': 0.30, 'ukr94': 0.40, 'bud94': 0.16, 'moldova': 0.45, 'mcount': 0.30, 'next': 0.40, 'convoy': 0.24, 'quebec': 0.55, 'clear': 0.45, 'alberta': 0.5, 'count': 0.10, 'moscow': 0.40, 'poll': 0.45}
FEDS = ('seven', 'article', 'base', 'next', 'convoy', 'count', 'moscow', 'poll')
REALS = ('waus', 'voyage', 'ukr94', 'bud94', 'moldova', 'mbox', 'mcount', 'quebec', 'clear', 'alberta')


def fills_for(t, sid):
    HU = {'HUN'}
    if sid == 'seven': return [(FED, BLUE, 0.30), ({'RUS'}, REDC, 0.26)]
    if sid in ('article', 'base', 'convoy'): return [(FED - HU, BLUE, 0.20), (HU, LEAV, 0.20)]
    if sid == 'waus': return [({'AUS'}, (70, 110, 90), 0.35)]
    if sid == 'voyage': return [({'AUS'}, (70, 110, 90), 0.35), ({'GBR'}, REDC, 0.50 + 0.2 * fade_in(t, T_LET, 0.4))]
    if sid == 'ukr94': return [({'UKR'}, GOLD, 0.26), ({'RUS'}, REDC, 0.26)]
    if sid == 'bud94': return [(HU, LEAV, 0.10)]
    if sid == 'moldova': return [({'MDA'}, STAY, 0.55), ({'RUS'}, REDC, 0.30)]
    if sid == 'mcount': return [({'MDA'}, STAY, 0.30)]
    if sid == 'next': return [({'MDA'}, STAY, 0.45 * (1 - fade_in(t, W_('n26', 'another', 0.45), 0.6))), (HU, LEAV, 0.42 * fade_in(t, W_('n26', 'another', 0.45), 0.6))]
    if sid in ('quebec', 'clear', 'alberta'): return [({'CAN'}, REDC, 0.20)]
    if sid == 'count': return [(FED - HU, BLUE, 0.14)]
    if sid == 'moscow': return [(FED - HU, BLUE, 0.26), ({'RUS'}, REDC, 0.36), (HU, LEAV, 0.42)]
    if sid == 'poll': return [(FED - HU, BLUE, 0.28), ({'RUS'}, REDC, 0.28), (HU, LEAV if int(t * 1.2) % 2 else BLUE, 0.50)]
    return []


def pushk(t, sid):
    o = next(s for s in SCENES if s['id'] == sid); return ease(min(1, max(0, (t - o['t0']) / (o['t1'] - o['t0']))))


def drawn(t, sid):
    p = pushk(t, sid)
    if sid == 'open': return stairs(t, ease((t - W_('c0b', 'opens', 0.45)) / 0.8), p)
    if sid == 'ride': return street(t, day=True, push=p)
    if sid == 'pill': return desk(t, 'pill', t - T_PILL, p)
    if sid == 'night': return street(t, push=p)
    if sid == 'doors': return doors(t, S('n18') - 0.1, p)
    if sid == 'kitchen': return kitchen(t, ease((t - W_('n20', 'wash', 0.75)) / 2.0), p)
    if sid == 'mbox': return ballot(t, 0.35 + 0.35 * p, 'md', p)
    if sid == 'bridge': return bridge(t, T_STOP - 2.2, T_OPENT, p)
    if sid == 'day': return street(t, True, True, True, False, p) if t < W_('n41', 'One', 0.38) else ballot(t, 0.55 + 0.35 * p, 'hu', p, True)
    if sid == 'river': return river(t, 1, 1, 1 - 0.6 * fade_in(t, W_('n44', 'other', 0.45), 1.2), push=p)
    if sid == 'stairs': return stairs(t, ease((t - T_ENV) / 0.8), p)
    if sid == 'photos': return photos(t, T_MID - 0.2, p, fade_in(t, W_('n50', 'found', 0.25), 0.5))
    if sid == 'boat': return desk(t, 'boat', t - T_BOAT, p)
    if sid == 'river2': return river(t, 1, 1, 0, fade_in(t, S('n53'), 0.8), ease((t - T_GM) / max(1.5, S('gm2') - T_GM + 0.4)), p)
    if sid == 'swans': return swans(t, t - T_BALLET + 0.3, p)


def render(t):
    sc = next((s for s in SCENES if s['t0'] <= t < s['t1']), SCENES[-1])
    if sc.get('card'):
        return render_card(t, sc)
    sid = sc['id']; c = sc['a']
    if sid in ART:
        fr = drawn(t, sid)
        if sid == 'photos' and t < S('n50'):                          # alarm: the edges breathe red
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
        fr = (np.clip(fr.astype(np.float32) / 255 + L, 0, 1) * 255).astype(np.uint8)
        cv2.polylines(fr, scr_polys(ALL, c), True, BORDER, 1, cv2.LINE_AA)
        glow = np.zeros_like(fr)
        if sid in FEDS:                                              # the border of the Federation
            ps = scr_polys(FED, c)
            cv2.polylines(fr, ps, True, (130, 175, 255), 2, cv2.LINE_AA); cv2.polylines(glow, ps, True, (48, 88, 184), 3, cv2.LINE_AA)
        scene_fx(fr, glow, sid, t, c)
        fr = cv2.add(fr, cv2.GaussianBlur(glow, (0, 0), 9 if V else 8))
        fr = rotate(fr, scene_angle(sc, t))
    dim = {'mcount': 0.15, 'clear': 0.25}.get(sid, 0.0)
    if dim > 0: fr = (fr.astype(np.float32) * (1 - dim)).astype(np.uint8)
    if sid in REALS:                                                 # real history: slightly desaturated
        g = fr.mean(2, keepdims=True); fr = (fr.astype(np.float32) * 0.70 + g * np.array([1.06, 1.0, 0.90], np.float32) * 0.30).clip(0, 255).astype(np.uint8)
    fr = (fr.astype(np.float32) * VIG).astype(np.uint8)
    overlays(fr, t, sid, c)
    return fr


UA_D = [(24.7, 49.2), (30.9, 48.1), (32.1, 46.9), (26.9, 49.4), (34.6, 48.5), (28.6, 50.3), (33.4, 49.6)]                      # schematic depots
TRAINS = [((26.9, 49.4), (39.0, 53.2)), ((30.9, 48.1), (44.6, 51.5)), ((34.6, 48.5), (47.5, 54.0)), ((28.6, 50.3), (36.2, 55.5))]
MD_P = [(27.9, 47.75), (28.3, 47.2), (28.86, 47.01), (28.2, 46.3), (28.8, 46.0), (27.3, 48.1), (29.2, 46.9), (28.6, 46.6), (29.6, 46.85)]
ORDER = ['Szabolcs-Szatmár-Bereg', 'Békés', 'Nógrád', 'Heves', 'Jász-Nagykun-Szolnok', 'Hajdú-Bihar', 'Borsod-Abaúj-Zemplén', 'Somogy', 'Tolna', 'Bács-Kiskun', 'Zala', 'Fejér', 'Baranya', 'Komárom-Esztergom', 'Vas', 'Veszprém', 'Csongrád', 'Gyor-Moson-Sopron', 'Pest', 'Budapest']
STAYC = ('Budapest', 'Pest', 'Gyor-Moson-Sopron', 'Csongrád', 'Veszprém', 'Vas', 'Komárom-Esztergom')


def leave_pct(t):
    """the count of 15 June 2036 (invented)"""
    a, b, c_, d = S('n42') + 0.3, W_('n42', 'ten', 0.45), W_('n42', 'cities', 0.68), W_('n42', 'eleven', 0.80)
    return float(np.interp(t, [a, a + 1.2, b, b + 0.8, c_, d + 0.8, S('n43'), T_LAST, T_LAST + 0.4], [54.1, 53.0, 52.7, 52.0, 51.4, 50.0, 49.99, 49.99, 50.03]))


def scene_fx(fr, glow, sid, t, c):
    BL, RD = (60, 130, 245), RED_
    def pt(p, txt, side='r', col=BL, sz=P - 2, a=1.0):
        x, y = scr(*p, c)
        if a > 0 and on_screen(x, y): pin(fr, x, y, txt, sz, side, color=col, alpha=a)
        return x, y
    if sid == 'seven':
        for i, k in enumerate(SEVN):
            a = fade_in(t, W_('n1', 'Seven', 0.72) - 0.2 + (0.13 * i if k != 'HUN' else W_('n1', 'Hungary', 0.88) - W_('n1', 'Seven', 0.72)), 0.25)
            if a <= 0: continue
            ov = fr.copy(); cv2.fillPoly(ov, scr_polys({k}, c), LEAV, cv2.LINE_AA); q = (0.42 if k != 'HUN' else 0.80) * a; cv2.addWeighted(ov, q, fr, 1 - q, 0, fr); x, y = scr(*CAP[k], c)
            if k != 'HUN': blit(fr, text_spr('NO', 'osw', 34 if V else 30, (255, 255, 255), 700, stroke=3), x, y, a, 'cm')
            else: pin(fr, x, y, 'HUNGARY', P + 6, 'r', color=LEAV, alpha=a); pulse(fr, x, y, t, LEAV, 90, 2)
        for i, k in enumerate(sorted(FED)): a = fade_in(t, W_('n1', 'Twenty-one', 0.52) - 0.2 + 0.05 * i, 0.2); x, y = scr(*CAP[k], c); a > 0 and k not in SEVN and dot(fr, glow, x, y, 6, tuple(int(v * a) for v in EUC), 0.8)
    if sid in ('article', 'base'):
        pt(BUDA, 'BUDAPEST', 't', LEAV, P)
        if sid == 'base':
            a = fade_in(t, W_('n10', 'bunker', 0.70) - 0.3, 0.4); x, y = pt(BASE, 'AIR BASE (INVENTED BUNKER)', 'r' if not V else 'b', RD, P - 2, a)
            for i in range(4): k = fade_in(t, W_('n10', 'Four', 0.42) + 0.18 * i, 0.25); xx, yy = x + (i - 1.5) * 44, y - 54; k > 0 and (cv2.circle(fr, (int(xx), int(yy)), 15, tuple(int(v * k) for v in GOLD), -1, cv2.LINE_AA), cv2.circle(glow, (int(xx), int(yy)), 26, tuple(int(v * .4 * k) for v in GOLD), -1), blit(fr, text_spr(str(i + 1), 'osw', 22, (20, 16, 6), 700), xx, yy, k, 'cm'))
            if t > S('n11'): pulse(fr, x, y - 54, t, GOLD, 130, 3)
    if sid == 'waus':
        for n, q in AUSS.items(): cv2.polylines(fr, scr_arr(q, c), True, (110, 124, 140), 1, cv2.LINE_AA)
        a = fade_in(t, W_('n6', 'Western', 0.42), 0.5); go = fade_in(t, W_('n6', 'go', 0.95) - 0.2, 0.4)
        if a > 0: fill_arr(fr, glow, ADM['Western Australia'], c, LEAV, 0.30 * a + 0.30 * go, 3)
        pt(PERTH, 'PERTH', 'l' if not V else 'b', LEAV, P, a); pt(CANB, 'CANBERRA', 'b', WHT, P - 4)
    if sid == 'voyage':
        fill_arr(fr, glow, ADM['Western Australia'], c, LEAV, 0.42, 2); pt(PERTH, 'PERTH', 'b', LEAV, P); pt(LOND, 'LONDON', 't' if V else 'l', RD, P); u = ease((t - S('n7') - 0.2) / 6.0); way = [PERTH, (92, -10), (70, 8), (50, 13.0), (42.5, 13.0), (33.5, 28), (32.5, 31.8), (14, 35.5), (-5.6, 35.9), (-10.5, 43), LOND]; q = np.array([scr(*p, c) for p in way], float); d_ = np.r_[0, np.cumsum(np.hypot(*(q[1:] - q[:-1]).T))]; s_ = np.linspace(0, d_[-1], 160); pth = np.c_[np.interp(s_, d_, q[:, 0]), np.interp(s_, d_, q[:, 1])]; m = max(2, int(159 * u)); dashed(fr, [tuple(p) for p in pth[:m:2]], GOLD, 4, 9); dot(fr, glow, *pth[m - 1], 9, GOLD, 1.0)
        if u < 1: shipicon(fr, pth[m - 1][0], pth[m - 1][1] - 26, 20, WHT, -1)
    if sid == 'ukr94':
        pt(KYIV, 'KYIV', 't', GOLD, P); pt(MOSCOW, 'MOSCOW', 'r', RD, P); left = fade_in(t, W_('n13', 'gave', 0.18), 0.5); gone = fade_in(t, W_('n13', 'reached', 0.85), 0.6)
        for i, p in enumerate(UA_D):
            k = fade_in(t, W_('n12', 'nineteen', 0.50) + 0.1 * i, 0.2) * (1 - gone); x, y = scr(*p, c); k > 0 and (dot(fr, glow, x, y, 11, tuple(int(v * k) for v in GOLD), 1.0), pulse(fr, x, y, t + i, tuple(int(v * k) for v in GOLD), 46, 1))
        if left > 0:
            u = np.clip((t - W_('n13', 'last', 0.68)) / 3.4, 0, 1)
            for i, (a, b) in enumerate(TRAINS): track(fr, glow, c, a, b, 0.25 + 0.75 * ease(u - 0.06 * i) if u > 0 else 0.25 * left, GOLD, 0.05, 4, 9)
    if sid == 'bud94': x, y = pt(BUDA, 'BUDAPEST', 'b' if V else 'l', LEAV, P + 4); t > W_('n14', 'Budapest', 0.92) - 0.2 and t < S('n15') and pulse(fr, x, y, t, GOLD, 160, 3)
    if sid == 'moldova':
        pt(MOSCOW, 'MOSCOW', 't', RD, P); pt(CHIS, 'MOLDOVA', 'l' if not V else 'b', STAY, P); T0 = W_('n22', 'thirty-nine', 0.22)
        if t > T0:
            for i, p in enumerate(MD_P):
                pth = bez(scr(*MOSCOW, c), scr(*p, c), 0.10 + 0.035 * (i % 5) * (1 if i % 2 else -1), 60); a = fade_in(t, T0 + 0.12 * i, 0.4); cv2.polylines(fr, [pth.astype(np.int32)], False, tuple(int(v * .55 * a) for v in GOLD), 2, cv2.LINE_AA)
                for j in range(3): q = ((t - T0) * 0.42 + j / 3 + i * 0.11) % 1; x, y = pth[int(59 * q)]; a > 0.5 and dot(fr, glow, x, y, 6, GOLD, 1.0)
    if sid == 'mcount':
        pt(CHIS, 'CHIȘINĂU', 'l' if not V else 'b', STAY, P); T0 = W_('n24', 'abroad', 0.42) - 0.4
        if S('n24') < t < S('n25'):
            for i in range(16): a = i * math.tau / 16; q = np.clip((t - T0 - 0.05 * i) / 1.5, 0, 1); x, y = scr(*CHIS, c); r = 760 * (1 - ease(q)); 0 < q < 1 and dot(fr, glow, x + r * math.cos(a), y + r * math.sin(a) * .7, 7, EUC, 1.0)
    if sid == 'next': pt(BUDA, 'HUNGARY', 't', LEAV, P + 4, fade_in(t, W_('n26', 'another', 0.45), 0.4)); pt(CHIS, 'MOLDOVA', 'b', STAY, P)
    if sid == 'convoy':
        pt(BASE, 'AIR BASE', 'r' if not V else 'b', RD, P); pt(BUDA, 'BUDAPEST', 't', LEAV, P - 4); pt(BRDG, 'BRIDGE OVER THE DANUBE', 't' if not V else 'b', WHT, P - 4, fade_in(t, S('n28'), 0.4)); q = np.array([scr(*p, c) for p in (BASE, (19.45, 46.86), (19.2, 46.87), BRDG, (18.4, 46.6), (17.6, 46.45), (16.8, 46.45), SLO)], float); d_ = np.r_[0, np.cumsum(np.hypot(*(q[1:] - q[:-1]).T))]; lb = d_[3]; at = lambda s: (np.interp(s, d_, q[:, 0]), np.interp(s, d_, q[:, 1])); dashed(fr, [at(s) for s in np.linspace(0, d_[-1], 40)], (150, 160, 178), 3, 8); u = lb * (0.02 + 0.90 * ease((t - S('n27') - 0.5) / (S('n30') - S('n27'))))
        for i in range(12): s = u - i * 13; x, y = at(max(0, s)); s > 0 and (cv2.circle(fr, (int(x), int(y)), 6, GOLD if i == 0 else (222, 228, 236), -1, cv2.LINE_AA), cv2.circle(glow, (int(x), int(y)), 12, (120, 100, 50), -1))
        k = (t - T_MSG) / 1.3
        if k > 0:                                                    # every phone in the country lights up
            r = np.random.default_rng(29); x0, y0 = at(u); ps = scr_polys({'HUN'}, c); big = max(ps, key=cv2.contourArea); bx, by, bw, bh = cv2.boundingRect(big); n = 0
            while n < 420:
                x, y = bx + bw * r.random(), by + bh * r.random(); z = r.random()
                if cv2.pointPolygonTest(big.astype(np.float32), (x, y), False) < 0: continue
                n += 1; d = np.hypot(x - x0, y - y0) / max(bw, 1); a = min(1, max(0, (k - d * 1.4) * 4)); a > 0 and on_screen(x, y) and (cv2.rectangle(fr, (int(x) - 4, int(y) - 7), (int(x) + 4, int(y) + 7), tuple(int(v * a * (.6 + .4 * z)) for v in (255, 236, 190)), -1), cv2.circle(glow, (int(x), int(y)), 12, tuple(int(v * a * .30) for v in (255, 170, 80)), -1))
            if k < 3: cv2.circle(fr, (int(x0), int(y0)), int(bw * k * .7), tuple(int(v * max(0, 1 - k / 3)) for v in (255, 150, 90)), 4, cv2.LINE_AA)
    if sid in ('quebec', 'clear', 'alberta'):
        for n, q in AUSS.items(): cv2.polylines(fr, scr_arr(q, c), True, (120, 128, 146), 1, cv2.LINE_AA)
        if sid != 'alberta': fill_arr(fr, glow, ADM['Quebec'], c, EUC, 0.34, 3)
        if sid == 'quebec': pt(QUEB, 'QUEBEC', 'r' if not V else 'b', EUC, P); pt(OTTA, 'OTTAWA', 'l' if not V else 'b', WHT, P - 6)
        if sid == 'alberta': fill_arr(fr, glow, ADM['Alberta'], c, LEAV, 0.36, 3); pt(EDMO, 'ALBERTA', 'l' if not V else 'b', LEAV, P)
    if sid == 'count':
        T1, T2 = S('n42') + 0.2, W_('n42', 'eleven', 0.80); n = len(ORDER); alln = [k for k in HUC if k not in ORDER]
        ps = scr_polys({'HUN'}, c); ov = fr.copy(); cv2.fillPoly(ov, ps, (40, 46, 60), cv2.LINE_AA); cv2.addWeighted(ov, 0.8, fr, 0.2, 0, fr)
        for i, k in enumerate(ORDER):
            a = fade_in(t, T1 + (T2 - T1) * (i / n) ** 0.9, 0.35)
            if a > 0: fill_arr(fr, glow, HUC[k], c, STAY if k in STAYC else LEAV, 0.62 * a, 0)
        for k in alln:                                               # the big towns come last
            a = fade_in(t, W_('n42', 'cities', 0.68) + 0.05 * alln.index(k), 0.3); a > 0 and fill_arr(fr, glow, HUC[k], c, STAY if k not in ('Hódmezôvásárhely', 'Salgótarján', 'Békéscsaba', 'Dunaújváros') else LEAV, 0.75 * a, 0)
        for k, q in HUC.items(): cv2.polylines(fr, scr_arr(q, c), True, (14, 18, 26), 2, cv2.LINE_AA)
        x, y = scr(20.95, 48.05, c)
        if t > S('n43') - 0.1: pulse(fr, x, y, t, WHT, 110, 3); dot(fr, glow, x, y, 9, WHT if t < T_LAST else LEAV, 1.4); pin(fr, x, y, 'THE LAST VILLAGE', P, 't', color=RD, alpha=fade_in(t, S('n43'), 0.3))
        if t < S('n43'): pt(BUDA, 'BUDAPEST', 't', STAY, P - 2)
    if sid == 'moscow': x, y = pt(MOSCOW, 'MOSCOW', 'r' if not V else 't', RD, P + 4); pulse(fr, x, y, t, RD, 150, 3); pt(BUDA, 'BUDAPEST', 'b', LEAV, P)
    if sid == 'poll': pt(BUDA, 'BUDAPEST', 'b', LEAV, P); pt(LUXB, 'LUXEMBOURG', 't', EUC, P - 6)
