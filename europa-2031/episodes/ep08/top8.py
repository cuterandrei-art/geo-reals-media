
# ================================================================== EPISODE 8 · THE FRENCH ELECTION
import datetime
from data05 import Y05, POP


def fmt(n): return f"{int(round(n)):,}"

def W_(line, key, frac=0.5, nth=1):
    return word_at(line, key, frac, nth)


# not every quote is a government statement: rally, interview, debate, phone video
RADIO_TAG = 'STUDIO AUDIO'
for _i, _tag in dict(pr1='CAMPAIGN RALLY', cl1='LOCAL TV INTERVIEW', pr2='LIVE DEBATE', cl2='LIVE DEBATE', lt1='PHONE VIDEO', cl3='VICTORY SPEECH').items():
    LN[_i]['meta']['tag'] = _tag

T_POLL = [W_('n30', 'Fifty', 0.35, 1), W_('n30', 'Fifty', 0.6, 2), W_('n30', 'Fifty', 0.8, 3), W_('n36', 'fifty', 0.8)]
T_ASK = W_('n33', 'missile', 0.1)
T_VOICE = W_('n38', 'recording', 0.35)
T_FAKE = W_('n39', 'never', 0.05)
T_BOMBS = W_('n46', 'emails', 0.45)
T_OUT = W_('n48', 'table', 0.4)
T_29 = W_('n56', 'sixty', 0.35)
T_75 = W_('n57', 'Paris', 0.8)
T_WIN = S('n58')
T_READY = S('cl3')
T_STOP = W_('n64', 'stops', 0.4)
T_FAKES27 = W_('n67', 'prepare', 0.4)


def _hd(d, m, y=2032):
    """HUD date + days since the armistice (15 April 2031) + days until Poland is free of the treaty (20 May 2032)"""
    x = datetime.date(y, m, d)
    return dict(date=x.strftime('%d %b %Y').upper(), day=f'ARMISTICE + {(x - datetime.date(2031, 4, 15)).days} DAYS')


ESC = {0: 'PEACE', 1: 'TENSION', 2: 'CRISIS', 3: 'ULTIMATUM', 4: 'NUCLEAR ALERT', 5: 'NUCLEAR WAR'}
EVENTS = [
    (0.0, dict(_hd(2, 5), clock='19:58', dead=38000, ref=850000, nuc=3, war=0, esc=2), False),
    (S('ch1'), dict(_hd(29, 2), clock='19:00', ref=1050000), False),
    (S('ch2'), dict(_hd(2, 3), clock='09:00', ref=1050000), False),
    (S('n12'), dict(_hd(11, 3), clock='23:30', ref=1000000), True),
    (S('ch3'), dict(date='29 MAY 2005', day='REAL HISTORY', clock='', dead=0, ref=0, nuc=0, esc=0), False),
    (S('ch4'), dict(dead=38000, nuc=3, esc=2, **_hd(18, 4), clock='20:00', ref=900000), False),
    (S('n22'), dict(clock='20:41'), False),
    (S('ch5'), dict(_hd(21, 4), clock='11:00'), False),
    (S('n28'), dict(_hd(22, 4), clock='07:00'), False),
    (S('ch6'), dict(_hd(28, 4), clock='21:00'), False),
    (S('n33'), dict(clock='23:12'), False),
    (S('n36'), dict(_hd(29, 4), clock='08:00'), False),
    (S('ch7'), dict(_hd(30, 4), clock='23:35'), False),
    (S('n38'), dict(clock='23:36'), False),
    (S('n42'), dict(_hd(1, 5), clock='12:00'), False),
    (S('n44'), dict(_hd(2, 5), clock='07:30'), False),
    (S('ch8'), dict(_hd(2, 5), clock='08:00', ref=850000), False),
    (S('n46'), dict(clock='09:10'), False),
    (S('n49'), dict(clock='10:15'), False),
    (S('n50'), dict(clock='17:00'), False),
    (S('ch9'), dict(clock='20:00'), False),
    (S('n53'), dict(clock='21:10'), False),
    (W_('n53', 'ten', 0.7), dict(clock='22:00'), False),
    (S('n54'), dict(clock='22:45'), False),
    (S('n55'), dict(clock='23:40'), False),
    (S('n57'), dict(clock='23:52'), False),
    (S('ch10'), dict(_hd(2, 5), clock='23:59'), False),
    (S('n62'), dict(_hd(14, 5), clock='10:30', ref=800000, esc=1), False),
]

