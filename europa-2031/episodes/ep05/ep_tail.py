
# ================================================================== EPISODE 5 · THE ISTANBUL ARMISTICE
def fmt(n): return f"{int(round(n)):,}"

def W_(line, key, frac=0.5, nth=1):
    return word_at(line, key, frac, nth)


T_SIGN0 = W_('c0a', 'sign', 0.3)
T_PLANES = S('n4') + 0.4
T_SIXW = W_('n5', 'weeks', 0.3)
T_GRAIN = W_('n7', 'July', 0.3)
T_TALKS25 = W_('n8', 'May', 0.3)
T_F35 = W_('n12', 'July', 0.3)
T_GR = W_('n13b', 'Greece', 0.3)
T_YES = W_('n14', 'yes', 0.3)
T_HOSP = W_('n23', 'hospital', 0.3)
T_BAGS = W_('n23', 'bags', 0.3)
T_KOREA = W_('n26', 'Korea', 0.3)
T_SIGN = W_('n30', 'signatures', 0.3)
T_MID = W_('n32', 'midnight', 0.4, 1)
T_DECL = S('ro1')

ESC = {1: 'TENSION', 2: 'CRISIS', 3: 'REGIONAL WAR', 4: 'BLOC WAR', 5: 'NUCLEAR WAR'}
EVENTS = [
    (0.0, dict(date='15 APR 2031', day=41, clock='12:00', dead=37600, ref=3100000, nuc=2, war=35, esc=5), False),
    (S('ch1'), dict(date='18 MAR 2031', day=13, clock='14:00', dead=13370, ref=1550000), False),
    (S('ch2'), dict(date='20 MAR 2031', day=15, clock='10:00', dead=14900, ref=1800000), True),
    (S('ch3'), dict(date='23 MAR 2031', day=18, clock='09:00', dead=17600, ref=2050000), True),
    (S('n15'), dict(date='25 MAR 2031', day=20, clock='06:00', dead=19800, ref=2200000), True),
    (S('n17'), dict(date='29 MAR 2031', day=24, clock='19:00', dead=23400, ref=2450000), True),
    (S('n18'), dict(date='06 APR 2031', day=32, clock='08:00', dead=31000, ref=2750000), True),
    (S('n19'), dict(date='09 APR 2031', day=35, clock='12:00', dead=33500, ref=3000000), True),
    (S('ch5'), dict(date='10 APR 2031', day=36, clock='10:00', dead=34200), True),
    (S('n23'), dict(date='12 APR 2031', day=38, clock='15:00', dead=34700), True),
    (S('ch6'), dict(date='14 APR 2031', day=40, clock='04:00', dead=36900, ref=3100000), True),
    (S('ch7'), dict(date='15 APR 2031', day=41, clock='12:00', dead=37600), True),
    (S('n32'), dict(clock='23:59', dead=37811), True),
    (T_MID, dict(date='16 APR 2031', day=42, clock='00:00', esc=2), False),
    (S('ch8'), dict(dead=38000), True),
    (S('ch9'), dict(date='19 APR 2031', day=45, clock='11:00'), False),
]


