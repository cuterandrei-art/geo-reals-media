# ================================================================== EPISODE 10 · BIRTH OF A SUPERPOWER
import datetime


def fmt(n): return f"{int(round(n)):,}"

def W_(line, key, frac=0.5, nth=1):
    return word_at(line, key, frac, nth)


RADIO_TAG = 'PHONE CALL'
for _i, _tag in dict(le1='NARVA · THE BRIDGE', lv1='PHONE CALL · 00:52', ru1='SECURITY COUNCIL', it1='SECURITY COUNCIL', cl1='CLOSED SESSION', ru2='OFFICIAL STATEMENT').items():
    LN[_i]['meta']['tag'] = _tag

GREY, GREEN, AMBER = (110, 118, 132), (110, 220, 140), (240, 170, 70)
VBLUE, RED_ = (70, 135, 255), (235, 64, 52)
CAP = {'BEL': (4.35, 50.85), 'LUX': (6.13, 49.61), 'DEU': (13.4, 52.52), 'ITA': (12.5, 41.9), 'ESP': (-3.7, 40.42), 'PRT': (-9.14, 38.72), 'GRC': (23.73, 37.98),
       'CYP': (33.38, 35.17), 'SVN': (14.51, 46.06), 'HRV': (15.98, 45.81), 'BGR': (23.32, 42.70), 'ROU': (26.10, 44.43), 'POL': (21.01, 52.23), 'LTU': (25.28, 54.69),
       'LVA': (24.11, 56.95), 'EST': (24.75, 59.44), 'FIN': (24.94, 60.17), 'SWE': (18.07, 59.33), 'FRA': (2.35, 48.86), 'HUN': (19.04, 47.50)}
FED = set(CAP)
assert len(FED) == 20

T_STOP = E('open') - 0.2                                   # the train stops
T_HAND = W_('n62', 'switch', 0.45)                          # Rūta's hand on the switch
T_ON = W_('n62', 'leaves', 0.65)
T_SIGN = W_('n53', 'sign', 0.85)                            # FRANCE -> EUROPE
T_PHOTO = W_('n58', 'phone', 0.6)


def _hd(d, m, y=2033):
    x = datetime.date(y, m, d)
    return dict(date=x.strftime('%d %b %Y').upper(), day=f'ARMISTICE + {(x - datetime.date(2031, 4, 15)).days} DAYS')


ESC = {0: 'PEACE', 1: 'TENSION', 2: 'CRISIS', 3: 'ULTIMATUM', 4: 'NUCLEAR ALERT', 5: 'NUCLEAR WAR', 6: 'WORLD WAR II'}
EVENTS = [
    (0.0, dict(_hd(9, 5), clock='00:07', dead=38000, ref=480000, nuc=3, war=0, esc=2), False),
    (S('ch1'), dict(date='9 MAY 1945', day='REAL HISTORY', clock='', dead=0, ref=0, nuc=0, esc=6), False),
    (S('n3'), dict(date='9 MAY 1950', day='REAL HISTORY', clock='18:00', esc=0), False),
    (S('ch2'), dict(dead=38000, nuc=3, esc=1, **_hd(8, 5), clock='23:40', ref=480000), False),
    (S('n10'), dict(_hd(9, 5), clock='00:00', esc=0), False),
    (S('ch3'), dict(clock='00:01'), False),
    (S('n18'), dict(clock='00:31'), False),
    (S('n20'), dict(clock='00:36', esc=1), False),
    (S('ch4'), dict(date='REAL NUMBERS', day='2026 DATA', clock='', esc=0), False),
    (S('ch5'), dict(_hd(9, 5), clock='00:40', esc=1), False),
    (S('n30'), dict(_hd(28, 3), clock='21:10'), False),
    (S('n32'), dict(_hd(20, 4), clock='23:30'), False),
    (S('n33'), dict(_hd(9, 5), clock='00:44', esc=2), False),
    (S('n35'), dict(clock='00:52'), False),
    (S('ch6'), dict(clock='05:00'), False),
    (S('n39'), dict(clock='08:20'), False),
    (S('n42'), dict(clock='12:00'), False),
    (S('ch7'), dict(clock='09:00'), False),
    (S('n47'), dict(clock='09:40', esc=2), False),
    (S('ch8'), dict(clock='16:00'), False),
    (S('ch9'), dict(clock='18:00'), False),
    (S('n58'), dict(clock='19:00'), False),
    (S('ru2') - 0.2, dict(clock='21:00', esc=3), False),
    (S('ch10'), dict(clock='22:00'), False),
    (S('n65'), dict(clock='23:30'), False),
    (S('n66'), dict(clock='23:59'), False),
]


def status_pill(fr, t, s):
    sc = next((o for o in SCENES if o['t0'] <= t < o['t1']), None)
    if sc is None or sc.get('card'): return
    if V and any(S(g[0]) - 0.35 <= t <= E(g[-1]) + 0.35 for g in GRIDS.values()): return
    sid = sc['id']
    amber, red, green, blue = ((20, 10, 0), (240, 170, 70)), ((255, 255, 255), (150, 20, 20)), ((255, 255, 255), (20, 100, 55)), ((255, 255, 255), (30, 75, 170))
    txt = None
    if sid in ('newborn', 'openforest'): txt, (fg, bg) = '7 MINUTES OLD', blue
    elif sid in ('twomays', 'schuman', 'nophoto'): txt, (fg, bg) = 'REAL HISTORY', green
    elif sid in ('narva', 'bridge'): txt, (fg, bg) = ('BORN: 9 MAY 2033 · 00:00', blue) if t >= S('n10') else ('20 MINUTES TO MIDNIGHT', amber)
    elif sid == 'birth': txt, (fg, bg) = 'BORN: 9 MAY 2033 · 00:00', blue
    elif sid in ('brussels', 'calls', 'press'): txt, (fg, bg) = 'DAY 1 · FIRST HOUR', blue
    elif sid.startswith('num'): txt, (fg, bg) = '20 COUNTRIES · REAL 2026 DATA', green
    elif sid in ('janis', 'follow'): txt, (fg, bg) = 'TRAIN WITHOUT A NUMBER', amber
    elif sid in ('forest', 'three'): txt, (fg, bg) = ('3 TRAINS · 3 FORESTS' if t >= S('lv1') else '30 KM FROM THE BORDER'), red
    elif sid in ('order', 'road', 'hands'): txt, (fg, bg) = 'DAY 1 · FIRST ORDER', amber
    elif sid == 'old22': txt, (fg, bg) = 'OCTOBER 2022 · REAL', green
    elif sid in ('parade', 'launch'): txt, (fg, bg) = ('12 LAUNCHERS MISSING' if t >= W_('n46', 'Today', 0.7) else 'VICTORY DAY · MOSCOW'), red
    elif sid in ('ny', 'ny2'): txt, (fg, bg) = ('SEAT: EUROPE', blue) if t >= T_SIGN else ('SEAT: FRANCE?', amber)
    elif sid in ('table', 'photo'): txt, (fg, bg) = 'DAY 1 · FIRST DECISION', amber
    elif sid == 'answer': txt, (fg, bg) = '3 TRAINS · 3 FORESTS', red
    elif sid == 'vilnius': txt, (fg, bg) = 'FLIGHT TIME: 4 MINUTES', red
    elif sid in ('mihai', 'moldova', 'narva2'): txt, (fg, bg) = 'DAY 1 · LAST HOURS', blue
    elif sid in ('button', 'poll'): txt, (fg, bg) = 'WHO PRESSES THE BUTTON?', red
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
PARIS = (2.35, 48.86); CONST = (28.65, 44.17); VILNIUS = (25.28, 54.69); MOSCOW = (37.62, 55.75); BRUX = (4.37, 50.84); BERLIN = (13.4, 52.52); LISBON = (-9.14, 38.72)
NARVA = (28.2010, 59.3745); REZ = (27.33, 56.51); NY = (-73.968, 40.749); MOURM = (4.36, 49.13); CHIS = (28.86, 47.01)
F1, F2, F3 = (28.45, 56.85), (28.75, 53.32), (21.1, 54.75)      # three (simulated) forests: Pskov region, Belarus, Kaliningrad
ALL = list(COUNTRIES.keys())


def kmv(h, v): return v if V else h


SCENES = [
    dict(id='open', t0=0.0, t1=S('c0a'), a=cam(28.0, kmv(56.75, 56.35), kmv(330, 280)), b=cam(28.2, kmv(56.8, 56.5), kmv(270, 230))),
    dict(id='newborn', t0=S('c0a'), t1=S('c0d'), a=cam(kmv(16.0, 14.0), 50.5, kmv(3700, 3300)), b=cam(kmv(19.0, 18.5), 52.0, kmv(3300, 2900))),
    dict(id='openforest', t0=S('c0d'), t1=S('title'), a=cam(28.35, 56.85, kmv(210, 170)), b=cam(28.42, 56.85, kmv(170, 140))),
    dict(id='title', t0=S('title'), t1=S('ch1'), card=True),
]
EU_A, EU_B = cam(kmv(16.0, 12.5), 50.5, kmv(3300, 3300)), cam(kmv(18.0, 13.5), 50.0, kmv(3700, 3650))
EAST_A, EAST_B = cam(kmv(25.5, 25.0), 55.2, kmv(1500, 1250)), cam(kmv(25.0, 24.8), 55.0, kmv(1750, 1400))
# chapter card, then one or more scenes: (id, first line, camera a, camera b)
_CH = [('ch1', [('twomays', 'n1', cam(kmv(20.0, 24.0), 52.5, kmv(3700, 3600)), cam(kmv(22.0, 25.0), 53.0, kmv(3300, 3300))),
                ('schuman', 'n3', cam(kmv(5.0, 5.0), 49.6, kmv(900, 850)), cam(kmv(6.5, 6.5), 49.9, kmv(1150, 1080))),
                ('nophoto', 'n6', cam(2.40, 48.86, kmv(90, 80)), cam(2.36, 48.86, kmv(70, 62)))]),
       ('ch2', [('narva', 'n7', cam(kmv(27.6, 28.0), 59.3, kmv(420, 330)), cam(kmv(27.95, 28.15), 59.35, kmv(230, 190))),
                ('bridge', 'n9', cam(28.2010, 59.3752, kmv(0.95, 0.72)), cam(28.2008, 59.3748, kmv(0.82, 0.62))),
                ('birth', 'tv1a', EU_A, EU_B)]),
       ('ch3', [('brussels', 'n13', cam(4.45, 50.85, kmv(150, 130)), cam(4.40, 50.85, kmv(110, 95))),
                ('calls', 'n16', cam(kmv(15.0, 13.0), 51.5, kmv(3500, 3300)), cam(kmv(17.0, 14.5), 51.8, kmv(3850, 3650))),
                ('press', 'n20', cam(27.0, 56.6, kmv(560, 480)), cam(27.2, 56.55, kmv(430, 370)))]),
       ('ch4', [('num1', 'n21', EU_A, EU_B),
                ('num2', 'n23', cam(kmv(18.0, 12.0), 51.0, kmv(3900, 3500)), cam(kmv(16.0, 13.0), 50.0, kmv(3500, 3200))),
                ('num3', 'n25', cam(kmv(14.0, 14.0), 49.0, kmv(3200, 3100)), cam(kmv(16.0, 13.5), 50.5, kmv(3600, 3450))),
                ('num4', 'n27', cam(kmv(22.0, 20.0), 52.5, kmv(4200, 3700)), cam(kmv(20.0, 18.5), 51.5, kmv(3800, 3500)))]),
       ('ch5', [('janis', 'n29', cam(27.5, 56.55, kmv(420, 360)), cam(27.8, 56.6, kmv(520, 450))),
                ('follow', 'n32', cam(kmv(35.5, 35.0), 57.0, kmv(1350, 1200)), cam(kmv(33.0, 32.0), 56.9, kmv(1150, 1000))),
                ('forest', 'n33', cam(28.42, 56.85, kmv(150, 130)), cam(28.44, 56.85, kmv(110, 95))),
                ('three', 'n35', cam(27.6, 56.6, kmv(700, 600)), EAST_B)]),
       ('ch6', [('order', 'n36', cam(kmv(14.0, 13.5), 51.5, kmv(2500, 2300)), cam(kmv(15.0, 14.5), 52.0, kmv(2750, 2550))),
                ('old22', 'n37', cam(kmv(12.5, 12.0), 48.8, kmv(2300, 2100)), cam(kmv(14.0, 13.5), 48.3, kmv(2600, 2400))),
                ('road', 'n38', cam(kmv(9.5, 9.0), 50.6, kmv(1300, 1200)), cam(kmv(12.5, 12.0), 51.0, kmv(1500, 1400))),
                ('hands', 'n40', cam(14.0, 51.2, kmv(620, 560)), cam(14.6, 51.2, kmv(500, 450)))]),
       ('ch7', [('parade', 'n43', cam(37.62, 55.75, kmv(120, 105)), cam(37.62, 55.755, kmv(85, 75))),
                ('launch', 'n47', cam(kmv(30.5, 29.0), 55.6, kmv(2000, 1800)), EAST_B)]),
       ('ch8', [('ny', 'n48', cam(kmv(-73.70, -73.95), 40.75, kmv(95, 85)), cam(kmv(-73.79, -73.97), 40.75, kmv(65, 58))),
                ('ny2', 'n53', cam(kmv(-73.81, -73.97), 40.75, kmv(58, 52)), cam(kmv(-73.77, -73.96), 40.75, kmv(72, 64)))]),
       ('ch9', [('table', 'n54', cam(4.42, 50.86, kmv(120, 105)), cam(4.38, 50.84, kmv(85, 75))),
                ('photo', 'n58', EU_A, EU_B),
                ('answer', 'ru2', cam(kmv(33.0, 31.0), 55.3, kmv(2500, 2300)), cam(kmv(30.0, 28.5), 55.0, kmv(2200, 2050)))]),
       ('ch10', [('vilnius', 'n59', cam(26.6, kmv(55.6, 55.2), 760), cam(26.4, kmv(55.5, 55.25), kmv(640, 680))),
                 ('mihai', 'n63', cam(28.70, 44.14, kmv(80, 68)), cam(28.72, 44.15, kmv(62, 54))),
                 ('moldova', 'n64', cam(28.0, 46.9, kmv(1100, 950)), cam(28.3, 47.0, kmv(900, 800))),
                 ('narva2', 'n65', cam(28.2008, 59.3750, kmv(0.78, 0.60)), cam(28.2010, 59.3750, kmv(0.92, 0.70))),
                 ('button', 'n66', EU_A, EU_B),
                 ('poll', 'n67', EU_B, EU_A)])]
