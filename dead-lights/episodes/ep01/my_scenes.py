# ------------------------------------------------------------------ HUD
LEVELS = [(0.3, 'UNKNOWN ILLNESS', AMB), (1.3, 'LOCAL OUTBREAK', AMB), (2.0, 'SPREADING', ORANGE), (4.5, 'OUT OF CONTROL', ALARM), (99, 'COLLAPSE', ALARM)]


@lru_cache(maxsize=1024)
def hud_sprite(d10, clock, ppl, big, land, lev):
    w, h = (1000, 214) if V else (1920, 104)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, w, h], fill=(6, 9, 15, 215)); d.line([0, h - 1, w, h - 1], fill=(120, 130, 150, 120), width=2)
    lab = font('mono', 19 if V else 17, 500); wht = (240, 242, 245)
    name, col = LEVELS[lev][1], LEVELS[lev][2]
    def c(x, y, l, v, cc, s):
        d.text((x, y), l, font=lab, fill=GREY); d.text((x, y + (24 if V else 20)), v, font=font('osw', s, 600), fill=cc)
    tag = 'SIMULATION · FICTION'; tf = font('mono', 18, 500); tw = tf.getlength(tag)
    if V:
        d.text((28, 12), f'DAY {d10}', font=font('osw', 62, 700), fill=wht)
        x = 28 + font('osw', 62, 700).getlength(f'DAY {d10}') + 22
        d.text((x, 44), clock, font=font('mono', 30, 500), fill=ALARM)
        d.rectangle([w - tw - 44, 22, w - 20, 54], outline=AMB, width=2); d.text((w - tw - 32, 26), tag, font=tf, fill=AMB)
        d.text((w - 20 - font('osw', 26, 600).getlength(name), 66), name, font=font('osw', 26, 600), fill=col)
        c(28, 118, 'PEOPLE BEHIND THE LINE', ppl, ALARM, 44); c(420, 118, 'BIG CITIES LOST', big, AMB, 44); c(720, 118, 'LAND LOST', land, wht, 44)
    else:
        d.text((26, 8), f'DAY {d10}', font=font('osw', 56, 700), fill=wht)
        x = 26 + font('osw', 56, 700).getlength(f'DAY {d10}') + 18
        d.text((x, 38), clock, font=font('mono', 28, 500), fill=ALARM)
        c(420, 14, 'PEOPLE BEHIND THE LINE', ppl, ALARM, 42); c(760, 14, 'BIG CITIES LOST', big, AMB, 42); c(1010, 14, 'LAND LOST', land, wht, 42)
        c(1230, 14, 'STATUS', name, col, 42)
        d.rectangle([w - tw - 44, 34, w - 20, 68], outline=AMB, width=2); d.text((w - tw - 32, 39), tag, font=tf, fill=AMB)
    return np.array(im)


def land_lost(d):
    ks = sorted(float(k) for k in STATS['days']); return float(np.interp(d, ks, [STATS['days'][str(int(k)) if k == int(k) else str(k)]['land'] for k in ks]))


def draw_hud(fr, t):
    if os.environ.get('NOHUD'): return
    d = day(t); fastf = any(a <= t <= b for a, b in [(0.5, E('c0a')), (S('n34'), S('n36') + 3.0)])
    hh = int((d % 1) * 24); mm = int(((d % 1) * 24 % 1) * 60)
    clock = '' if fastf or d >= 27.9 else f'{hh:02d}:{mm // 10}{0}'
    p = people(d) if d > 0.36 else 0
    if t >= S('ch2') and t < S('ch3'): ppl = '1' if t < S('n9') else '2'
    elif p < 1e6: ppl = '11' if d >= 1.2 else '0'
    else: ppl = f'{p / 1e6:.1f}M'
    if p < 1e6 and S('n18') - .5 < t < S('ch5'): ppl = '0.9M'
    if S('ch3') <= t < S('ch4'): ppl = '11' if t < S('n13') else '64'
    if d < 1.6 and t > S('ch1') and t < S('ch4'): b = 0
    else: b = bigs(d)
    lev = next(i for i, l in enumerate(LEVELS) if d < l[0])
    spr = hud_sprite(int(d + 1e-4), clock, ppl, str(b), f'{land_lost(d) * 100:.1f}%' if d > 1.6 else '0%', lev)
    blit(fr, spr, 40 if V else 0, 150 if V else 0)


