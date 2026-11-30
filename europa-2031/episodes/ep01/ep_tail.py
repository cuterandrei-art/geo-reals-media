
# ================================================================== EPISODE 1
def fmt(n): return f"{int(round(n)):,}"

def W_(line, key, frac=0.5, nth=1):
    return word_at(line, key, frac, nth)


T_SUL = W_('n15', 'hits', 0.45)
T_ZONE = W_('n17', 'closes', 0.5)
T_STOP = W_('n18', 'stop', 0.25)
T_SKY = S('n20') + 1.0
T_DAY4 = S('n23') + 0.2
T_MK = W_('n25', 'hit', 0.2)
T_CRIMEA = W_('n30', 'Crimea', 0.85)
T_LAUNCH = W_('n35', 'leaves', 0.3)
T_NUKE = W_('n36', 'explodes', 0.62)
T_DARK = W_('n37', 'go', 0.6)
T_SIX = W_('n38', 'six', 0.4)
T_OPT = [W_('n39', 'Answer', 0.02), W_('n39', 'Hit', 0.3), W_('n39', 'Call', 0.55), W_('n39', 'absorb', 0.8)]

ESC = {1: 'TENSION', 2: 'CRISIS', 3: 'REGIONAL WAR', 4: 'BLOC WAR', 5: 'NUCLEAR WAR'}
EVENTS = [
    (0.0, dict(date='14 MAR 2031', day=9, clock='03:14', dead=6912, ref=640000, nuc=1, war=35, esc=5), False),
    (S('n14') - 0.05, dict(date='05 MAR 2031', day=0, clock='06:40', dead=0, ref=0, nuc=0, war=0, esc=1), False),
    (T_SUL + 0.3, dict(dead=3), True),
    (S('n17'), dict(date='06 MAR 2031', day=1, clock=''), False),
    (S('ropres'), dict(esc=2), False),
    (S('n21'), dict(date='08 MAR 2031', day=3, esc=3), False),
    (S('n21') + 2.2, dict(war=2, dead=186, ref=210000), True),
    (T_DAY4, dict(date='09 MAR 2031', day=4, war=3, dead=240), True),
    (S('n24'), dict(date='11 MAR 2031', day=6, clock='05:50'), False),
    (T_MK + 0.4, dict(dead=281, ref=390000), True),
    (S('tv2a'), dict(war=35, esc=4, clock=''), True),
    (S('n27'), dict(date='12 MAR 2031', day=7), False),
    (T_CRIMEA, dict(dead=2950, ref=520000), True),
    (S('n31'), dict(date='13 MAR 2031', day=8, ref=580000), True),
    (S('n34'), dict(date='14 MAR 2031', day=9, clock='03:05'), False),
    (S('n35'), dict(clock='03:12'), False),
    (T_NUKE, dict(nuc=1, esc=5, dead=6912), True),
    (T_DARK, dict(ref=640000, clock='03:14'), True),
]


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
    return t < S('title') or t >= S('n14')


def draw_hud(fr, t):
    if not hud_on(t):
        real = t < S('n6')
        tag = 'REAL EVENTS · 2026' if real else 'SIMULATION · NOT REAL'
        blit(fr, text_spr(tag, 'mono', 20 if V else 18, (110, 220, 140) if real else (240, 170, 70), 500),
             W - 30, 160 if V else 24, 1, 'rt')
        return
    s = hud_state(t)
    blink = (s['esc'] >= 4) and int(t * 2) % 2 == 0
    spr = hud_sprite(s['date'], s['day'], s.get('clock', ''), int(s['dead']), int(s['ref']), int(round(s['nuc'])),
                     int(round(s['war'])), s['esc'], blink)
    if V:
        blit(fr, spr, 40, 150)
    else:
        blit(fr, spr, 0, 0)
        blit(fr, text_spr('SIMULATION · NOT REAL', 'mono', 18, (240, 170, 70), 500), W - 30, 112, 1, 'rt')


# ------------------------------------------------------------------ places
CONST = (28.65, 44.17); SULINA = (29.65, 45.155); SHIP = (29.98, 45.03); BUC = (26.10, 44.43)
TIRASPOL = (29.64, 46.84); CHISINAU = (28.86, 47.01); IASI = (27.59, 47.16); MK = (28.49, 44.36)
SEVAST = (33.52, 44.60); KAL = (20.51, 54.71); GRODNO = (23.83, 53.68); SUWALKI = (22.93, 54.10)
SAKY = (33.60, 45.09); BELBEK = (33.57, 44.69); TASK = (31.35, 43.45); PARIS = (2.35, 48.86)
NEPTUN = (30.55, 43.95); RAMSTEIN = (7.60, 49.44); BOSPH = (29.05, 41.20); ODESA = (30.73, 46.48)
ZONE = [(28.75, 45.15), (30.2, 45.25), (31.6, 45.15), (32.7, 44.5), (32.6, 42.3), (30.5, 41.9), (28.15, 41.95),
        (27.95, 42.9), (28.6, 43.6), (28.75, 44.4)]
