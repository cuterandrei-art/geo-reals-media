# ================================================================== EPISODE 17 · RETURN TO THE BLACK SEA
import datetime


def fmt(n): return f"{int(round(n)):,}"

def W_(line, key, frac=0.5, nth=1):
    return word_at(line, key, frac, nth)


RADIO_TAG = 'ON AIR'
for _i, _tag in dict(open='IN THE FIELD', ru1='ON TELEVISION', fr1='21 VOTES', pl1='AFTER THE BATTLE', ko1='ON THE RADIO', ne1='IN THE FIELD', ru2='ON THE PHONE').items():
    LN[_i]['meta']['tag'] = _tag

GREY, GREEN, AMBER = (110, 118, 132), (110, 220, 140), (240, 170, 70)
VBLUE, RED_, GOLD = (70, 135, 255), (235, 64, 52), (255, 205, 90)
EUC, ICE, WHT = (120, 170, 255), (190, 220, 245), (232, 238, 246)
CAP = {'BEL': (4.35, 50.85), 'LUX': (6.13, 49.61), 'DEU': (13.4, 52.52), 'ITA': (12.5, 41.9), 'ESP': (-3.7, 40.42), 'PRT': (-9.14, 38.72), 'GRC': (23.73, 37.98),
       'CYP': (33.38, 35.17), 'SVN': (14.51, 46.06), 'HRV': (15.98, 45.81), 'BGR': (23.32, 42.70), 'ROU': (26.10, 44.43), 'POL': (21.01, 52.23), 'LTU': (25.28, 54.69),
       'LVA': (24.11, 56.95), 'EST': (24.75, 59.44), 'FIN': (24.94, 60.17), 'SWE': (18.07, 59.33), 'FRA': (2.35, 48.86), 'HUN': (19.04, 47.50), 'MDA': (28.86, 47.01)}
FED = set(CAP); assert len(FED) == 21

# moments shared with make_audio.py
T_PIC = W_('n2', 'picture', .45) - .2
T_COP = W_('n4', 'gives', .62) - .4
T_WANT = W_('n5', 'reason', .92) - .5
T_PEN = W_('n7', 'red', .35) - .3
T_THICK = W_('n7', 'thick', .55) - .2
T_TANKS = W_('n8', 'tanks', .55) - .2
T_CROSS = W_('n9', 'Red', .22) - .2
T_FLIP = W_('n10', 'Ninety', .68) - .5
T_HIT = W_('n11', 'missiles', .12) - .2
T_PLANES = W_('n11', 'grey', .38) - .4
T_NINE = W_('n11', 'nine', .88) - .3
T_DARK = W_('n12', 'lights', .15) - .1
T_WASHI = W_('n13', 'says', .55) - .3
T_NIGHT = W_('n16', 'night', .52) - .5
T_SWARM = S('n20') + 1.6
T_BRID = W_('n20', 'bridge', .52) - .6
T_OLD = W_('n21', 'open', .38) - .3
T_CLK = W_('n21', 'click', .82) - .2
T_DANCE = W_('n22', 'dance', .72) - .8
T_LID = W_('n26', 'lid', .3) - .2
T_EMPTY = W_('n26', 'empty', .9) - .3
T_TRACK = W_('n27', 'tracks', .4) - .4
T_CUP = W_('n29', 'drops', .10) - .1
T_ONLY = W_('n29', 'leaves', .82) - .7
T_DROP = S('n31') - .2
T_BOMB = W_('n31', 'explodes', .38) - .2
T_WALL = W_('n32', 'black', .55) - .3
T_FWD = W_('n32', 'Forward', .97) - .3
T_SIGN = W_('n33', 'sign', .72) - .3
T_SAT = W_('n35', 'satellite', .45) - .3
T_HAN = W_('n35', "Hanna", .72) - .4
T_IDEA = W_('n36', 'hole', .55) - .6
T_MUS = W_('n38', 'turns', .85) - .4
T_LASTC = W_('n40', 'last', .52) - .3
T_TURN = W_('n41', 'turns', .78) - .3
T_STOP = E('n43') - .15
T_WHITE = E('n44') + .75
T_WM = W_('n45', 'white', .58) - .3
T_PHONE = W_('n46', 'phone', .55) - .2
T_SONG2 = W_('n47', 'slowly', .66) - .2
T_NOTH = W_('n48', 'Hanna', .60) - .3
T_871 = W_('n49', 'Eight', .62) - .2
T_KEYS = W_('n50', 'keys', .62) - .5
T_LIFT = W_('n52', 'Mihai', .48) - .8


