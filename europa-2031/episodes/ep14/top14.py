# ================================================================== EPISODE 14 · THE FIRST EXIT
import datetime


def fmt(n): return f"{int(round(n)):,}"

def W_(line, key, frac=0.5, nth=1):
    return word_at(line, key, frac, nth)


RADIO_TAG = 'ON AIR'
for _i, _tag in dict(hu1='ON TELEVISION', gm1='AT HOME', es1='ON THE BRIDGE', le1='ON THE BRIDGE', ru1='OFFICIAL STATEMENT', gm2='ON THE BRIDGE').items():
    LN[_i]['meta']['tag'] = _tag
CH_COL.update({'BUDAPEST MA': (60, 120, 90)})

GREY, GREEN, AMBER = (110, 118, 132), (110, 220, 140), (240, 170, 70)
VBLUE, RED_, GOLD = (70, 135, 255), (235, 64, 52), (255, 205, 90)
EUC, ICE, WHT = (120, 170, 255), (190, 220, 245), (232, 238, 246)
STAY, LEAV = (90, 150, 255), (255, 176, 60)                                   # stay = federal blue, leave = amber
CAP = {'BEL': (4.35, 50.85), 'LUX': (6.13, 49.61), 'DEU': (13.4, 52.52), 'ITA': (12.5, 41.9), 'ESP': (-3.7, 40.42), 'PRT': (-9.14, 38.72), 'GRC': (23.73, 37.98),
       'CYP': (33.38, 35.17), 'SVN': (14.51, 46.06), 'HRV': (15.98, 45.81), 'BGR': (23.32, 42.70), 'ROU': (26.10, 44.43), 'POL': (21.01, 52.23), 'LTU': (25.28, 54.69),
       'LVA': (24.11, 56.95), 'EST': (24.75, 59.44), 'FIN': (24.94, 60.17), 'SWE': (18.07, 59.33), 'FRA': (2.35, 48.86), 'HUN': (19.04, 47.50), 'MDA': (28.86, 47.01)}
FED = set(CAP); assert len(FED) == 21
SEVN = ('ESP', 'PRT', 'ITA', 'GRC', 'CYP', 'BGR', 'HUN')                      # the seven that said no in E13 (invented; Hungary is always the last one)

# moments shared with make_audio.py
T_PILL = W_('n3', 'puts', 0.70)
T_LET = W_('n8', 'will', 0.62)
T_MSG = W_('n29', 'Then', 0.32)
T_STOP = W_('n30', 'stop', 0.93)
T_OPENT = W_('n33', 'opens', 0.70) + 0.4
T_LAST = W_('n43', 'Leave', 0.28)
T_ENV = W_('n45', 'opens', 0.90)
T_CARD = W_('n46', 'card', 0.62)
T_MID = W_('n49', 'midnight', 0.12)
T_BOAT = W_('n51', 'boat', 0.72)
T_GM = W_('n53', 'slowly', 0.70)
T_BALLET = W_('n54', 'ballet', 0.80)


def _hd(d, m, y=2036):
    x = datetime.date(y, m, d)
    return dict(date=x.strftime('%d %b %Y').upper(), day=f'ARMISTICE + {(x - datetime.date(2031, 4, 15)).days} DAYS')


