
# ================================================================== EPISODE 2 · SIX HOURS
def fmt(n): return f"{int(round(n)):,}"

def W_(line, key, frac=0.5, nth=1):
    return word_at(line, key, frac, nth)


# key moments (word-synced)
T_NUKE = 0.45                                  # cold open: black, HUD clock, then the flash
T_SHIPS = W_('n2', 'gone', 0.25)
T_DARK = W_('n3', 'dark', 0.8)
T_TANKER = W_('n4', 'tanker', 0.6)
T_OPT1X = W_('n9', 'eleven', 0.6)
T_CALL = W_('n10', 'Ankara', 0.6)
T_CLOSE = W_('n19', 'close', 0.5)
T_2022 = W_('n21', 'February', 0.3)
T_LOCK = W_('n22', 'locked', 0.6)
T_CHOOSE = W_('n24', 'No', 0.7)
T_LAUNCH = W_('n27', 'missiles', 0.3)
T_HITS = [W_('n28', 'frigates', 0.6), W_('n28', 'submarines', 0.6), W_('n28', 'headquarters', 0.7)]
T_JETS = W_('n29', 'down', 0.5)
T_HOSP = W_('n30', 'hospital', 0.5)
T_UP = W_('n31', 'up', 0.5)
T_LEAK = W_('n34', 'leaks', 0.5)

ESC = {1: 'TENSION', 2: 'CRISIS', 3: 'REGIONAL WAR', 4: 'BLOC WAR', 5: 'NUCLEAR WAR'}
# (time, values, animate). clock = Bucharest time; dl = NATO deadline still running
EVENTS = [
    (0.0, dict(date='14 MAR 2031', day=9, clock='03:12', dead=6912, ref=640000, nuc=1, war=35, esc=5, dl=1), False),
    (T_SHIPS + 0.3, dict(dead=7312), True),
    (S('n5'), dict(clock='03:31'), False),
    (S('n6'), dict(clock='04:00'), False),
    (S('n10'), dict(clock='04:40'), False),
    (S('n11'), dict(clock='05:00', ref=700000), True),
    (S('n15'), dict(clock='05:30'), False),
    (S('n19'), dict(clock='06:00'), False),
    (S('n24'), dict(clock='07:00'), False),
    (S('n27'), dict(clock='08:00'), False),
    (T_HITS[0] + 0.3, dict(dead=8260), True),
    (T_HITS[2] + 0.3, dict(dead=9140, clock='09:30'), True),
    (T_JETS + 0.3, dict(dead=9142), True),
    (S('n31'), dict(clock='09:12', dl=0), False),
    (S('n34'), dict(clock='10:00', ref=760000), True),
]
DEADLINE_MIN = 9 * 60 + 12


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


