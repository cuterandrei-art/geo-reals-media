
# ================================================================== EPISODE 9 · THE NIGHT OF THE REFERENDUMS
import datetime


def fmt(n): return f"{int(round(n)):,}"

def W_(line, key, frac=0.5, nth=1):
    return word_at(line, key, frac, nth)


RADIO_TAG = 'LIVE AUDIO'
for _i, _tag in dict(pl1='VENTOTENE · CLOSED SESSION', de1='VENTOTENE · CLOSED SESSION', ro1='CONSTANȚA · IN PERSON', cl1='PARIS · 23:12', hu1='BUDAPEST · 23:41').items():
    LN[_i]['meta']['tag'] = _tag

GREY, GREEN, AMBER = (110, 118, 132), (110, 220, 140), (240, 170, 70)
VBLUE, RED_ = (70, 135, 255), (235, 64, 52)
EU27 = {'BEL': (4.35, 50.85), 'LUX': (6.13, 49.61), 'DEU': (13.4, 52.52), 'ITA': (12.5, 41.9), 'ESP': (-3.7, 40.42), 'PRT': (-9.14, 38.72), 'GRC': (23.73, 37.98),
        'CYP': (33.38, 35.17), 'SVN': (14.51, 46.06), 'HRV': (15.98, 45.81), 'BGR': (23.32, 42.70), 'ROU': (26.10, 44.43), 'POL': (21.01, 52.23), 'LTU': (25.28, 54.69),
        'LVA': (24.11, 56.95), 'EST': (24.75, 59.44), 'FIN': (24.94, 60.17), 'SWE': (18.07, 59.33), 'FRA': (2.35, 48.86), 'NLD': (4.9, 52.37), 'IRL': (-6.26, 53.35),
        'AUT': (16.37, 48.21), 'MLT': (14.51, 35.90), 'DNK': (12.57, 55.68), 'CZE': (14.42, 50.09), 'SVK': (17.11, 48.15), 'HUN': (19.04, 47.50)}

# ---- the night: when each country turns blue (yes) or amber (no)
T_18 = W_('n40', 'Eighteen', 0.75)
T_FR = S('n42')
T_WIN = S('n60') + 0.7
YES = {'LTU': S('tv1a') + 0.4, 'ROU': S('tv1b') + 0.4, 'ITA': S('tv1c') + 0.4, 'DEU': S('tv1d') + 0.4,
       'EST': W_('n39', 'Baltic', 0.5), 'LVA': W_('n39', 'Baltic', 0.5) + 0.25, 'FIN': W_('n39', 'Finland', 0.65), 'POL': W_('n39', 'Poland', 0.75),
       'ESP': W_('n40', 'Spain', 0.25), 'PRT': W_('n40', 'Portugal', 0.3), 'GRC': W_('n40', 'Greece', 0.35), 'BEL': W_('n40', 'Belgium', 0.55), 'SWE': W_('n40', 'Sweden', 0.62)}
for _k, _c in enumerate(('SVN', 'HRV', 'BGR', 'CYP', 'LUX')): YES[_c] = YES['SWE'] + (T_18 - YES['SWE']) * (_k + 1) / 5
YES['FRA'], YES['HUN'] = T_FR + 0.1, T_WIN + 0.1
NO = {'DNK': W_('n44', 'Denmark', 0.05), 'NLD': W_('n45', 'Netherlands', 0.05), 'AUT': W_('n45', 'Austria', 0.3), 'IRL': W_('n45', 'Ireland', 0.4), 'MLT': W_('n45', 'Malta', 0.5),
      'CZE': W_('n46', 'Czechia', 0.1), 'SVK': W_('n46', 'Slovakia', 0.6)}
assert len(YES) == 20 and len(NO) == 7 and set(YES) | set(NO) == set(EU27)


def n_yes(t): return 19 if t < S('title') else sum(1 for v in YES.values() if t >= v)
def n_no(t): return 7 if t < S('title') else sum(1 for v in NO.values() if t >= v)


