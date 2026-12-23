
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
