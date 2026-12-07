
# ================================================================== EPISODE 4 · BLACKOUT
def fmt(n): return f"{int(round(n)):,}"

def W_(line, key, frac=0.5, nth=1):
    return word_at(line, key, frac, nth)


# key moments (word-synced)
T_OFF0 = W_('c0a', 'ninety', 0.3)              # cold open: eleven countries go dark
T_IBERIA = W_('n9', 'lost', 0.4)
T_DRONE = S('n11') + 0.8
T_HIT = W_('n12', 'targets', 0.4)
T_ORDERS = W_('n13', 'Breakers', 0.3)
T_2015 = W_('n14', 'December', 0.3)
T_BURN = W_('n15', 'burn', 0.4)
T_RAIL = S('n16') + 0.6
T_2025 = W_('n17', 'November', 0.3)
T_FORTY = W_('n18', 'forty', 0.3)
T_TRAIN = W_('n19', 'stops', 0.3)
T_FAKE1 = W_('n22', 'fake', 0.3)
T_FAKE2 = W_('n23', 'fake', 0.3)
T_2022 = W_('n24', 'March', 0.3)
T_SHELL = W_('n27', 'artillery', 0.3)
T_FLOW = S('n28') + 0.3
T_TRIP = W_('n32', 'trip', 0.4)
T_HACK = W_('n32', 'breakers', 0.3)
T_FALL = W_('n33', 'Fifty', 0.1)
T_SHED = W_('n34', 'lights', 0.3)
T_REST = W_('n39', 'Paris', 0.2)
T_MISS = S('n41') + 0.4
T_FIRE = W_('n44', 'fires', 0.4)
T_SIX = W_('n46', 'six', 0.3)

ESC = {1: 'TENSION', 2: 'CRISIS', 3: 'REGIONAL WAR', 4: 'BLOC WAR', 5: 'NUCLEAR WAR'}
EVENTS = [
    (0.0, dict(date='17 MAR 2031', day=12, clock='19:02', dead=13120, ref=1550000, nuc=2, war=35, esc=5), False),
    (S('ch1'), dict(date='16 MAR 2031', day=11, clock='10:00', dead=12410, ref=1050000), False),
    (S('ch2'), dict(clock='22:00'), False),
    (S('ch3'), dict(date='17 MAR 2031', day=12, clock='02:00'), False),
    (T_BURN + 0.3, dict(dead=12440), True),
    (S('ch4'), dict(clock='06:00'), False),
    (T_FORTY + 0.3, dict(dead=12470), True),
    (S('ch5'), dict(clock='09:00'), False),
    (S('ch6'), dict(clock='12:00'), False),
    (T_SHELL + 0.3, dict(dead=13090), True),
    (T_FLOW + 0.3, dict(ref=1550000), True),
    (S('ch7'), dict(clock='19:02'), False),
    (T_SHED + 0.3, dict(dead=13120), True),
    (S('ch8'), dict(clock='22:00'), False),
    (S('n37'), dict(dead=13310), True),
    (S('ch9'), dict(date='18 MAR 2031', day=13, clock='03:00'), False),
    (T_FIRE + 0.3, dict(dead=13370), True),
    (S('ch10'), dict(clock='09:00'), False),
]


def freq_at(t, sid):
    """Grid frequency shown on the HUD pill (Hz); None = pill hidden."""
    if sid == 'open':
        u = ease((t - T_OFF0 + 1.0) / 4.0)
        return 50.0 - 1.2 * u
    if sid in ('grid', 'firstnight', 'offer'):
        if sid == 'firstnight' and t >= T_BURN:
            return 49.86 + 0.03 * math.sin(t * 3)
        return 50.0 + 0.01 * math.sin(t * 2)
    if sid == 'blackout':
        if t < T_TRIP: return 50.0 + 0.01 * math.sin(t * 2)
        u = ease((t - T_TRIP) / max(T_SHED - T_TRIP, 1.0))
        return 50.0 - 1.1 * u
    if sid in ('dark', 'shield', 'sixdays'):
        return 49.95 + 0.02 * math.sin(t * 2)
    return None


def grid_pill(fr, t, s):
    sc = next((o for o in SCENES if o['t0'] <= t < o['t1']), None)
    if sc is None or sc.get('card'): return
    f = freq_at(t, sc['id'])
    if f is None: return
    if f >= 49.8: fg, bg = (10, 20, 10), (110, 220, 140)
    elif f >= 49.2: fg, bg = (20, 10, 0), (240, 170, 70)
    else:
        fg, bg = (255, 255, 255), ((215, 38, 32) if int(t * 2) % 2 == 0 else (150, 20, 20))
    txt = f'EUROPE GRID · {f:05.2f} HZ'
    if sc['id'] == 'blackout' and t >= T_SHED: txt += ' · LOAD SHEDDING'
    if sc['id'] == 'dark' and t >= S('n38'): txt = 'BLACK START · RESTORING' if t < T_REST else 'BLACK START · 52% RESTORED'
    x, y = (W // 2, 455) if V else (W - 30, 150)
    pill(fr, txt, x, y, 26 if V else 22, fg, bg, 1, 'cm' if V else 'rm')


def hud_state(t):
    st, prev, tch = {}, {}, {}
    for te, vals, anim in EVENTS:
        if te > t: break
        for k, v in vals.items():
            prev[k] = st.get(k, v) if anim else v
            st[k] = v; tch[k] = te
    out = dict(st)
    for k in ('dead', 'ref', 'nuc', 'war'):
        if k in tch:
            u = ease((t - tch[k]) / 1.4)
            out[k] = prev[k] + (st[k] - prev[k]) * u
    return out


@lru_cache(maxsize=512)
def hud_sprite(date, day, clock, dead, ref, nuc, war, esc, blink):
    w, h = (1000, 270) if V else (1920, 104)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, w, h], fill=(6, 9, 15, 205))
    d.line([0, h - 1, w, h - 1], fill=(120, 130, 150, 120), width=2)
    red, amber, yel, wht, grey = (235, 64, 52), (240, 170, 70), (255, 214, 92), (240, 242, 245), (140, 148, 160)
    lab = font('mono', 19 if V else 17, 500)

    def col(x, y, label, val, color, vs):
        d.text((x, y), label, font=lab, fill=grey)
        d.text((x, y + (24 if V else 20)), val, font=font('osw', vs, 600), fill=color)

    sub = f'WAR DAY {day}' + (f' · {clock}' if clock else '')
    cols = [(255, 200, 80), (245, 160, 60), (240, 110, 50), (230, 60, 45), (200, 20, 30)]
    if V:
        d.text((28, 16), date, font=font('osw', 52, 600), fill=wht)
        d.text((30, 86), sub, font=font('mono', 26, 500), fill=red)
        tag = 'SIMULATION · NOT REAL'
        tw = font('mono', 18, 500).getlength(tag)
        d.rectangle([w - tw - 44, 22, w - 20, 54], outline=amber, width=2)
        d.text((w - tw - 32, 26), tag, font=font('mono', 18, 500), fill=amber)
        xs = [28, 268, 520, 760]
        col(xs[0], 128, 'DEAD', fmt(dead), wht, 40); col(xs[1], 128, 'REFUGEES', fmt(ref), amber, 40)
        col(xs[2], 128, 'NUCLEAR', fmt(nuc), yel, 40); col(xs[3], 128, 'AT WAR', fmt(war), red, 40)
        by, sx, sw = 222, 190, 108
        d.text((28, by + 2), 'ESCALATION', font=lab, fill=grey)
        for i in range(5):
            on = i < esc; c = cols[i]
            if on and i == esc - 1 and blink: c = tuple(min(255, int(v * 1.25)) for v in c)
            d.rectangle([sx + i * (sw + 6), by, sx + i * (sw + 6) + sw, by + 22], fill=c + (255,) if on else (40, 44, 52, 255))
        d.text((sx + 5 * (sw + 6) + 10, by - 2), f'{esc} · {ESC[esc]}', font=font('osw', 24, 600), fill=red if esc >= 4 else amber)
    else:
        d.text((26, 6), date, font=font('osw', 40, 600), fill=wht)
        d.text((28, 60), sub, font=font('mono', 22, 500), fill=red)
        xs = [360, 590, 860, 1060]
        col(xs[0], 14, 'DEAD', fmt(dead), wht, 42); col(xs[1], 14, 'REFUGEES', fmt(ref), amber, 42)
        col(xs[2], 14, 'NUCLEAR DETONATIONS', fmt(nuc), yel, 42); col(xs[3], 14, 'COUNTRIES AT WAR', fmt(war), red, 42)
        d.text((1340, 14), 'ESCALATION', font=lab, fill=grey)
        sx, sw = 1340, 96
        for i in range(5):
            on = i < esc; c = cols[i]
            if on and i == esc - 1 and blink: c = tuple(min(255, int(v * 1.25)) for v in c)
            d.rectangle([sx + i * (sw + 6), 40, sx + i * (sw + 6) + sw, 58], fill=c + (255,) if on else (40, 44, 52, 255))
        d.text((sx, 64), f'{esc} · {ESC[esc]}', font=font('osw', 24, 600), fill=red if esc >= 4 else amber)
    return np.array(im)


def hud_on(t):
    return True