# ---- Hungarian turnout
_TO = [(S('ch9'), 0.0), (W_('n52', 'three', 0.4), 0.0), (W_('n52', 'twenty', 0.6), 29.0), (W_('n52', 'five', 0.8), 29.0), (W_('n52', 'thirty', 0.9), 36.0), (S('n53') + 1.0, 36.0), (E('n53'), 44.5),
       (S('n55'), 46.1), (E('hu1'), 48.6), (S('n58'), 48.9), (S('n59') + 0.6, 48.9), (S('n59') + 1.0, 49.1), (W_('n59', 'Forty', 0.5, 2) + 0.3, 49.1), (W_('n59', 'Forty', 0.5, 2) + 0.8, 49.8),
       (T_WIN - 0.05, 49.8), (T_WIN + 0.5, 50.3)]


def turnout(t):
    if t < S('title'): return 48.6
    return float(np.interp(t, [p[0] for p in _TO], [p[1] for p in _TO]))


def _hd(d, m, y=2033):
    x = datetime.date(y, m, d)
    return dict(date=x.strftime('%d %b %Y').upper(), day=f'ARMISTICE + {(x - datetime.date(2031, 4, 15)).days} DAYS')


ESC = {0: 'PEACE', 1: 'TENSION', 2: 'CRISIS', 3: 'ULTIMATUM', 4: 'NUCLEAR ALERT', 5: 'NUCLEAR WAR', 6: 'WORLD WAR II'}
EVENTS = [
    (0.0, dict(_hd(27, 3), clock='23:41', dead=38000, ref=520000, nuc=3, war=0, esc=1), False),
    (S('ch1'), dict(date='JUNE 1941', day='REAL HISTORY', clock='', dead=0, ref=0, nuc=0, esc=6), False),
    (S('n6'), dict(date='18 JUN 1989', day='REAL HISTORY', clock='', esc=0), False),
    (S('ch2'), dict(dead=38000, nuc=3, esc=1, **_hd(4, 9, 2032), clock='10:00', ref=700000), False),
    (S('n10'), dict(_hd(18, 11, 2032), clock='02:30'), False),
    (S('n11'), dict(_hd(29, 11, 2032), clock='05:10'), False),
    (S('ch3'), dict(_hd(20, 1), clock='11:00', ref=600000), False),
    (S('n18'), dict(_hd(20, 1), clock='21:00', esc=2), False),
    (S('ch4'), dict(_hd(24, 3), clock='06:00', ref=520000), False),
    (S('n24'), dict(clock='12:00'), False),
    (S('ch5'), dict(_hd(25, 3), clock='09:20'), False),
    (S('n30'), dict(clock='19:45'), False),
    (S('ch6'), dict(_hd(27, 3), clock='07:00', esc=1), False),
    (S('n36'), dict(clock='11:30'), False),
    (S('n37'), dict(clock='15:00'), False),
    (S('ch7'), dict(clock='23:00'), False),
    (S('n42'), dict(clock='23:12'), False),
    (S('ch8'), dict(clock='23:20'), False),
    (S('n48'), dict(clock='23:34'), False),
    (S('ch9'), dict(clock='07:00', esc=2), False),
    (W_('n52', 'three', 0.4), dict(clock='15:00'), False),
    (W_('n52', 'five', 0.8), dict(clock='17:00'), False),
    (S('n53'), dict(clock='17:40'), False),
    (S('n54'), dict(clock='19:00'), False),
    (S('n55'), dict(clock='22:15'), False),
    (S('n56'), dict(clock='23:41'), False),
    (S('ch10'), dict(_hd(28, 3), clock='00:19'), False),
    (S('n58'), dict(clock='00:52'), False),
    (T_WIN, dict(clock='01:07', esc=0), False),
    (S('n64'), dict(clock='02:00'), False),
    (S('n65'), dict(clock='03:30', esc=2), False),
]