ARMISTICE = [(32.3, 46.45), (33.4, 46.75), (35.0, 47.45), (36.6, 47.75), (37.6, 48.15), (38.1, 48.65),
             (37.9, 49.25), (37.6, 49.85), (38.0, 50.35)]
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
    dict(id='open', t0=0.0, t1=S('title'), a=cam(*CONST, kmv(230, 260)), b=cam(30.0, 44.0, kmv(640, 760))),
    dict(id='title', t0=S('title'), t1=S('ch1'), card=True),
]
_CH = [('ch1', 'n1', 'c2026', cam(27.8, 45.2, kmv(950, 1000)), cam(28.6, 44.8, kmv(800, 860))),
       ('ch2', 'n6', 'years', cam(22.0, 50.0, kmv(3400, 3600)), cam(29.5, 47.0, kmv(1900, 2000))),
       ('ch3', 'n14', 'sulina', cam(29.55, 45.0, 300), cam(29.75, 45.05, 230)),
       ('ch4', 'n17', 'zone', cam(30.6, 44.0, kmv(900, 980)), cam(30.4, 43.8, kmv(820, 900))),
       ('ch5', 'n21', 'moldova', cam(28.6, 46.95, 440), cam(28.6, 46.95, 360)),
       ('ch6', 'n24', 'mk', cam(30.9, 44.6, kmv(600, 700)), cam(30.4, 44.55, kmv(520, 600))),
       ('ch7', 'n27', 'europe', cam(25.5, 50.0, kmv(2300, 2700)), cam(25.0, 50.5, kmv(2050, 2400))),
       ('ch8', 'n31', 'wait', cam(20.0, 49.0, kmv(2600, 3000)), cam(22.0, 48.5, kmv(2400, 2800))),
       ('ch9', 'n34', 'nuke', cam(30.6, 44.0, kmv(640, 740)), cam(30.2, 44.0, kmv(760, 900)))]
for k, (ch, first, sid, a, b) in enumerate(_CH):
    nxt = _CH[k + 1][0] if k + 1 < len(_CH) else None
    SCENES.append(dict(id=ch, t0=S(ch), t1=S(first), card=True))
    SCENES.append(dict(id=sid, t0=S(first), t1=S(nxt) if nxt else TOTAL + 1, a=a, b=b))


def scene_map(sc):
    if sc.get('map') is None:
        for o in SCENES:
            if o is not sc and o.get('map') is not None:
                o['map'] = None
        import gc; gc.collect()
        print('scene', sc['id'], flush=True)
        sc['map'] = HiResMap([sc['a'], sc['b']])
    return sc['map']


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
    regs = []
    if sid == 'open':
        regs += [(CONST, 125, (t - 0.1) / 0.6), (TASK, 90, 1.0)]
    if sid == 'nuke':
        regs += [(CONST, 125, (t - T_DARK) / 1.6), (TASK, 90, (t - T_NUKE) / 0.3)]
    for (lo, la), km, u in regs:
        u = min(max(u, 0), 1)
        if u <= 0: continue
        x, y = scr(lo, la, c)
        r = km * km_px(la, c)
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
    stop = T_STOP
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
    gone = T_SKY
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
    y = 450 if V else (150 if side == 'r' else 250)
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
    u = (t - sc['t0']) / max(sc['t1'] - sc['t0'], 0.01)
    c = lerp_cam(sc['a'], sc['b'], min(u, 1))
    for tb, amp, dur in [(T_MK, 10, 0.6), (T_NUKE, 26, 1.4), (T_SUL, 5, 0.4)]:
        if tb <= t < tb + dur:
            k = (1 - (t - tb) / dur) * amp
            c = c + np.array([math.sin(t * 91) * k / c[2], math.cos(t * 77) * k / c[2], 0])
    base, lights = scene_map(sc).render(c)
    fr = base.copy()
    draw_rivers(fr, c)
    fills = []
    if sid in ('europe', 'wait', 'nuke'):
        k = 1.0 if sid != 'europe' else 1.0
        fills += [(NATO, BLUE, 0.20 * k), (RED, REDC, 0.24 * k)]
    if sid == 'years':
        fills.append((RED, REDC, 0.18 * fade_in(t, S('n9'), 1.0)))
    if sid in ('moldova', 'mk', 'europe', 'wait', 'nuke'):
        fills.append(({'MDA'}, ORANGE, 0.26 * (fade_in(t, S('n21') + 1.5, 1.0) if sid == 'moldova' else 1)))
    if sid in ('moldova', 'mk', 'nuke'):
        fills.append(({'ROU'}, BLUE, 0.14 * (fade_in(t, T_DAY4, 0.8) if sid == 'moldova' else 1)))
    for isos, col, a in fills:
        if a <= 0: continue
        ps = scr_polys(isos, c)
        if not ps: continue
        ov = fr.copy(); cv2.fillPoly(ov, ps, col, cv2.LINE_AA)
        cv2.addWeighted(ov, a, fr, 1 - a, 0, fr)
    if sid in ('zone', 'mk', 'nuke') and t >= T_ZONE:
        k = fade_in(t, T_ZONE, 0.8)
        pts = np.array([scr(lo, la, c) for lo, la in ZONE], np.int32)
        zm = np.zeros((H, W), np.uint8); cv2.fillPoly(zm, [pts], 255)
        zmask = zm > 0
        ov = fr.copy(); ov[zmask] = REDC
        cv2.addWeighted(ov, 0.10 * k, fr, 1 - 0.10 * k, 0, fr)
        hz = zmask & HATCH
        fr[hz] = (fr[hz] * (1 - 0.45 * k) + np.array(REDC) * 0.45 * k).astype(np.uint8)
        dashed(fr, list(pts) + [pts[0]], (240, 80, 70), 2, 18)
    L = lights.astype(np.float32) * (1 / 120.0) * blackout(c, t, sid)[..., None]
    f = fr.astype(np.float32) / 255 + L
    fr = (np.clip(f, 0, 1) * 255).astype(np.uint8)
    cv2.polylines(fr, scr_polys(ALL, c), True, BORDER, 1, cv2.LINE_AA)
    glow = np.zeros_like(fr)
    scene_fx(fr, glow, sid, t, c)
    fr = cv2.add(fr, cv2.GaussianBlur(glow, (0, 0), 9 if V else 8))
    fr = (fr.astype(np.float32) * VIG).astype(np.uint8)
    if T_NUKE <= t < T_NUKE + 1.4:
        a = math.exp(-(t - T_NUKE) * 3.2)
        fr[:] = (fr.astype(np.float32) * (1 - a) + np.array([255, 250, 238], np.float32) * a).astype(np.uint8)
    overlays(fr, t, sid, c)
    return fr


