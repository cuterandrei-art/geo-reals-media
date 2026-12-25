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
FACTOR = {'rocket95': 0.45, 'foros': 0.40, 'world': 0.40, 'keys': 0.30, 'march': 0.35, 'viral': 0.30, 'road': 0.32, 'bases': 0.28, 'border': 0.25, 'poll': 0.45}
FEDS = ('world', 'keys', 'viral', 'bases', 'border', 'poll')
REALS = ('door53', 'table', 'cases', 'rocket95', 'foros', 'march', 'vault', 'c1917', 'repair', 'song')
USSR = {'RUS', 'UKR', 'BLR', 'MDA', 'EST', 'LVA', 'LTU', 'GEO', 'ARM', 'AZE', 'KAZ', 'UZB', 'TKM'}


def fills_for(t, sid):
    if sid == 'rocket95': return [({'NOR'}, BLUE, 0.28), ({'RUS'}, REDC, 0.26)]
    if sid == 'foros': return [(USSR, REDC, 0.22)]
    if sid == 'world': return [(FED, BLUE, 0.34), ({'RUS'}, REDC, 0.24 + 0.16 * math.sin(t * 4)), ({'USA', 'CHN'}, (90, 110, 140), 0.28)]
    if sid == 'keys': return [({'LUX'}, BLUE, 0.35)]
    if sid in ('march', 'road'): return [({'RUS'}, REDC, 0.12)]
    if sid in ('viral', 'bases'): return [({'RUS'}, REDC, 0.16), (FED, BLUE, 0.18)]
    if sid == 'border': return [({'RUS'}, REDC, 0.20), (FED, BLUE, 0.20)]
    if sid == 'poll': return [(FED, BLUE, 0.30), ({'RUS'}, REDC, 0.22 + 0.12 * math.sin(t * 3))]
    return []


def pushk(t, sid):
    o = next(s for s in SCENES if s['id'] == sid); return ease(min(1, max(0, (t - o['t0']) / (o['t1'] - o['t0']))))


BOOK = None


def book_lines(kind):
    if kind == 'page1': return [(T_WR - .2, '3:31', 'Выключить колокола', 'TURN OFF THE BELLS')]
    return [(S('n32') - 9, '3:31', 'Выключить колокола', 'TURN OFF THE BELLS'), (S('n32') - 9, '3:40', 'Скорая. Очень медленно', 'AMBULANCE. VERY SLOW'), (S('n32') - 9, '6:00', 'Тишина', 'SILENCE')]


