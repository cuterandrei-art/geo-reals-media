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
