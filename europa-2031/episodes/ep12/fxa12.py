# ------------------------------------------------------------------ extra geography: ice, North America, polar map fixes
_XG = {f['properties']['ADM0_A3']: shape(f['geometry']) for f in json.load(open(os.path.join(A, 'ne_10m_admin_0_countries.geojson')))['features'] if f['properties']['ADM0_A3'] in ('GRL', 'USA', 'CAN', 'MEX')}
for _k in ('GRL', 'USA', 'CAN', 'MEX'):                              # the base map only loads Europe
    COUNTRIES[_k] = transform(lambda x, y, z=None: merc(x, y), _XG[_k].intersection(box(-179, 10, -10, 83.5)))
    if _k not in COUNTRIES_RAW: COUNTRIES_RAW.append(_k)
ALL = list(COUNTRIES.keys())
_FEDP = None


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


def sled(fr, x, y, s, col, d=1):
    """a small dog sled: five dogs and a driver"""
    for i in range(5): X = x + d * s * (1.5 + i * 0.85); cv2.ellipse(fr, (int(X), int(y + s * 0.12 * math.sin(i * 2 + x * 0.3))), (int(s * 0.30), int(s * 0.16)), 0, 0, 360, col, -1, cv2.LINE_AA)
    cv2.line(fr, (int(x + d * s * 0.8), int(y)), (int(x + d * s * 4.9), int(y)), tuple(int(v * 0.6) for v in col), 1, cv2.LINE_AA); cv2.line(fr, (int(x - d * s), int(y + s * 0.3)), (int(x + d * s), int(y + s * 0.3)), col, 3, cv2.LINE_AA)
    cv2.line(fr, (int(x - d * s * 0.8), int(y + s * 0.2)), (int(x - d * s * 0.8), int(y - s * 0.6)), col, 4, cv2.LINE_AA); cv2.circle(fr, (int(x - d * s * 0.8), int(y - s * 0.85)), max(2, int(s * 0.22)), col, -1, cv2.LINE_AA)


def track(fr, glow, c, a, b, u, col, curv=0.14, wd=3, head=7, seg=9):
    """a dashed arc that grows from a to b (geographic points); returns the head"""
    pth = bez(scr(*a, c), scr(*b, c), curv, 90); m = int(89 * min(1, max(0, u)))
    if m < 2: return pth[0]
    dashed(fr, [tuple(q) for q in pth[:m:2]], col, wd, seg)
    if head: dot(fr, glow, *pth[m - 1], head, col, 0.8)
    return pth[m - 1]
# ------------------------------------------------------------------ frame
FACTOR = {'ring': 0.7, 'wash': 0.65, 'occ41': 0.35, 'sledge': 0.5, 'gold': 0.6, 'century': 0.6, 'bomber': 0.5, 'white': 0.6, 'jan26': 0.6, 'runways': 0.6, 'deal26': 0.6, 'poll26': 0.9, 'stadium': 0.9, 'vote': 0.8,
          'result': 0.6, 'party': 1.0, 'offer': 0.6, 'south': 0.8, 'call3': 0.65, 'council': 0.7, 'three': 0.6, 'flowers': 0.6, 'dusk': 0.9, 'block': 0.9, 'west': 0.26, 'berg': 0.9, 'moscow2': 0.6, 'last': 0.65, 'poll': 0.6}
FEDS = ('ring', 'wash', 'result', 'call3', 'council', 'three', 'flowers', 'west', 'moscow2', 'last', 'poll', 'offer')
REALS = ('occ41', 'sledge', 'gold', 'century', 'bomber', 'white', 'iceworm')
NKS = ('poll26', 'stadium', 'party', 'dusk', 'block', 'berg', 'bomber', 'runways')      # close-ups: coast taken from the relief, not from the country polygons