def drawn(t, sid):
    p = pushk(t, sid)
    if sid == 'open':
        a = W_('c0b', 'opens', 0.45) - .25
        if t < S('c0a') - .1: return clockroom(t, push=p)
        if t < S('c0b') - .1: return tvset(t, 'ballet', push=p)
        if t < a: fr, gl = tower(t, 9 + 1 / 60); return _push(fin(fr, gl), p, .5)
        if t < S('c0c') - .1: return bookpage(t, [(a - 3, '3:31', 'Выключить колокола', 'TURN OFF THE BELLS'), (a - 3, '3:40', 'Скорая. Очень медленно', 'AMBULANCE. VERY SLOW')], p)
        return tvset(t, 'order', t - W_('c0c', 'signed', .5) + .2, p)
    if sid == 'call':
        lift = ease((t - S('n2') + .2) / .3); r_ = 1.0 if T_RING - .1 < t < S('n2') - .2 and ((t - T_RING) % 1.5) < .95 else 0.0; return clockroom(t, ring=r_, phone=lift, push=p)
    if sid == 'page1': return bookpage(t, book_lines(sid), p)
    if sid == 'ambul': return redsq(t, 'ambulance', p, T_AMB)
    if sid == 'morning': return redsq(t, 'morning', p)
    if sid == 'door53': return corridor(t, S('n6') + 1.5, T_KNOCK, p)
    if sid == 'table': return table53(t, T_BTN, T_DOOR, p)
    if sid == 'men': return bunker(t, None if t < S('n12') - .1 else 0 if t < S('n13') - .1 else 1 if t < S('n14') - .1 else 2, 0, p)
    if sid == 'dacha': return dacha(t, T_PHONE - .5, p)
    if sid == 'deal': return bunker(t, None, 0, p)
    if sid == 'cases': return cases(t, [W_('n18', 'president', .35) - .2, W_('n18', 'minister', .45) - .2, W_('n18', 'chief', .6) - .2], ease((t - T_OPENC + .3) / .9), p)
    if sid == 'phone':
        up = lambda k: ease((t - S(k) + .45) / .3) * (1 - ease((t - E(k) - .1) / .25)); l_ = max(up('ca1'), up('ca2'), up('ca3')); rg = 0.0
        for a, b in ((S('n23') + 3.0, S('ca1') - .5), (T_RING2, S('ca2') - .5), (T_RING3, S('ca3') - .5)):
            if a <= t < b and ((t - a) % 1.6) < 1.05: rg = 1.0
        return redphone(t, rg, l_, p)
    if sid == 'vault': return vault(t, p)
    if sid == 'news': return tvset(t, 'news' if t > S('n31') + 2.6 else 'ballet', push=p)
    if sid == 'book': return clockroom(t, tea=1, push=p) if t < W_('n32', 'opens', .25) - .1 else bookpage(t, book_lines('book'), p)
    if sid == 'order': return tvset(t, 'order', t - T_SAT + .5, p)
    if sid == 'soup': return clockroom(t, sonya=fade_in(t, W_('n34', 'Sonya', .55) - .2, .5), push=p) if t < S('so1') - .3 else bookpage(t, book_lines('book'), p, max(0, t - T_POST + .05)) if t > E('pv2') - .05 else clockroom(t, sonya=1, push=p)
    if sid == 'split3': return bunker(t, None, 1, p) if t < S('n36') - .1 else tvset(t, 'order', t - S('n36') + 3, p)
    if sid == 'c1917': return redsq(t, '1917', p, T_SHELL)
    if sid == 'repair': return clockroom(t, old=True, push=p, run=ease((t - W_('n38', 'pendulum', .7)) / 2))
    if sid == 'song': return bells(t, 0, p, song=True)
    if sid == 'square': return square(t, S('n41') - .5, 1e6, 1e7, push=p)
    if sid == 'near': return square(t, S('n42') - 9, 1e6, 1e7, near=True, push=p)
    if sid == 'bells': return bells(t, T_BELLS, p)
    if sid == 'quiet': return square(t, S('n44') - 20, T_CEASE - .3, T_FIRE, push=p)
    if sid == 'dust': return dust(t, S('n46') - .3, p)
    if sid == 'dawn': return redsq(t, 'dawn', p, W_('n47', 'general', .85) - 1.5)
    if sid == 'forest': return forest(t, T_OFF, p)


def render(t):
    sc = next((s for s in SCENES if s['t0'] <= t < s['t1']), SCENES[-1])
    if sc.get('card'):
        return render_card(t, sc)
    sid = sc['id']; c = sc['a']
    if sid in ART:
        fr = drawn(t, sid)
        if sid in ('near', 'square') or (sid == 'open' and t > S('c0c')):        # alarm: the edges breathe red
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
    dim = {'march': 0.10}.get(sid, 0.0)
    if dim > 0: fr = (fr.astype(np.float32) * (1 - dim)).astype(np.uint8)
    if sid in REALS:                                                 # real history: slightly desaturated
        g = fr.mean(2, keepdims=True); fr = (fr.astype(np.float32) * 0.70 + g * np.array([1.06, 1.0, 0.90], np.float32) * 0.30).clip(0, 255).astype(np.uint8)
    fr = (fr.astype(np.float32) * VIG).astype(np.uint8)
    overlays(fr, t, sid, c)
    return fr


CITY = [(37.6, 55.75, 9), (30.3, 59.9, 5), (39.7, 47.2, 3), (45.0, 53.2, 3), (50.1, 53.2, 3), (49.1, 55.8, 3), (56.0, 54.7, 2), (60.6, 56.8, 3), (65.5, 57.1, 1), (73.4, 55.0, 2), (82.9, 55.0, 3), (92.9, 56.0, 2), (104.3, 52.3, 2), (113.5, 52.0, 1), (127.5, 50.3, 1), (135.1, 48.5, 1), (131.9, 43.2, 2), (129.7, 62.0, 1), (40.5, 64.5, 1), (33.1, 68.9, 1), (39.2, 51.7, 2), (44.5, 48.7, 2), (39.0, 45.0, 3), (47.5, 42.9, 2), (56.2, 58.0, 2), (61.4, 55.2, 2), (86.1, 55.3, 1), (158.6, 53.0, 1), (142.7, 46.9, 1), (20.5, 54.7, 1)]