# ------------------------------------------------------------------ frame
def warp_arr(c, q=2):
    f = 2.0 ** (5 - 8)                      # model grid is zoom 5; world pixels are zoom 8
    s = c[2] / f / q
    M = np.float32([[s, 0, ((AX + 0.5) / f - c[0]) * c[2] / q + W / 2 / q], [0, s, ((AY + 0.5) / f - c[1]) * c[2] / q + H * FY / q]])
    return cv2.warpAffine(ARR, M, (W // q, H // q), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=400)


_rng = np.random.default_rng(4)
_n = sum(cv2.GaussianBlur(_rng.normal(0, 1, (H // 2, W // 2)).astype(np.float32), (0, 0), sg) * sg for sg in (5, 14, 34))
BLOCKS = (np.argsort(np.argsort(_n[::4, ::4].ravel())).reshape(_n[::4, ::4].shape) / _n[::4, ::4].size).astype(np.float32)
BLOCKS = cv2.resize(BLOCKS, (W // 2, H // 2), interpolation=cv2.INTER_CUBIC)
SOFT = {'port', 'bite', 'train', 'dark'}     # city-scale scenes: the 3 km model grid is too coarse, drawn by hand


def render(t):
    sc = next((s for s in SCENES if s['t0'] <= t < s['t1']), SCENES[-1])
    if sc.get('card'): return render_card(t, sc)
    sid = sc['id']; c = shot_cam(sc, t); d = day(t)
    base, lights = scene_map(sc).render(c)
    fr = base.copy()
    if sid in ('rhine', 'plan', 'port', 'train', 'dark', 'bite'): draw_rivers(fr, c)
    if sid in ('air', 'day28', 'open'):
        a = 0.30 * (fade_in(t, T_CLOSE, 0.6) if sid == 'air' else 1.0) * (1 if sid != 'open' else 0)
        ps = scr_polys({'GBR'}, c)
        if a > 0 and ps:
            ov = fr.copy(); cv2.fillPoly(ov, ps, BLUE, cv2.LINE_AA); fr = cv2.addWeighted(ov, a, fr, 1 - a, 0)
    contours = []
    if sid in SOFT:
        L = np.minimum(lights.astype(np.float32) * (1 / 120.0), 1.6) ** 1.7 * np.array([0.36, 0.32, 0.28], np.float32)
        if sid == 'dark':
            k = np.clip((t - T_BLACK) / 7.0, 0, 1) * 1.15
            m = np.clip((BLOCKS - k) * 14 + 1, 0.03, 1)
            if 0 < k < 1.1: m = np.where(np.abs(BLOCKS - k) < 0.03, m * (0.5 + 0.5 * (math.sin(t * 50) > 0)), m)
            L *= cv2.resize(m.astype(np.float32), (W, H), interpolation=cv2.INTER_LINEAR)[..., None]
        f = cv2.add(fr.astype(np.float32) * (1 / 255.0), L)
        fr = (np.clip(f, 0, 1) * 255).astype(np.uint8)
    else:
        A_ = warp_arr(c)
        inf = np.clip((d - A_) * 3.0 + 0.5, 0, 1)                         # behind the front
        dark = np.clip((d - A_ - DARK) * 0.9 + 0.5, 0, 1)                  # power gone
        inf4, dark4 = [cv2.resize(x, (W, H), interpolation=cv2.INTER_LINEAR) for x in (inf, dark)]
        fl = 0.9 + 0.1 * math.sin(t * 7)
        g = lights.astype(np.float32) * (1 / 120.0)
        keep = 1 - 0.965 * dark4
        gr = g[..., 0] * keep * (1 + 0.15 * inf4 * fl); gg = g[..., 1] * keep * (1 - 0.72 * inf4); gb_ = g[..., 2] * keep * (1 - 0.80 * inf4)
        f = fr.astype(np.float32) * (1 / 255.0)
        land = (fr[..., 2] > 24).astype(np.float32)
        f[..., 0] = f[..., 0] * (1 - 0.45 * dark4) + gr + land * inf4 * (0.13 - 0.05 * dark4)
        f[..., 1] = f[..., 1] * (1 - 0.55 * inf4) + gg
        f[..., 2] = f[..., 2] * (1 - 0.55 * inf4) + gb_
        fr = (np.clip(f, 0, 1) * 255).astype(np.uint8)
        contours, _ = cv2.findContours((A_ < d).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    cv2.polylines(fr, scr_polys(ALL, c), True, BORDER, 1, cv2.LINE_AA)
    glow = np.zeros_like(fr)
    for q in contours:
        if len(q) < 8: continue
        qq = q.astype(np.float32)[:, 0]
        n = min(9, max(3, len(qq) // 6)) | 1
        ker = np.ones(n) / n
        x = np.convolve(np.r_[qq[-n:, 0], qq[:, 0], qq[:n, 0]], ker, 'same')[n:-n]; y = np.convolve(np.r_[qq[-n:, 1], qq[:, 1], qq[:n, 1]], ker, 'same')[n:-n]
        pts = [np.round(np.c_[x, y] * 2).astype(np.int32)]
        cv2.polylines(glow, pts, True, (220, 40, 25), 7, cv2.LINE_AA); cv2.polylines(fr, pts, True, (255, 86, 60), 2, cv2.LINE_AA)
    scene_fx(fr, glow, sid, t, c, d)
    gq = cv2.resize(glow, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    fr = cv2.add(fr, cv2.resize(cv2.GaussianBlur(gq, (0, 0), 2.4), (W, H), interpolation=cv2.INTER_LINEAR))
    fr = rotate(fr, scene_angle(sc, t))
    dim = 0
    if sid == 'math': dim = 0.55 * fade_in(t, S('n14') + 0.4, 0.6) * (1 - fade_in(t, S('n16') - 0.3, 0.6))
    if sid == 'plan': dim = 0.45 * fade_in(t, S('n24') + 0.5, 0.6)
    if sid == 'open' and t < 0: dim = 0
    f = cv2.multiply(fr.astype(np.float32), VIG * (1 - dim)); fr = f.clip(0, 255).astype(np.uint8)
    overlays(fr, t, sid, c, d)
    return fr


def draw_rivers(fr, c):
    for xy, rank in RIVERS:
        if rank > (8 if c[2] > 0.8 else 5): continue
        q = np.c_[(xy[:, 0] - c[0]) * c[2] + W / 2, (xy[:, 1] - c[1]) * c[2] + H * FY]
        if q[:, 0].max() < 0 or q[:, 0].min() > W or q[:, 1].max() < 0 or q[:, 1].min() > H: continue
        cv2.polylines(fr, [np.round(q).astype(np.int32)], False, (34, 62, 104), 3 if c[2] > 0.8 else 1, cv2.LINE_AA)


def city(fr, c, p, nm, t0, t, side='r', col=ALARM, size=None):
    x, y = scr(*p, c)
    if t >= t0 and on_screen(x, y): pin(fr, x, y, nm, size or P - 2, side, color=col, alpha=fade_in(t, t0, 0.35))


def pulse(fr, x, y, t, col, r=60, n=3, sp=0.6):
    for i in range(n):
        ph = (t * sp + i / n) % 1
        cv2.circle(fr, (int(x), int(y)), int(8 + r * ph), col, max(1, int(4 * (1 - ph))), cv2.LINE_AA)


def rhine_pts():
    d = json.load(open(os.path.join(A, 'ne_10m_rivers.geojson'))); out = []
    for ft in d['features']:
        if ft['properties'].get('name') in ('Rhin', 'Rhine', 'Lek', 'Waal'):
            g = shape(ft['geometry'])
            out += [np.asarray(q.coords)[:, :2] for q in getattr(g, 'geoms', [g])]
    return out


RHINE = rhine_pts()
FL_SRC = [ZAV, AMS, CDG, FRA]
FL_DST = [MIL, BER, MAD, (16.37, 48.21), (12.5, 41.9), (2.17, 41.39), (21.01, 52.23), (26.1, 44.43), (28.98, 41.01), (12.57, 55.68),
          (-9.14, 38.72), (23.73, 37.98), (37.62, 55.75), (30.52, 50.45), (4.85, 45.75), (18.07, 59.33), (10.75, 59.91), (19.04, 47.5)]
_fr = np.random.default_rng(12)
FLIGHTS = [(FL_SRC[i % 4], FL_DST[int(_fr.integers(len(FL_DST)))], float(_fr.random() * 9), float(_fr.uniform(-0.18, 0.18))) for i in range(110)]
TRAIN = [(4.421, 51.217), (4.44, 51.15), (4.483, 51.017), (4.44, 50.93), (4.36, 50.86), (4.357, 50.845)]


def scene_fx(fr, glow, sid, t, c, d):
    if sid == 'port':
        path = [(3.35, 51.47), (3.75, 51.40), (4.02, 51.38), (4.22, 51.33), (4.30, 51.29)]
        u = 0.25 + 0.75 * ease((t - S('n1')) / (S('n3') - S('n1')))
        lo, la = path_pt(path, u); x, y = scr(lo, la, c)
        q = np.array([scr(*path_pt(path, v), c) for v in np.linspace(0, u, 40)]); dashed(fr, q[::4], (150, 160, 180), 2)
        cv2.circle(glow, (int(x), int(y)), 16, (255, 120, 40), -1); cv2.circle(fr, (int(x), int(y)), 9, (255, 190, 90), -1, cv2.LINE_AA)
        if t >= S('n2') - 0.2:
            pulse(fr, x, y, t, AMB, 70); pill(fr, 'NO RADIO · 9 HOURS', x, y - 74, P - 2, alpha=fade_in(t, S('n2'), 0.3) * (1 - fade_in(t, S('n3'), 0.3)), anchor='cm', bar=AMB)
        city(fr, c, ANT, 'ANTWERP', S('n1'), t, 'r', (60, 130, 245))
        if t >= S('n3'):
            pill(fr, '6 WENT ON BOARD · 4 CAME BACK', x, y - 74, P, (255, 255, 255), (150, 20, 20), fade_in(t, W_('n3', 'Four', 0.4), 0.3), 'cm')
    if sid == 'bite':
        x, y = scr(*HOSP, c); col = ALARM if t >= S('n8') else AMB
        pulse(fr, x, y, t, col, 90, sp=0.5 if t < S('n8') else 1.0); pin(fr, x, y, 'NIGHT WARD · ILSE', P, 'b', color=col)
    if sid == 'train':
        q = np.array([scr(*path_pt(TRAIN, v), c) for v in np.linspace(0, 1, 60)])
        cv2.polylines(fr, [q.astype(np.int32)], False, (150, 160, 180), 3, cv2.LINE_AA)
        u = ease((t - S('n11')) / (S('n12') + 2.2 - S('n11')))
        k = max(2, int(60 * u)); cv2.polylines(fr, [q[:k].astype(np.int32)], False, ALARM, 5, cv2.LINE_AA); cv2.polylines(glow, [q[:k].astype(np.int32)], False, ALARM, 9, cv2.LINE_AA)
        x, y = q[min(59, int(59 * u))]
        if t >= S('n11'): cv2.circle(fr, (int(x), int(y)), 11, (255, 255, 255), -1, cv2.LINE_AA); pill(fr, '07:52', x + 26, y, P - 2, bar=ALARM)
        city(fr, c, (4.421, 51.217), 'ANTWERP CENTRAL', S('n10'), t, 'l'); city(fr, c, BRU, 'BRUSSELS', S('n10') + 0.5, t, 'l', (60, 130, 245) if t < S('n13') else ALARM)
        if t >= S('n13'): x, y = scr(*BRU, c); pulse(fr, x, y, t, ALARM, 80)
    if sid == 'math' and t >= S('n16'):
        city(fr, c, ANT, 'ANTWERP', S('n17'), t, 'l'); city(fr, c, BRU, 'BRUSSELS', S('n17') + .3, t, 'b')
        if d > 2: city(fr, c, PAR, 'PARIS', 0, t, 'l'); city(fr, c, (4.48, 51.92), 'ROTTERDAM', 0, t, 't')
        if d > 2.6: city(fr, c, FRA, 'FRANKFURT', 0, t, 'r')
    if sid == 'air':
        for i, (a, b, off, cv) in enumerate(FLIGHTS):
            t0 = S('n19') + 0.5 + off * (S('de1') - S('n19')) / 10; u = (t - t0) / 7.0
            if not 0 < u < 1 or t0 > S('de1'): continue
            pts = bez(scr(*a, c), scr(*b, c), cv, 50); k = int(49 * u); x, y = pts[k]; x2, y2 = pts[min(49, k + 1)]
            bad = i % 9 == 0
            if bad: cv2.polylines(fr, [pts[:k + 1].astype(np.int32)], False, ALARM, 2, cv2.LINE_AA)
            plane_icon(fr, glow, x, y, math.atan2(y2 - y, x2 - x), ALARM if bad else (235, 215, 140), 9)
        for nm, p, sd in (('BRUSSELS', ZAV, 'l'), ('AMSTERDAM', AMS, 't'), ('PARIS', CDG, 'l'), ('FRANKFURT', FRA, 'r')):
            if t < S('n22'): city(fr, c, p, nm, S('n19') + 0.5, t, sd, AMB, P - 6)
        for nm, p, k, fr_ in (('MILAN', MIL, 'Milan', 0.05), ('BERLIN', BER, 'Berlin', 0.55), ('MADRID', MAD, 'Madrid', 0.75)):
            city(fr, c, p, nm, W_('n22', k, fr_), t)
        if t >= T_CLOSE:
            x, y = scr(-1.8, 52.9, c); pill(fr, 'CLOSED · HOUR 40', x, y, P, (255, 255, 255), (30, 70, 170), fade_in(t, T_CLOSE, 0.3), 'cm')
    if sid == 'plan': city(fr, c, NATOHQ, 'NATO HQ', S('n24'), t, 'b', (60, 130, 245))
    if sid == 'rhine':
        k = fade_in(t, S('n28') + 1.5, 0.8)
        for r in RHINE:
            q = np.array([scr(lo, la, c) for lo, la in r]).astype(np.int32)
            hold = t < T_OPEN
            cv2.polylines(fr, [q], False, (80, 150, 255) if hold else (200, 120, 90), int(2 + 5 * k), cv2.LINE_AA); cv2.polylines(glow, [q], False, (40, 90, 220), int(2 + 8 * k), cv2.LINE_AA)
        city(fr, c, (4.48, 51.92), 'ROTTERDAM', S('n29'), t, 't', (60, 130, 245)); city(fr, c, (7.59, 47.56), 'BASEL', S('n29') + .4, t, 'b', (60, 130, 245))
        city(fr, c, COL, 'COLOGNE', S('n29') + .8, t, 'r', (60, 130, 245) if t < T_OPEN else ALARM)
        if t >= S('n29'):                      # people waiting on the west bank, then crossing
            g = np.random.default_rng(3); x0, y0 = scr(*COL, c); s = c[2]
            for i in range(170):
                a, r = g.uniform(1.9, 4.4), g.uniform(6, 60) * s; dx, dy = math.cos(a) * r - 5 * s, math.sin(a) * r * 0.7
                u = ease((t - T_OPEN - g.random() * 4) / 3.0) if t > T_OPEN else 0
                w = math.sin(t * 2 + i) * 1.5; dx = dx * (1 - u) + (abs(dx) * 0.7 + 6 * s) * u; dy = dy * (1 - 0.5 * u)
                cv2.circle(fr, (int(x0 + dx + w), int(y0 + dy)), 3, ALARM if (i % 57 == 0 and t > T_OPEN) else (240, 225, 190), -1, cv2.LINE_AA)
    if sid == 'dark':
        x, y = scr(*HOSP, c); city(fr, c, HOSP, 'ILSE · HOSPITAL ROOF', S('n33') - 0.2, t, 'r', AMB)
        if t >= S('n33'):
            cv2.circle(glow, (int(x), int(y)), 16, (255, 180, 80), -1); g = np.random.default_rng(5)
            for i in range(120):               # people walking on the Brussels road
                u = (g.random() + (t - S('n33')) * 0.012) % 1; lo, la = path_pt(TRAIN[::-1], u); xx, yy = scr(lo, la, c)
                cv2.circle(fr, (int(xx + g.normal(0, 7)), int(yy + g.normal(0, 7))), 2, (190, 70, 55), -1, cv2.LINE_AA)
        if t >= S('il2'): pulse(fr, x, y, t, AMB, 200, 4, 0.5)
    if sid in ('day28', 'open'):
        if sid == 'open':
            for nm, p, w in (('PARIS', PAR, 'Paris'), ('BERLIN', BER, 'Berlin'), ('MILAN', MIL, 'Milan'), ('MADRID', MAD, 'Madrid')): city(fr, c, p, nm, W_('c0b', w, 0.2), t)
        else:
            if t < S('n36') + 3: city(fr, c, HH, 'HAMBURG', W_('n35', 'Hamburg', 0.8), t); city(fr, c, BUD, 'BUDAPEST', W_('n35', 'Budapest', 0.9), t)
            if t < T_POLL:
                for nm, p, k in (('THE ALPS', (11.3, 47.0), 'mountains'), ('THE NORTH', (15.5, 61.0), 'north'), ('BRITAIN', (-1.8, 52.9), 'island')):
                    x, y = scr(*p, c); t0 = W_('n37', k, 0.4)
                    if t >= t0: pill(fr, nm, x, y, P, (10, 20, 10), GREEN, fade_in(t, t0, 0.3), 'cm')
            if t >= T_FERRY:
                x, y = scr(*FERRY, c); pulse(fr, x, y, t, ALARM, 60, 3, 0.9); cv2.circle(fr, (int(x), int(y)), 7, ALARM, -1, cv2.LINE_AA); cv2.circle(glow, (int(x), int(y)), 16, ALARM, -1)
                pill(fr, 'FERRY · NO ANSWER', x, y + 46, P - 4, alpha=fade_in(t, T_FERRY + .2, 0.3), anchor='cm', bar=ALARM)


def paper(fr, a, x, y, w, h, title, sub, lines, quote=None, stamp=None, qa=1.0):
    rect(fr, x + 14, y + 14, x + w + 14, y + h + 14, (0, 0, 0), 0.5 * a); rect(fr, x, y, x + w, y + h, (236, 232, 222), a)
    ink, grey = (30, 30, 34), (95, 95, 100); yy = y + 40
    for ln in wrap(title, 'osw', 46, w - 100): blit(fr, text_spr(ln, 'osw', 46, ink, 700), x + 50, yy, a); yy += 58
    blit(fr, text_spr(sub, 'mono', 20, grey, 500), x + 52, yy + 6, a); yy += 56
    g = np.random.default_rng(len(title))
    for i in range(lines): rect(fr, x + 50, yy, x + 50 + int((w - 100) * g.uniform(.6, 1)), yy + 14, (185, 182, 174), a); yy += 34
    if quote and qa > 0:
        qs = wrap(quote, 'mont', 38, w - 130); rect(fr, x + 36, yy + 4, x + w - 36, yy + 34 + 50 * len(qs), (255, 226, 120), 0.6 * a * qa)
        for i, ln in enumerate(qs): blit(fr, text_spr(ln, 'mont', 38, ink, 800), x + 58, yy + 14 + i * 50, a * qa)
    if stamp:
        s = text_spr(stamp, 'osw', 38, (200, 30, 40), 700); sx, sy = x + w - s.shape[1] - 60, y + h - 90
        cv2.rectangle(fr, (sx - 16, sy - 4), (sx + s.shape[1] + 12, sy + s.shape[0]), (200, 30, 40), 4, cv2.LINE_AA); blit(fr, s, sx, sy, a)


OPTS = [('1', 'THE MOUNTAINS', 'Cold, empty, far from the lights', GREEN), ('2', 'AN ISLAND', 'If nobody lands there first', (90, 160, 255)), ('3', 'STAY HOME', 'Lock the door. Wait.', AMB)]


def overlays(fr, t, sid, c, d):
    wall = any(S(i[0]) - .35 <= t <= E(i[-1]) + .35 for i in GRIDS.values())
    pw, px_, py_ = (940, 70, 480) if V else (980, 470, 170)
    if sid == 'open' and t >= S('c0c'): big_title(fr, '1 SHIP. 1 BITE.', '1 TRAIN.', fade_in(t, S('c0c'), .4) * (1 - fade_in(t, S('c0d') - .2, .3)), 480 if V else 330)
    if sid == 'bite':
        army_panel(fr, t, 'RABIES · REAL', [(None, 'FIRST SYMPTOMS AFTER · DAYS', 0, 75, W_('n7', 'takes', .6), W_('n7', 'takes', .6) + 1.4, AMB, ''),
                                          (None, 'SURVIVE ONCE SYMPTOMS START · NEARLY', 0, 0, S('n7'), S('n7') + 1, ALARM, '%')], S('n6'), S('n8') - .3, note='WHO · 2–3 MONTHS TYPICAL', side='r')
        if t >= S('n8') and t < S('n9'): big_title(fr, 'THIS ONE', '6 HOURS', fade_in(t, S('n8'), .2) * (1 - fade_in(t, S('n9') - .2, .2)), 600 if V else 330)
        if S('n9') <= t < S('il1') - .3:
            u = t >= W_('n9', 'thirty-four', .55)
            big_title(fr, '08:34' if u else '08:30', 'HE SITS UP' if u else 'HE DIES', fade_in(t, S('n9') + .2, .3), 600 if V else 330)
    if sid == 'train' and not wall: army_panel(fr, t, 'ANTWERP · MORNING OF DAY 1', [(None, 'BITTEN', 0, 11, S('n10') + 1, S('n10') + 2, ALARM, ''), (None, 'IN QUARANTINE', 0, 9, S('n10') + 2.5, S('n10') + 3.2, AMB, ''), (None, 'WENT HOME', 0, 2, S('n10') + 4, S('n10') + 4.4, (255, 255, 255), '')], S('n10') + .6, S('n11') + 3, note='SIMULATED')
    if sid == 'math':
        a = fade_in(t, S('n14') + .4, .5) * (1 - fade_in(t, S('n16') - .4, .4))
        if a > 0: paper(fr, a, px_, py_, pw, 760 if V else 640, 'The Statistical Mechanics of Zombies', 'CORNELL UNIVERSITY · AMERICAN PHYSICAL SOCIETY · MARCH 2015', 4 if V else 3, '"we are largely doomed"', 'REAL STUDY', fade_in(t, W_('n15', 'largely', .8), .3))
        for i, (w, big, small) in enumerate((('One', 'DAY 1', '1 CITY'), ('Fourteen', 'DAY 2', '14 MILLION'), ('More', 'DAY 3', '20 MILLION +'))):
            t0 = W_('n18', w, i * .33); t1 = [W_('n18', 'Fourteen', .3), W_('n18', 'More', .65), S('ch5')][i]
            if t0 <= t < t1: big_title(fr, big, small, fade_in(t, t0, .2), 470 if V else 330)
        if S('n17') <= t < S('n18'): pill(fr, 'OUR MODEL · 1 LIGHT = PEOPLE · SOURCE: NASA NIGHT LIGHTS', W // 2 if V else W - 60, 410 if V else 160, P - 4, anchor='cm' if V else 'rm', bar=AMB)
    if sid == 'air':
        if t < S('n22'): army_panel(fr, t, 'TAKE-OFFS DURING THE MEETING', [(None, 'PLANES', 0, 412, S('n21') + .3, S('n21') + 5, AMB, ''), (None, 'HOURS OF DEBATE', 0, 5, S('n20') + 2.5, S('n20') + 4, (255, 255, 255), '')], S('n20') + 2, S('n22') - .5, note='SIMULATED')
    if sid == 'plan':
        a = fade_in(t, S('n24') + .5, .5) * (1 - fade_in(t, S('n27') + 2.2, .5))
        if a > 0: paper(fr, a, px_, py_, pw, 720 if V else 620, 'CONPLAN 8888-11: Counter-Zombie Dominance', 'US STRATEGIC COMMAND · 30 APRIL 2011 · UNCLASSIFIED', 4, '"This plan was not actually designed as a joke."', 'REAL DOCUMENT', fade_in(t, S('n25') + .5, .4))
    if sid == 'rhine' and t >= T_OPEN: army_panel(fr, t, 'COLOGNE BRIDGE', [(None, 'CROSSED', 0, 11000, T_OPEN + .5, T_OPEN + 4, (255, 255, 255), ''), (None, 'BITTEN', 0, 3, W_('n31', 'Three', .75), W_('n31', 'Three', .75) + .5, ALARM, '')], T_OPEN + .2, S('ch8') - .3, note='SIMULATED')
    if sid == 'day28':
        if S('n36') + 3 <= t < S('n37'): big_title(fr, '25% OF THE LAND', '50% OF THE CITY PEOPLE', fade_in(t, S('n36') + 3, .4) * (1 - fade_in(t, S('n37') - .3, .3)), 900 if V else 330)
        board(fr, t, 'WHERE WOULD YOU GO? COMMENT 1, 2 OR 3', OPTS, T_POLL, S('end') + .2, act=max([i for i, w in enumerate(('One:', 'Two:', 'Three:')) if t >= W_('n39', w[:-1], [.35, .5, .7][i], 2 if i == 0 else 1)], default=-1), accent=AMB)
    lower_third(fr, t, 'il1', 'HOSPITAL PHONE · ILSE', 'NL'); lower_third(fr, t, 'ra1', 'NATO NET · COLOGNE', 'EN'); lower_third(fr, t, 'il2', 'RADIO · ANTWERP · ILSE', 'NL')
    for lid in ('de1', 'uk1'): statement(fr, t, lid)
    tv_wall(fr, t); draw_hud(fr, t)
    if t >= S('end') + .3: end_card(fr, t)
    draw_subs(fr, t); part_overlay(fr, t)


def end_card(fr, t):
    a = fade_in(t, S('end') + .3, .5); y = int(H * .28)
    if V: y = int(H * .22)
    rect(fr, 0, y, W, y + (500 if V else 440), (3, 5, 10), 0.86 * a); y += 40
    blit(fr, text_spr('NEXT · EPISODE 2', 'mono', 30, AMB, 500), W // 2, y, a, 'ct'); blit(fr, text_spr('THE ISLAND', 'osw', 140 if V else 130, ALARM, 700), W // 2, y + 50, a, 'ct')
    blit(fr, text_spr('A FERRY IS MISSING', 'osw', 54 if V else 50, (255, 255, 255), 600), W // 2, y + (250 if V else 220), a, 'ct'); blit(fr, text_spr('FOLLOW FOR DAY 4', 'mono', 30, AMB, 500), W // 2, y + (350 if V else 310), a, 'ct')


def render_card(t, sc):
    fr = np.zeros((H, W, 3), np.uint8); u = (t - sc['t0']) / (sc['t1'] - sc['t0']); a = max(0, min(1, u / .15, (1 - u) / .12 + .15)); z = 1 + .06 * u
    if sc['id'] == 'title':
        blit(fr, text_spr('EPISODE 1', 'mono', 34, AMB, 500, track=4), W // 2, H // 2 - 190, a, 'ct')
        s = text_spr('DEAD LIGHTS', 'osw', int((180 if V else 200) * z), (255, 255, 255), 700, track=6).copy()
        if int(t * 11) % 5 == 0: s[..., 3] = (s[..., 3] * 0.45).astype(np.uint8)      # failing neon
        blit(fr, s, W // 2, H // 2 - 140, a, 'ct'); blit(fr, text_spr('72 HOURS', 'osw', 70, ALARM, 600, track=6), W // 2, H // 2 + 120, a, 'ct')
        blit(fr, text_spr('A SIMULATION · THE OUTBREAK IS FICTION', 'mono', 22, GREY, 500), W // 2, H // 2 + 270, a, 'ct')
    else:
        m = LN[sc['id']]['meta']; blit(fr, text_spr(f"CHAPTER {m['num']}", 'mono', 30, GREY, 500, track=4), W // 2, H // 2 - 130, a, 'ct')
        blit(fr, text_spr(m['title'], 'osw', int((120 if V else 130) * z), (255, 255, 255), 700, track=4), W // 2, H // 2 - 80, a, 'ct')
        blit(fr, text_spr(m['when'], 'mono', 30 if V else 34, ALARM, 500), W // 2, H // 2 + 110, a, 'ct'); rect(fr, W // 2 - 60, H // 2 + 176, W // 2 + 60, H // 2 + 180, ALARM, a)
    glitch(fr, t, sc['t0'], .3)
    if V: draw_hud(fr, t)
    part_overlay(fr, t)
    return fr


# ------------------------------------------------------------------ TikTok parts
PARTS = {1: (0.0, S('ch2') - .3, 'EVERY BLACK HOLE HERE WAS A CITY'), 2: (S('n5') - .2, S('ch4') - .3, 'THE BITE TAKES 6 HOURS'),
         3: (S('n14') - .2, S('ch5') - .3, 'PHYSICISTS SIMULATED ZOMBIES. WE ARE DOOMED.'), 4: (S('n19') - .2, S('ch7') - .3, 'DO YOU CLOSE THE AIRPORTS?'),
         5: (S('n28') - .2, S('ch9') - .3, '200,000 PEOPLE. ONE CLOSED BRIDGE.'), 6: (S('n34') - .2, TOTAL, 'EUROPE, 28 DAYS AFTER THE FIRST BITE')}


def part_overlay(fr, t):
    if not PART: return
    t0, t1, hook = PARTS[PART]; pill(fr, f'DEAD LIGHTS · PART {PART}', W // 2, 90, 30, (255, 255, 255), (150, 20, 20), 1, 'cm')
    if t < t0 + 2.4:
        a = 1 - fade_in(t, t0 + 1.9, .5); y = int(H * .36); ls = wrap(hook, 'osw', 84, W - 120)[:3]; rect(fr, 0, y, W, y + 50 + 98 * len(ls), (3, 5, 10), .72 * a)
        for i, ln in enumerate(ls): blit(fr, text_spr(ln, 'osw', 84, (255, 255, 255), 700, stroke=3), W // 2, y + 18 + i * 98, a, 'ct')
    if PART < 6 and t > t1 - 2.2:
        a = fade_in(t, t1 - 2.2, .3); y = int(H * .40); rect(fr, 0, y, W, y + 260, (3, 5, 10), .82 * a)
        blit(fr, text_spr(f'PART {PART + 1}', 'osw', 130, ALARM, 700), W // 2, y + 20, a, 'ct'); blit(fr, text_spr('IS ON MY PROFILE', 'osw', 60, (255, 255, 255), 600), W // 2, y + 170, a, 'ct')
