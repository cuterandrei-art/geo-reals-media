
# ================================================================== EPISODE 6 · WHO PAYS? (SEASON 2)
def fmt(n): return f"{int(round(n)):,}"

def W_(line, key, frac=0.5, nth=1):
    return word_at(line, key, frac, nth)


T_FED = W_('c0b', 'Federation', 0.3)
T_TRILLION = W_('n4', 'trillion', 0.3)
T_HAMILTON = W_('n8', 'Hamilton', 0.2)
T_POTOMAC = W_('n8b', 'Potomac', 0.3)
T_NGEU = W_('n10', 'borrow', 0.3)
T_DEBTBRAKE = W_('n13', 'March', 0.3)
T_SAFE = W_('n14', 'SAFE', 0.2)
T_HAGUE = W_('n15', 'five', 0.2)
T_BOND = S('n18') + 0.3
T_EAST = S('n22') + 0.3
T_SOUTH = S('n23') + 0.3
T_DE = S('n24') + 0.3
T_FRUG = S('n27') + 0.3
T_HUSK = S('n29') + 0.3
T_VETO = W_('n34', 'veto', 0.3)
T_SELL = W_('n36', 'sell', 0.3)
T_2011 = W_('n42', 'December', 0.3)
T_POLAND = S('n44') + 0.2

ESC = {1: 'TENSION', 2: 'CRISIS', 3: 'REGIONAL WAR', 4: 'BLOC WAR', 5: 'NUCLEAR WAR'}
EVENTS = [
    (0.0, dict(date='04 DEC 2031', day='ARMISTICE + 233 DAYS', clock='02:00', dead=38000, ref=1200000, nuc=2, war=0, esc=2), False),
    (S('ch1'), dict(date='12 MAY 2031', day='ARMISTICE + 27 DAYS', clock='10:00', ref=2600000), False),
    (S('ch4'), dict(date='16 SEP 2031', day='ARMISTICE + 154 DAYS', clock='12:00', ref=1600000), True),
    (S('ch5'), dict(date='14 OCT 2031', day='ARMISTICE + 182 DAYS', clock='18:00', ref=1450000), True),
    (S('ch6'), dict(date='05 NOV 2031', day='ARMISTICE + 204 DAYS', clock='09:00', ref=1350000), True),
    (S('ch7'), dict(date='20 NOV 2031', day='ARMISTICE + 219 DAYS', clock='20:00'), False),
    (S('ch8'), dict(date='21 NOV 2031', day='ARMISTICE + 220 DAYS', clock='09:00'), False),
    (S('ch9'), dict(date='03 DEC 2031', day='ARMISTICE + 232 DAYS', clock='10:00', ref=1200000), True),
    (S('n41'), dict(date='04 DEC 2031', day='ARMISTICE + 233 DAYS', clock='02:00'), False),
]

YES_E = ['POL', 'ROU', 'LTU', 'LVA', 'EST', 'FIN']
YES_S = ['ITA', 'ESP', 'GRC', 'PRT']
YES_O = ['BEL', 'LUX', 'SVN', 'HRV', 'BGR', 'CZE', 'SWE', 'CYP', 'MLT']
FRUG = ['NLD', 'AUT', 'DNK', 'IRL']
HUSK = ['HUN', 'SVK']
EU27 = YES_E + YES_S + YES_O + ['DEU'] + FRUG + HUSK + ['FRA']
FED = ['POL', 'ROU', 'LTU', 'LVA', 'EST', 'FIN', 'ITA', 'DEU']


def yes_count(t):
    n = 0
    if t >= T_EAST: n += len(YES_E)
    if t >= T_SOUTH: n += len(YES_S)
    if t >= T_DE: n += 1 + len(YES_O)
    return n


