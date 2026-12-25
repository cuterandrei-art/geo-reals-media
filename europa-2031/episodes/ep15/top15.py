# ================================================================== EPISODE 15 · THE KREMLIN CLOCK
import datetime


def fmt(n): return f"{int(round(n)):,}"

def W_(line, key, frac=0.5, nth=1):
    return word_at(line, key, frac, nth)


RADIO_TAG = 'ON AIR'
for _i, _tag in dict(open='THE CLOCK TOWER', ru1='UNDER THE KREMLIN', ca1='ON THE RED PHONE', ca2='ON THE RED PHONE', ca3='ON THE RED PHONE', so1='THE CLOCK TOWER', pv2='THE CLOCK TOWER', so2='ON THE STAIRS', ru2='ON TELEVISION', lv1='THE BORDER, LATVIA').items():
    LN[_i]['meta']['tag'] = _tag

GREY, GREEN, AMBER = (110, 118, 132), (110, 220, 140), (240, 170, 70)
VBLUE, RED_, GOLD = (70, 135, 255), (235, 64, 52), (255, 205, 90)
EUC, ICE, WHT = (120, 170, 255), (190, 220, 245), (232, 238, 246)
CAP = {'BEL': (4.35, 50.85), 'LUX': (6.13, 49.61), 'DEU': (13.4, 52.52), 'ITA': (12.5, 41.9), 'ESP': (-3.7, 40.42), 'PRT': (-9.14, 38.72), 'GRC': (23.73, 37.98),
       'CYP': (33.38, 35.17), 'SVN': (14.51, 46.06), 'HRV': (15.98, 45.81), 'BGR': (23.32, 42.70), 'ROU': (26.10, 44.43), 'POL': (21.01, 52.23), 'LTU': (25.28, 54.69),
       'LVA': (24.11, 56.95), 'EST': (24.75, 59.44), 'FIN': (24.94, 60.17), 'SWE': (18.07, 59.33), 'FRA': (2.35, 48.86), 'HUN': (19.04, 47.50), 'MDA': (28.86, 47.01)}
FED = set(CAP); assert len(FED) == 21

# moments shared with make_audio.py
T_RING = S('n1') + 1.6
T_WR = W_('n3', 'writes', 0.55)
T_AMB = S('n4')
T_KNOCK = W_('n7', 'goes', 0.45)
T_BTN = W_('n9', 'button', 0.35)
T_DOOR = W_('n9', 'opens', 0.48)
T_PHONE = W_('n15', 'taken', 0.88)
T_OPENC = W_('n18', 'red', 0.80)
T_LIFT = W_('n23', 'answers', 0.95) - 0.1
T_RING2, T_RING3 = S('n24') + 0.4, S('n25') + 0.2
T_SAT = W_('n33', 'Saturday', 0.92)
T_POST = E('pv2') + 0.15
T_SHELL = W_('n37', 'shell', 0.72)
T_BELLS = E('n43') + 0.1
T_CEASE = W_('n44', 'stops', 0.45)
T_FIRE = W_('n45', 'fires', 0.22)
T_NOANS = W_('n49', 'does', 0.5)
T_OTHER = W_('n50', 'other', 0.36)
T_OFF = S('lv1') - 0.5


def _hd(d, m, y=2036):
    x = datetime.date(y, m, d)
    return dict(date=x.strftime('%d %b %Y').upper(), day=f'ARMISTICE + {(x - datetime.date(2031, 4, 15)).days} DAYS')