def fills_for(t, sid):
    G = {'GRL'}; U = {'USA'}
    if sid == 'ring': return [(FED, BLUE, 0.30), ({'RUS'}, REDC, 0.18), (G, AMBER, (0.22 + 0.12 * math.sin(t * 5)) * fade_in(t, S('n2'), 0.4))]
    if sid == 'wash': return [(FED, BLUE, 0.22), (U, USC, 0.24 * fade_in(t, W_('n4', 'Washington', 0.6), 0.5)), (G, AMBER, 0.20)]
    if sid == 'occ41': return [({'DEU', 'DNK', 'NOR', 'POL', 'NLD', 'BEL', 'FRA', 'CZE', 'AUT', 'LUX'}, (120, 40, 40), 0.42), (U, USC, 0.24), (G, AMBER, 0.30 * fade_in(t, W_('n6', 'Greenland', 0.85), 0.4))]
    if sid == 'gold': return [(G, GOLD, 0.62 * fade_in(t, W_('n10', 'gold', 0.62), 0.8) * (1 - 0.8 * fade_in(t, W_('n10', 'no.', 0.75), 0.4)))]
    if sid == 'jan26': return [(U, USC, 0.24), (G, AMBER, 0.24), ({'DNK', 'FRA', 'DEU', 'SWE', 'NOR', 'NLD', 'FIN', 'GBR'}, (120, 170, 255), 0.30 * fade_in(t, S('n17'), 0.5))]
    if sid == 'deal26': return [(G, (110, 170, 230), 0.14)]
    if sid == 'vote':
        k = fade_in(t, W_('n26', 'Yes', 0.05), 0.8); return [(G, (225, 60, 60), 0.42 * k)]
    if sid == 'result': return [(FED, BLUE, 0.26), (G, (225, 60, 60), 0.42), (U, USC, 0.14)]
    if sid == 'offer': return [(G, USC, 0.42 * fade_in(t, W_('n31', 'defence', 0.4), 1.6))]
    if sid == 'south': return [(G, AMBER, 0.12)]
    if sid == 'call3': return [(FED, BLUE, 0.30), (G, AMBER, 0.24 + 0.12 * math.sin(t * 5))]
    if sid == 'council':
        o = [(FED, BLUE, 0.16)]
        for i, k in enumerate(YESV): o.append(({k}, (90, 215, 130), 0.42 * fade_in(t, T_YES + 0.07 * i, 0.2)))
        for i, k in enumerate(NOV): o.append(({k}, RED_, 0.42 * fade_in(t, T_NO + 0.07 * i, 0.2)))
        return o
    if sid == 'three': return [(FED, BLUE, 0.30), ({'DNK'}, (110, 220, 140), 0.40 * fade_in(t, W_('n38', 'Denmark', 0.05), 0.4)), (G, AMBER, 0.20), ({'RUS'}, REDC, 0.16)]
    if sid in ('flowers', 'moscow2'): return [(FED, BLUE, 0.26), ({'RUS'}, REDC, 0.34), (U, USC, 0.14), (G, AMBER, 0.20)]
    if sid == 'last': return [(U, USC, 0.24), (FED, BLUE, 0.24), (G, AMBER, 0.14)]
    if sid == 'poll':
        w = [W_('n62', 'One', .5, 2), W_('n62', 'Two', .68), W_('n62', 'Three', .8), 1e9]; col = [USC, BLUE, (110, 220, 140)]
        i = sum(t >= v for v in w) - 1; return [(FED, BLUE, 0.22), (U, USC, 0.22), (G, col[i] if i >= 0 else AMBER, 0.42)]
    return []


YESV = ['FRA', 'DEU', 'POL', 'LTU', 'LVA', 'EST', 'FIN', 'SWE', 'ROU', 'LUX', 'MDA']; NOV = ['ITA', 'ESP', 'PRT', 'GRC', 'CYP', 'SVN', 'HRV', 'BGR', 'BEL', 'HUN']
assert set(YESV) | set(NOV) == FED and len(YESV) == 11


def pushk(t, sid):
    o = next(s for s in SCENES if s['id'] == sid); return ease(min(1, max(0, (t - o['t0']) / (o['t1'] - o['t0']))))


