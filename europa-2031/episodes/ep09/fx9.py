# ------------------------------------------------------------------ frame
AXIS41 = {'DEU', 'AUT', 'CZE', 'POL', 'FRA', 'BEL', 'NLD', 'LUX', 'DNK', 'NOR', 'ITA', 'SRB', 'GRC', 'HRV', 'SVN', 'BIH', 'MNE', 'ALB', 'MKD', 'KOS', 'HUN', 'ROU', 'BGR', 'SVK'}
EUROPE_NIGHT = ('eleven', 'holes', 'born', 'poll', 'france')


def fills_for(t, sid):
    if sid == 'axis':
        k = fade_in(t, S('n2') + 0.6, 1.2)
        return [(AXIS41, REDC, 0.34 * k)]
    if sid == 'oldnos':
        return [({'DNK'}, AMBER, 0.55 * fade_in(t, W_('n14', 'Denmark', 0.02), 0.4)), ({'FRA'}, AMBER, 0.45 * fade_in(t, W_('n14', 'France', 0.45), 0.4)),
                ({'NLD'}, AMBER, 0.55 * fade_in(t, W_('n14', 'Netherlands', 0.5), 0.4))]
    if sid == 'rule':
        k = fade_in(t, W_('n15', 'Twenty-seven', 0.5), 0.8)
        return [(set(EU27), BLUE, 0.30 * k)]
    if sid == 'moscow':
        return [(set(EU27), BLUE, 0.22), ({'RUS'}, REDC, 0.30)]
    if sid in ('phones', 'home'):
        return [(set(EU27), REDC, 0.10 + 0.10 * abs(math.sin(t * 1.6)))]
    if sid == 'hands': return [({'ROU', 'LTU', 'ITA'}, (60, 150, 90), 0.30)]
    if sid in ('sunday', 'noon'):
        return [(set(EU27) - {'HUN'}, BLUE, 0.24), ({'HUN'}, BLUE if t < S('n37') else GREY, 0.24)]
    if sid in ('eleven', 'france', 'holes', 'born', 'poll'):
        o = [(set(EU27), GREY, 0.16)]
        for iso, tk in YES.items():
            k = fade_in(t, tk, 0.35)
            if k > 0: o.append(({iso}, tuple(int(v * k + 255 * (1 - k)) for v in BLUE), 0.46 * min(1, k * 2)))
        for iso, tk in NO.items():
            k = fade_in(t, tk, 0.35)
            if k > 0: o.append(({iso}, tuple(int(v * k + 255 * (1 - k)) for v in AMBER), 0.44 * min(1, k * 2)))
        # merge countries that are already settled: fewer blends per frame
        done = {i for i, tk in YES.items() if t > tk + 0.4}; dn = {i for i, tk in NO.items() if t > tk + 0.4}
        o = [o[0]] + [x for x in o[1:] if not (x[0] & (done | dn))]
        if done: o.append((done, BLUE, 0.46))
        if dn: o.append((dn, AMBER, 0.44))
        return o
    if sid in ('law', 'last'):
        won = sid == 'last' and t >= T_WIN
        return [({'HUN'}, BLUE if won else RED_, 0.46 if won else 0.20)]
    if sid == 'train': return [({'RUS'}, REDC, 0.20)]
    return []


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
    L = lights.astype(np.float32) * (1 / 120.0)
    L *= {'axis': 0.12, 'island': 0.35, 'boat': 0.25, 'eleven': 0.45, 'france': 0.5, 'holes': 0.45, 'born': 0.8, 'poll': 0.6, 'queue': 0.05, 'square': 0.05, 'open': 0.42, 'horns': 0.5, 'light': 0.2, 'convention': 0.3, 'law': 0.6, 'rule': 0.6,
          'oldnos': 0.45, 'potsdam': 0.45, 'crane': 0.42, 'phones': 0.7, 'home': 0.5}.get(sid, 0.9)
    f = fr.astype(np.float32) / 255 + L
    fr = (np.clip(f, 0, 1) * 255).astype(np.uint8)
    cv2.polylines(fr, scr_polys(ALL, c), True, BORDER, 1, cv2.LINE_AA)
    glow = np.zeros_like(fr)
    if sid in ('born', 'poll') or (sid == 'last' and t >= T_WIN):     # the new border: one bright line around the twenty
        k = 1.0 if sid != 'born' else fade_in(t, S('n64') + 0.4, 1.0)
        ps = scr_polys(set(YES), c)
        if sid == 'last': ps, k = scr_polys({'HUN'}, c), fade_in(t, T_WIN, 0.4)
        cv2.polylines(fr, ps, True, tuple(int(v * k + b * (1 - k)) for v, b in zip((130, 175, 255), BORDER)), 2, cv2.LINE_AA)
        cv2.polylines(glow, ps, True, tuple(int(v * k * 0.8) for v in (60, 110, 230)), 3, cv2.LINE_AA)
    scene_fx(fr, glow, sid, t, c)
    fr = cv2.add(fr, cv2.GaussianBlur(glow, (0, 0), 9 if V else 8))
    fr = rotate(fr, scene_angle(sc, t))
    dim = 0.0
    if sid == 'convention': dim = 0.35
    if sid == 'phones' and t >= S('n21') - 0.3: dim = 0.25 * fade_in(t, S('n21') - 0.3, 0.4)
    if sid == 'last' and t < T_WIN: dim = 0.35 * fade_in(t, S('n58'), 1.0)
    if dim > 0: fr = (fr.astype(np.float32) * (1 - dim)).astype(np.uint8)
    if sid == 'axis' or sid == 'island' or sid == 'boat':             # real history: slightly desaturated
        g = fr.mean(2, keepdims=True); fr = (fr.astype(np.float32) * 0.62 + g * np.array([1.06, 1.0, 0.90], np.float32) * 0.38).clip(0, 255).astype(np.uint8)
    fr = (fr.astype(np.float32) * VIG).astype(np.uint8)
    for t0, sids in ((T_FR, ('france',)), (T_WIN, ('last',))):        # the two decisive numbers: a short blue flash
        if sid in sids and t0 <= t < t0 + 1.2:
            k = 0.40 * (1 - ease((t - t0) / 1.2))
            fr = (fr.astype(np.float32) * (1 - k) + np.array([70, 135, 255], np.float32) * k).astype(np.uint8)
    if sid == 'hands' and t >= S('n32') - 0.2: rain(fr, t, fade_in(t, S('n32') - 0.2, 0.6))
    overlays(fr, t, sid, c)
    return fr