def nuke_rings(fr, glow, c, age, label_a):
    tx, ty = scr(*TASK, c)
    km = km_px(TASK[1], c)
    for rkm, col, al in [(95, (255, 170, 60), 0.10), (45, (255, 120, 40), 0.20), (18, (255, 70, 30), 0.32)]:
        r = int(km * rkm * (0.4 + 0.6 * ease(age / 1.2)))
        ov = fr.copy(); cv2.circle(ov, (int(tx), int(ty)), r, col, -1, cv2.LINE_AA)
        cv2.addWeighted(ov, al, fr, 1 - al, 0, fr)
        cv2.circle(fr, (int(tx), int(ty)), r, col, 2, cv2.LINE_AA)
    core = int(km * (7 + 5 * ease(age / 2)))
    pulse = 1 + 0.08 * math.sin(age * 6)
    cv2.circle(glow, (int(tx), int(ty)), int(core * 3.4 * pulse), (255, 120, 30), -1, cv2.LINE_AA)
    cv2.circle(fr, (int(tx), int(ty)), core, (255, 236, 190), -1, cv2.LINE_AA)
    for i in range(3):
        a = age - i * 0.35
        if 0 < a < 5:
            r = int(km * (10 + 170 * ease(a / 4.5)))
            cv2.circle(fr, (int(tx), int(ty)), r, (255, 215, 150), max(1, int(5 * (1 - a / 5))), cv2.LINE_AA)
    if label_a > 0:
        pill(fr, 'NUCLEAR DETONATION · 10 KT', tx, ty - km * 105, P + 2, (20, 10, 0), (255, 205, 70), label_a, 'cm')


