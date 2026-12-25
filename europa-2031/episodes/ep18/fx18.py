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



def geoline(fr, glow, c, lines, col, w, gk=.5):
    for l in lines:
        p = np.array([scr(a, b, c) for a, b in l], np.float32); cv2.polylines(fr, [p.astype(np.int32)], False, col, w, cv2.LINE_AA); gk and cv2.polylines(glow, [p.astype(np.int32)], False, mul(col, gk), w + 3)


def bigarrow(fr, glow, p0, p1, u, col, w=16, curv=.12):
    if u <= .04: return p0
    q = bez(p0, p1, curv, 60)[:max(3, int(60 * u))]; cv2.polylines(fr, [q.astype(np.int32)], False, col, w, cv2.LINE_AA); cv2.polylines(glow, [q.astype(np.int32)], False, mul(col, .5), w); d = q[-1] - q[-3]; d = d / (np.hypot(*d) + 1e-6); n = np.array([-d[1], d[0]]); cv2.fillPoly(fr, [np.array([q[-1] + d * w * 2.6, q[-1] + n * w * 1.7, q[-1] - n * w * 1.7]).astype(np.int32)], col, cv2.LINE_AA); return q[-1]


def _planeR(fr, x, y, s, c=(240, 244, 250), ang=0.0):
    q = [(0, -34), (8, -8), (40, 14), (40, 22), (8, 12), (6, 28), (16, 36), (16, 42), (0, 38), (-16, 42), (-16, 36), (-6, 28), (-8, 12), (-40, 22), (-40, 14), (-8, -8)]; a, b = math.cos(ang), math.sin(ang); pg(fr, [(u * a - v * b, u * b + v * a) for u, v in q], c, x, y, s)


# ------------------------------------------------------------------ frame
FACTOR = {'moldova': 0.42, 'votes': 0.42, 'find': 0.42, 'fjl': 0.0, 'keys': 0.30, 'keys2': 0.30, 'phones': 0.42, 'route': 0.40, 'rott': 0.10, 'rott2': 0.05, 'nato': 0.42, 'poll': 0.42}
FEDS = ('moldova', 'votes', 'keys', 'keys2', 'phones', 'route', 'rott', 'rott2', 'nato', 'poll')
REALS = ('hut', 'eat', 'plane', 'empty', 'game', 'gmsg', 'gchain', 'report', 'house', 'page', 'quote', 'boat')
YESV = ['POL', 'LTU', 'LVA', 'EST', 'FIN', 'ROU', 'SWE', 'DEU', 'FRA', 'LUX']
NOV = ['ITA', 'ESP', 'PRT', 'GRC', 'BGR', 'SVN', 'HRV', 'CYP', 'BEL', 'HUN']
NATO36 = set('ALB BEL BGR HRV CZE DNK EST FIN FRA DEU GRC HUN ISL ITA LVA LTU LUX MNE NLD MKD NOR POL PRT ROU SVK SVN ESP SWE TUR GBR USA CAN'.split())


def vote_t(k): return T_VOTE + .16 * YESV.index(k) if k in YESV else T_NO + .16 * NOV.index(k)


def fills_for(t, sid):
    if sid == 'moldova': return [({'RUS'}, REDC, 0.22), (FED - {'MDA'}, BLUE, 0.22), ({'MDA'}, REDC, 0.30 + .14 * math.sin(t * 3))]
    if sid == 'votes': return [(FED, BLUE, .10)] + [({k}, (70, 200, 120) if k in YESV else (226, 80, 60), .52 * fade_in(t, vote_t(k), .25)) for k in YESV + NOV] + [({'MDA'}, GOLD, (.30 + .25 * math.sin(t * 5)) * fade_in(t, T_SIL, .3))]
    if sid == 'find': return [({'RUS'}, REDC, 0.24)]
    if sid == 'fjl': return [({'RUS', 'NOR'}, (206, 220, 240), 0.62)]
    if sid in ('keys', 'keys2'): return [({'LUX'}, BLUE, 0.35)]
    if sid == 'phones': return [(FED, BLUE, 0.34), ({'RUS'}, REDC, 0.20), ({'USA', 'CHN'}, (110, 130, 160), 0.32)]
    if sid == 'route': return [(FED, BLUE, 0.24)]
    if sid in ('rott', 'rott2'): return [({'NLD'}, (236, 130, 50), 0.16)]
    if sid in ('nato', 'poll'):
        u = fade_in(t, T_NATO, .8) if sid == 'nato' else 1; return [(FED, BLUE, 0.28), (NATO36 - FED, (120, 160, 225), .28 * u), ({'NLD'}, (236, 90, 50), .60), ({'USA'}, GOLD, .18 * u + (.12 * math.sin(t * 4) if sid == 'poll' else 0))]
    return []