_RAIN = np.random.default_rng(3).random((260, 3))


def rain(fr, t, a):
    ov = fr.copy()
    for x, y, v in _RAIN:
        yy = int(((y + t * (0.9 + 0.7 * v)) % 1.0) * (H + 80)) - 40; xx = int(x * (W + 60) - 0.12 * yy)
        cv2.line(ov, (xx, yy), (xx - 5, yy + 26 + int(18 * v)), (170, 190, 220), 1, cv2.LINE_AA)
    cv2.addWeighted(ov, 0.42 * a, fr, 1 - 0.42 * a, 0, fr)


def pulse(fr, x, y, t, col, r=70, n=2):
    for k in range(n):
        q = ((t * 45 + k * r / n) % r)
        cv2.circle(fr, (int(x), int(y)), int(q) + 10, tuple(int(v * (1 - q / r)) for v in col), 2, cv2.LINE_AA)


def dot(fr, glow, x, y, r, col, g=1.0):
    cv2.circle(fr, (int(x), int(y)), int(r), col, -1, cv2.LINE_AA)
    if g > 0: cv2.circle(glow, (int(x), int(y)), int(r * 1.7), tuple(int(v * 0.6 * g) for v in col), -1, cv2.LINE_AA)


# ---- the lines of people: along the streets, from the door outwards (lon/lat), true to scale
def _local(p, ang):
    ca, sa = math.cos(ang), math.sin(ang); kx = 111.32 * math.cos(math.radians(p[1]))
    return lambda a, b: (p[0] + (a * ca - b * sa) / kx, p[1] + (a * sa + b * ca) / 110.57)


def _snake(p, legs, ang, leg=0.42, gap=0.15):
    """a line of people folded along the street grid: legs of 420 m, 150 m apart; (0, 0) is the door"""
    f, out, x, y = _local(p, ang), [], -leg / 2, 0.0
    out.append((x, y))
    for k in range(legs):
        x = -x; out.append((x, y))
        if k < legs - 1: y -= gap; out.append((x, y))
    return [f(a, b) for a, b in out]


A_BUDA, A_CONST = 0.22, -0.18
SQUARE = (28.6525, 44.1790)
Q_BUDA = _snake(SCHOOL, 4, A_BUDA)          # 2.1 km
Q_CONST = _snake(SQUARE, 5, A_CONST)


def streets(fr, glow, c, p, ang, seed=4):
    """a schematic street grid with lit windows"""
    f = _local(p, ang); rng = np.random.default_rng(seed)
    for k in range(-12, 13):
        for a0, a1, b0, b1 in ((-2.2, 2.2, k * 0.15, k * 0.15), (k * 0.21, k * 0.21, -2.2, 2.2)):
            q = [tuple(int(v) for v in scr(*f(a, b), c)) for a, b in ((a0, b0), (a1, b1))]
            cv2.line(fr, q[0], q[1], (44, 52, 70), 16, cv2.LINE_AA); cv2.line(fr, q[0], q[1], (58, 67, 88), 2, cv2.LINE_AA)
    for a, b, v in rng.uniform(-1, 1, (900, 3)):
        a, b = a * 1.9, b * 1.9
        if abs((b / 0.15) - round(b / 0.15)) < 0.13 or abs((a / 0.21) - round(a / 0.21)) < 0.10: continue
        x, y = scr(*f(a, b), c)
        if on_screen(x, y): cv2.rectangle(fr, (int(x) - 3, int(y) - 3), (int(x) + 3, int(y) + 3), (150, 120, 70) if v > 0 else (92, 84, 70), -1)


ISLAND = [(13.409, 40.789), (13.412, 40.7925), (13.4195, 40.796), (13.427, 40.8005), (13.4345, 40.804), (13.438, 40.8015), (13.4355, 40.7975), (13.429, 40.7935), (13.4215, 40.7895), (13.414, 40.7868)]
ISLET = [(13.4545 + 0.0036 * math.cos(q) , 40.7885 + 0.0024 * math.sin(q)) for q in np.linspace(0, math.tau, 13)[:-1]]


def islands(fr, glow, c, t, lit=1.0):
    """Ventotene and Santo Stefano (too small for the base map): simplified outline"""
    for sh_ in (ISLAND, ISLET):
        q = np.round([scr(lo, la, c) for lo, la in sh_]).astype(np.int32)
        cv2.polylines(fr, [q], True, (26, 38, 60), 26, cv2.LINE_AA)
        cv2.fillPoly(fr, [q], (44, 50, 60), cv2.LINE_AA); cv2.polylines(fr, [q], True, (128, 138, 156), 2, cv2.LINE_AA)
    rng = np.random.default_rng(2)
    for i in range(46):
        k = rng.random(); a = 13.412 + 0.024 * k + rng.normal(0, 0.0012); b = 40.7893 + 0.0125 * k + rng.normal(0, 0.0009)
        x, y = scr(a, b, c); dot(fr, glow, x, y, 3, (230, 190, 120), 0.5 * lit * (0.7 + 0.3 * math.sin(t * 1.3 + i)))


def crowd(fr, glow, c, path, t, u_end, n=260, col=(255, 214, 120), r=4, last=None):
    """people standing in the line; the line moves slowly towards the door"""
    q = [scr(lo, la, c) for lo, la in path]
    pts = np.array(q, float); seg = np.hypot(*(pts[1:] - pts[:-1]).T); cum = np.r_[0, np.cumsum(seg)]; L = cum[-1]
    cv2.polylines(fr, [np.round(pts).astype(np.int32)], False, (72, 66, 52), 16, cv2.LINE_AA)
    at = lambda s: (np.interp(s, cum, pts[:, 0]), np.interp(s, cum, pts[:, 1]))
    step = L / n; off = (t * step * 0.55) % step
    rng = np.random.default_rng(12); jit = rng.normal(0, 3.2, (n + 1, 2)); tone = rng.random(n + 1)
    for i in range(n, -1, -1):
        s = i * step - off
        if s < 0 or s > L * u_end: continue
        x, y = at(s); v = 0.65 + 0.35 * tone[i]
        cv2.circle(fr, (int(x + jit[i, 0]), int(y + jit[i, 1])), r, tuple(int(k * v) for k in col), -1, cv2.LINE_AA)
        if i % 3 == 0: cv2.circle(glow, (int(x), int(y)), r + 3, tuple(int(k * 0.35) for k in col), -1)
    return at(0), at(L * u_end)