def scene_fx(fr, glow, sid, t, c):
    if sid == 'open':
        x, y = scr(*CONST, c); pin(fr, x, y, 'CONSTANȚA', P, 'l')
        nuke_rings(fr, glow, c, 6 + t, fade_in(t, S('n0a') + 1.5))
    if sid == 'c2026':
        x, y = scr(*MK, c); pin(fr, x, y, 'MIHAIL KOGĂLNICEANU · US TROOPS', P, 'b', color=(60, 130, 245),
                              alpha=fade_in(t, S('n4')))
        if t >= S('n3'):
            for k, dx in enumerate((0.0, 0.35)):
                bx, by = scr(30.2 + dx, 44.55 - dx * 0.4, c)
                draw_blast(fr, glow, bx, by, t - W_('n3', 'destroy', 0.3) - 0.2 * k, 12)
    if sid == 'years':
        if t >= S('n6'):
            pts = [scr(lo, la, c) for lo, la in ARMISTICE]
            k = max(2, int(len(pts) * ease((t - S('n6') - 2.5) / 2.0)))
            if t >= S('n6') + 2.5:
                dashed(fr, pts[:k], (235, 64, 52), 3, 14)
                x, y = scr(*ARMISTICE[4], c)
                pill(fr, 'ARMISTICE LINE · 2027', x + 20, y, P - 4, alpha=fade_in(t, S('n6') + 3.5), anchor='lm',
                     bar=(235, 64, 52))
        if t >= S('n7'):
            if t < S('n8'):
                x, y = scr(*PARIS, c); pin(fr, x, y, 'FRANCE · SOVEREIGNTIST PRESIDENT', P - 4, 'r', color=(60, 130, 245),
                                           alpha=fade_in(t, S('n7') + 0.3))
        if t >= S('n12'):
            x, y = scr(*NEPTUN, c); pin(fr, x, y, 'NEPTUN DEEP · GAS FROM 2027', P - 4, 'b', color=(110, 220, 140),
                                        alpha=fade_in(t, S('n12') + 0.5))
        if S('n8') <= t < S('n9') + 1.0:
            p0 = scr(*RAMSTEIN, c); p1 = (p0[0] - (400 if not V else 300), p0[1] + 40)
            draw_arrow(fr, glow, bez(p0, p1, 0.12), ease((t - S('n8') - 0.6) / 1.5), (90, 160, 255), 10)
            pill(fr, 'US FORCES SHIFT TO THE PACIFIC', p1[0] + 10, p1[1] + 50, P - 4, alpha=fade_in(t, S('n8') + 1.4),
                 anchor='lm', bar=(90, 160, 255))
        if S('n10') <= t < S('n11'):
            x, y = scr(*CONST, c); pin(fr, x, y, 'CONSTANȚA', P, 'r')
    if sid == 'sulina':
        draw_ships(fr, glow, t, c, S('ch3'))
        x, y = scr(*SULINA, c); pin(fr, x, y, 'SULINA', P, 'l', alpha=fade_in(t, S('n14') + 0.3))
        sx, sy = scr(*SHIP, c)
        if t >= T_SUL:
            draw_blast(fr, glow, sx, sy, t - T_SUL, 22)
            pill(fr, 'GRAIN SHIP HIT · 3 DEAD', sx + 34, sy + 40, P, alpha=fade_in(t, T_SUL + 0.3), bar=(235, 64, 52))
        else:
            cv2.circle(fr, (int(sx), int(sy)), 7, (255, 255, 255), -1, cv2.LINE_AA)
            pill(fr, 'GRAIN SHIP', sx + 20, sy + 30, P - 4, alpha=fade_in(t, S('n14') + 2.0))
        if t >= T_SUL - 2.0 and t < T_SUL:
            pts = bez(scr(31.4, 44.4, c), (sx, sy), 0.15)
            draw_missile(fr, glow, pts, (t - (T_SUL - 2.0)) / 2.0, (255, 90, 60))
    if sid == 'zone':
        draw_ships(fr, glow, t, c, S('ch3'))
        draw_planes(fr, t, c, S('ch4'))
        bx, by = scr(*BUC, c); pin(fr, bx, by, 'BUCHAREST', P, 'b', color=(60, 120, 235))
        ox, oy = scr(*BOSPH, c); pin(fr, ox, oy, 'BOSPHORUS', P - 4, 'r', color=(240, 170, 70))
        if t >= T_ZONE:
            zx, zy = scr(31.0, 44.1, c)
            pill(fr, 'CLOSED ZONE', zx, zy, P + 4, (255, 255, 255), (150, 20, 20), fade_in(t, T_ZONE + 0.4), 'cm')
        if t >= S('ropres'):
            pill(fr, 'ARTICLE 4', bx, by - P * 2.2, P, (255, 255, 255), (30, 70, 170), fade_in(t, S('ropres') + 0.5), 'cm')
        if t >= S('n20'):
            n_ = int(round(64 * (1 - ease((t - S('n20') - 0.8) / 3.0))))
            pill(fr, f'FLIGHTS OVER THE BLACK SEA: {n_}', W // 2, 470 if V else 170, P, (20, 10, 0), (250, 220, 90),
                 fade_in(t, S('n20') + 0.3), 'cm')
    if sid == 'moldova':
        x, y = scr(*CHISINAU, c); pin(fr, x, y, 'CHIȘINĂU', P, 'l' if V else 't')
        x2, y2 = scr(*TIRASPOL, c); pin(fr, x2, y2, 'TIRASPOL', P, 'b', color=(215, 38, 32))
        a0 = W_('n21', 'Transnistria', 0.6)
        if t >= a0:
            pts = bez(scr(*TIRASPOL, c), scr(CHISINAU[0] + 0.12, CHISINAU[1] - 0.05, c), 0.18)
            draw_arrow(fr, glow, pts, ease((t - a0) / 2.4), (225, 45, 38), 14 if V else 12)
        if t >= T_DAY4 + 0.3:
            pts = bez(scr(*IASI, c), scr(28.25, 47.03, c), -0.2)
            draw_arrow(fr, glow, pts, ease((t - T_DAY4 - 0.3) / 1.8), (60, 130, 245), 14 if V else 12)
            x3, y3 = scr(*IASI, c); pin(fr, x3, y3, 'IAȘI', P, 'b', color=(60, 130, 245))
    if sid == 'mk':
        x, y = scr(*MK, c); pin(fr, x, y, 'KOGĂLNICEANU AIR BASE' if V else 'MIHAIL KOGĂLNICEANU AIR BASE', P, 't',
                              color=(60, 130, 245))
        sx, sy = scr(*SEVAST, c); pin(fr, sx, sy, 'SEVASTOPOL', P, 'b')
        l0 = S('radar') + 0.6
        for k, (src, cv) in enumerate([((33.52, 44.60), 0.32), ((33.40, 45.05), 0.40)]):
            p = (t - l0 - k * 0.5) / (T_MK - l0 - k * 0.5)
            if p > 0:
                pts = bez(scr(*src, c), scr(MK[0] + 0.03 * k, MK[1] - 0.02 * k, c), cv)
                draw_missile(fr, glow, pts, min(p, 1), (255, 90, 60))
        if t >= T_MK:
            for k in range(2):
                bx, by = scr(MK[0] + 0.03 * k, MK[1] - 0.02 * k, c)
                draw_blast(fr, glow, bx, by, t - T_MK - k * 0.25, 26)
    if sid == 'europe':
        a0 = S('n27') + 1.2
        if t >= a0:
            for src, dst in [(KAL, (22.6, 54.25)), (GRODNO, (23.15, 53.95))]:
                pts = bez(scr(*src, c), scr(*dst, c), 0.15)
                draw_arrow(fr, glow, pts, ease((t - a0) / 1.6), (225, 45, 38), 10 if V else 9)
            x, y = scr(*SUWALKI, c)
            pill(fr, 'SUWAŁKI GAP · 65 KM', x + 10, y - P * 2.4, P, (255, 255, 255), (150, 20, 20), fade_in(t, a0 + 1.0), 'cm')
        if t >= S('n29'):
            x, y = scr(24.0, 55.3, c)
            pill(fr, 'GERMAN BRIGADE CUT OFF', x, y - P * 1.2, P - 4, alpha=fade_in(t, S('n29') + 0.3), anchor='lm',
                 bar=(90, 160, 255))
        a1 = T_CRIMEA - 1.6
        if t >= a1:
            for k, (src, dst) in enumerate([((26.1, 44.9), SAKY), ((24.0, 46.0), BELBEK), ((21.0, 52.0), SAKY)]):
                p = (t - a1 - 0.2 * k) / 1.4
                if p > 0:
                    pts = bez(scr(*src, c), scr(*dst, c), -0.25)
                    draw_missile(fr, glow, pts, min(p, 1), (90, 160, 255))
                    if p >= 1:
                        dx, dy = scr(*dst, c)
                        draw_blast(fr, glow, dx, dy, t - a1 - 0.2 * k - 1.4, 14)
    if sid == 'wait':
        x, y = scr(*SUWALKI, c); pill(fr, 'SUWAŁKI', x, y, P - 6, (255, 255, 255), (150, 20, 20), 1, 'cm')
        x, y = scr(*SAKY, c); pin(fr, x, y, 'CRIMEA', P - 4, 'r')
    if sid == 'nuke':
        x, y = scr(*CONST, c); pin(fr, x, y, 'CONSTANȚA', P, 'l')
        tx, ty = scr(*TASK, c)
        if t < T_NUKE:
            for dx, dy in [(-18, 0), (14, -10), (6, 14), (-6, -16)]:
                cv2.circle(fr, (int(tx + dx), int(ty + dy)), 5, (90, 150, 255), -1, cv2.LINE_AA)
            pill(fr, 'NATO TASK FORCE', tx, ty + P * 2.0, P, (255, 255, 255), (30, 70, 170), fade_in(t, S('n34') + 0.4), 'cm')
            if t >= T_LAUNCH:
                pts = bez(scr(*SEVAST, c), (tx, ty), 0.35)
                draw_missile(fr, glow, pts, min((t - T_LAUNCH) / (T_NUKE - T_LAUNCH), 1), (255, 90, 60))
        else:
            nuke_rings(fr, glow, c, t - T_NUKE, fade_in(t, T_NUKE + 0.8))