def way(c, pts, u, n=140):
    q = np.array([scr(*p, c) for p in pts], float); d_ = np.r_[0, np.cumsum(np.hypot(*(q[1:] - q[:-1]).T))]; s_ = np.linspace(0, d_[-1] * min(1, max(0, u)), n); return np.c_[np.interp(s_, d_, q[:, 0]), np.interp(s_, d_, q[:, 1])]


M4 = [ROST, (40.0, 48.5), (40.4, 49.8), VORO, (38.95, 52.6), (38.4, 53.4), M200]; M4B = M4 + [(37.85, 54.9), MOSCOW]


def scene_fx(fr, glow, sid, t, c):
    BL, RD = (60, 130, 245), RED_
    def pt(p, txt, side='r', col=BL, sz=P - 2, a=1.0):
        x, y = scr(*p, c)
        if a > 0 and on_screen(x, y): pin(fr, x, y, txt, sz, side, color=col, alpha=a)
        return x, y
    if sid == 'rocket95':
        u = (t - S('n19') - 1.6) / max(3, W_('n20', 'sea', .6) - S('n19') - 1.6); h = track(fr, glow, c, ANDO, SPITS, u, WHT, 0.20, 4, 0); 0 < u < 1 and (dot(fr, glow, *h, 10, (255, 240, 200), 1.6)); pt(ANDO, 'ANDØYA, NORWAY', 'l' if not V else 'b', BL); pt(SPITS, 'SPITSBERGEN', 't', BL, P - 4); x, y = pt(OLEN, 'RUSSIAN RADAR', 'r' if not V else 'b', RD)
        for k in range(3): q = ((t * .5 + k / 3) % 1); cv2.ellipse(fr, (int(x), int(y)), (int(420 * q), int(420 * q)), 0, 180, 330, mul(RD, 1 - q), 3, cv2.LINE_AA)
        for k in range(26):                                             # northern lights
            xx = W * (.12 + .76 * k / 25); yy = H * (.16 if not V else .26) + 34 * math.sin(k * .5 + t * .7); cv2.line(glow, (int(xx), int(yy)), (int(xx + 8), int(yy + 120 + 40 * math.sin(k + t))), mul((40, 150, 100), .40 + .25 * math.sin(t + k * .8)), 22)
        if u >= 1: x, y = scr(*SPITS, c); pulse(fr, x, y, t, ICE, 80, 2)
    if sid == 'foros':
        pt(FOROS, 'GORBACHEV', 'b', GOLD, P); pt(MOSCOW, 'MOSCOW', 't', RD, P); u = (t - W_('n21', 'briefcase', .75)) / 5.0
        if t > W_('n21', 'phones', .6): x, y = scr(*FOROS, c); [li(fr, (-20 * d, -20), (20 * d, 20), RD, 7, x, y, 1.4) for d in (-1, 1)]; pulse(fr, x, y, t, RD, 100, 2)
        if u > 0: x, y = track(fr, glow, c, BELB, MOSCOW, ease(u), GOLD, 0.14, 4, 7); case(fr, x, y - 12, .34 if not V else .42)
    if sid == 'world':
        x0, y0 = scr(*MOSCOW, c)
        for i, (p, n, sd, q) in enumerate(((WASH, 'WASHINGTON', 't' if V else 'b', .10), (BEIJ, 'BEIJING', 't' if V else 'b', .30), (BRUX, 'BRUSSELS', 'l' if not V else 't', .02))):
            pt(p, n, sd, BL, P); u = ease((t - S('n25b') - 6 * q) / 1.2); pth = bez(scr(*p, c), (x0, y0), .16 if i != 1 else -.16, 60); m = int(59 * u * .90); m > 2 and dashed(fr, [tuple(v) for v in pth[:m:2]], GOLD, 4, 8)
            if u >= .98: k = ((t * .9 + i * .3) % 1); x, y = pth[int(53 * k)]; dot(fr, glow, x, y, 6, GOLD, 1.2)
        cv2.circle(fr, (int(x0), int(y0)), 26, (10, 12, 18), -1, cv2.LINE_AA); blit(fr, text_spr('?', 'osw', 70 if not V else 80, RD, 700, stroke=4), x0, y0, 1, 'cm'); pulse(fr, x0, y0, t, RD, 120, 3)
    if sid == 'keys': pt(LUXB, 'LUXEMBOURG', 'b', BL, P)
    if sid == 'march':
        u = ease((t - S('n27') - 3.2) / max(3, W_('n28', 'deal', .5) - S('n27') - 3.2)); pth = way(c, M4, u); cv2.polylines(fr, [pth.astype(np.int32)], False, AMBER, 6, cv2.LINE_AA); cv2.polylines(glow, [pth.astype(np.int32)], False, (120, 70, 20), 8); back = ease((t - W_('n28', 'turn', .7)) / 3.0); hd = pth[int(139 * (1 - .5 * back))]
        for k in range(7): i = int(max(0, 139 * (1 - .5 * back) - 5 * k)); dot(fr, glow, *pth[i], 7 if k else 10, GOLD, 1.0)
        pt(ROST, 'ROSTOV', 'l' if not V else 'b', AMBER); pt(MOSCOW, 'MOSCOW', 't', RD, P)
        a = fade_in(t, W_('n28', 'kilometres', .15), .4)
        if a > 0 and t < S('n29'): p, q = scr(*M200, c), scr(*MOSCOW, c); dashed(fr, [(p[0] + (q[0] - p[0]) * k / 30, p[1] + (q[1] - p[1]) * k / 30) for k in range(31)], mul(WHT, a), 3, 8); pill(fr, '200 KM', (p[0] + q[0]) / 2 + 24, (p[1] + q[1]) / 2, P + 8, (20, 10, 0), (240, 170, 70), a, 'lm')
        v = ease((t - S('n29') - .8) / 4.5)
        if v > 0: pth = way(c, [(40.2, 49.4), (40.6, 50.2), TALO], v); cv2.polylines(fr, [pth.astype(np.int32)], False, RD, 6, cv2.LINE_AA); dot(fr, glow, *pth[-1], 11, RD, 1.4)
        b = fade_in(t, W_('n29', 'hundred', .8, 2) - 1.2, .4)
        if b > 0: x, y = pt(V45, 'NUCLEAR BASE', 'r' if not V else 'b', RD, P, b); p = scr(*TALO, c); dashed(fr, [(p[0] + (x - p[0]) * k / 16, p[1] + (y - p[1]) * k / 16) for k in range(17)], mul(WHT, b), 3, 8); pill(fr, '~100 KM', (p[0] + x) / 2, (p[1] + y) / 2 - 40, P + 2, (255, 255, 255), (150, 20, 20), b, 'cm'); pulse(fr, x, y, t, RD, 110, 3)
    if sid == 'viral':
        x0, y0 = scr(*MOSCOW, c); r = np.random.default_rng(45); k = (t - S('n35') - .3) / 4.5; n = 0
        for lo, la, w in CITY:
            for _ in range(22 * w):
                x, y = scr(lo + r.normal() * 1.9, la + r.normal() * 1.0, c); z = r.random(); d = np.hypot(x - x0, y - y0) / (W * .55); a = min(1, max(0, (k - d * .9 - .10 * z) * 5))
                if a > 0 and on_screen(x, y): cv2.rectangle(fr, (int(x) - 3, int(y) - 5), (int(x) + 3, int(y) + 5), mul((255, 236, 190), a * (.55 + .45 * z)), -1); cv2.circle(glow, (int(x), int(y)), 11, mul((255, 170, 80), a * .26), -1)
        if 0 < k < 1.4: cv2.circle(fr, (int(x0), int(y0)), int(W * .6 * k), mul((255, 170, 100), max(0, 1 - k / 1.4)), 4, cv2.LINE_AA)
        pt(MOSCOW, 'MOSCOW', 't', RD, P)
    if sid == 'road':
        u = (.30 if V else .52) + (.66 if V else .44) * ease((t - S('n40') - 1.0) / 8.0); pth = way(c, M4B, u); cv2.polylines(fr, [pth.astype(np.int32)], False, AMBER, 7, cv2.LINE_AA); cv2.polylines(glow, [pth.astype(np.int32)], False, (120, 70, 20), 9); [dot(fr, glow, *pth[int(139 - 3 * k)], 11 if k == 0 else 7, GOLD, 1.0) for k in range(16)]; x, y = pt(MOSCOW, 'MOSCOW', 't', RD, P + 4); pulse(fr, x, y, t, RD, 130, 3); pt(M200, 'HERE THEY TURNED AROUND IN 2023', 'r' if not V else 'b', WHT, P - 6, fade_in(t, W_('n40', 'time', .75), .4))
    if sid == 'bases':
        x0, y0 = scr(*MOSCOW, c); T0 = W_('n48', 'One', .55); n = len(SITES)
        for i, p in enumerate(SITES):
            a = fade_in(t, S('n48') + 1.2 + .10 * i, .3); k = fade_in(t, T0 + (S('n49') - T0 - .4) * i / n, .25); x, y = scr(*p, c)
            if a <= 0: continue
            pth = bez((x0, y0), (x, y), .12, 40); cv2.polylines(fr, [pth.astype(np.int32)], False, mul(GREEN if k > 0 else GREY, .35 + .3 * k), 2, cv2.LINE_AA); dot(fr, glow, x, y, 11, GREEN if k > .5 else GREY, 1.2 * k)
            if 0 < k < 1 or (t - T0 - (S('n49') - T0 - .4) * i / n) % 9 < .8 and k > 0: q = min(1, max(0, (t - T0 - (S('n49') - T0 - .4) * i / n) / .8)); cv2.circle(fr, (int(x), int(y)), int(12 + 50 * q), mul(GREEN, 1 - q), 3, cv2.LINE_AA)
        x, y = scr(*FOR1, c); a = fade_in(t, S('n48') + 2.4, .3)
        if a > 0: bad = t > T_NOANS - .2; dot(fr, glow, x, y, 13 if bad else 11, RD if bad else GREY, 1.6 if bad else 0); bad and (pulse(fr, x, y, t, RD, 170, 4), pin(fr, x, y, 'NO ANSWER', P + 4, 'l' if not V else 'b', color=RD, alpha=1))
        pt(MOSCOW, 'MOSCOW', 'b', RD, P)
    if sid == 'border':
        x, y = pt(FOR1, 'THE TRAIN', 't', RD, P + 2); pulse(fr, x, y, t, RD, 120, 3); ps = scr_polys({'LVA'}, c)
        p = np.concatenate(ps) if ps else None
        if p is not None: q = p[np.argmin(np.hypot(p[:, 0] - x, p[:, 1] - y))]; k = fade_in(t, W_('n50', 'thirty', .12), .5); dashed(fr, [(x + (q[0] - x) * i / 16 * k, y + (q[1] - y) * i / 16 * k) for i in range(17)], WHT, 4, 8); pill(fr, '30 KM', (x + q[0]) / 2, (y + q[1]) / 2 + 46, P + 8, (20, 10, 0), (240, 170, 70), k, 'cm')
        X, Y = scr(27.55 if not V else 27.42, 56.62 if not V else 57.22, c); blit(fr, text_spr('LATVIA', 'osw', 54, (190, 212, 255), 700, stroke=3), X, Y, .9, 'cm'); X, Y = scr(28.75 if not V else 28.55, 56.62 if not V else 57.22, c); blit(fr, text_spr('RUSSIA', 'osw', 54, (255, 170, 160), 700, stroke=3), X, Y, .9, 'cm')
    if sid == 'poll':
        p = pt(BRUX, 'BRUSSELS', 'b', BL, P); q = pt(MOSCOW, 'MOSCOW', 'b', RD, P); pth = bez(p, q, .18, 60); dashed(fr, [tuple(v) for v in pth[::2]], GOLD, 4, 8); k = (t * .6) % 1; dot(fr, glow, *pth[int(59 * k)], 7, GOLD, 1.2)