TRAIN = [(44.5, 57.6), (41.0, 57.3), (38.9, 56.9), (35.9, 56.85), (33.0, 56.6), (30.5, 56.33), (28.4, 56.8)]
_REGPOP = np.random.default_rng(8)


def scene_fx(fr, glow, sid, t, c):
    BL, RD = (60, 130, 245), RED_
    def pt(p, txt, side='r', col=BL, sz=P - 2, a=1.0):
        x, y = scr(*p, c)
        if a > 0 and on_screen(x, y): pin(fr, x, y, txt, sz, side, color=col, alpha=a)
        return x, y
    if sid == 'open':
        x, y = pt(SCHOOL, 'BUDAPEST · 23:41', 'r' if not V else 'b', RD, P); pulse(fr, x, y, t, RD, 120)
    if sid == 'axis':
        x, y = pt(VENTO, 'VENTOTENE', 'l' if not V else 'b', AMBER, P, fade_in(t, W_('n2', 'Ventotene', 0.55), 0.4))
        if t >= W_('n2', 'Ventotene', 0.55): pulse(fr, x, y, t, AMBER, 110)
    if sid in ('island', 'convention', 'light'): islands(fr, glow, c, t, 0.5 if sid == 'light' else 1.0)
    if sid == 'island':
        x, y = pt((13.4365, 40.8036) if V else (13.4245, 40.7862), 'VENTOTENE' if V else 'VENTOTENE · PRISONERS OF MUSSOLINI', 'r' if V else 'b', AMBER, P - 4)
    if sid == 'boat':
        a, b = VENTO, GAETA
        pt(a, 'VENTOTENE', 'b', AMBER, P - 2); u = ease((t - W_('n5', 'smuggles', 0.65)) / 3.0)
        k = fade_in(t, W_('n5', 'mainland', 0.9), 0.4)
        pt(b, 'MAINLAND ITALY', 't', (255, 255, 255), P - 4, k)
        q = [(a[0] + (b[0] - a[0]) * i / 40 + 0.10 * math.sin(math.pi * i / 40), a[1] + (b[1] - a[1]) * i / 40) for i in range(41)]
        if u > 0:
            m = max(2, int(41 * u)); dashed(fr, [scr(lo, la, c) for lo, la in q[:m]], (255, 230, 170), 3, 10)
            x, y = scr(*q[m - 1], c); dot(fr, glow, x, y, 9, (255, 240, 200))
    if sid == 'ferry':
        v0 = scr(*VENTO, c)
        for i, p in enumerate(EU27.values()):
            u = ease((t - S('n7') - 0.8 - 0.09 * i) / 3.2); x, y = scr(*p, c)
            dot(fr, glow, x, y, 5, (120, 170, 255), 0.7)
            if u > 0:
                pth = bez((x, y), v0, 0.12, 60); m = max(2, int(60 * u)); dashed(fr, [tuple(w) for w in pth[:m:2]], (90, 150, 255), 2, 9)
                dot(fr, glow, *pth[m - 1], 5, (220, 235, 255))
        x, y = pt(VENTO, 'VENTOTENE', 'b', AMBER, P); pulse(fr, x, y, t, AMBER, 110)
    if sid == 'convention':
        pt((13.4365, 40.8036) if V else (13.4245, 40.7862), 'VENTOTENE', 'r' if V else 'b', AMBER, P - 4)
    if sid in ('rule', 'moscow'):
        for i, p in enumerate(EU27.values()):
            k = fade_in(t, W_('n15', 'Twenty-seven', 0.5) + 0.04 * i, 0.3); x, y = scr(*p, c)
            if k > 0 and on_screen(x, y): dot(fr, glow, x, y, 5, (190, 215, 255), 0.8)
    if sid == 'moscow':
        x, y = pt(MOSCOW, 'MOSCOW', 'r' if not V else 'b', RD, P); pulse(fr, x, y, t, RD, 140, 3)
    if sid == 'phones' or sid == 'home':
        m = scr(*MOSCOW, c)
        for i, p in enumerate(EU27.values()):
            t0 = (S('n19') + 1.6 if sid == 'phones' else S('n25') - 1) + 0.10 * i; x, y = scr(*p, c)
            if t < t0 or not on_screen(x, y): continue
            for k in range(2):
                q = ((t - t0) * 38 + 24 * k) % 48
                cv2.circle(fr, (int(x), int(y)), int(q) + 6, tuple(int(v * (1 - q / 48)) for v in RD), 2, cv2.LINE_AA)
            dot(fr, glow, x, y, 6, (255, 120, 100))
    if sid == 'fakemihai':
        x, y = pt(CONST, 'CONSTANȚA', 'b', RD, P)
        n = int(420 * ease((t - S('fk1')) / 9.0)); rng = np.random.default_rng(21)
        for i in range(n):            # phones light up across Romania
            r_ = rng.normal(0, 1, 2); xx, yy = scr(26.0 + 1.7 * r_[0], 45.2 + 1.0 * r_[1], c)
            if on_screen(xx, yy): dot(fr, glow, xx, yy, 3, (255, 130, 105), 0.5 if i % 4 == 0 else 0)
        pulse(fr, x, y, t, RD, 160, 3)
    if sid == 'crane':
        x, y = pt((28.655, 44.125), 'MIHAI · CRANE 7', 'r' if not V else 't', GREEN, P); pulse(fr, x, y, t, GREEN, 100)
    if sid == 'square':
        u = 0.03 + 0.97 * ease((t - S('ro1') + 0.5) / (E('n30') - S('ro1')))
        streets(fr, glow, c, SQUARE, A_CONST)
        d, e = crowd(fr, glow, c, Q_CONST, t, u, 330, (255, 214, 120), 4)
        pin(fr, d[0], d[1], 'THE REAL MIHAI', P, 't', color=GREEN); pulse(fr, d[0], d[1], t, GREEN, 90)
    if sid == 'hands':
        for p, nm, k0, sd in ((CONST, 'MIHAI · CONSTANȚA', S('n31') - 1, 'r' if not V else 'b'), (VILNIUS, 'RŪTA · VILNIUS', W_('n31', 'Vilnius', 0.05), 'r' if not V else 't'), (NAPLES, 'NAPLES', W_('n31', 'Naples', 0.4), 'b')):
            x, y = pt(p, nm, sd, GREEN, P - 2, fade_in(t, k0, 0.3))
            if t >= k0: pulse(fr, x, y, t, GREEN, 110)
    if sid in ('sunday', 'noon'):
        for i, (iso, p) in enumerate(EU27.items()):
            x, y = scr(*p, c); k = fade_in(t, S('n33') + 0.4 + 0.05 * i, 0.3)
            if k > 0 and on_screen(x, y): dot(fr, glow, x, y, 6, (150, 225, 170) if iso != 'HUN' or t < S('n37') else (200, 205, 214), 0.8)
    if sid == 'noon':
        x, y = pt(PARIS, 'PARIS · CLAIRE', 'b' if V else 'l', BL, P - 2, _win(t, S('n36') + 0.2, S('n36b') + 0.1))
        pt(TALLINN, 'TALLINN · SNOW', 'b' if V else 'r', (220, 235, 255), P - 4, _win(t, S('n36b') + 0.2, S('n37') + 0.1))
        pt(NICOSIA, 'NICOSIA · 24°C', 'l', AMBER, P - 4, _win(t, W_('n36b', 'Nicosia', 0.3), S('n37') + 0.1))
        if t >= W_('n37', 'twenty-six', 0.7):
            x, y = pt(BUDA, 'BUDAPEST · ?', 'b' if V else 'r', RD, P); pulse(fr, x, y, t, RD, 130, 3)
    if sid == 'potsdam':
        x, y = pt(POTSDAM, 'POTSDAM · LENA', 'r' if not V else 't', GREEN, P); pulse(fr, x, y, t, GREEN, 110)
    if sid == 'france':
        if t < T_FR: x, y = pt(PARIS, 'FRANCE · ?', 'r', (200, 205, 214), P); pulse(fr, x, y, t, (255, 255, 255), 130, 3)
        else: pt(PARIS, 'FRANCE · 51.3% YES', 'r', BL, P)
    if sid == 'holes':
        # percentages of the two spoken results only; the others carry their name
        for iso, nm, sd in (('DNK', 'DENMARK · 50.7% NO', 't'), ('NLD', 'NETHERLANDS · NO', 'l' if not V else 't'), ('AUT', 'AUSTRIA · NO', 'b'), ('IRL', 'IRELAND · NO', 'l' if not V else 'r'), ('MLT', 'MALTA · NO', 'r'),
                            ('CZE', 'CZECHIA · NO', 't'), ('SVK', 'SLOVAKIA · NO', 'r')):
            if t >= NO[iso] and t < S('n47b') + 0.2: pt(EU27[iso], nm, sd, AMBER, P - 6, fade_in(t, NO[iso], 0.25))
        if t >= W_('n48', 'One', 0.7):
            x, y = pt(BUDA, 'HUNGARY · ?', 'r' if not V else 'b', RD, P); pulse(fr, x, y, t, RD, 140, 3)
    if sid == 'law':
        x, y = pt(BUDA, 'BUDAPEST', 't', (255, 255, 255), P - 4)
        if t >= S('n53'):            # people come out
            n = int(300 * ease((t - S('n53')) / 5.0)); rng = np.random.default_rng(31)
            for i in range(n):
                r_ = rng.normal(0, 1, 2); xx, yy = scr(19.4 + 1.1 * r_[0], 47.1 + 0.42 * r_[1], c)
                if on_screen(xx, yy): dot(fr, glow, xx, yy, 4, (255, 214, 120), 0.6 if i % 3 == 0 else 0)
    if sid == 'queue':
        u = 1.0 - 0.30 * (t - S('n55')) / (E('hu1') - S('n55'))
        streets(fr, glow, c, SCHOOL, A_BUDA, 9)
        d, e = crowd(fr, glow, c, Q_BUDA, t, u, 300, (255, 214, 120), 4)
        pin(fr, d[0], d[1], 'SCHOOL · POLLING STATION', P - 4, 't', color=RD)
        k = fade_in(t, S('n56') + 0.2, 0.3)
        if k > 0: pin(fr, e[0], e[1], 'ESZTER · THE LAST ONE', P - 2, 'b', color=CYAN, alpha=k); pulse(fr, e[0], e[1], t, CYAN, 100)
    if sid == 'last':
        x, y = pt(BUDA, 'BUDAPEST', 't', BL if t >= T_WIN else RD, P - 2); pulse(fr, x, y, t, BL if t >= T_WIN else RD, 160, 3)
        if t >= T_WIN:
            for k in range(3):
                q = (t - T_WIN) * 520 - 160 * k
                if 0 < q < 2200: cv2.circle(glow, (int(x), int(y)), int(q), (40, 80, 170), 10, cv2.LINE_AA)
    if sid == 'horns':
        rng = np.random.default_rng(17)
        for i in range(16):
            xx, yy = scr(28.66 + 0.16 * rng.random(), 44.08 + 0.12 * rng.random(), c)
            q = (t * 70 + 29 * i) % 110
            cv2.circle(fr, (int(xx), int(yy)), int(q) + 6, tuple(int(v * (1 - q / 110)) for v in (255, 220, 140)), 2, cv2.LINE_AA); dot(fr, glow, xx, yy, 5, (255, 225, 160))
        pt((28.655, 44.125), 'CONSTANȚA · MIHAI', 'l' if not V else 't', GREEN, P)
    if sid == 'light':
        x, y = pt((13.4245, 40.7955), 'VENTOTENE', 'b', AMBER, P); b = 0.8 + 0.2 * math.sin(t * 2)
        cv2.circle(glow, (int(x), int(y)), int(60 * b), (255, 190, 90), -1, cv2.LINE_AA); cv2.circle(fr, (int(x), int(y)), 9, (255, 240, 200), -1, cv2.LINE_AA)
    if sid == 'train':
        q = [scr(lo, la, c) for lo, la in TRAIN]
        cv2.polylines(fr, [np.round(np.array(q)).astype(np.int32)], False, (120, 90, 90), 3, cv2.LINE_AA)
        u = 0.18 + 0.42 * (t - S('n65')) / (S('n66') - S('n65'))
        for k in range(9):
            x, y = scr(*path_pt(TRAIN, u - 0.011 * k), c); dot(fr, glow, x, y, 7 if k == 0 else 5, (255, 110, 90) if k else (255, 220, 200))
        pt((41.0, 57.3), 'RUSSIA · 03:30', 't', RD, P - 2)
    if sid in ('born', 'poll'):
        for iso, p in EU27.items():
            x, y = scr(*p, c)
            if on_screen(x, y): dot(fr, glow, x, y, 5, (190, 215, 255) if iso in YES else (240, 190, 110), 0.7)