def deadline_pill(fr, t, s):
    hh, mm = (int(x) for x in s['clock'].split(':'))
    if s.get('dl', 1):
        rem = max(0, DEADLINE_MIN - (hh * 60 + mm))
        txt, fg, bg = f'NATO DEADLINE 09:12 · {rem // 60}H {rem % 60:02d}M LEFT', (255, 255, 255), (150, 20, 20)
    else:
        txt, fg, bg = 'DEADLINE PASSED · NATO HAS ANSWERED', (10, 20, 10), (110, 220, 140)
    if int(t * 2) % 2 == 0 and s.get('dl', 1) and rem < 60:
        bg = (215, 38, 32)
    x, y = (W // 2, 455) if V else (W - 30, 150)
    pill(fr, txt, x, y, 26 if V else 22, fg, bg, 1, 'cm' if V else 'rm')


def draw_hud(fr, t):
    s = hud_state(t)
    blink = (s['esc'] >= 4) and int(t * 2) % 2 == 0
    spr = hud_sprite(s['date'], s['day'], s.get('clock', ''), int(s['dead']), int(s['ref']), int(round(s['nuc'])),
                     int(round(s['war'])), s['esc'], blink)
    if V:
        blit(fr, spr, 40, 150)
    else:
        blit(fr, spr, 0, 0)
        blit(fr, text_spr('SIMULATION · NOT REAL', 'mono', 18, (240, 170, 70), 500), W - 30, 112, 1, 'rt')
    deadline_pill(fr, t, s)


# ------------------------------------------------------------------ places
CONST = (28.65, 44.17); BUC = (26.10, 44.43); MK = (28.49, 44.36); TASK = (31.35, 43.45)
SEVAST = (33.52, 44.60); NOVO = (37.77, 44.72); BOSPH = (29.05, 41.20); DARD = (26.40, 40.20)
ISTANBUL = (28.98, 41.01); ANKARA = (32.85, 39.93); BXL = (4.35, 50.85); LONDON = (-0.13, 51.51)
PARIS = (2.35, 48.86); WASH = (-77.04, 38.90); MOSCOW = (37.62, 55.75); AEGEAN = (25.3, 38.7)
TANKER = (28.70, 44.145); HOSP = (28.625, 44.185); FAKEFLEET = (32.4, 44.0)
HAWKS = {'POL', 'LTU', 'LVA', 'EST', 'ROU', 'FIN'}
DOVES = {'DEU', 'ITA', 'ESP', 'HUN', 'SVK', 'BEL', 'PRT'}
ALL = list(COUNTRIES.keys())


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


SCENES = [
    dict(id='open', t0=0.0, t1=S('title'), a=cam(28.72, 44.16, kmv(130, 150)), b=cam(30.1, 43.85, kmv(640, 760)),
         poi=(28.70, 44.15, 70)),
    dict(id='title', t0=S('title'), t1=S('ch1'), card=True),
]
# (chapter card, first line, scene id, camera from, camera to, close-up for a TikTok part opening)
_CH = [('ch1', 'n1', 'dark', cam(30.9, 43.7, kmv(560, 640)), cam(28.68, 44.16, kmv(120, 140)), (28.69, 44.155, 60)),
       ('ch2', 'n6', 'dc', cam(-68.0, 40.5, kmv(2300, 2500)), cam(-77.03, 38.90, kmv(600, 700)), (-77.04, 38.90, 120)),
       ('ch3', 'n11', 'bxl', cam(4.40, 50.85, kmv(520, 600)), cam(14.0, 51.5, kmv(2500, 2900)), (4.40, 50.88, 110)),
       ('ch4', 'n15', 'nukes', cam(-3.5, 50.6, kmv(1800, 2000)), cam(-0.8, 49.6, kmv(1250, 1450)), (-0.13, 51.5, 160)),
       ('ch5', 'n19', 'straits', cam(27.4, 40.3, kmv(560, 640)), cam(28.95, 41.12, kmv(240, 280)), (29.05, 41.15, 70)),
       ('ch6', 'n24', 'choice', cam(12.0, 47.0, kmv(3600, 3900)), cam(27.5, 45.0, kmv(1900, 2300)), (26.10, 44.43, 160)),
       ('ch7', 'n27', 'strike', cam(30.6, 43.2, kmv(1150, 1300)), cam(33.0, 44.4, kmv(620, 720)), (33.52, 44.60, 90)),
       ('ch8', 'n31', 'silence', cam(33.0, 50.0, kmv(2500, 2800)), cam(37.6, 55.6, kmv(900, 1000)), (37.62, 55.75, 140)),
       ('ch9', 'n34', 'memo', cam(9.0, 47.5, kmv(3600, 3900)), cam(12.0, 47.0, kmv(3200, 3500)), (28.65, 44.17, 200))]
for k, (ch, first, sid, a, b, poi) in enumerate(_CH):
    nxt = _CH[k + 1][0] if k + 1 < len(_CH) else None
    SCENES.append(dict(id=ch, t0=S(ch), t1=S(first), card=True))
    SCENES.append(dict(id=sid, t0=S(first), t1=S(nxt) if nxt else TOTAL + 1, a=a, b=b, poi=poi))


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


def blackout(c, t, sid):
    m = np.ones((H, W), np.float32)
    regs = [(TASK, 90, 1.0)]
    if sid in ('open', 'dark'):
        regs.append((CONST, 30, 1.0))                                   # port + centre already out
        regs.append((CONST, 125, (t - T_DARK) / 2.4 if sid == 'dark' else 0.0))
    elif sid in ('choice', 'strike', 'silence', 'memo', 'bxl'):
        regs.append((CONST, 125, 1.0))
    for (lo, la), km, u in regs:
        u = min(max(u, 0), 1)
        if u <= 0: continue
        x, y = scr(lo, la, c)
        r = km * km_px(la, c)
        if x + r < -50 or x - r > W + 50 or y + r < -50 or y - r > H + 50: continue
        q = 8
        mk = np.zeros((H // q, W // q), np.uint8)
        cv2.circle(mk, (int(x / q), int(y / q)), max(1, int(r / q)), 255, -1, cv2.LINE_AA)
        mk = cv2.GaussianBlur(mk, (0, 0), max(0.6, r * 0.18 / q))
        mk = cv2.resize(mk, (W, H), interpolation=cv2.INTER_LINEAR).astype(np.float32) / 255
        flick = 1.0 if u >= 1 else (0.6 + 0.4 * (np.sin(t * 60) > 0))
        m *= 1 - mk * u * flick * 0.97
    return m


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


# ------------------------------------------------------------------ ships (AIS-style) and flights
LANES = [[BOSPH, (29.4, 42.6), (28.95, 43.6), (28.72, 44.12)],               # Bosphorus -> Constanța
         [BOSPH, (29.6, 42.8), (29.9, 44.2), (29.75, 45.12)],                # -> Sulina
         [BOSPH, (30.0, 42.7), (30.6, 44.6), (30.75, 46.4)],                 # -> Odesa
         [(28.75, 44.2), (29.6, 45.3), (30.7, 46.35)],                       # Constanța -> Odesa
         [BOSPH, (31.5, 42.2), (36.5, 41.9), (41.6, 41.65)],                 # -> Batumi
         [(28.75, 44.15), (31.0, 43.6), (33.4, 44.5)]]                       # Constanța -> Crimea
_rng = np.random.default_rng(5)
SHIPS = [(int(_rng.integers(0, len(LANES))), float(_rng.random()), float(0.006 + 0.008 * _rng.random()),
          bool(_rng.random() < 0.5)) for _ in range(26)]


def lane_pt(lane, u, c):
    pts = np.array([scr(lo, la, c) for lo, la in LANES[lane]], float)
    seg = np.hypot(*(pts[1:] - pts[:-1]).T); L = seg.sum()
    d = (u % 1.0) * L
    for i, s in enumerate(seg):
        if d <= s or i == len(seg) - 1:
            f = min(d / max(s, 1e-6), 1)
            p = pts[i] + (pts[i + 1] - pts[i]) * f
            return p, pts[i + 1] - pts[i]
        d -= s


def draw_ships(fr, glow, t, c, t_start):
    stop = T_CLOSE
    for k, (lane, ph, sp, back) in enumerate(SHIPS):
        tt = t - t_start
        if t > stop:  # ships slow down and freeze; half of them turn back
            run = (stop - t_start) + 2.5 * (1 - math.exp(-(t - stop) / 2.5))
        else:
            run = tt
        u = ph + run * sp * (-1 if back else 1)
        p, d = lane_pt(lane, u, c)
        if back: d = -d
        if t > stop + 1.5 and k % 2 == 0: d = -d  # turned around
        if not (0 <= p[0] < W and 0 <= p[1] < H): continue
        ang = math.atan2(d[1], d[0])
        late = fade_in(t, stop, 1.5)
        col = tuple(int(a * (1 - late) + b * late) for a, b in zip(CYAN, (240, 150, 50)))
        L = 13 if V else 11
        tri = np.array([[p[0] + L * math.cos(ang), p[1] + L * math.sin(ang)],
                        [p[0] + L * 0.55 * math.cos(ang + 2.5), p[1] + L * 0.55 * math.sin(ang + 2.5)],
                        [p[0] + L * 0.55 * math.cos(ang - 2.5), p[1] + L * 0.55 * math.sin(ang - 2.5)]], np.int32)
        cv2.fillPoly(fr, [tri], col, cv2.LINE_AA)
        cv2.circle(glow, (int(p[0]), int(p[1])), 7, col, -1, cv2.LINE_AA)


ROUTES = [((28.9, 41.0), (26.1, 44.6)), ((28.9, 41.0), (21.0, 52.2)), ((44.8, 41.7), (26.1, 44.6)),
          ((49.9, 40.4), (16.4, 48.2)), ((32.9, 39.9), (23.3, 42.7)), ((55.3, 25.3), (16.4, 48.2)),
          ((44.8, 41.7), (13.4, 52.5)), ((28.9, 41.0), (24.1, 56.9)), ((49.9, 40.4), (2.5, 49.0)),
          ((39.7, 43.6), (28.9, 41.0)), ((41.0, 39.0), (19.0, 47.4)), ((30.5, 39.8), (14.3, 50.1))]


def draw_planes(fr, t, c, t0):
    gone = T_LAUNCH - 3.0
    for k, (a, b) in enumerate(ROUTES * 2):
        if t > gone + k * 0.12: continue
        u = ((t - t0) * 0.018 + k * 0.137) % 1.0
        lo = a[0] + (b[0] - a[0]) * u; la = a[1] + (b[1] - a[1]) * u
        x, y = scr(lo, la, c)
        if not (0 <= x < W and 0 <= y < H): continue
        x2, y2 = scr(b[0], b[1], c); ang = math.atan2(y2 - y, x2 - x)
        s = 12 if V else 10
        ca, sa = math.cos(ang), math.sin(ang)
        body = [(x + s * ca, y + s * sa), (x - s * ca, y - s * sa)]
        wing = [(x - 0.1 * s * ca - s * 0.9 * sa, y - 0.1 * s * sa + s * 0.9 * ca),
                (x - 0.1 * s * ca + s * 0.9 * sa, y - 0.1 * s * sa - s * 0.9 * ca)]
        cv2.line(fr, tuple(map(int, body[0])), tuple(map(int, body[1])), (250, 220, 90), 3, cv2.LINE_AA)
        cv2.line(fr, tuple(map(int, wing[0])), tuple(map(int, wing[1])), (250, 220, 90), 3, cv2.LINE_AA)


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


OPTIONS = [('1', 'NUCLEAR RESPONSE', 'One strike on a Russian military target', (235, 64, 52)),
           ('2', 'CONVENTIONAL STRIKE', 'Hit the Black Sea Fleet with everything else', (240, 170, 70)),
           ('3', 'CEASEFIRE NOW', 'Call for talks before the next step', (90, 160, 255)),
           ('4', 'ABSORB AND WAIT', 'No answer for now', (150, 158, 172))]


def options_board(fr, t):
    t0 = S('n38') + 1.2
    if t < t0 or t > S('end') + 0.3: return
    a = fade_in(t, t0, 0.5) * (1 - fade_in(t, S('end'), 0.3))
    w = 1000 if V else 760
    x = 40 if V else W - w - 40
    y = 480 if V else 250
    rect(fr, x, y, x + w, y + 70 + 4 * 100, (6, 9, 15), 0.88 * a)
    rect(fr, x, y, x + w, y + 5, (235, 64, 52), a)
    blit(fr, text_spr("NATO'S OPTIONS", 'osw', 34, (255, 255, 255), 600, track=2), x + 24, y + 16, a)
    act = max([i for i, to in enumerate(T_OPT) if t >= to], default=-1)
    for i, (n, tt, sub, col) in enumerate(OPTIONS):
        yy = y + 76 + i * 100
        on = i == act
        if on: rect(fr, x + 10, yy - 6, x + w - 10, yy + 88, col, 0.18 * a)
        rect(fr, x + 24, yy, x + 84, yy + 60, col, a * (1 if on or act < 0 else 0.55))
        blit(fr, text_spr(n, 'osw', 40, (10, 10, 10), 700), x + 54, yy + 30, a, 'cm')
        blit(fr, text_spr(tt, 'osw', 32, (255, 255, 255), 600), x + 104, yy - 2, a * (1 if on or act < 0 else 0.6))
        blit(fr, text_spr(sub, 'mont', 22, (200, 205, 214), 600), x + 104, yy + 42, a * (1 if on or act < 0 else 0.6))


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


# ------------------------------------------------------------------ frame
def render(t):
    sc = next((s for s in SCENES if s['t0'] <= t < s['t1']), SCENES[-1])
    if sc.get('card'):
        return render_card(t, sc)
    sid = sc['id']
    if t < T_NUKE:
        fr = np.zeros((H, W, 3), np.uint8); draw_hud(fr, t); return fr
    c = shot_cam(sc, t)
    for tb, amp, dur in [(T_NUKE, 22, 1.6), (T_HITS[2], 8, 0.6), (T_HITS[0], 6, 0.5)]:
        if tb <= t < tb + dur:
            k = (1 - (t - tb) / dur) * amp
            c = c + np.array([math.sin(t * 91) * k / c[2], math.cos(t * 77) * k / c[2], 0])
    base, lights = scene_map(sc).render(c)
    fr = base.copy()
    draw_rivers(fr, c)
    fills = []
    if sid in ('choice', 'silence', 'memo'):
        fills += [(NATO, BLUE, 0.20), (RED, REDC, 0.24)]
    if sid == 'bxl':
        k = fade_in(t, S('n13'), 0.8)
        fills += [(NATO, BLUE, 0.16 * (1 - k)), (HAWKS, ORANGE, 0.34 * k), (DOVES, (120, 130, 150), 0.30 * fade_in(t, S('n14'), 0.8)),
                  (RED, REDC, 0.20)]
    if sid == 'nukes':
        fills += [({'GBR'}, BLUE, 0.30), ({'FRA'}, BLUE, 0.30)]
    if sid in ('straits',):
        fills += [({'TUR'}, ORANGE, 0.16)]
    if sid == 'strike':
        fills += [(RED, REDC, 0.18)]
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
    if sid == 'memo':
        fr = (fr.astype(np.float32) * (1 - 0.55 * fade_in(t, S('n34'), 1.0))).astype(np.uint8)
    fr = (fr.astype(np.float32) * VIG).astype(np.uint8)
    if T_NUKE <= t < T_NUKE + 1.4:
        a = math.exp(-(t - T_NUKE) * 3.2)
        fr[:] = (fr.astype(np.float32) * (1 - a) + np.array([255, 250, 238], np.float32) * a).astype(np.uint8)
    overlays(fr, t, sid, c)
    return fr


def fire(fr, glow, x, y, t, size):
    fl = 0.75 + 0.25 * math.sin(t * 23) * math.sin(t * 7.3)
    cv2.circle(glow, (int(x), int(y)), int(size * 2.4 * fl), (255, 120, 30), -1, cv2.LINE_AA)
    cv2.circle(fr, (int(x), int(y)), int(size * 0.5), (255, 200, 120), -1, cv2.LINE_AA)


def on_screen(x, y, m=0):
    return -m <= x < W + m and -m <= y < H + m


def sub_icon(fr, x, y, col=(90, 160, 255)):
    s_ = 14 if V else 12
    pts = np.array([[x - s_ * 1.6, y], [x - s_, y - s_ * 0.5], [x + s_, y - s_ * 0.5], [x + s_ * 1.6, y],
                    [x + s_, y + s_ * 0.5], [x - s_, y + s_ * 0.5]], np.int32)
    cv2.fillPoly(fr, [pts], col, cv2.LINE_AA)
    cv2.rectangle(fr, (int(x - 3), int(y - s_ * 1.1)), (int(x + 5), int(y - s_ * 0.5)), col, -1)


def x_mark(fr, x, y, r, col=(235, 64, 52), w=4):
    cv2.line(fr, (int(x - r), int(y - r)), (int(x + r), int(y + r)), col, w, cv2.LINE_AA)
    cv2.line(fr, (int(x - r), int(y + r)), (int(x + r), int(y - r)), col, w, cv2.LINE_AA)


def scene_fx(fr, glow, sid, t, c):
    if sid in ('open', 'dark'):
        age = t - T_NUKE
        nuke_rings(fr, glow, c, age, fade_in(t, T_NUKE + 1.0) * (1 - fade_in(t, S('n2'), 0.5)))
        x, y = scr(*CONST, c)
        if on_screen(x, y): pin(fr, x, y, 'CONSTANȚA', P, 'l')
        tx, ty = scr(*TANKER, c)
        if on_screen(tx, ty, 50) and (sid == 'open' or t >= S('n4')):
            fire(fr, glow, tx, ty, t, 10 if c[2] > 2 else 6)
    if sid == 'dark':
        tx, ty = scr(*TASK, c)
        if on_screen(tx, ty, 100):
            for k, (dx, dy) in enumerate([(-18, 0), (14, -10)]):
                gone = t >= T_SHIPS + 0.3 * k
                if gone:
                    x_mark(fr, tx + dx, ty + dy, 9)
                else:
                    cv2.circle(fr, (int(tx + dx), int(ty + dy)), 6, (90, 150, 255), -1, cv2.LINE_AA)
            if t >= T_SHIPS:
                pill(fr, '2 SHIPS LOST · ~400 SAILORS', tx, ty + P * 2.2, P, (255, 255, 255), (150, 20, 20),
                     fade_in(t, T_SHIPS + 0.2), 'cm')
        x, y = scr(28.66, 44.168, c)
        if on_screen(x, y) and t >= S('n4'):
            pin(fr, x, y, 'PORT CONTROL · MIHAI', P - 2, 'r', color=(240, 170, 70), alpha=fade_in(t, S('n4') + 0.3))
        if t >= T_DARK:
            x, y = scr(28.55, 44.22, c)
            if on_screen(x, y):
                pill(fr, 'SUBSTATIONS DOWN · NO POWER', x - 10, y - P * 2.2, P - 2, (255, 255, 255), (20, 24, 34),
                     fade_in(t, T_DARK + 0.3) * (1 - fade_in(t, S('n4'), 0.4)), 'rm', bar=(235, 64, 52))
        if t >= T_TANKER:
            x, y = scr(*TANKER, c)
            if on_screen(x, y):
                pill(fr, 'TANKER ON FIRE', x + 20, y + 30, P - 4, alpha=fade_in(t, T_TANKER + 0.2), bar=(255, 140, 40))
    if sid == 'dc':
        x, y = scr(*WASH, c); pin(fr, x, y, 'WASHINGTON · WHITE HOUSE', P, 'b', color=(60, 130, 245))
    if sid == 'bxl':
        x, y = scr(*BXL, c); pin(fr, x, y, 'NATO HQ · BRUSSELS', P, 'r' if not V else 'b', color=(60, 130, 245))
        if t >= S('n13'):
            x, y = scr(21.5, 52.6, c)
            pill(fr, 'HARD ANSWER NOW', x, y, P - 2, (20, 10, 0), (240, 150, 60), fade_in(t, S('n13') + 0.5), 'cm')
        if t >= S('n14'):
            x, y = scr(10.2, 50.6, c)
            pill(fr, 'CAUTION', x, y, P - 2, (255, 255, 255), (90, 100, 120), fade_in(t, S('n14') + 0.5), 'cm')
    if sid == 'nukes':
        x, y = scr(*LONDON, c); pin(fr, x, y, 'LONDON', P, 'r', color=(60, 130, 245))
        x, y = scr(*PARIS, c); pin(fr, x, y, 'PARIS', P, 'r', color=(60, 130, 245))
        for k, (lo, la) in enumerate([(-11.5, 47.5), (-8.5, 57.5), (-14.0, 52.0), (-6.5, 45.0)]):
            if t >= S('n15') + 0.6 + 0.4 * k:
                x, y = scr(lo, la, c)
                sub_icon(fr, x, y, (90, 160, 255) if k % 2 else (150, 190, 255))
                cv2.circle(glow, (int(x), int(y)), 10, (60, 120, 255), -1, cv2.LINE_AA)
        if t >= W_('n17', 'submarines', 0.3):
            x, y = scr(-11.0, 52.8, c)
            pill(fr, 'ON ALERT', x, y - P * 1.6, P - 4, (255, 255, 255), (30, 70, 170), fade_in(t, W_('n17', 'submarines', 0.5)), 'cm')
    if sid == 'straits':
        draw_ships(fr, glow, t, c, S('ch5'))
        x, y = scr(*ISTANBUL, c); pin(fr, x, y, 'ISTANBUL · BOSPHORUS', P, 'l' if V else 'r', color=(240, 170, 70))
        x, y = scr(*DARD, c); pin(fr, x, y, 'DARDANELLES', P, 'b', color=(240, 170, 70))
        x, y = scr(27.9, 40.75, c)
        if on_screen(x, y): blit(fr, text_spr('SEA OF MARMARA', 'mono', 20, (150, 170, 200), 500), x, y, 0.8, 'cm')
        a0 = S('n19') + 1.0
        if t >= a0:  # warships trying to enter: stopped at the Dardanelles
            pts = bez(scr(24.8, 39.3, c), scr(26.15, 40.05, c), 0.2)
            draw_arrow(fr, glow, pts, ease((t - a0) / 1.8), (225, 45, 38), 12 if V else 10)
        if t >= T_CLOSE:
            k = fade_in(t, T_CLOSE, 0.5)
            for (lo0, la0), (lo1, la1) in [((29.00, 41.22), (29.12, 41.19)), ((26.33, 40.15), (26.48, 40.11))]:
                p0, p1 = scr(lo0, la0, c), scr(lo1, la1, c)
                cv2.line(fr, tuple(map(int, p0)), tuple(map(int, p1)), (235, 64, 52), 7, cv2.LINE_AA)
                cv2.line(glow, tuple(map(int, p0)), tuple(map(int, p1)), (235, 64, 52), 12, cv2.LINE_AA)
            x, y = scr(*DARD, c)
            pill(fr, 'CLOSED TO WARSHIPS', x, y + P * 2.4, P, (255, 255, 255), (150, 20, 20), k, 'cm')
    if sid == 'choice':
        x, y = scr(*BUC, c); pin(fr, x, y, 'BUCHAREST', P, 'l', color=(60, 120, 235))
        x, y = scr(*CONST, c); pin(fr, x, y, 'CONSTANȚA · DARK', P - 4, 'r')
        if t >= S('n25'):
            for k, (src, dst) in enumerate([((-10.0, 46.0), (29.5, 43.8)), ((-8.0, 52.0), (30.5, 44.4)),
                                            ((16.0, 37.5), (30.0, 43.4))]):
                pts = bez(scr(*src, c), scr(*dst, c), 0.12 + 0.05 * k)
                draw_arrow(fr, glow, pts, ease((t - S('n25') - 0.3 * k) / 2.0), (90, 160, 255), 10 if V else 9)
    if sid == 'strike':
        x, y = scr(*SEVAST, c); pin(fr, x, y, 'SEVASTOPOL · FLEET HQ', P, 'r' if not V else 'b')
        x, y = scr(*NOVO, c)
        if on_screen(x, y): pin(fr, x, y, 'NOVOROSSIYSK', P - 2, 'b')
        x, y = scr(*CONST, c)
        if on_screen(x, y): pin(fr, x, y, 'CONSTANȚA', P - 4, 'l')
        tgt = [SEVAST, (33.45, 44.62), NOVO, FAKEFLEET, (33.58, 44.57), (37.80, 44.70)]
        for k, dst in enumerate(tgt):
            src = AEGEAN if k % 2 == 0 else (26.8, 44.7)
            ta = T_LAUNCH + 0.5 * k
            hit = T_HITS[min(k // 2, 2)]
            if t >= ta:
                p = min((t - ta) / max(hit - ta, 0.6), 1)
                pts = bez(scr(*src, c), scr(*dst, c), -0.22 if k % 2 else 0.18)
                draw_missile(fr, glow, pts, p, (90, 160, 255))
                if p >= 1:
                    dx, dy = scr(*dst, c)
                    draw_blast(fr, glow, dx, dy, t - hit, 18)
                    if t - hit > 0.8:
                        fire(fr, glow, dx, dy, t + k, 6)
        if t >= T_JETS - 0.8:
            for k, (lo, la) in enumerate([(31.6, 43.7), (32.2, 43.5)]):
                x, y = scr(lo, la, c)
                draw_blast(fr, glow, x, y, t - T_JETS - 0.25 * k, 12)
            x, y = scr(31.9, 43.45, c)
            pill(fr, '2 US JETS LOST', x, y + P * 1.8, P - 2, (255, 255, 255), (150, 20, 20), fade_in(t, T_JETS + 0.2), 'cm')
    if sid == 'silence':
        x, y = scr(*MOSCOW, c); pin(fr, x, y, 'MOSCOW', P, 'r')
        for i in range(3):
            ph = ((t * 0.5) + i / 3) % 1
            cv2.circle(fr, (int(x), int(y)), int(20 + 140 * ph), (235, 64, 52), max(1, int(4 * (1 - ph))), cv2.LINE_AA)
        if t >= S('n32'):
            pill(fr, 'NO LAUNCH · NO STATEMENT', x, y + P * 2.4, P, (255, 255, 255), (20, 24, 34), fade_in(t, S('n32') + 0.4), 'cm',
                 bar=(235, 64, 52))
    if sid == 'memo':
        x, y = scr(*CONST, c)
        if on_screen(x, y): pin(fr, x, y, 'CONSTANȚA', P - 4, 'l', alpha=0.6)


def nuke_rings(fr, glow, c, age, label_a):
    tx, ty = scr(*TASK, c)
    km = km_px(TASK[1], c)
    if not on_screen(tx, ty, km * 200): return
    for rkm, col, al in [(95, (255, 170, 60), 0.10), (45, (255, 120, 40), 0.20), (18, (255, 70, 30), 0.32)]:
        r = int(km * rkm * (0.4 + 0.6 * ease(age / 1.2)))
        ov = fr.copy(); cv2.circle(ov, (int(tx), int(ty)), r, col, -1, cv2.LINE_AA)
        cv2.addWeighted(ov, al, fr, 1 - al, 0, fr)
        cv2.circle(fr, (int(tx), int(ty)), r, col, 2, cv2.LINE_AA)
    core = int(km * (7 + 5 * ease(age / 2)) * max(0.25, math.exp(-age / 25)))
    pulse = 1 + 0.08 * math.sin(age * 6)
    cv2.circle(glow, (int(tx), int(ty)), int(core * 3.4 * pulse), (255, 120, 30), -1, cv2.LINE_AA)
    cv2.circle(fr, (int(tx), int(ty)), core, (255, 236, 190), -1, cv2.LINE_AA)
    for i in range(3):
        a = age - i * 0.35
        if 0 < a < 5:
            r = int(km * (10 + 170 * ease(a / 4.5)))
            cv2.circle(fr, (int(tx), int(ty)), r, (255, 215, 150), max(1, int(5 * (1 - a / 5))), cv2.LINE_AA)
    if label_a > 0:
        pill(fr, 'NUCLEAR DETONATION · 10 KT · 150 KM OFFSHORE', tx, ty - km * 105, P, (20, 10, 0), (255, 205, 70), label_a, 'cm')


NOTE_2022 = [(T_2022, 'NEWS ALERT · REAL', '28 FEB 2022', 'Turkey closes the straits to warships',
              'Ankara uses the 1936 Montreux Convention after Russia invades Ukraine.', (110, 220, 140))]
NOTE_HOSP = [(T_HOSP, 'EMERGENCY ALERT · SIMULATION', '14 MAR 2031', 'Constanța: one hospital has power',
              'Water distribution points open at 6 locations. Stay indoors.', (235, 64, 52))]
NOTE_ALERT = [(S('n5') + 0.2, 'EMERGENCY ALERT · SIMULATION', '14 MAR 2031', 'Nuclear detonation offshore',
               'Constanța county: stay indoors, close windows, await instructions.', (235, 64, 52))]

OPTIONS = [('1', 'NUCLEAR RESPONSE', 'One weapon of the same size', (235, 64, 52)),
           ('2', 'CONVENTIONAL STRIKE', 'Hit the Black Sea Fleet, no bomb', (240, 170, 70)),
           ('3', 'CEASEFIRE NOW', 'Demand talks before the next step', (90, 160, 255)),
           ('4', 'WAIT', 'No answer for now', (150, 158, 172))]
POLL = [('1', 'YES', 'Conventional was enough', (110, 220, 140)),
        ('2', 'NO', 'It needed a nuclear answer', (235, 64, 52)),
        ('3', 'EUROPE', 'Europe has to answer for itself', (90, 160, 255))]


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


def dual_clock(fr, t, bu, wa, a):
    if a <= 0: return
    x, y = (W // 2, 520) if V else (W // 2, 150)
    pill(fr, f'BUCHAREST {bu}   ·   WASHINGTON {wa}', x, y, 30 if V else 28, (255, 255, 255), (20, 24, 34), a, 'cm',
         bar=(240, 170, 70))


def memo_doc(fr, t):
    t0 = S('n34') + 0.8
    if t < t0 or t > S('n36') + 0.2: return
    a = fade_in(t, t0, 0.6) * (1 - fade_in(t, S('n36'), 0.4))
    w, h = (940, 1060) if V else (980, 820)
    x, y = (W - w) // 2, (380 if V else 150)
    rect(fr, x + 14, y + 14, x + w + 14, y + h + 14, (0, 0, 0), 0.5 * a)
    rect(fr, x, y, x + w, y + h, (236, 232, 222), a)
    ink, grey = (30, 30, 34), (90, 90, 96)
    blit(fr, text_spr('MEMORANDUM FOR THE PRESIDENT', 'mono', 26, ink, 500), x + 50, y + 50, a)
    blit(fr, text_spr('SUBJECT: BLACK SEA · RESPONSE OPTIONS', 'mono', 22, grey, 500), x + 50, y + 92, a)
    blit(fr, text_spr('PAGE 3 OF 4', 'mono', 20, grey, 500), x + w - 50, y + 54, a, 'rt')
    rng = np.random.default_rng(3)
    yy = y + 160
    for i in range(9 if V else 6):
        ln = int((w - 100) * (0.55 + 0.45 * rng.random()))
        rect(fr, x + 50, yy, x + 50 + ln, yy + 18, (20, 20, 24) if i % 3 != 1 else (150, 150, 156), a)
        yy += 42
    q0 = S('memo')
    if t >= q0 - 0.3:
        k = fade_in(t, q0 - 0.3, 0.4)
        rect(fr, x + 36, yy + 6, x + w - 36, yy + (170 if V else 120), (255, 226, 120), 0.55 * a * k)
        for i, ln in enumerate(wrap('"Constanța is not worth a nuclear exchange."', 'mont', 40 if V else 38, w - 120)):
            blit(fr, text_spr(ln, 'mont', 40 if V else 38, ink, 800), x + 56, yy + 26 + i * 52, a * k)
        yy += 190 if V else 140
    for i in range(4 if V else 2):
        ln = int((w - 100) * (0.5 + 0.5 * rng.random()))
        rect(fr, x + 50, yy, x + 50 + ln, yy + 18, (20, 20, 24), a)
        yy += 42
    sx, sy = x + w - 300, y + h - 150
    cv2.rectangle(fr, (sx, sy), (sx + 240, sy + 90), (200, 30, 40), 5, cv2.LINE_AA)
    blit(fr, text_spr('SECRET', 'osw', 54, (200, 30, 40), 700), sx + 120, sy + 45, a, 'cm')
    if t >= T_LEAK + 0.3:
        pill(fr, 'LEAKED · 10:00', x + 50, y + h - 100, 30, (255, 255, 255), (200, 30, 40), fade_in(t, T_LEAK + 0.3), 'lm')


def overlays(fr, t, sid, c):
    wall = any(S(ids[0]) - 0.35 <= t <= E(ids[-1]) + 0.35 for ids in GRIDS.values())
    if sid == 'open':
        big_title(fr, 'SIX HOURS', 'TO ANSWER A NUCLEAR STRIKE', fade_in(t, S('c0b'), 0.5))
    if sid == 'dark':
        notif_stack(fr, t, NOTE_ALERT, S('ch2') - 0.3)
    if sid == 'dc':
        dual_clock(fr, t, '04:00', '21:00', fade_in(t, S('n6'), 0.5))
        acts = [S('n7') + 2.0, W_('n8', 'Two', 0.1), W_('n8', 'Three', 0.5), W_('n8', 'Four', 0.6)]
        act = max([i for i, to in enumerate(acts) if t >= to], default=-1)
        if t >= S('n9'): act = -1
        board(fr, t, 'THE SITUATION ROOM · 4 OPTIONS', OPTIONS, S('n7') + 0.6, S('n10') - 0.2, act, struck=(0,), struck_t=T_OPT1X)
        if t >= T_CALL:
            pill(fr, '04:40 · INCOMING CALL · ANKARA', W // 2, 1500 if V else 900, 34, (20, 10, 0), (240, 170, 70),
                 fade_in(t, T_CALL, 0.3) * (0.75 + 0.25 * (int(t * 4) % 2)), 'cm')
    if sid == 'nukes':
        army_panel(fr, t, 'EUROPE\'S OWN NUCLEAR WARHEADS', [('gb', 'UNITED KINGDOM', 0, 225, S('n15') + 0.6, S('n15') + 2.6, (90, 160, 255), ''),
                                                           ('fr', 'FRANCE', 0, 290, S('n15') + 1.0, S('n15') + 3.0, (90, 160, 255), '')],
                   S('n15') + 0.3, S('uk1') - 0.3, note='SIPRI · JAN 2026 · REAL', side='l')
    if sid == 'straits':
        notif_stack(fr, t, NOTE_2022, S('tr1') - 0.3)
        army_panel(fr, t, 'BLACK SEA FLEET · LOCKED IN', [('ru', 'WARSHIPS INSIDE THE BLACK SEA', 0, 41, T_LOCK, T_LOCK + 1.6, (235, 64, 52), ''),
                                                         ('ru', 'WAYS OUT', 2, 0, T_LOCK + 0.6, T_LOCK + 1.8, (240, 170, 70), '')],
                   T_LOCK - 0.2, S('ru1') - 0.3, note='SIMULATED')
    if sid == 'choice':
        dual_clock(fr, t, '07:00', '00:00', fade_in(t, S('n24'), 0.5) * (1 - fade_in(t, S('us1') - 0.4, 0.3)))
        board(fr, t, 'THE DECISION', OPTIONS, S('n24') + 0.3, S('us1') - 0.3, act=1 if t >= T_CHOOSE else -1,
              struck=(0,), struck_t=T_CHOOSE - 0.6)
        if S('n26') <= t < S('ch7'):
            a = fade_in(t, S('n26') + 0.4, 0.4) * (1 - fade_in(t, S('ch7') - 0.4, 0.3))
            big_title(fr, 'RELIEF', 'AND INSULT', a, 760 if V else 600)
    if sid == 'strike':
        army_panel(fr, t, 'BLACK SEA FLEET · HITS', [(None, 'FRIGATES', 0, 3, T_HITS[0], T_HITS[0] + 1.0, (240, 170, 70), ''),
                                                    (None, 'SUBMARINES IN PORT', 0, 2, T_HITS[1], T_HITS[1] + 1.0, (240, 170, 70), ''),
                                                    (None, 'FLEET HEADQUARTERS', 0, 1, T_HITS[2], T_HITS[2] + 0.8, (235, 64, 52), ''),
                                                    ('us', 'US JETS LOST', 0, 2, T_JETS, T_JETS + 0.8, (90, 160, 255), '')],
                   S('n28') - 0.3, S('n30') - 0.2, note='SIMULATED')
        notif_stack(fr, t, NOTE_HOSP, S('ch8') - 0.3)
        ticker(fr, t, S('n27') + 0.5, S('ch8') - 0.2, ['EU STOCKS −14.8%', 'GAS (TTF) +260%', 'BRENT +46%', 'GOLD +12.1%',
                                                     'DEFENCE STOCKS +38%', 'RON/EUR −9.2%', 'WHEAT +51%'])
    if sid == 'silence' and S('n33') <= t:
        big_title(fr, 'MOSCOW SAYS', 'NOTHING', fade_in(t, S('n33'), 0.5) * (1 - fade_in(t, S('ch9') - 0.4, 0.3)),
                  760 if V else 600)
    if sid == 'memo':
        memo_doc(fr, t)
        board(fr, t, 'WAS AMERICA RIGHT? COMMENT 1, 2 OR 3', POLL, S('n36') + 0.2, S('end') + 1.4,
              act=max([i for i, (w, nth) in enumerate([('One', 2), ('Two', 1), ('Three', 1)]) if t >= W_('n36', w, 0.1, nth)], default=-1),
              accent=(240, 170, 70))
    lower_third(fr, t, 'open', 'PORT CONTROL · CONSTANȚA', 'RO')
    lower_third(fr, t, 'radio1', 'STRIKE NET · US AIR FORCE', 'EN')
    for lid in ('ro1', 'pl1', 'de1', 'uk1', 'fr1', 'tr1', 'ru1', 'us1'):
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
    if sid in ('choice', 'silence'):
        items += [('NATO', BLUE), ('RUSSIA & BELARUS', REDC)]
    if sid == 'bxl' and t >= S('n13'):
        items += [('HARD ANSWER NOW', ORANGE)] + ([('URGE CAUTION', (120, 130, 150))] if t >= S('n14') else [])
    if sid == 'nukes':
        items += [('NUCLEAR POWERS', BLUE), ('SUBMARINES', (150, 190, 255))]
    if sid == 'straits':
        items += [('SHIPS', CYAN), ('WARSHIPS BLOCKED', REDC)]
    if sid == 'strike':
        items += [('US MISSILES', (90, 160, 255)), ('HITS', (255, 140, 40))]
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
    blit(fr, text_spr('NEXT · EPISODE 3', 'mono', 30, (240, 170, 70), 500), W // 2, y, a, 'ct')
    blit(fr, text_spr('THE SUWAŁKI GAP', 'osw', 140 if V else 130, (235, 64, 52), 700), W // 2, y + 50, a, 'ct')
    blit(fr, text_spr('RUSSIA TURNS NORTH', 'osw', 54 if V else 50, (255, 255, 255), 600), W // 2, y + (250 if V else 220), a, 'ct')
    blit(fr, text_spr("SUBSCRIBE SO YOU DON'T MISS IT", 'mono', 30, (240, 170, 70), 500), W // 2, y + (350 if V else 310), a, 'ct')


def render_card(t, sc):
    fr = np.zeros((H, W, 3), np.uint8)
    u = (t - sc['t0']) / (sc['t1'] - sc['t0'])
    a = min(1, u / 0.15, (1 - u) / 0.12 + 0.15)
    z = 1.0 + 0.06 * u                                      # cards breathe too: slow push
    if sc['id'] == 'title':
        blit(fr, text_spr('EPISODE 2', 'mono', 34, (240, 170, 70), 500, track=4), W // 2, H // 2 - 190, a, 'ct')
        blit(fr, text_spr('EUROPA 2031', 'osw', int((170 if V else 190) * z), (255, 255, 255), 700, track=6), W // 2, H // 2 - 130, a, 'ct')
        for i, ln in enumerate(wrap('SIX HOURS', 'osw', 64, W - 120)):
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


# ------------------------------------------------------------------ TikTok parts (numbered 7–12, after E1's 1–6)
PART_OFS = 6
PARTS = {
    1: (0.0, S('ch2') - 0.3, 'A NUCLEAR BOMB JUST WENT OFF OVER THE BLACK SEA'),
    2: (S('n6') - 0.2, S('ch4') - 0.3, 'THE US HAD 4 OPTIONS. ONE WAS NUCLEAR.'),
    3: (S('n15') - 0.2, S('n22') - 0.3, 'EUROPE HAS 500 NUCLEAR WARHEADS OF ITS OWN'),
    4: (S('n22') - 0.2, S('ch7') - 0.3, "TURKEY JUST LOCKED RUSSIA'S FLEET IN THE BLACK SEA"),
    5: (S('n27') - 0.2, S('n33') - 0.3, "THE US JUST HIT RUSSIA'S BLACK SEA FLEET"),
    6: (S('n33') - 0.2, TOTAL, 'THIS SENTENCE SPLIT THE WEST'),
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
