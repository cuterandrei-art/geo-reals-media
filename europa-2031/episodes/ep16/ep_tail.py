# ================================================================== EPISODE 16 · LOOSE NUKES
import datetime


def fmt(n): return f"{int(round(n)):,}"

def W_(line, key, frac=0.5, nth=1):
    return word_at(line, key, frac, nth)


RADIO_TAG = 'ON AIR'
for _i, _tag in dict(open='INSIDE THE TRAIN', lv1='ON THE PHONE', us1='ON THE LINE', cn1='ON THE LINE', ru1='ON THE LINE', pm1='ON SONYA\'S PHONE', le1='THE BORDER, LATVIA', ko1='INSIDE THE TRAIN', ko2='AT THE TRAIN', ru2='ON TELEVISION').items():
    LN[_i]['meta']['tag'] = _tag

GREY, GREEN, AMBER = (110, 118, 132), (110, 220, 140), (240, 170, 70)
VBLUE, RED_, GOLD = (70, 135, 255), (235, 64, 52), (255, 205, 90)
EUC, ICE, WHT = (120, 170, 255), (190, 220, 245), (232, 238, 246)
CAP = {'BEL': (4.35, 50.85), 'LUX': (6.13, 49.61), 'DEU': (13.4, 52.52), 'ITA': (12.5, 41.9), 'ESP': (-3.7, 40.42), 'PRT': (-9.14, 38.72), 'GRC': (23.73, 37.98),
       'CYP': (33.38, 35.17), 'SVN': (14.51, 46.06), 'HRV': (15.98, 45.81), 'BGR': (23.32, 42.70), 'ROU': (26.10, 44.43), 'POL': (21.01, 52.23), 'LTU': (25.28, 54.69),
       'LVA': (24.11, 56.95), 'EST': (24.75, 59.44), 'FIN': (24.94, 60.17), 'SWE': (18.07, 59.33), 'FRA': (2.35, 48.86), 'HUN': (19.04, 47.50), 'MDA': (28.86, 47.01)}
FED = set(CAP); assert len(FED) == 21

# moments shared with make_audio.py
T_LAMP = S('c0b') - 0.1
T_LEAVE = W_('n2', 'Forty', .35) - .2
T_OFFH = W_('n3', 'headphones', .40) - .3
T_HOLE = W_('n5', 'captain', .72) - .4
T_SAW = S('n6') + .1
T_CUT = T_SAW + 2.7
T_OUT = W_('n6', 'walks', .34) - .2
T_GAR = W_('n6', 'garage', .95) - .9
T_LINE = [W_('n9', 'Brussels', .42) - .2, W_('n9', 'Washington', .47) - .2, W_('n9', 'Beijing', .52) - .2]
T_ANS = S('ru1') - .35
T_POT = W_('n17', 'second', .55) - .2
T_GIVE = W_('n25', 'padlock', .75) - .5
T_ARR = S('n28') + .3
T_LAMP2 = W_('n30', 'turns', .55) - .1
T_COUNT = [W_('n29', 'counts', .62) - .15 + .17 * _q for _q in range(11)]
T_BOX = W_('n33', 'gave', .30) - .4
T_SIX = W_('n36', 'Six', .02)
T_LOOK = W_('n37', 'flashlight', .65) - .3
T_CLOSE = W_('n39', 'closes', .38) - .2
T_CLICK = W_('n39', 'click', .72) - .25
T_HELI = W_('n40', 'engine', .12) - .3
T_FIND = W_('n46', 'camera', .30) - .4


def _hd(d, m, y=2036):
    x = datetime.date(y, m, d)
    return dict(date=x.strftime('%d %b %Y').upper(), day=f'ARMISTICE + {(x - datetime.date(2031, 4, 15)).days} DAYS')


ESC = {0: 'PEACE', 1: 'TENSION', 2: 'CRISIS', 3: 'ULTIMATUM', 4: 'NUCLEAR ALERT', 5: 'NUCLEAR WAR', 6: 'COLD WAR'}
RH = dict(day='REAL HISTORY', clock='', dead=0, ref=0, nuc=0)
SIMD = dict(dead=38274, ref=210000, nuc=7)
EVENTS = [
    (0.0, dict(SIMD, **_hd(25, 6), clock='03:20', war=0, esc=4), False),
    (S('ch1'), dict(_hd(24, 6), clock='07:12', esc=3), False),
    (S('n2'), dict(clock='08:00'), False),
    (S('n3'), dict(clock='08:15'), False),
    (S('n4'), dict(clock='08:20', esc=4), False),
    (S('ch2'), dict(RH, date='27 NOV 1993', esc=1), False),
    (W_('n8', 'six', .55), dict(date='1994', esc=0), False),
    (S('ch3'), dict(SIMD, **_hd(24, 6), clock='09:00', esc=4), False),
    (S('n10'), dict(clock='09:20'), False),
    (S('n11'), dict(clock='09:30'), False),
    (S('n12'), dict(clock='10:00'), False),
    (S('n13'), dict(clock='10:01'), True),
    (S('ch4'), dict(clock='15:00', esc=3), False),
    (S('n17'), dict(clock='15:04'), False),
    (S('n18'), dict(clock='15:20'), False),
    (S('ch5'), dict(RH, date='1994', esc=1), False),
    (S('n22'), dict(date='OCT – NOV 1994'), False),
    (S('n23'), dict(date='23 NOV 1994', esc=0), False),
    (S('ch6'), dict(SIMD, **_hd(24, 6), clock='23:00', esc=3), False),
    (S('n26'), dict(clock='23:40'), False),
    (S('n27'), dict(_hd(25, 6), clock='01:30'), False),
    (S('n28'), dict(clock='03:00'), False),
    (S('ch7'), dict(clock='03:10'), False),
    (S('n32'), dict(_hd(21, 6), clock='23:30'), False),
    (S('n34b'), dict(_hd(25, 6), clock='03:25', esc=4), True),
    (S('ch8'), dict(RH, date='29 AUG 2007', esc=1), False),
    (W_('n36', 'morning', .55), dict(date='30 AUG 2007'), False),
    (S('ch9'), dict(SIMD, **_hd(25, 6), clock='04:30', esc=3), False),
    (T_HELI, dict(clock='04:41', esc=4), False),
    (W_('n41', 'seven', .5), dict(clock='07:00'), False),
    (S('n42'), dict(clock='20:00'), False),
    (S('ch10'), dict(clock='22:00', esc=4), False),
    (S('n45'), dict(clock='22:10'), False),
    (S('n46'), dict(clock='23:00'), False),
    (S('n48'), dict(clock='23:20'), False),
    (S('n49'), dict(clock='23:40', esc=4), True),
]
PILLS = {'morse': ('1 TRAIN IS SILENT', 'r'), 'leave': ('40 SOLDIERS GO HOME', 'a'), 'phone16': ('30 KM FROM THE TRAIN', 'b'), 'border': ('30 KM FROM EUROPE', 'r'), 'yard': ('REAL HISTORY', 'g'), 'saw': ('REAL HISTORY', 'g'), 'yard2': ('REAL HISTORY', 'g'), 'garage': ('REAL HISTORY', 'g'), 'rule': ('REMEMBER THIS', 'a'), 'line': ('3 CITIES, 1 LINE', 'b'), 'gate': ('SONYA, 19', 'b'), 'pot': ('SOUP', 'a'), 'pm': ('ONE MINUTE', 'a'), 'why': ('NO SOLDIERS', 'b'), 'old': ('REAL HISTORY', 'g'), 'kaz': ('REAL HISTORY', 'g'), 'barrels': ('REAL HISTORY', 'g'), 'planes': ('REAL HISTORY', 'g'), 'reach': ('THE DOOR IS OPEN', 'r'), 'give': ('NO WEAPON, NO FLAG', 'b'), 'ride': ('30 KILOMETRES', 'b'), 'arrive': ('INSIDE RUSSIA', 'r'),
         'truck': ('SATURDAY NIGHT', 'a'), 'dead2': ('2 DAYS AFTER HIS DEATH', 'r'), 'minot': ('REAL HISTORY', 'g'), 'usa': ('REAL HISTORY', 'g'), 'look': ('REAL HISTORY', 'g'), 'gone': ('REAL HISTORY', 'g'), 'lock': ('THE DOOR IS CLOSED', 'b'), 'run': ('HELICOPTERS', 'r'), 'chase': ('30 KILOMETRES BACK', 'r'), 'speech': ('MOSCOW, 20:00', 'r'), 'twopics': ('WHO IS LYING?', 'r'), 'search': ('1 WHITE TRUCK', 'r'), 'petrol': ('FOUND: 1 CAMERA', 'r'), 'south': ('TO THE BLACK SEA', 'r'), 'keys': ('KEY ROOM · LUXEMBOURG', 'b'), 'army': ('THE WHOLE ARMY', 'r'), 'poll': ('WHO HAS THE BOMB?', 'r')}