def pushk(t, sid):
    o = next((s for s in SCENES if s['id'] == sid and s['t0'] <= t < s['t1']), None) or next(s for s in SCENES if s['id'] == sid); return ease(min(1, max(0, (t - o['t0']) / (o['t1'] - o['t0']))))


def drawn(t, sid):
    p = pushk(t, sid)
    if sid == 'open':
        if t < S('c0a') - .15: return desk18(t, 'mic', p)
        if t < S('c0b') - .1: return ice18(t, 'ride', p)
        if t < T_NOB: return old18(t, 'look', p)
        if t < T_MIC0: return ice18(t, 'wide', p)
        if t < S('c0d') - .1: return desk18(t, 'msg', p)
        return ice18(t, 'ride', p)
    if sid == 'minister': return minister18(t, p)
    if sid == 'basew': return ice18(t, 'wide', p)
    if sid == 'hut': return st44(t, 'hut', p)
    if sid == 'eat': return st44(t, 'hut' if t < T_BEARM + 1.9 else 'eat', p, T_VEG) if t > T_BEARM + 1.9 or t < T_BEARM else st44(t, 'gone', p)
    if sid == 'plane': return st44(t, 'plane', p, T_WHEEL)
    if sid in ('empty', 'story'): return st44(t, 'gone', p)
    if sid == 'jan': return desk18(t, 'janis', p)
    if sid == 'wait': return desk18(t, 'janisw', p, T_FAR)
    if sid == 'jan2': return desk18(t, 'janis', p)
    if sid == 'chess': return chess18(t, 1e9, p)
    if sid == 'chess2': return chess18(t, T_KNIGHT, p)
    if sid == 'cold': return desk18(t, 'cold', p, S('n12') + 1.2)
    if sid == 'msgr': return desk18(t, 'msg', p)
    if sid == 'office': return desk18(t, 'office', p, T_CMD + 1.2)
    if sid == 'office2': return desk18(t, 'office2', p, T_SEM)
    if sid == 'game': return game83(t, 'room', p)
    if sid == 'gmsg': return game83(t, 'msg', p, T_FIRE)
    if sid == 'gchain': return game83(t, 'msg', p, T_FIRE) if t < T_CHAIN else game83(t, 'chain', p, T_CHAIN)
    if sid == 'report': return game83(t, 'chain', p, T_CHAIN) if t < T_29 - .3 else game83(t, 'report', p, T_29)
    if sid == 'win': return desk18(t, 'win', p)
    if sid == 'mic': return desk18(t, 'mic', p)
    if sid == 'ride': return ice18(t, 'ride', p)
    if sid == 'sat': return sat18(t, S('n22') + .5, T_148 + .4, 1e9, p)
    if sid == 'sat2': return sat18(t, 0, 1, T_DOOR + 1.2, p)
    if sid == 'two': return ice18(t, 'two', p, T_DOOR - .1)
    if sid == 'look': return old18(t, 'look', p)
    if sid == 'talk': return old18(t, 'talk', p)
    if sid == 'bears': return old18(t, 'bears', p, T_BEAR + .4)
    if sid == 'backs': return old18(t, 'back', p)
    if sid == 'flash': return old18(t, 'flash', p, T_WHITE)
    if sid in ('column', 'column2'): return old18(t, 'column', p, T_WHITE + 1.0)
    if sid == 'brun': return old18(t, 'run', p, T_RUN)
    if sid in ('tvgen', 'tvgen2'): return tvset(t, 'news16', push=p)
    if sid == 'tvtalk': return tvset(t, 'news16', push=p)
    if sid == 'video': return quiet18(t, 'phone', p)
    if sid == 'paris': return quiet18(t, 'paris', p)
    if sid == 'bed': return quiet18(t, 'sleep', p)
    if sid == 'eatm': return kitchen18(t, 'eat', p)
    if sid == 'tvnelu': return tvset(t, 'nelu18', push=p)
    if sid == 'stopm': return kitchen18(t, 'stop', p)
    if sid == 'flashb': return crane17(t, 'truck', T_FLASHB - .5, p)
    if sid == 'house': return let39(t, 'house', p)
    if sid == 'page': return let39(t, 'page', p, T_PAGE)
    if sid == 'quote': return let39(t, 'quote', p, T_QUOTE)
    if sid == 'boat': return let39(t, 'boat', p, T_BOAT)
    if sid == 'pcall': return kitchen18(t, 'count', p)
    if sid == 'femke': return port18(t, 'office', p)
    if sid == 'truck': return port18(t, 'truck', p, T_FOUND + .5)
    if sid == 'openb': return port18(t, 'open', p, T_LAUGH2)
    if sid == 'femke2': return port18(t, 'office', p)
    if sid == 'mask': return kitchen18(t, 'count', p)
    if sid == 'scale': return port18(t, 'scale', p, T_SCALE)
    if sid == 'wall': return wall18(t, T_WALL, p)
    if sid in ('alarm', 'count'): return port18(t, 'office', p, .01)
    if sid == 'siren': return port18(t, 'siren', p, S('n48'))
    if sid == 'mcount': return kitchen18(t, 'count', p)
    if sid == 'bang': return whiteN(t, T_BANG, p)
    if sid == 'ringw': return redphone(t, 1.0 if (t - T_RING) % 2.4 < 1.5 else 0, 0, p)