# ------------------------------------------------------------------ overlays
def _win(t, t0, t1, d=0.35): return fade_in(t, t0, d) * (1 - fade_in(t, t1 - d, d))


def tally(fr, t, t0, t1, x=None):
    """the scoreboard: 27 boxes, blue = yes, amber = no, and the line at twenty"""
    a = _win(t, t0, t1)
    if a <= 0: return
    y_, n_ = n_yes(t), n_no(t)
    w, h = (1000, 214) if V else (660, 190); x = (40 if V else (W - w - 40 if x is None else x)); y = 500 if V else 206
    rect(fr, x, y, x + w, y + h, (6, 9, 15), 0.90 * a); rect(fr, x, y, x + w, y + 5, VBLUE, a)
    big = 74 if V else 62
    blit(fr, text_spr('YES', 'osw', 34, VBLUE, 600, track=1), x + 22, y + 20, a); blit(fr, text_spr(str(y_), 'osw', big, (255, 255, 255), 700), x + 92, y + 2, a)
    blit(fr, text_spr('NO', 'osw', 34, AMBER, 600, track=1), x + w - 22, y + 20, a, 'rt'); blit(fr, text_spr(str(n_), 'osw', big, (255, 255, 255), 700), x + w - 80, y + 2, a, 'rt')
    blit(fr, text_spr('20 NEEDED', 'mono', 24, (190, 196, 206), 500), x + w // 2, y + 30, a, 'ct')
    m = 22; cw = (w - 2 * m) / 27; yy = y + (108 if V else 92); hh = 54 if V else 50
    for i in range(27):
        col = VBLUE if i < y_ else AMBER if i >= 27 - n_ else (46, 52, 66)
        rect(fr, x + m + i * cw + 2, yy, x + m + (i + 1) * cw - 2, yy + hh, col, a)
    lx = x + m + 20 * cw
    rect(fr, lx - 2, yy - 12, lx + 2, yy + hh + 12, (255, 255, 255), a)
    blit(fr, text_spr('20', 'mono', 20, (255, 255, 255), 500), lx, yy + hh + 14, a, 'ct')


def turnbar(fr, t, t0, t1, big=False):
    """Hungarian turnout and the 50% line"""
    a = _win(t, t0, t1)
    if a <= 0: return
    v = turnout(t); ok = t >= T_WIN and S('title') < t
    w, h = (1000, 300) if V else ((1100, 330) if big else (700, 250)); x = 40 if V else ((W - w) // 2 if big else W - w - 40); y = 500 if V else (300 if big else 206)
    col = VBLUE if ok else RED_
    rect(fr, x, y, x + w, y + h, (6, 9, 15), 0.90 * a); rect(fr, x, y, x + w, y + 5, col, a)
    blit(fr, text_spr('TURNOUT · VALID BALLOTS · HUNGARY', 'osw', 30, (200, 206, 216), 600, track=1), x + 24, y + 18, a)
    blit(fr, text_spr('SIMULATED', 'mono', 18, (150, 158, 172), 500), x + w - 22, y + 26, a, 'rt')
    sz = 150 if big and not V else 128 if V else 104
    blit(fr, text_spr(f'{v:.1f}%', 'osw', sz, col if ok else (255, 255, 255), 700), x + 24, y + 50, a)
    # bar runs from 25% to 55%, so the last decimals are visible
    X = lambda q: x + 24 + (w - 48) * min(max((q - 25) / 30, 0), 1); yb = y + h - 58
    rect(fr, x + 24, yb, x + w - 24, yb + 26, (46, 52, 66), a); rect(fr, x + 24, yb, X(v), yb + 26, col, a)
    rect(fr, X(50) - 2, yb - 16, X(50) + 2, yb + 38, (255, 255, 255), a)
    blit(fr, text_spr('50% NEEDED', 'mono', 24, (255, 255, 255), 500), X(50) + 8, yb - 50, a, 'rt')


def voicemsg(fr, t, t0, t1, tag, name, views, v_t0, v_t1, stamp_t=1e9):
    """a voice message with a waveform, a counter and the A.I. FAKE stamp"""
    a = _win(t, t0, t1)
    if a <= 0: return
    w, h = (960, 400) if V else (860, 380); x, y = (60, 520) if V else (90, 210)
    rect(fr, x, y, x + w, y + h, (14, 18, 28), 0.94 * a); rect(fr, x, y, x + w, y + 6, RED_, a)
    blit(fr, text_spr(tag, 'mono', 24, RED_, 500), x + 30, y + 26, a)
    blit(fr, text_spr(name, 'osw', 40, (255, 255, 255), 600), x + 30, y + 62, a)
    n = 58
    for i in range(n):
        v = abs(math.sin(i * 0.9) * math.sin(i * 0.37 + 1)) * (0.55 + 0.45 * math.sin(t * 8 + i * 0.8)); hh = 12 + 105 * v; bx = x + 34 + i * (w - 68) / n
        on = i / n < ((t - t0) / 6.0) % 1.0
        rect(fr, bx, y + 220 - hh / 2, bx + 8, y + 220 + hh / 2, RED_ if on else (96, 104, 122), a)
    vv = views * ease((t - v_t0) / (v_t1 - v_t0))
    if views and t >= v_t0: blit(fr, text_spr(f'PLAYED ON {fmt(round(vv / 1e4) * 1e4)} PHONES', 'mono', 26, AMBER, 500), x + 30, y + h - 56, a)
    if t >= stamp_t:
        s_ = Image.new('RGBA', (560, 170), (0, 0, 0, 0)); d = ImageDraw.Draw(s_)
        d.rectangle([10, 10, 548, 158], fill=(14, 18, 28, 210), outline=(235, 40, 35, 255), width=10)
        d.text((280, 82), 'A.I. FAKE', font=font('osw', 100, 700), fill=(235, 40, 35, 255), anchor='mm')
        blit(fr, np.array(s_.rotate(7, expand=True, resample=Image.BICUBIC)), x + w // 2, y + 220, a * fade_in(t, stamp_t, 0.2), 'cm')


def paper(fr, t, title, sub, items, marks, t0, t1, stamp=None, stamp_t=1e9):
    if t < t0 or t > t1 + 0.4: return
    a = fade_in(t, t0, 0.5) * (1 - fade_in(t, t1, 0.4))
    n = len(items); step = 108 if V else 92
    w, h = (960, 200 + step * n) if V else (900, 190 + step * n)
    x, y = ((W - w) // 2 if V else 90), (510 if V else 206)
    rect(fr, x + 14, y + 14, x + w + 14, y + h + 14, (0, 0, 0), 0.5 * a); rect(fr, x, y, x + w, y + h, (236, 232, 222), a)
    ink, grey = (30, 30, 34), (90, 90, 96)
    blit(fr, text_spr(title, 'osw', 48, ink, 700), x + 50, y + 34, a); blit(fr, text_spr(sub, 'mono', 20, grey, 500), x + 52, y + 104, a)
    for i, it in enumerate(items):
        k = fade_in(t, marks[i], 0.3)
        for j, ln in enumerate(wrap(it, 'mont', 34, w - 110)[:2]): blit(fr, text_spr(ln, 'mont', 34, ink, 800), x + 56, y + 162 + i * step + j * 42, a * k)
    if t >= stamp_t and stamp:
        s_ = Image.new('RGBA', (620, 190), (0, 0, 0, 0)); d = ImageDraw.Draw(s_)
        d.rectangle([12, 12, 608, 178], outline=(200, 25, 25, 255), width=10); d.text((310, 92), stamp, font=font('osw', 96, 700), fill=(200, 25, 25, 255), anchor='mm')
        blit(fr, np.array(s_.rotate(9, expand=True, resample=Image.BICUBIC)), x + w // 2, y + h // 2 + 50, a * fade_in(t, stamp_t, 0.2), 'cm')


NOTE_89 = [(S('n6') + 1.6, 'REFERENDUM · REAL', '18 JUN 1989', 'Italy: 88% say yes', 'A mandate for the European Parliament to draft a constitution.', (60, 130, 245))]
NOTE_SK = [(S('n21') + 1.6, 'HISTORY · REAL', 'SEPT 2023', 'Slovakia: fake audio before the vote', 'Two days before the election, during the media silence. Both people on it called it a fake.', RED_)]
NOTE_38 = [(S('n35') + 1.0, 'HISTORY · REAL', '10 APR 1938', "Germany's last nationwide referendum", 'Held by the Nazi regime. None at federal level since then.', AMBER)]
NOTE_23 = [(S('n38') + 1.2, 'RULE · REAL', 'EU ELECTIONS', 'No results before 23:00', 'Countries wait until the last polling stations have closed.', (60, 130, 245))]
NOTE_LAW = [(S('n49') + 2.0, 'LAW · REAL', 'HUNGARY · ART. 8', 'Valid only above 50%', 'More than half of all voters must cast a valid ballot.', (60, 130, 245))]
NOTE_16 = [(S('n50') + 0.6, 'HISTORY · REAL', '2 OCT 2016', '98% said no. Result: invalid', 'Only about 40% of voters cast a valid ballot.', RED_)]
NOTE_18 = [(S('n54') + 1.8, 'LAW · REAL', 'HUNGARY', 'In line at 19:00? You can vote', 'Nobody new may join the line after that.', (60, 130, 245)),
           (W_('n54', 'last', 0.6), 'HISTORY · REAL', '8 APR 2018', 'Budapest: the last voter, 22:30', 'Thousands were still in line when the doors closed.', AMBER)]
POLL = [('1', 'IN', 'My country joins', (90, 160, 255)), ('2', 'OUT', 'My country stays outside', AMBER), ('3', 'NOBODY GOES TO VOTE', 'The sofa wins', (150, 158, 172))]


def overlays(fr, t, sid, c):
    global RADIO_TAG
    BLU, RD = (90, 160, 255), RED_
    wall = any(S(ids[0]) - 0.35 <= t <= E(ids[-1]) + 0.35 for ids in GRIDS.values())
    yb = 540 if V else 330
    if sid == 'open':
        tally(fr, t, S('c0b') - 0.1, S('c0d') + 0.1)
        turnbar(fr, t, S('c0d'), S('title') - 0.05)
    if sid == 'axis': big_title(fr, '92 YEARS EARLIER', 'IN A PRISON', _win(t, S('n1') + 0.4, S('n2') + 0.3), yb)
    if sid == 'island':
        paper(fr, t, 'FOR A FREE AND UNITED EUROPE', 'THE VENTOTENE MANIFESTO · 1941 · REAL', ['A. Spinelli · E. Rossi', 'One European federation'],
              [W_('n3', 'Spinelli', 0.2), W_('n3', 'united', 0.85)], S('n3') + 0.5, S('n4') - 0.05)
        big_title(fr, 'CIGARETTE PAPER', 'IN A TIN BOX', _win(t, S('n4') + 0.4, S('n5') - 0.05), yb)
    if sid == 'boat':
        big_title(fr, 'SHE SMUGGLES IT', 'OUT', _win(t, W_('n5', 'smuggles', 0.6), S('n6') + 0.1), yb)
        notif_stack(fr, t, NOTE_89, S('ch2') - 0.3)
        big_title(fr, '88% YES', 'AND THEN, NOTHING', _win(t, W_('n6', 'Eighty-eight', 0.7), S('ch2') - 0.05), 500 if V else yb)
    if sid == 'ferry': big_title(fr, '200 DELEGATES', '90 NIGHTS', _win(t, S('n7') + 2.4, S('n8') - 0.05), yb)
    if sid == 'convention':
        paper(fr, t, 'A CONSTITUTION FOR EUROPE', 'DRAFT · SIMULATED', ['One army', 'One budget', 'One president, elected by everybody'],
              [W_('n8', 'army', 0.35), W_('n8', 'budget', 0.45), W_('n8', 'president', 0.6)], S('n8') + 0.3, S('n8b') - 0.05)
        big_title(fr, '"WE HAVE SEEN', 'THE DARK"', _win(t, W_('n8b', 'We,', 0.4), S('n9') - 0.05), yb)
        paper(fr, t, 'PAGE NINE · DEFENCE', 'DRAFT · SIMULATED', ['The French bomb stays French', 'An attack on one is an attack on all'],
              [W_('n9', 'French', 0.25), W_('n9', 'attack', 0.5)], S('n9') + 0.3, S('n10') - 0.05)
        big_title(fr, 'ARTICLE 40', 'CAN YOU EVER LEAVE?', _win(t, W_('n10', 'Article', 0.3), S('n11') - 0.1), yb)
        paper(fr, t, 'ARTICLE 40 · THE DOOR', 'FINAL TEXT · SIMULATED', ['One more vote', 'Two years of waiting', 'And the country is out'],
              [W_('n11', 'One', 0.5), W_('n11', 'Two', 0.6), W_('n11', 'country', 0.85)], S('n11') + 0.6, S('ch3') - 0.35, 'REMEMBER', S('n12') + 0.1)
    if sid == 'oldnos':
        t_dk, t_fr, t_nl = W_('n14', 'Denmark', 0.02), W_('n14', 'France', 0.45), W_('n14', 'Netherlands', 0.5)
        army_panel(fr, t, 'EUROPE, REJECTED', [('dk', 'DENMARK 1992 · NO', 0, 50.7, t_dk + 1.2, t_dk + 2.2, AMBER, '%'), ('fr', 'FRANCE 2005 · NO', 0, 54.7, t_fr, t_fr + 1, AMBER, '%'),
                                                ('nl', 'NETHERLANDS 2005 · NO', 0, 61.5, t_nl + 0.4, t_nl + 1.4, AMBER, '%')], S('n14') - 0.1, S('n15') - 0.1, note='REAL RESULTS')
    if sid == 'rule':
        big_title(fr, 'ONE DAY', '27 REFERENDUMS', _win(t, W_('n15', 'One', 0.4), W_('n15', 'countries', 0.8)), yb)
        tally(fr, t, W_('n15', 'countries', 0.8) + 0.1, S('n17b') + 0.1)
        big_title(fr, 'IF FRANCE SAYS NO', 'SHE RESIGNS', _win(t, W_('n17b', 'Claire', 0.5), S('n18') - 0.05), yb)
    if sid == 'moscow': big_title(fr, 'NOT 27', 'ONLY 8 FAILURES', _win(t, W_('n18', 'They', 0.5, 2), S('ch4') - 0.05), yb)
    if sid == 'phones':
        voicemsg(fr, t, S('n20') + 0.1, S('n21') - 0.05, '27 COUNTRIES · 06:00', 'NURSE · COMMENTATOR · WAR HERO', 0, 0, 1, W_('n20', 'A.I.', 0.8))
        notif_stack(fr, t, NOTE_SK, S('n22') - 0.2)
        big_title(fr, 'THIS IS REAL', 'SLOVAKIA 2023', _win(t, W_('n21', 'Slovakia', 0.2), S('n22') - 0.05), 500 if V else yb)
    if sid == 'fakemihai':
        voicemsg(fr, t, S('fk1') - 0.3, S('n24b') - 0.05, 'INCOMING · 06:00', '"MIHAI" · CONSTANȚA', 40e6, S('n24'), S('n24') + 2.0, S('n23') + 0.4)
        big_title(fr, 'DELETED', 'BACK IN 11 MINUTES', _win(t, S('n24b') + 0.2, S('n25') - 0.05), yb)
    if sid == 'home': big_title(fr, '"STAY AT HOME"', '27 VOICES, ONE ORDER', _win(t, W_('n25', 'stay', 0.85), S('n26') + 1.0), yb); big_title(fr, 'WHY NOT', '"VOTE NO"?', _win(t, S('n26') + 1.0, S('ch5') - 0.05), yb)
    if sid == 'crane': big_title(fr, 'ONE MORE RECORDING?', 'WHO BELIEVES IT?', _win(t, S('n28') + 0.3, S('n29') - 0.05), yb)
    if sid == 'square': army_panel(fr, t, 'THE LINE IN CONSTANȚA', [('ro', 'PEOPLE WHO SHOOK HIS HAND', 0, 9000, S('n30') + 0.4, S('n30') + 2.4, GREEN, '')], S('n30') + 0.1, S('n31') - 0.1, note='SIMULATED')
    if sid == 'hands': big_title(fr, 'A.I. CANNOT', 'STAND IN THE RAIN', _win(t, S('n32') + 0.3, S('ch6') - 0.05), yb)
    if sid == 'sunday': big_title(fr, 'ONE QUESTION', '27 COUNTRIES', _win(t, S('n33') + 1.0, S('n34') - 0.05), yb)
    if sid == 'potsdam': notif_stack(fr, t, NOTE_38, S('n36') - 0.2)
    if sid == 'noon':
        army_panel(fr, t, 'TURNOUT AT 15:00', [('eu', '26 COUNTRIES, AVERAGE', 0, 54, S('n37') + 0.5, S('n37') + 1.8, GREEN, '%')], S('n37') + 0.1, S('ch7') - 0.1, note='SIMULATED')
    if sid == 'eleven':
        notif_stack(fr, t, NOTE_23, S('tv1a') - 0.5)
        tally(fr, t, S('n39') - 0.05, S('n41') + 0.2)
    if sid == 'france':
        army_panel(fr, t, 'FRANCE', [('fr', 'YES', 0, 51.3, T_FR, T_FR + 0.5, BLU, '%'), ('fr', 'NO', 0, 48.7, T_FR + 0.4, T_FR + 0.9, AMBER, '%')], T_FR - 0.1, W_('n42', 'Nineteen', 0.8), note='SIMULATED')
        tally(fr, t, W_('n42', 'Nineteen', 0.8) + 0.2, S('ch8') - 0.05)
    if sid == 'holes':
        army_panel(fr, t, 'DENMARK SAYS NO', [('dk', '1992 · REAL', 50.7, 50.7, S('n44') + 0.6, S('n44') + 0.7, (200, 205, 214), '%'), ('dk', '2033 · SIMULATED', 0, 50.7, W_('n44', 'Fifty', 0.35), W_('n44', 'Fifty', 0.35) + 1, AMBER, '%')], S('n44') + 0.3, S('n45') - 0.1, note='SAME NUMBER')
        tally(fr, t, S('n45') + 0.1, S('nl1') - 0.35)
        tally(fr, t, S('n47') - 0.1, S('n47b') + 0.05)
        big_title(fr, 'NOT EVERYBODY', 'WANTS TO MOVE IN', _win(t, S('n47b') + 0.3, S('n48') - 0.05), yb)
        tally(fr, t, S('n48'), S('ch9') - 0.05)
    if sid == 'law':
        notif_stack(fr, t, NOTE_LAW, S('n50') - 0.1)
        notif_stack(fr, t, NOTE_16, S('n51') - 0.1)
        big_title(fr, 'THE SOFA', 'CAN KILL A COUNTRY', _win(t, W_('n51', 'staying', 0.6), S('n52') - 0.05), yb)
        turnbar(fr, t, S('n52'), S('n54') + 0.6)
        notif_stack(fr, t, NOTE_18, S('n55') - 0.2)
    if sid == 'queue':
        turnbar(fr, t, S('n55') + 0.2, S('n56') - 0.05)
        big_title(fr, '18:58', 'THE LAST IN LINE', _win(t, S('n56') + 0.5, S('hu1') - 0.2), yb)
    if sid == 'last':
        big_title(fr, '00:19', 'THE DOORS CLOSE', _win(t, S('n57') + 0.4, S('n58') + 0.1), yb)
        army_panel(fr, t, 'HUNGARY · COUNTED', [('hu', 'YES', 0, 63, S('n58') + 0.4, S('n58') + 1.6, BLU, '%')], S('n58') + 0.1, W_('n58', 'other', 0.6) - 0.2, note='SIMULATED')
        turnbar(fr, t, W_('n58', 'other', 0.6), S('n61') + 0.1, big=True)
        if S('n61') <= t < S('tv2a') - 0.3: tally(fr, t, S('n61'), S('tv2a') - 0.3, x=(W - 660) // 2 if not V else None)
    if sid == 'horns': big_title(fr, 'EVERY SHIP', 'EVERY HORN', _win(t, S('n62') + 0.6, S('n63') - 0.05), yb)
    if sid == 'light': big_title(fr, 'VENTOTENE', '92 YEARS LATER', _win(t, S('n63') + 0.4, S('n64') - 0.05), yb)
    if sid == 'born':
        army_panel(fr, t, '9 MAY 2033', [('eu', 'COUNTRIES', 0, 20, S('n64') + 0.8, S('n64') + 1.6, BLU, ''), ('eu', 'PEOPLE', 0, 395e6, W_('n64', 'million', 0.55), W_('n64', 'million', 0.55) + 1.4, BLU, ''),
                                          ('ru', 'BORDER WITH RUSSIA', 0, 1, W_('n64', 'border', 0.9), W_('n64', 'border', 0.9) + 0.1, RD, '')], S('n64') + 0.4, S('n65') - 0.1, note='SIMULATED')
    if sid == 'train': big_title(fr, 'NO NUMBER', 'NO CARGO LIST', _win(t, S('n65') + 1.6, S('n66') - 0.05), yb)
    if sid == 'poll':
        act = max([i for i, w in enumerate(['One', 'Two', 'Three']) if t >= W_('n66', w + ':', 0.55 + 0.13 * i)], default=-1)
        board(fr, t, 'WHAT WOULD YOUR COUNTRY DO?', POLL, S('n66') + 1.0, S('end') + (1.4 if PART else 0.1), act=act, accent=AMBER)
    RADIO_TAG = 'LIVE AUDIO'; lower_third(fr, t, 'open', 'POLLING STATION · BUDAPEST', 'HU')
    RADIO_TAG = 'FAKE VOICE · A.I.'; lower_third(fr, t, 'fk1', 'UNKNOWN NUMBER · 06:00', 'RO')
    for lid in ('pl1', 'de1', 'ro1', 'cl1', 'nl1', 'hu1'): statement(fr, t, lid)
    if not wall: legend(fr, t, sid)
    tv_wall(fr, t)
    draw_hud(fr, t)
    if t >= S('end') + 0.3 and not PART: end_card(fr, t)
    draw_subs(fr, t)
    part_overlay(fr, t)


def legend(fr, t, sid):
    items = []
    if sid == 'axis' and t >= S('n2') + 0.6: items = [("HELD BY OR ALLIED WITH NAZI GERMANY · TODAY'S BORDERS", REDC)]
    if sid == 'oldnos': items = [('SAID NO · REAL', AMBER)]
    if sid in ('eleven', 'france', 'holes', 'born', 'poll'): items = [('YES', VBLUE)] + ([('NO · STAYS IN THE EU', AMBER)] if n_no(t) else []) + ([('STILL COUNTING', GREY)] if n_yes(t) + n_no(t) < 27 else [])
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
    blit(fr, text_spr('NEXT · EPISODE 10', 'mono', 30, (240, 170, 70), 500), W // 2, y, a, 'ct')
    blit(fr, text_spr('A SUPERPOWER', 'osw', 104 if V else 120, (235, 64, 52), 700), W // 2, y + 50, a, 'ct')
    blit(fr, text_spr('IS BORN ON 9 MAY 2033', 'osw', 54 if V else 50, (255, 255, 255), 600), W // 2, y + (250 if V else 220), a, 'ct')
    blit(fr, text_spr("SUBSCRIBE SO YOU DON'T MISS IT", 'mono', 30, (240, 170, 70), 500), W // 2, y + (350 if V else 310), a, 'ct')