def drawn(t, sid):
    p = pushk(t, sid)
    if sid == 'open': return seascape(t, dist(t), 0.6, 0.35, lock=2 * fade_in(t, W_('c0b', 'orders', 0.15), 0.4), talk='AV' if t < E('open') + 0.2 else None, push=p)
    if sid == 'closing': k = (1 if t > W_('n44', 'locks', 0.3) else 0) + (1 if t > W_('n44', 'Three', 0.55) else 0); return seascape(t, dist(t), 0.45, 0.2, lock=k, push=p)
    if sid == 'count4': return seascape(t, dist(t), 0.30, 0.3, lock=2, push=p)
    if sid == 'voice': who = next((x for i, x in (('n48', 'MA'), ('av2', 'AV'), ('ma2', 'MA'), ('av3', 'AV'), ('ma3', 'MA'), ('av4', 'AV')) if S(i) - 0.1 <= t <= E(i) + 0.15), None); return seascape(t, dist(t), 0.35, 0.35, lock=2 if t < S('n49') else 0, talk=who, push=p)
    if sid == 'lie': return seascape(t, dist(t), 0.35 + 0.3 * fade_in(t, T_STOP, 2), 0.35, lock=2 if t < T_ICE else 0, foam=1 - fade_in(t, T_STOP, 1.2), push=p)
    if sid == 'xmas': return seascape(t, 90, 0.85, 0.8, foam=0, boats=fade_in(t, S('n56'), 0.8), push=p)
    if sid == 'order': u = ease((t - W_('n59', 'leave', 0.3)) / max(3.0, S('n60') - W_('n59', 'leave', 0.3))); return seascape(t, 90 + 60 * u, 0.4, 0.3, foam=0.8 * u, us_off=(520 if V else 700) * u, push=p)
    if sid == 'kitchen': return kitchen(t, 1 - fade_in(t, S('n33') - 0.1, 0.2) if False else 1.0, 1.0, 1.0, p)
    if sid == 'kitchen2': return kitchen(t, fade_in(t, W_('n60', 'Malik', 0.35), 0.8), 1.0, 1.0, p, 0.0)
    if sid == 'iceworm': return iceworm(t, (t - S('n12')) / 2.4, ease((t - W_('n13', 'moves', 0.35)) / 4.0), p)


def render(t):
    sc = next((s for s in SCENES if s['t0'] <= t < s['t1']), SCENES[-1])
    if sc.get('card'):
        return render_card(t, sc)
    sid = sc['id']; c = sc['a']
    if sid in ART:
        fr = drawn(t, sid)
        if sid in ('open', 'count4') or (sid == 'closing' and t > W_('n44', 'locks', 0.3)) or (sid == 'lie' and t < T_STOP):      # alarm: the edges breathe red
            k = 0.16 * (0.5 + 0.5 * math.sin(t * 4.2)); fr = (fr.astype(np.float32) * (1 - k * (1 - VIG * 0.9)) + np.array([200, 20, 16], np.float32) * k * (1 - VIG * 0.9) * 1.6).clip(0, 255).astype(np.uint8)
    else:
        c = shot_cam(sc, t)
        base, lights = scene_map(sc).render(c)
        fr = base.copy()
        if sid not in NKS: draw_rivers(fr, c)
        for isos, col, a in fills_for(t, sid):
            if a <= 0: continue
            ps = scr_polys(isos, c)
            if not ps: continue
            ov = fr.copy(); cv2.fillPoly(ov, ps, col, cv2.LINE_AA)
            cv2.addWeighted(ov, a, fr, 1 - a, 0, fr)
        L = lights.astype(np.float32) * (FACTOR.get(sid, 0.8) / 120.0)
        fr = (np.clip(fr.astype(np.float32) / 255 + L, 0, 1) * 255).astype(np.uint8)
        cv2.polylines(fr, scr_polys([k for k in ALL if not (sid in NKS and k == 'GRL')], c), True, BORDER, 1, cv2.LINE_AA)
        glow = np.zeros_like(fr)
        if sid in FEDS:                                              # the border of the Federation
            ps = scr_polys(FED, c)
            cv2.polylines(fr, ps, True, (130, 175, 255), 2, cv2.LINE_AA); cv2.polylines(glow, ps, True, (48, 88, 184), 3, cv2.LINE_AA)
        scene_fx(fr, glow, sid, t, c)
        fr = cv2.add(fr, cv2.GaussianBlur(glow, (0, 0), 9 if V else 8))
        fr = rotate(fr, scene_angle(sc, t))
    dim = {'west': 0.35, 'poll26': 0.30, 'stadium': 0.30}.get(sid, 0.0)
    if dim > 0: fr = (fr.astype(np.float32) * (1 - dim)).astype(np.uint8)
    if sid in REALS:                                                 # real history: slightly desaturated
        g = fr.mean(2, keepdims=True); fr = (fr.astype(np.float32) * 0.70 + g * np.array([1.06, 1.0, 0.90], np.float32) * 0.30).clip(0, 255).astype(np.uint8)
    fr = (fr.astype(np.float32) * VIG).astype(np.uint8)
    overlays(fr, t, sid, c)
    return fr