NOTES_2026 = [
    (W_('n2', 'May', 0.3), 'NEWS ALERT', 'MAY 2026', 'Russian drone hits a block of flats in Romania',
     'First strike of its kind on a residential building in a NATO country.', (235, 64, 52)),
    (W_('n2', 'July', 0.6), 'NEWS ALERT', 'JUL 2026', 'Romania shoots down a Russian drone',
     'A first for Romania. President calls the incursions intolerable.', (235, 64, 52)),
    (S('n3') + 0.3, 'NEWS ALERT', 'OCT 2026', 'Romanian F-16s down two drones over the Black Sea',
     'NATO leaders call urgent talks on the Black Sea.', (240, 170, 70)),
    (S('n4') + 0.3, 'NEWS ALERT', 'OCT 2025', 'US pulls a brigade from Romania',
     'About 1,000 American troops remain. Focus shifts to other regions.', (90, 160, 255)),
    (S('n5') + 0.3, 'NEWS ALERT', 'NOV 2026', 'Abu Dhabi talks: prisoner swap, no ceasefire',
     'Russia and Ukraine still far apart on territory.', (150, 158, 172)),
]
NOTES_DRONES = [
    (S('n11') + 0.2, 'ALERT · SIMULATION', 'AUG 2028', 'Drone debris found near Galați', 'Residents told to stay indoors.',
     (235, 64, 52)),
    (S('n11') + 1.4, 'ALERT · SIMULATION', 'FEB 2029', 'Airspace closed over eastern Poland', 'Jets scrambled after drone swarm.',
     (235, 64, 52)),
    (S('n11') + 2.6, 'ALERT · SIMULATION', 'NOV 2029', 'Drone crashes in a field in Latvia', 'Origin unknown.', (240, 170, 70)),
    (S('n11') + 3.8, 'ALERT · SIMULATION', 'JAN 2030', 'Third drone this month over Romania', 'No casualties.', (150, 158, 172)),
]
NOTE_MOB = [(S('n23') + 0.4, 'EMERGENCY ALERT · SIMULATION', '9 MAR 2031', 'Partial mobilisation in eastern Romania',
             'Reservists in Iași, Vaslui and Galați must report to their units.', (235, 64, 52))]