def status_pill(fr, t, s):
    sc = next((o for o in SCENES if o['t0'] <= t < o['t1']), None)
    if sc is None or sc.get('card'): return
    if V and any(S(g[0]) - 0.35 <= t <= E(g[-1]) + 0.35 for g in GRIDS.values()): return
    sid = sc['id']
    amber, red, green, blue = ((20, 10, 0), (240, 170, 70)), ((255, 255, 255), (150, 20, 20)), ((255, 255, 255), (20, 100, 55)), ((255, 255, 255), (30, 75, 170))
    txt = None
    if sid == 'open' and t >= S('c0b'): txt, (fg, bg) = '19 YES · 20 NEEDED', amber
    elif sid in ('ferry', 'convention'):
        n = 1 + int(89 * (t - S('n7')) / (E('n12') - S('n7')))
        txt, (fg, bg) = f'NIGHT {min(n, 90)} OF 90', amber
    elif sid in ('phones', 'fakemihai', 'home'): txt, (fg, bg) = 'VOTE IN 3 DAYS', red
    elif sid in ('crane', 'square', 'hands'): txt, (fg, bg) = 'VOTE IN 2 DAYS', red
    elif sid in ('sunday', 'potsdam', 'noon'): txt, (fg, bg) = 'POLLS ARE OPEN', green
    elif sid in ('law', 'queue'): txt, (fg, bg) = 'HUNGARY · THE LAST COUNTRY', red
    elif sid == 'last': txt, (fg, bg) = ('20 OF 20 · APPROVED', blue) if t >= T_WIN + 0.3 else ('19 YES · 20 NEEDED', red)
    elif sid in ('horns', 'light', 'born'): txt, (fg, bg) = 'FEDERATION APPROVED', blue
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
VENTO = (13.43, 40.796); PARIS = (2.35, 48.86); CONST = (28.65, 44.17); VILNIUS = (25.28, 54.69); NAPLES = (14.25, 40.85); POTSDAM = (13.06, 52.40)
MOSCOW = (37.62, 55.75); BUDA = (19.04, 47.50); SCHOOL = (19.0425, 47.4735); TALLINN = (24.75, 59.44); NICOSIA = (33.38, 35.17); GAETA = (13.57, 41.21)
ALL = list(COUNTRIES.keys())


def kmv(h, v): return v if V else h


SCENES = [
    dict(id='open', t0=0.0, t1=S('title'), a=cam(19.05, 47.49, kmv(60, 50)), b=cam(19.06, 47.48, kmv(90, 78))),
    dict(id='title', t0=S('title'), t1=S('ch1'), card=True),
]
EU_A, EU_B = cam(kmv(16.0, 12.5), 50.5, kmv(3300, 3300)), cam(kmv(18.0, 13.5), 50.0, kmv(3700, 3650))
# chapter card, then one or more scenes: (id, first line, camera a, camera b)
_CH = [('ch1', [('axis', 'n1', cam(kmv(13.0, 11.5), 48.5, kmv(2900, 2700)), cam(13.2, kmv(45.0, 42.6), kmv(2200, 2100))),
                ('island', 'n3', cam(kmv(13.404, 13.430), 40.796, kmv(6.4, 6.0)), cam(kmv(13.396, 13.432), 40.796, kmv(8.2, 7.6))),
                ('boat', 'n5', cam(13.45, kmv(41.05, 40.95), kmv(150, 130)), cam(kmv(13.2, 13.1), kmv(41.35, 41.02), kmv(260, 230)))]),
       ('ch2', [('ferry', 'n7', EU_A, cam(13.4, 45.5, kmv(2700, 2700))),
                ('convention', 'n8', cam(kmv(13.391, 13.432), 40.797, kmv(9.5, 8.6)), cam(kmv(13.403, 13.430), 40.796, kmv(6.6, 6.2)))]),
       ('ch3', [('oldnos', 'n13', cam(kmv(9.5, 7.0), 51.0, kmv(1700, 1650)), cam(kmv(10.5, 7.5), 50.7, kmv(1950, 1900))),
                ('rule', 'n15', EU_A, EU_B),
                ('moscow', 'n18', cam(kmv(33.0, 30.0), 54.0, kmv(3000, 2900)), cam(kmv(28.0, 24.0), 53.0, kmv(3500, 3500)))]),
       ('ch4', [('phones', 'n19', EU_B, EU_A),
                ('fakemihai', 'n22', cam(28.55, 44.2, kmv(420, 380)), cam(28.3, 44.3, kmv(620, 560))),
                ('home', 'n25', EU_A, EU_B)]),
       ('ch5', [('crane', 'n27', cam(28.66, 44.13, kmv(46, 40)), cam(28.66, 44.15, kmv(62, 54))),
                ('square', 'n29', cam(28.6525, kmv(44.1766, 44.1772), kmv(1.05, 0.95)), cam(28.6525, kmv(44.1764, 44.1768), kmv(1.3, 1.15))),
                ('hands', 'n31', cam(kmv(22.5, 21.0), 47.8, kmv(2400, 2200)), cam(kmv(21.5, 20.5), 48.0, kmv(2650, 2450)))]),
       ('ch6', [('sunday', 'n33', EU_B, EU_A),
                ('potsdam', 'n34', cam(13.06, 52.41, kmv(80, 70)), cam(13.15, 52.43, kmv(120, 105))),
                ('noon', 'n36', EU_A, EU_B)]),
       ('ch7', [('eleven', 'n38', EU_A, EU_B),
                ('france', 'n41', cam(2.6, 46.8, kmv(1500, 1400)), cam(kmv(4.2, 3.6), 47.0, kmv(1750, 1650)))]),
       ('ch8', [('holes', 'n43', cam(kmv(10.0, 7.5), 50.3, kmv(2500, 2350)), cam(kmv(12.5, 9.5), 50.0, kmv(2850, 2700)))]),
       ('ch9', [('law', 'n49', cam(19.4, 47.1, kmv(760, 700)), cam(19.4, 47.1, kmv(620, 570))),
                ('queue', 'n55', cam(kmv(19.0455, 19.0425), kmv(47.4715, 47.4717), kmv(0.95, 0.95)), cam(kmv(19.0462, 19.0425), kmv(47.4713, 47.4714), kmv(1.2, 1.15)))]),
       ('ch10', [('last', 'n57', cam(19.3, 47.3, kmv(300, 270)), cam(19.4, 47.1, kmv(560, 520))),
                 ('horns', 'n62', cam(28.72, 44.12, kmv(70, 60)), cam(28.78, 44.12, kmv(95, 84))),
                 ('light', 'n63', cam(13.428, 40.796, kmv(6.0, 5.6)), cam(13.430, 40.796, kmv(7.0, 6.5))),
                 ('born', 'n64', EU_A, EU_B),
                 ('train', 'n65', cam(kmv(36.0, 35.0), 56.6, kmv(1300, 1200)), cam(kmv(33.5, 33.0), 56.2, kmv(1550, 1450))),
                 ('poll', 'n66', EU_A, EU_B)])]