def draw_hud(fr, t):
    if os.environ.get('NOHUD'): return          # clean frames for thumbnails and covers
    s = hud_state(t)
    blink = (s['esc'] >= 4) and int(t * 2) % 2 == 0
    spr = hud_sprite(s['date'], s['day'], s.get('clock', ''), int(s['dead']), int(s['ref']), int(round(s['nuc'])),
                     int(round(s['war'])), s['esc'], blink)
    if V:
        blit(fr, spr, 40, 150)
    else:
        blit(fr, spr, 0, 0)
        blit(fr, text_spr('SIMULATION · NOT REAL', 'mono', 18, (240, 170, 70), 500), W - 30, 112, 1, 'rt')
    grid_pill(fr, t, s)


# ------------------------------------------------------------------ places
BXL = (4.35, 50.85); PARIS = (2.35, 48.86); BERLIN = (13.40, 52.52); WARSAW = (21.01, 52.23); MADRID = (-3.70, 40.42)
LISBON = (-9.14, 38.72); FRANKFURT = (8.68, 50.11); BIALYSTOK = (23.16, 53.13); LUBLIN = (22.57, 51.25)
ODESA = (30.73, 46.48); CHISINAU = (28.86, 47.01); ISACCEA = (28.46, 45.27); CONST = (28.65, 44.17); IASI = (27.60, 47.16)
VILNIUS = (25.28, 54.69); BELCHATOW = (19.33, 51.27); JANSCH = (14.46, 51.83); ROVINARI = (23.16, 44.91)
MOSCOW = (37.62, 55.75); WASH = (-77.04, 38.90); CORRIDOR = (23.12, 54.14); MIKA = (21.55, 51.95)
ALL = list(COUNTRIES.keys())
DARK11 = ['DEU', 'POL', 'CZE', 'AUT', 'SVK', 'HUN', 'NLD', 'CHE', 'ITA', 'FRA', 'ESP']
AFTER = {'FRA': 0.0, 'ESP': 0.0, 'NLD': 0.2, 'CHE': 0.2, 'ITA': 0.3, 'DEU': 0.45, 'AUT': 0.4, 'CZE': 0.5, 'HUN': 0.5,
         'SVK': 0.5, 'POL': 0.85}
SYNC = {'PRT', 'ESP', 'FRA', 'BEL', 'NLD', 'LUX', 'DEU', 'CHE', 'AUT', 'ITA', 'SVN', 'HRV', 'BIH', 'SRB', 'MNE', 'MKD', 'ALB',
        'GRC', 'BGR', 'ROU', 'HUN', 'SVK', 'CZE', 'POL', 'DNK', 'LTU', 'LVA', 'EST', 'TUR'}
LINKS = [('FR–DE', [(7.55, 48.55), (8.45, 48.75)]), ('DE–PL', [(14.35, 52.30), (15.25, 52.35)]),
         ('AT–IT', [(12.20, 46.90), (12.35, 46.35)])]
CH_COL.update({'UA NOW': (25, 110, 220)})


def kmv(h, v): return v if V else h


SCENES = [
    dict(id='open', t0=0.0, t1=S('title'), a=cam(9.0, 50.0, kmv(1700, 1900)), b=cam(11.0, 48.5, kmv(2700, 3000)),
         poi=(13.40, 52.52, 120)),
    dict(id='title', t0=S('title'), t1=S('ch1'), card=True),
]
_CH = [('ch1', 'n1', 'offer', cam(4.40, 50.85, kmv(520, 600)), cam(13.0, 50.5, kmv(2300, 2600)), (4.35, 50.85, 90)),
       ('ch2', 'n6', 'grid', cam(10.0, 47.5, kmv(3600, 3900)), cam(6.0, 45.5, kmv(2600, 2900)), (2.35, 48.86, 200)),
       ('ch3', 'n11', 'firstnight', cam(12.5, 51.0, kmv(1100, 1250)), cam(9.5, 50.6, kmv(520, 600)), (8.68, 50.11, 60)),
       ('ch4', 'n16', 'rails', cam(19.0, 52.0, kmv(750, 850)), cam(22.8, 53.0, kmv(260, 300)), (23.16, 53.13, 50)),
       ('ch5', 'n21', 'wall', cam(12.0, 49.0, kmv(2600, 2900)), cam(16.0, 48.5, kmv(2000, 2300)), (13.40, 52.52, 120)),
       ('ch6', 'n26', 'south', cam(30.2, 46.4, kmv(420, 480)), cam(28.6, 45.7, kmv(330, 380)), (30.73, 46.48, 60)),
       ('ch7', 'n31', 'blackout', cam(11.0, 49.0, kmv(1500, 1700)), cam(10.0, 48.5, kmv(2900, 3200)), (7.9, 48.65, 70)),
       ('ch8', 'n36', 'dark', cam(10.0, 48.5, kmv(2900, 3200)), cam(21.0, 52.23, kmv(220, 260)), (21.01, 52.23, 50)),
       ('ch9', 'n40', 'shield', cam(25.0, 50.5, kmv(1500, 1700)), cam(20.0, 51.6, kmv(800, 900)), (19.33, 51.27, 70)),
       ('ch10', 'n45', 'sixdays', cam(4.35, 50.85, kmv(300, 340)), cam(10.0, 50.5, kmv(1500, 1700)), (4.35, 50.85, 60))]
for k, (ch, first, sid, a, b, poi) in enumerate(_CH):
    nxt = _CH[k + 1][0] if k + 1 < len(_CH) else None
    SCENES.append(dict(id=ch, t0=S(ch), t1=S(first), card=True))
    SCENES.append(dict(id=sid, t0=S(first), t1=S(nxt) if nxt else TOTAL + 1, a=a, b=b, poi=poi))


def country_dark(t, sid):
    d = {'LTU': 0.95}
    if sid == 'open':
        for i, iso in enumerate(DARK11):
            d[iso] = 0.88 * fade_in(t, T_OFF0 + 0.45 * i, 0.6)
    elif sid == 'grid':
        if S('n9') <= t < S('n10') + 0.5:
            k = fade_in(t, T_IBERIA, 0.6) * (1 - fade_in(t, S('n10'), 0.6))
            d['ESP'] = d['PRT'] = 0.9 * k
    elif sid == 'blackout':
        for i, iso in enumerate(DARK11):
            k = 0.88 * fade_in(t, T_SHED + 0.4 * i, 0.5)
            if S('n33') <= t < T_SHED and i % 3 == 0:
                k = max(k, 0.35 * (np.sin(t * 13 + i) > 0.3))           # regions shed before the collapse
            d[iso] = k
    elif sid == 'dark':
        for iso in DARK11:
            d[iso] = 0.88 + (AFTER[iso] - 0.88) * ease((t - T_REST - 0.4 * DARK11.index(iso) * 0.2) / 1.5) if t > T_REST else 0.88
    elif sid in ('shield', 'sixdays'):
        d.update(AFTER)
    return d