def render(t):
    sc = next((s for s in SCENES if s['t0'] <= t < s['t1']), SCENES[-1])
    if sc.get('card'):
        return render_card(t, sc)
    sid = sc['id']; c = sc['a']
    if sid in ART:
        fr = drawn(t, sid)
        if sid in ('wall', 'win') or (sid == 'open' and T_NOB < t < S('c0d')):        # alarm: the edges breathe red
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
    if sid == 'moldova':
        x, y = pt(FIELD, '03:12', 'b' if not V else 'l', RD, P + 8); pulse(fr, x, y, t, RD, 170, 3); q = pt(MOSCOW, 'THE GENERAL', 't' if not V else 'b', RD, P + 4); u = fade_in(t, W_('n1', 'ten', .55) - .3, .3); pth = bez(np.array(q), np.array((x, y)), .14, 60); dashed(fr, [tuple(v) for v in pth[::2]], RD, 5, 9)
        for i in range(10): a = fade_in(t, W_('n1', 'ten', .55) - .3 + .08 * i, .15); X, Y = q[0] + (-190 + 42 * i) * (1 if not V else .92), q[1] + (128 if not V else 160); a > .3 and (pg(fr, [(-9, 0), (9, 0), (9, -44), (0, -66), (-9, -44)], (240, 90, 70), X, Y, 1.0), pg(fr, [(-9, 0), (-18, 10), (18, 10), (9, 0)], (240, 90, 70), X, Y, 1.0))
        lab((28.3, 47.5) if not V else (28.6, 48.5), 'MOLDOVA', 46, (255, 240, 200))
    if sid == 'votes':
        for k in YESV + NOV:
            a = fade_in(t, vote_t(k), .2); x, y = scr(*CAP[k], c); col = (150, 240, 175) if k in YESV else (255, 130, 110)
            if a > 0 and on_screen(x, y): dot(fr, glow, x, y, 9, col, 1.4); q = t - vote_t(k); q < .7 and cv2.circle(fr, (int(x), int(y)), int(12 + 60 * q), mul(col, 1 - q / .7), 3, cv2.LINE_AA)
        if t > T_SIL: x, y = pt(CAP['MDA'], 'MOLDOVA: ?', 'r' if not V else 'l', AMBER, P + 6, fade_in(t, T_SIL, .3)); pulse(fr, x, y, t, GOLD, 170, 3)
    if sid == 'find':
        for i, p in enumerate(BASES):
            x, y = scr(*p, c); a = fade_in(t, T_FIND + .12 * i, .15); k = fade_in(t, T_FIND + 1.3 + .1 * i, .15)
            if a > 0 and on_screen(x, y): dot(fr, glow, x, y, 10, mul((255, 120, 90), a), .8); k > .5 and x_mark(fr, x, y, 20, (210, 216, 226), 4)
        a = fade_in(t, T_FIND + 2.2, .3); x, y = scr(*FJL, c)
        if a > 0: pt(FJL, '?', 'r', AMBER, P + 14, a); pulse(fr, x, y, t, AMBER, 190, 3)
        t < T_FIND and pt(MOSCOW, 'MOSCOW', 'b', RD, P + 2)
    if sid == 'fjl': x, y = pt(FJL, 'THE BASE', 't' if not V else 'b', RD, P + 8); pulse(fr, x, y, t, RD, 170, 3); lab((57, 79.6) if not V else (50.5, 79.55), 'FRANZ JOSEF LAND', 46 if not V else 44, (255, 255, 255)); X = int(x - (420 if not V else 330)); li(fr, (0, 40), (0, -330), WHT, 6, X, y, 1.0); pg(fr, [(-16, -326), (16, -326), (0, -366)], WHT, X, y, 1.0); blit(fr, text_spr('NORTH POLE', 'osw', 36, (255, 255, 255), 700, stroke=3), X + 26, y - 350, 1); blit(fr, text_spr('1,000 KM', 'osw', 52, (255, 205, 90), 700, stroke=3), X + 26, y - 300, 1)
    if sid == 'phones':
        q0 = scr(*BRUX, c); ends = ((WASH, 'WASHINGTON', T_WA, 'us1', 'us', 150, .18), (BEIJ, 'BEIJING', T_BE, 'cn1', 'cn', 930, -.18)); pt(BRUX, 'BRUSSELS', 't', BL, P + 2)
        for p, n, tm, lid, fl_, vx, cv in ends:
            a = fade_in(t, tm, .3)
            if a <= .1: continue
            q1 = scr(*p, c) if not V else (vx, 1000); talk = S(lid) - .2 < t < E(lid) + .3; col = RD if t > T_STOPW else GOLD; pth = bez(np.array(q0), np.array(q1), cv, 80); m = max(2, int(79 * ease((t - tm) / 1.0))); dashed(fr, [tuple(v) for v in pth[:m:2]], col, 6 if talk else 4, 8); k = 1 - (t * .6) % 1; m > 70 and dot(fr, glow, *pth[int(78 * k)], 7, col, 1.2)
            if V: cv2.circle(fr, (vx, 1000), 70, mul((24, 34, 56), a), -1, cv2.LINE_AA); cv2.circle(fr, (vx, 1000), 70, mul(GOLD if talk else (120, 170, 255), a), 5, cv2.LINE_AA); fl = art('flg' + n, lambda: np.dstack([cv2.resize(np.asarray(Image.open(os.path.join(A, 'flags', fl_ + '.png')).convert('RGB')), (92, 58)), np.full((58, 92), 255, np.uint8)])); blit(fr, fl, vx, 1000, a, 'cm'); blit(fr, text_spr(n, 'osw', 36, (255, 255, 255), 700, stroke=3), vx, 876, a, 'ct')
            else: pt(p, n, 'b', BL, P + 4, a)
            (talk or t < S('cn1')) and pulse(fr, *q1, t, GOLD, 130, 3)
        if S('fr1') - .2 < t: pulse(fr, *q0, t, BL, 170, 3)
    if sid in ('keys', 'keys2') and not V: pt(LUXB, 'LUXEMBOURG', 'b', BL, P)
    if sid == 'route':
        u = ease((t - S('n38') - .3) / max(2.5, T_SIX - S('n38'))); pth = way(c, ROUTE, u, 220); cv2.polylines(fr, [pth.astype(np.int32)], False, AMBER, 6, cv2.LINE_AA); cv2.polylines(glow, [pth.astype(np.int32)], False, (120, 70, 20), 9); h = pth[-1]; pt(CONS, 'CONSTANȚA', 't' if not V else 'l', BL, P + 4); shipicon(fr, h[0], h[1], 26, (250, 250, 252), -1); pulse(fr, h[0], h[1], t, RD, 150, 3); [(lambda q: pill(fr, f'DAY {d_}', q[0], q[1] + 44, P - 2, (20, 10, 0), (240, 170, 70), 1, 'cm'))(way(c, ROUTE, f, 40)[-1]) for d_, f in ((2, .24), (5, .55), (7, .78)) if u > f]
    if sid in ('rott', 'rott2'):
        x, y = pt(ROTT, 'ROTTERDAM', 'b' if sid == 'rott' else 'r', BL, P + 8)
        if sid == 'rott': X, Y = pt(MAAS, 'THE PORT', 'l' if not V else 't', AMBER, P + 4); pulse(fr, X, Y, t, AMBER, 170, 3); shipicon(fr, X - 60 - 60 * (1 - pushk(t, sid)), Y + (-60 if not V else 56), 30, (250, 250, 252), 1)
        else:
            X, Y = scr(*MAAS, c); k = t - T_BANG; r = 190 if not V else 165; rr = int(r * min(1, .3 + k * .25)); ov = fr.copy(); cv2.circle(ov, (int(X), int(Y)), rr, (255, 120, 50), -1, cv2.LINE_AA); cv2.circle(ov, (int(X), int(Y)), int(rr * .55), (255, 210, 130), -1, cv2.LINE_AA); cv2.addWeighted(ov, .42, fr, .58, 0, fr); cv2.circle(fr, (int(X), int(Y)), rr, (255, 150, 90), 5, cv2.LINE_AA); cv2.circle(glow, (int(X), int(Y)), rr, (110, 44, 16), -1); pulse(fr, X, Y, t, RD, 260, 3); pt(MAAS, 'THE PORT', 't', RD, P + 6); a = fade_in(t, T_KM, .3)
            if a > 0: p0, p1 = np.array((X, Y)), np.array((x, y)); u = ease((t - T_KM) / 1.0); e = p0 + (p1 - p0) * u; cv2.line(fr, tuple(p0.astype(int)), tuple(e.astype(int)), WHT, 6, cv2.LINE_AA); m = (p0 + p1) / 2; pill(fr, 'ALMOST 40 KM', m[0], m[1] + 50, P + 8, (20, 10, 0), (240, 170, 70), a, 'cm')
    if sid in ('nato', 'poll'):
        x, y = pt(ROTT, 'ROTTERDAM', 'r' if not V else 'b', RD, P + 4); pulse(fr, x, y, t, RD, 150, 3); a = fade_in(t, T_NATO + .2, .4) if sid == 'nato' else 1
        if a > 0: q1 = scr(*WASH, c) if not V else (150, 1010); pth = bez(np.array((x, y)), np.array(q1), .20, 80); m = max(2, int(79 * ease((t - T_NATO - .2) / 1.4))) if sid == 'nato' else 79; dashed(fr, [tuple(v) for v in pth[:m:2]], GOLD, 5, 8); m > 70 and (pulse(fr, *q1, t, GOLD, 150, 3), pt(WASH, 'WASHINGTON', 'b', AMBER, P + 4) if not V else pill(fr, 'WASHINGTON', 190, 1110, P, (20, 10, 0), (240, 170, 70), 1, 'cm'))