for k, (ch, subs) in enumerate(_CH):
    nxt = _CH[k + 1][0] if k + 1 < len(_CH) else None
    SCENES.append(dict(id=ch, t0=S(ch), t1=S(subs[0][1]), card=True))
    for q, (sid, first, a, b) in enumerate(subs):
        end = S(subs[q + 1][1]) if q + 1 < len(subs) else (S(nxt) if nxt else TOTAL + 1)
        SCENES.append(dict(id=sid, t0=S(first), t1=end, a=a, b=b, poi=None))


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
        blit(fr, text_spr('EPISODE 9 · SEASON 2', 'mono', 34, (240, 170, 70), 500, track=4), W // 2, H // 2 - 190, a, 'ct')
        blit(fr, text_spr('EUROPA 2031', 'osw', int((170 if V else 190) * z), (255, 255, 255), 700, track=6), W // 2, H // 2 - 130, a, 'ct')
        for i, ln in enumerate(wrap('THE NIGHT OF THE REFERENDUMS', 'osw', 64, W - 120)):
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




# ------------------------------------------------------------------ TikTok parts (numbered 49–54)
PART_OFS = 48
PARTS = {
    1: (0.0, S('ch2') - 0.3, 'EUROPE NEEDS 20 YES VOTES. IT HAS 19'),
    2: (S('n7') - 0.2, S('ch3') - 0.3, 'CAN A COUNTRY EVER LEAVE EUROPE?'),
    3: (S('n19') - 0.2, S('ch5') - 0.3, 'HIS VOICE CALLED 40 MILLION PHONES. IT WAS FAKE'),
    4: (S('n38') - 0.2, S('n47b') - 0.1, 'ONE NIGHT. 27 COUNTRIES. YES OR NO?'),
    5: (S('n50') - 0.2, S('ch10') - 0.3, 'HOW STAYING AT HOME CAN KILL A COUNTRY'),
    6: (S('n57') - 0.2, TOTAL, 'ONE NUMBER DECIDES IF EUROPE IS BORN'),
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

