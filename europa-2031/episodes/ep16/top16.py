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