SETTL = [(-51.72, 64.18), (-53.68, 66.94), (-51.10, 69.22), (-52.87, 68.71), (-46.04, 60.72), (-45.43, 61.16), (-49.67, 62.0), (-56.15, 72.79), (-52.13, 70.68), (-69.23, 77.47), (-21.97, 70.48), (-37.64, 65.61), (-52.90, 65.42), (-45.24, 60.14), (-53.52, 69.24), (-39.9, 65.9)]
BOXES = [(9, 7, 'heli'), (10, 11, 'heli'), (15, 0, 'heli'), (1, 0, 'boat'), (2, 3, 'boat'), (4, 6, 'boat'), (13, 5, 'boat'), (6, 0, 'boat'), (3, 1, 'boat'), (7, 8, 'boat')]
COASTW = [(-69.6, 76.4), (-66.0, 75.2), (-59.5, 73.6), (-57.0, 71.6), (-55.6, 69.6), (-55.0, 67.4), (-54.2, 65.6), (-52.6, 64.05)]
US_P, EU0, EU1 = (-51.83, 64.137), (-52.15, 64.045), (-51.90, 64.113)
if True: SEA_IN = [(-52.45, 63.99), EU0, (-51.98, 64.085), EU1]


def scene_fx(fr, glow, sid, t, c):
    BL, RD = (60, 130, 245), RED_
    def pt(p, txt, side='r', col=BL, sz=P - 2, a=1.0):
        x, y = scr(*p, c)
        if a > 0 and on_screen(x, y): pin(fr, x, y, txt, sz, side, color=col, alpha=a)
        return x, y
    if sid in ('ring', 'call3'):
        x, y = pt(NUUK, 'NUUK', 't' if V else 'l', AMBER, P, fade_in(t, S('n2') - 0.2, 0.3) if sid == 'ring' else 1); b = pt(BRUX, 'BRUSSELS', 'b', BL, P - 2); pulse(fr, *b, t, AMBER, 110, 3)
        if sid == 'ring':
            q = scr(30.2, 43.9, c)
            for k in range(3):
                r = ((t - S('n1')) * 1.1 + k * 0.28) % 2.2
                if on_screen(*q): cv2.circle(fr, (int(q[0]), int(q[1])), int(r * 90), tuple(int(v * max(0, 1 - r / 2.2)) for v in (255, 140, 115)), 3, cv2.LINE_AA)
            if t < S('n2'): pt((30.2, 43.9), 'KNOCK. KNOCK. KNOCK.', 'l' if not V else 'b', RD, P - 4)
            track(fr, glow, c, NUUK, BRUX, ease((t - S('n2') + 0.2) / 2.0), GOLD, -0.16)
        else: track(fr, glow, c, NUUK, BRUX, ease((t - S('n34')) / 1.0), GREEN if t > W_('n34', 'picks', 0.6) else GOLD, -0.16)
    if sid == 'wash':
        x, y = pt(NUUK, 'NUUK', 'r' if not V else 't', AMBER, P - 2); k = W_('n4', 'Washington', 0.6); pt(BRUX, 'NOBODY', 'b', GREY, P - 6)
        track(fr, glow, c, NUUK, BRUX, 1 - ease((t - S('n4')) / 1.0), (120, 110, 90), -0.16, 2, 0)
        track(fr, glow, c, NUUK, WASH, ease((t - W_('n4', 'dials', 0.35)) / 1.6), GREEN, 0.16); a = pt(WASH, 'WASHINGTON', 'l' if not V else 'b', USC, P, fade_in(t, k, 0.3))
        if t > k: pulse(fr, *a, t, USC, 130, 3)
    if sid == 'occ41':
        pt(COPEN, 'COPENHAGEN · OCCUPIED', 'b' if V else 'r', RD, P - 4, fade_in(t, W_('n6', 'Denmark', 0.2), 0.3)); k = fade_in(t, W_('n6', 'envoy', 0.42), 0.3); a = pt(WASH, 'THE ENVOY SIGNS', 'l' if not V else 'b', USC, P - 2, k)
        track(fr, glow, c, WASH, (-45.4, 61.2), ease((t - W_('n6', 'bases', 0.75)) / 1.4), USC, -0.12)
        for i, p in enumerate((NARSAR, KANGER, THULE)): q = fade_in(t, W_('n6', 'bases', 0.75) + 0.4 + 0.25 * i, 0.3); x, y = scr(*p, c); q > 0 and dot(fr, glow, x, y, 8, tuple(int(v * q) for v in GOLD), q)
        if t > W_('n7', 'orders', 0.7): u = ease((t - W_('n7', 'orders', 0.7)) / 1.0); track(fr, glow, c, COPEN, WASH, u, RD, -0.2, 3, 0); u >= 1 and x_mark(fr, *a, 30, RD, 8)
    if sid == 'sledge':
        cst = [(-22.0, 70.6), (-22.6, 72.2), (-20.6, 73.4), (-20.0, 74.4), (-19.3, 75.2), (-18.6, 76.4), (-19.0, 77.2)]; q = [scr(*path_pt(cst, i / 60), c) for i in range(61)]; dashed(fr, q, (170, 200, 225), 2, 8)
        for i in range(4 if not V else 3): u = 0.10 + 0.24 * i + 0.022 * (t - S('n8')); x, y = scr(*path_pt(cst, min(0.98, u)), c); sled(fr, x + (40 if i % 2 else -40), y, 30 if not V else 30, (255, 240, 205), 1 if i % 2 else -1)
        k = fade_in(t, W_('n8', 'secret', 0.88), 0.3); x, y = pt((-18.9, 74.55), 'GERMAN WEATHER STATION', 'r' if not V else 't', RD, P - 2, k)
        if k > 0: pulse(fr, x, y, t, RD, 120, 3)
    if sid == 'gold':
        k = W_('n10', 'no.', 0.75)
        if t > k: x, y = scr(-42.0, 72.0, c); blit(fr, text_spr('NO', 'osw', 260, (255, 255, 255), 700, stroke=8), int(x), int(y), fade_in(t, k, 0.2), 'cm')
    if sid == 'century':
        x, y = pt(THULE, 'THULE AIR BASE', 'b' if V else 'l', USC, P - 2); a = pt(CENTURY, 'CAMP CENTURY', 't', ICE, P, fade_in(t, W_('n11', 'Century', 0.5) - 0.4, 0.3)); track(fr, glow, c, THULE, CENTURY, ease((t - W_('n11', 'dig', 0.3)) / 1.6), (235, 240, 250), -0.10)
        if t > W_('n11', 'reactor', 0.8): pulse(fr, *a, t, (130, 255, 160), 170, 3); cv2.circle(glow, (int(a[0]), int(a[1])), 46, (40, 150, 70), -1, cv2.LINE_AA)
    if sid == 'bomber':
        x, y = pt(THULE, 'THULE AIR BASE', 'r' if not V else 't', USC, P - 2); hit = (-69.35, 76.52); tc = W_('n14', 'crashes', 0.3); u = ease((t - S('n14')) / max(0.8, tc - S('n14'))); a = scr(-70.6, 76.83, c); b = scr(*hit, c)
        px_, py_ = a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u
        if t < tc: plane_icon(fr, glow, px_, py_, math.atan2(b[1] - a[1], b[0] - a[0]), (240, 240, 245), 34)
        else:
            q = t - tc; fire(fr, glow, *b, t, 15); 0 < q < 1.2 and cv2.circle(glow, (int(b[0]), int(b[1])), int(240 * q ** 0.5), tuple(int(v * (1 - q / 1.2)) for v in (255, 170, 80)), -1, cv2.LINE_AA)
            rng = np.random.default_rng(68); k = ease((t - W_('n14', 'open', 0.78)) / 2.0)
            for i in range(int(260 * k)): an = rng.random() * math.tau; r = 120 * rng.random() ** 0.6; cv2.circle(fr, (int(b[0] + r * math.cos(an)), int(b[1] + r * 0.7 * math.sin(an))), 2, (190, 255, 110), -1, cv2.LINE_AA)
            for i in range(4):
                k = fade_in(t, W_('n14', 'four', 0.5) + 0.18 * i, 0.2); an = 0.6 + i * 1.5; X_, Y_ = b[0] + 62 * math.cos(an), b[1] + 46 * math.sin(an); lost = i == 3 and t > W_('n14', 'one', 0.88)
                if k > 0: cv2.circle(fr, (int(X_), int(Y_)), 15, (90, 98, 112) if lost else (255, 214, 60), -1 if not lost else 3, cv2.LINE_AA); lost and blit(fr, text_spr('?', 'osw', 46, (255, 255, 255), 700), int(X_), int(Y_), 1, 'cm')
    if sid == 'jan26':
        x, y = pt(NUUK, 'NUUK', 'l' if not V else 't', AMBER, P - 2); k = fade_in(t, W_('n16', 'military', 0.7), 0.3)
        if k > 0: a = scr(-52.0, 41.0, c) if not V else scr(-50.0, 45.0, c); track(fr, glow, c, (-68.0, 40.0), (-49.0, 61.0), ease((t - W_('n16', 'military', 0.7)) / 1.8), USC, 0.12, 5, 9, 14)
        for i, (p, nm, w, f) in enumerate(((COPEN, 'DENMARK', 'Denmark', .05), (PARIS, 'FRANCE', 'France', .3), ((13.4, 52.5), 'GERMANY', 'Germany', .4), ((18.07, 59.33), 'SWEDEN', 'Sweden', .5))):
            q = W_('n17', w, f); u = ease((t - q) / 2.2)
            if t > q: a = scr(*p, c); on_screen(*a) and pin(fr, *a, nm, P - 6, 'r' if not V else ('b' if i in (1, 2) else 't'), color=BL, alpha=fade_in(t, q, 0.3)); h_ = track(fr, glow, c, p, (-50.6 + i * 0.4, 64.6 + 0.5 * i), u, EUC, -0.10 - 0.03 * i, 2, 0); u < 1 and plane_icon(fr, glow, *h_, math.pi + 0.35, (200, 225, 255), 18)
    if sid == 'runways':
        for i, (p, nm) in enumerate(((KANGER, 'KANGERLUSSUAQ'), (NUUK, 'NUUK'))):
            x, y = pt(p, nm, 'r' if not V else 'b', AMBER, P); k = fade_in(t, W_('n18', 'Explosives', 0.45) + 0.4 * i, 0.3); an = -0.35 + 0.8 * i; L = 74
            a, b = (int(x - L * math.cos(an)), int(y - 50 - L * math.sin(an))), (int(x + L * math.cos(an)), int(y - 50 + L * math.sin(an))); cv2.line(fr, a, b, (70, 78, 92), 22, cv2.LINE_AA); dashed(fr, [(a[0] + (b[0] - a[0]) * s / 20, a[1] + (b[1] - a[1]) * s / 20) for s in range(21)], (235, 235, 235), 2, 8)
            if k > 0:
                for s in (0.2, 0.5, 0.8): X_, Y_ = a[0] + (b[0] - a[0]) * s, a[1] + (b[1] - a[1]) * s; cv2.circle(fr, (int(X_), int(Y_)), 10, tuple(int(v * k) for v in RD), -1, cv2.LINE_AA); int(t * 3) % 2 and cv2.circle(glow, (int(X_), int(Y_)), 22, (150, 30, 20), -1, cv2.LINE_AA)
    if sid == 'deal26':
        for i, (p, nm, s_) in enumerate(((THULE, 'PITUFFIK', 'r' if not V else 'b'), (MESTER, 'MESTERSVIG', 'l'), (NARSAR, 'NARSARSUAQ', 'r' if not V else 'b'))):
            q = W_('n20', 'bases', 0.68) - 0.5 + 0.35 * i; x, y = pt(p, nm, s_, USC, P - 2, fade_in(t, q, 0.3)); t > q and pulse(fr, x, y, t, USC, 90, 2)
    if sid == 'vote':
        k0 = S('n25')
        for i, p in enumerate(SETTL): x, y = scr(*p, c); dot(fr, glow, x, y, 6, GOLD if t < W_('n26', 'Yes', .05) else (255, 255, 255), 0.8)
        if t >= k0 - 0.2 and t < S('n26') + 0.5:
            for i, (a, b, kd) in enumerate(BOXES):
                ts = W_('n25', 'helicopter' if kd == 'heli' else 'boat', 0.3 if kd == 'heli' else 0.4) - 0.3 + 0.1 * i; u = ease((t - ts) / 5.0)
                if t > ts: h_ = track(fr, glow, c, SETTL[a], SETTL[b], u, EUC if kd == 'heli' else (150, 235, 190), 0.12, 2, 5, 7)
            ts = W_('n25', 'dog', 0.5); u = 0.62 * ease((t - ts) / 5.0); 
            if t > ts: x, y = scr(-38.0 - 11 * u, 72.5 - 3.0 * u, c); sled(fr, x, y, 30, (30, 36, 50), -1)
        if t > S('n26'): x, y = scr(*NUUK, c); pulse(fr, x, y, t, (255, 255, 255), 130, 3); pt(NUUK, 'NUUK', 'l' if not V else 'b', RD, P)
    if sid == 'party':
        x, y = scr(*NUUK, c); rng = np.random.default_rng(57); k = 1.0
        for i in range(520): an = rng.random() * math.tau; r = 26 + 130 * rng.random() ** 0.7; cv2.circle(fr, (int(x + r * math.cos(an) + 4 * math.sin(t * 5 + i)), int(y + r * .7 * math.sin(an) + 4 * math.cos(t * 6 + i))), 2, (255, 196, 130) if i % 3 else (255, 255, 255), -1, cv2.LINE_AA)
        k = fade_in(t, W_('n27', 'Aviaja', 0.15), 0.3); pt((NUUK[0] - 0.012, NUUK[1]), 'AVIAJA · 36', 'l' if not V else 't', EUC, P, k); k = fade_in(t, W_('n27', 'Malik', 0.6), 0.3); pt((NUUK[0] + 0.014, NUUK[1] - 0.002), 'MALIK', 'r' if not V else 'b', USC, P, k)
    if sid == 'offer':
        u = ease((t - S('n29')) / 6); rng = np.random.default_rng(1)
        for i, p in enumerate(SETTL): x, y = scr(*p, c); dot(fr, glow, x, y, 7, GOLD, 0.9); pulse(fr, x, y, t + i * 0.3, GOLD, 44, 1)
    if sid == 'south':
        u = 0.04 + 0.93 * ease((t - S('n33') - 0.6) / max(3, S('ch7') - S('n33') - 1.2)); q = [scr(*path_pt(COASTW, u * s / 60), c) for s in range(61)]; dashed(fr, q, USC, 3, 9); x, y = q[-1]; shipicon(fr, x, y, 34 if not V else 30, (255, 225, 205)); pulse(fr, x, y, t, USC, 110); pt(THULE, 'AMERICAN BASE', 'r' if not V else 'b', USC, P - 4); pt(NUUK, 'NUUK', 'r', AMBER, P)
    if sid in ('council',):
        for p in CAP.values(): x, y = scr(*p, c); dot(fr, glow, x, y, 5, (190, 215, 255), 0.7)
    if sid == 'three':
        rt_ = [(8.0, 55.3), (3.0, 58.0), (-8.0, 61.0), (-25.0, 60.5), (-40.0, 58.6), (-50.0, 61.5), (-52.6, 63.9)]; u = 0.05 + 0.55 * ease((t - W_('n37', 'three', 0.5)) / max(3, S('n39') - W_('n37', 'three', 0.5)))
        q = [scr(*path_pt(rt_, u * s / 60), c) for s in range(61)]
        if t > W_('n37', 'three', 0.5):
            dashed(fr, q, EUC, 3, 9)
            for i in range(3): x, y = scr(*path_pt(rt_, max(0, u - 0.05 * i)), c); shipicon(fr, x, y, 26 if V else 24, (200, 222, 255), -1); cv2.circle(glow, (int(x), int(y)), 18, (40, 80, 170), -1, cv2.LINE_AA)
        x, y = scr(31.0, 43.6, c); on_screen(x, y) and pin(fr, x, y, 'THE REST OF THE FLEET', P - 6, 'b' if V else 'l', color=BL, alpha=fade_in(t, W_('n37', 'Black', 0.3), 0.3) * (1 - fade_in(t, S('n38'), 0.3)))
        pt(NUUK, 'NUUK', 't' if V else 'l', AMBER, P - 2)
        if t > S('n38'): [pt(p, n_, s_, GREEN, P - 6, fade_in(t, W_('n38', w, f), 0.3)) for p, n_, s_, w, f in ((COPEN, 'FUEL', 'r' if not V else 'b', 'fuel', .6), ((-6.8, 62.0), 'HARBOURS', 'b', 'harbours', .72), ((-30.0, 60.5), 'ICE MAPS', 'b', 'maps', .9))]
    if sid in ('flowers', 'moscow2'):
        x, y = pt(MOSCOW, 'MOSCOW', 'b', RD, P); pulse(fr, x, y, t, RD, 130, 3)
        if sid == 'flowers':
            track(fr, glow, c, MOSCOW, NUUK, ease((t - W_('n39', 'flowers', 0.9) + 0.4) / 2.0), (255, 150, 190), 0.16, 3, 9)
            if t > S('n40'):
                q = scr(30.8, 43.6, c); on_screen(*q) and pin(fr, *q, 'LOOK HERE', P - 2, 'b', color=RD, alpha=fade_in(t, W_('n40', 'Look', 0.6), 0.3)); g = scr(-42.0, 70.0, c); on_screen(*g) and pin(fr, *g, 'NOT AT THE ICE', P - 2, 'b' if not V else 't', color=ICE, alpha=fade_in(t, W_('n40', 'not', 0.8), 0.3))
                for kt in KNOCK:
                    if 0 <= t - kt < 2.0: cv2.circle(fr, (int(q[0]), int(q[1])), int(300 * (t - kt) / 2), tuple(int(v * (1 - (t - kt) / 2)) for v in (255, 140, 115)), 5, cv2.LINE_AA)
        else:
            a, b = scr(*WASH, c), scr(*BRUX, c); on_screen(*a, 200) and pt(WASH, 'AMERICA', 'b' if V else 'r', USC, P - 2); pt(BRUX, 'EUROPE', 'b', BL, P - 2); m = pt(NUUK, 'NUUK', 't', AMBER, P - 4); dashed(fr, [tuple(q) for q in bez(m, a, 0.14, 60)[::2]], USC, 3, 9); dashed(fr, [tuple(q) for q in bez(m, b, -0.14, 60)[::2]], EUC, 3, 9)
    if sid in ('dusk', 'block', 'berg'):
        x, y = pt(NUUK, 'NUUK', 'r' if not V else 't', AMBER, P)
        if sid in ('block', 'berg'):
            a = scr(*US_P, c); shipicon(fr, *a, 26, (255, 205, 170)); cv2.circle(glow, (int(a[0]), int(a[1])), 26, (120, 60, 24), -1, cv2.LINE_AA)
            u = 0.10 + 0.62 * ease((t - W_('n42', 'comes', 0.38)) / max(4, S('ch9') * 0 + E('it1') - W_('n42', 'comes', 0.38))) if sid == 'block' else 1.0
            b = scr(*path_pt(SEA_IN, u), c); k = fade_in(t, W_('n42', 'Ventotene', 0.30), 0.3) if sid == 'block' else 1
            pin(fr, a[0], a[1] + 14, 'AMERICAN DESTROYER' if sid == 'block' else 'MALIK', P - 6, 'r' if not V else 'b', color=USC, alpha=1)
            if k > 0:
                q = [scr(*path_pt(SEA_IN, u * s / 50), c) for s in range(51)]; dashed(fr, q, tuple(int(v * k) for v in EUC), 2, 8); shipicon(fr, *b, 26, tuple(int(v * k) for v in (200, 222, 255))); cv2.circle(glow, (int(b[0]), int(b[1])), 26, tuple(int(v * k) for v in (30, 64, 140)), -1, cv2.LINE_AA); pin(fr, b[0], b[1] + 14, 'VENTOTENE' if sid == 'block' else 'AVIAJA', P - 6, 'l' if not V else 'b', color=EUC, alpha=k)
            if sid == 'berg':
                rng = np.random.default_rng(1); g = scr(-51.95, 64.20, c); s_ = 60; q = np.array([(-0.9, 0.4), (-0.7, -0.3), (-0.3, -0.5), (-0.1, -1.1), (0.2, -0.8), (0.5, -0.95), (0.7, -0.2), (0.95, 0.4)]) * s_ + g; q = [tuple(p) for p in np.concatenate([np.linspace(q[i], q[(i + 1) % 8], 12, endpoint=False) for i in range(8)])]; k = 0.55 + 0.45 * math.sin(t * 3); dashed(fr, q, tuple(int(v * k) for v in ICE), 3, 7); pin(fr, g[0], g[1] + 26, 'DOES NOT EXIST', P - 4, 'b', color=ICE, alpha=fade_in(t, W_('n54', 'iceberg', 0.4), 0.3))
    if sid == 'west':
        x, y = pt(LUXB, 'LUXEMBOURG · KEY ROOM', 'l' if not V else 'b', RD, P); pulse(fr, x, y, t, RD, 130, 3)
    if sid == 'last':
        u = ease((t - S('n61') - 0.4) / max(4, E('n61') - S('n61')))
        for i, (a, b, cv_) in enumerate((((-52.6, 63.9), (-73, 14), .10), ((-20, 58), (-60, 12), .08), ((-10, 45), (-55, 12), .06), ((2, 57), (-50, 10), .10), ((-60, 38), (-74, 14), .06), ((-30, 40), (-65, 11), .05), ((-9, 36), (-45, 9), .04))):
            h_ = track(fr, glow, c, a, b, u * (0.8 + 0.03 * i), USC, cv_, 2, 0); on_screen(*h_) and shipicon(fr, *h_, 20 if V else 18, (255, 220, 195), -1)
        pt(BRUX, 'BRUSSELS: "WE WON"', 'b' if V else 'r', BL, P - 4, fade_in(t, W_('n61', 'won', 0.2), 0.3) * (1 - fade_in(t, W_('n61', 'Nobody', 0.35), 0.3)))
    if sid == 'poll':
        x, y = scr(*NUUK, c); pt(NUUK, 'NUUK', 'l' if not V else 'b', AMBER, P)
