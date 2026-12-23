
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
    x, y = (W // 2, 455) if V else (W - 30, 150)
    pill(fr, txt, x, y, 26 if V else 22, fg, bg, 1, 'cm' if V else 'rm')