def blackout(c, t, sid):
    q = 8
    D = np.zeros((H // q, W // q), np.float32)
    for iso, k in country_dark(t, sid).items():
        if k <= 0.01: continue
        D = np.maximum(D, poly_mask({iso}, c, q) * k)
    x, y = scr(*CONST, c)                                   # Constanța: dark since 14 March
    r = 125 * km_px(CONST[1], c) / q
    if -r < x / q < W / q + r and -r < y / q < H / q + r:
        mk = np.zeros_like(D); cv2.circle(mk, (int(x / q), int(y / q)), max(1, int(r)), 0.95, -1, cv2.LINE_AA)
        D = np.maximum(D, cv2.GaussianBlur(mk, (0, 0), max(0.6, r * 0.2)))
    D = cv2.resize(D, (W, H), interpolation=cv2.INTER_LINEAR)
    return 1 - 0.97 * np.clip(D, 0, 1)


def _load_rivers():
    out = []
    for fn in ('ne_10m_rivers.geojson', 'ne_10m_rivers_europe.geojson'):
        p = os.path.join(A, fn)
        if not os.path.exists(p): continue
        for ft in json.load(open(p))['features']:
            g = shape(ft['geometry'])
            if not g.intersects(box(-12, 34, 50, 72)): continue
            for ln in getattr(g, 'geoms', [g]):
                xy = np.asarray(ln.coords)
                x, y = merc(xy[:, 0], xy[:, 1])
                out.append((np.c_[x, y], ft['properties'].get('scalerank', 6) or 6))
    return out


RIVERS = _load_rivers()


def kmv(h, v): return v if V else h


def scene_map(sc):
    if sc.get('map') is None:
        for o in SCENES:
            if o is not sc and o.get('map') is not None:
                o['map'] = None
        import gc; gc.collect()
        print('scene', sc['id'], flush=True)
        cams = [sc['a'], sc['b']]
        if V and sc.get('poi'):
            cams.append(cam(*sc['poi']))
        sc['map'] = HiResMap(cams)
    return sc['map']


# ------------------------------------------------------------------ camera: never still
SHOT = 3.0          # vertical cut length (s): ~20 cuts a minute in the TikTok parts
_PUNCH = [(1.00, 0.00, 0.00), (1.32, 0.10, -0.06), (1.18, -0.12, 0.05), (1.45, 0.04, 0.10), (1.10, -0.06, -0.10)]


def shot_cam(sc, t):
    """Base move a->b with ease; whip-in at the start of each scene; punch-in cuts every SHOT seconds in 9:16;
    a close-up on a place for the first seconds of a TikTok part."""
    u = (t - sc['t0']) / max(sc['t1'] - sc['t0'], 0.01)
    c = lerp_cam(sc['a'], sc['b'], min(u, 1))
    w = t - sc['t0']
    if w < 0.45:  # whip: fast pan settling on the opening frame
        k = (1 - ease(w / 0.45))
        c = c + np.array([k * 0.55 * W / c[2], -k * 0.12 * H / c[2], 0])
    if V:
        n = int(w // SHOT)
        z, dx, dy = _PUNCH[n % len(_PUNCH)] if n else _PUNCH[0]
        uu = (w % SHOT) / SHOT
        z *= 1 + 0.05 * uu                              # slow push inside each shot
        c = np.array([c[0] + dx * W / c[2] * 0.5, c[1] + dy * H / c[2] * 0.5, c[2] * z])
    if PART and sc.get('poi'):
        p0 = PARTS[PART][0]
        if p0 - 0.5 <= t < p0 + 2.6:                   # parts open on a close-up, never the wide map
            k = 1 - ease(max(0.0, (t - p0 - 1.6) / 1.0))
            cp = cam(*sc['poi']); cp[2] *= 1 + 0.06 * min(1, (t - p0 + 0.5) / 2.6)
            c = lerp_cam(c, cp, k) if k < 1 else cp
    return c


def scene_angle(sc, t):
    u = (t - sc['t0']) / max(sc['t1'] - sc['t0'], 0.01)
    return (-1.6 + 3.2 * ease(min(u, 1))) * (1 if sum(map(ord, sc['id'])) % 2 else -1)


def rotate(fr, ang):
    M = cv2.getRotationMatrix2D((W / 2, H * FY), ang, 1.07)
    return cv2.warpAffine(fr, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


YY, XX = np.mgrid[0:H, 0:W]
HATCH = (((XX + YY) % 26) < 3)
VIG = (1 - 0.5 * np.clip(((XX - W / 2) / (W * 0.75)) ** 2 + ((YY - H * 0.55) / (H * 0.8)) ** 2, 0, 1)).astype(np.float32)[..., None]
del XX, YY
BORDER = (92, 104, 128)
BLUE, REDC, ORANGE, CYAN = (45, 105, 225), (215, 38, 32), (235, 125, 35), (80, 220, 230)
P = 30 if V else 26


def fade_in(t, t0, d=0.6):
    return min(max((t - t0) / d, 0), 1)


def km_px(lat, c):
    return 1000 / (40075016.686 * math.cos(math.radians(lat)) / Z8) * c[2]


def draw_rivers(fr, c):
    for xy, rank in RIVERS:
        if rank > (8 if c[2] > 0.8 else 5): continue
        q = np.empty_like(xy)
        q[:, 0] = (xy[:, 0] - c[0]) * c[2] + W / 2; q[:, 1] = (xy[:, 1] - c[1]) * c[2] + H * FY
        if q[:, 0].max() < 0 or q[:, 0].min() > W or q[:, 1].max() < 0 or q[:, 1].min() > H: continue
        cv2.polylines(fr, [np.round(q).astype(np.int32)], False, (30, 52, 86), 2 if c[2] > 0.8 else 1, cv2.LINE_AA)


def dashed(fr, pts, color, w=2, seg=16):
    for i in range(len(pts) - 1):
        p0, p1 = np.array(pts[i], float), np.array(pts[i + 1], float)
        n = max(1, int(np.hypot(*(p1 - p0)) / seg))
        for j in range(0, n, 2):
            a0 = p0 + (p1 - p0) * j / n; a1 = p0 + (p1 - p0) * min(j + 1, n) / n
            cv2.line(fr, tuple(a0.astype(int)), tuple(a1.astype(int)), color, w, cv2.LINE_AA)


# ------------------------------------------------------------------ widgets
@lru_cache(maxsize=256)
def card_spr(w, h, r, fill, outline=None):
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle([0, 0, w - 1, h - 1], r, fill=fill, outline=outline, width=2 if outline else 0)
    return np.array(im)


@lru_cache(maxsize=128)
def notif_spr(app, when, title, body, accent):
    w = 900 if V else 680
    lines = wrap(body, 'mont', 22, w - 110)[:2]
    h = 96 + 30 * len(lines)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 22, fill=(28, 32, 42, 236), outline=(70, 78, 96, 255), width=2)
    d.rounded_rectangle([22, 22, 62, 62], 10, fill=accent + (255,))
    d.text((34, 22), '!', font=font('osw', 30, 700), fill=(255, 255, 255))
    d.text((78, 18), app, font=font('mono', 18, 500), fill=(150, 158, 172))
    d.text((w - 24 - font('mono', 18, 500).getlength(when), 18), when, font=font('mono', 18, 500), fill=(150, 158, 172))
    d.text((78, 42), title, font=font('mont', 23 if not V else 25, 800), fill=(245, 246, 248))
    for i, ln in enumerate(lines):
        d.text((78, 80 + 30 * i), ln, font=font('mont', 22, 500), fill=(200, 205, 214))
    return np.array(im)


def notif_stack(fr, t, items, t_end):
    """items: (t_appear, app, when, title, body, accent); newest on top, slides in."""
    shown = [it for it in items if it[0] <= t < t_end + 0.4]
    if not shown: return
    a_end = 1 - fade_in(t, t_end, 0.4)
    x0 = (W - 900) // 2 if V else W - 720
    y = 860 if V else 140
    for it in reversed(shown[-3:] if V else shown[-4:]):
        spr = notif_spr(*it[1:])
        u = ease((t - it[0]) / 0.45)
        dx = 0 if V else int((1 - u) * 760)
        dy = int((1 - u) * -60) if V else 0
        blit(fr, spr, x0 + dx, y + dy, u * a_end)
        y += spr.shape[0] + 14


def timeline_bar(fr, t, year, a=1.0):
    if a <= 0: return
    y = 300 if V else 42
    x0, x1 = (90, W - 90) if V else (420, W - 420)
    rect(fr, x0 - 30, y - 28, x1 + 30, y + 46, (6, 9, 15), 0.7 * a)
    cv2.line(fr, (x0, y), (x1, y), (120, 130, 150), 2, cv2.LINE_AA)
    for yr in range(2026, 2032):
        x = x0 + (x1 - x0) * (yr - 2026) / 5
        cv2.line(fr, (int(x), y - 8), (int(x), y + 8), (120, 130, 150), 2, cv2.LINE_AA)
        blit(fr, text_spr(str(yr), 'mono', 20, (190, 196, 206), 500), x, y + 14, a, 'ct')
    x = x0 + (x1 - x0) * (min(max(year, 2026), 2031) - 2026) / 5
    cv2.line(fr, (x0, y), (int(x), y), (235, 64, 52), 4, cv2.LINE_AA)
    cv2.circle(fr, (int(x), y), 10, (235, 64, 52), -1, cv2.LINE_AA)
    cv2.circle(fr, (int(x), y), 4, (255, 255, 255), -1, cv2.LINE_AA)


def army_panel(fr, t, title, rows, t0, t1, note='ESTIMATES · SIMULATED', side='r'):
    """rows: (flag or None, label, v0, v1, ta, tb, color, suffix)"""
    if not (t0 <= t <= t1 + 0.4): return
    a = fade_in(t, t0, 0.4) * (1 - fade_in(t, t1, 0.4))
    w = 1000 if V else 560
    x = 40 if V else (W - w - 40 if side == 'r' else 30)
    y = 500 if V else (150 if side == 'r' else 250)
    h = 74 + 76 * len(rows)
    rect(fr, x, y, x + w, y + h, (6, 9, 15), 0.84 * a)
    rect(fr, x, y, x + w, y + 5, (240, 170, 70), a)
    blit(fr, text_spr(title, 'osw', 30, (255, 255, 255), 600, track=1), x + 22, y + 16, a)
    blit(fr, text_spr(note, 'mono', 16, (150, 158, 172), 500), x + w - 20, y + 26, a, 'rt')
    for i, (fl, lab, v0, v1, ta, tb, col, suf) in enumerate(rows):
        yy = y + 70 + 76 * i
        tx = x + 22
        if fl:
            f = flag(fl, 40); blit(fr, f, tx, yy + 10, a); tx += f.shape[1] + 16
        blit(fr, text_spr(lab, 'mono', 20, (190, 196, 206), 500), tx, yy + 4, a)
        u = ease((t - ta) / max(tb - ta, 0.01))
        v = v0 + (v1 - v0) * u
        val = (f'{v / 1e6:.2f}M' if abs(v1) >= 1e6 else fmt(v)) + suf
        blit(fr, text_spr(val, 'osw', 40, col, 600), x + w - 22, yy - 2, a, 'rt')
        bw = (w - 44) * min(1, abs(v) / max(abs(v0), abs(v1), 1))
        rect(fr, x + 22, yy + 54, x + 22 + bw, yy + 60, col, 0.8 * a)


TICK = ['EU STOCKS −11.2%', 'GAS (TTF) +210%', 'BRENT +38%', 'GOLD +9.4%', 'EUR/USD −4.1%', 'RON/EUR −6.3%',
        'BLACK SEA WAR-RISK INSURANCE ×10', 'FLIGHTS CANCELLED 14,200', 'WHEAT +44%', 'DEFENCE STOCKS +31%']


def ticker(fr, t, t0, t1, items=TICK):
    if not (t0 <= t <= t1): return
    a = fade_in(t, t0, 0.4) * (1 - fade_in(t, t1 - 0.4, 0.4))
    y = 1620 if V else H - 48
    rect(fr, 0, y, W, y + 48, (8, 10, 16), 0.9 * a)
    rect(fr, 0, y, 170, y + 48, (200, 30, 40), a)
    blit(fr, text_spr('MARKETS', 'osw', 26, (255, 255, 255), 700), 85, y + 24, a, 'cm')
    xx = 190 - ((t - t0) * 110) % 3000
    while xx < W:
        for it in items:
            col = (235, 80, 70) if '−' in it or 'CANCEL' in it else (110, 220, 140) if '+' in it else (240, 170, 70)
            s_ = text_spr(it, 'mono', 24, col, 500)
            if xx + s_.shape[1] > 0: blit(fr, s_, xx, y + 24, a, 'lm')
            xx += s_.shape[1] + 60
            if xx > W: break
    rect(fr, 0, y, 170, y + 48, (200, 30, 40), a)
    blit(fr, text_spr('MARKETS', 'osw', 26, (255, 255, 255), 700), 85, y + 24, a, 'cm')



def big_title(fr, l1, l2, a, y=None):
    if a <= 0: return
    if V:
        y = y or 520
        blit(fr, text_spr(l1, 'osw', 112, (255, 255, 255), 700, stroke=4), W // 2, y, a, 'ct')
        blit(fr, text_spr(l2, 'osw', 84, (235, 64, 52), 700, stroke=4), W // 2, y + 134, a, 'ct')
    else:
        y = y or 330
        blit(fr, text_spr(l1, 'osw', 104, (255, 255, 255), 700, stroke=4), 80, y, a, 'lt')
        blit(fr, text_spr(l2, 'osw', 80, (235, 64, 52), 700, stroke=4), 80, y + 128, a, 'lt')


def glitch(fr, t, t0, d=0.35):
    if not (t0 <= t < t0 + d): return
    k = 1 - (t - t0) / d
    sh = int(18 * k)
    fr[:, :, 0] = np.roll(fr[:, :, 0], sh, 1)
    fr[:, :, 2] = np.roll(fr[:, :, 2], -sh, 1)
    rng = np.random.default_rng(int(t * 100))
    for _ in range(int(8 * k)):
        y = rng.integers(0, H - 20); h = rng.integers(4, 18)
        fr[y:y + h] = np.roll(fr[y:y + h], rng.integers(-60, 60), 1)



def poly_mask(isos, c, q=4):
    m = np.zeros((H // q, W // q), np.uint8)
    ps = scr_polys(isos, c)
    if ps:
        cv2.fillPoly(m, [np.round(p / q).astype(np.int32) for p in ps], 255, cv2.LINE_AA)
    return m.astype(np.float32) / 255


def draw_line_geo(fr, pts, c, col, w):
    q = np.array([scr(lo, la, c) for lo, la in pts], np.int32)
    cv2.polylines(fr, [q], False, col, w, cv2.LINE_AA)


def path_pt(pts, u):
    pts = np.asarray(pts, float)
    seg = np.hypot(*(pts[1:] - pts[:-1]).T); L = seg.sum(); d = min(max(u, 0), 1) * L
    for i, s in enumerate(seg):
        if d <= s or i == len(seg) - 1:
            return pts[i] + (pts[i + 1] - pts[i]) * min(d / max(s, 1e-9), 1)
        d -= s


# ------------------------------------------------------------------ frame
def render(t):
    sc = next((s for s in SCENES if s['t0'] <= t < s['t1']), SCENES[-1])
    if sc.get('card'):
        return render_card(t, sc)
    sid = sc['id']
    c = shot_cam(sc, t)
    for tb, amp, dur in [(T_BURN, 6, 0.6), (T_SHED, 10, 1.0), (T_FIRE, 8, 0.7)]:
        if tb <= t < tb + dur:
            k = (1 - (t - tb) / dur) * amp
            c = c + np.array([math.sin(t * 91) * k / c[2], math.cos(t * 77) * k / c[2], 0])
    base, lights = scene_map(sc).render(c)
    fr = base.copy()
    draw_rivers(fr, c)
    fills = []
    if sid == 'offer':
        fills += [({'POL', 'LTU', 'ROU'}, ORANGE, 0.30 * fade_in(t, S('n3'), 0.8)), ({'FRA'}, (120, 130, 150), 0.30 * fade_in(t, S('n2b'), 0.8)),
                  (RED, REDC, 0.18)]
    if sid == 'grid':
        fills += [(SYNC, CYAN, 0.10 * fade_in(t, W_('n7', 'grid', 0.2), 1.0))]
    if sid in ('firstnight', 'rails', 'shield'):
        fills += [(RED, REDC, 0.18)]
    if sid == 'south':
        fills += [(RED, REDC, 0.18), ({'MDA'}, ORANGE, 0.16), ({'ROU'}, BLUE, 0.12)]
    if sid == 'sixdays':
        fills += [(RED, REDC, 0.22)]
    for isos, col, a in fills:
        if a <= 0: continue
        ps = scr_polys(isos, c)
        if not ps: continue
        ov = fr.copy(); cv2.fillPoly(ov, ps, col, cv2.LINE_AA)
        cv2.addWeighted(ov, a, fr, 1 - a, 0, fr)
    L = lights.astype(np.float32) * (1 / 120.0) * blackout(c, t, sid)[..., None]
    f = fr.astype(np.float32) / 255 + L
    fr = (np.clip(f, 0, 1) * 255).astype(np.uint8)
    cv2.polylines(fr, scr_polys(ALL, c), True, BORDER, 1, cv2.LINE_AA)
    glow = np.zeros_like(fr)
    scene_fx(fr, glow, sid, t, c)
    fr = cv2.add(fr, cv2.GaussianBlur(glow, (0, 0), 9 if V else 8))
    fr = rotate(fr, scene_angle(sc, t))
    if sid == 'wall':
        fr = (fr.astype(np.float32) * (1 - 0.5 * fade_in(t, S('n22') - 0.3, 0.8))).astype(np.uint8)
    if sid == 'sixdays':
        fr = (fr.astype(np.float32) * (1 - 0.5 * fade_in(t, S('n46') - 0.4, 0.8))).astype(np.uint8)
    fr = (fr.astype(np.float32) * VIG).astype(np.uint8)
    overlays(fr, t, sid, c)
    return fr


def fire(fr, glow, x, y, t, size):
    fl = 0.75 + 0.25 * math.sin(t * 23) * math.sin(t * 7.3)
    cv2.circle(glow, (int(x), int(y)), int(size * 2.4 * fl), (255, 120, 30), -1, cv2.LINE_AA)
    cv2.circle(fr, (int(x), int(y)), int(size * 0.5), (255, 200, 120), -1, cv2.LINE_AA)


def on_screen(x, y, m=0):
    return -m <= x < W + m and -m <= y < H + m


def x_mark(fr, x, y, r, col=(235, 64, 52), w=4):
    cv2.line(fr, (int(x - r), int(y - r)), (int(x + r), int(y + r)), col, w, cv2.LINE_AA)
    cv2.line(fr, (int(x - r), int(y + r)), (int(x + r), int(y - r)), col, w, cv2.LINE_AA)


# drones from trucks on motorways to grid substations (Germany, Poland, Czechia)
TRUCKS = [(9.9, 51.6), (11.0, 50.3), (12.6, 51.3), (13.9, 51.0), (8.7, 49.6), (16.9, 51.1), (19.2, 52.0), (14.6, 50.0), (10.2, 52.8)]
SUBST = [(10.1, 51.75), (11.25, 50.45), (12.4, 51.45), (14.1, 51.2), (8.95, 49.75), (17.1, 51.25), (19.0, 52.2), (14.4, 50.15), (10.4, 52.95)]
# railways (approximate) and the forty attacks of the morning
RAILS = [[(21.01, 52.23), (21.55, 51.95), (22.57, 51.25)], [(21.01, 52.23), (22.10, 52.60), (23.16, 53.13)],
         [(23.16, 53.13), (22.36, 53.83), (22.93, 54.10)], [(13.40, 52.52), (17.03, 51.11), (19.94, 50.06)],
         [(13.40, 52.52), (16.93, 52.41), (21.01, 52.23)], [(19.94, 50.06), (21.01, 52.23)]]
_rr = np.random.default_rng(21)
RAIL_HITS = [(float(4 + 20 * _rr.random()), float(47 + 7 * _rr.random())) for _ in range(40)]
TRAIN = (22.85, 52.95)
# refugee roads
FLOWS = [[(30.73, 46.48), (30.0, 46.6), (29.2, 46.85), (28.86, 47.01), (27.60, 47.16)],
         [(30.73, 46.48), (29.9, 46.0), (28.85, 45.35), (28.46, 45.27), (28.3, 44.9), (28.65, 44.17)],
         [(30.73, 46.48), (29.6, 46.3), (28.2, 46.4), (27.3, 46.6)]]
TARGETS = [BELCHATOW, JANSCH, ROVINARI, (21.0, 52.1), (16.9, 51.2), (19.9, 50.1), (23.6, 51.1), (26.1, 44.5)]
LAUNCH = [(31.5, 54.2), (30.5, 52.0), (32.0, 50.0), (33.0, 45.0), (29.0, 55.5)]
SAMS = [(21.0, 52.25), (22.0, 50.05), (13.4, 52.5), (19.4, 51.0), (26.1, 44.45), (16.9, 51.1)]


def flow(fr, glow, path, t, t0, c, n=36, col=(240, 170, 70)):
    if t < t0: return
    k = fade_in(t, t0, 0.8)
    for i in range(n):
        u = ((t - t0) * 0.045 + i / n) % 1.0
        if u > (t - t0) * 0.08 + 0.05: continue
        lo, la = path_pt(path, u)
        x, y = scr(lo, la, c)
        if on_screen(x, y):
            cv2.circle(fr, (int(x), int(y)), 3 if not V else 4, col, -1, cv2.LINE_AA)
            cv2.circle(glow, (int(x), int(y)), 5, col, -1, cv2.LINE_AA)


def scene_fx(fr, glow, sid, t, c):
    if sid == 'open':
        for nm, p in (('PARIS', PARIS), ('BERLIN', BERLIN), ('WARSAW', WARSAW), ('MADRID', MADRID)):
            x, y = scr(*p, c)
            if on_screen(x, y): pin(fr, x, y, nm, P - 4, 'r', color=(60, 130, 245))
        if t >= T_OFF0 + 4.8:
            x, y = scr(12.0, 45.0, c)
            pill(fr, '11 COUNTRIES · 90 SECONDS', x, y, P, (255, 255, 255), (150, 20, 20), fade_in(t, T_OFF0 + 4.8, 0.4), 'cm')
    if sid == 'offer':
        x, y = scr(*BXL, c); pin(fr, x, y, 'BRUSSELS · EUROPEAN COUNCIL', P, 'r', color=(60, 130, 245))
        if t >= S('n2b'):
            x, y = scr(*PARIS, c)
            if on_screen(x, y): pill(fr, '"PAIX"', x, y + P * 1.8, P, (20, 10, 0), (230, 232, 236), fade_in(t, S('n2b') + 0.3, 0.4), 'cm')
        if t >= S('n3'):
            for nm, p in (('WARSAW · NO', WARSAW), ('VILNIUS · NO', VILNIUS), ('BUCHAREST · NO', (26.10, 44.43))):
                x, y = scr(*p, c)
                if on_screen(x, y): pill(fr, nm, x, y, P - 4, (20, 10, 0), (240, 150, 60), fade_in(t, S('n3') + 0.5, 0.4), 'cm')
        if t >= S('n3b') - 0.2:
            x, y = scr(*CORRIDOR, c)
            if on_screen(x, y, 50): pin(fr, x, y, 'CORRIDOR · LENA', P - 4, 'r', color=(240, 170, 70), alpha=fade_in(t, S('n3b'), 0.4))
    if sid == 'grid':
        for nm, p in (('LISBON', LISBON), ('VILNIUS', VILNIUS), ('PARIS', PARIS), ('WARSAW', WARSAW)):
            x, y = scr(*p, c)
            if on_screen(x, y): pin(fr, x, y, nm, P - 6, 'r', color=(80, 220, 230))
        if S('n7b') <= t < S('n8'):
            a, b = scr(*LISBON, c), scr(*WARSAW, c)
            u = ((t - S('n7b')) * 0.6) % 1
            pts = bez(a, b, 0.12)
            draw_arrow(fr, glow, pts, min(1, (t - S('n7b')) / 1.4), (80, 220, 230), 6)
        if T_IBERIA <= t < S('n10') + 0.3:
            x, y = scr(-4.0, 40.0, c)
            pill(fr, '28 APR 2025 · IBERIAN BLACKOUT · REAL', x, y, P - 2, (255, 255, 255), (30, 110, 60), fade_in(t, T_IBERIA, 0.4), 'cm')
    if sid == 'firstnight':
        for i, (tr, ss) in enumerate(zip(TRUCKS, SUBST)):
            ta = T_DRONE + 0.25 * i
            th = T_HIT + 0.3 * i
            if t < ta: continue
            p0, p1 = scr(*tr, c), scr(*ss, c)
            if t < th:
                u = ease((t - ta) / max(th - ta, 0.4))
                x, y = p0[0] + (p1[0] - p0[0]) * u, p0[1] + (p1[1] - p0[1]) * u - 30 * math.sin(math.pi * u)
                cv2.circle(fr, (int(x), int(y)), 4, (255, 110, 90), -1, cv2.LINE_AA)
                cv2.circle(glow, (int(x), int(y)), 7, (255, 110, 90), -1, cv2.LINE_AA)
                cv2.rectangle(fr, (int(p0[0] - 6), int(p0[1] - 3)), (int(p0[0] + 6), int(p0[1] + 3)), (200, 200, 210), -1)
            else:
                draw_blast(fr, glow, p1[0], p1[1], t - th, 10)
                if t - th > 0.6 and (i < 9):
                    fire(fr, glow, p1[0], p1[1], t + i, 6 if t >= T_BURN else 4)
        if T_ORDERS <= t < S('n14'):
            x, y = scr(8.68, 50.6, c)
            pill(fr, 'BREAKER OPEN · NO OPERATOR', x, y, P - 4, (255, 255, 255), (150, 20, 20), fade_in(t, T_ORDERS, 0.3) * (0.7 + 0.3 * (int(t * 4) % 2)), 'cm')
        if t >= T_BURN:
            x, y = scr(12.0, 49.3, c)
            pill(fr, '9 SUBSTATIONS ON FIRE', x, y, P, (255, 255, 255), (150, 20, 20), fade_in(t, T_BURN, 0.4), 'cm')
        if t >= S('n15b') - 0.2:
            x, y = scr(*FRANKFURT, c)
            if on_screen(x, y): pin(fr, x, y, 'FRANKFURT · JONAS', P - 4, 'l', color=(240, 170, 70), alpha=fade_in(t, S('n15b'), 0.4))
    if sid == 'rails':
        for k, pts in enumerate(RAILS):
            col = (150, 160, 180)
            draw_line_geo(fr, pts, c, col, 3)
        for nm, p in (('WARSAW', WARSAW), ('LUBLIN', LUBLIN), ('BIAŁYSTOK', BIALYSTOK)):
            x, y = scr(*p, c)
            if on_screen(x, y): pin(fr, x, y, nm, P - 4, 'r', color=(60, 130, 245))
        if T_2025 <= t < S('n18'):
            x, y = scr(*MIKA, c)
            if on_screen(x, y):
                x_mark(fr, x, y, 14, (240, 170, 70), 5)
                pill(fr, 'NOV 2025 · MIKA · REAL', x + 20, y + 30, P - 4, (255, 255, 255), (30, 110, 60), fade_in(t, T_2025, 0.4), 'lm')
        for k, p in enumerate(RAIL_HITS):
            tk = T_FORTY + 0.08 * k
            if t >= tk:
                x, y = scr(*p, c)
                if on_screen(x, y):
                    x_mark(fr, x, y, 9, (235, 64, 52), 3)
                    if t - tk < 1.0: cv2.circle(glow, (int(x), int(y)), 12, (255, 110, 60), -1, cv2.LINE_AA)
        if t >= T_FORTY + 1.0:
            x, y = scr(19.5, 53.4, c)
            if on_screen(x, y, 200):
                pill(fr, f'{min(40, int((t - T_FORTY) / 0.08))} ATTACKS · ONE MORNING', x, y, P, (255, 255, 255), (150, 20, 20), fade_in(t, T_FORTY + 1.0, 0.3), 'cm')
        if t >= S('n19') - 0.3:
            u = min(1, max(0, (t - S('n19') + 0.3) / max(T_TRAIN - S('n19') + 0.3, 0.5)))
            lo, la = path_pt([(22.10, 52.60), TRAIN], u)
            x, y = scr(lo, la, c)
            cv2.rectangle(fr, (int(x - 26), int(y - 7)), (int(x + 26), int(y + 7)), (240, 170, 70), -1)
            cv2.rectangle(glow, (int(x - 26), int(y - 7)), (int(x + 26), int(y + 7)), (240, 150, 50), -1)
            if t >= T_TRAIN:
                pill(fr, 'AMMUNITION TRAIN · STOPPED', x, y - 40, P - 4, (20, 10, 0), (240, 170, 70), fade_in(t, T_TRAIN, 0.3), 'cm')
                lo2, la2 = 23.0, 53.05
                x2, y2 = scr(lo2, la2, c)
                x_mark(fr, x2, y2, 12, (235, 64, 52), 4)
    if sid == 'wall':
        x, y = scr(*BERLIN, c)
        if on_screen(x, y): pin(fr, x, y, 'BERLIN', P - 4, 'r', color=(60, 130, 245))
    if sid == 'south':
        x, y = scr(*ODESA, c); pin(fr, x, y, 'ODESA', P, 'r', color=(240, 170, 70))
        for nm, p, side in (('CHIȘINĂU', CHISINAU, 'r'), ('ISACCEA FERRY', ISACCEA, 'l'), ('CONSTANȚA · DARK', CONST, 'r'), ('IAȘI', IASI, 'l')):
            x, y = scr(*p, c)
            if on_screen(x, y): pin(fr, x, y, nm, P - 4, side, color=(60, 130, 245))
        if t >= T_SHELL:
            rng = np.random.default_rng(int(t * 3))
            for k in range(3):
                ph = (t * 0.9 + k / 3) % 1
                lo, la = 31.0 + 0.25 * math.sin(k * 2.1 + int(t * 0.9)), 46.55 + 0.12 * math.cos(k * 1.7 + int(t * 0.9))
                x, y = scr(lo, la, c)
                draw_blast(fr, glow, x, y, ph * 1.6, 10)
        for k, pth in enumerate(FLOWS):
            flow(fr, glow, pth, t, T_FLOW + 0.4 * k, c)
        if t >= S('n29'):
            x, y = scr(*ISACCEA, c)
            pill(fr, 'QUEUE · 11 KM', x - 30, y + P * 2, P - 2, (20, 10, 0), (240, 170, 70), fade_in(t, S('n29') + 0.5, 0.4), 'cm')
    if sid == 'blackout':
        for nm, p in (('PARIS', PARIS), ('BERLIN', BERLIN), ('WARSAW', WARSAW), ('VIENNA', (16.37, 48.21))):
            x, y = scr(*p, c)
            if on_screen(x, y): pin(fr, x, y, nm, P - 4, 'r', color=(60, 130, 245))
        for k, (nm, pts) in enumerate(LINKS):
            tk = T_TRIP + 0.35 * k
            dead = t >= tk
            col = (235, 64, 52) if dead else (80, 220, 230)
            q = [scr(*p, c) for p in pts]
            cv2.line(fr, tuple(map(int, q[0])), tuple(map(int, q[1])), col, 6, cv2.LINE_AA)
            cv2.line(glow, tuple(map(int, q[0])), tuple(map(int, q[1])), col, 14, cv2.LINE_AA)
            mx, my = (q[0][0] + q[1][0]) / 2, (q[0][1] + q[1][1]) / 2
            if dead:
                x_mark(fr, mx, my, 12)
                pill(fr, nm + ' · TRIPPED', mx + 18, my - 22, P - 6, (255, 255, 255), (150, 20, 20), fade_in(t, tk, 0.3), 'lm')
        if T_HACK <= t < T_SHED:
            for k, p in enumerate([(9.0, 51.5), (16.5, 48.0), (19.0, 52.5), (11.0, 46.5)]):
                x, y = scr(*p, c)
                if int(t * 4 + k) % 2 == 0:
                    pill(fr, 'BREAKERS OPEN', x, y, P - 6, (255, 255, 255), (150, 20, 20), fade_in(t, T_HACK + 0.2 * k, 0.2), 'cm')
        if t >= T_SHED + 4.0:
            x, y = scr(11.0, 44.5, c)
            pill(fr, '11 COUNTRIES · 200 MILLION PEOPLE', x, y, P, (255, 255, 255), (150, 20, 20), fade_in(t, T_SHED + 4.0, 0.4), 'cm')
    if sid == 'dark':
        for nm, p in (('PARIS', PARIS), ('MADRID', MADRID), ('BERLIN', BERLIN), ('WARSAW', WARSAW)):
            x, y = scr(*p, c)
            if on_screen(x, y):
                lit = {'PARIS': 1, 'MADRID': 1, 'BERLIN': 0.5, 'WARSAW': 0.1}[nm] if t >= T_REST else 0
                pin(fr, x, y, nm + (' · LIGHT' if lit == 1 else ' · HALF' if lit == 0.5 else ' · DARK'), P - 4, 'r',
                    color=(110, 220, 140) if lit == 1 else (240, 170, 70) if lit == 0.5 else (235, 64, 52))
        if t >= S('n36b') - 0.2:
            x, y = scr(21.04, 52.24, c)
            if on_screen(x, y, 40):
                pill(fr, 'METRO · STOPPED UNDER THE VISTULA', x, y + P * 2, P - 4, (255, 255, 255), (20, 24, 34),
                     fade_in(t, S('n36b'), 0.4), 'cm', bar=(235, 64, 52))
    if sid == 'shield':
        for nm, p in (('BEŁCHATÓW', BELCHATOW), ('WARSAW', WARSAW), ('RZESZÓW', (22.0, 50.04))):
            x, y = scr(*p, c)
            if on_screen(x, y): pin(fr, x, y, nm, P - 4, 'r', color=(60, 130, 245))
        if t >= T_MISS:
            for k in range(26):
                src = LAUNCH[k % len(LAUNCH)]; dst = TARGETS[k % len(TARGETS)]
                ta = T_MISS + 0.22 * k
                if t < ta: continue
                dur = 3.2 + (k % 4) * 0.4
                p = (t - ta) / dur
                pts = bez(scr(*src, c), scr(*dst, c), 0.15 if k % 2 else -0.15)
                killed = k % 7 != 3
                pk = 0.55 + 0.3 * ((k * 37) % 10) / 10
                if killed and p >= pk:
                    i = int(pk * (len(pts) - 1)); x, y = pts[i]
                    if p < pk + 0.4: draw_blast(fr, glow, x, y, (p - pk) * dur, 8)
                    sam = scr(*SAMS[k % len(SAMS)], c)
                    if p < pk + 0.1:
                        cv2.line(fr, tuple(map(int, sam)), (int(x), int(y)), (120, 180, 255), 2, cv2.LINE_AA)
                    continue
                draw_missile(fr, glow, pts, min(p, 1), (255, 110, 90))
                if p >= 1:
                    x, y = scr(*dst, c)
                    if (t - ta - dur) < 1.5: draw_blast(fr, glow, x, y, t - ta - dur, 14)
                    fire(fr, glow, x, y, t + k, 7)
    if sid == 'sixdays':
        x, y = scr(*BXL, c); pin(fr, x, y, 'NATO HQ · BRUSSELS', P, 'r', color=(60, 130, 245))


NOTE_2015 = [(T_2015, 'NEWS ALERT · REAL', '23 DEC 2015', 'Hackers cut power in western Ukraine',
              'About 230,000 people lose power for up to six hours. Blamed on Sandworm.', (110, 220, 140))]
NOTE_2025 = [(T_2025, 'NEWS ALERT · REAL', 'NOV 2025', 'Poland: rail line blown up near Mika',
              'Warsaw–Lublin line. Poland blames two men working for Russia\'s FSB.', (110, 220, 140))]
NOTE_2022 = [(T_2022, 'NEWS ALERT · REAL', 'MAR 2022', 'Deepfake of Ukraine\'s president removed',
              'A fake video asking soldiers to surrender spread online, then was taken down.', (110, 220, 140))]
NOTE_ESSI = [(W_('n42', 'Sky', 0.3), 'FACT · REAL', 'OCT 2022 →', 'European Sky Shield Initiative',
              '24 European states by 2025: buying and running air defence together.', (110, 220, 140))]
NOTE_DARK = [(S('n36') + 0.4, 'EMERGENCY ALERT · SIMULATION', '17 MAR 2031 · 22:00', 'Power cut in your area',
              'Do not use lifts. Keep phones for emergencies. Shelters open at schools.', (235, 64, 52))]

POSTS = [('@truth_eu_now', 'BREAKING: Berlin accepts Moscow\'s offer. The war is over for Germany.', 40e6, 'n22', 'fake'),
         ('@ro_patriot_24', 'VIDEO: President orders all troops to go home.', 12e6, 'n23', 'fake'),
         ('@mama.ilinca', 'is this true?? are the schools closed tomorrow??', 2300, 'n24b', None),
         ('FACT CHECK · EBU', 'Manipulated video. Berlin has signed nothing.', 4100, 'n24b', 'label')]


def social_wall(fr, t):
    t0, t1 = S('n22') - 0.2, S('de1') + 0.2
    if not (t0 <= t <= t1 + 0.4): return
    a_all = 1 - fade_in(t, t1, 0.4)
    w = 900 if V else 760
    x = (W - w) // 2 if V else (W - w - 60 if os.environ.get('NOHUD') else 60)   # thumbnails: wall on the right
    y = 520 if V else 150
    for i, (who, txt, views, lid, mark) in enumerate(POSTS):
        ta = S(lid) + (0.3 if i != 3 else 2.4)
        if t < ta: continue
        a = fade_in(t, ta, 0.35) * a_all
        lines = wrap(txt, 'mont', 26, w - 60)[:2]
        h = 92 + 34 * len(lines)
        fact = who.startswith('FACT')
        rect(fr, x, y, x + w, y + h, (24, 28, 38) if not fact else (16, 46, 30), 0.94 * a)
        cv2.circle(fr, (x + 34, y + 34), 18, (90, 100, 120) if not fact else (110, 220, 140), -1, cv2.LINE_AA)
        blit(fr, text_spr(who, 'mont', 22, (235, 238, 242), 800), x + 62, y + 20, a)
        for j, ln in enumerate(lines):
            blit(fr, text_spr(ln, 'mont', 26, (220, 224, 230), 600), x + 24, y + 62 + 34 * j, a)
        v = views * ease((t - ta) / 6.0) if views > 1e5 else views
        vt = f'{v / 1e6:.1f}M VIEWS' if views > 1e5 else f'{int(v):,} VIEWS'
        blit(fr, text_spr(vt, 'mono', 20, (240, 170, 70) if views > 1e5 else (150, 158, 172), 500), x + w - 20, y + 22, a, 'rt')
        if mark == 'fake':
            tf = W_(lid, 'fake', 0.2)
            if t >= tf:
                k = fade_in(t, tf, 0.25)
                sx, sy = x + w - 240, y + h - 64
                cv2.rectangle(fr, (sx, sy), (sx + 200, sy + 54), (215, 38, 32), 5, cv2.LINE_AA)
                blit(fr, text_spr('FAKE', 'osw', 44, (215, 38, 32), 700), sx + 100, sy + 27, k * a_all, 'cm')
        y += h + 16


def slide(fr, t):
    t0 = S('n46') - 0.3
    if t < t0 or t > S('n48') + 0.2: return
    a = fade_in(t, t0, 0.5) * (1 - fade_in(t, S('n48'), 0.4))
    w, h = (940, 760) if V else (1000, 600)
    x, y = (W - w) // 2, (530 if V else 190)
    rect(fr, x + 14, y + 14, x + w + 14, y + h + 14, (0, 0, 0), 0.5 * a)
    rect(fr, x, y, x + w, y + h, (14, 18, 28), 0.97 * a)
    rect(fr, x, y, x + w, y + 8, (215, 38, 32), a)
    blit(fr, text_spr('AIR DEFENCE · INTERCEPTOR STOCK · EUROPE', 'mono', 24, (190, 196, 206), 500), x + 40, y + 34, a)
    blit(fr, text_spr('RESTRICTED · SIMULATION', 'mono', 18, (240, 170, 70), 500), x + w - 40, y + 38, a, 'rt')
    k = fade_in(t, T_SIX - 0.2, 0.4)
    blit(fr, text_spr('6 DAYS', 'osw', 200 if V else 190, (235, 64, 52), 700), x + w // 2, y + 90, a * k, 'ct')
    blit(fr, text_spr('OF INTERCEPTORS LEFT AT THIS RATE', 'osw', 38, (255, 255, 255), 600), x + w // 2, y + (330 if V else 310), a * k, 'ct')
    rows = [('LEFT IN STOCK', '~700'), ('FIRED PER NIGHT', '~120'), ('NEW PER WEEK', 'A HANDFUL')]
    for i, (l_, v_) in enumerate(rows):
        tk = W_('n46b', ['left', 'night', 'handful'][i], 0.2) if t >= S('n46b') else 1e9
        yy = y + (430 if V else 400) + i * (90 if V else 62)
        a2 = a * fade_in(t, tk, 0.3)
        blit(fr, text_spr(l_, 'mono', 26, (190, 196, 206), 500), x + 60, yy, a2)
        blit(fr, text_spr(v_, 'osw', 40, (240, 170, 70), 700), x + w - 60, yy - 6, a2, 'rt')


POLL = [('1', 'TAKE THE OFFER', 'Stop the war without America', (240, 170, 70)),
        ('2', 'ASK WASHINGTON', 'For every missile it has', (90, 160, 255)),
        ('3', 'HIT THE LAUNCHERS', 'Strike inside Russia', (235, 64, 52))]


def overlays(fr, t, sid, c):
    wall = any(S(ids[0]) - 0.35 <= t <= E(ids[-1]) + 0.35 for ids in GRIDS.values())
    if sid == 'open':
        big_title(fr, 'BLACKOUT', 'THE WAR COMES HOME', fade_in(t, S('c0b'), 0.5) * (1 - fade_in(t, S('c0c') + 0.8, 0.4)))
    if sid == 'offer':
        if t >= S('n4') and t < S('n5'):
            pass
    if sid == 'firstnight':
        notif_stack(fr, t, NOTE_2015, S('n15') - 0.2)
    if sid == 'rails':
        notif_stack(fr, t, NOTE_2025, S('n18') - 0.2)
    if sid == 'wall':
        social_wall(fr, t)
        notif_stack(fr, t, NOTE_2022, S('n25') - 0.2) if not V or t < S('n22') else None
    if sid == 'south':
        army_panel(fr, t, 'THE ROADS WEST', [('ua', 'LEAVING ODESA REGION', 0, 500000, T_FLOW, T_FLOW + 3, (240, 170, 70), ''),
                                             ('md', 'MOLDOVA · POPULATION', 0, 2.5e6, S('n28b'), S('n28b') + 1.5, (150, 158, 172), '')],
                   T_FLOW - 0.2, S('n29') - 0.2, note='ESTIMATES · SIMULATED')
    if sid == 'blackout':
        if S('n33') <= t < S('n35') + 1.0:
            f = freq_at(t, sid)
            x, y = (W // 2, 1180) if V else (W // 2, 250)
            col = (110, 220, 140) if f >= 49.8 else (240, 170, 70) if f >= 49.2 else (235, 64, 52)
            rect(fr, x - 260, y - 20, x + 260, y + 150, (6, 9, 15), 0.85)
            blit(fr, text_spr(f'{f:05.2f} HZ', 'osw', 120, col, 700), x, y, 1, 'ct')
            if f < 49.2 and int(t * 3) % 2 == 0:
                rect(fr, x - 260, y - 20, x + 260, y - 12, (215, 38, 32), 1)
        if S('n35') <= t:
            big_title(fr, 'EUROPE', 'IN THE DARK', fade_in(t, S('n35') + 0.2, 0.4) * (1 - fade_in(t, S('ch8') - 0.4, 0.3)), 1100 if V else 640)
    if sid == 'dark':
        notif_stack(fr, t, NOTE_DARK, S('n37') - 0.2)
    if sid == 'shield':
        notif_stack(fr, t, NOTE_ESSI, S('n43') - 0.2)
        army_panel(fr, t, 'PATRIOT PAC-3 MSE', [('us', 'DELIVERED IN 2025', 0, 620, S('n43') + 0.4, S('n43') + 2.2, (90, 160, 255), ''),
                                                ('us', 'TARGET · DEAL OF JAN 2026', 0, 2000, S('n43') + 0.8, S('n43') + 2.6, (90, 160, 255), '/YR')],
                   S('n43') + 0.2, S('n44') - 0.2, note='REAL · LOCKHEED MARTIN')
        army_panel(fr, t, 'TONIGHT · 4 HOURS', [(None, 'INTERCEPTORS FIRED', 0, 110, T_FIRE, T_FIRE + 1.6, (90, 160, 255), ''),
                                                (None, 'DRONES DOWN', 0, 186, T_FIRE + 0.3, T_FIRE + 1.9, (110, 220, 140), ''),
                                                (None, 'POWER PLANTS HIT', 0, 3, W_('n44', 'Three', 0.2), W_('n44', 'Three', 0.2) + 0.8, (235, 64, 52), '')],
                   T_FIRE - 0.2, S('ch10') - 0.3, note='SIMULATED')
    if sid == 'sixdays':
        slide(fr, t)
        board(fr, t, 'WHAT SHOULD EUROPE DO? COMMENT 1, 2 OR 3', POLL, S('n48') + 0.2, S('end') + 1.4,
              act=max([i for i, (w, nth) in enumerate([('One', 1), ('Two', 1), ('Three', 1)]) if t >= W_('n48', w, 0.1, nth)], default=-1),
              accent=(240, 170, 70))
    lower_third(fr, t, 'open', 'GRID CONTROL · CONTINENTAL EUROPE', 'EN')
    lower_third(fr, t, 'radio1', 'RAIL CONTROL · BIAŁYSTOK', 'EN')
    lower_third(fr, t, 'radio2', 'GRID CONTROL · CONTINENTAL EUROPE', 'EN')
    for lid in ('pl1', 'us1', 'de1', 'ro1'):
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
    if sid in ('open', 'blackout', 'dark'):
        items += [('LIGHTS ON', (255, 210, 140)), ('NO POWER', (60, 64, 72))]
    if sid == 'grid':
        items += [('ONE SYNCHRONOUS GRID', CYAN)]
    if sid == 'offer':
        items += [('SAY NO', ORANGE), ('PROTESTS', (120, 130, 150))]
    if sid == 'firstnight':
        items += [('DRONES', (255, 110, 90)), ('SUBSTATIONS HIT', (255, 140, 40))]
    if sid == 'rails':
        items += [('RAILWAYS', (150, 160, 180)), ('SABOTAGE', REDC)]
    if sid == 'south':
        items += [('REFUGEES', (240, 170, 70)), ('MOLDOVA', ORANGE)]
    if sid == 'shield':
        items += [('DRONES & MISSILES', (255, 110, 90)), ('INTERCEPTORS', (120, 180, 255))]
    if not items: return
    x, y = (44, 1300) if V else (30, 200)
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
    blit(fr, text_spr('NEXT · EPISODE 5', 'mono', 30, (240, 170, 70), 500), W // 2, y, a, 'ct')
    blit(fr, text_spr('ISTANBUL', 'osw', 140 if V else 130, (235, 64, 52), 700), W // 2, y + 50, a, 'ct')
    blit(fr, text_spr('THE ARMISTICE', 'osw', 54 if V else 50, (255, 255, 255), 600), W // 2, y + (250 if V else 220), a, 'ct')
    blit(fr, text_spr("SUBSCRIBE SO YOU DON'T MISS IT", 'mono', 30, (240, 170, 70), 500), W // 2, y + (350 if V else 310), a, 'ct')


def board(fr, t, title, opts, t0, t1, act=-1, struck=(), struck_t=1e9, accent=(235, 64, 52)):
    if t < t0 or t > t1 + 0.3: return
    a = fade_in(t, t0, 0.5) * (1 - fade_in(t, t1, 0.3))
    w = 1000 if V else 760
    x = 40 if V else W - w - 40
    y = 560 if V else 250
    rect(fr, x, y, x + w, y + 70 + len(opts) * 100, (6, 9, 15), 0.88 * a)
    rect(fr, x, y, x + w, y + 5, accent, a)
    blit(fr, text_spr(title, 'osw', 34, (255, 255, 255), 600, track=2), x + 24, y + 16, a)
    for i, (n, tt, sub, col) in enumerate(opts):
        yy = y + 76 + i * 100
        on = i == act
        dim = 1 if (on or act < 0) else 0.55
        if on: rect(fr, x + 10, yy - 6, x + w - 10, yy + 88, col, 0.18 * a)
        rect(fr, x + 24, yy, x + 84, yy + 60, col, a * dim)
        blit(fr, text_spr(n, 'osw', 40, (10, 10, 10), 700), x + 54, yy + 30, a, 'cm')
        blit(fr, text_spr(tt, 'osw', 32, (255, 255, 255), 600), x + 104, yy - 2, a * dim)
        blit(fr, text_spr(sub, 'mont', 22, (200, 205, 214), 600), x + 104, yy + 42, a * dim)
        if i in struck and t >= struck_t:
            k = ease((t - struck_t) / 0.5)
            cv2.line(fr, (x + 16, yy + 30), (int(x + 16 + (w - 32) * k), yy + 30), (235, 64, 52), 7, cv2.LINE_AA)



def render_card(t, sc):
    fr = np.zeros((H, W, 3), np.uint8)
    u = (t - sc['t0']) / (sc['t1'] - sc['t0'])
    a = min(1, u / 0.15, (1 - u) / 0.12 + 0.15)
    z = 1.0 + 0.06 * u                                      # cards breathe too: slow push
    if sc['id'] == 'title':
        blit(fr, text_spr('EPISODE 4', 'mono', 34, (240, 170, 70), 500, track=4), W // 2, H // 2 - 190, a, 'ct')
        blit(fr, text_spr('EUROPA 2031', 'osw', int((170 if V else 190) * z), (255, 255, 255), 700, track=6), W // 2, H // 2 - 130, a, 'ct')
        for i, ln in enumerate(wrap('BLACKOUT', 'osw', 64, W - 120)):
            blit(fr, text_spr(ln, 'osw', 64, (235, 64, 52), 600, track=4), W // 2, H // 2 + 110 + i * 74, a, 'ct')
        blit(fr, text_spr('A SIMULATION · NOT REAL EVENTS', 'mono', 22, (150, 158, 172), 500), W // 2, H // 2 + 280, a, 'ct')
    else:
        m = LN[sc['id']]['meta']
        blit(fr, text_spr(f"CHAPTER {m['num']}", 'mono', 30, (150, 158, 172), 500, track=4), W // 2, H // 2 - 130, a, 'ct')
        sz = int((110 if V else 130) * z)
        for i, ln in enumerate(wrap(m['title'], 'osw', sz, W - 100)[:2]):
            blit(fr, text_spr(ln, 'osw', sz, (255, 255, 255), 700, track=4), W // 2, H // 2 - 80 + i * (sz + 10), a, 'ct')
        blit(fr, text_spr(m['when'], 'mono', 30 if V else 34, (235, 64, 52), 500), W // 2, H // 2 + 110 + (60 if V and len(m['title']) > 12 else 0), a, 'ct')
        rect(fr, W // 2 - 60, H // 2 + 170, W // 2 + 60, H // 2 + 174, (235, 64, 52), a)
    glitch(fr, t, sc['t0'], 0.3)
    draw_hud(fr, t) if V else None
    return fr



# ------------------------------------------------------------------ TikTok parts (numbered 19–24)
PART_OFS = 18
PARTS = {
    1: (0.0, S('n4') - 0.3, '11 COUNTRIES JUST WENT DARK IN 90 SECONDS'),
    2: (S('n11') - 0.2, S('ch4') - 0.3, "DRONES JUST HIT EUROPE'S POWER GRID"),
    3: (S('n21') - 0.2, S('n27') - 0.3, 'A FAKE VIDEO JUST ENDED THE WAR. 40 MILLION VIEWS'),
    4: (S('n27') - 0.2, S('ch7') - 0.3, 'HALF A MILLION PEOPLE ARE FLEEING ODESA'),
    5: (S('n31') - 0.2, S('ch8') - 0.3, '50 HERTZ. 49.5. 49.2. THEN DARKNESS'),
    6: (S('n44') - 0.2, TOTAL, 'EUROPE CAN DEFEND ITS SKY FOR 6 MORE DAYS'),
}


def part_overlay(fr, t):
    if not PART: return
    t0, t1, hook = PARTS[PART]
    y = 64 if V else 140
    if V:
        pill(fr, f'EUROPA 2031 · PART {PART + PART_OFS}', W // 2, y, 30, (255, 255, 255), (150, 20, 20), 1, 'cm')
    if t < t0 + 2.4:
        a = 1 - fade_in(t, t0 + 1.9, 0.5)
        rect(fr, 0, int(H * 0.36), W, int(H * 0.36) + (330 if V else 250), (3, 5, 10), 0.72 * a)
        for i, ln in enumerate(wrap(hook, 'osw', 84 if V else 76, W - 120)[:3]):
            blit(fr, text_spr(ln, 'osw', 84 if V else 76, (255, 255, 255), 700, stroke=3), W // 2,
                 int(H * 0.36) + 30 + i * 98, a, 'ct')
    if PART < 6 and t > t1 - 2.4:
        a = fade_in(t, t1 - 2.4, 0.3)
        rect(fr, 0, int(H * 0.40), W, int(H * 0.40) + 260, (3, 5, 10), 0.82 * a)
        blit(fr, text_spr(f'PART {PART + PART_OFS + 1}', 'osw', 130, (235, 64, 52), 700), W // 2, int(H * 0.40) + 20, a, 'ct')
        blit(fr, text_spr('IS ON MY PROFILE', 'osw', 60, (255, 255, 255), 600), W // 2, int(H * 0.40) + 170, a, 'ct')


# ------------------------------------------------------------------ TikTok subtitles: 1–2 words, bold white, black outline
_draw_subs_base = draw_subs


def _pairs():
    out = []
    by = {}
    for w in WORDS:
        by.setdefault(w['line'], []).append(w)
    for lid, ws in by.items():
        i = 0
        while i < len(ws):
            n = 1 if (len(ws[i]['w']) > 8 or i + 1 >= len(ws) or ws[i]['w'][-1:] in '.,?:!') else 2
            grp = ws[i:i + n]
            e = ws[i + n]['s'] if i + n < len(ws) else grp[-1]['e'] + 0.15
            out.append((grp[0]['s'], e, ' '.join(g['w'] for g in grp).upper().strip(' ,')))
            i += n
    return sorted(out)


PAIRS = _pairs() if V else []


def draw_subs(fr, t):
    if os.environ.get('NOSUBS'):
        return
    if not V:
        return _draw_subs_base(fr, t)
    ln = next((x for x in LN_LIST if x['start'] - 0.05 <= t < x['start'] + x['dur'] + 0.1), None)
    if ln is not None and ln.get('orig'):
        return _draw_subs_base(fr, t)
    for a, b, txt in PAIRS:
        if a - 0.04 <= t < b:
            u = ease(min(1, (t - a + 0.04) / 0.08))
            s_ = text_spr(txt, 'mont', int(96 * (0.9 + 0.1 * u)), (255, 255, 255), 900, stroke=9)
            blit(fr, s_, W // 2, int(H * 0.705), 1.0, 'cm')
            return


# ------------------------------------------------------------------ main
def main():
    global T_FROM, T_TO
    if '--frame' in sys.argv:
        t = float(sys.argv[sys.argv.index('--frame') + 1])
        cv2.imwrite(OUT, cv2.cvtColor(render(t), cv2.COLOR_RGB2BGR)); return
    if SHEET:
        ts = [float(x) for x in sys.argv[sys.argv.index('--sheet') + 1].split(',')]
        ims = []
        for t in ts:
            im = cv2.resize(render(t), (W // 3, H // 3), interpolation=cv2.INTER_AREA)
            cv2.putText(im, f'{t:.1f}', (6, 22), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
            ims.append(im)
        cols = 6 if V else 3
        while len(ims) % cols: ims.append(np.zeros_like(ims[0]))
        sheet = np.concatenate([np.concatenate(ims[i:i + cols], 1) for i in range(0, len(ims), cols)], 0)
        cv2.imwrite(OUT, cv2.cvtColor(sheet, cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 85]); return
    if PART:
        T_FROM, T_TO = PARTS[PART][0], PARTS[PART][1]
        json.dump(dict(t0=T_FROM, t1=T_TO), open(os.path.join(HERE, f'part{PART}.json'), 'w'))
    t1 = T_TO if T_TO else TOTAL
    n = int((t1 - T_FROM) * FPS)
    import subprocess
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                          '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20',
                          '-pix_fmt', 'yuv420p', OUT], stdin=subprocess.PIPE)
    t0 = time.time()
    for i in range(n):
        p.stdin.write(render(T_FROM + i / FPS).tobytes())
        if i % 300 == 0:
            print(f'{i}/{n} {time.time() - t0:.0f}s', flush=True)
    p.stdin.close(); p.wait()
    print('done', round(time.time() - t0))


if __name__ == '__main__':
    main()

