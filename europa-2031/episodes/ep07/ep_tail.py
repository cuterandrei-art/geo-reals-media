
# ================================================================== EPISODE 7 · WHO HOLDS THE BUTTON?
def fmt(n): return f"{int(round(n)):,}"

def W_(line, key, frac=0.5, nth=1):
    return word_at(line, key, frac, nth)


T_LEAVE = S('n17') + 0.8
T_REFUSE = W_('fr1', 'partage', 0.6)
T_DRONE = W_('n26', 'explosion', 0.3)
T_LOCK = W_('n28', 'minefield', 0.5)
T_ULT = S('n32')
T_TARGET = S('ru1') + 0.4
T_WARN = W_('n40', 'warning', 0.4)
T_DEADLINE = W_('n44b', 'deadline', 0.2)
T_DROP = W_('n48', 'drops', 0.2)
T_BOOM = W_('n50', 'second', 0.3)
T_BACK = W_('n54', 'Kaliningrad', 0.4)
T_NOFIRE = S('n57')
T_POL = S('pl1') + 0.3
T_NPT = W_('n61', 'leave', 0.4)

ESC = {1: 'TENSION', 2: 'CRISIS', 3: 'ULTIMATUM', 4: 'NUCLEAR ALERT', 5: 'NUCLEAR WAR'}
EVENTS = [
    (0.0, dict(date='14 FEB 2032', day='ARMISTICE + 305 DAYS', clock='04:40', dead=38000, ref=1100000, nuc=2, war=0, esc=4), False),
    (S('ch1'), dict(date='12 JAN 2032', day='ARMISTICE + 272 DAYS', clock='10:00', ref=1150000, esc=2), False),
    (S('ch3'), dict(date='19 JAN 2032', day='ARMISTICE + 279 DAYS', clock='20:00'), False),
    (S('ch4'), dict(date='22 JAN 2032', day='ARMISTICE + 282 DAYS', clock='11:00'), False),
    (S('ch5'), dict(date='02 FEB 2032', day='ARMISTICE + 293 DAYS', clock='05:40', ref=1100000), True),
    (S('ch6'), dict(date='10 FEB 2032', day='ARMISTICE + 301 DAYS', clock='22:00', esc=3), False),
    (S('ch7'), dict(date='12 FEB 2032', day='ARMISTICE + 303 DAYS', clock='23:30'), False),
    (S('n43'), dict(date='13 FEB 2032', day='ARMISTICE + 304 DAYS', clock='21:00'), False),
    (T_DEADLINE, dict(clock='22:00', esc=4), False),
    (S('ch8'), dict(date='14 FEB 2032', day='ARMISTICE + 305 DAYS', clock='00:25'), False),
    (S('n46'), dict(clock='02:30'), False),
    (S('n47'), dict(clock='04:05'), False),
    (S('n48'), dict(clock='04:40'), False),
    (T_BOOM, dict(clock='04:48', nuc=3), False),
    (S('ch9'), dict(clock='05:00'), False),
    (S('n54'), dict(clock='10:00', esc=3), False),
    (S('n55'), dict(clock='13:00', esc=2), False),
    (S('ch10'), dict(date='20 FEB 2032', day='ARMISTICE + 311 DAYS', clock='20:00'), False),
]

FOUNDERS = ['BEL', 'LUX', 'DEU', 'ITA', 'ESP', 'PRT', 'GRC', 'CYP', 'SVN', 'HRV', 'BGR', 'ROU', 'POL', 'LTU', 'LVA', 'EST', 'FIN', 'SWE']
TEN = ['GBR', 'DEU', 'NLD', 'BEL', 'POL', 'GRC', 'FIN', 'NOR', 'SWE', 'DNK']
NOTLISTED = ['ROU', 'LTU', 'LVA', 'EST']