for k, (ch, subs) in enumerate(_CH):
    nxt = _CH[k + 1][0] if k + 1 < len(_CH) else None
    SCENES.append(dict(id=ch, t0=S(ch), t1=S(subs[0][1]), card=True))
    for q, (sid, first, a, b) in enumerate(subs):
        end = S(subs[q + 1][1]) if q + 1 < len(subs) else (S(nxt) if nxt else TOTAL + 1)
        if sid == 'bridge': end = S('tv1a') - 0.35
        t0_ = S(first) - (0.35 if sid == 'birth' else 0)
        SCENES.append(dict(id=sid, t0=t0_, t1=end, a=a, b=b, poi=None))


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
    y = 500 if V else (206 if side == 'r' else 250)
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
        val = (f'{v / 1e6:.0f}M' if abs(v1) >= 1e7 else f'{v / 1e6:.2f}M' if abs(v1) >= 1e6 else f'{v:.1f}' if v1 != int(v1) else fmt(v)) + suf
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
FACTOR = {'open': 0.5, 'openforest': 0.45, 'newborn': 0.85, 'schuman': 0.45, 'nophoto': 0.13, 'narva': 0.45, 'bridge': 0.04, 'narva2': 0.04, 'birth': 0.8, 'brussels': 0.32, 'press': 0.45,
          'num1': 0.6, 'num2': 0.6, 'num3': 0.6, 'num4': 0.6, 'janis': 0.5, 'forest': 0.35, 'old22': 0.45, 'road': 0.55, 'hands': 0.4, 'parade': 0.18, 'ny': 0.24, 'ny2': 0.22, 'table': 0.28,
          'mihai': 0.42, 'moldova': 0.6, 'button': 0.7, 'poll': 0.6, 'photo': 0.55}
FEDS = ('newborn', 'birth', 'calls', 'num1', 'num2', 'num3', 'num4', 'three', 'order', 'road', 'launch', 'photo', 'answer', 'moldova', 'button', 'poll', 'press', 'janis', 'open', 'openforest', 'narva')


def fills_for(t, sid):
    if sid == 'twomays':
        return [({'RUS'}, REDC, 0.26 * fade_in(t, W_('n2', 'Moscow', 0.35), 0.6))]
    if sid == 'schuman':
        k = fade_in(t, W_('n4', 'France', 0.05), 0.5); q = fade_in(t, S('n5'), 0.8)
        return [({'FRA'}, BLUE, 0.34 * k), ({'DEU'}, (200, 160, 60), 0.34 * k * (1 - q)), ({'DEU'}, BLUE, 0.34 * q)]
    if sid == 'narva':
        k = fade_in(t, S('n10'), 0.8) if t > S('n10') else 0.35
        return [({'EST', 'LVA'}, BLUE, 0.28 * k), ({'RUS'}, REDC, 0.20)]
    if sid == 'old22':
        return [({'FRA'}, BLUE, 0.30), ({'DEU'}, REDC, 0.34 * fade_in(t, W_('n37', 'Germany', 0.42), 0.4)), ({'ROU'}, GREEN, 0.28)]
    if sid in ('answer', 'launch'): return [(FED, BLUE, 0.26), ({'RUS'}, REDC, 0.24), ({'BLR'}, REDC, 0.16)]
    if sid in ('three', 'vilnius'):
        k = fade_in(t, S('lv1'), 0.5) if sid == 'three' else 1
        return [(FED, BLUE, 0.24), ({'RUS'}, REDC, 0.22), ({'BLR'}, REDC, 0.16 * k)]
    if sid == 'moldova':
        return [(FED, BLUE, 0.34), ({'MDA'}, (245, 200, 80), (0.35 + 0.15 * math.sin(t * 5)) * fade_in(t, W_('n64', 'Moldova', 0.3), 0.3))]
    if sid in ('num4', 'num2'): return [(FED, BLUE, 0.42), ({'RUS'}, REDC, 0.24)]
    if sid == 'follow': return [({'RUS'}, REDC, 0.12)]
    if sid in ('open', 'openforest', 'janis', 'press'): return [(FED, BLUE, 0.20), ({'RUS'}, REDC, 0.16)]
    if sid in FEDS: return [(FED, BLUE, 0.42)]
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
    k_l = FACTOR.get(sid, 0.8)
    if sid == 'vilnius':                                            # Rūta's hand on the switch: the light trembles, then stays
        k_l = 0.75 * (1 - 0.55 * fade_in(t, T_HAND, 0.4) * (1 - fade_in(t, T_ON, 0.5)))
    L = lights.astype(np.float32) * (k_l / 120.0)
    f = fr.astype(np.float32) / 255 + L
    fr = (np.clip(f, 0, 1) * 255).astype(np.uint8)
    cv2.polylines(fr, scr_polys(ALL, c), True, BORDER, 1, cv2.LINE_AA)
    glow = np.zeros_like(fr)
    if sid in FEDS or sid == 'vilnius':                             # the new border: one bright line around the twenty
        ps = scr_polys(FED, c)
        cv2.polylines(fr, ps, True, (130, 175, 255), 2, cv2.LINE_AA)
        cv2.polylines(glow, ps, True, (48, 88, 184), 3, cv2.LINE_AA)
    scene_fx(fr, glow, sid, t, c)
    fr = cv2.add(fr, cv2.GaussianBlur(glow, (0, 0), 9 if V else 8))
    fr = rotate(fr, scene_angle(sc, t))
    dim = 0.0
    if sid in ('brussels', 'table', 'ny', 'ny2', 'parade'): dim = 0.30
    if sid == 'forest': dim = 0.45
    if sid == 'photo': dim = 0.25
    if dim > 0: fr = (fr.astype(np.float32) * (1 - dim)).astype(np.uint8)
    if sid in ('twomays', 'schuman', 'nophoto'):                    # real history: slightly desaturated
        g = fr.mean(2, keepdims=True); fr = (fr.astype(np.float32) * 0.62 + g * np.array([1.06, 1.0, 0.90], np.float32) * 0.38).clip(0, 255).astype(np.uint8)
    fr = (fr.astype(np.float32) * VIG).astype(np.uint8)
    if sid == 'birth' and t < S('tv1a') + 0.6:                      # midnight: a short blue flash
        k = 0.35 * (1 - ease((t - S('tv1a') + 0.35) / 0.95))
        fr = (fr.astype(np.float32) * (1 - k) + np.array([70, 135, 255], np.float32) * k).astype(np.uint8)
    overlays(fr, t, sid, c)
    return fr


def pulse(fr, x, y, t, col, r=70, n=2):
    for k in range(n):
        q = ((t * 45 + k * r / n) % r)
        cv2.circle(fr, (int(x), int(y)), int(q) + 10, tuple(int(v * (1 - q / r)) for v in col), 2, cv2.LINE_AA)


def dot(fr, glow, x, y, r, col, g=1.0):
    cv2.circle(fr, (int(x), int(y)), int(r), col, -1, cv2.LINE_AA)
    if g > 0: cv2.circle(glow, (int(x), int(y)), int(r * 1.7), tuple(int(v * 0.6 * g) for v in col), -1, cv2.LINE_AA)


def _local(p, ang):
    ca, sa = math.cos(ang), math.sin(ang); kx = 111.32 * math.cos(math.radians(p[1]))
    return lambda a, b: (p[0] + (a * ca - b * sa) / kx, p[1] + (a * sa + b * ca) / 110.57)


# ---- fireworks: added light, never paint
FWC = [(255, 205, 95), (255, 236, 180), (255, 255, 255), (255, 150, 120), (255, 180, 70)]


def fireworks(fr, glow, pts, t, size, period=1.9, amt=1.0, n=22):
    lay = np.zeros_like(fr)
    for i, (x, y) in enumerate(pts):
        if not on_screen(x, y, 80): continue
        ph = t / period + (i * 0.618) % 1; k = int(ph); u = ph - k
        rng = np.random.default_rng(1000 * i + k); dx, dy = rng.normal(0, size * 0.5, 2); col = FWC[int(rng.integers(len(FWC)))]
        r = size * (0.6 + 0.6 * rng.random()) * ease(min(1, u * 1.7)); fa = amt * min(1, 1.9 * max(0, 1 - u) ** 1.1)
        for q in range(int(n * 1.7)):
            an = rng.random() * math.tau; rr = r * math.sqrt(0.08 + 0.92 * rng.random()); g_ = size * 0.55 * u * u
            tip = (x + dx + rr * math.cos(an), y + dy - size * 0.5 + rr * math.sin(an) + g_)
            tail = (x + dx + 0.55 * rr * math.cos(an), y + dy - size * 0.5 + 0.55 * rr * math.sin(an) + 0.45 * g_)
            cv2.line(lay, (int(tail[0]), int(tail[1])), (int(tip[0]), int(tip[1])), tuple(int(v * fa * 0.55) for v in col), 1 if size < 80 else 2, cv2.LINE_AA)
            cv2.circle(lay, (int(tip[0]), int(tip[1])), 2 if size < 80 else 4, tuple(int(v * fa) for v in col), -1, cv2.LINE_AA)
        if u < 0.15: cv2.circle(lay, (int(x + dx), int(y + dy - size * 0.5)), int(size * 0.12), (255, 250, 235), -1, cv2.LINE_AA)
    fr[:] = cv2.add(fr, lay); glow[:] = cv2.add(glow, (lay * 0.8).astype(np.uint8))