def year_now(t):
    if t < S('n6'): return 2026.8
    ks = [('n6', 2027.1), ('n7', 2027.3), ('n12', 2027.5), ('n8', 2028.2), ('n9', 2030.0), ('n10', 2030.3),
          ('n11', 2028.6), ('n13', 2031.2)]
    yr = 2027.0
    for lid, y in ks:
        if t >= S(lid): yr = y
    if S('n11') <= t < S('n13'):
        yr = 2028.6 + 1.6 * ease((t - S('n11')) / LN['n11']['dur'])
    return yr


def overlays(fr, t, sid, c):
    wall = any(S(ids[0]) - 0.35 <= t <= E(ids[-1]) + 0.35 for ids in GRIDS.values())
    if sid == 'open':
        big_title(fr, 'WORLD WAR III', 'STARTED IN THE BLACK SEA', fade_in(t, S('n0b'), 0.5))
    if sid in ('c2026', 'years'):
        timeline_bar(fr, t, year_now(t), fade_in(t, S('n1'), 0.6))
    if sid == 'c2026':
        notif_stack(fr, t, NOTES_2026, S('ch2') - 0.2)
        army_panel(fr, t, 'US TROOPS IN ROMANIA', [('us', 'ON THE GROUND', 1700, 1000, W_('n4', 'pulled', 0.2),
                                                   W_('n4', 'pulled', 0.2) + 1.5, (90, 160, 255), '')],
                   S('n4'), S('n5') + 0.5, note='APPROX. · REAL', side='l')
    if sid == 'years':
        army_panel(fr, t, 'RUSSIA REBUILDS', [('ru', 'ACTIVE TROOPS', 1100000, 1500000, S('n9') + 0.5, S('n9') + 3.5, (235, 64, 52), ''),
                                             ('ru', 'DRONES PER YEAR', 1000000, 2500000, S('n9') + 0.8, S('n9') + 3.8, (240, 170, 70), '')],
                   S('n9'), S('n10'), note='ESTIMATES')
        if S('n10') <= t < S('n11'):
            a = fade_in(t, S('n10') + 0.8, 0.4) * (1 - fade_in(t, S('n11') - 0.3, 0.3))
            big_title(fr, 'WOULD AMERICA FIGHT', 'FOR CONSTANȚA?', a, 760 if V else 600)
        notif_stack(fr, t, NOTES_DRONES, S('n12') - 0.2 if S('n12') > S('n11') else S('n13') - 0.2)
        army_panel(fr, t, 'BY MARCH 2031', [(None, 'EUROPEAN REARMAMENT', 0, 50, S('n13') + 0.3, S('n13') + 2.5, (90, 160, 255), '%'),
                                            (None, 'US TROOPS IN EUROPE (VS 2024)', 100, 72, S('n13') + 1.2, S('n13') + 3.2, (150, 158, 172), '%')],
                   S('n13'), S('ch3') - 0.1)
    if sid == 'moldova':
        army_panel(fr, t, 'FORCES IN MOLDOVA', [('md', 'MOLDOVAN ARMY', 6000, 6000, S('n22'), S('n22') + 0.1, (90, 160, 255), ''),
                                               ('ru', 'TRANSNISTRIA + RUSSIA', 0, 9000, S('n22') + 0.6, S('n22') + 2.6, (235, 64, 52), ''),
                                               ('ro', 'ROMANIAN UNITS CROSSING', 0, 12000, T_DAY4 + 0.5, T_DAY4 + 3.0, (90, 160, 255), '')],
                   S('n22'), S('ch6') - 0.2, side='l')
        notif_stack(fr, t, NOTE_MOB, S('ch6') - 0.3)
    if sid == 'europe':
        army_panel(fr, t, 'THE SUWAŁKI GAP', [(None, 'PEOPLE IN THE BALTIC STATES', 0, 6100000, S('n28') + 0.5, S('n28') + 2.5, (240, 170, 70), ''),
                                             (None, 'LAND CORRIDOR WIDTH', 0, 65, S('n28') + 0.3, S('n28') + 1.8, (235, 64, 52), ' KM')],
                   S('n28'), S('n30'))
    if sid == 'zone':
        ticker(fr, t, S('n18') + 1.0, S('ch5') - 0.2, ['BLACK SEA WAR-RISK INSURANCE ×10', 'WHEAT +18%', 'GAS (TTF) +34%',
                                                      'SHIPS WAITING AT THE BOSPHORUS 140', 'CONSTANȚA PORT TRAFFIC −92%'])
    if sid == 'wait':
        ticker(fr, t, S('n31'), S('ch9') - 0.2)
    lower_third(fr, t, 'open', 'PORT CONTROL · CONSTANȚA', 'RO')
    lower_third(fr, t, 'open2', 'PORT CONTROL · CONSTANȚA', 'RO')
    lower_third(fr, t, 'radar', 'RADAR · KOGĂLNICEANU AIR BASE', 'EN')
    for lid in ('rumod', 'ropres', 'usstm', 'rustm', 'rutv'):
        statement(fr, t, lid)
    if sid in ('europe', 'wait', 'nuke', 'mk', 'moldova', 'zone') and not wall:
        legend(fr, t, sid)
    if sid == 'nuke':
        options_board(fr, t)
        if t >= T_SIX:
            rem = max(0, 6 * 3600 - (t - T_SIX) - 1)
            hh, mm, ss = int(rem // 3600), int(rem % 3600 // 60), int(rem % 60)
            x, y = (W // 2, 1510) if V else (W // 2 - 300, 140)
            blit(fr, text_spr('NATO RESPONSE WINDOW', 'mono', 24, (240, 170, 70), 500), x, y, 1, 'ct')
            blit(fr, text_spr(f'{hh:02d}:{mm:02d}:{ss:02d}', 'osw', 84 if V else 72, (255, 255, 255), 700, stroke=3), x, y + 30, 1, 'ct')
    tv_wall(fr, t)
    draw_hud(fr, t)
    if t >= S('end') + 0.3 and not PART:
        end_card(fr, t)
    draw_subs(fr, t)
    part_overlay(fr, t)


def legend(fr, t, sid):
    items = []
    if sid in ('europe', 'wait', 'nuke'):
        items += [('NATO', BLUE), ('RUSSIA & BELARUS', REDC)]
    if sid in ('zone', 'mk', 'nuke') and t >= T_ZONE:
        items.append(('CLOSED ZONE', (200, 40, 35)))
    if sid in ('moldova', 'mk') and t >= S('n21') + 1.5:
        items.append(('MOLDOVA AT WAR', ORANGE))
    if sid in ('zone',):
        items += [('SHIPS', CYAN), ('FLIGHTS', (250, 220, 90))]
    x, y = (44, 1300) if V else (30, 120)
    for name, col in items:
        rect(fr, x, y + 4, x + 22, y + 26, col, 0.9)
        s_ = text_spr(name, 'mono', 20 if V else 18, (215, 220, 228), 500)
        blit(fr, s_, x + 32, y, 1)
        if V: x += 32 + s_.shape[1] + 26
        else: y += 30


def end_card(fr, t):
    a = fade_in(t, S('end') + 0.3, 0.5)
    rect(fr, 0, int(H * 0.28), W, int(H * 0.28) + (560 if V else 440), (3, 5, 10), 0.78 * a)
    y = int(H * 0.28) + 40
    blit(fr, text_spr('NEXT · EPISODE 2', 'mono', 30, (240, 170, 70), 500), W // 2, y, a, 'ct')
    blit(fr, text_spr('SIX HOURS', 'osw', 150 if V else 130, (235, 64, 52), 700), W // 2, y + 50, a, 'ct')
    blit(fr, text_spr("NATO'S ANSWER, HOUR BY HOUR", 'osw', 54 if V else 50, (255, 255, 255), 600), W // 2, y + (250 if V else 220), a, 'ct')
    blit(fr, text_spr("SUBSCRIBE SO YOU DON'T MISS IT", 'mono', 30, (240, 170, 70), 500), W // 2, y + (350 if V else 310), a, 'ct')


def render_card(t, sc):
    fr = np.zeros((H, W, 3), np.uint8)
    u = (t - sc['t0']) / (sc['t1'] - sc['t0'])
    a = min(1, u / 0.15, (1 - u) / 0.12 + 0.15)
    if sc['id'] == 'title':
        blit(fr, text_spr('EPISODE 1', 'mono', 34, (240, 170, 70), 500, track=4), W // 2, H // 2 - 190, a, 'ct')
        blit(fr, text_spr('EUROPA 2031', 'osw', 170 if V else 190, (255, 255, 255), 700, track=6), W // 2, H // 2 - 130, a, 'ct')
        l2 = 'WORLD WAR III STARTED IN THE BLACK SEA'
        for i, ln in enumerate(wrap(l2, 'osw', 54, W - 120)):
            blit(fr, text_spr(ln, 'osw', 54, (235, 64, 52), 600), W // 2, H // 2 + 110 + i * 66, a, 'ct')
        blit(fr, text_spr('A SIMULATION · NOT REAL EVENTS', 'mono', 22, (150, 158, 172), 500), W // 2, H // 2 + 280, a, 'ct')
    else:
        m = LN[sc['id']]['meta']
        blit(fr, text_spr(f"CHAPTER {m['num']}", 'mono', 30, (150, 158, 172), 500, track=4), W // 2, H // 2 - 130, a, 'ct')
        blit(fr, text_spr(m['title'], 'osw', 120 if V else 130, (255, 255, 255), 700, track=4), W // 2, H // 2 - 80, a, 'ct')
        blit(fr, text_spr(m['when'], 'mono', 34, (235, 64, 52), 500), W // 2, H // 2 + 100, a, 'ct')
        rect(fr, W // 2 - 60, H // 2 + 160, W // 2 + 60, H // 2 + 164, (235, 64, 52), a)
    glitch(fr, t, sc['t0'], 0.3)
    return fr


# ------------------------------------------------------------------ TikTok parts
PARTS = {
    1: (0.0, S('ch2') - 0.3, 'A NUCLEAR WEAPON JUST EXPLODED OVER THE BLACK SEA'),
    2: (S('n6') - 0.2, S('ch3') - 0.3, '2027: THE GUNS GO QUIET. RUSSIA REBUILDS.'),
    3: (S('n14') - 0.2, S('ch5') - 0.3, 'A DRONE JUST HIT A SHIP INSIDE NATO WATERS'),
    4: (S('n21') - 0.2, S('ch7') - 0.3, 'ROMANIAN TROOPS ARE CROSSING THE PRUT'),
    5: (S('n27') - 0.2, S('ch9') - 0.3, 'RUSSIA IS CLOSING THE SUWAŁKI GAP'),
    6: (S('n34') - 0.2, TOTAL, '3:12 A.M. A NUCLEAR WARHEAD OVER NATO SHIPS'),
}


def part_overlay(fr, t):
    if not PART: return
    t0, t1, hook = PARTS[PART]
    y = 64 if V else 140
    if V:
        pill(fr, f'EUROPA 2031 · PART {PART}/6', W // 2, y, 30, (255, 255, 255), (150, 20, 20), 1, 'cm')
    if PART > 1 and t < t0 + 2.8:
        a = 1 - fade_in(t, t0 + 2.3, 0.5)
        rect(fr, 0, int(H * 0.36), W, int(H * 0.36) + (330 if V else 250), (3, 5, 10), 0.75 * a)
        for i, ln in enumerate(wrap(hook, 'osw', 84 if V else 76, W - 120)[:3]):
            blit(fr, text_spr(ln, 'osw', 84 if V else 76, (255, 255, 255), 700, stroke=3), W // 2,
                 int(H * 0.36) + 30 + i * 98, a, 'ct')
    if PART < 6 and t > t1 - 2.4:
        a = fade_in(t, t1 - 2.4, 0.3)
        rect(fr, 0, int(H * 0.40), W, int(H * 0.40) + 260, (3, 5, 10), 0.82 * a)
        blit(fr, text_spr(f'PART {PART + 1}', 'osw', 130, (235, 64, 52), 700), W // 2, int(H * 0.40) + 20, a, 'ct')
        blit(fr, text_spr('IS ON MY PROFILE', 'osw', 60, (255, 255, 255), 600), W // 2, int(H * 0.40) + 170, a, 'ct')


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
