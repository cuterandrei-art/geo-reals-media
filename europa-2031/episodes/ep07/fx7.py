# ------------------------------------------------------------------ frame
GREY, GREEN, AMBER = (110, 118, 132), (110, 220, 140), (240, 170, 70)


def fills_for(t, sid):
    """list of (iso set, colour, alpha)"""
    if sid == 'umbrella':
        k = fade_in(t, S('n1') + 0.6, 0.8)
        o = [(set(FOUNDERS), BLUE, 0.30 * k)]
        if t >= S('n6'): o += [({'FRA'}, AMBER, 0.42 * fade_in(t, S('n6') + 1.0, 0.6))]
        return o
    if sid == 'button':
        o = [({'FRA'}, BLUE, 0.22)]
        k = fade_in(t, W_('n12', 'ten', 0.2), 0.8)
        o += [(set(TEN), CYAN, 0.26 * k), (set(NOTLISTED), ORANGE, 0.36 * fade_in(t, W_('n12', 'Romania', 0.6), 0.6))]
        return o
    if sid == 'offer':
        return [(set(FOUNDERS), BLUE, 0.22), ({'FRA'}, AMBER if t < T_REFUSE else REDC, 0.30)]
    if sid == 'london':
        return [({'GBR'}, CYAN, 0.24), (set(FOUNDERS), CYAN, 0.20 * fade_in(t, S('uk1') + 0.3, 1.0))]
    if sid == 'ultimatum':
        return [(RED, REDC, 0.16), ({'FRA'}, REDC, 0.34 * fade_in(t, T_TARGET, 0.6)), (set(FOUNDERS), BLUE, 0.14)]
    if sid == 'flight':
        return [({'FRA'}, BLUE, 0.24), ({'RUS'}, REDC, 0.12)]
    if sid == 'open':
        return [({'RUS'}, REDC, 0.12)]
    if sid == 'morning':
        return [({'RUS'}, REDC, 0.12), ({'NOR'}, AMBER, 0.20 * (1 - fade_in(t, S('n54'), 0.6))),
                ({'FRA'}, BLUE, 0.34 * fade_in(t, S('n58'), 0.6)), ({'ROU', 'LTU'}, ORANGE, 0.34 * fade_in(t, T_NOFIRE, 0.6))]
    if sid == 'warsaw':
        return [(set(FOUNDERS), BLUE, 0.16), ({'POL'}, REDC, 0.42 * fade_in(t, T_POL, 0.6)),
                ({'TUR', 'SWE'}, ORANGE, 0.36 * fade_in(t, S('n62'), 0.6))]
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
    if sid in ('harbour', 'bunker'): L *= 0.45
    f = fr.astype(np.float32) / 255 + L
    fr = (np.clip(f, 0, 1) * 255).astype(np.uint8)
    cv2.polylines(fr, scr_polys(ALL, c), True, BORDER, 1, cv2.LINE_AA)
    glow = np.zeros_like(fr)
    scene_fx(fr, glow, sid, t, c)
    fr = cv2.add(fr, cv2.GaussianBlur(glow, (0, 0), 9 if V else 8))
    if sid in ('flight', 'morning') and t >= T_BOOM: sun(fr, t, c)
    fr = rotate(fr, scene_angle(sc, t))
    dim = 0.0
    if sid == 'offer': dim = 0.40 * fade_in(t, S('n15'), 0.6) * (1 - fade_in(t, S('fr1') + 2.0, 0.6))
    if sid == 'bunker': dim = 0.35 * fade_in(t, S('n37'), 0.8)
    if dim > 0: fr = (fr.astype(np.float32) * (1 - dim)).astype(np.uint8)
    fr = (fr.astype(np.float32) * VIG).astype(np.uint8)
    if sid == 'flight' and T_BOOM <= t < T_BOOM + 1.6:      # white flash
        k = 1 - ease((t - T_BOOM) / 1.6)
        fr = (fr.astype(np.float32) * (1 - k) + 255 * k * np.array([1.0, 0.97, 0.90], np.float32)).clip(0, 255).astype(np.uint8)
    overlays(fr, t, sid, c)
    return fr