# ---- the bridge of Narva: schematic, true to scale (river ~150 m wide), two fortresses, one stage
def streets(fr, c, f, side, seed):
    rng = np.random.default_rng(seed)
    x0, x1 = (-2.0, -0.16) if side < 0 else (0.16, 2.0)
    for k in range(-8, 9):
        a = (x0, k * 0.13), (x1, k * 0.13)
        cv2.line(fr, *[tuple(int(v) for v in scr(*f(*q), c)) for q in a], (44, 52, 70), 12, cv2.LINE_AA)
        xx = (x1 if side < 0 else x0) + side * abs(k) * 0.17
        a = (xx, -1.2), (xx, 1.2)
        cv2.line(fr, *[tuple(int(v) for v in scr(*f(*q), c)) for q in a], (44, 52, 70), 12, cv2.LINE_AA)
    for a, b, v in rng.random((520, 3)):
        a = side * (0.18 + 0.9 * a); b = -0.8 + 1.6 * b
        if abs((b / 0.13) - round(b / 0.13)) < 0.14: continue
        x, y = scr(*f(a, b), c)
        if on_screen(x, y): cv2.rectangle(fr, (int(x) - 3, int(y) - 3), (int(x) + 3, int(y) + 3), (150, 120, 70) if v > 0.5 else (92, 84, 70), -1)