def _hd(d, m, y=2036):
    x = datetime.date(y, m, d)
    return dict(date=x.strftime('%d %b %Y').upper(), day=f'ARMISTICE + {(x - datetime.date(2031, 4, 15)).days} DAYS')


ESC = {0: 'PEACE', 1: 'TENSION', 2: 'CRISIS', 3: 'ULTIMATUM', 4: 'NUCLEAR ALERT', 5: 'NUCLEAR WAR', 6: 'COLD WAR'}
RH = dict(day='REAL HISTORY', clock='', dead=0, ref=0, nuc=0)
SIMD = dict(dead=38274, ref=210000, nuc=7)
EVENTS = [
    (0.0, dict(SIMD, **_hd(30, 6), clock='02:32', war=0, esc=4), False),
    (W_('c0b', 'Because', .6), dict(clock='02:33', esc=4), False),
    (S('ch1'), dict(_hd(26, 6), clock='18:00', esc=3), False),
    (S('n2'), dict(clock='20:00'), False),
    (S('n3'), dict(clock='20:10'), False),
    (S('n4'), dict(clock='21:30'), False),
    (S('n5'), dict(clock='23:00', esc=4), False),
    (S('ch2'), dict(RH, date='26 JUN 1940', esc=3), False),
    (S('n9'), dict(date='28 JUN 1940', esc=4), False),
    (S('ch3'), dict(SIMD, **_hd(28, 6), clock='00:00', esc=4), False),
    (S('n11'), dict(clock='03:50', war=2), True),
    (T_PLANES, dict(clock='04:00', dead=38690, ref=260000), False),
    (S('n12'), dict(clock='04:10'), False),
    (S('n13'), dict(clock='04:15'), False),
    (E('n14') - .6, dict(clock='04:47', war=22), False),
    (S('ch4'), dict(RH, date='1992', esc=2, war=0), False),
    (S('n17'), dict(date='21 JUL 1992', esc=0), False),
    (W_('n17', 'counts', .55), dict(date='2026', esc=1), False),
    (S('ch5'), dict(SIMD, **_hd(28, 6), clock='05:00', war=22, esc=4, dead=38690, ref=260000), False),
    (S('n19'), dict(clock='05:10'), False),
    (S('n20'), dict(clock='05:40'), False),
    (T_BRID, dict(clock='11:50', dead=39420, ref=330000), False),
    (S('n21'), dict(clock='18:00'), False),
    (S('n22'), dict(_hd(29, 6), clock='03:00', dead=40120, ref=350000, esc=2, war=0), False),
    (S('n23'), dict(clock='21:00', esc=3), False),
    (S('ch6'), dict(clock='22:30', esc=3), False),
    (T_EMPTY, dict(esc=4), False),
    (S('ko1'), dict(clock='22:31', esc=4), True),
    (S('ch7'), dict(RH, date='14 SEP 1954', esc=1), False),
    (S('ch8'), dict(SIMD, **_hd(30, 6), clock='02:20', esc=4, dead=40120, ref=350000, war=0), False),
    (S('n36'), dict(clock='02:24'), False),
    (S('ne1'), dict(clock='02:30'), False),
    (S('n39'), dict(clock='02:35'), False),
    (S('ch9'), dict(clock='03:00'), False),
    (S('n41'), dict(clock='03:03'), False),
    (S('n42'), dict(clock='03:07'), False),
    (S('n43'), dict(clock='03:11'), False),
    (S('n44'), dict(clock='03:12'), False),
    (T_WHITE, dict(clock='03:12', nuc=8, esc=5, war=22), True),
    (S('n46'), dict(clock='03:15', dead=40991, ref=600000), False),
    (S('ch10'), dict(clock='04:00', dead=40991, ref=600000), False),
    (S('n50'), dict(clock='04:10'), False),
    (S('n52'), dict(clock='05:00'), False),
    (S('n54'), dict(clock='05:12', esc=5), False),
]
PILLS = {'south': ('1 BOMB IS MISSING', 'r'), 'tvpic': ('THE GENERAL', 'r'), 'sell': ('NELU, 63', 'b'), 'cops': ('NO BOMB, 3 FLAVOURS', 'b'), 'reason': ('24 HOURS', 'r'), 'bess': ('REAL HISTORY', 'g'), 'pencil': ('REAL HISTORY', 'g'), 'herta': ('REAL HISTORY', 'g'), 'bess2': ('REAL HISTORY', 'g'), 'cal': ('THE SAME DATE', 'a'), 'attack': ('MOLDOVA IS ATTACKED', 'r'), 'plat': ('THE BLACK SEA', 'r'), 'call': ('NOBODY IS COMING', 'a'), 'vote21': ('EUROPE DECIDES ALONE', 'b'),
         'dn92': ('REAL HISTORY', 'g'), 'party': ('REAL HISTORY', 'g'), 'depot': ('REAL HISTORY', 'g'), 'river': ('9,000 AGAINST 4,000', 'r'), 'radar1': ('11 LANGUAGES', 'b'), 'swarm': ('6,000 DRONES', 'b'), 'bridges': ('6,000 DRONES', 'b'), 'strip': ('9,000 ARE ALONE', 'a'), 'dud': ('OLD AMMUNITION', 'a'), 'dance': ('22 HOURS', 'b'), 'hanna': ('COLONEL HANNA', 'b'), 'guard': ('KOSTYA, 19', 'a'), 'lid': ('NUMBER 4', 'a'), 'empty': ('NUMBER 4', 'a'), 'tracks': ('A MISSILE', 'r'), 'radio': ('ONE MINUTE', 'r'), 'cup': ('LATVIA, 22:31', 'b'), 'tracks2': ('ONE REASON', 'r'),
         'steppe': ('REAL HISTORY', 'g'), 'melon': ('REAL HISTORY', 'g'), 'rule': ('REAL HISTORY', 'g'), 'sleep': ('4,000 ARE ASLEEP', 'a'), 'rise': ('CRIMEA', 'r'), 'range': ('ONE MISSILE', 'r'), 'idea': ('NO BUNKER', 'a'), 'cellar': ('A REAL PLACE', 'g'), 'how': ('4 KILOMETRES', 'a'), 'run': ('FOLLOW THE MUSIC', 'b'), 'gate': ('FOLLOW THE MUSIC', 'b'), 'inside': ('3,000 ARE INSIDE', 'b'), 'radar2': ('THE LAST COMPANY', 'r'), 'back': ('ROOM FOR 11', 'a'), 'listen': ('AT THE DOOR', 'a'), 'load': ('03:11', 'r'), 'crane': ('CONSTANȚA', 'r'), 'tvgen': ('ON TELEVISION', 'r'), 'phone': ('ON THE PHONE', 'r'), 'grey': ('04:00', 'a'), 'ditch': ('04:00', 'a'), 'twelve': ('ONE IS MISSING', 'r'), 'dots': ('BECAUSE OF A SONG', 'b'), 'sea2': ('THE SAME HOUR', 'r'), 'keys': ('KEY ROOM · LUXEMBOURG', 'b'), 'lift': ('PORT OF CONSTANȚA', 'a'), 'gone': ('PORT OF CONSTANȚA', 'r'), 'poll': ('6 HOURS', 'r')}