FOUNDERS = ['BEL', 'LUX', 'DEU', 'ITA', 'ESP', 'PRT', 'GRC', 'CYP', 'SVN', 'HRV', 'BGR', 'ROU', 'POL', 'LTU', 'LVA', 'EST', 'FIN', 'SWE']
EU27 = {'BEL': (4.35, 50.85), 'LUX': (6.13, 49.61), 'DEU': (13.4, 52.52), 'ITA': (12.5, 41.9), 'ESP': (-3.7, 40.42), 'PRT': (-9.14, 38.72), 'GRC': (23.73, 37.98),
        'CYP': (33.38, 35.17), 'SVN': (14.51, 46.06), 'HRV': (15.98, 45.81), 'BGR': (23.32, 42.70), 'ROU': (26.10, 44.43), 'POL': (21.01, 52.23), 'LTU': (25.28, 54.69),
        'LVA': (24.11, 56.95), 'EST': (24.75, 59.44), 'FIN': (24.94, 60.17), 'SWE': (18.07, 59.33), 'FRA': (2.35, 48.86), 'NLD': (4.9, 52.37), 'IRL': (-6.26, 53.35),
        'AUT': (16.37, 48.21), 'MLT': (14.51, 35.90), 'DNK': (12.57, 55.68), 'CZE': (14.42, 50.09), 'SVK': (17.11, 48.15), 'HUN': (19.04, 47.50)}


def status_pill(fr, t, s):
    sc = next((o for o in SCENES if o['t0'] <= t < o['t1']), None)
    if sc is None or sc.get('card'): return
    sid = sc['id']
    amber, red, green = ((20, 10, 0), (240, 170, 70)), ((255, 255, 255), (150, 20, 20)), ((255, 255, 255), (20, 100, 55))
    txt = None
    def pol(n): return f'POLAND IS FREE TO BUILD A BOMB IN {n} DAYS'
    if sid == 'open' and t > S('c0a'):
        left = max(0, 120 * (1 - (t - S('c0a')) / (S('title') - S('c0a'))))
        txt, (fg, bg) = f'RESULT IN {int(left) // 60:02d}:{int(left) % 60:02d}', red
    elif sid == 'europe' and t >= S('n6'): txt, (fg, bg) = pol(81), amber
    elif sid == 'signs' and t >= S('n12'): txt, (fg, bg) = pol(70), amber
    elif sid == 'round1' and t >= S('n23'): txt, (fg, bg) = pol(32), amber
    elif sid == 'warsaw' and t >= S('n27'): txt, (fg, bg) = pol(29), amber
    elif sid == 'debate' and t >= S('n36'): txt, (fg, bg) = pol(21), amber
    elif sid == 'voice':
        if t < S('n40'):
            m = 24 * 60 * (1 - (t - S('n37')) / (S('n40') - S('n37')) * 0.9)
            txt, (fg, bg) = f'CAMPAIGN ENDS IN {int(m) // 60:02d}:{int(m) % 60:02d}', red
    elif sid == 'vilnius': txt, (fg, bg) = 'FRANCE · CAMPAIGN SILENCE', red
    elif sid in ('sunday', 'lille'): txt, (fg, bg) = pol(18), amber
    elif sid in ('count', 'final') and t >= S('n52') and t < T_WIN: txt, (fg, bg) = 'NO WINNER YET', red
    elif sid in ('count', 'final') and t >= T_WIN: txt, (fg, bg) = 'CLAIRE ELECTED PRESIDENT', ((255, 255, 255), (30, 75, 170))
    elif sid == 'union' and t < S('n66'):
        txt, (fg, bg) = (pol(6), amber) if t < T_STOP else ('POLAND · CLOCK STOPPED AT 6 DAYS', green)
    if not txt: return
    x, y = (W // 2, 455) if V else (W - 30, 166)
    pill(fr, txt, x, y, 26 if V else 22, fg, bg, 1, 'cm' if V else 'rm')