def status_pill(fr, t, s):
    sc = next((o for o in SCENES if o['t0'] <= t < o['t1']), None)
    if sc is None or sc.get('card'): return
    if V and any(S(g[0]) - 0.35 <= t <= E(g[-1]) + 0.35 for g in GRIDS.values()): return
    sid = sc['id']; COL = dict(a=((20, 10, 0), (240, 170, 70)), r=((255, 255, 255), (150, 20, 20)), g=((255, 255, 255), (20, 100, 55)), b=((255, 255, 255), (30, 75, 170)))
    q = PILLS.get(sid)
    if sid == 'open': q = ('1 IS MISSING', 'r') if t > W_('c0b', 'twelve', .9) else ('A TRAIN IN RUSSIA', 'a')
    elif sid == 'inside': q = ('11 OF 12', 'r') if t > T_COUNT[-1] else ('INSIDE THE TRAIN', 'a')
    elif sid == 'kostya': q = ('THE LAST SOLDIER', 'a')
    elif sid == 'pm' and t < S('n16'): q = ('NO PHONE', 'a')
    elif sid == 'lock' and t < T_CLICK: q = ('THE DOOR IS OPEN', 'r')
    elif sid == 'line' and t > S('n13b') + 1: q = ('3 COUNTRIES TOGETHER', 'b')
    elif sid == 'line' and t > S('n13'): q = ('NOBODY HAD ASKED', 'r')
    if not q: return
    fg, bg = COL[q[1]]; x, y = (W // 2, 455) if V else (W - 30, 166)
    pill(fr, q[0], x, y, 26 if V else 22, fg, bg, 1, 'cm' if V else 'rm')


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
MOSCOW = (37.62, 55.75); BRUX = (4.37, 50.84); LUXB = (6.17, 49.64); WASH = (-77.04, 38.90); BEIJ = (116.40, 39.90); ROST, VORO, V45, TALO, M200 = (39.72, 47.23), (39.20, 51.66), (42.08, 51.37), (40.73, 51.11), (38.10, 54.00)
ANDO, SPITS, OLEN = (16.02, 69.29), (13.5, 77.6), (33.5, 68.15); FOROS, BELB = (33.78, 44.39), (33.57, 44.69); FOR1 = (28.45, 56.85); JANP = (27.62, 56.88)
SITES = [(33.2, 68.4), (39.6, 64.3), (42.1, 52.0), (46.3, 51.4), (35.5, 53.2), (58.6, 58.7), (60.4, 55.2), (83.5, 56.0), (104.2, 52.9), (128.6, 51.4), (135.9, 49.2), (158.0, 53.2)]       # schematic: these are not real addresses


def kmv(h, v): return v if V else h


FLAT = cam(0, 0, 2000)
LUX_A, LUX_B = cam(kmv(6.9, 6.17), kmv(49.66, 49.55), kmv(230, 190)), cam(kmv(6.7, 6.17), kmv(49.65, 49.57), kmv(180, 150))
RU_A, RU_B = cam(kmv(86, 57), kmv(61.5, 59.0), kmv(5600, 5000)), cam(kmv(84, 56), kmv(61.5, 59.0), kmv(5200, 4700))
ART = ('open', 'leave', 'phone16', 'yard', 'saw', 'yard2', 'garage', 'rule', 'gate', 'pot', 'pm', 'old', 'barrels', 'planes', 'give', 'ride', 'arrive', 'inside', 'kostya', 'truck', 'dead2', 'minot', 'look', 'gone', 'lock', 'run', 'chase', 'speech', 'twopics', 'petrol')      # drawn scenes: no map underneath
SCENES = [
    dict(id='open', t0=0.0, t1=S('title'), a=FLAT, b=FLAT),
    dict(id='title', t0=S('title'), t1=S('ch1'), card=True),
]
F_ = lambda sid, first: (sid, first, FLAT, FLAT)
WORLD_A, WORLD_B = cam(kmv(20, 20), kmv(50, 47), kmv(10600, 11000)), cam(kmv(20, 20), kmv(50, 47), kmv(10100, 10600))
BORD_A, BORD_B = cam(kmv(28.6, 28.05), kmv(56.9, 56.88), kmv(170, 150)), cam(kmv(28.45, 28.05), kmv(56.9, 56.88), kmv(140, 128))
SOUTH = [FOR1, (29.4, 55.4), (30.6, 53.8), (31.6, 51.9), (32.4, 50.2), (33.4, 48.4), (32.6, 47.0)]
_CH = [('ch1', [('morse', 'n1', RU_A, RU_B), F_('leave', 'n2'), F_('phone16', 'n3'), ('border', 'n4', BORD_A, BORD_B)]),
       ('ch2', [F_('yard', 'n5'), F_('saw', T_SAW), F_('yard2', T_OUT), F_('garage', T_GAR), F_('yard2', S('n7') - .1), F_('garage', S('n8') - .1), F_('rule', 'n8b')]),
       ('ch3', [('line', 'n9', WORLD_A, WORLD_B)]),
       ('ch4', [('why', 'n14', BORD_B, BORD_A), F_('pm', 'n15'), F_('gate', 'n16'), F_('pot', 'n17'), F_('pm', 'n18')]),
       ('ch5', [F_('old', 'n20'),
                ('kaz', 'n21', WORLD_A if not V else cam(20, 47, 10500), WORLD_B if not V else cam(20, 47, 10000)),
                F_('barrels', 'n22'), F_('planes', W_('n22', 'three', .72) - .4)]),
       ('ch6', [('reach', 'n24', BORD_A, BORD_B), F_('give', 'n25'), F_('ride', 'n26'), F_('arrive', 'n28')]),
       ('ch7', [F_('inside', 'n29'), F_('kostya', 'n30'), F_('truck', 'n32'), F_('dead2', 'n34')]),
       ('ch8', [F_('minot', 'n35'), ('usa', W_('n36', 'morning', .55) - .5, cam(-96, kmv(41.0, 40.5), kmv(3300, 2700)), cam(-96, kmv(40.6, 40.2), kmv(3000, 2500))), F_('look', 'n37'), F_('gone', 'n38')]),
       ('ch9', [F_('lock', 'n39'), F_('run', T_HELI), F_('chase', 'n41'), F_('speech', 'n42'), F_('twopics', 'n43')]),
       ('ch10', [('search', 'n44', cam(kmv(31, 30), kmv(53.6, 53.6), kmv(2100, 1350)), cam(kmv(31, 30), kmv(53.6, 53.6), kmv(1950, 1250))), F_('petrol', 'n46'),
                 ('south', 'n47', cam(kmv(33, 31.6), kmv(50.6, 51.6), kmv(2900, 1600)), cam(kmv(33, 31.6), kmv(49.4, 50.6), kmv(2750, 1500))),
                 ('keys', 'n48', LUX_A, LUX_B),
                 ('army', 'n49', cam(kmv(35, 34.5), kmv(50.4, 51.4), kmv(2900, 1600)), cam(kmv(35, 34.5), kmv(49.6, 50.8), kmv(2750, 1500))),
                 ('poll', 'n50', cam(kmv(26, 26), kmv(53, 52), kmv(3300, 3100)), cam(kmv(28, 28), kmv(53.6, 52.6), kmv(2900, 2750)))])]
_T = lambda q: q if isinstance(q, float) else S(q)
for k, (ch, subs) in enumerate(_CH):
    nxt = _CH[k + 1][0] if k + 1 < len(_CH) else None
    SCENES.append(dict(id=ch, t0=S(ch), t1=_T(subs[0][1]), card=True))
    for q, (sid, first, a, b) in enumerate(subs):
        end = _T(subs[q + 1][1]) if q + 1 < len(subs) else (S(nxt) if nxt else TOTAL + 1)
        SCENES.append(dict(id=sid, t0=_T(first), t1=end, a=a, b=b, poi=None))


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
        xs = [350, 560, 800, 1050]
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






# ================================================================== drawn scenes: the Kremlin tower, the clock room, the book, the room without windows, the briefcases, the red phone, the television, the belfry, the stairs, the forest
SS = 2
_ART = {}
YEL, SKIN, HAIR, INK = (250, 196, 40), (214, 168, 138), (38, 28, 30), (18, 22, 32)
HUF = ((206, 41, 57), (240, 240, 240), (71, 112, 80))                       # red, white, green


def art(name, fn):
    if name not in _ART: _ART[name] = fn()
    return _ART[name]


def _push(fr, p, cy=0.5, k=0.05):
    z = 1 + k * p; return cv2.warpAffine(fr, cv2.getRotationMatrix2D((W / 2, H * cy), 0, z), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


def pg(fr, q, c, x=0, y=0, s=1.0, d=1):
    cv2.fillPoly(fr, [np.round(np.array([(x + a * s * d, y + b * s) for a, b in q])).astype(np.int32)], c, cv2.LINE_AA)


def ci(fr, a, b, r, c, x=0, y=0, s=1.0, d=1):
    cv2.circle(fr, (int(x + a * s * d), int(y + b * s)), max(1, int(r * s)), c, -1, cv2.LINE_AA)


def li(fr, a, b, c, w, x=0, y=0, s=1.0, d=1):
    cv2.line(fr, (int(x + a[0] * s * d), int(y + a[1] * s)), (int(x + b[0] * s * d), int(y + b[1] * s)), c, max(1, int(w * s)), cv2.LINE_AA)


def grad(h, w, c0, c1):
    g = np.linspace(0, 1, h, dtype=np.float32)[:, None, None]; return np.repeat((np.array(c0, np.float32) * (1 - g) + np.array(c1, np.float32) * g), w, 1).clip(0, 255).astype(np.uint8)


def light(fr, x, y, rx, ry, col, k):
    """a soft pool of light"""
    m = np.zeros((H // 8, W // 8), np.float32); cv2.ellipse(m, (int(x / 8), int(y / 8)), (max(1, int(rx / 8)), max(1, int(ry / 8))), 0, 0, 360, 1.0, -1); m = cv2.resize(cv2.GaussianBlur(m, (0, 0), max(2, min(rx, ry) / 22)), (W, H))[..., None]
    return (fr.astype(np.float32) + m * np.array(col, np.float32) * k).clip(0, 255).astype(np.uint8)


# ---- people (flat, no faces)
def stander(fr, x, y, s, col, d=1, hair=(60, 44, 38), legs=(34, 40, 54), arm=None, cap=None, bun=False, tall=1.0):
    """a person seen from the side; x, y = the feet; d = the direction"""
    S_ = s * tall
    pg(fr, [(-24, 0), (-20, -120), (22, -120), (24, 0), (6, 0), (0, -96), (-8, 0)], legs, x, y, S_, d); pg(fr, [(-32, -112), (-34, -210), (-18, -238), (18, -238), (34, -208), (32, -112)], col, x, y, S_, d)
    if arm is None: pg(fr, [(-6, -226), (14, -226), (18, -118), (0, -118)], tuple(int(v * 0.82) for v in col), x, y, S_, d); ci(fr, 9, -112, 9, SKIN, x, y, S_, d)
    else: li(fr, (4, -218), (arm[0] * 0.55, (arm[1] - 200) / 2 - 4), tuple(int(v * 0.82) for v in col), 19, x, y, S_, d); li(fr, (arm[0] * 0.55, (arm[1] - 200) / 2 - 4), arm, tuple(int(v * 0.82) for v in col), 15, x, y, S_, d); ci(fr, arm[0], arm[1], 9, SKIN, x, y, S_, d)
    ci(fr, 4, -266, 26, SKIN, x, y, S_, d); pg(fr, [(-24, -252), (-26, -284), (-6, -300), (20, -296), (32, -276), (6, -278), (-6, -258), (-14, -240)], hair, x, y, S_, d)
    if bun: ci(fr, -24, -284, 13, hair, x, y, S_, d)
    if cap: pg(fr, [(-26, -278), (-22, -302), (22, -304), (30, -284), (52, -276), (28, -274)], cap, x, y, S_, d)


def _dancer(fr, x, y, s, a, col=(240, 244, 250)):
    """a dancer in a white tutu; a = the arms"""
    li(fr, (0, 0), (0, -92), col, 7, x, y, s); li(fr, (2, -86), (46 + 10 * a, -58 - 30 * a), col, 7, x, y, s); pg(fr, [(-58, -92), (58, -92), (40, -110), (12, -122), (-12, -122), (-40, -110)], col, x, y, s); pg(fr, [(-11, -118), (11, -118), (13, -164), (-13, -164)], col, x, y, s); ci(fr, 0, -184, 12, (222, 190, 168), x, y, s); ci(fr, 0, -192, 10, (30, 26, 30), x, y, s)
    for d in (-1, 1): li(fr, (d * 10, -158), (d * (44 - 8 * a), -170 - 34 * a), (226, 196, 176), 7, x, y, s); li(fr, (d * (44 - 8 * a), -170 - 34 * a), (d * (26 + 40 * (1 - a)), -196 - 44 * a), (226, 196, 176), 6, x, y, s)


def _swan(fr, x, y, s, d=1):
    c = (244, 247, 252); cv2.ellipse(fr, (int(x), int(y)), (int(46 * s), int(18 * s)), 0, 0, 360, c, -1, cv2.LINE_AA); pg(fr, [(-44, -4), (-66, -22), (-20, -26), (24, -10)], c, x, y, s, d); q = [(34, -4), (50, -26), (40, -48), (46, -64), (62, -62)]; [li(fr, q[i], q[i + 1], c, 9, x, y, s, d) for i in range(4)]; pg(fr, [(62, -68), (82, -58), (62, -56)], (230, 130, 50), x, y, s, d)


GOLD_, BRK, STONE = (232, 190, 92), (134, 48, 40), (206, 196, 180)


def fin(fr, glow, s=6):
    return cv2.add(fr, cv2.resize(cv2.GaussianBlur(cv2.resize(glow, (W // 4, H // 4)), (0, 0), s), (W, H)))


def mul(c, k): return tuple(int(min(255, v * k)) for v in c)


def gear(fr, x, y, R, n, a, c, w=0.13):
    q = []
    for k in range(n):
        b, d = a + k * math.tau / n, math.tau / n
        for f, r in ((0, 1 - w), (.24, 1 - w), (.34, 1), (.64, 1), (.74, 1 - w)): q.append((x + R * r * math.cos(b + d * f), y + R * r * math.sin(b + d * f)))
    q = np.array(q); cv2.fillPoly(fr, [np.round(q + (5, 8)).astype(np.int32)], mul(c, .35), cv2.LINE_AA); cv2.fillPoly(fr, [np.round(q).astype(np.int32)], c, cv2.LINE_AA)
    X, Y = int(x), int(y); cv2.circle(fr, (X, Y), int(R * .74), mul(c, .42), -1, cv2.LINE_AA)
    for k in range(6): b = a + k * math.tau / 6; cv2.line(fr, (X, Y), (int(x + R * .78 * math.cos(b)), int(y + R * .78 * math.sin(b))), c, max(3, int(R * .10)), cv2.LINE_AA)
    cv2.circle(fr, (X, Y), int(R * .20), mul(c, 1.25), -1, cv2.LINE_AA); cv2.circle(fr, (X, Y), int(R * .08), mul(c, .4), -1, cv2.LINE_AA)


ROM = ['XII', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI']


def _face(R):
    n = 2 * R + 24; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = n // 2; g = GOLD_ + (255,)
    d.ellipse([c - R, c - R, c + R, c + R], fill=(14, 16, 22, 255)); d.ellipse([c - R, c - R, c + R, c + R], outline=g, width=max(3, R // 13)); r = int(R * .60); d.ellipse([c - r, c - r, c + r, c + r], outline=g, width=max(1, R // 40))
    for k in range(60): a = k * math.tau / 60; r0, r1 = R * (.86 if k % 5 else .82), R * .91; d.line([c + r0 * math.sin(a), c - r0 * math.cos(a), c + r1 * math.sin(a), c - r1 * math.cos(a)], fill=g, width=max(1, R // (60 if k % 5 else 22)))
    f = font('osw', max(9, int(R * .23)), 700)
    for k, s in enumerate(ROM):
        t_ = Image.new('RGBA', (int(R * .5), int(R * .4)), (0, 0, 0, 0)); ImageDraw.Draw(t_).text((t_.width / 2, t_.height / 2), s, font=f, fill=g, anchor='mm'); t_ = t_.rotate(-30 * k, expand=True, resample=Image.BICUBIC); a = k * math.tau / 12; im.alpha_composite(t_, (max(0, int(c + R * .715 * math.sin(a) - t_.width / 2)), max(0, int(c - R * .715 * math.cos(a) - t_.height / 2))))
    return np.array(im)


def clockface(fr, glow, x, y, R, hm, lit=1.0):
    """hm = the time in hours (3.517 = 3:31)"""
    R = int(R); s = art(f'face{R}', lambda: _face(R)); k = 0.22 + 0.78 * lit
    if k < 0.99: s = s.copy(); s[..., :3] = (s[..., :3] * k).astype(np.uint8)
    blit(fr, s, x, y, 1, 'cm'); g = mul(GOLD_, k * 1.05)
    for a, L, w in ((hm / 12 * math.tau, .50, .055), (hm % 1 * math.tau, .80, .036)):
        q = [(-w, .14), (w, .14), (w * 1.5, -L * .62), (0, -L), (-w * 1.5, -L * .62)]; cv2.fillPoly(fr, [np.round([(x + R * (p * math.cos(a) - o * math.sin(a)), y + R * (p * math.sin(a) + o * math.cos(a))) for p, o in q]).astype(np.int32)], g, cv2.LINE_AA)
    cv2.circle(fr, (int(x), int(y)), max(2, int(R * .06)), g, -1, cv2.LINE_AA); cv2.circle(glow, (int(x), int(y)), int(R * .9), mul((92, 70, 28), lit), -1, cv2.LINE_AA)


def onion(im, x, y, s, c, c2):
    pg(im, [(-34, 0), (34, 0), (34, -120), (-34, -120)], mul(c2, .8), x, y, s); pg(im, [(-30, -120), (30, -120), (52, -152), (50, -186), (24, -216), (6, -238), (0, -262), (-6, -238), (-24, -216), (-50, -186), (-52, -152)], c, x, y, s)
    for k in range(3): li(im, (-34 + 26 * k, -122), (-12 + 14 * k, -222), mul(c, .62), 7, x, y, s)
    li(im, (0, -258), (0, -292), GOLD_, 5, x, y, s)


def _tower(u, cx, gy, sky, lit):
    c0, c1 = {'night': ((6, 9, 20), (30, 38, 62)), 'day': ((84, 128, 178), (186, 206, 222)), 'dawn': ((34, 40, 66), (208, 128, 92)), 'old': ((58, 54, 50), (128, 116, 98))}[sky]; im = np.zeros((H, W, 3), np.uint8); im[:] = grad(H, W, c0, c1); r = np.random.default_rng(31); amb = {'night': .40, 'day': 1.0, 'dawn': .55, 'old': .72}[sky]
    if sky == 'night':
        for _ in range(230): im[int(gy * .8 * r.random()), int(W * r.random())] = int(60 + 150 * r.random())
    k = amb; sky0 = im.copy()
    for dx, s, c, c2 in ((470, 1.5, (56, 120, 96), (150, 70, 58)), (620, 1.9, (60, 96, 160), (150, 70, 58)), (770, 1.45, (190, 150, 60), (150, 70, 58)), (560, 1.1, (170, 70, 60), (190, 180, 160))): onion(im, cx + dx * u, gy, s * u * 1.15, mul(c, k * .8), mul(c2, k * .8))
    b = BRK; wt = STONE; w0 = 210 * u
    cv2.rectangle(im, (0, int(gy - w0)), (W, int(gy)), mul(b, k * .74), -1)
    for q in range(-30, 40):                                       # the wall and its swallow-tail merlons
        x = cx + q * 58 * u
        if -60 < x < W + 60: pg(im, [(0, 0), (0, -58), (9, -66), (18, -52), (27, -66), (36, -58), (36, 0)], mul(b, k * .74), x, gy - w0 + 1, u)
    cv2.line(im, (0, int(gy - w0 * .82)), (W, int(gy - w0 * .82)), mul(wt, k * .42), max(2, int(6 * u)))
    P_ = lambda q, c, f=1.0: pg(im, q, mul(c, k * f), cx, gy, u); R_ = lambda x0, y0, x1, y1, c, f=1.0: P_([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], c, f)
    R_(-172, -400, 172, 0, b); R_(-182, -412, 182, -392, wt); [pg(im, [(0, 0), (0, -44), (8, -52), (16, -40), (24, -52), (32, -44), (32, 0)], mul(wt, k * .95), cx + (-180 + 46 * q) * u, gy - 410 * u, u) for q in range(8)]
    R_(-150, -640, 150, -410, b, .96); [R_(x, -636, x + 12, -414, wt, .92) for x in (-150, -96, -42, 30, 84, 138)]; [R_(x, -570, x + 26, -490, (24, 24, 32), 1.0) for x in (-78, 52)]
    [pg(im, [(-13, 0), (13, 0), (10, -58), (0, -98), (-10, -58)], mul(wt, k), cx + x * u, gy - 640 * u, u) for x in (-150, -118, 118, 150)]; R_(-160, -654, 160, -636, wt)
    R_(-128, -905, 128, -650, b, 1.02); R_(-128, -905, -112, -650, wt); R_(112, -905, 128, -650, wt); R_(-138, -918, 138, -900, wt)
    R_(-98, -1010, 98, -916, b, .95); [P_([(x - 17, -918), (x - 17, -972), (x, -992), (x + 17, -972), (x + 17, -918)], (255, 214, 140) if lit > .5 or sky != 'night' else (30, 30, 40), (1.0 if sky != 'night' else 2.4 * lit)) for x in (-62, 0, 62)]; R_(-104, -1020, 104, -1006, wt)
    P_([(-92, -1018), (92, -1018), (13, -1196), (-13, -1196)], (52, 108, 84)); [li(im, (x, -1020), (x * .14, -1194), mul((36, 78, 62), k), 4, cx, gy, u) for x in (-60, -30, 0, 30, 60)]; ci(im, 0, -1204, 11, mul(GOLD_, max(k, .7)), cx, gy, u)
    P_([(-74, 0), (-74, -140), (-46, -194), (0, -214), (46, -194), (74, -140), (74, 0)], wt); P_([(-58, 0), (-58, -134), (-36, -178), (0, -194), (36, -178), (58, -134), (58, 0)], (16, 14, 18), 1.0); R_(-22, -300, 22, -244, (220, 190, 120), .8)
    if lit > 0 and sky in ('night', 'dawn'):                                      # floodlights from below
        yy = np.arange(H, dtype=np.float32)[:, None]; xx = np.arange(W, dtype=np.float32)[None]; m = (np.abs(im.astype(np.int16) - sky0).max(2) > 2).astype(np.float32); m *= np.where(np.abs(xx - cx) < 186 * u, 1.0, .55 * np.exp(-((xx - cx) / (1000 * u)) ** 2)); f = (1.35 + 0.75 * np.clip(1 - (gy - yy) / (1100 * u), 0, 1)) * m.clip(0, 1) * lit; im = (im.astype(np.float32) * (1 + f[..., None] * np.array([1.0, .84, .62], np.float32))).clip(0, 255).astype(np.uint8)
    g0, g1 = {'night': ((46, 44, 52), (18, 19, 27)), 'day': ((132, 126, 120), (104, 100, 98)), 'dawn': ((92, 74, 74), (40, 38, 48)), 'old': ((96, 88, 76), (66, 60, 54))}[sky]
    if gy < H:
        im[int(gy):] = grad(H - int(gy), W, g0, g1)
        for q in range(1, 9): y = int(gy + (H - gy) * (q / 9) ** 1.6); cv2.line(im, (0, y), (W, y), mul(g1, 1.18), 2)
        for q in range(-14, 15): cv2.line(im, (int(cx + q * 74 * u), int(gy)), (int(cx + q * 270 * u), H), mul(g1, 1.14), 1, cv2.LINE_AA)
    return im


TV_H = (0.65, 0.60, 925) if not V else (0.68, 0.50, 1275)                                 # the usual view of the tower: scale, centre, ground


def tower(t, hm, u=None, cx=None, gy=None, sky='night', lit=1.0, ring=0.0):
    u = u or TV_H[0]; cx = (cx or TV_H[1]) * W; gy = gy or TV_H[2]; f = lambda l_: art(f'tw{u:.2f}{cx:.0f}{gy:.0f}{sky}{l_}', lambda: _tower(u, cx, gy, sky, l_))
    fr = f(1).copy() if lit > .99 else f(0).copy() if lit < .01 else cv2.addWeighted(f(1), lit, f(0), 1 - lit, 0); glow = np.zeros_like(fr); y = gy - 1238 * u
    st = [(cx + (36 if k % 2 == 0 else 14) * u * math.sin(k * math.pi / 5), y - (36 if k % 2 == 0 else 14) * u * math.cos(k * math.pi / 5)) for k in range(10)]; sl = lit if sky in ('night', 'dawn') else 1
    if sky == 'old':                                                   # before 1935 there was an eagle, not a star
        [pg(fr, [(0, 26), (10, 4), (40, 14), (52, -34), (26, -22), (18, -44), (6, -30), (0, -34)], mul(GOLD_, .62), cx, y, u, d_) for d_ in (-1, 1)]
    else: cv2.fillPoly(fr, [np.round(st).astype(np.int32)], mul((230, 40, 34), .35 + .65 * sl), cv2.LINE_AA); cv2.circle(glow, (int(cx), int(y)), int(46 * u), mul((140, 16, 12), sl), -1)
    clockface(fr, glow, cx, gy - 776 * u, 106 * u, hm, lit if sky in ('night', 'dawn') else 1.0 if sky == 'day' else .72)
    if ring > 0:
        for k in range(5): q = (t * 0.75 + k / 5) % 1; cv2.ellipse(fr, (int(cx), int(gy - 965 * u)), (int(120 * u + 900 * u * q), int(60 * u + 460 * u * q)), 0, 0, 360, tuple(int(a + (b - a) * ring * (1 - q) * .55) for a, b in zip((40, 40, 60), GOLD_)), 2 + int(3 * (1 - q)), cv2.LINE_AA)
    return fr, glow


def rusflag(fr, x, y, s, t, i=0):
    a = 5 * math.sin(t * 3 + i); li(fr, (0, 0), (0, -170), (150, 154, 160), 4, x, y, s)
    for q, c in enumerate(((226, 228, 232), (40, 70, 160), (190, 40, 44))): pg(fr, [(0, -170 + 18 * q), (76, -166 + a + 18 * q), (76, -148 + a + 18 * q), (0, -152 + 18 * q)], c, x, y, s)


def tank(fr, x, y, s, d, c=(74, 84, 66), up=0.0):
    pg(fr, [(-118, -10), (-104, -44), (104, -44), (120, -22), (104, 0), (-104, 0)], mul(c, .45), x, y, s, d); [ci(fr, -92 + 37 * k, -16, 15, mul(c, .75), x, y, s, d) for k in range(6)]
    pg(fr, [(-122, -44), (124, -44), (96, -70), (-112, -70)], c, x, y, s, d); pg(fr, [(-58, -70), (56, -70), (40, -106), (-44, -106)], mul(c, 1.14), x, y, s, d); li(fr, (44, -92), (176, -98 - 70 * up), mul(c, .82), 9, x, y, s, d); ci(fr, -12, -110, 10, mul(c, .8), x, y, s, d)


def soldier(fr, x, y, s, c, d=1, aim=True):
    stander(fr, x, y, s, c, d, mul(c, .6), mul(c, .8), arm=(46, -196) if aim else None); pg(fr, [(-28, -272), (-24, -300), (4, -312), (30, -298), (34, -274)], mul(c, .72), x, y, s, d); aim and li(fr, (18, -202), (104, -206), (26, 26, 28), 8, x, y, s, d)


def square(t, T0, T_CEASE, T_FIRE, near=False, push=0.0):
    """three armies in front of the tower; bells stop the shooting, one tank starts it again"""
    dead = t > T_FIRE; lit = 1.0 if not dead else max(0.0, 1 - (t - T_FIRE - 0.25) / 0.5) if t > T_FIRE + .25 else 1.0; ring = fade_in(t, T_CEASE, 0.3) * (1 if not dead else max(0, 1 - (t - T_FIRE) / .3)); hm = 3 + min(31, 20 + 11 * max(0, t - T0) / max(1, T_FIRE - T0)) / 60
    u, cx, gy = (TV_H if not near else ((.92, .60, 985) if not V else (0.86, .5, 1272))); fr, glow = tower(t, hm, u, cx, gy, 'night', lit, ring); X, s = cx * W, u * (0.86 if not near else .74); rng = np.random.default_rng(70); fight = (T0 + 1.0 < t < T_CEASE + .2)
    for q in range(3): rusflag(fr, X + ((-760, -235, 640) if not V else (-600, -235, 440))[q] * u, gy + 4, u * 1.75, t, q)
    ent = ease((t - T0) / 3.0); gx = lambda g: X + ((-20 if g == 0 else -590 if g == 1 else 560)) * u
    for i in range(9): soldier(fr, X + (-120 + 30 * i) * u, gy + 6 + 5 * (i % 2), s * .72, (52, 56, 70), -1 if i < 5 else 1, ring < .5)          # the guards at the gate
    for q in range(3): tank(fr, X - (1050 - 230 * q - 330 * ent) * u, gy + (46 + 20 * q) * u, s * 1.45, 1, up=0.0 if q < 2 else ease((t - T_FIRE + 1.2) / .9))
    for i in range(11): soldier(fr, X + (930 + 52 * i - 460 * ent - (i % 3) * 14) * u, gy + (34 + 16 * (i % 4)) * u, s, (150, 128, 88), -1, ring < .5)
    if fight:
        for k in range(7):
            f = int(t * 11) * 7 + k; r = np.random.default_rng(f)
            if r.random() < .34: side = k % 3; x = (X - 250 * u, X + 60 * u, X + 400 * u)[side] + 90 * u * r.random(); y = gy - (150 if side == 0 else 118) * u * (.8 + .3 * r.random()); cv2.circle(fr, (int(x), int(y)), int(9 * u), (255, 240, 190), -1, cv2.LINE_AA); cv2.circle(glow, (int(x), int(y)), int(60 * u), (190, 140, 60), -1); x2 = x + (260 if side != 2 else -260) * u; cv2.line(fr, (int(x), int(y)), (int(x2), int(y - 20 * u + 40 * u * r.random())), (255, 220, 140), 2, cv2.LINE_AA)
    k = t - T_FIRE
    if 0 <= k:
        bx, by = X - (1050 - 460 - 330 - 250) * u, gy - 130 * u; cl = (X, gy - 776 * u)
        if k < .30: cv2.circle(fr, (int(bx), int(by)), int(46 * u * (1 - k)), (255, 236, 180), -1, cv2.LINE_AA); cv2.circle(glow, (int(bx), int(by)), int(230 * u), (240, 180, 90), -1); q = min(1, k / .2); cv2.circle(fr, (int(bx + (cl[0] - bx) * q), int(by + (cl[1] - by) * q)), int(9 * u), (255, 240, 200), -1, cv2.LINE_AA)
        if k > .2:
            g = k - .2; e = math.exp(-g * 2.6); cv2.circle(glow, (int(cl[0]), int(cl[1])), int((60 + 240 * ease(g * 2)) * u), mul((255, 170, 80), e), -1); r = np.random.default_rng(5)
            for i in range(34): a, v = r.random() * math.tau, (90 + 300 * r.random()) * u; x, y = cl[0] + v * math.cos(a) * min(g, 1.6), cl[1] + v * math.sin(a) * min(g, 1.6) + 260 * u * g * g; y < gy and cv2.circle(fr, (int(x), int(y)), int((3 + 6 * r.random()) * u) + 1, mul((150, 96, 70), .5 + e), -1, cv2.LINE_AA)
            sm = np.zeros((H // 4, W // 4), np.float32)
            for i in range(9): cv2.circle(sm, (int((cl[0] + 40 * u * math.sin(i * 2 + t * .4) + 20 * u * g) / 4), int((cl[1] - (26 * i * min(1, g)) * u) / 4)), int((30 + 9 * i) * u * min(1, g * 1.3) / 4) + 1, 1.0, -1)
            sm = cv2.resize(cv2.GaussianBlur(sm, (0, 0), 9), (W, H))[..., None] * .55 * min(1, g); fr = (fr.astype(np.float32) * (1 - sm) + np.array([58, 54, 58], np.float32) * sm).astype(np.uint8)
    return _push(fin(fr, glow), push, .55)


# ---- busts, facing right
def _bust(kind):
    im = np.zeros((1120, 840, 3), np.uint8); m = np.zeros((1120, 840, 3), np.uint8); sk = {'pavel': (206, 160, 132), 'sonya': (222, 178, 150)}.get(kind, SKIN)
    def g(q, c): pg(im, q, c, 0, 0, 2); pg(m, q, (255, 255, 255), 0, 0, 2)
    def c_(a, b, r, c): ci(im, a, b, r, c, 0, 0, 2); ci(m, a, b, r, (255, 255, 255), 0, 0, 2)
    def l_(a, b, c, w): li(im, a, b, c, w, 0, 0, 2); li(m, a, b, (255, 255, 255), w, 0, 0, 2)
    coat = dict(pavel=(74, 92, 116), sonya=(206, 98, 66), general=(84, 96, 66), guard=(30, 33, 42), money=(150, 136, 112), janis=(64, 98, 88), janis0=(64, 98, 88), man=(58, 54, 56), beria=(44, 42, 46), rich=(150, 136, 112))[kind]
    g([(80, 560), (92, 340), (142, 280), (244, 280), (296, 340), (312, 560)], coat); g([(262, 340), (396, 446), (386, 488), (244, 424)], mul(coat, .82)); c_(396, 458, 24, sk); g([(172, 240), (228, 240), (232, 292), (168, 292)], mul(sk, .92)); c_(200, 192, 62, sk); g([(256, 186), (274, 206), (256, 212)], sk)
    if kind == 'pavel':
        g([(138, 200), (136, 160), (156, 140), (166, 176), (160, 214), (148, 226)], (214, 214, 218)); g([(212, 218), (262, 214), (272, 232), (236, 238), (208, 236)], (222, 222, 226)); l_((214, 186), (264, 184), (40, 40, 46), 4); c_(240, 190, 15, (40, 40, 46)); c_(240, 190, 11, (196, 214, 226)); l_((150, 184), (226, 186), (40, 40, 46), 3); g([(158, 280), (200, 330), (238, 280)], (206, 200, 184)); g([(108, 420), (170, 420), (166, 470), (112, 470)], mul(coat, .8)); l_((126, 414), (126, 440), GOLD_, 4)
    if kind == 'sonya':
        h = (104, 58, 40); g([(136, 216), (130, 146), (172, 104), (238, 110), (262, 158), (216, 152), (176, 176), (170, 240), (178, 330), (140, 372), (112, 340), (124, 260)], h); g([(150, 276), (250, 276), (232, 322), (166, 322)], mul(coat, .86)); l_((182, 316), (178, 380), (240, 236, 226), 4); l_((220, 316), (224, 372), (240, 236, 226), 4)
    if kind == 'general':
        g([(132, 176), (128, 138), (166, 116), (240, 116), (268, 142), (264, 166), (298, 180), (262, 186)], (70, 80, 56)); g([(130, 176), (132, 156), (264, 154), (266, 176)], (150, 36, 36)); g([(236, 172), (304, 182), (296, 194), (240, 190)], (22, 22, 26)); c_(222, 146, 10, GOLD_); g([(96, 330), (148, 284), (164, 300), (116, 346)], GOLD_); [g([(212 + 24 * q, 372), (230 + 24 * q, 372), (230 + 24 * q, 386), (212 + 24 * q, 386)], ((190, 40, 40), (60, 90, 170), (230, 190, 80))[q]) for q in range(3)]; g([(136, 186), (150, 182), (154, 226), (142, 226)], (120, 116, 112)); g([(170, 286), (200, 316), (234, 286), (226, 340), (180, 340)], (196, 190, 160)); g([(194, 306), (210, 306), (212, 380), (202, 392), (192, 380)], (40, 46, 34))
    if kind == 'guard':
        g([(136, 200), (134, 152), (172, 124), (236, 128), (258, 156), (180, 160), (160, 206)], (34, 30, 30)); g([(168, 284), (202, 372), (238, 284)], (236, 238, 242)); g([(194, 300), (212, 300), (214, 366), (203, 378), (192, 366)], (24, 26, 34)); c_(152, 200, 6, (230, 230, 230)); l_((152, 204), (146, 262), (220, 220, 220), 3)
    if kind == 'money':
        g([(134, 206), (128, 150), (170, 118), (244, 124), (264, 152), (190, 150), (166, 176), (158, 220)], (72, 60, 54)); g([(158, 282), (200, 350), (246, 282)], (240, 238, 232)); g([(186, 284), (200, 330), (216, 284)], sk); g([(366, 436), (384, 450), (374, 470), (356, 456)], GOLD_)
    if kind == 'janis0': g([(136, 206), (130, 146), (172, 108), (238, 112), (264, 154), (214, 148), (176, 168), (164, 220)], (196, 160, 96)); g([(134, 280), (254, 280), (238, 320), (150, 320)], mul(coat, .7)); l_((146, 286), (252, 290), (30, 32, 38), 13); c_(152, 306, 28, (30, 32, 38)); c_(152, 306, 18, (200, 60, 50)); c_(246, 312, 26, (30, 32, 38)); c_(246, 312, 17, (200, 60, 50))
    if kind == 'janis':
        g([(136, 206), (130, 146), (172, 108), (238, 112), (264, 154), (214, 148), (176, 168), (164, 220)], (196, 160, 96)); l_((160, 116), (222, 112), (30, 32, 38), 14); c_(170, 196, 30, (30, 32, 38)); c_(170, 196, 20, (200, 60, 50)); l_((150, 126), (158, 176), (30, 32, 38), 12); g([(134, 280), (254, 280), (238, 320), (150, 320)], mul(coat, .7))
    if kind in ('man', 'beria'):
        g([(136, 200), (132, 150), (172, 122), (238, 126), (260, 154), (184, 158), (160, 206)], (70, 62, 58) if kind == 'man' else (30, 26, 28)); g([(172, 284), (202, 350), (234, 284)], (226, 222, 210)); g([(196, 300), (210, 300), (211, 356), (203, 366), (194, 356)], (90, 40, 40))
        if kind == 'beria': l_((214, 186), (264, 184), (26, 26, 28), 5); c_(240, 190, 14, (26, 26, 28)); c_(240, 190, 9, (216, 222, 226))
    return np.dstack([im, m[..., 0]])


def bust(fr, kind, x, y, h, d=1, k=1.0, a=1.0):
    """x = the middle of the chest, y = the lower edge"""
    h = int(h); w = int(h * .75); s = art(f'b{kind}{h}', lambda: cv2.resize(art('B' + kind, lambda: _bust(kind)), (w, h), interpolation=cv2.INTER_AREA)); s = s if d > 0 else s[:, ::-1]
    if abs(k - 1) > .01: s = s.copy(); s[..., :3] = (s[..., :3] * k).clip(0, 255).astype(np.uint8)
    blit(fr, s, int(x - w * (.47 if d > 0 else .53)), int(y - h), a)


# ---- the clock room
def _clockroom():
    im = grad(H, W, (44, 34, 32), (26, 22, 24)); r = np.random.default_rng(4); bh = 30
    for j in range(H // bh + 1):
        for i in range(-1, W // 76 + 1): x = i * 76 + (38 if j % 2 else 0); c = mul((86, 50, 42), .55 + .16 * r.random()); cv2.rectangle(im, (x + 2, j * bh + 2), (x + 73, j * bh + bh - 2), c, -1)
    wx, wy, ww, wh = (int(W * .60), int(H * .15), 210, 330) if not V else (int(W * .66), int(H * .275), 230, 330); v = grad(wh, ww, (10, 16, 36), (50, 62, 96)); [cv2.rectangle(v, (int(ww * q / 7), int(wh * (.72 - .10 * r.random()))), (int(ww * q / 7) + 30, wh), (18, 24, 40), -1) for q in range(7)]; onion(v, ww * .34, wh, .62, (34, 60, 62), (30, 34, 50)); [cv2.circle(v, (int(ww * r.random()), int(wh * (.78 + .2 * r.random()))), 2, (255, 210, 130), -1) for _ in range(40)]
    m = np.zeros((wh, ww), np.uint8); cv2.rectangle(m, (0, ww // 2), (ww, wh), 255, -1); cv2.circle(m, (ww // 2, ww // 2), ww // 2, 255, -1); cv2.ellipse(im, (wx + ww // 2, wy + ww // 2), (ww // 2 + 16, ww // 2 + 16), 0, 180, 360, (120, 104, 90), -1, cv2.LINE_AA); cv2.rectangle(im, (wx - 16, wy + ww // 2), (wx + ww + 16, wy + wh + 14), (120, 104, 90), -1); p = im[wy:wy + wh, wx:wx + ww]; p[m > 0] = v[m > 0]; cv2.line(im, (wx + ww // 2, wy), (wx + ww // 2, wy + wh), (70, 60, 54), 6); cv2.line(im, (wx, wy + wh // 2), (wx + ww, wy + wh // 2), (70, 60, 54), 6)
    return im


CRD = dict(dx=.74, dy=.80, g=(.25, .47), s=1.0) if not V else dict(dx=.60, dy=.655, g=(.30, .40), s=.92)


def clockroom(t, ring=0.0, writing=0.0, sonya=0.0, phone=0.0, old=False, push=0.0, tea=0.0, run=1.0):
    fr = art('croom', _clockroom).copy(); glow = np.zeros_like(fr); gx, gy = W * CRD['g'][0], H * CRD['g'][1]; k = 1.0 if not V else .92; a = t * .22 * run; br = (176, 138, 74)
    cv2.rectangle(fr, (int(gx - 330 * k), int(gy + 250 * k)), (int(gx + 340 * k), int(gy + 286 * k)), (58, 58, 64), -1); [cv2.rectangle(fr, (int(gx + q * k - 16), int(gy - 250 * k)), (int(gx + q * k + 16), int(gy + 286 * k)), (46, 46, 52), -1) for q in (-290, 300)]
    pa = 0.16 * math.sin(t * math.pi / 1.5) * run; px, py = gx + 40 * k, gy - 210 * k; L = 560 * k; ex, ey = px + L * math.sin(pa), py + L * math.cos(pa); cv2.line(fr, (int(px), int(py)), (int(ex), int(ey)), (150, 140, 120), 10, cv2.LINE_AA)
    gear(fr, gx - 120 * k, gy - 20 * k, 176 * k, 36, a, br); gear(fr, gx + 98 * k, gy - 118 * k, 84 * k, 17, -a * 36 / 17 + .09, (196, 160, 96)); gear(fr, gx + 150 * k, gy + 70 * k, 112 * k, 23, a * 36 / 23 + .05, (150, 116, 66)); gear(fr, gx - 200 * k, gy + 176 * k, 70 * k, 14, -a * 36 / 14, (160, 128, 80))
    cv2.circle(fr, (int(ex), int(ey)), int(66 * k), (150, 112, 44), -1, cv2.LINE_AA); cv2.circle(fr, (int(ex - 6), int(ey - 6)), int(58 * k), GOLD_, -1, cv2.LINE_AA); cv2.circle(fr, (int(ex - 20 * k), int(ey - 20 * k)), int(16 * k), (255, 238, 180), -1, cv2.LINE_AA)
    dx, dy, s = W * CRD['dx'], H * CRD['dy'], CRD['s']
    if old:                                                            # 1918: a watchmaker on a ladder
        lx = gx + 330 * k; [li(fr, (q, 330), (q * .7, -330), (120, 84, 50), 13, lx, gy, k) for q in (-46, 46)]; [li(fr, (-42 + 3 * q, 260 - 90 * q), (42 - 3 * q, 260 - 90 * q), (120, 84, 50), 10, lx, gy, k) for q in range(7)]; stander(fr, lx, gy + 70 * k, 1.25 * k, (74, 66, 60), -1, (60, 48, 42), (48, 44, 44), arm=(92 + 8 * math.sin(t * 3), -230 + 10 * math.sin(t * 3)), cap=(50, 46, 46)); dy = H * 1.2
    else:
        bust(fr, 'pavel', dx + (60 if not V else 90) * s, dy + 34 * s + 2 * math.sin(t * 1.3), 500 * s, -1); sonya > 0 and bust(fr, 'sonya', dx - (520 if not V else 440) * s - 60 * (1 - sonya), dy + 40 * s + 2 * math.sin(t * 1.5 + 1), 480 * s, 1, a=sonya)
        cv2.rectangle(fr, (int(dx - 590 * s) if not V else 0, int(dy)), (int(dx + 340 * s) if V else W, int(dy + 34 * s)), (142, 98, 62), -1); cv2.rectangle(fr, (int(dx - 590 * s) if not V else 0, int(dy + 34 * s)), (W, H), (66, 46, 34), -1)
        if V: cv2.rectangle(fr, (0, int(dy)), (W, int(dy + 34 * s)), (142, 98, 62), -1)
        bx, by = dx - 120 * s, dy - 4 * s; pg(fr, [(-108, 0), (108, 0), (92, -26), (0, -14), (-92, -26)], (124, 40, 36), bx, by + 6, s); pg(fr, [(-96, -4), (0, -12), (0, -34), (-88, -28)], (240, 232, 210), bx, by, s); pg(fr, [(96, -4), (0, -12), (0, -34), (88, -28)], (228, 219, 196), bx, by, s); [li(fr, (-80, -24 + 5 * q), (-10, -29 + 5 * q), (70, 90, 160), 2, bx, by, s) for q in range(4)]
        if writing > 0: q = 14 * math.sin(t * 9); li(fr, (20 + q, -28), (52 + q, -84), (30, 34, 60), 6, bx, by, s); ci(fr, 48 + q, -72, 17, (206, 160, 132), bx, by, s); li(fr, (52 + q, -68), (128, -30), mul((74, 92, 116), .82), 26, bx, by, s)
        lx = dx - 300 * s; li(fr, (0, 0), (0, -190), (64, 104, 90), 9, lx, dy, s); li(fr, (0, -190), (70, -230), (64, 104, 90), 9, lx, dy, s); pg(fr, [(40, -196), (124, -196), (100, -250), (62, -250)], (70, 120, 100), lx, dy, s); ci(glow, 82, -192, 34, (255, 220, 150), lx, dy, s); pg(glow, [(46, -194), (118, -194), (330, -6), (-60, -6)], (52, 42, 22), lx, dy, s)
        x = dx + (250 if not V else 260) * s; sh = 5 * math.sin(t * 60) * ring; pg(fr, [(-62, 0), (62, 0), (50, -48), (-50, -48)], (28, 28, 34), x + sh, dy, s); ci(fr, 0, -26, 17, (200, 200, 206), x + sh, dy, s); up = 90 * phone + 7 * ring * abs(math.sin(t * 24)); pg(fr, [(-76, -54), (-44, -62), (44, -62), (76, -54), (72, -76), (-72, -76)], (40, 40, 48), x + sh, dy - up * s, s)
        if ring > 0: [cv2.ellipse(fr, (int(x), int(dy - 40 * s)), (int((90 + 34 * q) * s), int((80 + 30 * q) * s)), 0, 200, 340, mul((255, 210, 120), ring * (.4 + .6 * math.sin(t * 20 + q) ** 2)), 4, cv2.LINE_AA) for q in range(3)]
        if tea > 0: pg(fr, [(-24, 0), (24, 0), (28, -46), (-28, -46)], (214, 220, 226), dx - 220 * s, dy, s)
        if sonya > 0: pg(fr, [(-50, 0), (50, 0), (62, -40), (-62, -40)], (196, 74, 58), dx - 400 * s, dy, s, 1); [cv2.ellipse(fr, (int(dx - 400 * s + 10 * math.sin(t * 2 + q)), int(dy - (70 + 26 * q) * s)), (int(9 * s), int(16 * s)), 0, 0, 360, (92, 80, 74), 2, cv2.LINE_AA) for q in range(3)]
    fr = (fr.astype(np.float32) * .62).astype(np.uint8); fr = light(fr, dx - 120 * s, min(dy, H * .8) - 60 * s, 470 * s, 330 * s, (96, 72, 40), .62) if not old else light(fr, gx + 160 * k, gy, 620 * k, 480 * k, (96, 76, 44), .62)
    return _push(fin(fr, (glow * .7).astype(np.uint8)), push, .56)


def bookpage(t, lines, push=0.0, photo=0.0):
    """close-up of the clock book; lines = (moment, clock time, Russian handwriting, English)"""
    fr = art('desk15', lambda: grad(H, W, (58, 40, 30), (34, 24, 20))).copy(); w, h = (1240, 760) if not V else (980, 900); x, y = (W - w) // 2 + (110 if not V else 0), (190 if not V else 500); pg(fr, [(-26, -20), (w + 26, -20), (w + 26, h + 24), (-26, h + 24)], (110, 34, 32), x, y); rect(fr, x, y, x + w, y + h, (238, 230, 208), 1); mx = x + int(w * (.22 if not V else .26))
    st = 172 if not V else 206; n = int(h / 57)
    for q in range(1, n): cv2.line(fr, (x + 10, y + q * 57), (x + w - 10, y + q * 57), (196, 204, 216), 1, cv2.LINE_AA)
    cv2.line(fr, (mx, y), (mx, y + h), (220, 130, 120), 3); blit(fr, text_spr('19 ИЮНЯ 2036, ЧЕТВЕРГ', 'hand', 54 if not V else 50, (60, 60, 70), 700), x + w // 2, y + 14, 1, 'ct'); ink = (28, 50, 150)
    for i, (T, hm, ru, en) in enumerate(lines):
        u = min(1, max(0, (t - T) / 1.3)); yy = y + 102 + i * st
        if u <= 0: continue
        blit(fr, text_spr(hm, 'hand', 88, ink, 700), mx - 18, yy - 12, min(1, u * 3), 'rt'); s = text_spr(ru, 'hand', 76 if not V else 64, ink, 700); c = s[:, :max(2, int(s.shape[1] * u))]; blit(fr, c, mx + 26, yy, 1); blit(fr, text_spr(en, 'mono', 27, (120, 40, 36), 500), mx + 30, yy + 88, fade_in(t, T + .5, .4))
        if u < 1: px, py = mx + 26 + c.shape[1], yy + 52; li(fr, (0, 0), (70, -150), (40, 40, 52), 14, px, py)
    fr = light((fr.astype(np.float32) * .60).astype(np.uint8), x + w * .42, y + h * .40, w * .52, h * .60, (110, 92, 60), .62)
    if photo > 0:                                                    # the phone takes a picture
        k = max(0, 1 - photo * 3.2) if photo < .35 else 0; a = 26; [cv2.line(fr, p, q, (255, 255, 255), 6, cv2.LINE_AA) for p, q in (((x + a, y + a), (x + a + 90, y + a)), ((x + a, y + a), (x + a, y + a + 90)), ((x + w - a, y + h - a), (x + w - a - 90, y + h - a)), ((x + w - a, y + h - a), (x + w - a, y + h - a - 90)), ((x + w - a, y + a), (x + w - a - 90, y + a)), ((x + w - a, y + a), (x + w - a, y + a + 90)), ((x + a, y + h - a), (x + a + 90, y + h - a)), ((x + a, y + h - a), (x + a, y + h - a - 90)))]; fr = (fr.astype(np.float32) * (1 - k) + 255 * k).astype(np.uint8)
    return _push(fr, push, .5, .07)


# ---- the room without windows
def case(fr, x, y, s, op=0.0, screen=0.0, t=0.0):
    """a black briefcase from the front; op = the lid"""
    if op > 0:
        h = 150 * op; pg(fr, [(-120, -70), (120, -70), (112, -70 - h), (-112, -70 - h)], (34, 34, 40), x, y, s); pg(fr, [(-108, -76), (108, -76), (102, -66 - h + 12), (-102, -66 - h + 12)], (62, 66, 76), x, y, s)
        if op > .8: pg(fr, [(-84, -88), (84, -88), (80, -196), (-80, -196)], (12, 30, 26), x, y, s); [li(fr, (-70, -184 + 18 * q), (-70 + (90 + 37 * q) % 130, -184 + 18 * q), mul((90, 230, 150), .35 + .65 * screen * (.7 + .3 * math.sin(t * 5 + q))), 5, x, y, s) for q in range(5)]
    pg(fr, [(-124, 0), (124, 0), (120, -72), (-120, -72)], (22, 22, 27), x, y, s); pg(fr, [(-120, -72), (120, -72), (116, -60), (-116, -60)], (48, 48, 56), x, y, s); [pg(fr, [(q - 12, -46), (q + 12, -46), (q + 12, -30), (q - 12, -30)], GOLD_, x, y, s) for q in (-74, 74)]
    if op <= 0: li(fr, (-34, -72), (-28, -96), (30, 30, 36), 9, x, y, s); li(fr, (-28, -96), (28, -96), (30, 30, 36), 9, x, y, s); li(fr, (28, -96), (34, -72), (30, 30, 36), 9, x, y, s)


def bunker(t, hl=None, apart=0.0, push=0.0):
    """three men at a table; hl = who is in the light (0 guard, 1 general, 2 money, None = all)"""
    fr = art('bunk', lambda: _bunker()).copy(); ty = int(H * (.655 if not V else .60)); h0 = 520 if not V else 470; P_ = [(.235, 0, 1), (.50, -96 if not V else -190, 1), (.765, 0, -1)]
    for i, kd in ((1, 'general'), (0, 'guard'), (2, 'money')):
        x, o, d = P_[i]; d = -d if apart > .5 and i != 1 else d; k = .95 if hl is None else 1.12 if hl == i else .34; k *= (1 - .35 * apart); bust(fr, kd, W * x + (d * 0), ty + 36 + o * .25 + 2 * math.sin(t * 1.2 + i * 2), h0 * (1 if i != 1 else .90), d, k)
    m = fr.copy(); cv2.ellipse(m, (W // 2, ty + (120 if not V else 130)), (int(W * (.44 if not V else .56)), 128 if not V else 150), 0, 0, 360, (92, 62, 44), -1, cv2.LINE_AA); cv2.ellipse(m, (W // 2, ty + (110 if not V else 118)), (int(W * (.44 if not V else .56)), 124 if not V else 146), 0, 0, 360, (124, 86, 60), -1, cv2.LINE_AA); fr = m; s = 1.0 if not V else .80; yy = ty + 130
    q = lambda i: .95 if hl is None or hl == i else .4
    for i, X in ((0, .27), (1, .50)): o = fr.copy(); case(o, W * X, yy + (0 if i == 0 else -30), s * (1 if i == 0 else .9)); cv2.addWeighted(o, q(i), fr, 1 - q(i), 0, fr)
    o = fr.copy(); X = W * .74
    for k in range(6): pg(o, [(-60 + 5 * (k % 2), 0), (54 + 5 * (k % 2), 0), (54 + 5 * (k % 2), -12), (-60 + 5 * (k % 2), -12)], ((120, 156, 134), (98, 134, 112))[k % 2], X, yy - 12 * k * s, s)
    pg(o, [(80, 6), (120, 0), (128, -70), (88, -66)], (18, 20, 28), X, yy, s); pg(o, [(86, 0), (114, -5), (121, -62), (93, -59)], (110, 160, 220), X, yy, s); cv2.addWeighted(o, q(2), fr, 1 - q(2), 0, fr)
    ly = int(H * (.13 if not V else .255)); f = 1 + .04 * math.sin(t * 17) * math.sin(t * 3.1); cx = W * (.5 if hl is None else (.27, .5, .74)[hl]); mm = np.zeros((H // 4, W // 4), np.float32); hw = (840 if not V else 640) if hl is None else 330; cv2.fillPoly(mm, [np.array([(W / 2 - 50, ly), (W / 2 + 50, ly), (cx + hw, H * .92), (cx - hw, H * .92)]).astype(np.int32) // 4], 1.0); mm = cv2.resize(cv2.GaussianBlur(mm, (0, 0), 15), (W, H))[..., None]
    fr = (fr.astype(np.float32) * (.36 + .62 * mm * f) + np.array([30, 22, 9] if apart < .5 else [38, 8, 6], np.float32) * mm).clip(0, 255).astype(np.uint8); cv2.line(fr, (W // 2, 0), (W // 2, ly - 30), (18, 18, 20), 5); pg(fr, [(-24, -40), (24, -40), (70, 0), (-70, 0)], (90, 94, 100), W / 2, ly); g = np.zeros_like(fr); cv2.ellipse(g, (W // 2, ly + 4), (52, 13), 0, 0, 360, (255, 226, 160), -1); return _push(fin(cv2.add(fr, g), g), push, .55)


def _bunker():
    im = grad(H, W, (44, 50, 54), (24, 27, 32)); [cv2.line(im, (x, 0), (x, H), (34, 39, 44), 3) for x in range(0, W, 240)]; [cv2.line(im, (0, y), (W, y), (36, 41, 46), 3) for y in range(120, H, 210)]; r = np.random.default_rng(2); [cv2.circle(im, (x + 20, y + 20), 5, (30, 34, 40), -1) for x in range(0, W, 240) for y in range(120, H, 210)]
    X = int(W * (.80 if not V else .74)); Y = int(H * (.10 if not V else .27)); cv2.rectangle(im, (X, Y), (X + 230, Y + 90), (30, 34, 40), -1); [cv2.line(im, (X + 10, Y + 14 + 15 * q), (X + 220, Y + 14 + 15 * q), (56, 62, 70), 5) for q in range(5)]; return im          # an air duct, no window


def dacha(t, T_PH, push=0.0):
    """the country house of the prime minister: birches, a man at the window, somebody takes the phone"""
    fr = art('dacha', _dacha).copy(); g_ = int(H * (.80 if not V else .665)); s = 1.0 if not V else .82; cx = W * (.62 if not V else .56); u = ease((t - T_PH) / 1.2)
    stander(fr, cx - 330 * s, g_ + 16, 1.22 * s, (150, 160, 176), 1, (120, 116, 114), (70, 76, 90), arm=(84 - 30 * u, -186 + 30 * u)); stander(fr, cx - (90 + 80 * (1 - u) * 0) * s, g_ + 20, 1.34 * s, (30, 33, 42), -1, (34, 30, 30), (24, 26, 34), arm=(96 - 40 * u, -190)); stander(fr, cx + 420 * s, g_ + 8, 1.2 * s, (30, 33, 42), -1, (34, 30, 30), (24, 26, 34))
    x = cx - 330 * s + 104 * s + (cx - 90 * s - 74 * s - (cx - 330 * s + 104 * s)) * u; y = g_ + 16 - (228 + 12 * math.sin(u * 3)) * s; pg(fr, [(-12, 24), (12, 20), (12, -26), (-12, -22)], (16, 18, 24), x, y, s); pg(fr, [(-9, 18), (9, 15), (9, -21), (-9, -18)], (140, 190, 240) if u < .9 else (40, 46, 56), x, y, s); return _push(fr, push, .6)


def _dacha():
    im = grad(H, W, (92, 130, 160), (206, 200, 176)); g_ = int(H * (.80 if not V else .665)); r = np.random.default_rng(9); s = 1.0 if not V else .82; cx = W * (.62 if not V else .56)
    for q in range(46): x = W * r.random(); h = H * (.25 + .2 * r.random()); pg(im, [(-50, 0), (50, 0), (0, -h)], (44 + q % 3 * 8, 82 + q % 4 * 6, 60), x, g_ - 10)
    cv2.rectangle(im, (0, g_ - 30), (W, H), (96, 128, 72), -1); c = (150, 104, 66); X = lambda q, k: pg(im, q, k, cx, g_, s); X([(-20, 0), (520, 0), (520, -330), (-20, -330)], c); [li(im, (-20, -30 * q), (520, -30 * q), mul(c, .78), 4, cx, g_, s) for q in range(1, 11)]; X([(-70, -326), (570, -326), (420, -520), (80, -520)], (120, 58, 50)); X([(240, 0), (340, 0), (340, -210), (240, -210)], (86, 54, 38))
    for x in (50, 390): X([(x - 12, -120), (x + 112, -120), (x + 112, -260), (x - 12, -260)], (226, 222, 206)); X([(x, -130), (x + 100, -130), (x + 100, -250), (x, -250)], (90, 124, 150)); li(im, (x + 50, -130), (x + 50, -250), (226, 222, 206), 7, cx, g_, s)
    for q in range(9 if not V else 6):                                           # birches
        x = W * (.03 + .058 * q if q < 6 else .90 + .035 * (q - 6)) if not V else W * (.02 + .07 * q if q < 3 else .88 + .05 * (q - 3)); w = 13 + 6 * r.random(); cv2.rectangle(im, (int(x - w), 0), (int(x + w), g_ + 30), (226, 226, 220), -1); [cv2.line(im, (int(x - w), int(y)), (int(x - w + 2 * w * r.random()), int(y) + 4), (50, 50, 54), 5) for y in np.arange(20, g_, 46) + 20 * r.random()]
    return (cv2.GaussianBlur(im, (0, 0), 1.0) * .80).astype(np.uint8)


# ---- 1953
def corridor(t, T0, T_IN, push=0.0):
    """a closed door, two guards, and a clock that runs from noon to half past ten"""
    fr = grad(H, W, (74, 56, 42), (50, 38, 30)); fl = int(H * (.80 if not V else .66)); cx = W * (.62 if not V else .5); s = 1.0 if not V else .92; cv2.rectangle(fr, (0, fl), (W, H), (58, 30, 28), -1); cv2.rectangle(fr, (0, fl), (W, fl + 12), (96, 70, 50), -1)
    for x in range(0, W, 150): cv2.rectangle(fr, (x + 16, int(fl - 300 * s)), (x + 134, fl - 24), (62, 46, 34), 4)
    op = ease((t - T_IN) / 1.4); X = lambda q, k: pg(fr, q, k, cx, fl, s); X([(-150, 0), (150, 0), (150, -500), (-150, -500)], (110, 78, 52)); X([(-128, 0), (128, 0), (128, -478), (-128, -478)], (255, 214, 140) if op > 0 else (30, 22, 18)); X([(-128, 0), (128 - 214 * op, 24 * op), (128 - 214 * op, -478 - 24 * op), (-128, -478)], (92, 60, 40)); op < .1 and [X([(a, b), (a + 92, b), (a + 92, b - 180), (a, b - 180)], (80, 50, 34)) for a in (-108, 16) for b in (-40, -260)]; ci(fr, 104 - 206 * op, -240, 9, GOLD_, cx, fl, s)
    glow = np.zeros_like(fr); op > 0 and pg(glow, [(-86, 0), (128, 0), (330, H - fl), (-250, H - fl)], mul((120, 88, 40), op), cx, fl, 1)
    hm = 12 + 10.5 * ease((t - T0) / max(1, T_IN - T0)); cy = fl - 590 * s; clockface(fr, glow, cx, cy, 74 * s, hm % 12 if hm < 24 else 0, .9)
    for d in (-1, 1): stander(fr, cx + d * 260 * s, fl + 26, 1.42 * s, (92, 100, 76), -d, (70, 54, 44), (52, 58, 70), cap=(60, 80, 120))
    return _push(fin((fr.astype(np.float32) * .74).astype(np.uint8), glow), push, .5)


def table53(t, T_BTN, T_DOOR, push=0.0):
    """June 1953: a meeting, a button, a door"""
    fr = grad(H, W, (66, 58, 48), (44, 38, 34)); ty = int(H * (.70 if not V else .60)); s = 1.0 if not V else .80; dx = W * (.86 if not V else .84); op = ease((t - T_DOOR) / .6)
    cv2.rectangle(fr, (int(W * .08), int(ty - 520 * s)), (int(W * .30), int(ty - 300 * s)), (96, 84, 66), -1); cv2.rectangle(fr, (int(W * .09), int(ty - 508 * s)), (int(W * .29), int(ty - 312 * s)), (70, 86, 92), -1)
    pg(fr, [(-120, 60), (120, 60), (120, -430), (-120, -430)], (104, 74, 50), dx, ty, s); pg(fr, [(-102, 60), (102, 60), (102, -412), (-102, -412)], (250, 216, 150) if op > 0 else (74, 50, 36), dx, ty, s)
    for i in range(4): k = ease((t - T_DOOR - .25 - .35 * i) / 1.0); k > 0 and stander(fr, dx + (40 - (70 + 105 * i) * k + (105 * i) * 0) * s, ty + 40, 1.40 * s, (92, 104, 72) if i else (104, 116, 82), -1, (70, 60, 54), (60, 66, 52), arm=(70, -190), cap=(80, 92, 62))
    n = 6 if not V else 5
    for i in range(n): X = W * (.10 + (.105 if not V else .15) * i); b = i == (3 if not V else 2); k = (.42 if t > T_DOOR and not b else .9); bust(fr, 'beria' if b else 'man', X, ty + 60 + 2 * math.sin(t + i), 400 * s, 1 if i < 3 else -1, k * (1.15 if b else 1))
    cv2.rectangle(fr, (0, ty + 18), (int(W * .78), ty + 60), (60, 92, 66), -1); cv2.rectangle(fr, (0, ty + 60), (int(W * .78), H), (62, 42, 32), -1); glow = np.zeros_like(fr); bx, by = W * (.055 if not V else .07), ty + 14; on = 0 < t - T_BTN < 2.6; pg(fr, [(-40, 8), (40, 8), (34, -8), (-34, -8)], (40, 40, 44), bx, by, s); ci(fr, 0, -12 + 5 * on, 17, (240, 60, 46) if on else (150, 34, 30), bx, by, s); on and cv2.circle(glow, (int(bx), int(by - 12)), int(90 + 30 * math.sin(t * 12)), (190, 30, 20), -1)
    return _push(fin((fr.astype(np.float32) * .80).astype(np.uint8), glow), push, .5)


# ---- the three briefcases
def cases(t, marks, op, push=0.0):
    fr = art('casebg', lambda: grad(H, W, (28, 32, 44), (14, 16, 24))).copy(); glow = np.zeros_like(fr); L = [('PRESIDENT', 1), ('MINISTER OF DEFENCE', 2), ('CHIEF OF THE GENERAL STAFF', 3)]
    if not V: cv2.rectangle(fr, (0, int(H * .74)), (W, H), (52, 40, 34), -1); cv2.rectangle(fr, (0, int(H * .74)), (W, int(H * .74) + 10), (92, 72, 58), -1)
    for i, (n, k) in enumerate(L):
        a = fade_in(t, marks[i], .3); x, y, s = (W * (.19 + .31 * i), H * .80, 1.55) if not V else (W * .5, H * (.42 + .125 * i), .98)
        o = fr.copy(); case(o, x, y, s, op, op, t); k_ = .18 + .82 * a; cv2.addWeighted(o, k_, fr, 1 - k_, 0, fr); a > 0 and cv2.ellipse(glow, (int(x), int(y - 100 * s)), (int(150 * s), int(90 * s)), 0, 0, 360, mul((36, 34, 24) if op < .5 else (18, 46, 34), a), -1); blit(fr, text_spr(n, 'osw', 38 if not V else 34, (255, 255, 255), 700), x, y + (26 if not V else 12), a, 'ct')
    return _push(fin(fr, glow), push, .6)


# ---- the red phone in Brussels
def redphone(t, ring=0.0, lift=0.0, push=0.0):
    fr = art('rphone', _rphone).copy(); glow = np.zeros_like(fr); x, y, s = (W * .36, H * .72, 1.55) if not V else (W * .5, H * .645, 1.22); sh = 4 * math.sin(t * 60) * ring; c = (196, 34, 30); cv2.ellipse(fr, (int(x), int(y + 6)), (int(210 * s), int(26 * s)), 0, 0, 360, (30, 20, 16), -1, cv2.LINE_AA)
    pg(fr, [(-170, 0), (170, 0), (118, -124), (-118, -124)], c, x + sh, y, s); pg(fr, [(-170, 0), (170, 0), (166, 14), (-166, 14)], mul(c, .6), x + sh, y, s); ci(fr, 0, -56, 47, (236, 232, 222), x + sh, y, s); ci(fr, 0, -56, 19, c, x + sh, y, s); [ci(fr, 34 * math.cos(q * .56 - 2.6), -56 + 34 * math.sin(q * .56 - 2.6), 6.5, (90, 30, 28), x + sh, y, s) for q in range(10)]; [pg(fr, [(q - 20, -124), (q + 20, -124), (q + 14, -146), (q - 14, -146)], mul(c, .8), x + sh, y, s) for q in (-78, 78)]
    up = (118 if not V else 70) * lift + 12 * ring * abs(math.sin(t * 25)); hy = y - up * s; pg(fr, [(-176, -138), (-126, -168), (126, -168), (176, -138), (170, -196), (110, -206), (-110, -206), (-170, -196)], mul(c, 1.08), x + sh, hy, s); [pg(fr, [(q - 34, -132), (q + 34, -132), (q + 28, -160), (q - 28, -160)], mul(c, .74), x + sh, hy, s) for q in (-146, 146)]
    if lift > .5: pts = [(x + (150 + 16 * math.sin(k * .9 + 0)) * s, hy - 140 * s + (y - 20 * s - hy + 140 * s) * k / 22) for k in range(23)]; cv2.polylines(fr, [np.round(pts).astype(np.int32)], False, mul(c, .55), 7, cv2.LINE_AA)
    if ring > 0 or lift > .5: [cv2.ellipse(fr, (int(x + (0 if ring > 0 else 170 * s)), int(hy - 170 * s)), (int((150 if ring > 0 else 50) * s + 46 * q * s), int((90 if ring > 0 else 50) * s + 40 * q * s)), 0, 205 if ring > 0 else -60, 335 if ring > 0 else 60, mul((255, 206, 120), (.35 + .65 * math.sin(t * (18 if ring > 0 else 9) - q) ** 2) * max(ring, lift)), 6, cv2.LINE_AA) for q in range(3)]
    ring > 0 and cv2.circle(glow, (int(x), int(hy - 160 * s)), int(200 * s), mul((120, 20, 14), ring * (.5 + .5 * math.sin(t * 18))), -1); return _push(fin(fr, glow), push, .6)


def _rphone():
    im = grad(H, W, (26, 34, 60), (18, 22, 38)); ty = int(H * (.70 if not V else .63)); r = np.random.default_rng(6); x0, y0, x1, y1 = (int(W * .05), int(H * .12), int(W * .56), int(H * .50)) if not V else (int(W * .08), int(H * .255), int(W * .92), int(H * .455)); v = grad(y1 - y0, x1 - x0, (14, 20, 44), (60, 70, 104))
    for q in range(16): bx = int((x1 - x0) * q / 15) - 30; bh = int((y1 - y0) * (.2 + .4 * r.random())); cv2.rectangle(v, (bx, y1 - y0 - bh), (bx + 66, y1 - y0), (20, 26, 46), -1); [cv2.rectangle(v, (bx + 8 + 14 * (j % 4), y1 - y0 - bh + 12 + 20 * (j // 4)), (bx + 15 + 14 * (j % 4), y1 - y0 - bh + 22 + 20 * (j // 4)), (255, 214, 140), -1) for j in range(24) if r.random() < .4]
    im[y0:y1, x0:x1] = v; cv2.rectangle(im, (x0, y0), (x1, y1), (70, 78, 100), 10); [cv2.line(im, (x0 + (x1 - x0) * q // 3, y0), (x0 + (x1 - x0) * q // 3, y1), (70, 78, 100), 7) for q in (1, 2)]; cv2.rectangle(im, (0, ty), (W, H), (84, 58, 42), -1); cv2.rectangle(im, (0, ty), (W, ty + 12), (124, 88, 64), -1); return (im * .72).astype(np.uint8)


def vault(t, push=0.0):
    """a closed steel door"""
    fr = art('vault', _vault).copy(); glow = np.zeros_like(fr); cx, cy = int(W * (.62 if not V else .5)), int(H * (.50 if not V else .43)); k = .5 + .5 * math.sin(t * 3); R = 300 if not V else 320
    a = .12 * math.sin(t * .8); [cv2.line(fr, (int(cx + 34 * math.cos(a + q * math.tau / 5)), int(cy + 34 * math.sin(a + q * math.tau / 5))), (int(cx + 130 * math.cos(a + q * math.tau / 5)), int(cy + 130 * math.sin(a + q * math.tau / 5))), (176, 182, 190), 17, cv2.LINE_AA) for q in range(5)]; cv2.circle(fr, (cx, cy), 134, (176, 182, 190), 15, cv2.LINE_AA); cv2.circle(fr, (cx, cy), 40, (206, 210, 216), -1, cv2.LINE_AA)
    lx, ly = cx, cy - R - 74; cv2.circle(fr, (lx, ly), 24, mul((255, 60, 46), .45 + .55 * k), -1, cv2.LINE_AA); cv2.circle(glow, (lx, ly), 130, mul((190, 26, 18), k), -1); return _push(fin(fr, glow, 9), push, .5)


def _vault():
    im = grad(H, W, (58, 62, 66), (34, 37, 42)); cx, cy = int(W * (.62 if not V else .5)), int(H * (.50 if not V else .43)); R = 300 if not V else 320; r = np.random.default_rng(3); im = (im * (0.92 + .10 * cv2.GaussianBlur(r.random((H, W)).astype(np.float32), (0, 0), 7)[..., None] * 2)).clip(0, 255).astype(np.uint8); [cv2.line(im, (0, y), (W, y), (44, 47, 52), 4) for y in range(90, H, 230)]; cv2.circle(im, (cx + 10, cy + 16), R + 50, (22, 24, 28), -1, cv2.LINE_AA); cv2.circle(im, (cx, cy), R + 46, (92, 98, 106), -1, cv2.LINE_AA); cv2.circle(im, (cx, cy), R + 6, (40, 43, 48), -1, cv2.LINE_AA); cv2.circle(im, (cx, cy), R, (124, 131, 140), -1, cv2.LINE_AA); cv2.circle(im, (cx, cy), int(R * .74), (108, 115, 124), -1, cv2.LINE_AA); cv2.circle(im, (cx, cy), int(R * .74), (84, 90, 98), 5, cv2.LINE_AA)
    for q in range(16): a = q * math.tau / 16; cv2.circle(im, (int(cx + R * .87 * math.cos(a)), int(cy + R * .87 * math.sin(a))), 14, (76, 82, 90), -1, cv2.LINE_AA)
    cv2.rectangle(im, (0, int(H * (.90 if not V else .66))), (W, H), (28, 30, 35), -1); return (im * .80).astype(np.uint8)


# ---- the television
def tvset(t, kind, on=9.0, push=0.0):
    fr = grad(H, W, (36, 34, 40), (24, 22, 28)); fl = int(H * (0.66 if V else 0.82)); cv2.rectangle(fr, (0, fl), (W, H), (30, 22, 20), -1)
    for x in range(0, W, 110): [cv2.circle(fr, (x + (55 if (j % 2) else 0), 60 + j * 110), 12, (46, 42, 50), -1, cv2.LINE_AA) for j in range(int(fl / 110))]
    tw, th = (860, 580) if V else (900, 600); x0 = W // 2 - tw // 2 + (0 if V else 180); y0 = int(H * (0.262 if V else 0.135)); cv2.rectangle(fr, (x0 - 130, y0 + th + 64), (x0 + tw + 130, fl + 60), (58, 38, 28), -1); cv2.rectangle(fr, (x0 - 46, y0 - 40), (x0 + tw + 46, y0 + th + 64), (66, 48, 38), -1); cv2.rectangle(fr, (x0 - 14, y0 - 12), (x0 + tw + 14, y0 + th + 12), (16, 16, 20), -1); sc = np.zeros((th, tw, 3), np.uint8)
    if kind == 'news':
        sc[:] = grad(th, tw, (18, 26, 52), (8, 12, 26)); bx = tw // 2; cv2.rectangle(sc, (bx - 130, 60), (bx + 130, 380), (206, 206, 210), -1); cv2.rectangle(sc, (bx - 118, 72), (bx + 118, 368), (92, 98, 110), -1); pg(sc, [(-96, 0), (-84, -84), (-44, -112), (44, -112), (84, -84), (96, 0)], (44, 48, 58), bx, 368); cv2.circle(sc, (bx, 196), 58, (58, 62, 72), -1, cv2.LINE_AA); pg(sc, [(60, 0), (130, -70), (130, -34), (96, 0)], (10, 10, 12), bx, 380); blit_(sc, text_spr('20:40', 'osw', 84, (255, 255, 255), 700), bx, 398); cv2.rectangle(sc, (0, th - 76), (tw, th), (150, 26, 28), -1); blit_(sc, text_spr('ВО СНЕ · IN HIS SLEEP', 'osw', 42, (255, 255, 255), 700), bx, th - 66)
    elif kind == 'order':
        sc[:] = (26, 30, 44); pg(sc, [(0, 0), (tw - 260, 0), (tw - 260, th - 40), (0, th - 40)], (238, 234, 224), 130, 20); blit_(sc, text_spr('ПРИКАЗ', 'osw', 58, (30, 30, 36), 700), tw // 2, 34); [cv2.rectangle(sc, (180, 130 + 36 * q), (tw - 180 - (70 * (q % 3)), 154 + 36 * q), (16, 16, 20), -1) for q in range(6)]; k = fade_in(on, 0, .4)
        if k > 0: blit_(sc, text_spr('21 ИЮНЯ · СУББОТА', 'osw', 46, (190, 26, 28), 700), tw // 2 - 60, th - 214); p = [(int(tw * .56 + 7 * q), int(th - 96 + 26 * math.sin(q * 1.1) * math.exp(-q * .05))) for q in range(int(26 * min(1, on / .8)) + 2)]; cv2.polylines(sc, [np.array(p)], False, (28, 50, 150), 5, cv2.LINE_AA)
    elif kind == 'news16':
        sc[:] = grad(th, tw, (60, 20, 24), (22, 10, 14)); b_ = art('Bgeneral', lambda: _bust('general')); q_ = cv2.resize(b_, (420, 560), interpolation=cv2.INTER_AREA); m_ = q_[:th - 40, :, 3:4].astype(np.float32) / 255; x_ = tw // 2 - 200; r_ = sc[40:, x_:x_ + 420]; sc[40:, x_:x_ + 420] = (r_ * (1 - m_) + q_[:th - 40, :, :3] * m_).astype(np.uint8); cv2.rectangle(sc, (0, th - 76), (tw, th), (150, 26, 28), -1); blit_(sc, text_spr('ГЕНЕРАЛ · THE GENERAL', 'osw', 42, (255, 255, 255), 700), tw // 2, th - 66)
    elif kind == 'thief': _thief(sc, t); cv2.rectangle(sc, (0, th - 76), (tw, th), (150, 26, 28), -1); blit_(sc, text_spr('ВОР · THE THIEF', 'osw', 42, (255, 255, 255), 700), tw // 2, th - 66)
    else:
        hz = int(th * .52); sc[:hz] = grad(hz, tw, (12, 24, 66), (60, 96, 160)); sc[hz:] = grad(th - hz, tw, (40, 70, 124), (12, 22, 52)); cv2.circle(sc, (int(tw * .74), int(th * .20)), 44, (238, 242, 236), -1, cv2.LINE_AA); r = np.random.default_rng(6)
        for i in range(16): pg(sc, [(-26, 0), (26, 0), (0, -70 - 50 * r.random())], (10, 18, 40), int(tw * i / 15), hz + 4)
        for i in range(3): _swan(sc, ((t * 26 + i * 250) % (tw + 160)) - 80, hz + 34 + 14 * i, 0.62 + 0.10 * i)
        a = 0.5 + 0.5 * math.sin(t * 1.5); [_dancer(sc, tw * x + 16 * math.sin(t * 0.75), th * .96 - (8 if i % 2 else 0), 1.02 + (0.16 if i == 2 else 0), a if i % 2 == 0 else 1 - a) for i, x in enumerate((.18, .34, .50, .66, .82))]
    sc[::3] = (sc[::3] * 0.86).astype(np.uint8); fr[y0:y0 + th, x0:x0 + tw] = sc; g = np.zeros_like(fr); g[y0:y0 + th, x0:x0 + tw] = sc // 2; fr = cv2.add(fr, cv2.resize(cv2.GaussianBlur(cv2.resize(g, (W // 8, H // 8)), (0, 0), 14), (W, H)))
    ty = int(H * (0.735 if V else 0.93)); cv2.rectangle(fr, (0, ty), (W, H), (52, 36, 30), -1); cv2.rectangle(fr, (0, ty), (W, ty + 10), (104, 78, 60), -1); return _push(fr, push, 0.42 if V else 0.40, 0.08)


def blit_(sc, s, x, y):
    """text on a small picture (centred)"""
    h, w = s.shape[:2]; x, y = int(x - w / 2), int(y); a = s[..., 3:4].astype(np.float32) / 255; h = min(h, sc.shape[0] - y); r = sc[y:y + h, x:x + w].astype(np.float32); sc[y:y + h, x:x + w] = (r * (1 - a[:h, :r.shape[1]]) + s[:h, :r.shape[1], :3] * a[:h, :r.shape[1]]).astype(np.uint8)


# ---- the belfry
def bellp(fr, glow, x, y, s, a, c=(168, 126, 66)):
    R = lambda q: [(p * math.cos(a) - o * math.sin(a), p * math.sin(a) + o * math.cos(a)) for p, o in q]
    pg(fr, R([(-16, 0), (16, 0), (16, 26), (-16, 26)]), mul(c, .6), x, y, s); pg(fr, R([(-30, 24), (30, 24), (52, 48), (62, 110), (76, 160), (104, 196), (104, 212), (-104, 212), (-104, 196), (-76, 160), (-62, 110), (-52, 48)]), c, x, y, s); pg(fr, R([(-104, 196), (104, 196), (104, 212), (-104, 212)]), mul(c, 1.3), x, y, s); pg(fr, R([(-40, 50), (-24, 40), (-34, 120), (-46, 176), (-64, 178), (-50, 110)]), mul(c, 1.45), x, y, s); q = R([(0, 216)])[0]; b = a * 1.6; ci(fr, q[0] - 30 * math.sin(b), q[1] + 6, 19, mul(c, .5), x, y, s)


def bells(t, T_ON, push=0.0, song=False):
    fr = art('belfry', _belfry).copy(); glow = np.zeros_like(fr); rg = np.zeros_like(fr); on = min(1, max(0, (t - T_ON) / 1.0)); on = 1.0 if song else on; k = 1.0 if not V else .82; cx = W * (.56 if not V else .5); y0 = H * (.13 if not V else .27)
    cv2.rectangle(fr, (0, int(y0 - 40)), (W, int(y0 + 6)), (74, 50, 36), -1); cv2.rectangle(fr, (0, int(y0 - 40)), (W, int(y0 - 30)), (110, 78, 56), -1); L = [(-470, .82, 2.3), (-250, 1.05, 1.9), (30, 1.62, 1.35), (330, 1.15, 1.75), (570, .78, 2.5)] if not V else [(-400, .80, 2.3), (-205, .98, 1.9), (30, 1.50, 1.35), (270, 1.02, 1.75), (440, .74, 2.5)]
    for i, (x, s, w) in enumerate(L): a = .30 * on * math.sin((t - T_ON) * w * 2.1 + i); bellp(fr, glow, cx + x * k, y0, s * k * 1.12, a, ((168, 126, 66), (150, 118, 74))[i % 2]); on > 0 and [cv2.ellipse(rg, (int(cx + x * k), int(y0 + 170 * s * k)), (int((130 + 150 * q_) * s * k), int((110 + 120 * q_) * s * k)), 0, 0, 360, mul(GOLD_, on * .38 * (1 - q_)), 3, cv2.LINE_AA) for q_ in ((t * .9 + i * .23) % 1, (t * .9 + i * .23 + .5) % 1)]
    fr = cv2.add(fr, rg)
    if not song:
        fy = H * (.90 if not V else .655); s = 1.55 if not V else 1.30; px = W * (.20 if not V else .22); pull = ease((t - T_ON + .5) / .6); li(fr, (66, 0), (66, -150), (70, 74, 82), 15, px, fy, s); li(fr, (66, -150), (66 + 80 * (1 - 2 * pull), -250 + 40 * pull), (190, 60, 46), 13, px, fy, s); stander(fr, px - 34 * s, fy + 4, s, (74, 92, 116), 1, (214, 214, 218), (46, 52, 66), arm=(96 + 70 * (1 - 2 * pull), -240 + 40 * pull)); stander(fr, W * (.88 if not V else .82), fy + 4, s * .98, (206, 98, 66), -1, (104, 58, 40), (52, 60, 84), bun=True)
        fr = light((fr.astype(np.float32) * .74).astype(np.uint8), px + 60, fy - 200, 300, 330, (80, 60, 34), .5)
    return _push(fr, push, .45)


def _belfry():
    im = grad(H, W, (10, 15, 34), (44, 54, 88)); r = np.random.default_rng(12); hz = int(H * (.80 if not V else .60))
    for q in range(50): x = int(W * r.random()); h = int(H * (.04 + .12 * r.random())); cv2.rectangle(im, (x, hz - h), (x + 50, hz), mul((26, 34, 56), .8 + .4 * r.random()), -1); [cv2.rectangle(im, (x + 6 + 12 * (j % 4), hz - h + 8 + 16 * (j // 4)), (x + 11 + 12 * (j % 4), hz - h + 15 + 16 * (j // 4)), (240, 196, 120), -1) for j in range(16) if r.random() < .35 and 8 + 16 * (j // 4) < h]
    fl = int(H * (.90 if not V else .655)); cv2.rectangle(im, (0, hz), (W, fl), (92, 40, 36), -1); [cv2.line(im, (0, y), (W, y), (70, 30, 28), 2) for y in range(hz, fl, 22)]; cv2.rectangle(im, (0, hz - 12), (W, hz + 8), (160, 150, 134), -1); cv2.rectangle(im, (0, fl), (W, H), (50, 40, 40), -1)
    for x in ((-.02, .10), (.34, .385), (.70, .745), (.93, 1.02)) if not V else ((-.02, .06), (.47, .53), (.94, 1.02)): cv2.rectangle(im, (int(W * x[0]), 0), (int(W * x[1]), fl), (104, 46, 40), -1); cv2.rectangle(im, (int(W * x[0]), 0), (int(W * x[0]) + 8, fl), (150, 78, 66), -1)
    return (im * .84).astype(np.uint8)


# ---- the stairs of the tower, after the shot
def dust(t, T_LIGHT, push=0.0):
    fr = art('dustbg', _dust).copy(); s = 1.45 if not V else 1.32; gy = int(H * (.86 if not V else .66)); X, Y = W * (.60 if not V else .58), gy - (120 if not V else 118); br = 1.6 * math.sin(t * 1.5)
    c, w_ = (150, 158, 168), (222, 222, 224); pg(fr, [(30, 4), (-50, -30), (-66, -16), (-58, 66), (-34, 66), (-30, 12), (20, 34)], (108, 112, 120), X, Y, s); pg(fr, [(34, 0), (30, -40), (-40, -56), (-62, -40), (-40, 90), (-16, 90), (-22, -10), (10, 10)], (124, 128, 136), X, Y, s); pg(fr, [(42, 2), (50, -92), (28, -140 + br), (-12, -142 + br), (-28, -108), (-10, -30), (0, 2)], c, X, Y, s)
    ci(fr, -8, -172 + br, 27, (214, 186, 168), X, Y, s); pg(fr, [(24, -170 + br), (24, -192 + br), (8, -198 + br), (8, -176 + br), (14, -154 + br)], w_, X, Y, s); pg(fr, [(-36, -160 + br), (-10, -162 + br), (-8, -150 + br), (-34, -150 + br)], w_, X, Y, s); pg(fr, [(-60, -36), (4, -44), (6, -108), (-58, -100)], (150, 58, 52), X, Y + br, s); pg(fr, [(-56, -40), (0, -47), (2, -104), (-54, -97)], (178, 78, 68), X, Y + br, s); li(fr, (12, -120 + br), (-14, -70), mul(c, .85), 19, X, Y, s); li(fr, (-14, -70), (-44, -66), mul(c, .85), 15, X, Y, s); ci(fr, -46, -66, 9, (214, 186, 168), X, Y, s)
    k = ease((t - T_LIGHT) / .9); sx = W * (.16 if not V else .13) + (W * (.10 if not V else .10)) * k; stander(fr, sx, gy + 6, s * .98, (206, 98, 66), 1, (104, 58, 40), (52, 60, 84), arm=(84, -196), bun=True); hx, hy = sx + 94 * s, gy - 196 * s; m = np.zeros((H // 4, W // 4), np.float32); cv2.fillPoly(m, [np.array([(hx, hy - 8), (hx, hy + 8), (X + 200 * s, Y + 40 * s), (X + 200 * s, Y - 250 * s)]).astype(np.int32) // 4], 1.0); m = cv2.resize(cv2.GaussianBlur(m, (0, 0), 7), (W, H))[..., None] * k; fr = (fr.astype(np.float32) * (.34 + .74 * m) + np.array([44, 42, 34], np.float32) * m).clip(0, 255).astype(np.uint8); cv2.circle(fr, (int(hx), int(hy)), 9, (255, 250, 230), -1, cv2.LINE_AA)
    r = np.random.default_rng(1)
    for i in range(150): x = (W * r.random() + 14 * math.sin(t * .6 + i)) % W; y = (H * r.random() + t * (14 + 22 * r.random())) % H; b = .22 + .78 * float(m[int(y), int(x), 0]); cv2.circle(fr, (int(x), int(y)), 2 if i % 3 else 3, mul((200, 196, 188), b), -1, cv2.LINE_AA)
    return _push(fr, push, .55)


def _dust():
    im = grad(H, W, (70, 60, 58), (52, 46, 48)); r = np.random.default_rng(8); gy = int(H * (.86 if not V else .66)); bh = 58
    for j in range(H // bh + 1): [cv2.rectangle(im, (i * 128 + (64 if j % 2 else 0) + 2, j * bh + 2), (i * 128 + (64 if j % 2 else 0) + 125, j * bh + bh - 2), mul((112, 98, 92), .72 + .22 * r.random()), -1) for i in range(-1, W // 128 + 1)]
    cv2.rectangle(im, (0, gy), (W, H), (76, 70, 70), -1); x0 = int(W * (.50 if not V else .44)); [(cv2.rectangle(im, (x0 + i * 150, gy - (i + 1) * 60), (W, gy - i * 60), mul((148, 140, 136), 1 - .06 * i), -1), cv2.rectangle(im, (x0 + i * 150 - 6, gy - (i + 1) * 60), (W, gy - (i + 1) * 60 + 11), (182, 174, 168), -1)) for i in range(8)]
    for _ in range(36): x = W * r.random(); q = 8 + 26 * r.random(); pg(im, [(-q, 0), (q, 0), (q * .5, -q), (-q * .6, -q * .8)], mul((132, 100, 90), .7 + .4 * r.random()), x, gy + 10 + (H - gy) * .3 * r.random())
    return im


# ---- the forest at the border
def forest(t, T_OFF, push=0.0):
    """Jānis listens; the lamp of the train goes out when the generator stops"""
    fr = art('forbg', _forest).copy(); glow = np.zeros_like(fr); on = 1.0 if t < T_OFF else max(0, 1 - (t - T_OFF) / .5); on *= 1 if t < T_OFF - 1.2 else (.55 + .45 * math.sin(t * 40)); gy = int(H * (.74 if not V else .60)); x, s = W * (.70 if not V else .62), 1.0 if not V else .80
    for q in range(3): pg(fr, [(-150, 0), (150, 0), (150, -96), (-150, -96)], mul((58, 70, 60), .62), x + (q - 1) * 316 * s, gy - 16, s); [ci(fr, d, 0, 15, (16, 18, 20), x + (q - 1) * 316 * s, gy - 16, s) for d in (-104, -66, 66, 104)]
    for q in (-1, 0, 1): lx = x + q * 316 * s; cv2.circle(fr, (int(lx), int(gy - 128 * s)), 8, mul((255, 214, 130), .12 + .88 * on), -1, cv2.LINE_AA); cv2.circle(glow, (int(lx), int(gy - 120 * s)), int(78 * s), mul((170, 116, 46), on), -1)
    fr2 = art('forfr', _forest_front); a = fr2[..., 3:4].astype(np.float32) / 255; fr = (fr * (1 - a) + fr2[..., :3] * a).astype(np.uint8)
    for k in range(3): mx = W * (.36 + .10 * k) if not V else W * (.50 + .16 * k); my = gy + (100 + 30 * k) * s; li(fr, (0, 0), (0, -150), (120, 128, 136), 7, mx, my, s); cv2.ellipse(fr, (int(mx), int(my - 160 * s)), (int(24 * s), int(34 * s)), 0, 0, 360, (62, 70, 80), -1, cv2.LINE_AA); cv2.circle(fr, (int(mx), int(my - 160 * s)), 5, mul((90, 230, 140), .4 + .6 * (int(t * 2 + k) % 2)), -1, cv2.LINE_AA)
    by = H * (1.02 if not V else .70); bust(fr, 'janis', W * (.17 if not V else .20), by, 620 if not V else 500, 1, .80)
    if V: fr[int(by):] = (fr[int(by):] * .8).astype(np.uint8); cv2.rectangle(fr, (0, int(by) - 26), (int(W * .56), int(by) + 8), (74, 66, 58), -1)
    wx, wy, ww = (int(W * .40), int(H * .22), int(W * .54)) if not V else (70, 572, W - 140); rect(fr, wx, wy - 62, wx + ww, wy + 62, (6, 12, 14), .72); xs = np.linspace(0, 1, 260); tt = t - (1 - xs) * 3.2; am = np.where(tt < T_OFF, 1.0, np.maximum(0, 1 - (tt - T_OFF) / .35)); yy = wy + 40 * am * np.sin(tt * 34) * (.75 + .25 * np.sin(tt * 5.1)) + 2 * np.sin(tt * 90 + xs * 40)
    cv2.polylines(fr, [np.stack([wx + xs * ww, yy], 1).astype(np.int32)], False, (110, 240, 160) if t < T_OFF + .4 else (255, 90, 70), 4, cv2.LINE_AA); blit(fr, text_spr('GENERATOR' if t < T_OFF + .4 else 'NO SOUND', 'mono', 24, (110, 240, 160) if t < T_OFF + .4 else (255, 90, 70), 500), wx + 16, wy - 56, 1); return _push(fin(fr, glow), push, .6)


def _pines(im, r, y, n, h0, c, mask=None):
    for _ in range(n):
        x = W * r.random(); h = h0 * (.75 + .5 * r.random()); w = h * .20
        for q in range(4): a, b = y - h * (.12 + .22 * q), y - h * (.12 + .22 * q) - h * .34; T_ = np.array([(x - w * (1 - .2 * q), a), (x + w * (1 - .2 * q), a), (x, b)]).astype(np.int32); cv2.fillPoly(im, [T_], mul(c, .85 + .06 * q), cv2.LINE_AA); mask is not None and cv2.fillPoly(mask, [T_], 255, cv2.LINE_AA)


def _forest():
    im = grad(H, W, (8, 14, 28), (40, 56, 72)); r = np.random.default_rng(22); gy = int(H * (.74 if not V else .60)); [im.__setitem__((int(gy * .6 * r.random()), int(W * r.random())), int(60 + 130 * r.random())) for _ in range(200)]; _pines(im, r, gy - 30, 60, H * .30, (22, 38, 42)); _pines(im, r, gy - 10, 44, H * .34, (16, 30, 32)); cv2.rectangle(im, (0, gy - 14), (W, H), (18, 28, 26), -1); return im


def _forest_front():
    im = np.zeros((H, W, 3), np.uint8); m = np.zeros((H, W), np.uint8); r = np.random.default_rng(5); gy = int(H * (.74 if not V else .60))
    for x, h in ((.44, .50), (.535, .44), (.66, .56), (.80, .47), (.91, .55), (.985, .5)) if not V else ((.40, .30), (.56, .27), (.74, .33), (.92, .30)):
        X = W * x; w = H * h * .16; cv2.rectangle(im, (int(X - 7), int(gy - 40)), (int(X + 7), int(gy + 50)), (20, 18, 18), -1); cv2.rectangle(m, (int(X - 7), int(gy - 40)), (int(X + 7), int(gy + 50)), 255, -1)
        for q in range(5): a = gy - 60 - H * h * .16 * q; T_ = np.array([(X - w * (1 - .17 * q), a), (X + w * (1 - .17 * q), a), (X, a - H * h * .26)]).astype(np.int32); cv2.fillPoly(im, [T_], (9, 18, 20), cv2.LINE_AA); cv2.fillPoly(m, [T_], 255, cv2.LINE_AA)
    fy = int(gy + 70); im[fy:] = (12, 20, 20); m[fy:] = 255
    for x in range(0, W, 64): cv2.line(im, (x, fy - 70), (x, fy + 10), (70, 78, 84), 5); cv2.line(m, (x, fy - 70), (x, fy + 10), 255, 5)
    for q in range(4): cv2.line(im, (0, fy - 64 + 20 * q), (W, fy - 64 + 20 * q), (70, 78, 84), 2); cv2.line(m, (0, fy - 64 + 20 * q), (W, fy - 64 + 20 * q), 255, 2)
    return np.dstack([im, m])


# ---- small stories in front of the tower
def redsq(t, kind, push=0.0, T_A=0.0):
    """ambulance = the night of 19 June, morning = silent bells, 1917 = the shell, dawn = the general walks in"""
    u, cx, gy = TV_H
    if kind == 'ambulance':
        fr, glow = tower(t, 3 + 40 / 60); X = cx * W; q = max(0, t - T_A); x = X + 40 * u - (20 + 46 * q) * (1.6 if not V else 1.0); y = gy + 60 * u; s = 1.35 * u * 1.3; pg(fr, [(-150, -20), (96, -20), (96, -140), (-150, -140)], (226, 230, 234), x, y, s, -1); pg(fr, [(96, -20), (150, -20), (146, -74), (116, -124), (96, -130)], (214, 219, 224), x, y, s, -1); pg(fr, [(104, -76), (138, -76), (114, -118), (104, -120)], (60, 80, 100), x, y, s, -1); pg(fr, [(-150, -64), (96, -64), (96, -50), (-150, -50)], (190, 40, 40), x, y, s, -1); pg(fr, [(-46, -122), (-28, -122), (-28, -76), (-46, -76)], (190, 40, 40), x, y, s, -1); pg(fr, [(-60, -108), (-14, -108), (-14, -90), (-60, -90)], (190, 40, 40), x, y, s, -1); pg(fr, [(-20, -140), (30, -140), (26, -156), (-16, -156)], (44, 58, 96), x, y, s, -1); [ci(fr, d, -20, 24, (18, 20, 24), x, y, s, -1) for d in (-96, 98)]; [ci(fr, d, -20, 10, (130, 136, 142), x, y, s, -1) for d in (-96, 98)]; pg(glow, [(150, -56), (520, -100), (520, 20)], (66, 60, 42), x, y, s, -1)
        for d in (-130, 130): soldier(fr, X + d * u, gy + 8, 1.0 * u, (52, 56, 70), -1 if d > 0 else 1, False)
    elif kind == 'morning':
        fr, glow = tower(t, 9.02, sky='day', lit=1.0); glow[:] = 0; X = cx * W; rng = np.random.default_rng(17); n = 13 if not V else 9
        for i in range(n): c = [(90, 110, 150), (160, 92, 80), (110, 140, 110), (180, 160, 120), (120, 96, 130)][i % 5]; k = (i + .5) / n; st = i % 3; x = W * (k * .96 + .02) + (26 * math.sin(t * .3 + i) if st else 0); d = 1 if x < X else -1; stander(fr, x, gy + (50 + 90 * ((i * 37 % 10) / 10)) * u, (1.0 + .4 * ((i * 37 % 10) / 10)) * u * 1.05, c, d, [(60, 44, 38), (150, 120, 80), (40, 34, 36)][i % 3], (50, 56, 72))
        fr = (fr * .86).astype(np.uint8)
    elif kind == '1917':
        k = t - T_A; fr, glow = tower(t, 11 + (30 + min(8, 2 * max(0, 5 + min(k, 0)))) / 60, sky='old', lit=1.0); X, Y = cx * W, gy - 776 * u; r = np.random.default_rng(6)
        for i in range(12): soldier(fr, W * (.02 + .028 * i) if i < 7 else W * (.90 + .025 * (i - 7)), gy + (20 + 22 * (i % 4)) * u, 1.0 * u, (96, 86, 70), 1 if i < 7 else -1)
        if 0 < k < 5: e = math.exp(-k * 1.8); cv2.circle(glow, (int(X), int(Y)), int((70 + 200 * ease(k * 2)) * u), mul((255, 180, 90), e), -1); [cv2.circle(fr, (int(X + (r.random() - .5) * 700 * u * min(k, 1.5)), int(Y + (-160 * r.random() * k + 230 * k * k) * u)), 5, (90, 70, 56), -1, cv2.LINE_AA) for i in range(26)]
        if k > 0: cv2.line(fr, (int(X - 60 * u), int(Y - 40 * u)), (int(X + 20 * u), int(Y + 10 * u)), (40, 36, 32), 4, cv2.LINE_AA); cv2.line(fr, (int(X + 20 * u), int(Y + 10 * u)), (int(X + 66 * u), int(Y + 52 * u)), (40, 36, 32), 4, cv2.LINE_AA)
    else:
        fr, glow = tower(t, 3 + 31 / 60, sky='dawn', lit=0.0); X = cx * W; r = np.random.default_rng(3); [tank(fr, X + d * u, gy + 40 * u, 1.5 * u, 1 if d < 0 else -1) for d in (-640, 610)]; [soldier(fr, X + d * u, gy + 14, .98 * u, (84, 96, 66), 1 if d < 0 else -1, False) for d in (-330, -270, -210, -150, 150, 210, 270, 330)]; q = min(1, max(0, (t - T_A) / 6)); stander(fr, X - 20 * u, gy + (150 * (1 - q)) * u, (1.95 - .75 * q) * u, (84, 96, 66), 1, (120, 116, 112), (60, 70, 50), cap=(70, 80, 56)); fr = (fr * .92).astype(np.uint8)
        sm = np.zeros((H // 4, W // 4), np.float32); [cv2.circle(sm, (int((X + (30 * i + 26 * math.sin(t * .3 + i)) * u) / 4), int((gy - (800 + 60 * i) * u) / 4)), int((50 + 22 * i) * u / 4), 1.0, -1) for i in range(8)]; sm = cv2.resize(cv2.GaussianBlur(sm, (0, 0), 14), (W, H))[..., None] * .5; fr = (fr * (1 - sm) + np.array([70, 62, 66], np.float32) * sm).astype(np.uint8)
    return _push(fin(fr, glow), push, .5)


# ================================================================== drawn scenes of episode 16: the train, the wagon, the padlocks, the shipyard, the pot of soup, the barrels, the handcar, the bomber, the petrol station
KH, WHB, BRASS, STEEL = (88, 100, 70), (226, 230, 234), (206, 164, 78), (150, 156, 164)
gyo = lambda h=.80, v=.64: int(H * (h if not V else v))


def _nightwood(day=False):
    im = grad(H, W, (8, 14, 30), (38, 54, 74)) if not day else grad(H, W, (96, 122, 142), (206, 196, 176)); r = np.random.default_rng(31); gy = gyo()
    if not day: [im.__setitem__((int(gy * .6 * r.random()), int(W * r.random())), int(60 + 130 * r.random())) for _ in range(220)]; cv2.circle(im, (int(W * (.67 if not V else .16)), int(H * (.17 if not V else .30))), 40, (226, 230, 222), -1, cv2.LINE_AA)
    a, b = ((22, 38, 44), (15, 28, 32)) if not day else ((92, 118, 104), (58, 84, 70)); _pines(im, r, gy - 40, 60, H * .30, a); _pines(im, r, gy - 14, 46, H * .36, b); cv2.rectangle(im, (0, gy - 18), (W, H), (17, 27, 26) if not day else (92, 108, 78), -1); return im


def rails(fr, y, day=False):
    c = (38, 44, 48) if not day else (96, 88, 80); cv2.rectangle(fr, (0, int(y)), (W, int(y) + 26), c, -1); [cv2.rectangle(fr, (x, int(y) + 6), (x + 34, int(y) + 20), mul(c, .6), -1) for x in range(-20, W, 74)]; cv2.line(fr, (0, int(y) + 3), (W, int(y) + 3), (120, 128, 136), 5)


def wagon(fr, glow, x, y, s, lamp=1.0, open_=0.0, day=False, lock=0.0):
    """a long green wagon, x = the middle, y = the rail; open_ = the sliding door"""
    c = mul(KH, .62 if not day else 1.0); [ci(fr, d, -24, 24, (20, 22, 24), x, y, s) for d in (-370, -310, 310, 370)]; [ci(fr, d, -24, 10, (90, 96, 102), x, y, s) for d in (-370, -310, 310, 370)]
    pg(fr, [(-450, -48), (450, -48), (450, -330), (-450, -330)], c, x, y, s); pg(fr, [(-462, -326), (462, -326), (440, -356), (-440, -356)], mul(c, .72), x, y, s); [li(fr, (-450 + 60 * k, -52), (-450 + 60 * k, -326), mul(c, .86), 4, x, y, s) for k in range(1, 15)]; pg(fr, [(-450, -48), (450, -48), (450, -64), (-450, -64)], mul(c, .6), x, y, s)
    warm = tuple(int(a * (.12 + .88 * lamp)) for a in (250, 190, 104)); pg(fr, [(-92, -64), (92, -64), (92, -312), (-92, -312)], warm if open_ > .02 else c, x, y, s)
    if open_ > .02:
        for q in range(2): pg(fr, [(-70 + 74 * q, -64), (-8 + 74 * q, -64), (-8 + 74 * q, -176), (-70 + 74 * q, -176)], tuple(int(v * (.25 + .75 * lamp)) for v in WHB), x, y, s)
        gx, gy_ = int(x), int(y - 180 * s); cv2.circle(glow, (gx, gy_), int(150 * s * open_), mul((96, 58, 22), lamp), -1)
    dx = -184 * open_; pg(fr, [(-94 + dx, -60), (94 + dx, -60), (94 + dx, -316), (-94 + dx, -316)], mul(c, 1.12), x, y, s); li(fr, (-94 + dx, -60), (94 + dx, -316), mul(c, .9), 6, x, y, s); li(fr, (-94 + dx, -316), (94 + dx, -60), mul(c, .9), 6, x, y, s)
    if lock > 0: ci(fr, 84, -186, 13, BRASS, x, y, s); ci(fr, 84, -204, 9, (190, 196, 204), x, y, s); cv2.circle(glow, (int(x + 84 * s), int(y - 190 * s)), int(60 * s * lock), (190, 150, 60), -1)


def icetruck(fr, glow, x, y, s, d=1, lamps=1.0, sign=False, back=0.0):
    c = (232, 234, 236); [ci(fr, q, -30, 32, (22, 24, 28), x, y, s, d) for q in (-150, 170)]; [ci(fr, q, -30, 14, (120, 126, 134), x, y, s, d) for q in (-150, 170)]
    pg(fr, [(-250, -44), (90, -44), (90, -280), (-250, -280)], c, x, y, s, d); pg(fr, [(98, -44), (246, -44), (246, -130), (204, -224), (98, -224)], mul(c, .92), x, y, s, d); pg(fr, [(128, -140), (226, -140), (196, -210), (128, -210)], (60, 84, 104), x, y, s, d); pg(fr, [(-250, -44), (246, -44), (246, -62), (-250, -62)], (70, 76, 84), x, y, s, d)
    if back > 0: pg(fr, [(-250, -62), (-250 - 70 * back, -84), (-250 - 70 * back, -262), (-250, -276)], mul(c, .8), x, y, s, d)
    if sign: pg(fr, [(-110, -84), (-138, -168), (-82, -168)], (226, 170, 96), x, y, s, d); ci(fr, -124, -184, 24, (244, 150, 176), x, y, s, d); ci(fr, -96, -184, 24, (250, 240, 214), x, y, s, d); ci(fr, -110, -212, 24, (170, 104, 74), x, y, s, d); pg(fr, [(-250, -76), (90, -76), (90, -92), (-250, -92)], (240, 130, 160), x, y, s, d) if False else li(fr, (-248, -260), (88, -260), (240, 130, 160), 14, x, y, s, d)
    if lamps > 0: cv2.circle(fr, (int(x + 242 * s * d), int(y - 84 * s)), int(9 * s) + 1, (255, 246, 214), -1, cv2.LINE_AA); cv2.circle(glow, (int(x + 262 * s * d), int(y - 80 * s)), int(80 * s), mul((210, 180, 120), lamps), -1)


def wbox(fr, x, y, s, k=1.0, a=1.0):
    """a white box, as big as a fridge"""
    c = mul(WHB, k); pg(fr, [(-58, 0), (58, 0), (58, -186), (-58, -186)], c, x, y, s); pg(fr, [(-58, 0), (58, 0), (58, -10), (-58, -10)], mul(c, .55), x, y, s); pg(fr, [(-58, -186), (58, -186), (66, -198), (-46, -198)], mul(c, .84), x, y, s); [li(fr, (-46, q), (46, q), mul(c, .78), 3, x, y, s) for q in (-60, -132)]; pg(fr, [(34, -80), (44, -80), (44, -112), (34, -112)], mul(c, .5), x, y, s); pg(fr, [(-40, -146), (-12, -146), (-26, -170)], (236, 176, 40), x, y, s)


def dog(fr, x, y, s, t, d=1):
    c = (142, 104, 70); w = 10 * math.sin(t * 9); [li(fr, (q, -34), (q, 0), mul(c, .8), 9, x, y, s, d) for q in (-34, -22, 24, 34)]; cv2.ellipse(fr, (int(x), int(y - 46 * s)), (int(48 * s), int(20 * s)), 0, 0, 360, c, -1, cv2.LINE_AA); li(fr, (-44, -52), (-70, -84 + w), c, 8, x, y, s, d); ci(fr, 54, -72, 20, c, x, y, s, d); pg(fr, [(58, -82), (92, -70), (90, -60), (58, -58)], mul(c, .92), x, y, s, d); pg(fr, [(40, -84), (52, -92), (46, -58), (36, -60)], mul(c, .6), x, y, s, d); ci(fr, 90, -67, 4, (20, 18, 18), x, y, s, d)


JAN = dict(col=(64, 98, 88), hair=(196, 160, 96)); KOS = dict(col=(104, 116, 82), hair=(84, 66, 50), legs=(74, 84, 58))


def handcar_(fr, x, y, s, ph, rider=True, d=1):
    k = math.sin(ph); [ci(fr, q, -20, 22, (30, 32, 36), x, y, s, d) for q in (-80, 80)]; [ci(fr, q, -20, 9, (130, 136, 142), x, y, s, d) for q in (-80, 80)]; pg(fr, [(-128, -38), (128, -38), (128, -54), (-128, -54)], (120, 84, 54), x, y, s, d); li(fr, (10, -54), (10, -150), (90, 96, 104), 12, x, y, s, d); a = 30 * k; li(fr, (-68, -150 + a), (88, -150 - a), (176, 60, 48), 11, x, y, s, d); li(fr, (-68, -164 + a), (-68, -136 + a), (190, 196, 202), 8, x, y, s, d)
    if rider: stander(fr, x - 128 * s * d, y - 54 * s, s * (1.02 + .02 * k), JAN['col'], d, JAN['hair'], arm=(60, -112 + a))


def trainsc(t, kind, T=0.0, push=0.0, **k_):
    """the train in the forest: cold / leave / arrive / truck / close"""
    day = kind == 'leave'; fr = art('nw' + str(day), lambda: _nightwood(day)).copy(); glow = np.zeros_like(fr); gy = gyo(); s = 1.22 if not V else (1.18 if kind != 'truck' else .98); X = W * (.56 if not V else (.52 if kind != 'truck' else .40)); rails(fr, gy, day)
    if kind == 'cold':
        wagon(fr, glow, X - 940 * s, gy, s, 0); wagon(fr, glow, X + 940 * s, gy, s, 0); wagon(fr, glow, X, gy, s, 1, 1); stander(fr, X + 8 * s, gy - 60 * s, .78 * s, JAN['col'], 1, JAN['hair'], arm=(62, -182 + 5 * math.sin(t * 2)))
        lx, ly = X + 8 * s + 62 * .78 * s, gy - 60 * s - 176 * .78 * s; cv2.circle(fr, (int(lx), int(ly)), 9, (255, 250, 226), -1, cv2.LINE_AA); cv2.circle(glow, (int(lx), int(ly)), 46, (120, 100, 60), -1)
    if kind == 'leave':
        for q in (-1, 0, 1): wagon(fr, glow, X + (q * 940 + 60) * s, gy, s, .10, 1.0, True)
        p = max(0, t - T)
        for i in range(17): xx = X + (430 - 95 * i - 62 * p) * s; b = 5 * abs(math.sin(t * 5 + i)); stander(fr, xx, gy + (100 + 13 * (i % 3)) * s - b, .84 * s, (112, 122, 88), -1, (74, 60, 48), (84, 94, 66), cap=(78, 88, 60) if i % 3 else None); pg(fr, [(4, -150), (52, -146), (52, -214), (4, -218)], (92, 80, 58), xx, gy + (100 + 13 * (i % 3)) * s - b, .84 * s)
    if kind == 'arrive':
        o_ = 0 if not V else 130; wagon(fr, glow, X + (200 + o_) * s, gy, s, 1, .85); wagon(fr, glow, X + (1140 + o_) * s, gy, s, 0); u = ease((t - T) / 4.0); handcar_(fr, -160 + (X - (330 - .85 * o_) * s + 160) * u, gy, s, (t - T) * 4.4 * (1 - .8 * u))
    if kind == 'truck':
        wagon(fr, glow, X + 480 * s, gy - 8, s, 1, 1); wagon(fr, glow, X - 460 * s, gy - 8, s, 0); y2 = gy + (120 if not V else 150) * s; icetruck(fr, glow, X - (330 if not V else 170) * s, y2, 1.02 * s, -1, 1, back=1.0); q = ease((t - T) / 4.5); bx = X + (460 - (320 if not V else 170) * q) * s
        for i, dx in enumerate((-116, 116)): stander(fr, bx + dx * s, y2 + 6, .90 * s, KOS['col'], 1 if dx < 0 else -1, (74, 60, 48), KOS['legs'], arm=(54, -110), cap=(78, 88, 60))
        wbox(fr, bx, y2 - 26 * s, .86 * s); [stander(fr, X + a * s, y2 + 34 * s, .98 * s, (30, 32, 40), d, (30, 28, 30), (22, 24, 30), arm=(66, -190) if j == 0 else None) for j, (a, d) in enumerate(((620, -1), (-10, 1), (-640 if not V else -430, 1), (330, -1)) if not V else ((590, -1), (60, 1), (-420, 1)))]
        px, py = X + (620 if not V else 590) * s - 78 * s, y2 - 158 * s; pg(fr, [(-26, 18), (26, 12), (22, -58), (-30, -50)], (240, 236, 222), px, py, s); [li(fr, (-20, -40 + 12 * z), (14, -43 + 12 * z), (90, 90, 96), 3, px, py, s) for z in range(3)]; li(fr, (-14, 4), (12, -2), (40, 70, 180), 4, px, py, s)
    if kind == 'close':
        c = ease((t - T) / 1.3); wagon(fr, glow, X - 940 * s, gy, s, 0); wagon(fr, glow, X + 940 * s, gy, s, 0); wagon(fr, glow, X, gy, s, 1, 1 - c, lock=fade_in(t, T + 1.9, .2) * max(.25, 1 - (t - T - 1.9) / 2)); hx = X + (150 - 30 * c) * s; stander(fr, hx + 60 * s, gy + 40 * s, .98 * s, JAN['col'], -1, JAN['hair'], arm=(70, -190)); stander(fr, X + 330 * s, gy + 44 * s, .98 * s, KOS['col'], -1, KOS['hair'], KOS['legs']); dog(fr, X + 440 * s, gy + 46 * s, 1.1 * s, t, -1)
    if kind == 'run':
        wagon(fr, glow, X + 330 * s, gy, s, 0, 0, lock=.3); stander(fr, X + 110 * s, gy + 44 * s, .98 * s, KOS['col'], -1, KOS['hair'], KOS['legs'], arm=(76, -226)); dog(fr, X + 230 * s, gy + 46 * s, 1.1 * s, t, -1); u = ease((t - T) / 4.0); handcar_(fr, X - (250 + 700 * u) * s, gy, s, (t - T) * 6, d=-1); fr, glow = beams(fr, glow, t, .8)
    return _push(fin(fr, glow, 9), push, .6)


def beams(fr, glow, t, k=1.0):
    """search lights from helicopters"""
    m = np.zeros((H // 4, W // 4), np.float32)
    for i in range(3):
        x = W * (.2 + .32 * i) + 90 * math.sin(t * .5 + i * 2); y = H * (.13 if not V else .28) + 16 * math.sin(t + i); gx = x + 420 * math.sin(t * .8 + 2.1 * i) * (1 if not V else .6); yb = H * (.92 if not V else .74); cv2.fillPoly(m, [(np.array([(x - 6, y), (x + 6, y), (gx + 120, yb), (gx - 120, yb)]) / 4).astype(np.int32)], .55); pg(fr, [(-56, -8), (30, -16), (52, 0), (30, 16), (-30, 14), (-110, -2), (-112, -12)], (58, 66, 78), x, y); w = 90 * abs(math.sin(t * 22 + i)); cv2.line(fr, (int(x - w), int(y - 24)), (int(x + w), int(y - 24)), (70, 76, 84), 3); cv2.circle(glow, (int(x), int(y + 16)), 22, (150, 160, 170), -1)
    m = cv2.resize(cv2.GaussianBlur(m, (0, 0), 5), (W, H))[..., None] * k; return (fr.astype(np.float32) * (1 + .9 * m) + np.array([92, 102, 112], np.float32) * m).clip(0, 255).astype(np.uint8), glow


def _inwagon():
    im = grad(H, W, (74, 80, 62), (54, 58, 46)); [cv2.line(im, (x, 0), (x, H), (46, 50, 40), 5) for x in range(40, W, 120)]; fy = gyo(.71, .565); cv2.rectangle(im, (0, fy), (W, H), (46, 40, 36), -1); [cv2.line(im, (0, y), (W, y), (36, 32, 28), 4) for y in range(fy + 40, H, 60)]; cv2.rectangle(im, (0, fy - 12), (W, fy), (34, 36, 30), -1); return im


BOXES = lambda: [((W * (.335 + .073 * i) if not V else 262 + 146 * i), 0 if j == 0 else 1, i) for j in range(2) for i in range(6)]


def inwagon(t, marks, lamp2=0.0, push=0.0, list_=0.0, kos=0.0, jan=True):
    """marks = moments when the boxes are counted; one place on the floor is empty"""
    fr = art('inw', _inwagon).copy(); glow = np.zeros_like(fr); fy = gyo(.71, .565); s = 1.06 if not V else 1.08
    for n, (x, j, i) in enumerate(BOXES()):
        y = fy - 2 if j == 0 else fy + (150 if not V else 170); sz = s * (.86 if j == 0 else 1.0); on = n < len(marks) and t > marks[n]
        if n == 11:
            for z in range(4): p = [(-58, 0), (58, 0), (40, -44), (-40, -44)]; a, b = p[z], p[(z + 1) % 4]; li(fr, a, b, mul((235, 70, 56), .6 + .4 * math.sin(t * 5)), 6, x, y, sz)
            blit(fr, text_spr('?', 'osw', int(110 * sz), (235, 70, 56), 700), x, y - 110 * sz, .65 + .35 * math.sin(t * 5), 'cm'); continue
        wbox(fr, x, y, sz, 1.0 if on else .66)
        if on: k = max(0, 1 - (t - marks[n]) / .5); blit(fr, text_spr(str(n + 1), 'osw', int(74 * sz), (30, 90, 60), 700), x, y - (96 if j else 122) * sz, 1, 'cm'); k > 0 and cv2.circle(glow, (int(x), int(y - 96 * sz)), int(100 * sz), mul((120, 200, 140), k), -1)
    # the list on the wall
    lx, ly, ls = (W * .845, H * .195, .92) if not V else (W * .5, H * .262, 1.02); pg(fr, [(-112, 0), (112, 0), (112, 330), (-112, 330)], (236, 230, 212), lx, ly, ls); blit(fr, text_spr('СПИСОК · LIST', 'osw', 32, (40, 40, 46), 700), lx, ly + 12, 1, 'ct'); [(li(fr, (-92, 66 + 21 * q), (-60, 66 + 21 * q), (50, 80, 170), 5, lx, ly, ls), li(fr, (-48, 66 + 21 * q), (88 - 12 * (q % 3), 66 + 21 * q), (110, 110, 116), 5, lx, ly, ls)) for q in range(12)]
    if list_ > 0: cv2.ellipse(fr, (int(lx), int(ly + 298 * ls)), (int(126 * ls), int(20 * ls)), 0, 0, 360 * list_, (235, 64, 52), 6, cv2.LINE_AA)
    tx = W * (.075 if not V else -.5); pg(fr, [(-90, 0), (90, 0), (90, -10), (-90, -10)], (110, 78, 52), tx, fy + 40 - 110 * s, s); [li(fr, (q, 0), (q, 112), (90, 62, 42), 9, tx, fy + 40 - 110 * s, s) for q in (-76, 76)]; pg(fr, [(-20, -10), (16, -10), (20, -52), (-24, -52)], (196, 70, 56), tx, fy + 40 - 110 * s, s); [li(fr, (-6 + 12 * q, -62 - 10 * q), (-2 + 12 * q + 6 * math.sin(t * 2 + q), -96 - 10 * q), (150, 146, 138), 3, tx, fy + 40 - 110 * s, s) for q in range(2)]
    jy = fy + (190 if not V else 330)
    if jan: jx = W * (.215 if not V else .10); stander(fr, jx, jy, 1.45 * s if not V else 1.36 * s, JAN['col'], 1, JAN['hair'], arm=(78, -206 + 6 * math.sin(t * 1.7))); k = (1.45 if not V else 1.36) * s; hx, hy = jx + 80 * k, jy - 208 * k; cv2.circle(fr, (int(hx), int(hy)), 13, (255, 250, 226), -1, cv2.LINE_AA); cv2.circle(glow, (int(hx), int(hy)), 80, (120, 100, 60), -1)
    if kos > 0:
        kx = W * (.915 if not V else .92) + (1 - kos) * 260; k = (1.45 if not V else 1.36) * s; stander(fr, kx, jy, k, KOS['col'], -1, KOS['hair'], KOS['legs'], arm=(72, -214)); dog(fr, kx - 128 * k, jy + 8, 1.2 * s, t, -1); hx, hy = kx - 74 * k, jy - 218 * k; cv2.circle(fr, (int(hx), int(hy)), 14, (255, 226, 160), -1, cv2.LINE_AA); cv2.circle(glow, (int(hx), int(hy)), int(110 * lamp2) + 1, (120, 84, 40), -1)
    d = .86 + .30 * lamp2; m = art('inm', lambda: cv2.GaussianBlur(cv2.ellipse(np.zeros((H, W), np.float32), (int(W * (.52 if not V else .5)), int(fy - 20)), (int(W * (.42 if not V else .56)), int(H * (.46 if not V else .24))), 0, 0, 360, 1.0, -1), (0, 0), 90)[..., None]); fr = (fr.astype(np.float32) * (d * .45 + (.75 * d) * m) * np.array([1.05, 1.0, .90], np.float32)).clip(0, 255).astype(np.uint8); return _push(fin(fr, glow, 11), push, .55)


def padlock(t, kind, T=0.0, push=0.0):
    """close-up of a padlock: saw (1993), old (1994), new (2036)"""
    fr = art('pl' + kind, lambda: _lockbg(kind)).copy(); glow = np.zeros_like(fr); X, Y, s = W * .5, H * (.55 if not V else .52), 1.95 if not V else 1.6; k = t - T
    body, sh = dict(saw=((112, 104, 98), (134, 130, 126)), old=((104, 78, 54), (90, 84, 80)), new=(BRASS, (196, 202, 210)))[kind]; up = 0.0; cutx = None; sway = 0.0
    if kind == 'new': up = 46 * (1 - ease(k / .35)) if k < .5 else 0.0
    if kind == 'saw': cut = min(1, max(0, k / 2.6)); up = 60 * ease((k - 2.7) / .5); sway = 20 * ease((k - 2.7) / .8)
    y1 = -150 - up
    for d in (-1, 1): li(fr, (62 * d + sway, y1 + 10), (62 * d + sway, (-40 if d < 0 or kind != 'saw' or up == 0 else y1 + 60) - (up if d > 0 and kind == 'new' else 0)), sh, 27, X, Y, s)
    cv2.ellipse(fr, (int(X + sway * s), int(Y + (y1 + 12) * s)), (int(62 * s), int(66 * s)), 0, 180, 360, sh, int(27 * s), cv2.LINE_AA)
    pg(fr, [(-112, -46), (112, -46), (120, 30), (104, 122), (-104, 122), (-120, 30)] if kind != 'old' else [(-100, -46), (100, -46), (118, 40), (0, 150), (-118, 40)], body, X, Y, s); pg(fr, [(-112, -46), (112, -46), (110, -30), (-110, -30)], mul(body, 1.18), X, Y, s); ci(fr, 0, 24, 21, (24, 22, 22), X, Y, s); pg(fr, [(-8, 26), (8, 26), (14, 74), (-14, 74)], (24, 22, 22), X, Y, s)
    if kind == 'old': [ci(fr, a, b, 8, mul(body, 1.5), X, Y, s) for a, b in ((-84, -24), (84, -24), (-94, 36), (94, 36), (0, 126))]; r = np.random.default_rng(3); [ci(fr, -80 + 160 * r.random(), -30 + 90 * r.random(), 3 + 7 * r.random(), (134, 82, 48), X, Y, s) for _ in range(40)]
    if kind == 'saw' and k < 2.7:
        q = 46 * math.sin(t * 13) if k > 0 else 0; yy = -104 + 13 * cut; li(fr, (-30 + q, yy), (330 + q, yy - 34), (196, 202, 208), 8, X, Y, s); li(fr, (-30 + q, yy - 2), (-26 + q, yy - 78), (60, 90, 150), 11, X, Y, s); li(fr, (-26 + q, yy - 78), (330 + q, yy - 112), (60, 90, 150), 13, X, Y, s); li(fr, (330 + q, yy - 112), (350 + q, yy - 10), (120, 60, 44), 26, X, Y, s); ci(fr, 346 + q, yy - 50, 34, (40, 44, 56), X, Y, s); r = np.random.default_rng(int(t * 18))
        if k > 0: [cv2.circle(fr, (int(X + (62 + 40 * r.random()) * s), int(Y + (yy + 120 * r.random() ** 2) * s)), 3, (255, 210, 120), -1, cv2.LINE_AA) for _ in range(12)]; cv2.circle(glow, (int(X + 62 * s), int(Y + yy * s)), 50, (150, 100, 40), -1)
    if kind == 'new':
        f = max(0, 1 - abs(k - .4) / .5); cv2.circle(glow, (int(X), int(Y - 40 * s)), int(150 * f) + 1, mul((130, 104, 50), f), -1); a = fade_in(t, T - 9, .1); tx, ty = X + 176 * s, Y + 70 * s; li(fr, (92 , 60), (150, 74), (220, 214, 200), 4, X, Y, s); pg(fr, [(-40, 0), (0, -44), (118, -44), (118, 44), (0, 44)], (244, 240, 226), tx, ty, s); blit(fr, text_spr('€11', 'osw', int(62 * s), (190, 40, 36), 700), tx + 60 * s, ty, 1, 'cm')
    return _push(fin(fr, glow, 9), push, .5, .08)


def _lockbg(kind):
    c = dict(saw=(84, 104, 118), old=(120, 92, 66), new=mul(KH, .8))[kind]; im = np.zeros((H, W, 3), np.uint8); im[:] = c; r = np.random.default_rng(12); n = 230
    for x in range(0, W + n, n): cv2.rectangle(im, (x, 0), (x + n - 8, H), mul(c, .82 + .3 * r.random()), -1); [cv2.line(im, (int(x + n * r.random()), int(H * r.random())), (int(x + n * r.random()), int(H * r.random())), mul(c, .9), 2) for _ in range(4)] if kind != 'new' else None
    Y = int(H * (.55 if not V else .52)); cv2.rectangle(im, (0, Y - 136), (W, Y - 46), mul((90, 94, 100), 1), -1); cv2.rectangle(im, (0, Y - 52), (W, Y - 46), (50, 52, 56), -1); [cv2.circle(im, (x, Y - 92), 15, (128, 134, 142), -1, cv2.LINE_AA) for x in range(80, W, 260)]; v = cv2.GaussianBlur(cv2.ellipse(np.zeros((H, W), np.float32), (W // 2, Y), (int(W * .42), int(H * .42)), 0, 0, 360, 1.0, -1), (0, 0), 130)[..., None]; return (im * (.30 + .70 * v)).astype(np.uint8)


def _yard():
    im = grad(H, W, (14, 22, 42), (46, 62, 88)); gy = gyo(.80, .62); r = np.random.default_rng(17); x0 = W * (.60 if not V else .50)
    for q in range(5): x = W * (.06 + .2 * q); cv2.line(im, (int(x), gy), (int(x), int(gy - H * .34)), (30, 40, 54), 14); cv2.line(im, (int(x), int(gy - H * .34)), (int(x + 190), int(gy - H * .30)), (30, 40, 54), 10)          # cranes
    cv2.rectangle(im, (0, gy - 10), (W, H), (150, 164, 184), -1); s = 1.15 if not V else 1.0; pg(im, [(-60, 0), (640, 0), (640, -340), (-60, -340)], (82, 78, 84), x0, gy, s); pg(im, [(-90, -334), (670, -334), (640, -372), (-60, -372)], (190, 202, 216), x0, gy, s); [li(im, (-60, -40 * q), (640, -40 * q), (70, 66, 72), 3, x0, gy, s) for q in range(1, 9)]; return im


def yard(t, T_IN, T_DOOR, push=0.0):
    """Murmansk 1993: a hole in the fence, a man, a back door that stays open"""
    fr = art('yard', _yard).copy(); glow = np.zeros_like(fr); gy = gyo(.80, .62); s = 1.15 if not V else 1.0; x0 = W * (.60 if not V else .50); out = t > T_DOOR; dx = x0 + 150 * s; pg(fr, [(-70, 0), (70, 0), (70, -250), (-70, -250)], (22, 20, 24) if out else (104, 72, 54), dx, gy, s)
    if out: pg(fr, [(-70, 0), (-150, 24), (-150, -262), (-70, -250)], (104, 72, 54), dx, gy, s)
    lx, ly = dx, gy - 292 * s; cv2.circle(fr, (int(lx), int(ly)), 10, (255, 226, 160), -1, cv2.LINE_AA); cv2.circle(glow, (int(lx), int(ly + 40)), 110, (74, 56, 28), -1)
    fx = W * (.27 if not V else .20); fy = gy + 60 * s; u = ease((t - T_IN) / 3.2)
    if not out: px = fx - 190 * s + (dx - 120 * s - fx + 190 * s) * u; duck = math.exp(-((px - fx) / (70 * s)) ** 2); stander(fr, px, fy - 6 + 4 * math.sin(t * 8) * (u < .98), (1.05 - .28 * duck) * s, (34, 40, 58), 1, (40, 34, 34), (24, 28, 40), cap=(22, 26, 40))
    else: q = ease((t - T_DOOR) / 4.0); px = dx - 200 * s - (dx - 200 * s + 200) * q; stander(fr, px, fy - 6 + 4 * math.sin(t * 8), 1.05 * s, (34, 40, 58), -1, (40, 34, 34), (24, 28, 40), cap=(22, 26, 40)); pg(fr, [(-34, 0), (34, 0), (30, -52), (-30, -52)], (120, 104, 72), px - 6, fy - 70 * s, s)
    for x in np.arange(-40, W + 60, 92 * s):                                    # the fence, with a hole
        cv2.line(fr, (int(x), int(fy + 6)), (int(x), int(fy - 210 * s)), (92, 104, 122), 8)
    for q in range(9):
        y = fy - (12 + 24 * q) * s; hole = 88 * s * math.sqrt(max(0, 1 - ((q - 3.2) / 3.6) ** 2)); cv2.line(fr, (0, int(y)), (int(fx - hole), int(y)), (112, 126, 144), 2, cv2.LINE_AA); cv2.line(fr, (int(fx + hole), int(y)), (W, int(y)), (112, 126, 144), 2, cv2.LINE_AA)
    r = np.random.default_rng(2)
    for i in range(170): x = (W * r.random() + 50 * t * (.4 + r.random())) % W; y = (H * r.random() + 90 * t * (.5 + r.random())) % H; cv2.circle(fr, (int(x), int(y)), 2 + i % 3, (206, 216, 230), -1, cv2.LINE_AA)
    return _push(fin(fr, glow, 9), push, .6)


def garage(t, T_P, push=0.0):
    """a sack of potatoes behind a chain, and a small box that nobody guards"""
    fr = art('gar', lambda: _lockbg('saw')).copy(); fr = (fr * .55).astype(np.uint8); glow = np.zeros_like(fr); fy = gyo(.80, .62); cv2.rectangle(fr, (0, fy), (W, H), (52, 46, 44), -1); s = 1.35 if not V else 1.05; xl, xr = W * (.36 if not V else .27), W * (.70 if not V else .75); a = fade_in(t, T_P, .5)
    fr = light(fr, xl, fy - 140, 330 * s, 260 * s, (120, 90, 50), .5 + .5 * a); fr = light(fr, xr, fy - 60, 200 * s, 130 * s, (60, 110, 80), .8)
    pg(fr, [(-120, 0), (120, 0), (136, -110), (96, -230), (-96, -230), (-136, -110)], (150, 118, 78), xl, fy + 40, s); r = np.random.default_rng(6); [ci(fr, -80 + 160 * (i % 6) / 5, -232 - 26 * (i % 3) - 10 * r.random(), 34, mul((186, 146, 92), .8 + .3 * r.random()), xl, fy + 40, s) for i in range(12)]; blit(fr, text_spr('POTATOES', 'osw', int(44 * s), (70, 50, 34), 700), xl, fy + 40 - 42 * s, 1, 'cm')
    if a > 0: [ci(fr, -140 + 280 * k * (1), -150 + 20 * math.sin(k * 3.14), 11, (190, 196, 204), xl, fy + 40, s) for k in np.linspace(0, a, 18)]; pg(fr, [(-30, -132), (30, -132), (30, -80), (-30, -80)], BRASS, xl, fy + 24, s); cv2.ellipse(fr, (int(xl), int(fy + 24 - 132 * s)), (int(20 * s), int(24 * s)), 0, 180, 360, (200, 206, 212), int(8 * s), cv2.LINE_AA)
    pg(fr, [(-74, 0), (74, 0), (74, -84), (-74, -84)], (118, 126, 116), xr, fy + 40, s); pg(fr, [(-80, -84), (80, -84), (74, -100), (-74, -100)], (140, 148, 138), xr, fy + 40, s); blit(fr, text_spr('URANIUM', 'osw', int(32 * s), (236, 200, 60), 700), xr, fy + 40 - 42 * s, 1, 'cm'); [li(fr, (-140 + 60 * k, -230), (-150 + 60 * k + 26, -190), (84, 88, 92), 2, xr, fy + 40, s) for k in range(5)]; cv2.circle(glow, (int(xr), int(fy)), int(90 * s), (24, 80, 40), -1); return _push(fin(fr, glow, 9), push, .55)


def gate(t, T, push=0.0):
    """Sonya with a pot of soup, two guards at a gate"""
    fr = art('dacha', _dacha).copy(); gy = gyo(.80, .665); s = 1.18 if not V else .96; gx = W * (.60 if not V else .60); u = ease((t - T) / 3.4)
    for d in (-1, 1): pg(fr, [(d * 118, 20), (d * 158, 20), (d * 158, -330), (d * 118, -330)], (126, 92, 66), gx, gy, s); [li(fr, (d * q, 14), (d * q, -290), (64, 70, 78), 9, gx, gy, s) for q in range(12, 118, 26)]
    li(fr, (-118, -300), (118, -300), (64, 70, 78), 12, gx, gy, s)
    for d in (-1, 1): stander(fr, gx + d * 230 * s, gy + 46 * s, 1.08 * s, (62, 74, 58), -1, (50, 42, 38), (46, 54, 44), cap=(48, 58, 46)); li(fr, (-30, -210), (34, -120), (24, 24, 26), 9, gx + d * 230 * s, gy + 46 * s, 1.08 * s)
    x = -120 + ((gx - (500 if not V else 420) * s) + 120) * u; y = gy + 60 * s - 5 * abs(math.sin(t * 6)) * (u < .98); stander(fr, x, y, 1.04 * s, (206, 98, 66), 1, (104, 58, 40), (52, 60, 84), arm=(66, -150), bun=True); pot(fr, x + 88 * s, y - 128 * s, .52 * s, t); return _push(fr, push, .6)


def pot(fr, x, y, s, t, cut=0.0):
    """a pot; cut = we look through the side"""
    c = (190, 56, 46); pg(fr, [(-120, -110), (120, -110), (112, 60), (-112, 60)], c, x, y, s); [li(fr, (d * 120, -70), (d * 156, -70), (60, 60, 64), 16, x, y, s) for d in (-1, 1)]
    if cut > 0:
        k = cut; pg(fr, [(-104, -100), (104, -100), (100, 48), (-100, 48)], tuple(int(a * (1 - k) + b * k) for a, b in zip(c, (30, 26, 28))), x, y, s); pg(fr, [(-102, -78), (102, -78), (101, -26), (-101, -26)], (214, 104, 48), x, y, s); [ci(fr, q, -70 + 6 * math.sin(t * 2 + q), 11, (240, 196, 90) if q % 40 else (90, 150, 70), x, y, s) for q in (-80, -50, -10, 30, 70)]; pg(fr, [(-102, -26), (102, -26), (102, -16), (-102, -16)], (150, 156, 164), x, y, s); pg(fr, [(-40, 34), (48, 34), (48, -4), (-40, -4)], (20, 22, 28), x, y, s); pg(fr, [(-34, 29), (42, 29), (42, 1), (-34, 1)], (130, 190, 250), x, y, s)
    for q in range(3): pts = [(x + (-50 + 50 * q + 12 * math.sin(t * 1.6 + q + j * .7)) * s, y - (122 + 22 * j) * s) for j in range(6)]; cv2.polylines(fr, [np.array(pts).astype(np.int32)], False, (206, 208, 206), max(1, int(5 * s)), cv2.LINE_AA)


def soup(t, T_CUT, push=0.0):
    fr = grad(H, W, (86, 108, 96), (54, 70, 62)); r = np.random.default_rng(4); [cv2.circle(fr, (int(W * r.random()), int(H * r.random())), int(40 + 90 * r.random()), mul((104, 132, 104), .7 + .4 * r.random()), -1) for _ in range(50)]; fr = cv2.resize(cv2.GaussianBlur(cv2.resize(fr, (W // 8, H // 8)), (0, 0), 7), (W, H)); y, s = H * (.55 if not V else .56), 2.7 if not V else 2.3; k = ease((t - T_CUT) / .7)
    for d in (-1, 1): X = W / 2 + d * W * (.40 if not V else .52); pg(fr, [(-90, 420), (90, 420), (100, -190), (54, -250), (-54, -250), (-100, -190)], (62, 74, 58), X, y, 1.25); ci(fr, 0, -310, 66, SKIN, X, y, 1.25); pg(fr, [(-76, -320), (-60, -396), (60, -396), (76, -320), (d * -112, -306)], (48, 58, 46), X, y, 1.25)
    glow = np.zeros_like(fr); pot(fr, W / 2, y, s, t, k); k > 0 and cv2.circle(glow, (int(W / 2), int(y + 14 * s)), int(66 * s * .7), mul((34, 54, 84), k), -1); return _push(fin(fr, glow, 9), push, .55, .07)


def pmroom(t, T, push=0.0):
    """the prime minister at a kitchen table, with the phone from the pot"""
    fr = grad(H, W, (120, 92, 66), (84, 62, 46)); [cv2.line(fr, (0, y), (W, y), (92, 68, 48), 4) for y in range(60, H, 84)]; ty = int(H * (.80 if not V else .66)); glow = np.zeros_like(fr); wx = int(W * (.70 if not V else .70)); wy = int(H * (.16 if not V else .29)); cv2.rectangle(fr, (wx - 170, wy), (wx + 170, wy + 340), (222, 214, 196), -1); cv2.rectangle(fr, (wx - 152, wy + 18), (wx + 152, wy + 322), (150, 182, 196), -1); r = np.random.default_rng(1); [cv2.line(fr, (wx - 130 + 52 * q, wy + 18), (wx - 130 + 52 * q, wy + 322), (232, 232, 226), 11) for q in range(6)]; cv2.line(fr, (wx, wy + 18), (wx, wy + 322), (222, 214, 196), 13); gx = wx + 90 * math.sin(t * .35); ci(fr, gx, wy + 262, 25, (52, 58, 60)); cv2.rectangle(fr, (int(gx - 40), wy + 284), (int(gx + 40), wy + 322), (30, 33, 42), -1)
    h = 760 if not V else 620; X = W * (.36 if not V else .36); bust(fr, 'man', X, ty + 10, h, 1); cv2.rectangle(fr, (0, ty), (W, H), (132, 92, 58), -1); cv2.rectangle(fr, (0, ty), (W, ty + 14), (166, 120, 80), -1); k = h / 1120 * 2; hx, hy = X + (396 - 200) * k, ty + 10 - (560 - 446) * k; pg(fr, [(-20, 34), (20, 30), (20, -46), (-20, -42)], (18, 20, 26), hx, hy, 1.3); pg(fr, [(-16, 26), (16, 23), (16, -38), (-16, -35)], (150, 200, 250), hx, hy, 1.3); cv2.circle(glow, (int(hx), int(hy)), 110, (40, 70, 110), -1); pot(fr, W * (.72 if not V else .76), ty - 58 * .95, .95 if not V else .84, t)
    q = min(1, max(0, (t - T) / 60)); return _push(fin(fr, glow, 9), push, .55)


def barrels(t, u, push=0.0):
    """1994: white barrels, a team in blue, one after the other"""
    fr = art('bar', lambda: (_lockbg('old') * .72).astype(np.uint8)).copy(); fy = gyo(.80, .625); cv2.rectangle(fr, (0, fy - 210), (W, fy), mul((120, 92, 66), .42), -1); cv2.rectangle(fr, (0, fy), (W, H), (70, 62, 56), -1); glow = np.zeros_like(fr); s = 1.1 if not V else .95; n = 14 if not V else 8
    for x in (W * .2, W * .5, W * .8): cv2.line(fr, (int(x), 0), (int(x), int(H * (.16 if not V else .27))), (30, 28, 28), 5); cv2.circle(fr, (int(x), int(H * (.17 if not V else .28))), 18, (255, 236, 190), -1, cv2.LINE_AA); cv2.circle(glow, (int(x), int(H * (.19 if not V else .30))), 90, (70, 54, 28), -1)
    for i in range(n * 2):
        j, q = divmod(i, n); x = W * (q + .5) / n; y = fy - 6 + 86 * j * s; k = fade_in(u * n * 2, i, .8)
        if k > 0: y -= 60 * (1 - k); pg(fr, [(-46, 0), (46, 0), (46, -118), (-46, -118)], (190, 196, 200), x, y, s); cv2.ellipse(fr, (int(x), int(y - 118 * s)), (int(46 * s), int(11 * s)), 0, 0, 360, (216, 220, 224), -1, cv2.LINE_AA); [li(fr, (-46, z), (46, z), (150, 156, 162), 4, x, y, s) for z in (-40, -80)]
    for i in range(4 if not V else 3): x = W * (.14 + .25 * i if not V else .2 + .3 * i) + 40 * math.sin(t * .7 + i * 2); stander(fr, x, fy + (180 if not V else 210) * s, 1.12 * s, (52, 86, 140), 1 if math.cos(t * .7 + i * 2) > 0 else -1, ((60, 44, 38), (150, 110, 60), (40, 34, 34), (90, 60, 44))[i], (44, 72, 118), arm=(60, -130))
    return _push(fin(fr, glow, 9), push, .55)


def bigplane(fr, x, y, s, d=1, c=(120, 130, 142)):
    """a giant transport plane in the air, seen from the side"""
    pg(fr, [(-330, -20), (-300, -52), (250, -60), (330, -30), (352, 0), (320, 22), (180, 34), (-180, 30)], c, x, y, s, d); pg(fr, [(-330, -20), (-372, -190), (-300, -190), (-226, -52)], mul(c, .9), x, y, s, d); pg(fr, [(-400, -186), (-268, -186), (-290, -204), (-390, -204)], mul(c, 1.1), x, y, s, d); pg(fr, [(90, -44), (-30, -44), (-150, 62), (-96, 62)], mul(c, .74), x, y, s, d); [pg(fr, [(a, b), (a + 74, b), (a + 74, b + 30), (a, b + 30)], mul(c, .6), x, y, s, d) for a, b in ((-30, 0), (-92, 40))]; pg(fr, [(286, -44), (322, -28), (300, -24), (278, -30)], (30, 40, 54), x, y, s, d)


def planes3(t, T, push=0.0):
    fr = grad(H, W, (28, 40, 74), (206, 150, 110)); r = np.random.default_rng(8); gy = gyo(.86, .70)
    for q in range(10): pg(fr, [(-W * .16, 0), (W * .16, 0), (0, -H * (.10 + .12 * r.random()))], (82, 84, 110), W * q / 9, gy)
    cv2.rectangle(fr, (0, gy), (W, H), (196, 200, 212), -1); k = t - T
    for i in range(3): u = k * .055 + .30 - .27 * i if not V else k * .075 + .42 - .42 * i; s = (.86 - .12 * i) * (1.0 if not V else .80); x = W * (u + .10); y = H * ((.42 if not V else .44) - .16 * (u) + .035 * i); bigplane(fr, x, y, s)
    return _push(fr, push, .5)


def bordercar(t, T_G, push=0.0):
    """the border at night: Lena, Jānis, a car and a handcar"""
    fr = art('nwFalse', lambda: _nightwood(False)).copy(); glow = np.zeros_like(fr); gy = gyo(); s = 1.22 if not V else 1.0; X = W * (.56 if not V else .54); rails(fr, gy); handcar_(fr, X + 330 * s, gy, s, 0, False)
    pg(fr, [(-210, 0), (150, 0), (160, -60), (90, -74), (40, -134), (-110, -134), (-160, -76), (-214, -64)], (74, 88, 116), X - 420 * s, gy + 70 * s, s); pg(fr, [(-96, -78), (62, -78), (30, -122), (-92, -122)], (30, 40, 56), X - 420 * s, gy + 70 * s, s); [ci(fr, q, 0, 31, (18, 20, 24), X - 420 * s, gy + 70 * s, s) for q in (-130, 86)]; cv2.circle(glow, (int(X - 262 * s), int(gy + 26 * s)), int(66 * s), (130, 116, 80), -1); cv2.circle(fr, (int(X - 262 * s), int(gy + 26 * s)), 11, (255, 250, 226), -1, cv2.LINE_AA)
    for q in range(5): pg(fr, [(0, -44 * q), (22, -44 * q), (22, -44 * q - 44), (0, -44 * q - 44)], (222, 60, 54) if q % 2 else (232, 234, 236), X + 170 * s, gy + 30, s)
    k = ease((t - T_G) / 1.0); stander(fr, X - 130 * s, gy + 84 * s, 1.1 * s, (58, 74, 104), 1, (180, 146, 92), (44, 54, 78), arm=(66, -178), bun=True); stander(fr, X + 74 * s, gy + 84 * s, 1.1 * s, JAN['col'], -1, JAN['hair'], arm=(66, -178) if k > .3 else None)
    x, y = X + (-52 + 50 * k) * s, gy - 108 * s; pg(fr, [(-20, 0), (20, 0), (20, 30), (-20, 30)], BRASS, x, y, 1.3 * s); cv2.ellipse(fr, (int(x), int(y)), (int(17 * s), int(24 * s)), 0, 180, 360, (206, 212, 218), int(7 * s), cv2.LINE_AA); cv2.circle(glow, (int(x), int(y + 14)), int(60 * s), (130, 100, 40), -1); return _push(fin(fr, glow, 10), push, .6)


def handcar(t, chase=False, push=0.0, morning=0.0):
    """thirty kilometres through the forest; chase = search lights"""
    d = -1 if chase else 1; sp = 330 if not chase else 520; bg = art('hbg', _hbg); fr = grad(H, W, (8, 14, 30), (38, 54, 74)) if morning <= 0 else grad(H, W, tuple(int(8 + 80 * morning) for _ in 'abc'), (int(38 + 170 * morning), int(54 + 90 * morning), int(74 + 50 * morning))); glow = np.zeros_like(fr); gy = gyo(); cv2.circle(fr, (int(W * .78), int(H * (.18 if not V else .30))), 52, (228, 232, 224), -1, cv2.LINE_AA)
    for i, (im, k) in enumerate(bg): im = im[-min(im.shape[0], gy + 6):]; o = int(t * sp * k * d) % im.shape[1]; w = np.take(im, (np.arange(W) + o) % im.shape[1], axis=1); y0 = gy - im.shape[0] + 10; a = w[..., 3:4].astype(np.float32) / 255; fr[y0:y0 + im.shape[0]] = (fr[y0:y0 + im.shape[0]] * (1 - a) + w[..., :3] * (1 + .9 * morning) * a).clip(0, 255).astype(np.uint8)
    cv2.rectangle(fr, (0, gy - 4), (W, H), (17, 27, 26), -1); cv2.rectangle(fr, (0, gy), (W, gy + 26), (38, 44, 48), -1); [cv2.rectangle(fr, (int(x), gy + 6), (int(x) + 34, gy + 20), (22, 26, 28), -1) for x in np.arange(-80 - (t * sp * d) % 74, W + 40, 74)]; cv2.line(fr, (0, gy + 3), (W, gy + 3), (120, 128, 136), 5); s = 1.5 if not V else 1.35; x = W * (.52 if not V else .54); handcar_(fr, x, gy, s, t * (4.6 if not chase else 7.4), d=d)
    lx, ly = x + 126 * s * d, gy - 66 * s; cv2.circle(fr, (int(lx), int(ly)), 11, (255, 250, 220), -1, cv2.LINE_AA); m = np.zeros((H // 8, W // 8), np.float32); cv2.fillPoly(m, [(np.array([(lx, ly - 6), (lx, ly + 6), (lx + 900 * d, ly + 170), (lx + 900 * d, ly - 170)]) / 8).astype(np.int32)], 1.0); m = cv2.resize(cv2.GaussianBlur(m, (0, 0), 4), (W, H))[..., None] * .5; fr = (fr.astype(np.float32) * (1 + .8 * m) + np.array([60, 54, 34], np.float32) * m).clip(0, 255).astype(np.uint8); cv2.circle(glow, (int(lx), int(ly)), 70, (190, 160, 100), -1)
    if chase and morning <= .4: fr, glow = beams(fr, glow, t, 1.0)
    for i in range(7): x = (W + 300) * ((i * .37 - t * sp * 1.9 * d / W) % 1.0) - 150; cv2.rectangle(fr, (int(x), gy + 60), (int(x) + 26, H), (8, 13, 14), -1) if not V else None
    return _push(fin(fr, glow, 9), push, .6)


def _hbg():
    o = []
    for k, (hh, n, c) in ((.16, (.34, 46, (22, 38, 44))), (.42, (.44, 30, (15, 28, 32))), (.8, (.58, 11, (9, 18, 21)))):
        h, w = int(H * hh * 1.25), 2400; im = np.zeros((h, w, 3), np.uint8); m = np.zeros((h, w), np.uint8); r = np.random.default_rng(int(n * 7))
        for _ in range(n):
            x = r.random() * w; z = H * hh * (.75 + .4 * r.random()) * (.8 if V else 1); wd = z * .19
            for q in range(5):
                a, b = h - z * (.08 + .17 * q), h - z * (.08 + .17 * q) - z * .32
                for sh in (-w, 0, w): T_ = np.array([(x + sh - wd * (1 - .17 * q), a), (x + sh + wd * (1 - .17 * q), a), (x + sh, b)]).astype(np.int32); cv2.fillPoly(im, [T_], mul(c, .9 + .05 * q), cv2.LINE_AA); cv2.fillPoly(m, [T_], 255, cv2.LINE_AA)
            for sh in (-w, 0, w): cv2.rectangle(im, (int(x + sh - 5), int(h - z * .1)), (int(x + sh + 5), h), mul(c, .7), -1); cv2.rectangle(m, (int(x + sh - 5), int(h - z * .1)), (int(x + sh + 5), h), 255, -1)
        o.append((np.dstack([im, m]), k))
    return o


def bomber(t, kind, T=0.0, push=0.0):
    """night: a bomber with missiles under the wing; look = one man with a flashlight"""
    fr = grad(H, W, (10, 16, 34), (42, 54, 78)); r = np.random.default_rng(9); [fr.__setitem__((int(H * .5 * r.random()), int(W * r.random())), int(80 + 120 * r.random())) for _ in range(160)]; gy = gyo(.82, .64); cv2.rectangle(fr, (0, gy), (W, H), (44, 48, 56), -1); [cv2.line(fr, (int(x), gy + 60), (int(x + 120), gy + 60), (150, 146, 110), 7) for x in range(0, W, 240)]; glow = np.zeros_like(fr); s = 1.32 if not V else .82; X = W * (.50 if not V else .52); c = (84, 94, 108); y = gy - 210 * s
    pg(fr, [(-700, -40), (-640, -74), (560, -84), (650, -50), (690, 0), (640, 34), (400, 48), (-420, 40)], c, X, y, s); pg(fr, [(-700, -40), (-740, -270), (-660, -270), (-500, -72)], mul(c, .9), X, y, s); pg(fr, [(590, -62), (640, -44), (612, -36), (574, -48)], (24, 32, 44), X, y, s); [(li(fr, (q, 40), (q, 170), (60, 66, 74), 12, X, y, s), ci(fr, q - 18, 186, 24, (18, 20, 24), X, y, s), ci(fr, q + 24, 186, 24, (18, 20, 24), X, y, s)) for q in (-330, 330)]
    pg(fr, [(-250, -20), (300, -28), (260, 22), (-300, 34)], mul(c, .72), X, y, s); u = t - T
    for i in range(6):
        a, b = -214 + 160 * (i % 3), 62 + 44 * (i // 3); on = u > .22 * i if kind == 'night' else u > 0; cc = (236, 236, 238) if not on else (240, 110, 80); pg(fr, [(0, 0), (126, 0), (150, 9), (126, 18), (0, 18)], cc, X + a * s, y + b * s, s); pg(fr, [(0, 0), (-16, -14), (12, 0)], mul(cc, .8), X + a * s, y + b * s, s); on and cv2.circle(glow, (int(X + (a + 130) * s), int(y + (b + 9) * s)), int(34 * s), (190, 50, 26), -1); li(fr, (a + 60, 24), (a + 60, b), (60, 66, 74), 6, X, y, s)
    if kind == 'look':
        q = ease(u / 1.6 + 1); fx = X + (-430 if not V else -470) * s; stander(fr, fx, gy + 40, 1.0 if not V else .95, (84, 96, 70), 1, (60, 44, 38), (70, 82, 58), arm=(70, -214), cap=(64, 76, 54)); hs = 1.0 if not V else .95; hx, hy = fx + 74 * hs, gy + 40 - 216 * hs; m = np.zeros((H // 4, W // 4), np.float32); ex, ey = X + 30 * s, y + 84 * s; w = 100 * s; cv2.fillPoly(m, [(np.array([(hx, hy - 6), (hx, hy + 6), (ex, ey + w), (ex, ey - w)]) / 4).astype(np.int32)], 1.0); m = cv2.resize(cv2.GaussianBlur(m, (0, 0), 5), (W, H))[..., None] * .8; fr = (fr.astype(np.float32) * (.62 + .9 * m) + np.array([70, 66, 48], np.float32) * m).clip(0, 255).astype(np.uint8); cv2.circle(fr, (int(hx), int(hy)), 9, (255, 250, 226), -1, cv2.LINE_AA)
    return _push(fin(fr, glow, 9), push, .55)


def petrol(t, T, push=0.0):
    """one camera, one petrol station: a truck with an ice cream, and a boy who waves"""
    fr = grad(H, W, (120, 158, 184), (222, 206, 180)); r = np.random.default_rng(14); gy = gyo(.80, .635); _pines(fr, r, gy - 6, 30, H * .20, (84, 116, 98)); cv2.rectangle(fr, (0, gy - 10), (W, H), (104, 106, 112), -1); s = 1.2 if not V else .94; X = W * .52
    pg(fr, [(-560, -430), (330, -430), (330, -372), (-560, -372)], (220, 224, 228), X, gy, s); pg(fr, [(-560, -390), (330, -390), (330, -372), (-560, -372)], (60, 130, 190), X, gy, s); [li(fr, (q, 0), (q, -380), (176, 182, 188), 20, X, gy, s) for q in (-440, 220)]; [(pg(fr, [(q - 34, 0), (q + 34, 0), (q + 34, -170), (q - 34, -170)], (206, 210, 214), X, gy, s), pg(fr, [(q - 24, -100), (q + 24, -100), (q + 24, -150), (q - 24, -150)], (40, 56, 70), X, gy, s)) for q in (-440, 220)]
    u = ease((t - T) / 2.6); glow = np.zeros_like(fr); v = max(0, t - T - 6.5) if False else 0; icetruck(fr, glow, X + (-1250 + 1180 * u) * s if not V else X + (-900 + 830 * u) * s, gy + 80 * s, 1.18 * s, 1, 0, sign=True)
    bx = X + (410 if not V else 430) * s; stander(fr, bx, gy + 110 * s, .66 * s, (224, 186, 60), -1, (120, 80, 46), (60, 90, 150), arm=(48 + 14 * math.sin(t * 8), -300)); g = fr.mean(2, keepdims=True); fr = (fr * .62 + g * np.array([.80, 1.0, .92], np.float32) * .32).clip(0, 255).astype(np.uint8); fr[::4] = (fr[::4] * .86).astype(np.uint8)
    x, y = (60, 210) if not V else (60, 560); blit(fr, text_spr('CAM 07 · 22 JUN 2036 · 06:42', 'mono', 30 if not V else 32, (240, 250, 244), 500, stroke=2), x, y, 1); (int(t * 1.6) % 2) and cv2.circle(fr, (int(x + (560 if not V else 610)), y + 18), 11, (235, 50, 40), -1, cv2.LINE_AA); return _push(fr, push, .6)


def _thief(sc, t):
    """the picture that the general shows"""
    h, w = sc.shape[:2]; sc[:] = grad(h, w, (30, 44, 40), (16, 24, 22)); gy = int(h * .86); cv2.rectangle(sc, (0, gy), (w, h), (22, 30, 28), -1); cv2.rectangle(sc, (int(w * .30), int(h * .10)), (w, gy), (56, 72, 58), -1); cv2.rectangle(sc, (int(w * .44), int(h * .17)), (int(w * .72), gy), (178, 190, 150), -1); [cv2.rectangle(sc, (int(w * (.60 + .055 * q)), int(h * .48)), (int(w * (.60 + .055 * q)) + 42, gy), (214, 224, 210), -1) for q in range(2)]; stander(sc, w * .52, gy + 6, 1.18 * h / 600, (72, 100, 90), 1, (170, 160, 120), arm=(66, -190)); sc[::4] = (sc[::4] * .8).astype(np.uint8); cv2.circle(sc, (int(w * .53), int(h * .48)), int(h * .34), (235, 60, 48), 8, cv2.LINE_AA)


def twopics(t, T, push=0.0):
    """two pictures, two halves of the world"""
    fr = grad(H, W, (24, 28, 44), (12, 14, 24)); w, h = (700, 470) if not V else (480, 420); y = int(H * (.20 if not V else .36)); xs = (W // 2 - w - 40, W // 2 + 40) if not V else (W // 2 - w - 16, W // 2 + 16); r_ = ease((t - T) / .6)
    a = np.zeros((h, w, 3), np.uint8); a[:] = (36, 40, 56); pw = int(w * .62); x0 = (w - pw) // 2; cv2.rectangle(a, (x0, 20), (x0 + pw, h), (238, 232, 216), -1); blit_(a, text_spr('ПРИКАЗ', 'osw', 44, (30, 30, 36), 700), w // 2, 36); [cv2.rectangle(a, (x0 + 36, 116 + 34 * q), (x0 + pw - 36 - 50 * (q % 2), 130 + 34 * q), (120, 118, 116), -1) for q in range(5)]; blit_(a, text_spr('1 ×', 'osw', 60, (190, 40, 36), 700), int(x0 + pw * .30), h - 160); wbox(a, x0 + pw * .62, h - 88, .42); p = [(int(x0 + pw * .30 + 6 * q), int(h - 46 + 18 * math.sin(q * 1.1) * math.exp(-q * .05))) for q in range(26)]; cv2.polylines(a, [np.array(p)], False, (28, 50, 150), 4, cv2.LINE_AA)
    b = np.zeros((h, w, 3), np.uint8); _thief(b, t)
    for im, x, c, tx in ((a, xs[0], EUC, 'BRUSSELS SHOWS THIS'), (b, xs[1], (235, 80, 64), 'MOSCOW SHOWS THIS')): cv2.rectangle(fr, (x - 8, y - 8), (x + w + 8, y + h + 8), c, -1); fr[y:y + h, x:x + w] = im; blit(fr, text_spr(tx, 'osw', 40 if not V else 36, (255, 255, 255), 700), x + w / 2, y - 66, 1, 'ct')
    bw = xs[1] + w - xs[0]; by = y + h + 60; m = .5 * r_; k = .012 * math.sin(t * 2.4); cv2.rectangle(fr, (xs[0], by), (xs[0] + bw, by + 64), (36, 40, 52), -1); cv2.rectangle(fr, (xs[0], by), (int(xs[0] + bw * (m + k * r_)), by + 64), mul(EUC, .8), -1); cv2.rectangle(fr, (int(xs[0] + bw * (1 - m + k * r_)), by), (xs[0] + bw, by + 64), (196, 56, 46), -1); blit(fr, text_spr('HALF OF THE WORLD', 'osw', 34, (255, 255, 255), 700), xs[0] + 24, by + 10, r_); blit(fr, text_spr('THE OTHER HALF', 'osw', 34, (255, 255, 255), 700), xs[0] + bw - 24, by + 10, r_, 'rt'); return _push(fr, push, .5)


def headset(t, T, push=0.0):
    """Jānis takes off the headphones and calls"""
    fr = art('nwFalse', lambda: _nightwood(False)).copy() if False else art('nwTrue', lambda: _nightwood(True)).copy(); fr = (fr * .78).astype(np.uint8); by = H * (1.02 if not V else .70); k = ease((t - T) / .8); s = 1.0 if not V else .84
    gy = gyo(.80, .64); [(li(fr, (0, 0), (0, -150), (70, 78, 86), 8, W * x, gy + 60, s), cv2.ellipse(fr, (int(W * x), int(gy + 60 - 170 * s)), (int(30 * s), int(42 * s)), 0, 0, 360, (50, 58, 66), -1, cv2.LINE_AA)) for x in (.58, .72, .86)]; bust(fr, 'janis' if k < .3 else 'janis0', W * (.32 if not V else .40), by, 860 if not V else 640, 1)
    if V: cv2.rectangle(fr, (0, int(by) - 20), (W, H), (52, 60, 48), -1)
    h = 860 if not V else 640; q = h / 560; X = W * (.32 if not V else .40) + (396 - 200) * q * .98; Y = by - (560 - 440) * q; pg(fr, [(-20, 34), (20, 30), (20, -46), (-20, -42)], (18, 20, 26), X, Y, 1.5); pg(fr, [(-16, 26), (16, 23), (16, -38), (-16, -35)], (150, 200, 250), X, Y, 1.5); return _push(fr, push, .5)


# ------------------------------------------------------------------ geography: the whole world, not only Europe
for _f in json.load(open(os.path.join(A, 'ne_10m_admin_0_countries.geojson')))['features']:
    _k = _f['properties']['ADM0_A3']
    if _k in COUNTRIES and _k not in ('RUS', 'NOR', 'FRA', 'KAZ', 'IND', 'CHN', 'SAU', 'IRN', 'PAK'): continue
    _g = shape(_f['geometry']).intersection(box(-170, -45, 179.9, 83.5))
    if _g.is_empty: continue
    COUNTRIES[_k] = transform(lambda x, y, z=None: merc(x, y), _g.simplify(0.004, preserve_topology=False))
    if _k not in COUNTRIES_RAW: COUNTRIES_RAW.append(_k)
# Crimea: Natural Earth draws it with Russia; the internationally recognised border is the Ukrainian one
from shapely.ops import unary_union as _uu
_q = [merc(32.2, 46.35), merc(36.75, 44.2)]; _bx = box(min(float(p[0]) for p in _q), min(float(p[1]) for p in _q), max(float(p[0]) for p in _q), max(float(p[1]) for p in _q)); _ps = list(getattr(COUNTRIES['RUS'], 'geoms', [COUNTRIES['RUS']])); _cr = [p for p in _ps if _bx.contains(p.centroid) and _bx.buffer(2).contains(p)]
if _cr: print('Crimea parts', len(_cr)); COUNTRIES['RUS'] = _uu([p for p in _ps if p not in _cr]); COUNTRIES['UKR'] = _uu([COUNTRIES['UKR'].buffer(0.02)] + [p.buffer(0.02) for p in _cr])
polys.cache_clear()
ALL = list(COUNTRIES.keys())


def _ice_polys():
    if 'ice' not in _ART:
        o = []
        for f in json.load(open(os.path.join(A, 'glac_50m.geojson')))['features']:
            g = shape(f['geometry'])
            for p in getattr(g, 'geoms', [g]):
                if p.bounds[2] < -10 and p.bounds[3] > 59: q = np.asarray(p.exterior.coords); o.append(np.c_[merc(q[:, 0], q[:, 1])])
        _ART['ice'] = o
    return _ART['ice']


def pulse(fr, x, y, t, col, r=70, n=2):
    for k in range(n):
        q = ((t * 45 + k * r / n) % r)
        cv2.circle(fr, (int(x), int(y)), int(q) + 10, tuple(int(v * (1 - q / r)) for v in col), 2, cv2.LINE_AA)


def dot(fr, glow, x, y, r, col, g=1.0):
    cv2.circle(fr, (int(x), int(y)), int(r), col, -1, cv2.LINE_AA)
    if g > 0: cv2.circle(glow, (int(x), int(y)), int(r * 1.7), tuple(int(v * 0.6 * g) for v in col), -1, cv2.LINE_AA)


def shipicon(fr, x, y, s, col, d=1):
    I = lambda q: np.round(np.array([(a * d, b) for a, b in q]) * s + (x, y)).astype(np.int32)
    cv2.fillPoly(fr, [I([(-1.1, 0), (1.25, 0), (0.95, 0.42), (-0.95, 0.42)])], col, cv2.LINE_AA); cv2.fillPoly(fr, [I([(-0.45, -0.45), (0.3, -0.45), (0.42, 0), (-0.5, 0)])], col, cv2.LINE_AA)
    cv2.line(fr, tuple(I([(-0.05, -0.45)])[0]), tuple(I([(-0.05, -0.95)])[0]), col, max(1, int(s * 0.12)), cv2.LINE_AA)


def subicon(fr, x, y, s, col, d=1):
    cv2.ellipse(fr, (int(x), int(y)), (int(s * 1.35), int(s * 0.32)), 0, 0, 360, col, -1, cv2.LINE_AA); cv2.rectangle(fr, (int(x - s * 0.25), int(y - s * 0.62)), (int(x + s * 0.25), int(y)), col, -1)


def track(fr, glow, c, a, b, u, col, curv=0.14, wd=3, head=7, seg=9):
    """a dashed arc that grows from a to b (geographic points); returns the head"""
    pth = bez(scr(*a, c), scr(*b, c), curv, 90); m = int(89 * min(1, max(0, u)))
    if m < 2: return pth[0]
    dashed(fr, [tuple(q) for q in pth[:m:2]], col, wd, seg)
    if head: dot(fr, glow, *pth[m - 1], head, col, 0.8)
    return pth[m - 1]


# ------------------------------------------------------------------ frame
FACTOR = {'line': 0.40, 'kaz': 0.40, 'usa': 0.34, 'search': 0.40, 'south': 0.42, 'army': 0.34, 'keys': 0.30, 'morse': 0.28, 'border': 0.25, 'why': 0.25, 'reach': 0.25, 'poll': 0.45}
FEDS = ('line', 'keys', 'morse', 'border', 'why', 'reach', 'search', 'south', 'army', 'poll')
REALS = ('yard', 'saw', 'yard2', 'garage', 'old', 'kaz', 'barrels', 'planes', 'minot', 'usa', 'look', 'gone')


def fills_for(t, sid):
    if sid == 'line': return [(FED, BLUE, 0.34), ({'RUS'}, REDC, 0.22), ({'USA', 'CHN'}, (90, 110, 140), 0.30)]
    if sid == 'kaz': return [({'KAZ'}, GOLD, 0.30), ({'USA'}, BLUE, 0.30)]
    if sid == 'usa': return [({'USA'}, BLUE, 0.16)]
    if sid == 'keys': return [({'LUX'}, BLUE, 0.35)]
    if sid == 'morse': return [({'RUS'}, REDC, 0.16), (FED, BLUE, 0.18)]
    if sid in ('border', 'why', 'reach'): return [({'RUS'}, REDC, 0.20), (FED, BLUE, 0.20)]
    if sid in ('search', 'south', 'army'): return [({'RUS'}, REDC, 0.20), (FED, BLUE, 0.26)]
    if sid == 'poll': return [(FED, BLUE, 0.30), ({'RUS'}, REDC, 0.22 + 0.12 * math.sin(t * 3))]
    return []


def pushk(t, sid):
    o = next((s for s in SCENES if s['id'] == sid and s['t0'] <= t < s['t1']), None) or next(s for s in SCENES if s['id'] == sid); return ease(min(1, max(0, (t - o['t0']) / (o['t1'] - o['t0']))))


def drawn(t, sid):
    p = pushk(t, sid); all11 = [-1] * 11
    if sid == 'open':
        a = W_('c0a', 'Inside', .70) - .2
        if t < S('c0a') - .1: return inwagon(t, all11, 0, p, 0)
        if t < a: return trainsc(t, 'cold', 0, p)
        if t < W_('c0b', 'list', .70) - .2: return inwagon(t, [S('c0b') - .9 + .16 * q for q in range(11)], 0, p, 0)
        if t < S('c0c') - .1: return inwagon(t, all11, 0, p, ease((t - W_('c0b', 'twelve', .9) + .2) / .5))
        if t < S('c0d') - .1: return trainsc(t, 'truck', S('c0c') - .8, p)
        return padlock(t, 'new', S('c0d') + .5, p)
    if sid == 'leave': return trainsc(t, 'leave', S('n2') - 1, p)
    if sid == 'phone16': return headset(t, T_OFFH, p)
    if sid == 'yard': return yard(t, T_HOLE, 1e9, p)
    if sid == 'saw': return padlock(t, 'saw', T_SAW + .3, p)
    if sid == 'yard2': return yard(t, 0, T_OUT + .2, p)
    if sid == 'garage': return garage(t, W_('n8', 'potatoes', .15) - .2, p)
    if sid == 'rule': return padlock(t, 'old', 0, p)
    if sid == 'gate': return gate(t, S('n16') - .3, p)
    if sid == 'pot': return soup(t, T_POT, p)
    if sid == 'pm':
        if t < S('n16'): return dacha(t, S('n15') - 5, p)
        return pmroom(t, S('n18'), p)
    if sid == 'old': return barrels(t, 0, p) if t < W_('n20', 'door', .88) - .3 else padlock(t, 'old', 0, p)
    if sid == 'barrels': return barrels(t, (t - S('n22')) / max(2, W_('n22', 'three', .72) - S('n22') - .8), p)
    if sid == 'planes': return planes3(t, W_('n22', 'three', .72) - .4, p)
    if sid == 'give': return bordercar(t, T_GIVE, p) if not (E('n25') - 2.3 < t < S('le1') - .3) else padlock(t, 'new', E('n25') - 1.6, .5)
    if sid == 'ride': return handcar(t - S('n26'), False, p)
    if sid == 'arrive': return trainsc(t, 'arrive', T_ARR - 1.2, p)
    if sid == 'inside': return inwagon(t, T_COUNT, 0, p, ease((t - W_('n29', 'list', .82)) / .5))
    if sid == 'kostya': return inwagon(t, all11, fade_in(t, T_LAMP2, .25), p, 1, ease((t - T_LAMP2 + .1) / .4))
    if sid == 'truck': return trainsc(t, 'truck', T_BOX, p)
    if sid == 'dead2': return tvset(t, 'order', t - S('n34') + .2, p) if t < S('n34b') - .1 else inwagon(t, all11, 1, p, 1, 1)
    if sid == 'minot': return bomber(t, 'night', T_SIX, p)
    if sid in ('look', 'gone'): return bomber(t, 'look', T_LOOK, p)
    if sid == 'lock': return trainsc(t, 'close', T_CLOSE, p) if t < W_('n39', 'padlock', .55) - .3 else padlock(t, 'new', T_CLICK - .35, p)
    if sid == 'run': return trainsc(t, 'run', S('ko2') - .3 if t > S('ko2') - .3 else t, p)
    if sid == 'chase':
        m = ease((t - W_('n41', 'seven', .48) + .6) / 1.6); return handcar(t - S('n41'), True, p, m * .8)
    if sid == 'speech': return tvset(t, 'news16' if t < W_('n42', 'picture', .62) - .2 else 'thief', push=p)
    if sid == 'twopics': return twopics(t, W_('n43', 'half', .62) - .3, p)
    if sid == 'petrol': return petrol(t, T_FIND, p)


def render(t):
    sc = next((s for s in SCENES if s['t0'] <= t < s['t1']), SCENES[-1])
    if sc.get('card'):
        return render_card(t, sc)
    sid = sc['id']; c = sc['a']
    if sid in ART:
        fr = drawn(t, sid)
        if sid in ('run', 'chase') or (sid == 'open' and S('c0c') < t < S('c0d')):        # alarm: the edges breathe red
            k = 0.15 * (0.5 + 0.5 * math.sin(t * 4.2)); fr = (fr.astype(np.float32) * (1 - k * (1 - VIG * 0.9)) + np.array([200, 20, 16], np.float32) * k * (1 - VIG * 0.9) * 1.6).clip(0, 255).astype(np.uint8)
    else:
        c = shot_cam(sc, t)
        base, lights = scene_map(sc).render(c)
        fr = base.copy()
        for isos, col, a in fills_for(t, sid):
            if a <= 0: continue
            ps = scr_polys(isos, c)
            if not ps: continue
            ov = fr.copy(); cv2.fillPoly(ov, ps, col, cv2.LINE_AA)
            cv2.addWeighted(ov, a, fr, 1 - a, 0, fr)
        L = lights.astype(np.float32) * (FACTOR.get(sid, 0.6) / 120.0)
        fr = (np.clip(fr.astype(np.float32) / 255 + L, 0, 1) * 255).astype(np.uint8)
        cv2.polylines(fr, scr_polys(ALL, c), True, BORDER, 1, cv2.LINE_AA)
        glow = np.zeros_like(fr)
        if sid in FEDS:                                              # the border of the Federation
            ps = scr_polys(FED, c)
            cv2.polylines(fr, ps, True, (130, 175, 255), 2, cv2.LINE_AA); cv2.polylines(glow, ps, True, (48, 88, 184), 3, cv2.LINE_AA)
        scene_fx(fr, glow, sid, t, c)
        fr = cv2.add(fr, cv2.GaussianBlur(glow, (0, 0), 9 if V else 8))
        fr = rotate(fr, scene_angle(sc, t))
    dim = 0.0
    if dim > 0: fr = (fr.astype(np.float32) * (1 - dim)).astype(np.uint8)
    if sid in REALS:                                                 # real history: slightly desaturated
        g = fr.mean(2, keepdims=True); fr = (fr.astype(np.float32) * 0.70 + g * np.array([1.06, 1.0, 0.90], np.float32) * 0.30).clip(0, 255).astype(np.uint8)
    fr = (fr.astype(np.float32) * VIG).astype(np.uint8)
    overlays(fr, t, sid, c)
    return fr


def way(c, pts, u, n=140):
    q = np.array([scr(*p, c) for p in pts], float); d_ = np.r_[0, np.cumsum(np.hypot(*(q[1:] - q[:-1]).T))]; s_ = np.linspace(0, d_[-1] * min(1, max(0, u)), n); return np.c_[np.interp(s_, d_, q[:, 0]), np.interp(s_, d_, q[:, 1])]


MINO, BARK, SEME, OAKR = (-101.36, 48.42), (-93.66, 32.50), (82.6, 49.95), (-84.3, 36.0); CONS, KISH = (28.64, 44.17), (28.86, 47.01)


def trucki(fr, x, y, s, d=1):
    pg(fr, [(-40, 0), (14, 0), (14, -40), (-40, -40)], (240, 242, 244), x, y, s, d); pg(fr, [(16, 0), (40, 0), (40, -16), (32, -32), (16, -32)], (214, 218, 224), x, y, s, d); [ci(fr, q, 2, 8, (20, 22, 26), x, y, s, d) for q in (-24, 24)]; ci(fr, -13, -24, 9, (244, 150, 176), x, y, s, d); pg(fr, [(-20, -20), (-6, -20), (-13, -6)], (226, 170, 96), x, y, s, d)


def scene_fx(fr, glow, sid, t, c):
    BL, RD = (60, 130, 245), RED_
    def pt(p, txt, side='r', col=BL, sz=P - 2, a=1.0):
        x, y = scr(*p, c)
        if a > 0 and on_screen(x, y): pin(fr, x, y, txt, sz, side, color=col, alpha=a)
        return x, y
    if sid == 'line':
        N_ = ((BRUX, 'BRUSSELS', 'l' if not V else 't'), (WASH, 'WASHINGTON', 't' if V else 'b'), (BEIJ, 'BEIJING', 't' if V else 'b')); q = [scr(*p, c) for p, _, _ in N_] if not V else [scr(*BRUX, c), (150, 1130), (930, 1130)]; talk = (S('us1') - .2 < t < E('us1') + .3, S('cn1') - .2 < t < E('cn1') + .3, S('ru1') - .3 < t < E('ru1') + .3); k3 = fade_in(t, T_ANS - 9 if False else S('n12') + .4, .5)
        for i, j, cv in ((0, 1, .18), (0, 2, -.18), (1, 2, .34)):
            u = min(fade_in(t, T_LINE[i], .8), ease((t - T_LINE[j]) / 1.0)); pth = bez(q[i], q[j], cv, 80); m = int(79 * u); lit = t > S('n13b') + 2.5; col = GREEN if lit else GOLD
            if m > 2: dashed(fr, [tuple(v) for v in pth[:m:2]], col, 5 if lit else 4, 8); k = (t * .5 + .3 * i + .2 * j) % 1; (S('n13') > t or t > S('n13b') + 2) and dot(fr, glow, *pth[int(m * k)], 6, col, 1.2)
        for i, (p, n, sd) in enumerate(N_):
            if V and i:
                a = fade_in(t, T_LINE[i], .3); x, y = q[i]; 
                if a < .15: continue
                cv2.circle(fr, (int(x), int(y)), 70, mul((24, 34, 56), a), -1, cv2.LINE_AA); cv2.circle(fr, (int(x), int(y)), 70, mul(GOLD if (talk[0] if i == 1 else talk[1]) else (120, 170, 255), a), 5, cv2.LINE_AA); fl = art('flg' + n, lambda: np.dstack([cv2.resize(np.asarray(Image.open(os.path.join(A, 'flags', 'us.png' if n == 'WASHINGTON' else 'cn.png')).convert('RGB')), (92, 58)), np.full((58, 92), 255, np.uint8)])); blit(fr, fl, x, y, a, 'cm'); blit(fr, text_spr(n, 'osw', 36, (255, 255, 255), 700, stroke=3), x if i == 1 else x, y - 124, a, 'ct')
            else: pt(p, n, sd, BL, P + 2, fade_in(t, T_LINE[i], .3))
            on = i == (1 if talk[0] else 2 if talk[1] else -1); on and pulse(fr, *q[i], t, GOLD, 130, 3)
        if k3 > 0:
            x, y = scr(*MOSCOW, c); dashed(fr, [tuple(v) for v in bez(q[0], (x, y), .12, 40)[::2]], mul(RD, k3), 4, 8); pt(MOSCOW, 'THE GENERAL', 'r' if not V else 'b', RD, P + 2, k3); (talk[2] or S('n12') < t < S('ru1')) and pulse(fr, x, y, t, RD, 130, 3)
    if sid == 'keys' and not V: pt(LUXB, 'LUXEMBOURG', 'b', BL, P)
    if sid == 'morse':
        x0, y0 = scr(*MOSCOW, c); T0 = W_('n1', 'every', .55); n = len(SITES); D_ = max(2.0, W_('n1', 'Only', .78) - T0 - .3)
        for i, p in enumerate(SITES):
            a = fade_in(t, S('n1') + 1.0 + .10 * i, .3); k = fade_in(t, T0 + D_ * i / n, .25); x, y = scr(*p, c)
            if a <= 0: continue
            pth = bez((x0, y0), (x, y), .12, 40); cv2.polylines(fr, [pth.astype(np.int32)], False, mul(GREEN if k > 0 else GREY, .35 + .3 * k), 2, cv2.LINE_AA); dot(fr, glow, x, y, 11, GREEN if k > .5 else GREY, 1.2 * k)
        x, y = scr(*FOR1, c); a = fade_in(t, S('n1') + 1.4, .3)
        if a > 0: bad = t > W_('n1', 'Only', .78) - .2; dot(fr, glow, x, y, 13 if bad else 11, RD if bad else GREY, 1.6 if bad else 0); bad and (pulse(fr, x, y, t, RD, 170, 4), pin(fr, x, y, 'NO ANSWER', P + 4, 'l' if not V else 'b', color=RD, alpha=1))
        pt(MOSCOW, 'MOSCOW', 'b', RD, P)
    if sid in ('border', 'why', 'reach'):
        x, y = pt(FOR1, '12 BOMBS' if sid == 'border' else 'THE OPEN DOOR', 't', RD, P + 2); pulse(fr, x, y, t, RD, 120, 3); ps = scr_polys({'LVA'}, c); p = np.concatenate(ps) if ps else None
        if p is not None:
            q = p[np.argmin(np.hypot(p[:, 0] - x, p[:, 1] - y))]; dashed(fr, [(x + (q[0] - x) * i / 16, y + (q[1] - y) * i / 16) for i in range(17)], WHT, 4, 8); pill(fr, '30 KM', (x + q[0]) / 2, (y + q[1]) / 2 + 46, P + 8, (20, 10, 0), (240, 170, 70), 1, 'cm')
            if sid == 'why': k = ease((t - S('n14')) / .8) * (1 - fade_in(t, W_('n14', 'person', .75), .5)); [(li(fr, (-16 * d, -16), (16 * d, 16), mul(RD, k), 6, q[0] - 20 - 0 * j, q[1] + (j - 1) * 64, 1.2)) for d in (-1, 1) for j in range(3)] if k > .05 else None; a = fade_in(t, W_('n14', 'person', .75), .4); a > 0 and (dot(fr, glow, q[0] - 24, q[1], 13, GOLD, 1.6), pulse(fr, q[0] - 24, q[1], t, GOLD, 90, 2))
        X, Y = scr(27.55 if not V else 27.42, 56.62 if not V else 57.22, c); blit(fr, text_spr('LATVIA', 'osw', 54, (190, 212, 255), 700, stroke=3), X, Y, .9, 'cm'); X, Y = scr(28.75 if not V else 28.55, 56.62 if not V else 57.22, c); blit(fr, text_spr('RUSSIA', 'osw', 54, (255, 170, 160), 700, stroke=3), X, Y, .9, 'cm')
    if sid == 'kaz': pt(WASH, 'WASHINGTON', 't' if V else 'b', BL, P); pt(SEME, 'KAZAKHSTAN', 't' if V else 'b', GOLD, P); track(fr, glow, c, WASH, SEME, ease((t - S('n21') - .3) / 2.2), GOLD, 0.2, 5, 8); u = ease((t - W_('n21', 'president', .55)) / 1.8); u > 0 and track(fr, glow, c, SEME, WASH, u, GREEN, 0.2, 5, 8)
    if sid == 'usa':
        t0 = W_('n36', 'morning', .55); h = track(fr, glow, c, MINO, BARK, .5 * 0 + ease((t - t0 - .3) / 3.4), RD, 0.12, 5, 0); pt(MINO, 'NORTH DAKOTA', 't', BL, P + 2); pt(BARK, 'LOUISIANA', 'b', BL, P + 2); u = (t - t0 - .3) / 3.4
        if u > .02: pg(fr, [(0, -34), (8, -8), (40, 14), (40, 22), (8, 12), (6, 28), (16, 36), (16, 42), (0, 38), (-16, 42), (-16, 36), (-6, 28), (-8, 12), (-40, 22), (-40, 14), (-8, -8)][::1], (240, 244, 250), h[0], h[1], -1.25, -1); pulse(fr, *h, t, RD, 90, 2)
    if sid == 'search':
        x0, y0 = scr(*FOR1, c); r = np.random.default_rng(77); pts = [(FOR1[0] + r.normal() * 5.5, FOR1[1] - 2.6 + r.normal() * 3.0) for _ in range(90)]
        for i, p in enumerate(pts):
            x, y = scr(*p, c); a = fade_in(t, S('n44') + .8 + .03 * i, .3)
            if a <= 0 or not on_screen(x, y): continue
            hot = (int(t * 3) * 7 + i * 13) % 90 < 9; cv2.rectangle(fr, (int(x) - 9, int(y) - 6), (int(x) + 9, int(y) + 6), GOLD if hot else (120, 140, 160), -1); cv2.circle(fr, (int(x) + 12, int(y)), 4, WHT if hot else (90, 100, 116), -1); hot and cv2.circle(glow, (int(x), int(y)), 30, (130, 100, 40), -1)
        q = (t * .35) % 1; cv2.circle(fr, (int(x0), int(y0)), int(W * .6 * q), mul(RD, 1 - q), 3, cv2.LINE_AA); pt(FOR1, 'THE TRAIN', 't', RD, P + 2)
    if sid in ('south', 'army'):
        u = .22 + .60 * ease((t - S('n47') + .4) / 4.5) if sid == 'south' else .82; pth = way(c, SOUTH, u); cv2.polylines(fr, [pth.astype(np.int32)], False, AMBER, 6, cv2.LINE_AA); cv2.polylines(glow, [pth.astype(np.int32)], False, (120, 70, 20), 8); h = pth[-1]
        if sid == 'south': pulse(fr, h[0], h[1] - 20, t, RD, 130, 3); trucki(fr, h[0], h[1] - 8, 1.6 if not V else 1.7, 1)
        else: blit(fr, text_spr('?', 'osw', 84, RD, 700, stroke=4), h[0], h[1], 1, 'cm'); pulse(fr, *h, t, RD, 120, 3)
        X, Y = scr(33.6 if not V else 31.9, 43.4 if not V else 45.2, c); on_screen(X, Y) and blit(fr, text_spr('BLACK SEA', 'osw', 50, (150, 190, 240), 700, stroke=3), X, Y, .85, 'cm'); pt(FOR1, 'THE TRAIN', 't', RD, P - 2)
    if sid == 'army':
        k = ease((t - S('n49') - 1.2) / 5.0)
        for i, (a_, b_) in enumerate(((MOSCOW, (34.6, 51.9)), (VORO, (36.4, 50.2)), (ROST, (37.4, 47.7)))):
            p = way(c, [a_, b_], max(.05, k)); cv2.polylines(fr, [p.astype(np.int32)], False, RD, 12, cv2.LINE_AA); cv2.polylines(glow, [p.astype(np.int32)], False, (130, 26, 20), 14); d = p[-1] - p[0]; d = d / (np.hypot(*d) + 1e-6); n = np.array([-d[1], d[0]]); cv2.fillPoly(fr, [np.array([p[-1] + d * 34, p[-1] + n * 24, p[-1] - n * 24]).astype(np.int32)], RD, cv2.LINE_AA)
        pt(MOSCOW, 'MOSCOW', 't', RD, P + 2)
    if sid == 'poll':
        pt(MOSCOW, 'MOSCOW', 't', RD, P); r = np.random.default_rng(int(t * 1.2)); q = ((28.0, 45.6), (30.7, 46.5), (24.1, 56.9), (13.4, 54.4), (12.4, 41.9), (4.5, 51.9), (18.6, 54.4), (23.6, 37.9)); p = q[int(t * 1.2) % len(q)]; x, y = scr(*p, c); pulse(fr, x, y - 16, t, RD, 110, 3); trucki(fr, x, y, 1.5)


def _fed_sprite(w=480, h=300):
    im = np.zeros((h, w, 4), np.uint8); im[:] = (24, 52, 140, 255)
    cx, cy, R = w / 2, h / 2, h * 0.34
    for k in range(20):
        a = math.tau * k / 20 - math.pi / 2; x, y = cx + R * math.cos(a), cy + R * math.sin(a); q = []
        for j in range(10): r = (h * 0.045) * (1 if j % 2 == 0 else 0.42); b = -math.pi / 2 + j * math.pi / 5; q.append((x + r * math.cos(b), y + r * math.sin(b)))
        cv2.fillPoly(im, [np.round(q).astype(np.int32)], (255, 214, 70, 255), cv2.LINE_AA)
    return im

def _win(t, t0, t1, d=0.35):
    """fade window; in a TikTok part it waits for the hook card and leaves room for the 'next part' card"""
    if PART:
        p0, p1 = PARTS[PART][0], PARTS[PART][1]
        if t0 < p0 + 2.4: t0 = p0 + 2.4
        if PART < 6: t1 = min(t1, p1 - 2.3)
    return fade_in(t, t0, d) * (1 - fade_in(t, t1 - d, d)) if t1 > t0 else 0

def panel(fr, w, h, a, col, title=None, note=None, y=None):
    x, y = ((W - w) // 2 if V else W - w - 40), (y or (500 if V else 206))
    rect(fr, x, y, x + w, y + h, (6, 9, 15), 0.90 * a); rect(fr, x, y, x + w, y + 5, col, a)
    if title: blit(fr, text_spr(title, 'osw', 36, (255, 255, 255), 600, track=1), x + 24, y + 16, a)
    if note: blit(fr, text_spr(note, 'mono', 18, (150, 158, 172), 500), x + w - 22, y + 30, a, 'rt')
    return x, y

def keyglyph(fr, x, y, s, ang, col, a=1.0):
    ov = fr.copy(); ca, sa = math.cos(ang), math.sin(ang); R = lambda q: np.round([(x + s * (u * ca - v * sa), y + s * (u * sa + v * ca)) for u, v in q]).astype(np.int32)
    b = R([(0, -0.78)])[0]; cv2.circle(ov, tuple(int(v) for v in b), int(s * 0.34), col, max(3, int(s * 0.15)), cv2.LINE_AA)
    cv2.fillPoly(ov, [R([(-0.10, -0.44), (0.10, -0.44), (0.10, 0.80), (-0.10, 0.80)])], col, cv2.LINE_AA)
    for v in (0.38, 0.62): cv2.fillPoly(ov, [R([(0.08, v), (0.36, v), (0.36, v + 0.14), (0.08, v + 0.14)])], col, cv2.LINE_AA)
    cv2.addWeighted(ov, a, fr, 1 - a, 0, fr)

def keyroom(fr, t, a, turn, shown=(0, 0, 0), timer=None, focus=False, locks=False):
    """three locks; a key turns by 90 degrees and its lamp becomes green"""
    if a <= 0: return
    w, h = (1000, 590) if V else (840, 545); x, y = panel(fr, w, h, a, RED_ if timer is not None else VBLUE, 'THREE KEYS' if timer is None else 'KEY ROOM', 'ALL 3 MUST TURN' if timer is None else None)
    if timer is not None:
        s = int(math.ceil(timer)); blit(fr, text_spr(f'{s // 60}:{s % 60:02d}', 'osw', 84, RED_ if s <= 60 else (255, 255, 255), 700), x + w - 26, y + 4, a, 'rt'); blit(fr, text_spr('IMPACT IN', 'mono', 20, (190, 196, 206), 500), x + w - (225 if s < 600 else 260), y + 46, a, 'rt')
    r = 92 if V else 82
    for i, (n, who, wt) in enumerate(KEYS3):
        kn = fade_in(t, shown[i], 0.35) * a; k = a if locks else kn; cx_, cy_ = int(x + w * (i + 0.5) / 3), y + (290 if V else 268)
        if k <= 0: continue
        u = ease((t - turn[i]) / 0.55); on = u > 0.9; third = timer is not None and not on; bl = 0.55 + 0.45 * math.sin(t * 7)
        lamp = (90, 225, 130) if on else (tuple(int(v * bl) for v in (255, 70, 56)) if third else (92, 100, 116))
        ov = fr.copy(); cv2.circle(ov, (cx_, cy_), r + 26, (20, 26, 40), -1, cv2.LINE_AA); cv2.circle(ov, (cx_, cy_), r + 26, lamp, 5, cv2.LINE_AA)
        for q in range(8): an = math.tau * q / 8; cv2.circle(ov, (int(cx_ + (r + 10) * math.cos(an)), int(cy_ + (r + 10) * math.sin(an))), 4, (70, 80, 100), -1, cv2.LINE_AA)
        cv2.addWeighted(ov, k, fr, 1 - k, 0, fr)
        sh = 2.5 * math.sin(t * 31) if (third and focus and i == 2) else 0
        keyglyph(fr, cx_ + sh, cy_, r * 0.88, math.pi / 2 * u, (255, 214, 110) if not on else (150, 240, 175), k)
        blit(fr, text_spr(n, 'mono', 22, lamp if on or third else (170, 178, 192), 500), cx_, y + (128 if V else 116), k, 'ct')
        blit(fr, text_spr(who, 'osw', 44 if V else 40, (255, 255, 255), 700), cx_, y + h - 150, kn, 'ct'); blit(fr, text_spr(wt, 'mono', 22, (180, 188, 200), 500), cx_, y + h - 84, kn, 'ct')
        if locks and kn < a: blit(fr, text_spr('?', 'osw', 60, (150, 158, 172), 700), cx_, y + h - 160, a - kn, 'ct')

KEYS3 = [('KEY 1', 'LENA', 'A SOLDIER'), ('KEY 2', 'THE JUDGE', 'NAPLES'), ('KEY 3', 'RŪTA', 'A CIVILIAN')]
if not os.path.exists(os.path.join(HERE, 'assets/flags/fed.png')): Image.fromarray(_fed_sprite()[:, :, :3]).save(os.path.join(HERE, 'assets/flags/fed.png'))


# ------------------------------------------------------------------ overlays of episode 16
def numbox(fr, t, a, title, note, val, foot, col, y=None):
    if a <= 0: return
    w, h = (900, 280) if V else (700, 270); x, y = panel(fr, w, h, a, col, title, note, y); blit(fr, text_spr(val, 'osw', 132, (255, 255, 255), 700), x + 26, y + 58, a); blit(fr, text_spr(foot, 'mono', 22, (205, 210, 220), 500), x + 28, y + h - 42, a)


def mid_title(fr, l1, l2, a):
    if a <= 0: return
    if V: return big_title(fr, l1, l2, a, 485)
    blit(fr, text_spr(l1, 'osw', 104, (255, 255, 255), 700, stroke=4), W // 2, 170, a, 'ct'); blit(fr, text_spr(l2, 'osw', 80, (235, 64, 52), 700, stroke=4), W // 2, 298, a, 'ct')


POLL = [('1', 'THE MAN WITH THE MONEY', 'He has flown away', (230, 190, 110)), ('2', 'THE GENERAL', 'He is looking for it', (150, 170, 110)), ('3', 'SOMEBODY ELSE', 'We have not met them yet', (235, 110, 90))]
LINE_ = [('n9', '09:00', 'BRUSSELS CALLS', 'ONE DOOR', EUC), ('n10', '09:20', 'WASHINGTON', 'HELICOPTERS', (240, 170, 70)), ('n11', '09:30', 'BEIJING', '"NO"', (235, 110, 90)), ('n12', '10:00', 'THE GENERAL', '"NOTHING"', (150, 170, 110)), ('n13b', '10:01', 'ALL THREE', 'TOGETHER', (110, 220, 140))]


def hours(fr, t, a, y=None):
    """the crisis line, hour by hour"""
    if a <= 0: return
    w, h = (940, 398) if V else (740, 440); x, y = panel(fr, w, h, a, VBLUE, 'CRISIS LINE', '24 JUNE 2036', y); dy = 62 if V else 70
    for i, (k, hm, who, what, col) in enumerate(LINE_):
        b = fade_in(t, S(k) + (.2 if k != 'n13b' else 1.6), .3) * a; yy = y + 76 + dy * i; rect(fr, x + 20, yy, x + w - 20, yy + dy - 10, (24, 30, 44), .9 * a)
        if b <= 0: continue
        rect(fr, x + 20, yy, x + 28, yy + dy - 10, col, b); blit(fr, text_spr(hm, 'mono', 26, (200, 206, 216), 500), x + 44, yy + 11, b); blit(fr, text_spr(who, 'osw', 32, (255, 255, 255), 700), x + 150, yy + 5, b); blit(fr, text_spr(what, 'osw', 32, col, 700), x + w - 40, yy + 5, b, 'rt')


def overlays(fr, t, sid, c):
    global RADIO_TAG
    wall = any(S(ids[0]) - 0.35 <= t <= E(ids[-1]) + 0.35 for ids in GRIDS.values()); yb = 540 if V else 330; ya = 485 if V else 190; yt = 485 if V else 150; yc = 485 if V else 150; ym = 485 if V else 108
    bt = lambda l1, l2, t0, t1, y=None: big_title(fr, l1, l2, _win(t, t0, t1), y or yb)
    if sid == 'open':
        if not V: bt('AN OPEN TRAIN', 'NOBODY AT THE DOOR', W_('c0a', 'open', .5) - .2, W_('c0a', 'Inside', .70) - .3, 120)
        (not V) and bt('11 BOXES', 'THE LIST SAYS 12', W_('c0b', 'twelve', .9) - .6, S('c0c') - .15, 485 if V else 120); bt('TONIGHT', 'SOMEBODY HAS A BOMB', S('c0c') + .8, S('c0d') - .15, 485 if V else 120)
    if sid == 'morse': bt('THE GENERAL', 'HAS MOSCOW', S('n1') + .8, W_('n1', 'every', .55) - .1, None if not V else 500); bt('ONE TRAIN', 'IS SILENT', W_('n1', 'Only', .78), S('n2') - .05, None if not V else 500)
    if sid == 'leave': bt('40 SOLDIERS', 'GO HOME', T_LEAVE + .3, W_('n2', 'president', .55), yt); bt('NO PRESIDENT', 'NO MONEY', W_('n2', 'president', .55) + .1, S('n3') - .05, yt)
    if sid == 'phone16': bt('3 YEARS', 'OF LISTENING', W_('n3', 'three', .62) - .2, S('lv1') - .3, yt)
    if sid == 'border': bt('WHO GETS THERE', 'FIRST?', W_('n4', 'whoever', .5) - .1, S('ch2') - .05, None if not V else 500)
    if sid == 'yard': bt('MURMANSK 1993', 'A HOLE IN THE FENCE', W_('n5', 'shipyard', .45) - .2, T_SAW - .05, yt)
    if sid == 'yard2' and t < S('n7'): bt('4.5 KILOS', 'OF URANIUM', T_OUT + .2, T_GAR - .05, yt)
    if sid == 'yard2' and t > S('n7') - .2: bt('ONE MISTAKE', 'THE OPEN DOOR', W_('n7', 'close', .25) - .2, W_('n7', 'Without', .5), yt); bt('OR 10 YEARS', 'OF SILENCE', W_('n7', 'ten', .9) - 1.4, S('n8') - .15, yt)
    if sid == 'garage' and t > S('n8') - .2: bt('"POTATOES WERE', 'GUARDED BETTER"', W_('n8', 'potatoes', .2) - .1, W_('n8', 'six', .5) - .1, yt); bt('6 MONTHS', 'IN A GARAGE', W_('n8', 'six', .5), S('n8b') - .05, yt)
    if sid == 'rule' and not V: bt('THE END OF THE WORLD', 'NEEDS ONE BAD PADLOCK', W_('n8b', 'needs', .7) - .2, S('ch3') - .05, 100)
    if sid == 'line':
        hours(fr, t, _win(t, S('n9') + 1.2, S('ch4') - .05), 470 if V else 262)
        a = _win(t, S('n12') + 1.6, S('ru1') - .3)
        if a > 0 and not V: q = min(9, max(0, (t - W_('n12', 'answers', .7) + .3) / max(.5, S('ru1') - .3 - W_('n12', 'answers', .7)) * 9)); blit(fr, text_spr(f'{q:.0f} SECONDS', 'osw', 74, (235, 64, 52), 700, stroke=4), 60, 760, a)
        a = _win(t, S('n13') + .2, S('n13b') - .1); (not V) and a > 0 and (blit(fr, text_spr('NOBODY HAD ASKED', 'osw', 84, (255, 255, 255), 700, stroke=4), 60, 700, a), blit(fr, text_spr('IF SOMETHING WAS MISSING', 'osw', 62, (235, 64, 52), 700, stroke=4), 60, 806, a))
    if sid == 'why': bt('NOT AN ARMY', 'ONE PERSON', W_('n14', 'army', .6) - .2, S('n15') - .05, None if not V else 500)
    if sid == 'pm' and t < S('n16'): bt('THE LAW SAYS:', 'PRIME MINISTER', W_('n15', 'law', .2), W_('n15', 'phone', .7) - .1, ya); bt('NO PHONE', 'NO POWER', W_('n15', 'phone', .7), S('n16') - .05, ya)
    if sid == 'pm' and t > S('n18') - .3: bt('ONE MINUTE', 'ONE SENTENCE', W_('n18', 'one', .55) - .1, S('pm1') - .3, 100 if not V else 485); bt('HIS FIRST ORDER', 'NOBODY HEARS IT', S('n19') + .3, S('ch5') - .05, 100 if not V else 485)
    if sid == 'gate': bt('SONYA', 'AND THE SOUP', W_('n16', 'Sonya', .3), S('n17') - .05, 100 if not V else 485)
    if sid == 'pot': bt('UNDER THE SOUP', 'A PHONE', W_('n17', 'under', .75), S('n18') - .05, 90 if not V else 485)
    if sid == 'old': bt('KAZAKHSTAN 1994', '600 KILOS OF URANIUM', W_('n20', 'factory', .45), W_('n20', 'Enough', .7) - .1, 100 if not V else 485); bt('ENOUGH FOR', 'ABOUT 20 BOMBS', W_('n20', 'Enough', .7), W_('n20', 'door', .88) - .4, 100 if not V else 485); bt('AND AN OLD', 'PADLOCK', W_('n20', 'door', .88), S('n21') - .05, 100 if not V else 485)
    if sid == 'kaz': bt('MAY WE?', '"NO OBJECTIONS"', W_('n21', 'president', .55), S('n22') - .05)
    if sid == 'barrels': bt('31 PEOPLE', '4 WEEKS, IN SECRET', S('n22') + .4, W_('n22', 'pack', .5), 100 if not V else 485); bt('12 HOURS', 'EVERY DAY', W_('n22', 'pack', .5) + .1, W_('n22', 'three', .72) - .5, 100 if not V else 485)
    if sid == 'planes': bt('3 PLANES', 'NOT ONE SHOT', W_('n22', 'three', .72), W_('n23', 'Because', .75) - .1, 700 if not V else 485); bt('SOMEBODY', 'ASKED FIRST', W_('n23', 'Because', .75), S('ch6') - .05, 700 if not V else 485)
    if sid == 'reach': bt('"CLOSE IT.', 'TAKE NOTHING."', W_('n24', 'close', .5) - .2, W_('n24', 'one', .7), None if not V else 500); bt('ONE MAN', 'KNOWS THIS TRAIN', W_('n24', 'one', .7) + .1, S('n25') - .05, None if not V else 500)
    if sid == 'give' and t < E('n25') - 2.3: bt('NO WEAPON', 'NO UNIFORM, NO FLAG', S('n25') + .3, W_('n25', 'soldier', .5), yt); bt('A LAMP', 'AND A PADLOCK', W_('n25', 'lamp', .68), E('n25') - 2.3, yt)
    if sid == 'ride': bt('UP AND DOWN', '30 KILOMETRES', W_('n26', 'push', .55), S('n27') - .05, 90 if not V else 485); bt('3 YEARS', 'HE ONLY HEARD IT', S('n27') + .4, S('n28') - .05, 90 if not V else 485)
    if sid == 'arrive': bt('03:00', 'THERE IS LIGHT', W_('n28', 'light', .8) - .2, S('ch7') - .05, yt)
    if not V and sid == 'inside': bt('HE COUNTS', '11 BOXES', T_COUNT[-1] + .1, W_('n29', 'list', .82) - .1, 90 if not V else 485); bt('THE LIST', 'SAYS 12', W_('n29', 'list', .82), S('n30') - .05, 90 if not V else 485)
    if not V and sid == 'kostya': bt('KOSTYA, 19', 'AND THE DOG', W_('n31', 'Kostya', .2), S('n32') - .05, 90 if not V else 485)
    if sid == 'truck': bt('4 MEN', '1 WHITE TRUCK', W_('n32', 'white', .2), W_('n32', 'order', .5), yt); bt('"GIVE ONE BOX', 'TO THESE MEN"', W_('n32', 'give', .65) - .1, S('n33') - .05, yt); bt('AN ORDER', 'IS AN ORDER', W_('n33', 'order', .6) - .1, S('n34') - .15, yt)
    if sid == 'dead2': (not V) and bt('DEAD', 'FOR 2 DAYS', W_('n34', 'dead', .6) - .1, S('n34b') - .15); (not V) and bt('HIS NAME', 'FOR A NUCLEAR BOMB', W_('n34b', 'Somebody', .4), S('ch8') - .05, 90 if not V else 485)
    if sid == 'minot': bt('NORTH DAKOTA 2007', 'THE WRONG MISSILES', W_('n35', 'air', .5), S('n36') - .05, 90 if not V else 485); bt('6 WARHEADS', 'NO SPECIAL GUARDS', T_SIX + 1.6, W_('n36', 'morning', .55) - .6, 90 if not V else 485)
    if sid == 'usa': bt('ACROSS AMERICA', 'AND NOBODY KNOWS', W_('n36', 'America', .85) - .6, S('n37') - .05)
    if sid == 'look': bt('9 MORE HOURS', 'ONE FLASHLIGHT', W_('n37', 'nine', .3) - .1, S('n38') - .05, 90 if not V else 485)
    if sid == 'gone': bt('36 HOURS', 'NOBODY MISSED THEM', W_('n38', 'six', .1), S('ch9') - .05, 90 if not V else 485)
    if sid == 'lock' and t < W_('n39', 'padlock', .55) - .3: bt('ONE PHOTO', 'OF THE ORDER', W_('n39', 'photo', .25) - .2, T_CLOSE + 1.2, yt)
    if sid == 'lock' and t > T_CLICK and not V: bt('€11', 'FOR 11 BOMBS', T_CLICK + .3, S('n40') - .05, 90 if not V else 485)
    if sid == 'run': bt('HE STAYS', 'WITH THE DOG', W_('n40', 'himself', .8) - .2, S('ko2') - .3, 130 if not V else 485)
    if sid == 'chase': bt('THEY SEARCH', 'THE FOREST', W_('n41', 'lights', .35) - .2, W_('n41', 'seven', .48) - .2, 130 if not V else 485); bt('07:00', 'HE IS BACK', W_('n41', 'seven', .48), W_('n41', 'open', .8) - .1, 130 if not V else 485); bt('FINGER', 'BY FINGER', W_('n41', 'open', .8), S('n42') - .05, 130 if not V else 485)
    if sid == 'search': bt('3 CITIES', '1 WHITE TRUCK', W_('n44', 'line', .4), S('n45') - .05, None if not V else 485); numbox(fr, t, _win(t, S('n45') + .4, S('n46') - .05), 'MISSING BOMBS?', 'REAL · 1997', '100 +', 'MOSCOW: NONSENSE. NEVER PROVED.', AMBER, 485 if V else None)
    if sid == 'south': bt('SOUTH', 'TO THE SEA', S('n47') + .5, S('n48') - .05)
    if sid == 'keys': k_ = _win(t, S('n48') + .1, S('n49') - .05); keyroom(fr, t, k_, (1e9,) * 3, (0, 0, 0), None); (not V) and bt('4 MINUTES', 'FOR A MISSILE', W_('n48', 'four', .25), W_('n48', 'not', .5)); (not V) and bt('NO FLAG', 'NO SENDER', W_('n48', 'flag', .65) - .2, S('n49') - .05)
    if sid == 'army': bt('THE WHOLE ARMY', 'GOES SOUTH', W_('n49', 'whole', .4), W_('n49', 'say', .85) - .3); bt('WHERE WILL', 'IT STOP?', W_('n49', 'say', .85) - .2, S('n50') - .1)
    if sid == 'poll':
        act = max([i for i, w in enumerate(['One:', 'Two:', 'Three:']) if t >= W_('n50', w, 0.40 + 0.2 * i)], default=-1); board(fr, t, 'WHO HAS THE BOMB?', POLL, S('n50') + 0.4, S('end') + (1.4 if PART else 0.1), act=act, accent=AMBER)
    for lid in ('open', 'lv1', 'us1', 'cn1', 'ru1', 'pm1', 'le1', 'ko1', 'ko2', 'ru2'): statement(fr, t, lid)
    if not wall: legend(fr, t, sid)
    tv_wall(fr, t)
    draw_hud(fr, t)
    if t >= S('end') + 0.3 and not PART: end_card(fr, t)
    draw_subs(fr, t)
    part_overlay(fr, t)


def legend(fr, t, sid):
    items = []
    if sid in ART: items = [('DRAWN SCENE · SIMULATION' if sid not in REALS else 'DRAWN SCENE · REAL HISTORY', AMBER)]
    if sid == 'line': items = [('CRISIS LINE', GOLD), ('FEDERATION', BLUE)]
    if sid == 'kaz': items = [('ROUTE SCHEMATIC', GOLD)]
    if sid == 'usa': items = [('6 WARHEADS, ROUTE SCHEMATIC', RED_)]
    if sid == 'morse': items = [('NUCLEAR BASES · PLACES SCHEMATIC', GREEN)]
    if sid == 'search': items = [('CAMERAS, SCHEMATIC', GOLD)]
    if sid == 'south': items = [('THE TRUCK, ROUTE SCHEMATIC', AMBER)]
    if sid == 'army': items = [('RUSSIAN ARMY', RED_), ('THE TRUCK', AMBER)]
    if sid == 'poll': items = [('FEDERATION', BLUE), ('RUSSIA', REDC)]
    if not items: return
    x, y = (44, 1470) if V else (30, 200 if sid not in ART else 1036)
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
    blit(fr, text_spr('NEXT · EPISODE 17', 'mono', 30, (240, 170, 70), 500), W // 2, y, a, 'ct')
    blit(fr, text_spr('RETURN TO THE BLACK SEA', 'osw', 84 if V else 120, (235, 64, 52), 700), W // 2, y + 40, a, 'ct')
    blit(fr, text_spr('WHO HAS THE BOMB?', 'osw', 54 if V else 50, (255, 255, 255), 600), W // 2, y + (250 if V else 220), a, 'ct')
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
        blit(fr, text_spr('EPISODE 16 · SEASON 4', 'mono', 34, (240, 170, 70), 500, track=4), W // 2, H // 2 - 190, a, 'ct')
        blit(fr, text_spr('EUROPA 2031', 'osw', int((170 if V else 190) * z), (255, 255, 255), 700, track=6), W // 2, H // 2 - 130, a, 'ct')
        for i, ln in enumerate(wrap('LOOSE NUKES', 'osw', 64, W - 120)):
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
    part_overlay(fr, t)      # a part may end on a chapter card
    return fr




# ------------------------------------------------------------------ TikTok parts (numbered 91–96)
PART_OFS = 90
PARTS = {
    1: (0.0, S('n4') - 0.25, 'HE COUNTS NUCLEAR BOMBS. ONE IS MISSING'),
    2: (S('n9') - 0.2, S('ch4') - 0.3, 'NOBODY ASKED IF A BOMB WAS MISSING'),
    3: (S('n24') - 0.2, S('ch7') - 0.3, 'ONE MAN, ONE LAMP, ONE 11-EURO PADLOCK'),
    4: (S('n29') - 0.2, S('ch8') - 0.3, 'A DEAD MAN GAVE AWAY A NUCLEAR BOMB'),
    5: (S('n39') - 0.2, S('ch10') - 0.3, 'HE CLOSED THE DOOR. NOW HE IS THE THIEF'),
    6: (S('n44') - 0.2, TOTAL, 'A NUCLEAR BOMB IN AN ICE CREAM TRUCK'),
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