def status_pill(fr, t, s):
    sc = next((o for o in SCENES if o['t0'] <= t < o['t1']), None)
    if sc is None or sc.get('card'): return
    sid = sc['id']
    if sid in ('table', 'terms'):
        txt, fg, bg = f"ISTANBUL TALKS · DAY {s['day'] - 35}", (20, 10, 0), (240, 170, 70)
        if sid == 'table' and T_BAGS <= t < S('n24') + 1.5:
            txt, fg, bg = 'ISTANBUL TALKS · ABOUT TO COLLAPSE', (255, 255, 255), (150, 20, 20)
    elif sid == 'day41' or sid == 'open':
        if sid == 'day41' and t >= T_MID:
            txt, fg, bg = 'CEASEFIRE IN FORCE', (10, 20, 10), (110, 220, 140)
        else:
            if sid == 'open':
                rem = 12 * 60
            else:
                u = min(1, max(0, (t - T_SIGN) / max(T_MID - T_SIGN, 1)))
                rem = int(round(12 * 60 * (1 - u)))
            txt, fg, bg = f'CEASEFIRE IN {rem // 60:02d}:{rem % 60:02d}', (255, 255, 255), (150, 20, 20)
    elif sid in ('bill', 'declaration', 'taboo'):
        txt, fg, bg = 'ARMISTICE IN FORCE', (10, 20, 10), (110, 220, 140)
    else:
        return
    x, y = (W // 2, 455) if V else (W - 30, 150)
    pill(fr, txt, x, y, 26 if V else 22, fg, bg, 1, 'cm' if V else 'rm')


def draw_hud(fr, t):
    if os.environ.get('NOHUD'): return
    s = hud_state(t)
    blink = (s['esc'] >= 4) and int(t * 2) % 2 == 0
    spr = hud_sprite(s['date'], s['day'], s.get('clock', ''), int(s['dead']), int(s['ref']), int(round(s['nuc'])),
                     int(round(s['war'])), s['esc'], blink)
    if V:
        blit(fr, spr, 40, 150)
    else:
        blit(fr, spr, 0, 0)
        blit(fr, text_spr('SIMULATION · NOT REAL', 'mono', 18, (240, 170, 70), 500), W - 30, 112, 1, 'rt')
    status_pill(fr, t, s)


# ------------------------------------------------------------------ places
DOLMA = (29.0005, 41.0391); ISTANBUL = (28.98, 41.01); ANKARA = (32.85, 39.93); RAMSTEIN = (7.60, 49.44)
RZESZOW = (22.02, 50.11); DOVER = (-75.47, 39.13); ODESA = (30.73, 46.48); CONST = (28.65, 44.17); VILNIUS = (25.28, 54.69)
CORRIDOR = (23.12, 54.14); BXL = (4.35, 50.85); MOSCOW = (37.62, 55.75); ATHENS = (23.73, 37.98); NICOSIA = (33.38, 35.17)
WASH = (-77.04, 38.90); TASK = (31.35, 43.45); BURST = (23.95, 55.25); CHISINAU = (28.86, 47.01)
ALL = list(COUNTRIES.keys())
NINE = [('ro', 'ROU'), ('pl', 'POL'), ('lt', 'LTU'), ('lv', 'LVA'), ('ee', 'EST'), ('fi', 'FIN'), ('se', 'SWE'), ('dk', 'DNK'), ('de', 'DEU')]


def kmv(h, v): return v if V else h


SCENES = [
    dict(id='open', t0=0.0, t1=S('title'), a=cam(29.0, 41.045, kmv(80, 95)), b=cam(29.05, 41.10, kmv(260, 300)),
         poi=(29.0005, 41.0391, 25)),
    dict(id='title', t0=S('title'), t1=S('ch1'), card=True),
]
_CH = [('ch1', 'n1', 'airlift', cam(-35.0, 47.0, kmv(7200, 7600)), cam(14.0, 50.0, kmv(1900, 2100)), (7.60, 49.44, 60)),
       ('ch2', 'n6', 'call', cam(32.85, 39.93, kmv(650, 750)), cam(31.0, 43.2, kmv(1400, 1600)), (32.85, 39.93, 60)),
       ('ch3', 'n10', 'price', cam(30.0, 39.5, kmv(1500, 1700)), cam(20.0, 43.0, kmv(2800, 3100)), (32.85, 39.93, 80)),
       ('ch4', 'n15', 'weeks', cam(23.2, 53.6, kmv(900, 1000)), cam(27.5, 47.0, kmv(1700, 1900)), (23.12, 54.14, 50)),
       ('ch5', 'n20', 'table', cam(29.0, 41.04, kmv(160, 180)), cam(29.0, 41.05, kmv(80, 90)), (29.0005, 41.0391, 40)),
       ('ch6', 'n25', 'terms', cam(27.0, 48.5, kmv(2500, 2800)), cam(27.0, 47.0, kmv(2000, 2200)), (23.12, 54.14, 70)),
       ('ch7', 'n30', 'day41', cam(23.1, 54.12, kmv(260, 300)), cam(26.0, 49.0, kmv(1800, 2000)), (29.0005, 41.0391, 25)),
       ('ch8', 'n34', 'bill', cam(22.0, 50.0, kmv(3200, 3500)), cam(25.0, 48.0, kmv(2600, 2900)), (28.65, 44.17, 120)),
       ('ch9', 'n38', 'declaration', cam(28.66, 44.17, kmv(140, 160)), cam(28.65, 44.17, kmv(70, 80)), (28.66, 44.17, 40)),
       ('ch10', 'n43', 'taboo', cam(45.0, 40.0, kmv(9000, 9500)), cam(25.0, 48.0, kmv(4000, 4400)), (23.95, 55.25, 200))]
for k, (ch, first, sid, a, b, poi) in enumerate(_CH):
    nxt = _CH[k + 1][0] if k + 1 < len(_CH) else None
    SCENES.append(dict(id=ch, t0=S(ch), t1=S(first), card=True))
    SCENES.append(dict(id=sid, t0=S(first), t1=S(nxt) if nxt else TOTAL + 1, a=a, b=b, poi=poi))


def blackout(c, t, sid):
    """Lithuania and Constanța dark until power returns (day 24 / day 22)."""
    m = np.ones((H, W), np.float32)
    q = 8
    D = np.zeros((H // q, W // q), np.float32)
    lt = 0.9 if sid in ('airlift', 'call', 'price') else (0.9 * (1 - fade_in(t, S('n17') + 3, 3.0)) if sid == 'weeks' else 0.0)
    cs = 0.9 if sid in ('airlift', 'call', 'price') else (0.9 * (1 - fade_in(t, S('n18') + 3, 3.0)) if sid == 'weeks' else 0.0)
    if lt > 0.01:
        D = np.maximum(D, poly_mask({'LTU'}, c, q) * lt)
    if cs > 0.01:
        x, y = scr(*CONST, c)
        r = 125 * km_px(CONST[1], c) / q
        if -r < x / q < W / q + r and -r < y / q < H / q + r:
            mk = np.zeros_like(D); cv2.circle(mk, (int(x / q), int(y / q)), max(1, int(r)), float(cs), -1, cv2.LINE_AA)
            D = np.maximum(D, cv2.GaussianBlur(mk, (0, 0), max(0.6, r * 0.2)))
    if D.max() <= 0: return m
    return 1 - 0.97 * cv2.resize(D, (W, H), interpolation=cv2.INTER_LINEAR)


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


def fire(fr, glow, x, y, t, size):
    fl = 0.75 + 0.25 * math.sin(t * 23) * math.sin(t * 7.3)
    cv2.circle(glow, (int(x), int(y)), int(size * 2.4 * fl), (255, 120, 30), -1, cv2.LINE_AA)
    cv2.circle(fr, (int(x), int(y)), int(size * 0.5), (255, 200, 120), -1, cv2.LINE_AA)


def on_screen(x, y, m=0):
    return -m <= x < W + m and -m <= y < H + m


def x_mark(fr, x, y, r, col=(235, 64, 52), w=4):
    cv2.line(fr, (int(x - r), int(y - r)), (int(x + r), int(y + r)), col, w, cv2.LINE_AA)
    cv2.line(fr, (int(x - r), int(y + r)), (int(x + r), int(y - r)), col, w, cv2.LINE_AA)


def plane_icon(fr, glow, x, y, ang, col=(250, 220, 90), s=None):
    s = s or (14 if V else 12)
    ca, sa = math.cos(ang), math.sin(ang)
    body = [(x + s * ca, y + s * sa), (x - s * ca, y - s * sa)]
    wing = [(x - 0.1 * s * ca - s * 0.9 * sa, y - 0.1 * s * sa + s * 0.9 * ca), (x - 0.1 * s * ca + s * 0.9 * sa, y - 0.1 * s * sa - s * 0.9 * ca)]
    cv2.line(fr, tuple(map(int, body[0])), tuple(map(int, body[1])), col, 3, cv2.LINE_AA)
    cv2.line(fr, tuple(map(int, wing[0])), tuple(map(int, wing[1])), col, 3, cv2.LINE_AA)
    cv2.circle(glow, (int(x), int(y)), 6, col, -1, cv2.LINE_AA)


# ------------------------------------------------------------------ frame
def render(t):
    sc = next((s for s in SCENES if s['t0'] <= t < s['t1']), SCENES[-1])
    if sc.get('card'):
        return render_card(t, sc)
    sid = sc['id']
    c = shot_cam(sc, t)
    base, lights = scene_map(sc).render(c)
    fr = base.copy()
    draw_rivers(fr, c)
    fills = []
    if sid in ('call', 'price', 'table', 'open'):
        fills += [({'TUR'}, ORANGE, 0.18)]
    if sid == 'price':
        fills += [({'GRC', 'CYP'}, BLUE, 0.22 * fade_in(t, T_GR, 0.8))]
    if sid in ('terms', 'day41', 'bill', 'weeks'):
        fills += [(RED, REDC, 0.18), (NATO, BLUE, 0.10)]
    if sid == 'declaration' or sid == 'taboo':
        fills += [({iso for _, iso in NINE}, BLUE, 0.26 * (fade_in(t, S('n39'), 1.0) if sid == 'declaration' else 1)), (RED, REDC, 0.16)]
    for isos, col, a in fills:
        if a <= 0: continue
        ps = scr_polys(isos, c)
        if not ps: continue
        ov = fr.copy(); cv2.fillPoly(ov, ps, col, cv2.LINE_AA)
        cv2.addWeighted(ov, a, fr, 1 - a, 0, fr)
    L = lights.astype(np.float32) * (1 / 120.0) * blackout(c, t, sid)[..., None]
    if sid in ('open', 'table', 'declaration'):
        L *= 0.28                       # city close-ups: the lights layer blows out at this zoom
    f = fr.astype(np.float32) / 255 + L
    fr = (np.clip(f, 0, 1) * 255).astype(np.uint8)
    cv2.polylines(fr, scr_polys(ALL, c), True, BORDER, 1, cv2.LINE_AA)
    glow = np.zeros_like(fr)
    scene_fx(fr, glow, sid, t, c)
    fr = cv2.add(fr, cv2.GaussianBlur(glow, (0, 0), 9 if V else 8))
    fr = rotate(fr, scene_angle(sc, t))
    dim = 0.0
    if sid == 'price': dim = 0.5 * fade_in(t, S('n10') + 0.3, 0.6) * (1 - fade_in(t, S('n13'), 0.6))
    if sid == 'table': dim = 0.45 * fade_in(t, S('n22') - 0.2, 0.6)
    if sid == 'declaration': dim = 0.45 * fade_in(t, S('n40'), 0.6) * (1 - fade_in(t, S('n42'), 0.6))
    if dim > 0: fr = (fr.astype(np.float32) * (1 - dim)).astype(np.uint8)
    fr = (fr.astype(np.float32) * VIG).astype(np.uint8)
    overlays(fr, t, sid, c)
    return fr


AIR_ROUTES = [(DOVER, RAMSTEIN), ((-71.0, 42.3), RZESZOW), ((-77.3, 34.9), RAMSTEIN), (DOVER, RZESZOW)]
GRAIN = [(30.73, 46.48), (30.9, 45.6), (30.2, 44.2), (29.6, 42.6), (29.05, 41.2)]
MD_FRONT = [(29.25, 48.25), (29.15, 47.6), (29.45, 47.0), (29.75, 46.65), (30.10, 46.40)]
ODESA_RING = [(30.40, 46.75), (30.95, 46.85), (31.30, 46.60), (31.10, 46.30)]
CORR_PATH = [(22.55, 53.88), (22.98, 54.05), (23.30, 54.18), (23.75, 54.30)]
BSEA = [(28.2, 43.6), (28.1, 42.2), (29.5, 41.3), (33.0, 41.7), (36.5, 41.3), (41.5, 41.6), (41.0, 43.0), (37.5, 44.7),
        (35.0, 44.6), (33.5, 44.4), (32.5, 45.5), (31.0, 46.3), (29.8, 45.4), (28.7, 44.4)]


def corridor(fr, c, a):
    if a <= 0: return
    q = np.array([scr(lo, la, c) for lo, la in CORR_PATH], np.int32)
    w = max(4, int(8 * km_px(54.1, c)))
    ov = fr.copy(); cv2.polylines(ov, [q], False, (90, 160, 255), w, cv2.LINE_AA)
    cv2.addWeighted(ov, 0.35 * a, fr, 1 - 0.35 * a, 0, fr)
    dashed(fr, [tuple(p) for p in q], (180, 215, 255), 2, 14)


def front_flurry(fr, glow, t, c, pts, n=6, seed=0):
    for k in range(n):
        ph = (t * 0.8 + k / n + seed * 0.13) % 1
        u = ((k * 0.37 + seed * 0.21 + int(t * 0.8 + k / n) * 0.29) % 1)
        lo, la = path_pt(pts, u)
        x, y = scr(lo, la, c)
        if on_screen(x, y): draw_blast(fr, glow, x, y, ph * 1.4, 9)


def scene_fx(fr, glow, sid, t, c):
    if sid == 'open':
        x, y = scr(*DOLMA, c); pin(fr, x, y, 'DOLMABAHÇE PALACE', P, 'r', color=(240, 170, 70))
        if t >= T_SIGN0:
            pill(fr, 'ARMISTICE SIGNED · 12:04', W // 2, int(H * (0.62 if V else 0.72)), P + 2, (10, 20, 10), (110, 220, 140), fade_in(t, T_SIGN0, 0.4), 'cm')
    if sid == 'airlift':
        for nm, p in (('RAMSTEIN', RAMSTEIN), ('RZESZÓW', RZESZOW), ('WASHINGTON', WASH)):
            x, y = scr(*p, c)
            if on_screen(x, y): pin(fr, x, y, nm, P - 2, 'r', color=(60, 130, 245))
        if t >= T_PLANES:
            for k in range(14):
                a, b = AIR_ROUTES[k % len(AIR_ROUTES)]
                u = ((t - T_PLANES) * 0.09 + k / 14) % 1
                lo = a[0] + (b[0] - a[0]) * u; la = a[1] + (b[1] - a[1]) * u + 6 * math.sin(math.pi * u)
                x, y = scr(lo, la, c)
                x2, y2 = scr(lo + (b[0] - a[0]) * 0.01, la + (b[1] - a[1]) * 0.01, c)
                if on_screen(x, y): plane_icon(fr, glow, x, y, math.atan2(y2 - y, x2 - x))
            for a, b in AIR_ROUTES[:2]:
                pts = [scr(a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u + 6 * math.sin(math.pi * u), c) for u in np.linspace(0, 1, 40)]
                dashed(fr, pts, (250, 220, 90), 1, 10)
    if sid == 'call':
        for nm, p in (('ANKARA', ANKARA), ('ISTANBUL', ISTANBUL), ('ODESA', ODESA)):
            x, y = scr(*p, c)
            if on_screen(x, y): pin(fr, x, y, nm, P - 2, 'r', color=(240, 170, 70) if nm != 'ODESA' else (60, 130, 245))
        if T_GRAIN <= t:
            k = ease((t - T_GRAIN) / 2.0)
            pts = [scr(*path_pt(GRAIN, u * k), c) for u in np.linspace(0, 1, 40)]
            dashed(fr, pts, (110, 220, 140), 3, 12)
            x, y = scr(30.9, 44.0, c)
            if on_screen(x, y): pill(fr, 'GRAIN CORRIDOR · 2022 · REAL', x, y, P - 4, (10, 20, 10), (110, 220, 140), fade_in(t, T_GRAIN + 0.6, 0.4), 'cm')
        if t >= S('n9'):
            for p in ((29.05, 41.2), (26.40, 40.20)):
                x, y = scr(*p, c)
                cv2.circle(fr, (int(x), int(y)), 14, (240, 170, 70), 3, cv2.LINE_AA)
                cv2.circle(glow, (int(x), int(y)), 18, (240, 170, 70), -1, cv2.LINE_AA)
    if sid == 'price':
        for nm, p in (('ANKARA', ANKARA), ('BRUSSELS', BXL), ('ATHENS', ATHENS), ('NICOSIA', NICOSIA)):
            x, y = scr(*p, c)
            if on_screen(x, y): pin(fr, x, y, nm, P - 4, 'r', color=(240, 170, 70) if nm == 'ANKARA' else (60, 130, 245))
    if sid == 'weeks':
        corridor(fr, c, 1.0)
        x, y = scr(*CORRIDOR, c)
        if on_screen(x, y): pin(fr, x, y, 'CORRIDOR · LENA', P - 4, 'l', color=(240, 170, 70))
        if S('n16b') <= t < S('n17'):
            front_flurry(fr, glow, t, c, CORR_PATH, 5, 1)
        x, y = scr(*VILNIUS, c)
        if on_screen(x, y): pin(fr, x, y, 'VILNIUS · RŪTA', P - 4, 'r', color=(60, 130, 245))
        for nm, p in (('ODESA · UNDER SIEGE', ODESA), ('CONSTANȚA · MIHAI', CONST)):
            x, y = scr(*p, c)
            if on_screen(x, y): pin(fr, x, y, nm, P - 4, 'r', color=(240, 170, 70))
        if t >= S('n18'):
            front_flurry(fr, glow, t, c, ODESA_RING, 4, 2)
            draw_line_geo(fr, ODESA_RING, c, (215, 60, 50), 3)
    if sid == 'table':
        x, y = scr(*DOLMA, c); pin(fr, x, y, 'DOLMABAHÇE PALACE', P, 'r', color=(240, 170, 70))
    if sid == 'terms':
        corridor(fr, c, fade_in(t, S('n27'), 0.6))
        if t >= W_('n27', 'observers', 0.2):
            for k, u in enumerate((0.2, 0.5, 0.8)):
                lo, la = path_pt(CORR_PATH, u)
                x, y = scr(lo, la + 0.08, c)
                cv2.circle(fr, (int(x), int(y)), 7, (230, 230, 240), -1, cv2.LINE_AA)
            x, y = scr(23.4, 54.6, c)
            if on_screen(x, y, 50): pill(fr, 'NEUTRAL OBSERVERS', x, y, P - 6, (20, 20, 30), (230, 232, 236), fade_in(t, W_('n27', 'observers', 0.3), 0.3), 'cm')
        if t >= S('n27'):
            dashed(fr, [scr(*p, c) for p in MD_FRONT], (235, 64, 52), 4, 14)
            dashed(fr, [scr(*p, c) for p in ODESA_RING], (235, 64, 52), 4, 14)
            x, y = scr(28.7, 48.4, c)
            if on_screen(x, y): pill(fr, 'LINES FROZEN', x, y, P - 4, (255, 255, 255), (150, 20, 20), fade_in(t, S('n27') + 0.6, 0.4), 'cm')
        if t >= S('n28'):
            k = fade_in(t, S('n28'), 0.8)
            pts = np.array([scr(*p, c) for p in BSEA], np.int32)
            ov = fr.copy(); cv2.fillPoly(ov, [pts], (40, 90, 200), cv2.LINE_AA)
            cv2.addWeighted(ov, 0.18 * k, fr, 1 - 0.18 * k, 0, fr)
            dashed(fr, [tuple(p) for p in pts] + [tuple(pts[0])], (120, 170, 255), 2, 12)
            x, y = scr(34.0, 43.3, c)
            pill(fr, 'NO WARSHIPS · ONE YEAR', x, y, P - 2, (255, 255, 255), (30, 70, 170), k, 'cm')
        if t >= S('n28b'):
            x, y = scr(*ODESA, c)
            pin(fr, x, y, 'ODESA · NOT TAKEN', P - 4, 'r', color=(60, 130, 245), alpha=fade_in(t, S('n28b'), 0.3))
            x, y = scr(*CHISINAU, c)
            pin(fr, x, y, 'MOLDOVA · RUSSIAN TROOPS STAY', P - 4, 'l', color=(240, 170, 70), alpha=fade_in(t, W_('n28b', 'Moldova', 0.3), 0.3))
    if sid == 'day41':
        corridor(fr, c, 1.0)
        x, y = scr(*CORRIDOR, c)
        if on_screen(x, y): pin(fr, x, y, 'CORRIDOR · LENA', P - 4, 'l', color=(240, 170, 70))
        x, y = scr(*CONST, c)
        if on_screen(x, y): pin(fr, x, y, 'CONSTANȚA · MIHAI', P - 4, 'r', color=(60, 130, 245))
        if S('n31') <= t < T_MID:
            front_flurry(fr, glow, t * 1.6, c, CORR_PATH, 7, 3)
            front_flurry(fr, glow, t * 1.6, c, MD_FRONT, 6, 4)
            front_flurry(fr, glow, t * 1.6, c, ODESA_RING, 4, 5)
        if t >= S('n33'):
            x, y = scr(*CONST, c)
            for i in range(3):
                ph = ((t - S('n33')) * 0.7 + i / 3) % 1
                cv2.circle(fr, (int(x), int(y)), int(10 + 70 * ph), (110, 220, 140), max(1, int(3 * (1 - ph))), cv2.LINE_AA)
    if sid == 'bill':
        for p, nm in ((TASK, 'NUCLEAR · 14 MAR'), (BURST, 'NUCLEAR · 15 MAR')):
            x, y = scr(*p, c)
            if on_screen(x, y):
                for i in range(3):
                    ph = ((t * 0.5) + i / 3) % 1
                    cv2.circle(fr, (int(x), int(y)), int(8 + 60 * ph), (255, 205, 70), max(1, int(3 * (1 - ph))), cv2.LINE_AA)
                pin(fr, x, y, nm, P - 4, 'r', color=(255, 205, 70), alpha=fade_in(t, S('n36'), 0.4))
    if sid == 'declaration':
        x, y = scr(*CONST, c); pin(fr, x, y, 'CONSTANȚA PORT', P, 'r', color=(60, 130, 245))
        x, y = scr(28.69, 44.155, c)
        if on_screen(x, y) and t >= S('n42'):
            pin(fr, x, y, 'THE BREAKWATER · MIHAI', P - 4, 'l', color=(240, 170, 70), alpha=fade_in(t, S('n42'), 0.4))
    if sid == 'taboo':
        for p, nm in ((TASK, 'BLACK SEA · 14 MAR 2031'), (BURST, 'LITHUANIA · 15 MAR 2031')):
            x, y = scr(*p, c)
            if on_screen(x, y):
                cv2.circle(glow, (int(x), int(y)), 16, (255, 205, 70), -1, cv2.LINE_AA)
                cv2.circle(fr, (int(x), int(y)), 6, (255, 240, 200), -1, cv2.LINE_AA)
                pin(fr, x, y, nm, P - 4, 'r', color=(255, 205, 70), alpha=fade_in(t, W_('n44', 'two', 0.2), 0.4))


NOTE_GRAIN = [(T_GRAIN, 'NEWS ALERT · REAL', '22 JUL 2022', 'Black Sea Grain Initiative signed in Istanbul',
               'Turkey and the UN broker grain exports in wartime. Russia quits in July 2023.', (110, 220, 140))]
NOTE_TALKS = [(T_TALKS25, 'NEWS ALERT · REAL', '16 MAY 2025', 'Russia and Ukraine talk in Istanbul',
               'First direct talks in three years. A 1,000-for-1,000 prisoner swap is agreed.', (110, 220, 140))]
NOTE_F35 = [(T_F35, 'NEWS ALERT · REAL', '17 JUL 2019', 'US removes Turkey from the F-35 programme',
             'The reason: Ankara bought Russia\'s S-400 air defence system.', (110, 220, 140))]
NOTE_HOSP = [(T_HOSP, 'NEWS ALERT · SIMULATION', '12 APR 2031', 'Odesa: drone hits a hospital',
              'NATO delegation threatens to leave the Istanbul talks.', (235, 64, 52))]
NOTE_KOREA = [(T_KOREA, 'HISTORY · REAL', '27 JUL 1953', 'Korean War Armistice signed',
               'The fighting stops. No peace treaty has been signed since.', (110, 220, 140))]

LIST = ['1 · NEW EU TRADE DEAL', '2 · VISA-FREE TRAVEL FOR TURKS', '3 · BACK INTO THE F-35 PROGRAMME']
POLL = [('1', 'YES', 'Peace first', (110, 220, 140)),
        ('2', 'NO', 'Russia got away with it', (235, 64, 52)),
        ('3', 'EUROPE', 'Now needs its own bomb', (90, 160, 255))]


def paper(fr, x, y, w, h, a):
    rect(fr, x + 14, y + 14, x + w + 14, y + h + 14, (0, 0, 0), 0.5 * a)
    rect(fr, x, y, x + w, y + h, (236, 232, 222), a)


def turkey_list(fr, t):
    t0 = S('n10') + 0.3
    if t < t0 or t > S('n13') + 0.2: return
    a = fade_in(t, t0, 0.5) * (1 - fade_in(t, S('n13'), 0.4))
    w, h = (940, 620) if V else (900, 480)
    x, y = (W - w) // 2, (560 if V else 220)
    paper(fr, x, y, w, h, a)
    ink = (30, 30, 34)
    blit(fr, text_spr('ANKARA · CONDITIONS FOR MEDIATION', 'mono', 24, ink, 500), x + 44, y + 40, a)
    marks = [W_('n11', 'One', 0.1), W_('n11', 'Two', 0.1), W_('n11', 'Three', 0.1)]
    for i, it in enumerate(LIST):
        k = fade_in(t, marks[i], 0.3)
        blit(fr, text_spr(it, 'mont', 34 if V else 32, ink, 800), x + 50, y + 120 + i * (110 if V else 95), a * k)
    if t >= T_F35:
        yy = y + 120 + 2 * (110 if V else 95)
        rect(fr, x + 36, yy - 10, x + w - 36, yy + 56, (255, 226, 120), 0.5 * a)


def rooms(fr, t):
    t0 = S('n22') - 0.2
    if t < t0 or t > S('ch6'): return
    a = fade_in(t, t0, 0.5)
    bw, bh = (420, 300) if V else (460, 300)
    y = 960 if V else 300
    xl, xr = (60, W - 60 - bw)
    for x, lab, col in ((xl, 'RUSSIA', (215, 38, 32)), (xr, 'NATO', (45, 105, 225))):
        rect(fr, x, y, x + bw, y + bh, (14, 18, 28), 0.92 * a)
        rect(fr, x, y, x + bw, y + 8, col, a)
        blit(fr, text_spr(lab, 'osw', 54, (255, 255, 255), 700), x + bw // 2, y + 40, a, 'ct')
        blit(fr, text_spr('ROOM ' + ('A' if lab == 'RUSSIA' else 'B'), 'mono', 22, (150, 158, 172), 500), x + bw // 2, y + 120, a, 'ct')
    # the Turkish diplomat carrying notes between the rooms
    u = 0.5 - 0.5 * math.cos((t - t0) * 1.4)
    px = xl + bw + 20 + (xr - xl - bw - 40) * u
    py = y + bh // 2 + 40
    cv2.circle(fr, (int(px), int(py)), 16, (235, 125, 35), -1, cv2.LINE_AA)
    rect(fr, px - 12, py - 46, px + 12, py - 22, (236, 232, 222), a)
    blit(fr, text_spr('TURKISH MEDIATORS', 'mono', 20, (240, 170, 70), 500), W // 2, y + bh + 30, a, 'ct')
    if T_BAGS <= t < S('ch6'):
        pill(fr, 'PACKING UP', xr + bw // 2, y + bh - 50, 30, (255, 255, 255), (150, 20, 20), fade_in(t, T_BAGS, 0.3) * (1 - fade_in(t, S('n24') + 1.2, 0.3)), 'cm')
    if t >= S('n24'):
        pill(fr, '12 MORE HOURS', W // 2, y - 50, 34, (20, 10, 0), (240, 170, 70), fade_in(t, S('n24') + 0.3, 0.3), 'cm')


def declaration_doc(fr, t):
    t0 = S('n40') - 0.2
    if t < t0 or t > S('n42') + 0.2: return
    a = fade_in(t, t0, 0.5) * (1 - fade_in(t, S('n42'), 0.4))
    w, h = (960, 760) if V else (1040, 600)
    x, y = (W - w) // 2, (540 if V else 190)
    paper(fr, x, y, w, h, a)
    ink, grey = (30, 30, 34), (90, 90, 96)
    blit(fr, text_spr('THE CONSTANȚA DECLARATION', 'osw', 48, ink, 700), x + w // 2, y + 36, a, 'ct')
    blit(fr, text_spr('19 APRIL 2031 · SIMULATION', 'mono', 20, grey, 500), x + w // 2, y + 104, a, 'ct')
    fw = 64 if V else 70
    x0 = x + (w - len(NINE) * (fw + 30)) // 2 + 15
    for i, (fl, _) in enumerate(NINE):
        blit(fr, flag(fl, 40), x0 + i * (fw + 30), y + 150, a)
    k = fade_in(t, S('ro1'), 0.4)
    blit(fr, text_spr('ARTICLE 1', 'mono', 24, grey, 500), x + 60, y + 240, a * k)
    for i, ln in enumerate(wrap('Europe will never again leave its defence in someone else\'s hands.', 'mont', 38, w - 120)):
        blit(fr, text_spr(ln, 'mont', 38, ink, 800), x + 60, y + 285 + i * 50, a * k)
    if t >= S('n41'):
        k2 = fade_in(t, S('n41'), 0.3)
        fx, fy = x + w - 220, y + h - 110
        blit(fr, flag('fr', 50), fx, fy, a * k2 * 0.5)
        blit(fr, text_spr('ABSENT', 'osw', 34, (150, 20, 20), 700), fx + 90, fy + 4, a * k2)


def overlays(fr, t, sid, c):
    wall = any(S(ids[0]) - 0.35 <= t <= E(ids[-1]) + 0.35 for ids in GRIDS.values())
    if sid == 'open':
        big_title(fr, 'DAY 41', 'THE GUNS GO QUIET', fade_in(t, S('c0b'), 0.5) * (1 - fade_in(t, S('c0d'), 0.4)))
    if sid == 'airlift':
        army_panel(fr, t, 'INTERCEPTOR STOCK · EUROPE', [('us', 'US CARGO FLIGHTS', 0, 324, T_PLANES, S('n5'), (250, 220, 90), ''),
                                                         ('eu', 'DAYS OF AIR DEFENCE LEFT', 6, 42, T_SIXW - 0.6, T_SIXW + 0.8, (110, 220, 140), '')],
                   T_PLANES - 0.2, S('ch2') - 0.3, note='SIMULATED')
    if sid == 'call':
        notif_stack(fr, t, NOTE_GRAIN, T_TALKS25 - 0.3)
        notif_stack(fr, t, NOTE_TALKS, S('n9') - 0.2)
    if sid == 'price':
        turkey_list(fr, t)
        notif_stack(fr, t, NOTE_F35, S('n13') - 0.2) if not V else None
    if sid == 'table':
        notif_stack(fr, t, NOTE_HOSP, S('n24') - 0.2)
        rooms(fr, t)
    if sid == 'terms':
        notif_stack(fr, t, NOTE_KOREA, S('n27') - 0.2)
    if sid == 'day41':
        if t >= T_MID:
            big_title(fr, 'MIDNIGHT', 'SILENCE', fade_in(t, T_MID, 0.4) * (1 - fade_in(t, S('n33') + 1.0, 0.4)), 1100 if V else 640)
    if sid == 'bill':
        army_panel(fr, t, 'THE BILL · 41 DAYS', [(None, 'DEAD', 0, 38000, S('n35') + 0.3, S('n35') + 2.0, (255, 255, 255), ''),
                                                 (None, 'DRIVEN FROM HOME', 0, 3.1e6, W_('n35', 'three', 0.2), W_('n35', 'three', 0.2) + 1.5, (240, 170, 70), ''),
                                                 (None, 'NUCLEAR WEAPONS USED', 0, 2, S('n36'), S('n36') + 0.8, (255, 205, 70), ''),
                                                 ('eu', 'COST · BILLION EUROS', 0, 400, S('n37'), S('n37') + 1.4, (235, 64, 52), '')],
                   S('n35'), S('ch9') - 0.3, note='SIMULATED')
    if sid == 'declaration':
        declaration_doc(fr, t)
        if S('n39') <= t < S('n40') - 0.2:
            a = fade_in(t, S('n39'), 0.3) * (1 - fade_in(t, S('n40') - 0.6, 0.3))
            fw = 84
            x0 = (W - len(NINE) * (fw + 14)) // 2
            y = 640 if V else 240
            rect(fr, x0 - 20, y - 20, x0 + len(NINE) * (fw + 14) + 6, y + 80, (6, 9, 15), 0.8 * a)
            marks = ['Romania', 'Poland', 'Lithuania', 'Latvia', 'Estonia', 'Finland', 'Sweden', 'Denmark', 'Germany']
            for i, (fl, _) in enumerate(NINE):
                tk = W_('n39', marks[i], 0.1)
                if t >= tk: blit(fr, flag(fl, 52), x0 + i * (fw + 14), y, a * fade_in(t, tk, 0.2))
    if sid == 'taboo':
        if S('n44') <= t < S('n45'):
            big_title(fr, '86 YEARS', 'THEN TWO IN ONE WAR', fade_in(t, S('n44') + 0.3, 0.4) * (1 - fade_in(t, S('n45') - 0.3, 0.3)), 1100 if V else 640)
        if S('n45') <= t < S('n46'):
            big_title(fr, 'NO ONE', 'WAS PUNISHED', fade_in(t, S('n45'), 0.4) * (1 - fade_in(t, S('n46') - 0.3, 0.3)), 1100 if V else 640)
        board(fr, t, 'WAS THE ARMISTICE RIGHT? COMMENT 1, 2 OR 3', POLL, S('n46') + 0.2, S('end') + 1.4,
              act=max([i for i, (w, nth) in enumerate([('One', 1), ('Two', 1), ('Three', 1)]) if t >= W_('n46', w, 0.1, nth)], default=-1),
              accent=(240, 170, 70))
    lower_third(fr, t, 'open', 'DOLMABAHÇE PALACE · ISTANBUL', 'TR')
    for lid in ('us1', 'tr1', 'ru1', 'nato1', 'ro1', 'fr1'):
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
    if sid == 'airlift':
        items += [('US CARGO FLIGHTS', (250, 220, 90))]
    if sid in ('weeks', 'terms', 'day41'):
        items += [('NATO', BLUE), ('RUSSIA & BELARUS', REDC), ('CORRIDOR', (90, 160, 255))]
    if sid == 'call':
        items += [('TURKEY', ORANGE), ('GRAIN CORRIDOR 2022', (110, 220, 140))]
    if sid in ('declaration', 'taboo'):
        items += [('CONSTANȚA NINE', BLUE)]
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
    blit(fr, text_spr('NEXT · SEASON 2 · EPISODE 6', 'mono', 30, (240, 170, 70), 500), W // 2, y, a, 'ct')
    blit(fr, text_spr('WHO PAYS?', 'osw', 140 if V else 130, (235, 64, 52), 700), W // 2, y + 50, a, 'ct')
    blit(fr, text_spr("EUROPE'S HAMILTON MOMENT", 'osw', 54 if V else 50, (255, 255, 255), 600), W // 2, y + (250 if V else 220), a, 'ct')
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
        blit(fr, text_spr('EPISODE 5', 'mono', 34, (240, 170, 70), 500, track=4), W // 2, H // 2 - 190, a, 'ct')
        blit(fr, text_spr('EUROPA 2031', 'osw', int((170 if V else 190) * z), (255, 255, 255), 700, track=6), W // 2, H // 2 - 130, a, 'ct')
        for i, ln in enumerate(wrap('THE ISTANBUL ARMISTICE', 'osw', 64, W - 120)):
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



# ------------------------------------------------------------------ TikTok parts (numbered 25–30)
PART_OFS = 24
PARTS = {
    1: (0.0, S('n4') - 0.3, 'TWO NUKES. AND THE WAR ENDS IN A PALACE'),
    2: (S('n6') - 0.2, S('ch3') - 0.3, 'TURKEY JUST OFFERED TO END WORLD WAR III'),
    3: (S('n10') - 0.2, S('n16b') - 0.3, "TURKEY'S PRICE FOR PEACE: 3 DEMANDS"),
    4: (S('n20') - 0.2, S('ch6') - 0.3, 'ONE DRONE ALMOST KILLED THE PEACE TALKS'),
    5: (S('n30') - 0.2, S('n36') - 0.3, 'MIDNIGHT. THE GUNS STOP'),
    6: (S('n43') - 0.2, TOTAL, 'RUSSIA USED TWO NUKES. NO ONE WAS PUNISHED'),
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