def status_pill(fr, t, s):
    sc = next((o for o in SCENES if o['t0'] <= t < o['t1']), None)
    if sc is None or sc.get('card'): return
    sid = sc['id']
    amber, red = ((20, 10, 0), (240, 170, 70)), ((255, 255, 255), (150, 20, 20))
    txt = None
    if sid == 'open' and t > S('c0a'):
        txt, (fg, bg) = 'IMPACT IN 08:00', red
    elif sid == 'ultimatum' and t >= T_ULT:
        txt, (fg, bg) = 'ULTIMATUM · 72:00 HOURS', amber
    elif sid == 'bunker':
        if t < S('n43'): txt, (fg, bg) = 'ULTIMATUM · 22:30 HOURS LEFT', amber
        elif t < T_DEADLINE: txt, (fg, bg) = 'ULTIMATUM · 1 HOUR LEFT', red
        else: txt, (fg, bg) = 'ULTIMATUM EXPIRED', red
    elif sid == 'flight':
        if t < T_DROP: txt, (fg, bg) = 'ULTIMATUM EXPIRED', red
        elif t < T_BOOM:
            left = 480 * (1 - (t - T_DROP) / (T_BOOM - T_DROP))
            txt, (fg, bg) = f'IMPACT IN {int(left) // 60:02d}:{int(left) % 60:02d}', red
        else: txt, (fg, bg) = 'FRANCE · FINAL WARNING FIRED', red
    elif sid == 'morning' and t < S('n54'):
        txt, (fg, bg) = 'WAITING FOR MOSCOW', amber
    if not txt: return
    x, y = (W // 2, 455) if V else (W - 30, 166)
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
PARIS = (2.35, 48.86); BERLIN = (13.40, 52.52); CONST = (28.65, 44.17); VILNIUS = (25.28, 54.69); WARSAW = (21.01, 52.23)
LONDON = (-0.12, 51.50); OSLO = (10.75, 59.91); ANKARA = (32.86, 39.93); STOCKHOLM = (18.07, 59.33); BUCH = (26.10, 44.43)
ILELONGUE = (-4.51, 48.305); GOULET = (-4.66, 48.335); FASLANE = (-4.82, 56.07); STDIZIER = (4.90, 48.64); LASK = (19.18, 51.55)
KGD = (20.50, 54.71); TROMSO = (18.95, 69.65); DROP = (23.5, 73.0); BOOM = (39.0, 74.3)
ROUTE = [STDIZIER, (4.2, 52.5), (3.0, 56.5), (3.0, 61.0), (6.5, 65.5), (12.5, 69.5), (18.0, 71.8), DROP]
ALL = list(COUNTRIES.keys())


def kmv(h, v): return v if V else h


SCENES = [
    dict(id='open', t0=0.0, t1=S('title'), a=cam(25.0, 72.3, kmv(1900, 1500)), b=cam(31.0, 73.0, kmv(1600, 1250))),
    dict(id='title', t0=S('title'), t1=S('ch1'), card=True),
]
_CH = [('ch1', 'n1', 'umbrella', cam(21.0, 52.0, kmv(2000, 1900)), cam(16.0, 49.5, kmv(3300, 3000)), None),
       ('ch2', 'n7', 'button', cam(-4.0, 48.4, kmv(800, 760)), cam(9.0, 53.5, kmv(3700, 3300)), None),
       ('ch3', 'n14', 'offer', cam(2.8, 48.9, kmv(900, 850)), cam(kmv(11.5, 11.0), 50.6, kmv(2100, 2300)), None),
       ('ch4', 'n20', 'london', cam(-0.6, 52.0, kmv(1000, 950)), cam(4.0, 52.8, kmv(3000, 2700)), None),
       ('ch5', 'n26', 'harbour', cam(-4.57, 48.33, kmv(110, 80)), cam(-4.72, 48.32, kmv(150, 110)), None),
       ('ch6', 'n31', 'ultimatum', cam(20.5, 54.4, kmv(900, 850)), cam(11.5, 51.6, kmv(2500, 2200)), None),
       ('ch7', 'n37', 'bunker', cam(2.32, 48.87, kmv(260, 240)), cam(2.34, 48.86, kmv(170, 150)), None),
       ('ch8', 'n45', 'flight', cam(6.0, 57.0, kmv(3600, 3000)), cam(27.0, 72.4, kmv(2300, 1900)), None),
       ('ch9', 'n52', 'morning', cam(27.0, 72.3, kmv(2400, 2000)), cam(21.0, 58.5, kmv(4600, 4000)), None),
       ('ch10', 'n59', 'warsaw', cam(20.5, 52.1, kmv(1200, 1100)), cam(22.0, 50.0, kmv(3900, 3500)), None)]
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
        d.text((28, 62), sub, font=font('mono', 18, 500), fill=red)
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
    if w < 0.45 and not V:  # whip: fast pan settling on the opening frame (16:9 only)
        k = (1 - ease(w / 0.45))
        c = c + np.array([k * 0.55 * W / c[2], -k * 0.12 * H / c[2], 0])
    if V:  # 9:16: one smooth, slow push-in per scene
        c = np.array([c[0], c[1], c[2] * (1 + 0.06 * ease(min(u, 1)))])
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
    y = 860 if V else 206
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
    a_all = a
    for i, (fl, lab, v0, v1, ta, tb, col, suf) in enumerate(rows):
        yy = y + 70 + 76 * i
        tx = x + 22
        a = a_all * fade_in(t, ta - 0.25, 0.25)      # rows appear when they are spoken
        if a <= 0: continue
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
        blit(fr, text_spr('EPISODE 7 · SEASON 2', 'mono', 34, (240, 170, 70), 500, track=4), W // 2, H // 2 - 190, a, 'ct')
        blit(fr, text_spr('EUROPA 2031', 'osw', int((170 if V else 190) * z), (255, 255, 255), 700, track=6), W // 2, H // 2 - 130, a, 'ct')
        for i, ln in enumerate(wrap('WHO HOLDS THE BUTTON?', 'osw', 64, W - 120)):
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


# ------------------------------------------------------------------ TikTok parts (numbered 37–42)
PART_OFS = 36
PARTS = {
    1: (0.0, S('n5') - 0.3, 'FRANCE JUST FIRED A NUCLEAR MISSILE'),
    2: (S('n7') - 0.2, S('ch3') - 0.3, "ONE MAN HOLDS EUROPE'S NUCLEAR BUTTON"),
    3: (S('n14') - 0.2, S('n23') - 0.3, 'FRANCE SAYS NO. WHO PROTECTS EUROPE NOW?'),
    4: (S('n26') - 0.2, S('n33b') - 0.3, "SOMEONE ATTACKED FRANCE'S NUCLEAR SUBMARINES"),
    5: (S('n44b') - 0.2, S('ch9') - 0.3, 'THE DEADLINE PASSED. FRANCE FIRED'),
    6: (S('n57') - 0.2, TOTAL, 'FRANCE FIRED FOR FRANCE. POLAND ANSWERS'),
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