def status_pill(fr, t, s):
    sc = next((o for o in SCENES if o['t0'] <= t < o['t1']), None)
    if sc is None or sc.get('card'): return
    if V and any(S(g[0]) - 0.35 <= t <= E(g[-1]) + 0.35 for g in GRIDS.values()): return
    sid = sc['id']; COL = dict(a=((20, 10, 0), (240, 170, 70)), r=((255, 255, 255), (150, 20, 20)), g=((255, 255, 255), (20, 100, 55)), b=((255, 255, 255), (30, 75, 170)))
    q = PILLS.get(sid)
    if sid == 'open': q = ('A NUCLEAR BOMB IS COMING', 'r') if t > W_('c0b', 'Because', .6) else ('MOLDOVA, AT NIGHT', 'a')
    elif sid == 'empty' and t > T_EMPTY: q = ('EMPTY', 'r')
    elif sid == 'attack' and t > T_NINE: q = ('9,000 RUSSIANS', 'r')
    elif sid == 'vote21' and t > E('n14') - 1.2: q = ('21 YES', 'b')
    elif sid == 'white': q = None
    elif sid == 'how' and t > T_MUS: q = ('FOLLOW THE MUSIC', 'b')
    if not q: return
    fg, bg = COL[q[1]]; x, y = (W // 2, 455) if V else (W - 30, 166)
    pill(fr, q[0], x, y, 26 if V else 22, fg, bg, 1, 'cm' if V else 'rm')