def sun(fr, t, c):
    """the detonation seen from above: a bright disc that cools and fades, on a half-size layer"""
    age = t - T_BOOM
    a = math.exp(-age / 5.0)
    if a < 0.03: return
    x, y = scr(*BOOM, c)
    q = 4
    m = np.zeros((H // q, W // q, 3), np.float32)
    r = km_px(BOOM[1], c) * (60 + 170 * ease(min(age / 2.5, 1)))
    if not on_screen(x, y, r * 3): return
    ctr = (int(x / q), int(y / q))
    cv2.circle(m, ctr, max(2, int(r * 1.7 / q)), (200, 90, 30), -1)
    cv2.circle(m, ctr, max(2, int(r / q)), (255, 190, 90), -1)
    cv2.circle(m, ctr, max(1, int(r * 0.5 / q)), (255, 250, 235), -1)
    m = cv2.GaussianBlur(m, (0, 0), max(1.0, r * 0.35 / q))
    m = cv2.resize(m, (W, H), interpolation=cv2.INTER_LINEAR) * a
    fr[:] = np.clip(fr.astype(np.float32) + m, 0, 255).astype(np.uint8)


def sub_icon(fr, glow, x, y, col=CYAN, s=None, label=None, alpha=1.0):
    s = s or (22 if V else 18)
    x, y = int(x), int(y)
    for img, k in ((fr, 1.0), (glow, 0.6)):
        cc = tuple(int(v * alpha * k) for v in col)
        cv2.ellipse(img, (x, y), (s, int(s * 0.34)), 0, 0, 360, cc, -1, cv2.LINE_AA)
        cv2.rectangle(img, (x - int(s * 0.18), y - int(s * 0.72)), (x + int(s * 0.18), y), cc, -1)
    if label: pill(fr, label, x + s + 10, y, P - 6, (255, 255, 255), (10, 14, 22), alpha, 'lm')


def sea_ring(fr, glow, p, km, c, col, a=1.0, w=2):
    x, y = scr(*p, c); r = int(km * km_px(p[1], c))
    if 3 < r < 4000:
        cv2.circle(fr, (int(x), int(y)), r, tuple(int(v * a) for v in col), w, cv2.LINE_AA)
        cv2.circle(glow, (int(x), int(y)), r, tuple(int(v * a * 0.5) for v in col), w + 2, cv2.LINE_AA)


def fly(fr, glow, c, pts, u, col, n=1, trail=True):
    """aircraft along a lon/lat polyline, u in 0..1"""
    u = min(max(u, 0), 1)
    if trail:
        tr = [scr(*path_pt(pts, u * k / 40), c) for k in range(41)]
        dashed(fr, tr, col, 2, 9)
    p0, p1 = path_pt(pts, max(u - 0.01, 0)), path_pt(pts, min(u + 0.01, 1))
    x0, y0 = scr(*p0, c); x1, y1 = scr(*p1, c); ang = math.atan2(y1 - y0, x1 - x0)
    x, y = scr(*path_pt(pts, u), c)
    for k in range(n):
        plane_icon(fr, glow, x - k * 26 * math.cos(ang) + k * 20 * math.sin(ang), y - k * 26 * math.sin(ang) - k * 20 * math.cos(ang), ang, col)
    return x, y


def missile_path(c):
    a, b = scr(*DROP, c), scr(*BOOM, c)
    return bez(a, b, -0.10, 160)


MINES = [(-4.70, 48.330), (-4.735, 48.343), (-4.745, 48.318), (-4.78, 48.335), (-4.80, 48.312), (-4.69, 48.348), (-4.82, 48.350)]


def scene_fx(fr, glow, sid, t, c):
    if sid == 'open':
        x, y = scr(*TROMSO, c)
        if on_screen(x, y): pin(fr, x, y, 'NORTHERN NORWAY', P - 4, 'b', color=GREY)
        u = (t - S('c0a')) / 60
        jet = [DROP, (19.0, 71.2)]
        fly(fr, glow, c, jet, 0.05 + 0.5 * max(0, (t - S('open')) / (S('title'))), (90, 160, 255), 1, False)
        if t >= S('c0a') + 2.0:
            draw_missile(fr, glow, missile_path(c), 0.06 + 0.55 * (t - S('c0a') - 2.0) / max(S('title') - S('c0a') - 2.0, 1), (255, 170, 80))
        x, y = scr(*BOOM, c)
        if on_screen(x, y) and t > S('c0a') + 2.6:
            sea_ring(fr, glow, BOOM, 40 + 10 * math.sin(t * 4), c, (235, 64, 52))
            pin(fr, x, y, 'BARENTS SEA', P, 'b', color=(235, 64, 52), alpha=fade_in(t, S('c0a') + 2.6, 0.3))
    if sid == 'umbrella':
        if t >= S('n5'):
            x, y = scr(*WARSAW, c); pin(fr, x, y, 'WARSAW · THE FOUNDERS MEET', P - 2, 't' if V else 'r', color=(60, 130, 245), alpha=fade_in(t, S('n5'), 0.3))
        if S('n3') <= t < S('n5'):
            x, y = scr(*CONST, c)
            if on_screen(x, y): pin(fr, x, y, 'CONSTANȚA · MIHAI' if t >= S('n4b') else 'CONSTANȚA', P - 2, 'l', color=AMBER, alpha=fade_in(t, W_('n3', 'Constan', 0.4), 0.3))
        if S('n4') <= t < S('n4b'):
            for nm, p in (('WARSAW', WARSAW), ('BUCHAREST', BUCH), ('VILNIUS', VILNIUS)):
                x, y = scr(*p, c)
                if on_screen(x, y): pin(fr, x, y, nm, P - 4, 'l' if nm == 'BUCHAREST' else 'r', color=AMBER, alpha=fade_in(t, S('n4'), 0.3))
        if t >= S('n6'):
            x, y = scr(*PARIS, c)
            if on_screen(x, y): pin(fr, x, y, 'FRANCE', P, 'r', color=AMBER, alpha=fade_in(t, S('n6') + 1.0, 0.3))
    if sid == 'button':
        x, y = scr(*ILELONGUE, c)
        if on_screen(x, y) and t < S('n11'): pin(fr, x, y, 'ÎLE LONGUE · SUBMARINE BASE', P - 2, 'r', color=(60, 130, 245), alpha=fade_in(t, S('n8'), 0.3))
        if S('n8') <= t < S('n12'):
            lo, la = -7.6 - 0.05 * (t - S('n8')), 47.9 - 0.02 * (t - S('n8'))
            x, y = scr(lo, la, c); a = fade_in(t, W_('n8', 'least', 0.6), 0.4) * (0.75 + 0.25 * math.sin(t * 3))
            if a > 0 and on_screen(x, y): sub_icon(fr, glow, x, y, CYAN, None, 'AT SEA', a)
        if S('n9') <= t < S('n10') + 1:
            x, y = scr(*STDIZIER, c)
            if on_screen(x, y): pin(fr, x, y, 'SAINT-DIZIER · RAFALE', P - 4, 'b', color=(60, 130, 245), alpha=fade_in(t, S('n9') + 0.3, 0.3))
        if t >= S('n11'):
            for i, p in enumerate(((21.0, 52.0), (10.5, 52.4), (15.5, 58.6), (23.0, 38.8))):
                u = ease((t - S('n11') - 3.0 - 0.5 * i) / 3.5)
                if u > 0: fly(fr, glow, c, [STDIZIER, p], u, (120, 180, 255), 1)
            if t >= W_('n12', 'Romania', 0.6):
                for nm, p, sd in (('ROMANIA', BUCH, 'l'), ('BALTIC STATES', (25.5, 56.9), 'l' if V else 'r')):
                    x, y = scr(*p, c)
                    if on_screen(x, y): pin(fr, x, y, nm, P - 6, sd, color=ORANGE, alpha=fade_in(t, W_('n12', 'Romania', 0.6), 0.3))
    if sid == 'offer':
        x, y = scr(*PARIS, c)
        if on_screen(x, y): pin(fr, x, y, 'ÉLYSÉE PALACE', P - 2, 'b' if V else 'l', color=(60, 130, 245) if t < T_REFUSE else (235, 64, 52))
        if t >= T_LEAVE:
            x, y = scr(*LASK, c)
            if on_screen(x, y): pin(fr, x, y, 'POLISH AIR BASE', P - 4, 'b', color=AMBER, alpha=fade_in(t, S('n17'), 0.3))
            for i in range(4):
                u = ease((t - T_LEAVE - 0.8 * i) / 9.0)
                if 0 < u < 1: fly(fr, glow, c, [LASK, (12.0, 51.2 + 0.2 * i), STDIZIER], u, (120, 180, 255), 1)
    if sid == 'london':
        x, y = scr(*LONDON, c); pin(fr, x, y, 'LONDON', P, 'r', color=CYAN)
        if S('n21') <= t < S('uk1'):
            x, y = scr(*FASLANE, c)
            if on_screen(x, y): pin(fr, x, y, 'FASLANE · SUBMARINE BASE', P - 6, 'r', color=CYAN, alpha=fade_in(t, S('n21'), 0.3))
            x, y = scr(-9.8 - 0.04 * (t - S('n21')), 55.6, c)
            if on_screen(x, y): sub_icon(fr, glow, x, y, CYAN, None, None, fade_in(t, S('n21') + 1.5, 0.4))
        if S('n22') <= t < S('n23'):
            x, y = scr(*PARIS, c)
            if on_screen(x, y): pin(fr, x, y, 'PARIS', P - 2, 'r', color=(60, 130, 245), alpha=fade_in(t, S('n22'), 0.3))
    if sid == 'harbour':
        x, y = scr(*ILELONGUE, c); pin(fr, x, y, 'ÎLE LONGUE', P - 2, 'r', color=(60, 130, 245))
        for i in range(3):
            xx, yy = scr(ILELONGUE[0] - 0.022, ILELONGUE[1] + 0.012 - 0.012 * i, c)
            sub_icon(fr, glow, xx, yy, CYAN if t < T_LOCK else (235, 64, 52), 16)
        x, y = scr(-4.49, 48.40, c); pin(fr, x, y, 'BREST', P - 4, 'r', color=GREY)
        if t >= T_DRONE:
            x, y = scr(*GOULET, c)
            draw_blast(fr, glow, x, y, t - T_DRONE, 26 if V else 22)
            pin(fr, x, y, 'EXPLOSION · 05:40', P - 4, 't', color=(235, 64, 52), alpha=fade_in(t, T_DRONE + 0.5, 0.3) * (1 - fade_in(t, S('n29b'), 0.4)))
        if t >= T_LOCK:
            for i, p in enumerate(MINES):
                tk = T_LOCK + 0.18 * i
                if t < tk: continue
                x, y = scr(*p, c); k = 0.6 + 0.4 * math.sin(t * 5 + i)
                cv2.circle(fr, (int(x), int(y)), 9, (235, 64, 52), -1, cv2.LINE_AA)
                cv2.circle(glow, (int(x), int(y)), 15, (int(235 * k), int(50 * k), int(40 * k)), -1, cv2.LINE_AA)
        if t >= S('n29'):
            x, y = scr(-4.98 - 0.002 * (t - S('n29')), 48.27, c)
            if on_screen(x, y): sub_icon(fr, glow, x, y, CYAN, 26, None, fade_in(t, S('n29'), 0.5) * (0.7 + 0.3 * math.sin(t * 3)))
    if sid == 'ultimatum':
        x, y = scr(*KGD, c); pin(fr, x, y, 'KALININGRAD', P - 2, 't', color=(235, 64, 52))
        if t >= S('n33'):
            for i in range(6):
                k = ease((t - S('n33') - 0.4 - 0.3 * i) / 1.2)
                if k <= 0: continue
                xx, yy = scr(KGD[0] + (0.45 + 0.28 * (i % 3)) * k, KGD[1] - (0.10 + 0.20 * (i // 3)) * k, c)
                cv2.rectangle(fr, (int(xx - 8), int(yy - 4)), (int(xx + 8), int(yy + 4)), (235, 64, 52), -1)
                cv2.line(fr, (int(xx - 7), int(yy - 5)), (int(xx + 7), int(yy - 11)), (255, 200, 180), 3, cv2.LINE_AA)
                cv2.circle(glow, (int(xx), int(yy)), 10, (200, 40, 30), -1)
        if t >= T_TARGET:
            x, y = scr(*PARIS, c)
            if on_screen(x, y, 60):
                k = 0.5 + 0.5 * math.sin(t * 5)
                cv2.circle(fr, (int(x), int(y)), int(26 + 8 * k), (235, 64, 52), 3, cv2.LINE_AA)
                cv2.line(fr, (int(x - 44), int(y)), (int(x + 44), int(y)), (235, 64, 52), 2, cv2.LINE_AA)
                cv2.line(fr, (int(x), int(y - 44)), (int(x), int(y + 44)), (235, 64, 52), 2, cv2.LINE_AA)
                pin(fr, x, y, 'PARIS', P - 2, 'b', color=(235, 64, 52))
        if S('n33b') <= t < S('n35'):
            pts = bez(scr(*KGD, c), scr(*PARIS, c), 0.18, 120)
            k = max(2, int(120 * ease((t - S('n33b')) / 2.5)))
            dashed(fr, [tuple(p) for p in pts[:k:2]], (255, 120, 90), 3, 10)
            m = pts[60]
            pill(fr, '1,400 KM · ABOUT 10 MINUTES', m[0], m[1] - 30, P - 4, (255, 255, 255), (150, 20, 20), fade_in(t, W_('n33b', 'ballistic', 0.6), 0.3), 'cm')
        if t >= S('n35') and t < S('n36'):
            x, y = scr(*VILNIUS, c)
            if on_screen(x, y): pin(fr, x, y, 'VILNIUS · RŪTA', P - 2, 'b', color=AMBER, alpha=fade_in(t, S('n35'), 0.3))
    if sid == 'bunker':
        x, y = scr(2.316, 48.870, c); pin(fr, x, y, 'THE BUNKER', P, 'r' if t >= S('n40') and not (S('n44') - 0.2 <= t < T_DEADLINE) else 'l', color=(60, 130, 245))
    if sid == 'flight':
        x, y = scr(*STDIZIER, c)
        if on_screen(x, y): pin(fr, x, y, 'SAINT-DIZIER', P - 4, 'l', color=(60, 130, 245))
        u = 0.02 + 0.98 * min(1, (t - S('n45')) / (T_DROP - S('n45')))
        if t < T_BOOM: x, y = fly(fr, glow, c, ROUTE, u, (120, 180, 255), 2)
        if S('n46') + 3 <= t < S('n48'):
            xx, yy = scr(*path_pt(ROUTE, u + 0.03), c); plane_icon(fr, glow, xx + 26, yy + 10, -1.0, GREEN, 20)
            pill(fr, 'TANKER', xx + 60, yy + 10, P - 8, (255, 255, 255), (20, 60, 30), fade_in(t, S('n46') + 3, 0.3), 'lm')
        if t >= S('n47') and t < S('n48'):
            x, y = scr(*OSLO, c)
            if on_screen(x, y): pin(fr, x, y, 'OSLO · NO ANSWER FROM PARIS', P - 4, 't' if V else 'r', color=AMBER, alpha=fade_in(t, S('n47'), 0.3))
        for p in ((12.6, 66.0), (18.0, 69.3), (25.8, 70.9)):     # Norwegian coastal radars sweeping
            if t < T_DROP: 
                x, y = scr(*p, c)
                if on_screen(x, y): cv2.circle(fr, (int(x), int(y)), int(10 + (t * 30 + p[0] * 5) % 46), (70, 130, 120), 1, cv2.LINE_AA)
        if T_DROP <= t:
            pth = missile_path(c)
            if t < T_BOOM: draw_missile(fr, glow, pth, 0.03 + 0.97 * (t - T_DROP) / (T_BOOM - T_DROP), (255, 170, 80))
            x, y = scr(*BOOM, c)
            if t < T_BOOM:
                sea_ring(fr, glow, BOOM, 45 + 10 * math.sin(t * 5), c, (235, 64, 52))
                pin(fr, x, y, 'EMPTY SEA', P - 2, 'b', color=(235, 64, 52), alpha=fade_in(t, W_('n48', 'target', 0.5), 0.3))
            else:
                for k in range(3):
                    age = t - T_BOOM - 0.7 * k
                    if 0 < age < 6: sea_ring(fr, glow, BOOM, 90 * age, c, (255, 200, 120), max(0, 1 - age / 6), 3)
                pin(fr, x, y, 'FRENCH WARNING SHOT · 04:48', P - 2, 'b', color=(255, 200, 90), alpha=fade_in(t, T_BOOM + 1.2, 0.4))
    if sid == 'morning':
        age = t - S('n52')
        x, y = scr(BOOM[0] + 0.10 * age, BOOM[1] + 0.012 * age, c)
        if on_screen(x, y, 300):
            ov = np.zeros((H // 4, W // 4), np.float32); r = km_px(74, c) * (150 + 5 * age)
            cv2.ellipse(ov, (int(x / 4), int(y / 4)), (max(2, int(r * 1.5 / 4)), max(2, int(r * 0.8 / 4))), -12, 0, 360, 1.0, -1)
            ov = cv2.resize(cv2.GaussianBlur(ov, (0, 0), max(2.0, r / 10)), (W, H))[..., None] * 0.34
            fr[:] = (fr.astype(np.float32) * (1 - ov) + np.array([215, 190, 90], np.float32) * ov).astype(np.uint8)
        x0, y0 = scr(*BOOM, c)
        if t < S('n54') and on_screen(x0, y0): pin(fr, x0, y0, 'DETONATION · 04:48', P - 4, 'b', color=(255, 200, 90))
        if S('n53') <= t < S('n54'):
            x, y = scr(*TROMSO, c)
            if on_screen(x, y): pin(fr, x, y, 'TROMSØ · IODINE TABLETS', P - 4, 'l' if not V else 'b', color=AMBER, alpha=fade_in(t, S('n53'), 0.3))
            for i in range(9):
                u = ease((t - S('n53') - 1.2) / 9)
                p0 = np.array([24.0 + 1.6 * i, 71.9 + 0.35 * (i % 3)]); p1 = np.array([20.0 + 1.1 * i, 70.1 + 0.12 * (i % 3)])
                x, y = scr(*(p0 + (p1 - p0) * u), c)
                if on_screen(x, y): cv2.circle(fr, (int(x), int(y)), 5, (120, 230, 170), -1, cv2.LINE_AA)
        if S('n54') <= t < T_NOFIRE:
            x, y = scr(*KGD, c)
            if on_screen(x, y): pin(fr, x, y, 'KALININGRAD · LAUNCHERS WITHDRAWN', P - 4, 'r' if not V else 'b', color=GREEN, alpha=fade_in(t, T_BACK, 0.3))
        if t >= T_NOFIRE:
            for nm, p, tk, col in (('CONSTANȚA · NO ANSWER', CONST, W_('n57', 'Constan', 0.3), ORANGE), ('LITHUANIA · NO ANSWER', VILNIUS, W_('n57', 'Lithuania', 0.7), ORANGE),
                                   ('PARIS · ONE BOMB', PARIS, S('n58') + 0.3, (60, 130, 245))):
                x, y = scr(*p, c)
                if on_screen(x, y) and t >= tk: pin(fr, x, y, nm, P - 4, 't' if V else 'r', color=col, alpha=fade_in(t, tk, 0.3))
    if sid == 'warsaw':
        x, y = scr(*WARSAW, c); pin(fr, x, y, 'WARSAW', P, 'r', color=(235, 64, 52) if t >= T_POL else (60, 130, 245))
        if t >= T_POL:
            for k in range(3):
                r = ((t - T_POL) * 60 + k * 90) % 270
                cv2.circle(fr, (int(x), int(y)), int(r) + 14, tuple(int(v * (1 - r / 270)) for v in (235, 64, 52)), 2, cv2.LINE_AA)
        if t >= S('n62') and t < S('n64'):
            for nm, p, key in (('ANKARA', ANKARA, 'Ankara'), ('STOCKHOLM', STOCKHOLM, 'Stockholm')):
                x, y = scr(*p, c); tk = W_('n62', key, 0.4)
                if on_screen(x, y) and t >= tk: pin(fr, x, y, nm, P - 2, 'r' if nm != 'ANKARA' else 't', color=ORANGE, alpha=fade_in(t, tk, 0.3))


NOTE_SPEECH = [(S('n11') + 0.8, 'HISTORY · REAL', '2 MAR 2026', 'Forward deterrence, announced at Île Longue',
                'French strategic air forces can be deployed temporarily to allied countries.', (60, 130, 245)),
               (S('n13') + 0.6, 'QUOTE · REAL', '2 MAR 2026', '"No sharing of the ultimate decision"',
                'Only the French president can order the use of nuclear weapons.', (235, 64, 52))]
NOTE_NORTH = [(S('n22') + 0.5, 'HISTORY · REAL', '10 JUL 2025', 'The Northwood Declaration',
               'UK and French nuclear forces stay independent, but can be coordinated.', CYAN)]
NOTE_WARN = [(T_WARN, 'DOCTRINE · REAL', 'SINCE THE 1970s', 'The final warning',
              'One limited nuclear strike to restore deterrence. Unique, not repeated.', (240, 170, 70))]
NOTE_POL = [(S('n59') + 3.0, 'HISTORY · REAL', '15 FEB 2026', 'Poland debates its own deterrent',
             'The president calls for "the path to Polish nuclear potential".', (240, 170, 70))]
NOTE_NPT = [(T_NPT, 'TREATY · REAL', 'ARTICLE X', "Non-Proliferation Treaty: three months' notice",
             'A country may withdraw if extraordinary events threaten its supreme interests.', (235, 64, 52))]
OPTIONS = [('1', 'SIGN', 'Accept the ultimatum', (150, 158, 172)),
           ('2', 'CALL WASHINGTON', 'Ask America for help', (90, 160, 255)),
           ('3', 'STRIKE KALININGRAD', 'Ordinary missiles, real war', (240, 170, 70)),
           ('4', 'THE FINAL WARNING', 'One nuclear weapon. Once.', (235, 64, 52))]
POLL = [('1', 'FRANCE ALONE', 'One president, one button', (90, 160, 255)),
        ('2', 'EUROPE, TOGETHER', 'A shared European decision', (110, 220, 140)),
        ('3', 'NOBODY', 'No bomb for Europe', (235, 64, 52))]
OFFER = ['EUROPE HELPS PAY FOR THE FRENCH ARSENAL', 'A COUNCIL OF FIVE COUNTRIES', 'ASKED BEFORE ANY LAUNCH']
ONEPAGE = ['FRANCE NEVER JOINS THE FEDERATION', 'NO FRENCH BOMB EAST OF THE RHINE', 'SIGNATURE WITHIN 72 HOURS']


def paper(fr, t, title, sub, items, marks, t0, t1, stamp=None, stamp_t=1e9):
    if t < t0 or t > t1 + 0.4: return
    a = fade_in(t, t0, 0.5) * (1 - fade_in(t, t1, 0.4))
    w, h = (960, 600) if V else (1000, 460)
    x, y = (W - w) // 2, (510 if V else 220)
    rect(fr, x + 14, y + 14, x + w + 14, y + h + 14, (0, 0, 0), 0.5 * a)
    rect(fr, x, y, x + w, y + h, (236, 232, 222), a)
    ink, grey = (30, 30, 34), (90, 90, 96)
    blit(fr, text_spr(title, 'osw', 48, ink, 700), x + 50, y + 34, a)
    blit(fr, text_spr(sub, 'mono', 20, grey, 500), x + 52, y + 104, a)
    for i, it in enumerate(items):
        k = fade_in(t, marks[i], 0.3)
        for j, ln in enumerate(wrap(it, 'mont', 34, w - 130)[:2]):
            blit(fr, text_spr(ln, 'mont', 34, ink, 800), x + 56, y + 168 + i * (130 if V else 90) + j * 42, a * k)
    if t >= stamp_t and stamp:
        k = fade_in(t, stamp_t, 0.2)
        s_ = Image.new('RGBA', (620, 190), (0, 0, 0, 0)); d = ImageDraw.Draw(s_)
        d.rectangle([12, 12, 608, 178], outline=(200, 25, 25, 255), width=10)
        f_ = font('osw', 110, 700); d.text((310, 92), stamp, font=f_, fill=(200, 25, 25, 255), anchor='mm')
        s_ = np.array(s_.rotate(9, expand=True, resample=Image.BICUBIC))
        blit(fr, s_, W // 2, y + h // 2 + 30, a * k, 'cm')


def cover_list(fr, t):
    """what the British umbrella covers"""
    t0, t1 = S('n24'), S('ch5') - 0.3
    if not (t0 <= t <= t1 + 0.3): return
    a = fade_in(t, t0, 0.3) * (1 - fade_in(t, t1, 0.3))
    rows = [('NUCLEAR ATTACK', True, W_('n24', 'nuclear', 0.1)), ('BLACKMAIL', False, W_('n24', 'blackmail', 0.35)),
            ('DRONES', False, W_('n24', 'drones', 0.45)), ('BLOCKADE', False, W_('n24', 'blockade', 0.55))]
    w = 1000 if V else 600; x = 40 if V else W - w - 40; y = 520 if V else 220
    rect(fr, x, y, x + w, y + 80 + 82 * len(rows), (6, 9, 15), 0.88 * a); rect(fr, x, y, x + w, y + 5, CYAN, a)
    blit(fr, text_spr('HALF AN UMBRELLA', 'osw', 36, (255, 255, 255), 600, track=2), x + 24, y + 18, a)
    for i, (nm, ok, tk) in enumerate(rows):
        yy = y + 88 + 82 * i; k = a * fade_in(t, tk, 0.25)
        if k <= 0: continue
        blit(fr, text_spr(nm, 'osw', 42, (255, 255, 255), 600), x + 30, yy, k)
        blit(fr, text_spr('COVERED' if ok else 'NOT COVERED', 'osw', 38, GREEN if ok else (235, 64, 52), 700), x + w - 28, yy + 3, k, 'rt')


def calls(fr, t):
    """who is told before the shot"""
    t0, t1 = S('n44') - 0.1, T_DEADLINE
    if not (t0 <= t <= t1 + 0.3): return
    a = 1 - fade_in(t, t1, 0.3)
    rows = [('us', 'WASHINGTON', True, W_('n44', 'Washington', 0.05)), ('gb', 'LONDON', True, W_('n44', 'London', 0.2)),
            ('de', 'BERLIN', False, W_('n44', 'Berlin', 0.6)), ('pl', 'WARSAW', False, W_('n44', 'Warsaw', 0.75))]
    w = 900 if V else 640; x = (W - w) // 2; y = 560 if V else 260
    rect(fr, x, y, x + w, y + 30 + 100 * 4, (6, 9, 15), 0.86 * a)
    for i, (fl, nm, ok, tk) in enumerate(rows):
        k = a * fade_in(t, tk, 0.25); yy = y + 26 + 100 * i
        if k <= 0: continue
        f = flag(fl, 54); blit(fr, f, x + 28, yy + 6, k)
        blit(fr, text_spr(nm, 'osw', 48, (255, 255, 255), 600), x + 172, yy, k)
        blit(fr, text_spr('TOLD' if ok else 'NOT TOLD', 'osw', 44, GREEN if ok else (235, 64, 52), 700), x + w - 28, yy + 3, k, 'rt')


def overlays(fr, t, sid, c):
    wall = any(S(ids[0]) - 0.35 <= t <= E(ids[-1]) + 0.35 for ids in GRIDS.values())
    if sid == 'open':
        big_title(fr, 'WHO HOLDS', 'THE BUTTON?', fade_in(t, S('c0d') - 0.6, 0.5) * (1 - fade_in(t, S('title') - 0.3, 0.3)))
    if sid == 'umbrella':
        army_panel(fr, t, 'THE FEDERATION', [('eu', 'FOUNDING COUNTRIES', 0, 18, S('n1') + 1.0, S('n1') + 2.6, (90, 160, 255), ''),
                                                             ('eu', 'NUCLEAR WEAPONS', 0, 0, S('n2'), S('n2') + 0.5, (235, 64, 52), '')],
                   S('n1') + 0.6, S('n3') - 0.2, note='SIMULATED · 2032')
        if S('n5') <= t:
            big_title(fr, 'RUSSIA FIRES AGAIN.', 'WHO ANSWERS?', fade_in(t, W_('n5', 'Russia', 0.6), 0.4) * (1 - fade_in(t, S('n6') - 0.2, 0.3)), 620 if V else 620)
    if sid == 'button':
        army_panel(fr, t, 'FRANCE · NUCLEAR FORCES', [('fr', 'WARHEADS (ESTIMATE)', 0, 290, W_('n7', 'two', 0.5), W_('n7', 'two', 0.5) + 1.2, (90, 160, 255), ''),
                                                              ('fr', 'MISSILE SUBMARINES', 0, 4, S('n8') + 0.6, S('n8') + 1.4, CYAN, ''),
                                                              ('fr', 'NUCLEAR RAFALE JETS', 0, 50, S('n9') + 1.4, S('n9') + 2.6, AMBER, ''),
                                                              ('ru', 'RUSSIA · WARHEADS (EST.)', 0, 4400, S('n9b') + 0.3, S('n9b') + 1.8, (235, 64, 52), '')],
                   S('n7'), S('n10') - 0.2, note='REAL · 2025–26')
        if S('n10') <= t < S('n11'):
            big_title(fr, 'ONE PERSON', 'NO VOTE. NO ALLY.', fade_in(t, S('n10') + 0.4, 0.4) * (1 - fade_in(t, S('n11') - 0.3, 0.3)), 620 if V else 620)
        notif_stack(fr, t, NOTE_SPEECH[:1], S('n12') - 0.2)
        notif_stack(fr, t, NOTE_SPEECH[1:], S('ch3') - 0.3)
    if sid == 'offer':
        paper(fr, t, 'EUROPEAN NUCLEAR COUNCIL · OFFER', 'FROM 18 FOUNDERS · JANUARY 2032 · SIMULATION', OFFER,
              [S('n15') + 0.4, W_('n15', 'council', 0.6), W_('n15', 'asked', 0.8)], S('n15') - 0.1, E('fr1') + 0.1, 'NON', T_REFUSE)
    if sid == 'london':
        army_panel(fr, t, 'BRITAIN · NUCLEAR FORCES', [('gb', 'MISSILE SUBMARINES', 0, 4, S('n21') + 0.5, S('n21') + 1.3, CYAN, ''),
                                                               ('gb', 'WARHEADS (ESTIMATE)', 0, 225, S('n21') + 2.0, S('n21') + 3.4, (90, 160, 255), '')],
                   S('n21'), S('n22') - 0.2, note='REAL · 2025')
        notif_stack(fr, t, NOTE_NORTH, S('n23') - 0.2)
        cover_list(fr, t)
    if sid == 'harbour' and S('n29b') <= t < S('tv1a') - 0.4:
        big_title(fr, 'VITAL INTERESTS', 'NEVER DEFINED', fade_in(t, W_('n29b', 'vital', 0.3), 0.4) * (1 - fade_in(t, S('tv1a') - 0.7, 0.3)), 620 if V else 330)
    if sid == 'ultimatum':
        paper(fr, t, 'ULTIMATUM TO FRANCE', 'MOSCOW · 10 FEBRUARY 2032 · SIMULATION', ONEPAGE,
              [S('n32') + 0.2, W_('n32', 'again', 0.4), W_('n32', 'seventy', 0.8)], S('n31') + 1.2, S('ru1') - 0.4)
        if S('n34') <= t < S('n35'):
            notif_stack(fr, t, [(S('n34') + 0.3, 'PARIS INFO · SIMULATION', '23:10', 'All roads south are blocked', 'Expect delays of nine hours on the A6.', (240, 170, 70)),
                                (S('n34') + 2.8, 'PARIS INFO · SIMULATION', '23:40', 'Trains to the south: sold out', 'No seats before 15 February.', (240, 170, 70)),
                                (W_('n34', 'Metro', 0.6), 'PARIS INFO · SIMULATION', '00:15', 'Metro stations open as shelters', 'Bring water, a radio and warm clothes.', (235, 64, 52))], S('n35') - 0.3)
        if S('n36') <= t:
            big_title(fr, '18 COUNTRIES OFFER HELP', '"NO, THANK YOU."', fade_in(t, S('n36') + 0.4, 0.4) * (1 - fade_in(t, S('ch7') - 0.3, 0.3)), 620 if V else 620)
    if sid == 'bunker':
        act = -1
        for i, (lid, w, fr_) in enumerate((('n38', 'One', 0.02), ('n38', 'Two', 0.2), ('n38', 'Three', 0.45), ('n39', 'four', 0.2))):
            if t >= W_(lid, w, fr_): act = i
        board(fr, t, 'THE PRESIDENT\'S OPTIONS', OPTIONS, S('n37') + 0.8, S('n40') - 0.3, act=act)
        notif_stack(fr, t, NOTE_WARN, S('n41') - 0.2)
        if S('n41') <= t < S('n42b'):
            big_title(fr, 'ONE SHOT', 'THE NEXT IS NOT A WARNING' if not V else 'THEN NO WARNING', fade_in(t, S('n41') + 0.3, 0.4) * (1 - fade_in(t, S('n42b') - 0.3, 0.3)), 620 if V else 330)
        calls(fr, t)
        if t >= T_DEADLINE:
            big_title(fr, '22:00', 'DEADLINE PASSED', fade_in(t, T_DEADLINE, 0.25) * (1 - fade_in(t, S('ch8') - 0.3, 0.3)), 620 if V else 330)
    if sid == 'flight' and t >= S('n51') and t < S('fr2') - 0.3:
        army_panel(fr, t, 'NUCLEAR DETONATIONS', [('ru', 'BLACK SEA · MARCH 2031', 0, 1, S('n51'), S('n51') + 0.4, (235, 64, 52), ''),
                                                            ('ru', 'ABOVE LITHUANIA · MARCH 2031', 0, 1, S('n51') + 1.0, S('n51') + 1.4, (235, 64, 52), ''),
                                                            ('fr', 'BARENTS SEA · FEBRUARY 2032', 0, 1, S('n51') + 2.0, S('n51') + 2.4, (90, 160, 255), '')],
                   S('n51'), S('fr2') - 0.6, note='SIMULATED', side='l')
    if sid == 'morning' and t >= S('n58'):
        big_title(fr, 'FRANCE FIRED', 'FOR FRANCE', fade_in(t, S('n58') + 0.1, 0.3) * (1 - fade_in(t, S('ch10') - 0.2, 0.2)), 620 if V else 330)
    if sid == 'warsaw':
        notif_stack(fr, t, NOTE_POL, S('pl1') - 0.4)
        notif_stack(fr, t, NOTE_NPT, S('n61b') - 0.2)
        if S('n63') <= t < S('n64'):
            big_title(fr, 'ONE WAR STOPPED', 'ONE RACE STARTED?', fade_in(t, S('n63') + 0.2, 0.4) * (1 - fade_in(t, S('n64') - 0.3, 0.3)), 620 if V else 640)
        board(fr, t, "WHO HOLDS EUROPE'S BUTTON? 1, 2, 3", POLL, S('n64') + 0.2, S('end') + (1.4 if PART else 0.1),
              act=max([i for i, w in enumerate(['One', 'Two', 'Three']) if t >= W_('n64', w, 0.4 + 0.2 * i, 2 if w == 'One' and False else 1)], default=-1), accent=(240, 170, 70))
    lower_third(fr, t, 'open', 'FRENCH STRATEGIC AIR FORCES', 'FR')
    for lid in ('fr1', 'uk1', 'ru1', 'fr2', 'pl1'):
        statement(fr, t, lid)
    if not wall:
        legend(fr, t, sid)
    tv_wall(fr, t)
    draw_hud(fr, t)
    if t >= S('end') + 0.3 and not PART:
        end_card(fr, t)
    draw_subs(fr, t)
    part_overlay(fr, t)


def legend(fr, t, sid):
    items = []
    if sid == 'umbrella': items = [('18 FOUNDERS', BLUE)]
    if sid == 'button' and t >= W_('n12', 'ten', 0.2): items = [('FORWARD DETERRENCE · 2026', CYAN), ('NOT ON THE LIST', ORANGE)]
    if sid == 'london' and t >= S('uk1'): items = [('BRITISH UMBRELLA', CYAN)]
    if sid == 'warsaw': items = [('18 FOUNDERS', BLUE)] + ([('OWN PROGRAMME', REDC)] if t >= T_POL else []) + ([('WATCHING', ORANGE)] if t >= S('n62') else [])
    if sid == 'morning' and t < S('n54'): items = [('RADIOACTIVE CLOUD · DRIFTS NORTH-EAST', (215, 190, 90))]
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
    blit(fr, text_spr('NEXT · EPISODE 8', 'mono', 30, (240, 170, 70), 500), W // 2, y, a, 'ct')
    blit(fr, text_spr('THE FRENCH ELECTION', 'osw', 104 if V else 120, (235, 64, 52), 700), W // 2, y + 50, a, 'ct')
    blit(fr, text_spr('ONE VOTE DECIDES EUROPE', 'osw', 54 if V else 50, (255, 255, 255), 600), W // 2, y + (250 if V else 220), a, 'ct')
    blit(fr, text_spr("SUBSCRIBE SO YOU DON'T MISS IT", 'mono', 30, (240, 170, 70), 500), W // 2, y + (350 if V else 310), a, 'ct')