def fort(fr, c, f, x, y, w, h, col):
    q = [scr(*f(x + a * w / 2, y + b * h / 2), c) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    q = np.round(q).astype(np.int32)
    cv2.fillPoly(fr, [q], (50, 54, 62), cv2.LINE_AA); cv2.polylines(fr, [q], True, col, 3, cv2.LINE_AA)
    for p in q: cv2.circle(fr, tuple(int(v) for v in p), 11, col, -1, cv2.LINE_AA)


def bridge(fr, glow, c, t, party=1.0, flag_t=None, officer=0.0):
    f = _local(NARVA, 0.0)
    fr[:] = (fr * 0.35 + np.array([16, 20, 30]) * 0.65).astype(np.uint8)
    streets(fr, c, f, -1, 5); streets(fr, c, f, 1, 6)
    yy = np.linspace(-1.2, 1.2, 40); wob = lambda b: 0.02 * math.sin(b * 5)
    L = [scr(*f(-0.075 + wob(b), b), c) for b in yy]; R = [scr(*f(0.075 + wob(b), b), c) for b in yy]
    cv2.fillPoly(fr, [np.round(L + R[::-1]).astype(np.int32)], (18, 40, 78), cv2.LINE_AA)
    for i in range(46):                                             # the water moves
        b = -0.7 + 1.4 * ((i * 0.618 + t * 0.012) % 1); a = -0.06 + 0.12 * ((i * 0.377) % 1) + wob(b)
        x, y = scr(*f(a, b), c); cv2.line(fr, (int(x), int(y)), (int(x + 26), int(y)), (46, 78, 128), 2, cv2.LINE_AA)
    fort(fr, c, f, -0.125, -0.10, 0.07, 0.07, (150, 190, 255)); fort(fr, c, f, 0.145, -0.11, 0.10, 0.06, (225, 120, 105))
    p0, p1 = scr(*f(-0.12, 0), c), scr(*f(0.12, 0), c)
    cv2.line(fr, tuple(map(int, p0)), tuple(map(int, p1)), (92, 98, 112), 34, cv2.LINE_AA); cv2.line(fr, tuple(map(int, p0)), tuple(map(int, p1)), (170, 176, 188), 2, cv2.LINE_AA)
    # the stage on the Russian side, aimed at the other bank
    if party > 0:
        sx, sy = scr(*f(0.105, 0.13), c)
        lay = np.zeros_like(fr)
        for k in range(5):
            an = math.pi + 0.55 * math.sin(t * 1.1 + k * 1.3) + (k - 2) * 0.16; ln = 0.62 * W if not V else 0.8 * W
            q = np.array([(sx, sy), (sx + ln * math.cos(an - 0.03), sy + ln * math.sin(an - 0.03)), (sx + ln * math.cos(an + 0.03), sy + ln * math.sin(an + 0.03))])
            col = [(120, 34, 28), (110, 80, 30), (90, 40, 90), (110, 80, 30), (120, 34, 28)][k]
            cv2.fillPoly(lay, [np.round(q).astype(np.int32)], tuple(int(v * 0.75 * party) for v in col), cv2.LINE_AA)
        fr[:] = cv2.add(fr, lay)
        for k in range(4):
            q = (t * 90 + 80 * k) % 320
            cv2.ellipse(fr, (int(sx), int(sy)), (int(q), int(q)), 0, 120, 240, tuple(int(v * (1 - q / 320) * party) for v in (255, 110, 90)), 3, cv2.LINE_AA)
        rect(fr, sx - 12, sy - 40, sx + 12, sy + 40, (225, 60, 50), party)
        ex, ey = scr(*f(-0.115, 0.15), c)
        for k in range(3):
            q = (t * 80 + 60 * k) % 180
            cv2.ellipse(fr, (int(ex), int(ey)), (int(q), int(q)), 0, -60, 60, tuple(int(v * (1 - q / 180) * party) for v in (120, 170, 255)), 2, cv2.LINE_AA)
        rect(fr, ex - 9, ey - 26, ex + 9, ey + 26, (90, 150, 255), party)
    rng = np.random.default_rng(3)
    for i in range(170):                                            # people on the Estonian promenade
        b = 0.05 + 0.33 * rng.random(); a = -0.094 - 0.018 * rng.random() + wob(b)
        x, y = scr(*f(a, b), c); cv2.circle(fr, (int(x), int(y)), 4, (225, 205, 160) if i % 3 else (170, 190, 230), -1, cv2.LINE_AA)
    for i in range(40):                                             # forty soldiers, eleven countries
        a = -0.093 + 0.0052 * (i % 8); b = -0.011 + 0.0055 * (i // 8)
        x, y = scr(*f(a, b), c); dot(fr, glow, x, y, 5, GREEN, 0.5)
    lx, ly = scr(*f(-0.045, 0), c); dot(fr, glow, lx, ly, 8, (235, 255, 240)); pulse(fr, lx, ly, t, GREEN, 80)
    rx, ry = scr(*f(0.062, 0), c)
    if officer > 0: dot(fr, glow, rx, ry, 8, (255, 120, 100)); pulse(fr, rx, ry, t, RED_, 80)
    return (lx, ly), (rx, ry), scr(*f(-0.125, -0.10), c), scr(*f(0.145, -0.11), c)


TRAIN = [(44.5, 57.6), (41.0, 57.3), (38.9, 56.9), (35.9, 56.85), (33.0, 56.6), (30.5, 56.33), (29.3, 56.55), F1]
TR2 = [(38.5, 54.2), (34.4, 53.25), (31.0, 52.45), F2]
TR3 = [(31.5, 59.4), (28.4, 59.72), (25.0, 59.95), (21.5, 58.9), (20.0, 57.0), (19.4, 55.2), (19.95, 54.66), F3]
ROAD = [MOURM, (6.9, 49.22), (8.6, 50.05), (10.9, 50.95), (13.6, 51.1), (15.0, 51.15), (17.1, 51.1), (21.0, 52.2), (23.0, 54.05), (25.2, 54.75), (27.0, 56.35)]
RAIL22 = [MOURM, (6.0, 49.1), (7.7, 48.6), (11.5, 48.2), (16.3, 48.2), (19.1, 47.5), (21.9, 47.05), (25.0, 45.9)]


def wagons(fr, glow, c, path, u, n=9, gap=0.012, sz=7):
    q = [scr(lo, la, c) for lo, la in path]
    cv2.polylines(fr, [np.round(np.array(q)).astype(np.int32)], False, (120, 90, 90), 3, cv2.LINE_AA)
    for k in range(n - 1, -1, -1):
        if u - gap * k < 0: continue
        x, y = scr(*path_pt(path, u - gap * k), c)
        if on_screen(x, y): dot(fr, glow, x, y, sz if k == 0 else sz - 2, (255, 110, 90) if k else (255, 225, 205))
    return scr(*path_pt(path, u), c)


def ring(fr, c, p, km, col, a=1.0):
    x, y = scr(*p, c); r = km * km_px(p[1], c)
    cv2.circle(fr, (int(x), int(y)), int(r), tuple(int(v * a) for v in col), 2, cv2.LINE_AA)


def scene_fx(fr, glow, sid, t, c):
    BL, RD = (60, 130, 245), RED_
    def pt(p, txt, side='r', col=BL, sz=P - 2, a=1.0):
        x, y = scr(*p, c)
        if a > 0 and on_screen(x, y): pin(fr, x, y, txt, sz, side, color=col, alpha=a)
        return x, y
    def forest(p, txt, side, a=1.0, r=110):
        x, y = pt(p, txt, side, RD, P - 2, a)
        if a > 0 and on_screen(x, y): dot(fr, glow, x, y, 8, (255, 120, 100)); pulse(fr, x, y, t, RD, r, 3)
    caps = lambda: [scr(*p, c) for p in CAP.values()]
    if sid in ('open', 'openforest'):
        u = 1 if sid == 'openforest' else 0.90 + 0.10 * ease(t / max(T_STOP, 0.5))
        x, y = wagons(fr, glow, c, TRAIN, u, 9, 0.004 if sid == 'open' else 0.0022, 9)
        pulse(fr, x, y, t, RD, 130, 3); pin(fr, x, y, 'TRAIN WITHOUT A NUMBER', P - 2, 'r' if not V else 'b', color=RD)
        if sid == 'open': x, y = pt(REZ, 'JĀNIS · LATVIA', 'l' if not V else 'b', GREEN, P - 2); pulse(fr, x, y, t, GREEN, 90)
    if sid == 'newborn':
        fireworks(fr, glow, caps(), t, 46, amt=1.0 if t < W_('c0b', 'thirty', 0.35) else 0.55)
        k = fade_in(t, W_('c0b', 'thirty', 0.35), 0.3)
        if k > 0: forest(F1, 'TRAIN · 30 KM FROM THE BORDER' if not V else 'TRAIN', 'r' if not V else 'b', k, 150)
    if sid == 'twomays':
        k = fade_in(t, W_('n2', 'Moscow', 0.35), 0.4)
        x, y = pt(BERLIN, 'BERLIN · STILL 8 MAY' if not V else 'BERLIN · 8 MAY', 'l' if not V else 'b', (220, 225, 235), P - 4, fade_in(t, W_('n2', 'Germany', 0.15), 0.4))
        x, y = pt(MOSCOW, 'MOSCOW · ALREADY 9 MAY' if not V else 'MOSCOW · 9 MAY', 'b', RD, P - 4, k)
        if k > 0: pulse(fr, x, y, t, RD, 120)
    if sid == 'schuman':
        x, y = pt(PARIS, 'PARIS · 18:00', 'l' if not V else 'b', BL, P - 2); pulse(fr, x, y, t, BL, 100)
        k = fade_in(t, W_('n4', 'coal', 0.35), 0.4)
        for i, p in enumerate(((7.0, 51.5), (6.9, 49.3), (6.1, 49.35), (7.6, 51.6), (3.0, 50.4))):
            if k > 0: x, y = scr(*p, c); dot(fr, glow, x, y, 8 + 2 * math.sin(t * 3 + i), (255, 170, 80), k)
    if sid == 'nophoto': x, y = pt((2.318, 48.861), "QUAI D'ORSAY", 'b', AMBER, P - 2); pulse(fr, x, y, t, AMBER, 90)
    if sid == 'narva':
        x, y = pt(NARVA, 'NARVA', 'l' if not V else 't', GREEN, P); pulse(fr, x, y, t, GREEN, 100)
        k = fade_in(t, S('n8') + 0.4, 0.4)
        pt((28.36, 59.30) if V else (28.32, 59.33), 'RUSSIA', 'b' if V else 'r', RD, P - 2, k)
        for q0 in range(3):
            q = (t * 60 + 50 * q0) % 150
            if k > 0: cv2.ellipse(fr, (int(x) + 12, int(y)), (int(q), int(q)), 0, 110, 250, tuple(int(v * (1 - q / 150)) for v in RD), 3, cv2.LINE_AA)
    if sid == 'bridge':
        a, b, h1, h2 = bridge(fr, glow, c, t, 1.0, None, fade_in(t, S('n12'), 0.3))
        pin(fr, a[0], a[1], 'LENA', P - 2, 't', color=GREEN)
        if t >= S('n12'): pin(fr, b[0], b[1], 'RUSSIAN OFFICER', P - 6, 'b', color=RD, alpha=fade_in(t, S('n12'), 0.3))
        pin(fr, h1[0], h1[1], 'ESTONIA', P - 6, 'b', color=BL); pin(fr, h2[0], h2[1], 'RUSSIA', P - 6, 'b', color=RD)
    if sid == 'narva2':
        t_end = W_('n65', 'moment', 0.45); q = 1 - fade_in(t, t_end, 0.5)
        a, b, h1, h2 = bridge(fr, glow, c, t, q, None, 1.0)
        pin(fr, a[0], a[1], 'LENA', P - 2, 't', color=GREEN)
    if sid == 'birth': fireworks(fr, glow, caps(), t, 52, 1.7)
    if sid in ('brussels', 'table'):
        x, y = pt(BRUX, 'BRUSSELS', 'b', BL, P - 2); pulse(fr, x, y, t, BL, 120)
    if sid == 'calls':
        b = scr(*BRUX, c); pt(BRUX, 'BRUSSELS', 'b', BL, P - 2)
        for t0, p, col in ((S('n16') + 0.6, (W + 60, H * 0.45), (255, 214, 120)), (S('n18') + 0.2, (-60, H * 0.52), (120, 175, 255))):
            u = ease((t - t0) / 1.1)
            if t < t0: continue
            pth = bez(p, b, 0.12, 60); m = max(2, int(60 * u)); dashed(fr, [tuple(w) for w in pth[:m:2]], col, 3, 10); dot(fr, glow, *pth[m - 1], 7, col)
        k = fade_in(t, S('n19'), 0.4)
        x, y = pt(MOSCOW, 'MOSCOW · SILENT', 'b' if V else 'l', RD, P - 2, k)
        if k > 0: x_mark(fr, x, y, 16)
    if sid == 'press':
        x, y = pt(REZ, 'A BOY · LATVIA', 'l' if not V else 'b', GREEN, P); pulse(fr, x, y, t, GREEN, 120, 3)
        pt(F1, 'TRAIN', 'r' if not V else 't', RD, P - 4)
    if sid.startswith('num') or sid in ('photo', 'button', 'poll'):
        for p in caps(): dot(fr, glow, *p, 5, (190, 215, 255), 0.7)
    if sid == 'num4':
        k = fade_in(t, W_('n27', 'Russia', 0.2), 0.3); rng = np.random.default_rng(5)
        for i in range(int(330 * ease((t - W_('n27', 'Russia', 0.2)) / 2.0))):       # one dot = about 13 warheads
            x, y = scr(31 + 26 * rng.random(), 51 + 13 * rng.random(), c); cv2.circle(fr, (int(x), int(y)), 3, (255, 110, 90), -1, cv2.LINE_AA)
        k = ease((t - W_('n27', 'France', 0.5)) / 0.8)
        for i in range(int(22 * k)):
            x, y = scr(0.2 + 5.0 * rng.random(), 45 + 3.8 * rng.random(), c); dot(fr, glow, x, y, 4, (150, 200, 255), 0.6)
    if sid == 'janis':
        x, y = pt(REZ, 'JĀNIS · 19', 'l' if not V else 'b', GREEN, P); pulse(fr, x, y, t, GREEN, 110)
        rng = np.random.default_rng(9)
        for ln in ([(24.1, 56.95), (25.7, 56.6), REZ, (27.8, 56.55)], [(26.5, 55.9), REZ, (27.95, 57.05)], [REZ, (29.0, 56.4), (30.5, 56.33)]):
            draw_line_geo(fr, ln, c, (120, 130, 150), 2)
            for q in range(2):
                x, y = scr(*path_pt(ln, (t * 0.03 + 0.5 * q + 0.2) % 1), c); dot(fr, glow, x, y, 5, (150, 225, 170), 0.6)
    if sid == 'follow':
        u = 0.36 + 0.50 * (t - S('n32')) / (E('n32') - S('n32')); x, y = wagons(fr, glow, c, TRAIN, u, 8, 0.008, 8)
        for i, q in enumerate((0.40, 0.52, 0.64, 0.76, 0.88)):
            if u >= q:
                a, b = scr(*path_pt(TRAIN, q), c); s = 30; k = fade_in(t, S('n32') + (q - 0.36) / 0.50 * (E('n32') - S('n32')), 0.2)
                cv2.rectangle(fr, (int(a - s), int(b - s)), (int(a + s), int(b + s)), tuple(int(v * k) for v in AMBER), 2, cv2.LINE_AA)
                blit(fr, text_spr(f'SAT {i + 1}', 'mono', 18, AMBER, 500), a, b + s + 6, k, 'ct')
        pt(REZ, 'JĀNIS', 'b', GREEN, P - 4)
    if sid == 'forest': forest(F1, '30 KM FROM THE BORDER', 'b' if V else 'r')
    if sid == 'three':
        pt(REZ, 'JĀNIS', 'l' if not V else 'b', GREEN, P - 4)
        forest(F1, 'FOREST 1', 'r' if not V else 't')
        k = fade_in(t, S('lv1') + 0.3, 0.3); forest(F2, 'FOREST 2 · BELARUS', 'b', k)
        k = fade_in(t, S('lv1') + 1.2, 0.3); forest(F3, 'FOREST 3 · KALININGRAD', 'b' if V else 'l', k)
        if t >= S('lv1'): draw_line_geo(fr, TR2, c, (120, 90, 90), 2); draw_line_geo(fr, TR3, c, (120, 90, 90), 2)
    if sid == 'order':
        pt(MOURM, 'FRANCE', 'b', BL, P - 2); forest(F1, 'FOREST 1', 't')
        u = ease((t - W_('n36', 'France', 0.6)) / 2.0)
        if u > 0:
            m = max(2, int(60 * u)); dashed(fr, [scr(*path_pt(ROAD, q / 60), c) for q in range(m)], (120, 175, 255), 4, 12)
    if sid == 'old22':
        t_st = W_('n37', 'stopped', 0.45); t_tr = W_('n37', 'train', 0.95) - 0.6
        pt(MOURM, 'FRANCE', 'l' if not V else 'b', BL, P - 2); pt((25.0, 45.9), 'ROMANIA', 'b', GREEN, P - 2)
        u = min(0.105, 0.105 * ease((t - W_('n37', 'France', 0.2)) / 2.0))
        if t >= t_tr:
            u2 = 0.02 + 0.9 * ease((t - t_tr) / 3.0); wagons(fr, glow, c, RAIL22, u2, 6, 0.02, 7)
        else:
            for q in range(6):
                x, y = scr(*path_pt(RAIL22, max(0, u - 0.012 * q)), c); dot(fr, glow, x, y, 6, (150, 200, 255), 0.7)
        if t_st <= t < t_tr:
            x, y = scr(6.9, 49.1, c); x_mark(fr, x + 20, y, 34, RED_, 9); pin(fr, x + 20, y, '12 TONNES PER AXLE', P - 4, 'r', color=RD)
    if sid == 'road':
        stop = 0.33; u = min(stop, 0.03 + (stop - 0.03) * ease((t - S('n38') - 0.3) / (S('n39') - S('n38'))))
        dashed(fr, [scr(*path_pt(ROAD, q / 60), c) for q in range(61)], (90, 130, 200), 3, 12)
        for q in range(10):
            x, y = scr(*path_pt(ROAD, max(0, u - 0.008 * q)), c); dot(fr, glow, x, y, 7, (170, 210, 255), 0.7)
        if t >= S('n39'):
            x, y = scr(*path_pt(ROAD, stop), c); pin(fr, x, y, 'FIRST FUEL STOP', P - 2, 'b', color=AMBER, alpha=fade_in(t, S('n39'), 0.3)); pulse(fr, x, y, t, AMBER, 110)
    if sid == 'hands':
        x, y = pt((14.2, 51.2), 'FUEL STOP · 12:00' if t >= S('n42') else 'FUEL STOP', 'b', GREEN if t >= S('n42') else AMBER, P - 2); pulse(fr, x, y, t, GREEN if t >= S('n42') else AMBER, 110)
    if sid == 'parade':
        x, y = pt((37.62, 55.754), 'RED SQUARE · 10:00', 'b', RD, P - 2); pulse(fr, x, y, t, RD, 130, 3)
    if sid in ('launch', 'answer', 'photo'):
        for i, (p, nm, sd) in enumerate(((F1, 'FOREST 1', 'r' if not V else 't'), (F2, 'FOREST 2', 'b'), (F3, 'FOREST 3', 'l' if not V else 'b'))):
            forest(p, nm, sd, 1.0, 100)
        if sid != 'photo':
            for i, (a, b) in enumerate((((36.5, 55.9), F1), ((35.5, 55.0), F2), ((20.9, 54.9), F3))):
                pth = bez(scr(*a, c), scr(*b, c), 0.12 if i else -0.12, 60); u = ease((t - (S('n47') if sid == 'launch' else S('ru2') - 3) - 0.8 - 0.4 * i) / 3.0)
                m = max(2, int(60 * u))
                if i < 2 and u > 0: dashed(fr, [tuple(w) for w in pth[:m:2]], (255, 130, 100), 3, 9)
                for q in range(4):
                    if u > 0: x, y = pth[max(0, m - 1 - 3 * q)]; launcher(fr, x, y, 13, (255, 200, 180))
        if sid == 'answer':
            x, y = pt(MOSCOW, 'MOSCOW · 21:00', 'r' if not V else 't', RD, P - 2)
            for p in (F1, F2, F3): ring(fr, c, p, 500, (190, 60, 50), 0.8)
    if sid in ('ny', 'ny2'): x, y = pt(NY, 'UNITED NATIONS', 'b', (255, 255, 255), P - 2); pulse(fr, x, y, t, (180, 200, 235), 110)
    if sid == 'vilnius':
        a, b = scr(*F1, c), scr(*VILNIUS, c); forest(F1, 'FOREST 1', 't')
        pth = bez(a, b, 0.22, 90); k = W_('n60', 'three', 0.5); u = ease((t - k) / 1.6)
        if t >= k: m = max(2, int(90 * u)); dashed(fr, [tuple(w) for w in pth[:m:2]], (255, 120, 100), 3, 10); pt_m = pth[45]; blit(fr, text_spr('300 KM', 'mono', 28, (255, 200, 190), 500), pt_m[0] + 16, pt_m[1] - 14, fade_in(t, k + 0.8, 0.3))
        k = W_('n60', 'missile', 0.75)
        if t >= k:                                                  # a simulated flight, over and over: it always arrives
            q = pth[int(89 * (((t - k) / 4.0) % 1))]; dot(fr, glow, q[0], q[1], 8, (255, 235, 220)); 
        on = 1 - 0.75 * fade_in(t, T_HAND, 0.4) * (1 - fade_in(t, T_ON, 0.4))
        x, y = b; cv2.circle(glow, (int(x), int(y)), int(58 * on), (255, 200, 110), -1, cv2.LINE_AA); cv2.circle(fr, (int(x), int(y)), 9, tuple(int(v * on) for v in (255, 240, 200)), -1, cv2.LINE_AA)
        pin(fr, x, y, 'RŪTA · VILNIUS', P, 'b', color=GREEN)
    if sid == 'mihai':
        x, y = pt((28.655, 44.125), 'MIHAI · CRANE 7', 'r' if not V else 'b', GREEN, P); pulse(fr, x, y, t, GREEN, 100)
        fireworks(fr, glow, [scr(28.63 + 0.05 * i, 44.17 + 0.012 * (i % 3), c) for i in range(-1, 4)], t, 130, 2.1, 0.9, 30)
    if sid == 'moldova':
        k = fade_in(t, W_('n64', 'Moldova', 0.3), 0.3); x, y = pt(CHIS, 'MOLDOVA', 'r' if not V else 'b', (245, 200, 80), P, k)
        if k > 0: pulse(fr, x, y, t, (245, 200, 80), 130, 3)
    if sid in ('button', 'poll'):
        for p in (F1, F2, F3): x, y = scr(*p, c); dot(fr, glow, x, y, 7, (255, 120, 100)); pulse(fr, x, y, t, RD, 80)


# ------------------------------------------------------------------ drawn objects
def tank(fr, x, y, s, col, a=1.0):
    ov = fr.copy(); I = lambda q: np.round(np.array(q) * s + (x, y)).astype(np.int32)
    cv2.fillPoly(ov, [I([(-1.0, 0.05), (1.0, 0.05), (1.15, 0.28), (0.95, 0.55), (-0.95, 0.55), (-1.15, 0.28)])], col, cv2.LINE_AA)
    cv2.fillPoly(ov, [I([(-0.45, -0.32), (0.35, -0.32), (0.55, 0.0), (-0.6, 0.0)])], col, cv2.LINE_AA)
    cv2.line(ov, tuple(I((0.4, -0.18))), tuple(I((1.6, -0.26))), col, max(2, int(s * 0.10)), cv2.LINE_AA)
    for k in range(5): cv2.circle(ov, tuple(I((-0.72 + 0.36 * k, 0.36))), max(1, int(s * 0.12)), (14, 18, 26), -1, cv2.LINE_AA)
    cv2.addWeighted(ov, a, fr, 1 - a, 0, fr)


def launcher(fr, x, y, s, col, a=1.0):
    ov = fr.copy() if a < 1 else fr; I = lambda q: np.round(np.array(q) * s + (x, y)).astype(np.int32)
    cv2.fillPoly(ov, [I([(-1.3, -0.3), (0.75, -0.3), (0.75, 0.25), (-1.3, 0.25)])], col, cv2.LINE_AA)
    cv2.fillPoly(ov, [I([(0.82, -0.2), (1.2, -0.2), (1.35, 0.05), (1.35, 0.25), (0.82, 0.25)])], col, cv2.LINE_AA)
    for k in (-1.0, -0.6, 0.45, 1.05): cv2.circle(ov, tuple(I((k, 0.33))), max(1, int(s * 0.17)), col, -1, cv2.LINE_AA)
    if a < 1: cv2.addWeighted(ov, a, fr, 1 - a, 0, fr)


def _fed_sprite(w=480, h=300):
    im = np.zeros((h, w, 4), np.uint8); im[:] = (24, 52, 140, 255)
    cx, cy, R = w / 2, h / 2, h * 0.34
    for k in range(20):
        a = math.tau * k / 20 - math.pi / 2; x, y = cx + R * math.cos(a), cy + R * math.sin(a); q = []
        for j in range(10): r = (h * 0.045) * (1 if j % 2 == 0 else 0.42); b = -math.pi / 2 + j * math.pi / 5; q.append((x + r * math.cos(b), y + r * math.sin(b)))
        cv2.fillPoly(im, [np.round(q).astype(np.int32)], (255, 214, 70, 255), cv2.LINE_AA)
    return im


if not os.path.exists(os.path.join(HERE, 'assets/flags/fed.png')):
    Image.fromarray(_fed_sprite()[:, :, :3]).save(os.path.join(HERE, 'assets/flags/fed.png'))
_FED = _fed_sprite()


def fedflag(fr, x, y, w, t, a=1.0):
    """the flag of the Federation (fictional): twenty stars in one circle, waving"""
    if a <= 0: return
    s = cv2.resize(_FED, (int(w), int(w * 0.625)), interpolation=cv2.INTER_AREA); h = s.shape[0]; pad = int(w * 0.04)
    s = cv2.copyMakeBorder(s, pad, pad, 0, 0, cv2.BORDER_CONSTANT, value=(24, 52, 140, 0))
    X, Y = np.meshgrid(np.arange(s.shape[1], dtype=np.float32), np.arange(s.shape[0], dtype=np.float32))
    ph = X / w * 7 - t * 3.2; dy = pad * 0.8 * np.sin(ph) * (0.25 + 0.75 * X / w)
    s = cv2.remap(s, X, (Y + dy).astype(np.float32), cv2.INTER_LINEAR, borderValue=(24, 52, 140, 0)).astype(np.float32)
    s[..., :3] *= (1 + 0.16 * np.cos(ph))[..., None]
    rect(fr, x - 8, y, x, y + h + pad * 2 + w * 0.35, (200, 205, 214), a)
    blit(fr, s.clip(0, 255).astype(np.uint8), x, y, a)


def _satpic(seed, n=520):
    """a synthetic satellite image: forest, railway, bunker, three fences, a train"""
    rng = np.random.default_rng(seed); im = np.zeros((n, n, 3), np.float32) + (44, 60, 46)
    for s, g in ((2, 16), (7, 12), (28, 14)):
        q = cv2.GaussianBlur(rng.normal(0, 1, (n, n)).astype(np.float32), (0, 0), s); im += (q / q.std() * g)[..., None] * np.array([0.8, 1.0, 0.75])
    im = im.clip(12, 150).astype(np.uint8).copy()
    ang = rng.uniform(-14, 14); M = cv2.getRotationMatrix2D((n * 0.56, n * 0.44), ang, 1); T = lambda pts: np.round(cv2.transform(np.array([pts], np.float32), M)[0]).astype(np.int32)
    B = lambda x0, y0, x1, y1: T([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])
    x0, y0, x1, y1 = n * 0.30, n * 0.20, n * 0.82, n * 0.66
    cv2.fillPoly(im, [B(x0 - 46, y0 - 46, x1 + 46, y1 + 46)], (104, 98, 80), cv2.LINE_AA)
    noise = rng.normal(0, 5, (n, n, 1)); im = (im + noise).clip(0, 255).astype(np.uint8).copy()
    road = T([(n * 0.56, y1 + 40), (n * 0.56, y0 + 60)]); cv2.line(im, tuple(road[0].tolist()), tuple(road[1].tolist()), (140, 134, 118), 14, cv2.LINE_AA)
    for k, d in enumerate((0, 19, 38)): cv2.polylines(im, [B(x0 - d, y0 - d, x1 + d, y1 + d)], True, (226, 224, 214), 2, cv2.LINE_AA)
    for bx, by, bw, bh in {11: ((0.38, 0.27, 0.13, 0.10), (0.62, 0.27, 0.13, 0.10), (0.50, 0.47, 0.17, 0.11)), 12: ((0.36, 0.30, 0.24, 0.12), (0.64, 0.46, 0.13, 0.13)), 14: ((0.36, 0.25, 0.10, 0.09), (0.51, 0.25, 0.10, 0.09), (0.66, 0.25, 0.10, 0.09), (0.38, 0.48, 0.14, 0.10))}[seed]:
        cv2.fillPoly(im, [B(n * bx + 9, n * by + 9, n * (bx + bw) + 9, n * (by + bh) + 9)], (38, 40, 34), cv2.LINE_AA); cv2.fillPoly(im, [B(n * bx, n * by, n * (bx + bw), n * (by + bh))], (150, 148, 138), cv2.LINE_AA)
    ry = n * 0.84; r = T([(-n * 0.3, ry), (n * 1.3, ry)])
    for o in (-4, 4): cv2.line(im, (int(r[0][0]), int(r[0][1]) + o), (int(r[1][0]), int(r[1][1]) + o), (70, 62, 56), 2, cv2.LINE_AA)
    for k in range(9):
        a = n * (0.18 + 0.075 * k); cv2.fillPoly(im, [B(a + 5, ry - 4, a + n * 0.066 + 5, ry + 13)], (24, 26, 22), cv2.LINE_AA); cv2.fillPoly(im, [B(a, ry - 9, a + n * 0.066, ry + 8)], (176, 92, 74) if k in (0, 8) else (150, 152, 156), cv2.LINE_AA)
    return cv2.flip(im, 1) if seed % 2 else im


SAT = {k: _satpic(k) for k in (11, 12, 14)}


def satcard(fr, x, y, w, seed, a, cap, marks=0.0, credit=None):
    if a <= 0: return
    im = cv2.resize(SAT[seed], (int(w), int(w)), interpolation=cv2.INTER_AREA); im = np.dstack([im, np.full(im.shape[:2], 255, np.uint8)])
    rect(fr, x - 6, y - 6, x + w + 6, y + w + 58, (6, 9, 15), 0.92 * a); blit(fr, im, x, y, a)
    fs = 24 if w > 380 else 18
    blit(fr, text_spr(cap, 'mono', fs, (255, 255, 255), 500), x + 8, y + w + 12, a)
    blit(fr, text_spr('SIMULATED IMAGE', 'mono', 16, (255, 214, 120), 500), x + w - 8, y + 8, a, 'rt')
    if credit: blit(fr, text_spr(credit, 'mono', 16, (190, 196, 206), 500), x + 8, y + 8, a)
    for k in range(4):
        cx_, cy_ = (x + 14 if k % 2 == 0 else x + w - 14), (y + 14 if k < 2 else y + w - 14)
        sx_, sy_ = (1 if k % 2 == 0 else -1), (1 if k < 2 else -1)
        cv2.line(fr, (int(cx_), int(cy_)), (int(cx_ + 26 * sx_), int(cy_)), (255, 255, 255), 2); cv2.line(fr, (int(cx_), int(cy_)), (int(cx_), int(cy_ + 26 * sy_)), (255, 255, 255), 2)


# ------------------------------------------------------------------ overlays
def _win(t, t0, t1, d=0.35): return fade_in(t, t0, d) * (1 - fade_in(t, t1 - d, d))


def versus(fr, t, title, rows, t0, t1, src):
    """bars on one common scale: (flag, name, value, text, t_appear, color)"""
    a = _win(t, t0, t1)
    if a <= 0: return
    w, rh = (1000, 92) if V else (800, 80); h = 96 + rh * len(rows) + 34; x, y = (40, 500) if V else (W - 840, 206)
    rect(fr, x, y, x + w, y + h, (6, 9, 15), 0.90 * a); rect(fr, x, y, x + w, y + 5, VBLUE, a)
    blit(fr, text_spr(title, 'osw', 40, (255, 255, 255), 600, track=1), x + 24, y + 16, a); blit(fr, text_spr(src, 'mono', 16, (150, 158, 172), 500), x + 24, y + h - 30, a)
    mx = max(r[2] for r in rows); x0 = x + (300 if V else 262); bw = w - (x0 - x) - (200 if V else 180)
    for i, (fl, nm, v, tx, ta, col) in enumerate(rows):
        k = fade_in(t, ta - 0.1, 0.25) * a; yy = y + 86 + i * rh
        if k <= 0: continue
        f = flag(fl, 36); blit(fr, f, x + 24, yy + 8, k); blit(fr, text_spr(nm, 'osw', 28, (225, 230, 238), 600), x + 24 + f.shape[1] + 14, yy + 6, k)
        u = ease((t - ta) / 0.9); rect(fr, x0, yy + 8, x0 + max(4, bw * v / mx * u), yy + 44, col, k)
        blit(fr, text_spr(tx, 'osw', 38, (255, 255, 255), 700), x0 + bw * v / mx * u + 14, yy - 2, k * fade_in(t, ta + 0.4, 0.3))


def calllog(fr, t, t0, t1, rows):
    a = _win(t, t0, t1)
    if a <= 0: return
    w, rh = (1000, 104) if V else (720, 96); h = 84 + rh * max(1, sum(1 for r in rows if t >= r[0])); x, y = (40, 500) if V else (W - w - 40, 206)
    rect(fr, x, y, x + w, y + h, (10, 14, 24), 0.93 * a); rect(fr, x, y, x + w, y + 5, GREEN, a)
    blit(fr, text_spr('EUROPE · ONE PHONE NUMBER', 'osw', 34, (255, 255, 255), 600, track=1), x + 24, y + 18, a); blit(fr, text_spr('SIMULATED', 'mono', 16, (150, 158, 172), 500), x + w - 22, y + 30, a, 'rt')
    for i, (ta, tm, who, note, col) in enumerate(rows):
        k = fade_in(t, ta, 0.3) * a; yy = y + 80 + i * rh
        if k <= 0: continue
        rg = t < ta + 1.4 and int(t * 6) % 2 == 0
        rect(fr, x + 14, yy, x + w - 14, yy + rh - 10, col, (0.34 if rg else 0.14) * k); cv2.circle(fr, (int(x + 52), int(yy + (rh - 10) / 2)), 18, col, -1, cv2.LINE_AA)
        blit(fr, text_spr(who, 'osw', 36, (255, 255, 255), 600), x + 90, yy + 4, k); blit(fr, text_spr(note, 'mono', 20, (205, 210, 220), 500), x + 90, yy + 52, k); blit(fr, text_spr(tm, 'osw', 36, col, 600), x + w - 34, yy + 20, k, 'rt')


def clocks(fr, t, t0, t1, items):
    a = _win(t, t0, t1)
    if a <= 0: return
    n = len(items); w = 1000 if V else 860; h = 400; x, y = (40, 500) if V else (W - w - 40, 206)
    rect(fr, x, y, x + w, y + h, (6, 9, 15), 0.90 * a); rect(fr, x, y, x + w, y + 5, VBLUE, a)
    blit(fr, text_spr('ONE BIRTH · THREE TIMES', 'osw', 34, (255, 255, 255), 600, track=1), x + w // 2, y + 16, a, 'ct')
    for i, (nm, hh, tx, ta) in enumerate(items):
        k = fade_in(t, ta, 0.3) * a; cx_, cy_, r = int(x + w * (i + 0.5) / n), y + 180, 94
        if k <= 0: continue
        ov = fr.copy(); cv2.circle(ov, (cx_, cy_), r, (24, 32, 50), -1, cv2.LINE_AA); cv2.circle(ov, (cx_, cy_), r, (190, 200, 220), 4, cv2.LINE_AA)
        for q in range(12): an = math.tau * q / 12; cv2.line(ov, (int(cx_ + (r - 14) * math.cos(an)), int(cy_ + (r - 14) * math.sin(an))), (int(cx_ + (r - 5) * math.cos(an)), int(cy_ + (r - 5) * math.sin(an))), (190, 200, 220), 3, cv2.LINE_AA)
        an = math.tau * hh / 12 - math.pi / 2; cv2.line(ov, (cx_, cy_), (int(cx_ + 52 * math.cos(an)), int(cy_ + 52 * math.sin(an))), (255, 255, 255), 8, cv2.LINE_AA)
        mn = -math.pi / 2 - math.tau * 0.10 * (1 - ease((t - ta) / 0.8)); cv2.line(ov, (cx_, cy_), (int(cx_ + 78 * math.cos(mn)), int(cy_ + 78 * math.sin(mn))), VBLUE, 5, cv2.LINE_AA)
        cv2.addWeighted(ov, k, fr, 1 - k, 0, fr)
        blit(fr, text_spr(tx, 'osw', 46, (255, 255, 255), 700), cx_, y + 280, k, 'ct'); blit(fr, text_spr(nm, 'mono', 22, (190, 196, 206), 500), cx_, y + 346, k, 'ct')


def council(fr, t, t0, t1):
    """fifteen chairs, five of them permanent"""
    a = _win(t, t0, t1)
    if a <= 0: return
    w, h = (1000, 560) if V else (850, 540); x, y = (40, 500) if V else (W - w - 40, 206)
    rect(fr, x, y, x + w, y + h, (6, 9, 15), 0.88 * a); rect(fr, x, y, x + w, y + 5, VBLUE if t >= T_SIGN else AMBER, a)
    blit(fr, text_spr('UN SECURITY COUNCIL', 'osw', 34, (255, 255, 255), 600, track=1), x + 24, y + 16, a); blit(fr, text_spr('15 SEATS · 5 PERMANENT', 'mono', 18, (170, 178, 192), 500), x + w - 22, y + 28, a, 'rt')
    cx_, cy_ = x + w / 2, y + h - 100; R1, R2 = (370, 300) if V else (320, 285)
    cv2.ellipse(fr, (int(cx_), int(cy_)), (int(R1 * 0.74), int(R2 * 0.74)), 0, 178, 362, (120, 96, 66), 26, cv2.LINE_AA)
    P5 = {2: 'CHINA', 5: 'RUSSIA', 7: 'FRANCE', 9: 'UK', 12: 'US'}
    for i in [q for q in range(15) if q not in P5] + list(P5):
        an = math.pi + math.pi * (i / 14); px, py = cx_ + R1 * math.cos(an), cy_ + R2 * math.sin(an); nm = P5.get(i); s = 30 if nm else 18
        col = (200, 206, 218) if nm else (92, 100, 116)
        if nm == 'FRANCE':
            col = VBLUE if t >= T_SIGN else (RED_ if t >= S('ru1') and t < S('it1') else AMBER); nm = 'EUROPE' if t >= T_SIGN else nm
            pulse(fr, px, py, t, col, 80)
        if nm == 'RUSSIA' : col = (235, 90, 76)
        rect(fr, px - s, py - s, px + s, py + s, col, a); 
        if P5.get(i): blit(fr, text_spr(nm, 'osw', 30 if nm in ('FRANCE', 'EUROPE') else 24, (255, 255, 255), 700), px, py - s - (44 if nm in ('FRANCE', 'EUROPE') else 36), a, 'ct')
        if P5.get(i) == 'FRANCE' and S('ru1') + 0.4 <= t < S('it1'): x_mark(fr, px, py, 24, (255, 255, 255), 8)
    if t >= T_SIGN: fedflag(fr, cx_ - 84, cy_ - 110, 168, t, a * fade_in(t, T_SIGN, 0.3))


def paper(fr, t, title, sub, items, marks, t0, t1, stamp=None, stamp_t=1e9):
    if t < t0 or t > t1 + 0.4: return
    a = fade_in(t, t0, 0.5) * (1 - fade_in(t, t1, 0.4))
    n = len(items); step = 108 if V else 100
    w, h = (960, 200 + step * n) if V else (860, 190 + step * n)
    x, y = ((W - w) // 2 if V else 80), (510 if V else 206)
    rect(fr, x + 14, y + 14, x + w + 14, y + h + 14, (0, 0, 0), 0.5 * a); rect(fr, x, y, x + w, y + h, (236, 232, 222), a)
    ink, grey = (30, 30, 34), (90, 90, 96)
    blit(fr, text_spr(title, 'osw', 48, ink, 700), x + 50, y + 34, a); blit(fr, text_spr(sub, 'mono', 20, grey, 500), x + 52, y + 104, a)
    for i, it in enumerate(items):
        k = fade_in(t, marks[i], 0.3)
        for j, ln in enumerate(wrap(it, 'mont', 32, w - 110)[:2]): blit(fr, text_spr(ln, 'mont', 32, ink, 800), x + 56, y + 162 + i * step + j * 40, a * k)
    if t >= stamp_t and stamp:
        s_ = Image.new('RGBA', (620, 190), (0, 0, 0, 0)); d = ImageDraw.Draw(s_)
        d.rectangle([12, 12, 608, 178], outline=(200, 25, 25, 255), width=10); d.text((310, 92), stamp, font=font('osw', 84, 700), fill=(200, 25, 25, 255), anchor='mm')
        blit(fr, np.array(s_.rotate(9, expand=True, resample=Image.BICUBIC)), x + w - 330, y + h + 24, a * fade_in(t, stamp_t, 0.2), 'cm')


def icons(fr, t, t0, t1, title, note, draw, n, per, s, times, col):
    """a grid of small drawn objects that appear one by one"""
    a = _win(t, t0, t1)
    if a <= 0: return
    rows = (n + per - 1) // per; w = 1000 if V else 760; ch_ = s * 1.9; h = 90 + rows * ch_ + 20; x, y = (40, 500) if V else (W - w - 40, 206)
    rect(fr, x, y, x + w, y + h, (6, 9, 15), 0.90 * a); rect(fr, x, y, x + w, y + 5, AMBER, a)
    blit(fr, text_spr(title, 'osw', 36, (255, 255, 255), 600, track=1), x + 24, y + 16, a); blit(fr, text_spr(note, 'mono', 18, (150, 158, 172), 500), x + w - 22, y + 30, a, 'rt')
    for i in range(n):
        k = times(i)
        if k > 0: draw(fr, x + w * ((i % per) + 0.5) / per, y + 90 + ch_ * (i // per + 0.5), s, col(i), k * a)
    return x, y, w, h


def votes(fr, t, t0, t1):
    a = _win(t, t0, t1)
    if a <= 0: return
    w, h = (1000, 210) if V else (700, 200); x, y = (40, 500) if V else (W - w - 40, 206); u = ease((t - t0 - 0.2) / 0.9)
    rect(fr, x, y, x + w, y + h, (6, 9, 15), 0.90 * a); rect(fr, x, y, x + w, y + 5, VBLUE, a)
    blit(fr, text_spr('SHOW THE PICTURES: 13', 'osw', 38, VBLUE, 700), x + 22, y + 22, a); blit(fr, text_spr('7 AGAINST', 'osw', 38, AMBER, 700), x + w - 22, y + 22, a, 'rt')
    cw = (w - 44) / 20
    for i in range(20): rect(fr, x + 22 + i * cw + 3, y + 100, x + 22 + (i + 1) * cw - 3, y + 160, (VBLUE if i < 13 else AMBER) if i < 20 * u else (46, 52, 66), a)


def fourmin(fr, t, t0, t1, ta, tb):
    a = _win(t, t0, t1)
    if a <= 0: return
    s = 240 * (1 - min(1, max(0, (t - ta) / (tb - ta)))); w, h = (1000, 300) if V else (640, 300); x, y = (40, 500) if V else (W - w - 40, 206)
    rect(fr, x, y, x + w, y + h, (6, 9, 15), 0.88 * a); rect(fr, x, y, x + w, y + 5, RED_, a)
    blit(fr, text_spr('FLIGHT TIME · FOREST 1 TO VILNIUS', 'osw', 30, (200, 206, 216), 600, track=1), x + w // 2, y + 18, a, 'ct')
    blit(fr, text_spr(f'{int(s) // 60}:{int(s) % 60:02d}', 'osw', 180, RED_ if s < 60 else (255, 255, 255), 700), x + w // 2, y + 52, a, 'ct')


NOTE_SCH = [(S('n5') + 0.5, 'HISTORY · REAL', '9 MAY 1950', 'The Schuman Declaration', '"The first concrete foundation of a European federation."', (60, 130, 245))]
NOTE_NAR = [(S('n8') + 1.6, 'TODAY · REAL', 'NARVA · 9 MAY', 'A concert aimed at the other bank', 'Big screens and a stage in Ivangorod, every year since 2023.', RED_)]
NOTE_KIS = [(W_('n14', 'answered', 0.35), 'QUOTE · REAL', 'WARSAW · JUNE 2012', '"I am not sure I actually said it."', '"But it\'s a good statement, so why not take credit for it?" H. Kissinger', AMBER)]
NOTE_GUM = [(S('n31') + 2.2, 'HISTORY · REAL', 'OCT 2022', 'A train goes viral', 'Linked to the unit that guards Russian nuclear weapons. Analysts: it proves nothing.', RED_)]
NOTE_BEL = [(S('n34') + 2.4, 'SATELLITE · REAL', 'BELARUS · 2024–2025', 'Fences and a railway platform', 'Depot near Asipovichy (FAS, RFE/RL). No proof that warheads are there.', RED_)]
NOTE_ECH = [(S('n37') + 2.0, 'HISTORY · REAL', 'OCT 2022', 'French tanks stopped by a rule', 'Germany allows 12 tonnes per axle. The Leclercs went by rail.', AMBER)]
NOTE_PAR = [(S('n44') + 1.6, 'HISTORY · REAL', '9 MAY 2026', 'A parade without tanks', 'No heavy weapons on Red Square for the first time since 2008.', RED_)]
OPTS = [('1', 'MOVE THE FRENCH WARHEADS EAST', 'Tonight', RED_), ('2', 'CALL MOSCOW', 'In secret', AMBER), ('3', 'SHOW THE PICTURES', 'To the whole world', (90, 160, 255))]
POLL = [('1', 'MOVE THE FRENCH BOMBS EAST', 'Answer with the same card', RED_), ('2', 'CALL MOSCOW', 'Talk first', AMBER), ('3', 'BUILD A EUROPEAN BOMB', 'One button for twenty countries', (90, 160, 255))]


def overlays(fr, t, sid, c):
    global RADIO_TAG
    BLU, RD = (90, 160, 255), RED_
    WH = (170, 178, 192)
    wall = any(S(ids[0]) - 0.35 <= t <= E(ids[-1]) + 0.35 for ids in GRIDS.values())
    yb = 540 if V else 330
    if sid == 'newborn':
        big_title(fr, 'A NEW COUNTRY', '7 MINUTES OLD', _win(t, S('c0a') + (2.4 if PART else 0.8), S('c0b') + 0.1), yb)
        big_title(fr, 'NUCLEAR WARHEADS', '30 KM FROM THE BORDER', _win(t, W_('c0b', 'thirty', 0.35), S('c0d') + 0.05), yb)
    if sid == 'twomays': big_title(fr, '9 MAY 1945', 'VICTORY DAY', _win(t, S('n2') + 0.3, S('n3') - 0.05), yb)
    if sid == 'schuman':
        big_title(fr, '9 MAY 1950', 'EXACTLY 5 YEARS LATER', _win(t, S('n3') + 0.3, S('n4') - 0.05), yb)
        big_title(fr, 'COAL AND STEEL', 'SHARED', _win(t, W_('n4', 'coal', 0.35), S('n5') - 0.05), yb)
        notif_stack(fr, t, NOTE_SCH, S('n6') - 0.2)
        big_title(fr, '"A EUROPEAN', 'FEDERATION"', _win(t, W_('n5', 'Federation', 0.35), S('n6') - 0.05), 500 if V else yb)
    if sid == 'nophoto': big_title(fr, 'NO PHOTOGRAPHER', 'HE HAD TO READ IT AGAIN' if not V else 'READ IT AGAIN', _win(t, S('n6') + 0.5, S('ch2') - 0.05), yb)
    if sid == 'narva':
        notif_stack(fr, t, NOTE_NAR, S('n9') - 0.2)
        big_title(fr, 'NARVA', 'ONE RIVER, TWO WORLDS', _win(t, S('n7') + (2.5 if PART else 0.8), S('n8') + 0.2), yb)
    if sid == 'bridge':
        big_title(fr, '40 SOLDIERS', '11 COUNTRIES', _win(t, W_('n9', 'forty', 0.75), S('n10') - 0.05), yb)
        clocks(fr, t, S('n10') + 0.3, S('n11') - 0.05, [('LISBON', 11, '23:00', W_('n10', 'Lisbon', 0.7)), ('BRUSSELS', 0, '00:00', W_('n10', 'Brussels', 0.45)), ('NARVA', 1, '01:00', W_('n10', 'here', 0.75))])
        k = _win(t, W_('n11', 'new', 0.3), S('n12') + 0.1)
        fedflag(fr, 220 if V else W - 760, 520 if V else 230, 660 if V else 640, t, k)
    if sid == 'brussels':
        notif_stack(fr, t, NOTE_KIS, S('n15') - 0.1)
        big_title(fr, '"WHO DO I CALL', 'TO CALL EUROPE?"', _win(t, W_('n13', 'Who', 0.5), S('n14') + 0.6), yb)
        big_title(fr, 'ONE PHONE', '20 PEOPLE STARE AT IT' if not V else '20 PEOPLE STARE', _win(t, W_('n15', 'phone', 0.55), S('n16') - 0.05), yb)
    if sid in ('calls', 'press'):
        calllog(fr, t, S('n16') + 0.2, S('ch4') - 0.05, [(S('n16') + 1.4, '00:01', 'BEIJING', 'QUESTION ABOUT TRADE', (255, 200, 90)), (S('n18') + 0.2, '00:31', 'WASHINGTON', '40 s CONGRATULATIONS · 20 min BASES', (120, 175, 255)),
                                                         (S('n19') + 0.2, '--:--', 'MOSCOW', 'NO CALL', RED_), (S('n20') + 0.8, '00:36', 'PRESS OFFICE', 'A BOY FROM LATVIA · HUNG UP', GREEN)])
    if sid == 'num1':
        big_title(fr, '20 COUNTRIES', 'ONE SUM', _win(t, S('n21') + (2.6 if PART else 1.0), S('n22') - 0.05), yb)
        versus(fr, t, 'PEOPLE', [('fed', 'EUROPE (20)', 395, '395 M', W_('n22', 'Three', 0.2), VBLUE), ('us', 'US', 342, '342 M', W_('n22', 'United', 0.6), WH), ('ru', 'RUSSIA', 146, '146 M', W_('n22', 'Russia', 0.95), RED_)],
               S('n22') - 0.05, S('n23') - 0.05, 'EUROSTAT 2026 · US CENSUS 2025 · ROSSTAT')
    if sid == 'num2':
        versus(fr, t, 'ECONOMY · TRILLION $', [('us', 'US', 32.4, '32.4', W_('n23', 'thirty-two', 0.55), WH), ('cn', 'CHINA', 20.9, '20.9', W_('n23', 'China', 0.65), AMBER), ('fed', 'EUROPE (20)', 19.0, '19.0', W_('n23', 'Nineteen', 0.15), VBLUE),
                                               ('ru', 'RUSSIA', 2.7, '2.7', W_('n23', 'Russia', 0.85), RED_)], S('n23') - 0.05, S('n24') + 0.4, 'IMF 2026 · NOMINAL GDP')
        big_title(fr, 'NUMBER 3', 'IN THE WORLD', _win(t, W_('n24', 'third', 0.35), W_('n24', 'seven', 0.75)), yb)
        big_title(fr, '7 TIMES', "RUSSIA'S ECONOMY", _win(t, W_('n24', 'seven', 0.75), S('n25') - 0.05), yb)
    if sid == 'num3':
        versus(fr, t, 'ACTIVE SOLDIERS', [('cn', 'CHINA', 2035, '2.04 M', S('n25') + 0.5, AMBER), ('us', 'US', 1326, '1.33 M', W_('n25', 'America', 0.95), WH), ('fed', 'EUROPE (20)', 1309, '1.31 M', W_('n25', 'One', 0.3), VBLUE), ('ru', 'RUSSIA', 1100, '1.10 M', E('n25'), RED_)],
               S('n25') - 0.05, S('n26') - 0.05, 'GLOBALMILITARY.NET · DEC 2026')
        versus(fr, t, 'DEFENCE SPENDING · BILLION $', [('us', 'US', 954, '954', W_('n26', 'America', 0.5), WH), ('fed', 'EUROPE (20)', 374, '~370', W_('n26', 'three', 0.2), VBLUE), ('cn', 'CHINA', 336, '~336', W_('n26', 'China', 0.8), AMBER), ('ru', 'RUSSIA', 190, '~190', W_('n26', 'Russia', 0.95), RED_)],
               S('n26') + 0.05, S('n27') - 0.05, 'SIPRI 2025 · MARKET EXCHANGE RATES')
    if sid == 'num4':
        versus(fr, t, 'NUCLEAR WARHEADS', [('ru', 'RUSSIA', 4400, '~4,400', W_('n27', 'four', 0.3), RED_), ('fr', 'FRANCE', 290, '~290', W_('n27', 'two', 0.65), VBLUE)], S('n27') - 0.05, S('n28') + 0.2, 'SIPRI 2026 · MILITARY STOCKPILES')
        big_title(fr, 'A GIANT', 'ON PAPER', _win(t, S('n28') + 0.4, S('ch5') - 0.05), yb)
    if sid == 'janis':
        big_title(fr, 'JĀNIS, 19', 'COLLECTS TRAINS', _win(t, S('n29') + (2.6 if PART else 0.8), S('n30') - 0.05), yb)
        big_title(fr, 'NO NUMBER', 'SOLDIERS FRONT AND BACK' if not V else 'SOLDIERS ON BOARD', _win(t, W_('n30', 'without', 0.4), S('n31') - 0.05), yb)
        notif_stack(fr, t, NOTE_GUM, S('n32') - 0.2)
    if sid == 'follow': big_title(fr, 'BIRTHDAY MONEY', 'SATELLITE PICTURES', _win(t, W_('n32', 'birthday', 0.35), S('n33') - 0.05), yb)
    if sid == 'forest':
        k = _win(t, S('n33') + 0.3, S('n34') + (2.2 if V else 99)) if V else _win(t, S('n33') + 0.3, S('n35') - 0.05)
        satcard(fr, 220 if V else 90, 520 if V else 206, 640 if V else 620, 11, k, 'FOREST 1 · 3 FENCES')
        notif_stack(fr, t, NOTE_BEL, S('n35') - 0.2)
    if sid == 'three':
        big_title(fr, 'CALL NUMBER 4', 'SOMEBODY LISTENS', _win(t, S('n35') + 0.3, S('lv1') - 0.3), yb)
        big_title(fr, 'NOT ONE TRAIN', 'THREE', _win(t, S('lv1') + 0.4, S('ch6') - 0.05), yb)
    if sid == 'order': big_title(fr, 'ORDER NUMBER 1', 'SEND TANKS EAST', _win(t, W_('n36', 'first', 0.3), S('n37') - 0.05), yb)
    if sid == 'old22': notif_stack(fr, t, NOTE_ECH, S('n38') - 0.2)
    if sid == 'road':
        big_title(fr, 'NO BORDER', '4 MINUTES OF PAPERWORK' if not V else '4 MINUTES', _win(t, W_('n38', 'One', 0.4), S('n39') - 0.05), yb)
        big_title(fr, 'NOTHING FITS', 'HOSES, RADIOS, PARTS', _win(t, W_('n39', 'nothing', 0.25), S('n40') - 0.05), yb)
    if sid == 'hands':
        t_n = W_('n40', 'eleven', 0.45); t_us = W_('n40', 'America', 0.8)
        icons(fr, t, S('n40') + 0.3, S('n41') + 0.1, 'EU, 2019: 11 TYPES OF TANK', 'REAL · ESUT', tank, 12, 4, 50 if V else 42,
              lambda i: fade_in(t, t_n + 0.12 * i, 0.15) if i < 11 else fade_in(t, t_us, 0.2), lambda i: [(150, 200, 255), (150, 225, 170), (240, 200, 120), (225, 150, 130), (190, 170, 235)][i % 5] if i < 11 else (255, 255, 255))
        if S('n40') + 0.3 < t < S('n41') + 0.1 and t > t_us:
            x, y, w = (40, 500, 1000) if V else (W - 800, 206, 760); s = 50 if V else 42
            blit(fr, text_spr('US: 1', 'osw', 30, (255, 255, 255), 700), x + w * 3.5 / 4, y + 90 + s * 1.9 * 2 - 4, fade_in(t, t_us, 0.2), 'ct')
        big_title(fr, 'A GIANT', '20 LEFT HANDS', _win(t, S('n41') + 0.4, S('n42') - 0.05), yb)
        paper(fr, t, 'WEAPON NUMBER 1', 'EUROPEAN FEDERATION · SIMULATED', ['Fuel adapter, one piece', 'Material: a beer tap'], [W_('n42', 'adapter', 0.45), W_('n42', 'beer', 0.55)], S('n42') + 1.2, S('ch7') - 0.4, 'IT WORKS', W_('n42', 'works', 0.65))
    if sid == 'parade':
        notif_stack(fr, t, NOTE_PAR, S('n45') - 0.1)
        big_title(fr, '2033', 'THE TANKS ARE BACK', _win(t, S('n45') + 0.4, S('n46') - 0.05), yb)
        t_g = W_('n46', 'Today', 0.7)
        r = icons(fr, t, S('n46') + 0.6, S('n47') + 0.1, 'MISSILE LAUNCHERS', 'REHEARSAL' if t < t_g else 'PARADE', launcher, 12, 4, 50 if V else 42,
                  lambda i: fade_in(t, W_('n46', 'twelve', 0.45) + 0.05 * i, 0.15) * (1 - 0.86 * fade_in(t, t_g + 0.05 * i, 0.2)), lambda i: (255, 170, 140))
        if r and t > t_g + 0.5: blit(fr, text_spr('0', 'osw', 230, RED_, 700, stroke=4), r[0] + r[2] / 2, r[1] + r[3] / 2 + 30, fade_in(t, t_g + 0.5, 0.2) * (1 - fade_in(t, S('n47') - 0.3, 0.3)), 'cm')
    if sid == 'launch': big_title(fr, 'NOT AN ATTACK', 'A HAND ON THE TABLE', _win(t, W_('n47', 'not', 0.45), S('ch8') - 0.05), yb)
    if sid in ('ny', 'ny2'):
        council(fr, t, S('n48') + 0.3, S('ch9') - 0.05) if not V else None
        if V:
            council(fr, t, S('n48') + 0.3, S('n51') + 0.5); council(fr, t, S('it1') - 0.3, S('ch9') - 0.05)
        t_l = S('n51') + 0.4
        paper(fr, t, '24 DECEMBER 1991', 'LETTER TO THE UN · REAL', ['Soviet membership "is being continued by the Russian Federation"', 'Vote: none', 'Challenged by: nobody'],
              [W_('n51', 'letter', 0.5), W_('n51', 'vote', 0.8), W_('n51', 'Nobody', 0.9)], t_l, S('n52') - 0.1)
        paper(fr, t, '9 MAY 2033', 'LETTER TO THE UN · SIMULATED', ['French membership is being continued by the European Federation'], [S('n52') + 0.5], S('n52') + 0.2, S('it1') - (0.4 if V else -1.2), 'SAME LETTER', W_('n52', 'names', 0.8))
        big_title(fr, '11 SECONDS', 'OF SILENCE', _win(t, S('n53') + 0.2, T_SIGN - 0.1), yb if not V else 1120 - 260)
    if sid == 'table':
        big_title(fr, '20 LEADERS', 'ONE DECISION', _win(t, S('n54') + 0.8, S('n55') - 0.05), yb)
        act = -1 if t < S('n55') + 1 else 0 if t < W_('n55', 'Two', 0.5) else 1 if t < W_('n55', 'Three', 0.75, 2) else 2 if t < S('n56') else 0 if t < W_('n56', 'everybody', 0.3) else -1
        board(fr, t, 'THE FIRST DECISION', OPTS, S('n55') + 0.2, S('n56') + 2.6, act=act, accent=AMBER)
        big_title(fr, 'THE POLISH CLOCK', '6 DAYS LEFT', _win(t, W_('n56', 'clock', 0.5), S('n57') - 0.05), yb)
        big_title(fr, 'HER BOMBS', 'FOR NOW', _win(t, S('n57') + 0.4, S('cl1') - 0.3), yb)
    if sid == 'photo':
        votes(fr, t, S('n58') - 0.05, T_PHOTO - 0.5)
        k0 = T_PHOTO - 0.3; k1 = S('tv2a') - 0.35
        for i, sd in enumerate((11, 12, 14)):
            k = _win(t, k0 + 0.25 * i, k1)
            if V: satcard(fr, (60, 560, 310)[i], (500, 500, 1010)[i] if i < 2 else 1010, 440 if i < 2 else 0.1, sd, k if i < 2 else 0, f'FOREST {i + 1}', credit='PHOTO: JĀNIS')
            else: satcard(fr, 90 + i * 590, 250, 540, sd, k, f'FOREST {i + 1}', credit='PHOTO: JĀNIS')
        if V: satcard(fr, 310, 1010, 440, 14, _win(t, k0 + 0.5, k1), 'FOREST 3', credit='PHOTO: JĀNIS')
    if sid == 'answer': big_title(fr, 'NO DENIAL', 'THAT IS THE ANSWER', _win(t, S('ru2') + 0.6, S('ch10') - 0.05), yb)
    if sid == 'vilnius':
        big_title(fr, 'EVERY LIGHT ON', 'SINCE MARCH', _win(t, S('n59') + (2.5 if PART else 0.5), S('n60') - 0.05), yb)
        fourmin(fr, t, W_('n60', 'four', 0.9) - 0.4, S('n62') + 0.1, S('n61') - 0.1, E('n61') + 0.4)
        big_title(fr, 'SHE LEAVES', 'THE LIGHTS ON', _win(t, T_ON, S('n63') - 0.05), yb)
    if sid == 'mihai': big_title(fr, 'EVERY BANG', 'TONIGHT HE STANDS', _win(t, W_('n63', 'every', 0.45), S('n64') - 0.05), yb)
    if sid == 'moldova': big_title(fr, 'MOLDOVA', '"NOT NEXT YEAR. NOW."', _win(t, W_('n64', 'Moldova', 0.3), S('n65') - 0.05), yb)
    if sid == 'narva2': big_title(fr, 'ONLY THE RIVER', 'ONE MINUTE', _win(t, W_('n65', 'one', 0.65), S('n66') - 0.05), yb)
    if sid == 'button':
        fedflag(fr, 250 if V else W - 560, 520 if V else 230, 560 if V else 440, t, _win(t, W_('n66', 'flag', 0.35), W_('n66', 'question', 0.65)))
        big_title(fr, '4 MINUTES', 'WHO PRESSES THE BUTTON?' if not V else 'WHO PRESSES IT?', _win(t, W_('n66', 'four', 0.8), S('n67') - 0.05), yb)
    if sid == 'poll':
        act = max([i for i, w in enumerate(['One', 'Two', 'Three']) if t >= W_('n67', w, 0.30 + 0.22 * i)], default=-1)
        board(fr, t, 'WHAT WOULD YOU DO TONIGHT?', POLL, S('n67') + 0.6, S('end') + (1.4 if PART else 0.1), act=act, accent=AMBER)
    RADIO_TAG = 'PHONE CALL'; lower_third(fr, t, 'open', 'JĀNIS · LATVIA · 00:07', 'LV')
    for lid in ('le1', 'lv1', 'ru1', 'it1', 'cl1', 'ru2'): statement(fr, t, lid)
    if not wall: legend(fr, t, sid)
    tv_wall(fr, t)
    draw_hud(fr, t)
    if t >= S('end') + 0.3 and not PART: end_card(fr, t)
    draw_subs(fr, t)
    part_overlay(fr, t)


def legend(fr, t, sid):
    items = []
    if sid in ('num1', 'num2', 'num3', 'birth', 'newborn'): items = [('THE FEDERATION · 20 COUNTRIES', VBLUE)]
    if sid == 'num4': items = [('1 DOT = ABOUT 13 WARHEADS', (255, 110, 90))]
    if sid in ('three', 'launch', 'photo', 'button', 'poll') and (sid != 'three' or t >= S('lv1')): items = [('THE FEDERATION', VBLUE), ('SIMULATED SITES', RED_)]
    if sid == 'answer': items = [('THE FEDERATION', VBLUE), ('500 KM RANGE', RED_)]
    if sid in ('bridge', 'narva2'): items = [('SCHEMATIC MAP', (150, 158, 172))]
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
    blit(fr, text_spr('NEXT · EPISODE 11', 'mono', 30, (240, 170, 70), 500), W // 2, y, a, 'ct')
    blit(fr, text_spr('THE EUROPEAN BOMB', 'osw', 104 if V else 120, (235, 64, 52), 700), W // 2, y + 50, a, 'ct')
    blit(fr, text_spr('20 COUNTRIES, ONE BUTTON', 'osw', 54 if V else 50, (255, 255, 255), 600), W // 2, y + (250 if V else 220), a, 'ct')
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
        blit(fr, text_spr('EPISODE 10 · SEASON 2', 'mono', 34, (240, 170, 70), 500, track=4), W // 2, H // 2 - 190, a, 'ct')
        blit(fr, text_spr('EUROPA 2031', 'osw', int((170 if V else 190) * z), (255, 255, 255), 700, track=6), W // 2, H // 2 - 130, a, 'ct')
        for i, ln in enumerate(wrap('BIRTH OF A SUPERPOWER', 'osw', 64, W - 120)):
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




# ------------------------------------------------------------------ TikTok parts (numbered 55–60)
PART_OFS = 54
PARTS = {
    1: (0.0, S('ch2') - 0.3, 'EUROPE IS 7 MINUTES OLD. A NUCLEAR TRAIN STOPS'),
    2: (S('n7') - 0.2, S('ch3') - 0.3, 'TWO CONCERTS. ONE BRIDGE. A NEW BORDER'),
    3: (S('n21') - 0.2, S('ch5') - 0.3, 'EUROPE vs USA vs CHINA vs RUSSIA: REAL NUMBERS'),
    4: (S('n29') - 0.2, S('ch6') - 0.3, 'A BOY FOUND THE TRAIN EVERYBODY MISSED'),
    5: (S('n47') - 0.2, S('ch9') - 0.3, 'RUSSIA SAYS: FRANCE NO LONGER EXISTS'),
    6: (S('n59') - 0.2, TOTAL, 'FOUR MINUTES. WHO PRESSES THE BUTTON?'),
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