def status_pill(fr, t, s):
    sc = next((o for o in SCENES if o['t0'] <= t < o['t1']), None)
    if sc is None or sc.get('card'): return
    sid = sc['id']
    if sid not in ('vote', 'frugals', 'paris', 'markets', 'night'): return
    n = yes_count(t) if sid == 'vote' else 20
    txt, fg, bg = f'DEFENCE BOND · YES {n} OF 27', (20, 10, 0), (240, 170, 70)
    if (sid == 'paris' and t >= T_VETO) or sid in ('markets', 'night'):
        txt, fg, bg = 'DEFENCE BOND · BLOCKED BY FRANCE', (255, 255, 255), (150, 20, 20)
    x, y = (W // 2, 455) if V else (W - 30, 150)
    pill(fr, txt, x, y, 26 if V else 22, fg, bg, 1, 'cm' if V else 'rm')


def draw_hud(fr, t):
    if os.environ.get('NOHUD'): return
    s = hud_state(t)
    spr = hud_sprite(s['date'], s['day'], s.get('clock', ''), int(s['dead']), int(s['ref']), int(round(s['nuc'])),
                     int(round(s['war'])), s['esc'], False)
    if V:
        blit(fr, spr, 40, 150)
    else:
        blit(fr, spr, 0, 0)
        blit(fr, text_spr('SIMULATION · NOT REAL', 'mono', 18, (240, 170, 70), 500), W - 30, 112, 1, 'rt')
    status_pill(fr, t, s)


# ------------------------------------------------------------------ places
BXL = (4.38, 50.84); PARIS = (2.35, 48.86); BERLIN = (13.40, 52.52); FRANKFURT = (8.68, 50.11); CONST = (28.65, 44.17)
VILNIUS = (25.28, 54.69); WARSAW = (21.01, 52.23); HAGUE = (4.30, 52.08); VIENNA = (16.37, 48.21); ROME = (12.50, 41.90)
NY = (-74.01, 40.71); BOSTON = (-71.06, 42.36); RICHMOND = (-77.44, 37.54); POTOMAC = (-77.04, 38.90)
ALL = list(COUNTRIES.keys())


def kmv(h, v): return v if V else h


SCENES = [
    dict(id='open', t0=0.0, t1=S('title'), a=cam(4.38, 50.84, kmv(140, 160)), b=cam(4.6, 50.9, kmv(420, 480)),
         poi=(4.38, 50.84, 60)),
    dict(id='title', t0=S('title'), t1=S('ch1'), card=True),
]
_CH = [('ch1', 'n1', 'bill', cam(22.0, 50.0, kmv(2600, 2900)), cam(12.0, 49.0, kmv(3300, 3600)), (28.65, 44.17, 80)),
       ('ch2', 'n6', 'history', cam(-74.0, 40.0, kmv(1500, 1700)), cam(-76.0, 39.5, kmv(900, 1000)), (-74.01, 40.71, 80)),
       ('ch3', 'n12', 'steps', cam(10.0, 50.5, kmv(1700, 1900)), cam(12.0, 49.0, kmv(3300, 3600)), (13.40, 52.52, 120)),
       ('ch4', 'n17', 'proposal', cam(4.38, 50.84, kmv(600, 700)), cam(12.0, 49.0, kmv(3300, 3600)), (4.38, 50.84, 80)),
       ('ch5', 'n21', 'vote', cam(12.0, 49.0, kmv(3500, 3800)), cam(14.0, 48.0, kmv(3000, 3300)), (21.01, 52.23, 120)),
       ('ch6', 'n26', 'frugals', cam(6.0, 52.0, kmv(1300, 1450)), cam(14.0, 49.0, kmv(1800, 2000)), (4.30, 52.08, 80)),
       ('ch7', 'n30', 'paris', cam(2.35, 48.86, kmv(700, 800)), cam(2.0, 47.0, kmv(1400, 1600)), (2.35, 48.86, 60)),
       ('ch8', 'n35', 'markets', cam(8.68, 50.11, kmv(500, 560)), cam(17.0, 49.0, kmv(2600, 2900)), (8.68, 50.11, 60)),
       ('ch9', 'n39', 'night', cam(4.38, 50.84, kmv(160, 180)), cam(4.38, 50.84, kmv(90, 100)), (4.38, 50.84, 40)),
       ('ch10', 'n43', 'withoutfr', cam(12.0, 49.0, kmv(3500, 3800)), cam(16.0, 50.0, kmv(2900, 3200)), (21.01, 52.23, 120))]
for k, (ch, first, sid, a, b, poi) in enumerate(_CH):
    nxt = _CH[k + 1][0] if k + 1 < len(_CH) else None
    SCENES.append(dict(id=ch, t0=S(ch), t1=S(first), card=True))
    SCENES.append(dict(id=sid, t0=S(first), t1=S(nxt) if nxt else TOTAL + 1, a=a, b=b, poi=poi))


def blackout(c, t, sid):
    return np.ones((H, W), np.float32)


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

    sub = (f'WAR DAY {day}' if isinstance(day, int) else str(day)) + (f' · {clock}' if clock else '')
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
        y = min(y or 520, 980)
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
def vote_fill(t, sid):
    """country -> (colour, alpha) for the vote map scenes"""
    out = {}
    grey = (110, 118, 132)
    if sid in ('vote', 'frugals', 'paris', 'withoutfr'):
        for iso in EU27: out[iso] = (grey, 0.22)
        if t >= T_EAST or sid != 'vote':
            for iso in YES_E: out[iso] = ((110, 220, 140), 0.32)
        if t >= T_SOUTH or sid != 'vote':
            for iso in YES_S: out[iso] = ((110, 220, 140), 0.30)
        if t >= T_DE or sid != 'vote':
            for iso in YES_O + ['DEU']: out[iso] = ((110, 220, 140), 0.28)
    if sid == 'frugals':
        k = fade_in(t, T_FRUG, 0.6)
        for iso in FRUG: out[iso] = (ORANGE, 0.36 * k + 0.1)
        if t >= T_HUSK:
            for iso in HUSK: out[iso] = (REDC, 0.34)
    if sid in ('paris',):
        for iso in FRUG: out[iso] = (ORANGE, 0.3)
        for iso in HUSK: out[iso] = (REDC, 0.3)
        out['FRA'] = (BLUE, 0.35) if t < T_VETO else (REDC, 0.45)
    if sid == 'withoutfr':
        for iso in EU27: out[iso] = (grey, 0.18)
        for i, iso in enumerate(FED):
            tk = T_POLAND + (0 if iso == 'POL' else 1.2 + 0.35 * i) if iso != 'DEU' else S('n43') + 0.5
            if t >= tk: out[iso] = (BLUE, 0.40)
        out['FRA'] = ((90, 96, 108), 0.45)
    return out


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
    for iso, (col, a) in vote_fill(t, sid).items():
        fills.append(({iso}, col, a))
    if sid == 'bill':
        fills += [(RED, REDC, 0.18)]
    if sid == 'history':
        fills += [({'USA'}, BLUE, 0.12)]
    if sid == 'steps':
        fills += [({'DEU'}, (240, 170, 70), 0.30 * fade_in(t, T_DEBTBRAKE, 0.6) * (1 - fade_in(t, S('n14'), 0.6))),
                  (set(EU27), BLUE, 0.22 * fade_in(t, T_SAFE, 0.6) * (1 - fade_in(t, S('n15'), 0.6))),
                  (NATO, (80, 220, 230), 0.20 * fade_in(t, T_HAGUE, 0.6) * (1 - fade_in(t, S('n16'), 0.6)))]
    if sid == 'proposal':
        fills += [(set(EU27), BLUE, 0.20 * fade_in(t, T_BOND, 0.8))]
    if sid == 'markets':
        fills += [({'ITA'}, REDC, 0.28 * fade_in(t, T_SELL, 0.6)), ({'ROU', 'LTU'}, ORANGE, 0.24 * fade_in(t, S('n37'), 0.6))]
    for isos, col, a in fills:
        if a <= 0: continue
        ps = scr_polys(isos, c)
        if not ps: continue
        ov = fr.copy(); cv2.fillPoly(ov, ps, col, cv2.LINE_AA)
        cv2.addWeighted(ov, a, fr, 1 - a, 0, fr)
    L = lights.astype(np.float32) * (1 / 120.0)
    if sid in ('open', 'night'):
        L *= 0.28
    f = fr.astype(np.float32) / 255 + L
    fr = (np.clip(f, 0, 1) * 255).astype(np.uint8)
    cv2.polylines(fr, scr_polys(ALL, c), True, BORDER, 1, cv2.LINE_AA)
    glow = np.zeros_like(fr)
    scene_fx(fr, glow, sid, t, c)
    fr = cv2.add(fr, cv2.GaussianBlur(glow, (0, 0), 9 if V else 8))
    fr = rotate(fr, scene_angle(sc, t))
    dim = 0.0
    if sid == 'proposal': dim = 0.45 * fade_in(t, S('n18'), 0.6) * (1 - fade_in(t, S('pl1') - 0.3, 0.6))
    if sid == 'history': dim = 0.4 * fade_in(t, T_NGEU - 0.4, 0.6)
    if dim > 0: fr = (fr.astype(np.float32) * (1 - dim)).astype(np.uint8)
    fr = (fr.astype(np.float32) * VIG).astype(np.uint8)
    overlays(fr, t, sid, c)
    return fr


DAMAGE = [((28.65, 44.17), 'CONSTANȚA PORT'), ((25.28, 54.69), 'LITHUANIAN GRID'), ((21.55, 51.95), 'POLISH RAILWAYS'),
          ((19.33, 51.27), 'POWER STATIONS'), ((30.73, 46.48), 'ODESA')]


def scene_fx(fr, glow, sid, t, c):
    if sid == 'open':
        x, y = scr(*BXL, c); pin(fr, x, y, 'EUROPEAN COUNCIL · BRUSSELS', P, 'r', color=(60, 130, 245))
        if t >= T_FED:
            pill(fr, 'FEDERATION', W // 2, int(H * (0.62 if V else 0.72)), P + 6, (255, 255, 255), (30, 70, 170), fade_in(t, T_FED, 0.3), 'cm')
    if sid == 'bill':
        for k, (p, nm) in enumerate(DAMAGE):
            tk = S('n2') + 0.6 + 0.5 * k
            if t < tk: continue
            x, y = scr(*p, c)
            if on_screen(x, y):
                cv2.circle(fr, (int(x), int(y)), 9, (240, 170, 70), -1, cv2.LINE_AA)
                cv2.circle(glow, (int(x), int(y)), 14, (240, 150, 50), -1, cv2.LINE_AA)
                pin(fr, x, y, nm, P - 6, 'r', color=(240, 170, 70), alpha=fade_in(t, tk, 0.3))
    if sid == 'history':
        for nm, p, side in (('NEW YORK · CAPITAL 1790', NY, 'r'), ('MASSACHUSETTS', BOSTON, 'r'), ('VIRGINIA', RICHMOND, 'l')):
            x, y = scr(*p, c)
            if on_screen(x, y): pin(fr, x, y, nm, P - 2, side, color=(240, 170, 70))
        if t >= T_POTOMAC:
            x, y = scr(*POTOMAC, c)
            pin(fr, x, y, 'NEW CAPITAL · THE POTOMAC', P - 2, 'l', color=(110, 220, 140), alpha=fade_in(t, T_POTOMAC, 0.3))
        if S('n8') <= t < S('n9'):
            k = ease((t - T_HAMILTON) / 1.6)
            x0, y0 = scr(*NY, c)
            for p in (BOSTON, RICHMOND, (-75.16, 39.95), (-76.6, 39.3), (-79.0, 35.8), (-81.1, 32.1)):
                x, y = scr(*p, c)
                cv2.line(fr, (int(x), int(y)), (int(x + (x0 - x) * k), int(y + (y0 - y) * k)), (240, 170, 70), 2, cv2.LINE_AA)
    if sid == 'steps':
        x, y = scr(*BERLIN, c)
        if on_screen(x, y) and S('n13') <= t < S('n14'): pin(fr, x, y, 'BERLIN · DEBT BRAKE REFORM', P - 4, 'r', color=(240, 170, 70))
        if S('n15') <= t < S('n16'):
            x, y = scr(*HAGUE, c)
            if on_screen(x, y): pin(fr, x, y, 'THE HAGUE · NATO SUMMIT', P - 4, 'l', color=(80, 220, 230))
    if sid == 'proposal':
        x, y = scr(*BXL, c)
        if on_screen(x, y): pin(fr, x, y, 'EUROPEAN COMMISSION', P - 2, 'r', color=(60, 130, 245))
    if sid == 'vote':
        x, y = (W // 2, 1180) if V else (W - 300, 880)
        n = yes_count(t)
        rect(fr, x - 220, y - 20, x + 220, y + 130, (6, 9, 15), 0.85)
        blit(fr, text_spr(f'{n} / 27', 'osw', 96, (110, 220, 140) if n else (200, 205, 214), 700), x, y, 1, 'ct')
    if sid == 'frugals':
        for nm, p in (('THE HAGUE', HAGUE), ('VIENNA', VIENNA)):
            x, y = scr(*p, c)
            if on_screen(x, y): pin(fr, x, y, nm, P - 2, 'r', color=(240, 150, 60))
        if t >= T_HUSK:
            for nm, p in (('BUDAPEST', (19.04, 47.50)), ('BRATISLAVA', (17.11, 48.15))):
                x, y = scr(*p, c)
                if on_screen(x, y): pin(fr, x, y, nm, P - 4, 'r', color=(235, 64, 52))
    if sid == 'paris':
        x, y = scr(*PARIS, c); pin(fr, x, y, 'PARIS · ÉLYSÉE', P, 'r', color=(60, 130, 245) if t < T_VETO else (235, 64, 52))
        if S('n31') <= t < S('n32'):
            pill(fr, 'ONLY NUCLEAR POWER IN THE EU · UN SECURITY COUNCIL', x, y + P * 2.2, P - 6, (255, 255, 255), (30, 70, 170), fade_in(t, S('n31') + 0.3, 0.3), 'cm')
        if t >= T_VETO:
            k = fade_in(t, T_VETO, 0.25)
            sx, sy = (W // 2, int(H * 0.40))
            cv2.rectangle(fr, (int(sx - 170), int(sy - 50)), (int(sx + 170), int(sy + 50)), (215, 38, 32), 8, cv2.LINE_AA)
            blit(fr, text_spr('VETO', 'osw', 84, (215, 38, 32), 700), sx, sy, k, 'cm')
    if sid == 'markets':
        for nm, p in (('FRANKFURT · ECB', FRANKFURT), ('ROME', ROME), ('CONSTANȚA · MIHAI', CONST), ('VILNIUS · RŪTA', VILNIUS)):
            x, y = scr(*p, c)
            if on_screen(x, y): pin(fr, x, y, nm, P - 4, 'r', color=(60, 130, 245) if nm.startswith('FRANK') else (240, 170, 70))
    if sid == 'night':
        x, y = scr(*BXL, c); pin(fr, x, y, 'EUROPEAN COUNCIL', P, 'r', color=(60, 130, 245))
        if t >= S('n40b'):
            for k in range(8):
                lo, la = BXL[0] - 0.08 + 0.02 * k, BXL[1] - 0.05 + 0.012 * (k % 3)
                x, y = scr(lo, la, c)
                cv2.rectangle(fr, (int(x - 7), int(y - 5)), (int(x + 7), int(y + 5)), (110, 220, 140), -1)
            x, y = scr(BXL[0] - 0.02, BXL[1] - 0.09, c)
            if on_screen(x, y): pill(fr, 'TRACTOR PROTEST', x, y, P - 6, (10, 20, 10), (110, 220, 140), fade_in(t, S('n40b'), 0.3), 'cm')
    if sid == 'withoutfr':
        x, y = scr(*PARIS, c)
        if on_screen(x, y) and t >= S('n45'): pin(fr, x, y, 'PARIS · LEAVES THE ROOM', P - 4, 'r', color=(150, 158, 172), alpha=fade_in(t, S('n45'), 0.3))
        x, y = scr(*WARSAW, c)
        if on_screen(x, y) and t >= T_POLAND: pin(fr, x, y, 'WARSAW · YES', P - 4, 'r', color=(110, 220, 140), alpha=fade_in(t, T_POLAND, 0.3))


NOTE_NGEU = [(T_NGEU, 'HISTORY · REAL', 'JUL 2020', 'NextGenerationEU: €750 billion',
              'The EU borrows together on the markets at this scale for the first time.', (110, 220, 140))]
NOTE_2011 = [(T_2011, 'HISTORY · REAL', 'DEC 2011 → 2012', 'UK blocks a treaty; the others sign it anyway',
              'The Fiscal Compact is signed outside EU law by 25 member states.', (110, 220, 140))]
TICK6 = ['EUR/USD −4.0%', 'ITALY 10Y +1.4 PTS', 'EU DEFENCE STOCKS −12%', 'GOLD +6.1%', 'ROMANIA 10Y +2.2 PTS', 'GERMANY 10Y −0.2 PTS']
POLL = [('1', 'YES', 'Federate now, without France', (90, 160, 255)),
        ('2', 'NO', 'Wait for Paris', (150, 158, 172)),
        ('3', 'NEVER', 'No federation at all', (235, 64, 52))]
BOND = ['PERMANENT · BORROW TOGETHER EVERY YEAR', 'OWN TAXES · CARBON AT THE BORDER · BIG TECH · FINANCE',
        'ONE BUDGET · ONE COMMAND · EUROPEAN WEAPONS', 'YEAR ONE · €100 BILLION']


def bond_doc(fr, t):
    t0 = S('n18') - 0.2
    if t < t0 or t > S('pl1') + 0.2: return
    a = fade_in(t, t0, 0.5) * (1 - fade_in(t, S('pl1') - 0.2, 0.4))
    w, h = (960, 760) if V else (1060, 560)
    x, y = (W - w) // 2, (540 if V else 200)
    rect(fr, x + 14, y + 14, x + w + 14, y + h + 14, (0, 0, 0), 0.5 * a)
    rect(fr, x, y, x + w, y + h, (236, 232, 222), a)
    ink, grey = (30, 30, 34), (90, 90, 96)
    blit(fr, text_spr('EUROPEAN DEFENCE BOND · PROPOSAL', 'osw', 46, ink, 700), x + 50, y + 36, a)
    blit(fr, text_spr('EUROPEAN COMMISSION · SEPTEMBER 2031 · SIMULATION', 'mono', 20, grey, 500), x + 52, y + 100, a)
    marks = [S('n18') + 0.6, S('n19') + 0.3, S('n20') + 0.3, S('n20b') + 0.2]
    for i, it in enumerate(BOND):
        k = fade_in(t, marks[i], 0.3)
        for j, ln in enumerate(wrap(it, 'mont', 30, w - 110)[:2]):
            blit(fr, text_spr(ln, 'mont', 30, ink, 800), x + 56, y + 160 + i * (140 if V else 95) + j * 38, a * k)


def overlays(fr, t, sid, c):
    wall = any(S(ids[0]) - 0.35 <= t <= E(ids[-1]) + 0.35 for ids in GRIDS.values())
    if sid == 'open':
        big_title(fr, 'WHO PAYS?', "EUROPE'S HAMILTON MOMENT", fade_in(t, S('c0d') - 0.6, 0.5) * (1 - fade_in(t, S('title') - 0.3, 0.3)))
    if sid == 'bill':
        army_panel(fr, t, 'THE BILL', [('eu', 'THE WAR', 0, 400, S('n2') + 0.2, S('n2') + 1.8, (235, 64, 52), ' BN €'),
                                       ('eu', 'REBUILDING', 0, 180, S('n2') + 2.0, S('n2') + 3.4, (240, 170, 70), ' BN €'),
                                       ('eu', 'DEFENCE · 10 YEARS', 0, 1200, T_TRILLION, T_TRILLION + 1.6, (90, 160, 255), ' BN €')],
                   S('n2'), S('ch2') - 0.3, note='SIMULATED')
    if sid == 'history':
        notif_stack(fr, t, NOTE_NGEU, S('ch3') - 0.3)
        if S('n9') <= t < S('n10'):
            big_title(fr, 'ONE DEBT', 'ONE COUNTRY', fade_in(t, S('n9'), 0.4) * (1 - fade_in(t, S('n10') - 0.3, 0.3)), 1100 if V else 640)
    if sid == 'steps':
        army_panel(fr, t, 'WHAT EUROPE ALREADY DID · REAL', [('de', 'GERMANY · DEFENCE ABOVE', 0, 1, T_DEBTBRAKE, T_DEBTBRAKE + 0.6, (240, 170, 70), '% GDP OFF THE DEBT LIMIT'),
                                                             ('eu', 'SAFE · DEFENCE LOANS', 0, 150, T_SAFE, T_SAFE + 1.2, (90, 160, 255), ' BN €'),
                                                             ('nato', 'NATO TARGET BY 2035', 0, 5, T_HAGUE, T_HAGUE + 1.0, (80, 220, 230), '% GDP'),
                                                             ('eu', 'EU BUDGET · SHARE OF GNI', 0, 1, S('n16') + 1.5, S('n16') + 2.5, (150, 158, 172), '%')],
                   T_DEBTBRAKE - 0.3, S('ch4') - 0.3, note='MARCH–JUNE 2025 · REAL', side='l')
    if sid == 'proposal':
        bond_doc(fr, t)
    if sid == 'paris' and t >= S('fr1') - 0.3 and t < S('n34'):
        pass
    if sid == 'markets':
        ticker(fr, t, S('n36') - 0.3, S('ch9') - 0.2, TICK6)
    if sid == 'night':
        notif_stack(fr, t, NOTE_2011, S('de1') - 0.2)
        if S('n40') <= t < S('n41'):
            pill(fr, 'SUMMIT · HOUR 20', W // 2, int(H * (0.62 if V else 0.70)), P + 2, (20, 10, 0), (240, 170, 70), fade_in(t, S('n40') + 0.3, 0.3), 'cm')
    if sid == 'withoutfr':
        if S('n43') <= t < S('n44'):
            big_title(fr, 'FEDERATION', 'FOR THOSE WHO WANT IT', fade_in(t, S('n43') + 0.3, 0.4) * (1 - fade_in(t, S('n44') - 0.3, 0.3)), 1100 if V else 640)
        board(fr, t, 'FEDERATION WITHOUT FRANCE? 1, 2 OR 3', POLL, S('n46') + 0.2, S('end') + 1.4,
              act=max([i for i, (w, nth) in enumerate([('One', 1), ('Two', 1), ('Three', 1)]) if t >= W_('n46', w, 0.1, nth)], default=-1),
              accent=(240, 170, 70))
    lower_third(fr, t, 'open', 'EUROPEAN COUNCIL · BRUSSELS', 'EN')
    for lid in ('pl1', 'ro1', 'nl1', 'fr1', 'de1'):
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
    if sid in ('vote', 'frugals', 'paris'):
        items += [('YES', (110, 220, 140)), ('UNDECIDED', (110, 118, 132))]
        if sid != 'vote': items += [('FRUGAL · NO', ORANGE), ('NO', REDC)]
    if sid == 'withoutfr':
        items += [('FEDERATION · FIRST YES', BLUE), ('FRANCE · OUT', (90, 96, 108))]
    if sid == 'bill':
        items += [('WAR DAMAGE', (240, 170, 70))]
    if not items: return
    x, y = (44, 1470) if V else (30, 200)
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
    blit(fr, text_spr('NEXT · EPISODE 7', 'mono', 30, (240, 170, 70), 500), W // 2, y, a, 'ct')
    blit(fr, text_spr('THE BUTTON', 'osw', 140 if V else 130, (235, 64, 52), 700), W // 2, y + 50, a, 'ct')
    blit(fr, text_spr("WHO HOLDS EUROPE'S BOMB?", 'osw', 54 if V else 50, (255, 255, 255), 600), W // 2, y + (250 if V else 220), a, 'ct')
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
        blit(fr, text_spr('EPISODE 6 · SEASON 2', 'mono', 34, (240, 170, 70), 500, track=4), W // 2, H // 2 - 190, a, 'ct')
        blit(fr, text_spr('EUROPA 2031', 'osw', int((170 if V else 190) * z), (255, 255, 255), 700, track=6), W // 2, H // 2 - 130, a, 'ct')
        for i, ln in enumerate(wrap('WHO PAYS?', 'osw', 64, W - 120)):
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



# ------------------------------------------------------------------ TikTok parts (numbered 31–36)
PART_OFS = 30
PARTS = {
    1: (0.0, S('n5b') - 0.3, 'GERMANY JUST SAID IT: WITHOUT FRANCE'),
    2: (S('n7') - 0.2, S('ch3') - 0.3, 'THE 1790 TRICK THAT MADE AMERICA ONE COUNTRY'),
    3: (S('n17') - 0.2, S('ch5') - 0.3, 'EUROPE WANTS ITS OWN ARMY BUDGET'),
    4: (S('n24') - 0.2, S('ch7') - 0.3, '20 SAY YES. ONE NO BLOCKS EVERYTHING'),
    5: (S('n30') - 0.2, S('ch8') - 0.3, "FRANCE JUST VETOED EUROPE'S ARMY"),
    6: (S('n41') - 0.2, TOTAL, 'EUROPE WITHOUT FRANCE?'),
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
            sz = 96
            s_ = text_spr(txt, 'mont', int(sz * (0.9 + 0.1 * u)), (255, 255, 255), 900, stroke=9)
            while s_.shape[1] > W - 60 and sz > 48:
                sz -= 8
                s_ = text_spr(txt, 'mont', int(sz * (0.9 + 0.1 * u)), (255, 255, 255), 900, stroke=9)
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

