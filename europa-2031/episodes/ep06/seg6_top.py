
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