ESC = {0: 'PEACE', 1: 'TENSION', 2: 'CRISIS', 3: 'ULTIMATUM', 4: 'NUCLEAR ALERT', 5: 'NUCLEAR WAR', 6: 'COLD WAR'}
RH = dict(day='REAL HISTORY', clock='', dead=0, ref=0, nuc=0)
SIMD = dict(dead=38134, ref=210000, nuc=7)
EVENTS = [
    (0.0, dict(SIMD, **_hd(15, 6), clock='23:58', war=0, esc=2), False),
    (S('ch1'), dict(_hd(28, 1), clock='10:00', esc=4), False),
    (S('n3'), dict(clock='20:00', esc=3), False),
    (S('ch2'), dict(RH, date='8 APR 1933', esc=0), False),
    (S('n7'), dict(date='DEC 1934'), False),
    (S('n8'), dict(date='1935'), False),
    (S('n9'), dict(date='1935 – TODAY'), False),
    (S('ch3'), dict(SIMD, **_hd(11, 2), clock='15:20', esc=2), False),
    (S('n12'), dict(RH, date='DEC 1991', esc=1), False),
    (S('n13'), dict(date='5 DEC 1994', esc=0), False),
    (S('n15'), dict(SIMD, **_hd(11, 2), clock='15:20', esc=2), False),
    (S('ch4'), dict(_hd(14, 4), clock='19:10', esc=1), False),
    (S('n19'), dict(clock='21:40'), False),
    (S('ch5'), dict(RH, date='20 OCT 2024', day='REAL EVENTS', esc=1), False),
    (S('n25'), dict(date='MAR 2026'), False),
    (S('ch6'), dict(SIMD, **_hd(11, 6), clock='01:40', esc=2), False),
    (T_MSG, dict(clock='01:51', esc=3), True),
    (S('n30'), dict(clock='02:20'), False),
    (S('es1') - 0.3, dict(clock='02:31'), False),
    (S('n33'), dict(clock='03:11'), False),
    (S('n34') + 6.0, dict(clock='07:30', esc=2), False),
    (S('ch7'), dict(RH, date='30 OCT 1995', esc=0), False),
    (S('n38'), dict(date='29 JUN 2000'), False),
    (S('n39'), dict(date='19 OCT 2026', day='REAL EVENTS'), False),
    (S('ch8'), dict(SIMD, **_hd(15, 6), clock='14:00', esc=1), False),
    (S('n42'), dict(clock='21:00'), False),
    (W_('n42', 'ten', 0.45), dict(clock='22:00'), False),
    (W_('n42', 'eleven', 0.80), dict(clock='23:00'), False),
    (S('n43'), dict(clock='23:41', esc=2), False),
    (S('ch9'), dict(clock='23:58', esc=2), False),
    (T_MID, dict(_hd(16, 6), clock='00:00', esc=3), True),
    (S('ru1') - 0.3, dict(clock='00:30'), False),
    (S('ch10'), dict(_hd(22, 6), clock='11:00', esc=3), False),
    (S('n52'), dict(clock='20:15'), False),
    (S('n54'), dict(clock='21:00'), False),
    (S('n56'), dict(clock='21:20', esc=3), False),
]
PILLS = {'open': ('ONE ENVELOPE LEFT', 'r'), 'seven': ('SEVEN SAID NO', 'a'), 'ride': ('IODINE FOR EVERY SCHOOL', 'a'), 'pill': ('PRIME MINISTER · FICTIONAL', 'a'), 'article': ('ARTICLE 40', 'b'),
         'waus': ('REAL HISTORY', 'g'), 'voyage': ('REAL HISTORY', 'g'), 'base': ('4 BOMBS', 'r'), 'ukr94': ('REAL HISTORY', 'g'), 'night': ('40 ENVELOPES A NIGHT', 'a'), 'doors': ('"CONCERT TICKETS"', 'a'), 'kitchen': ('LEAVE AND STAY', 'b'),
         'moldova': ('REAL EVENTS', 'g'), 'mbox': ('REAL EVENTS', 'g'), 'mcount': ('REAL EVENTS', 'g'), 'quebec': ('REAL HISTORY', 'g'), 'clear': ('REAL HISTORY', 'g'), 'alberta': ('REAL EVENTS', 'g'), 'day': ('VOTING DAY', 'b'),
         'moscow': ('MOSCOW DENIES IT', 'r'), 'boat': ('THE COURT SAYS STOP', 'b'), 'river2': ('ONE COUNTRY, TWO TRUTHS', 'r'), 'poll': ('IS HUNGARY OUT?', 'r'), 'next': ('BACK TO THE SIMULATION', 'a')}


def status_pill(fr, t, s):
    sc = next((o for o in SCENES if o['t0'] <= t < o['t1']), None)
    if sc is None or sc.get('card'): return
    if V and any(S(g[0]) - 0.35 <= t <= E(g[-1]) + 0.35 for g in GRIDS.values()): return
    sid = sc['id']; COL = dict(a=((20, 10, 0), (240, 170, 70)), r=((255, 255, 255), (150, 20, 20)), g=((255, 255, 255), (20, 100, 55)), b=((255, 255, 255), (30, 75, 170)))
    q = PILLS.get(sid)
    if sid == 'bud94': q = ('REAL HISTORY', 'g') if t < S('n15') else ('4 BOMBS', 'r')
    elif sid == 'convoy': q = ('EVERYBODY KNOWS', 'r') if t > T_MSG else ('SECRET', 'a')
    elif sid == 'bridge': q = ('ALL EMPTY', 'a') if t > S('le1') else ('12 TRUCKS · 9,000 PEOPLE', 'r') if t > T_STOP else ('DO NOT STOP', 'r')
    elif sid == 'count': q = ('LEAVE WINS BY 3,412', 'r') if t > T_LAST + 3 else ('COUNTING', 'a')
    elif sid == 'river': q = ('LEAVE WINS BY 3,412', 'r')
    elif sid == 'stairs': q = ('NOT A TICKET', 'r') if t > S('n46') else ('ONE ENVELOPE LEFT', 'a')
    elif sid == 'photos': q = ('IT BOUGHT THE DOUBT', 'r') if t > W_('n50', 'doubt', 0.7) else ('MIDNIGHT', 'r')
    elif sid == 'swans': q = ('REAL HISTORY: 1982 · 1984 · 1985', 'g') if t > S('n55') else ('MOSCOW IS SILENT', 'r')
    if not q: return
    fg, bg = COL[q[1]]; x, y = (W // 2, 455) if V else (W - 30, 166)
    pill(fr, q[0], x, y, 26 if V else 22, fg, bg, 1, 'cm' if V else 'rm')