ESC = {0: 'PEACE', 1: 'TENSION', 2: 'CRISIS', 3: 'ULTIMATUM', 4: 'NUCLEAR ALERT', 5: 'NUCLEAR WAR', 6: 'COLD WAR'}
RH = dict(day='REAL HISTORY', clock='', dead=0, ref=0, nuc=0)
SIMD = dict(dead=38134, ref=210000, nuc=7)
EVENTS = [
    (0.0, dict(SIMD, **_hd(22, 6), clock='21:00', war=0, esc=3), False),
    (S('ch1'), dict(_hd(19, 6), clock='03:30', esc=1), False),
    (T_WR, dict(clock='03:31'), False),
    (S('n4'), dict(clock='03:40'), False),
    (S('n5'), dict(clock='09:00'), False),
    (S('ch2'), dict(RH, date='1 MAR 1953', esc=0), False),
    (S('n8'), dict(date='5 MAR 1953'), False),
    (S('n9'), dict(date='26 JUN 1953'), False),
    (S('ch3'), dict(SIMD, **_hd(19, 6), clock='05:00', esc=2), False),
    (S('n17'), dict(clock='05:21', esc=3), False),
    (S('ch4'), dict(RH, date='SINCE THE 1980S', esc=1), False),
    (S('n19'), dict(date='25 JAN 1995', esc=4), False),
    (W_('n20', 'falls', 0.55), dict(esc=0), False),
    (S('n21'), dict(date='18 AUG 1991', esc=2), False),
    (S('n22'), dict(date='21 AUG 1991'), False),
    (S('ch5'), dict(SIMD, **_hd(22, 6), clock='22:00', esc=3), False),
    (S('n24'), dict(clock='22:10'), False),
    (S('n25'), dict(clock='22:30'), False),
    (S('n25b'), dict(clock='22:40', esc=4), True),
    (S('n26'), dict(clock='23:15'), False),
    (S('ch6'), dict(RH, date='24 JUN 2023', day='REAL EVENTS', esc=2), False),
    (S('ch7'), dict(SIMD, **_hd(23, 6), clock='08:00', esc=3), False),
    (S('n34'), dict(clock='10:20'), False),
    (T_POST, dict(clock='10:41'), False),
    (W_('n35', 'midnight', 0.35), dict(clock='23:59', esc=4), True),
    (S('ch8'), dict(RH, date='NOV 1917', esc=2), False),
    (S('n38'), dict(date='1918'), False),
    (S('n39'), dict(date='1918 – TODAY', esc=0), False),
    (S('ch9'), dict(SIMD, **_hd(24, 6), clock='02:40', esc=4), False),
    (S('n41'), dict(clock='03:20'), False),
    (S('n43'), dict(clock='03:29'), False),
    (S('n44'), dict(clock='03:30'), False),
    (T_FIRE, dict(clock='03:31'), True),
    (S('ch10'), dict(clock='06:00', esc=3, dead=38274), False),
    (S('n48'), dict(clock='07:00'), False),
    (T_NOANS, dict(clock='07:12', esc=4), True),
    (S('n52'), dict(clock='07:30', esc=4), False),
]
PILLS = {'call': ('THE CLOCK TOWER', 'a'), 'page1': ('ONLY THE BELLS ARE SILENT', 'a'), 'ambul': ('NO SIREN', 'a'), 'morning': ('NO BELLS', 'a'), 'door53': ('REAL HISTORY', 'g'), 'table': ('REAL HISTORY', 'g'), 'men': ('3 MEN KNOW', 'r'), 'dacha': ('THE FOURTH MAN', 'b'), 'deal': ('"HE IS SLEEPING"', 'r'),
         'cases': ('REAL', 'g'), 'rocket95': ('REAL HISTORY', 'g'), 'foros': ('REAL HISTORY', 'g'), 'world': ('NOBODY HAS A PRESIDENT', 'r'), 'keys': ('KEY ROOM · LUXEMBOURG', 'b'), 'march': ('REAL EVENTS', 'g'), 'vault': ('REAL EVENTS', 'g'), 'news': ('"LAST NIGHT, 20:40"', 'a'), 'book': ('THURSDAY, 3:31', 'r'), 'order': ('SIGNED ON SATURDAY', 'r'),
         'viral': ('90 MILLION VIEWS', 'r'), 'split3': ('THE DEAL IS OVER', 'r'), 'c1917': ('REAL HISTORY', 'g'), 'repair': ('REAL HISTORY', 'g'), 'song': ('REAL HISTORY', 'g'), 'road': ('20,000 PRIVATE SOLDIERS', 'r'), 'square': ('3 ARMIES, 1 FLAG', 'r'), 'near': ('RED SQUARE', 'r'), 'bells': ('5 DAYS OF SILENCE', 'a'), 'dust': ('03:32', 'a'), 'dawn': ('THE GENERAL', 'r'), 'border': ('30 KM FROM EUROPE', 'r'), 'poll': ('WHO SHOULD EUROPE CALL?', 'r')}


def status_pill(fr, t, s):
    sc = next((o for o in SCENES if o['t0'] <= t < o['t1']), None)
    if sc is None or sc.get('card'): return
    if V and any(S(g[0]) - 0.35 <= t <= E(g[-1]) + 0.35 for g in GRIDS.values()): return
    sid = sc['id']; COL = dict(a=((20, 10, 0), (240, 170, 70)), r=((255, 255, 255), (150, 20, 20)), g=((255, 255, 255), (20, 100, 55)), b=((255, 255, 255), (30, 75, 170)))
    q = PILLS.get(sid)
    if sid == 'open': q = ('DEAD FOR 3 DAYS', 'r') if t > E('c0b') - 0.8 else ('BALLET ON EVERY CHANNEL', 'r')
    elif sid == 'phone': n = sum(t > S(k) for k in ('ca1', 'ca2', 'ca3')); q = (f'{n} RUSSIA{"S" if n != 1 else ""}', 'r') if n else ('BRUSSELS CALLS', 'b')
    elif sid == 'soup': q = ('POSTED', 'r') if t > T_POST else ('GRANDFATHER AND SONYA', 'b')
    elif sid == 'quiet': q = ('THE CLOCK STOPS', 'r') if t > T_FIRE + .4 else ('THE SHOOTING STOPS', 'a')
    elif sid == 'bases': q = ('1 DOES NOT ANSWER', 'r') if t > T_NOANS else ('EVERY BASE MUST CALL', 'a')
    elif sid == 'forest': q = ('SILENCE', 'r') if t > T_OFF + .4 else ('JĀNIS LISTENS', 'b')
    if not q: return
    fg, bg = COL[q[1]]; x, y = (W // 2, 455) if V else (W - 30, 166)
    pill(fr, q[0], x, y, 26 if V else 22, fg, bg, 1, 'cm' if V else 'rm')
