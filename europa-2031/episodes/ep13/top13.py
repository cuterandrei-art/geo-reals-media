# ================================================================== EPISODE 13 · THE TAIWAN STRAIT
import datetime


def fmt(n): return f"{int(round(n)):,}"

def W_(line, key, frac=0.5, nth=1):
    return word_at(line, key, frac, nth)


RADIO_TAG = 'ON BOARD'
for _i, _tag in dict(cn1='OFFICIAL STATEMENT', cn2='ONE SENTENCE', ro1='FAMILY MESSAGE', ru1='OFFICIAL STATEMENT', lt1='KEY ROOM · 11:40', le1='KEY ROOM · 11:40').items():
    LN[_i]['meta']['tag'] = _tag
CH_COL.update({'FORMOSA LIVE': (30, 140, 110), 'FRANCE DIRECT': (50, 90, 190)})

GREY, GREEN, AMBER = (110, 118, 132), (110, 220, 140), (240, 170, 70)
VBLUE, RED_, GOLD = (70, 135, 255), (235, 64, 52), (255, 205, 90)
USC, EUC, ICE = (255, 150, 90), (120, 170, 255), (190, 220, 245)            # American orange, federal blue, ice
TWC, WHT = (80, 210, 160), (232, 238, 246)                                    # Taiwan green, coast guard white
CAP = {'BEL': (4.35, 50.85), 'LUX': (6.13, 49.61), 'DEU': (13.4, 52.52), 'ITA': (12.5, 41.9), 'ESP': (-3.7, 40.42), 'PRT': (-9.14, 38.72), 'GRC': (23.73, 37.98),
       'CYP': (33.38, 35.17), 'SVN': (14.51, 46.06), 'HRV': (15.98, 45.81), 'BGR': (23.32, 42.70), 'ROU': (26.10, 44.43), 'POL': (21.01, 52.23), 'LTU': (25.28, 54.69),
       'LVA': (24.11, 56.95), 'EST': (24.75, 59.44), 'FIN': (24.94, 60.17), 'SWE': (18.07, 59.33), 'FRA': (2.35, 48.86), 'HUN': (19.04, 47.50), 'MDA': (28.86, 47.01)}
FED = set(CAP); assert len(FED) == 21

# moments shared with make_audio.py
T_CUTS = [W_('n11', 'cut,', 0.45), W_('n11', 'six', 0.52)]
T_TEST = W_('n20', 'jumps', 0.38)
T_HALT = W_('n25', 'stops', 0.92)
T_DARK = W_('n26', 'dark', 0.52)
T_VALVE = W_('n31', 'valve', 0.25)
T_TUBE = W_('n43', 'door', 0.80)
T_FLASH = E('n45') + 1.0                                                   # the pause after the cat
T_DOME = W_('n46', 'white', 0.14)
T_KEY1, T_KEY2, T_KEY3 = W_('n50', 'turns', 0.08), W_('n50', 'turns', 0.40, 2), W_('n51', 'turns', 0.4)
T_ANSW = W_('n52', 'white', 0.22)
T_NZ = W_('n53', 'jumps', 0.12)


def _hd(d, m, y=2036):
    x = datetime.date(y, m, d)
    return dict(date=x.strftime('%d %b %Y').upper(), day=f'ARMISTICE + {(x - datetime.date(2031, 4, 15)).days} DAYS')


ESC = {0: 'PEACE', 1: 'TENSION', 2: 'CRISIS', 3: 'ULTIMATUM', 4: 'NUCLEAR ALERT', 5: 'NUCLEAR WAR', 6: 'COLD WAR'}
RH = dict(day='REAL HISTORY', clock='', dead=0, ref=0, nuc=0)
SIMD = dict(dead=38000, ref=210000)
EVENTS = [
    (0.0, dict(_hd(24, 1), clock='04:17', dead=38000, ref=210000, nuc=4, war=0, esc=4), False),
    (S('ch1'), dict(_hd(2, 1), clock='08:00', nuc=3, esc=2), False),
    (S('cn1'), dict(clock='09:00'), False),
    (S('n4'), dict(clock='21:00'), False),
    (S('ch2'), dict(RH, date='23 AUG 1958', esc=3), False),
    (S('n8'), dict(date='SEP 1958'), False),
    (S('n10'), dict(date='1958 – TODAY', esc=1), False),
    (S('ch3'), dict(date='FEB 2023', day='REAL EVENTS', esc=1), False),
    (S('n13'), dict(date='NOV 2026', esc=2), False),
    (S('n15'), dict(date='2026'), False),
    (S('ch4'), dict(SIMD, **_hd(9, 1), clock='22:00', nuc=3, esc=2), False),
    (S('n18'), dict(_hd(10, 1), clock='07:00', esc=3), False),
    (S('ch5'), dict(_hd(11, 1), clock='05:59', esc=3), False),
    (T_TEST, dict(clock='06:00', nuc=4, esc=4), True),
    (S('cn2') - 0.3, dict(clock='07:30'), False),
    (S('n25'), dict(clock='12:10'), False),
    (S('ch6'), dict(_hd(13, 1), clock='21:00', esc=3), False),
    (S('n27'), dict(clock='23:15'), False),
    (S('n29'), dict(_hd(14, 1), clock='00:40'), False),
    (S('n30'), dict(clock='18:00', esc=2), False),
    (S('n31'), dict(_hd(15, 1), clock='04:00', esc=1), False),
    (S('ch7'), dict(_hd(20, 1), clock='19:12', esc=1), False),
    (S('n35'), dict(_hd(22, 1), clock='02:00'), False),
    (S('n36'), dict(_hd(23, 1), clock='23:05', esc=2), False),
    (S('n37'), dict(_hd(24, 1), clock='03:58', esc=3), False),
    (S('ch8'), dict(RH, date='27 OCT 1962', esc=4), False),
    (S('n41'), dict(date='10 OCT 1957', esc=6), False),
    (S('n42'), dict(SIMD, **_hd(24, 1), clock='04:09', nuc=4, esc=4), False),
    (S('ch9'), dict(clock='04:17', esc=4), False),
    (T_FLASH, dict(clock='04:19', nuc=5, esc=5), True),
    (S('n46') + 2.0, dict(dead=38061), True),
    (S('ru1') - 0.3, dict(clock='09:00'), False),
    (S('n47'), dict(clock='12:00'), False),
    (S('ch10'), dict(_hd(25, 1), clock='11:00', esc=5), False),
    (T_ANSW, dict(clock='14:00', nuc=6), True),
    (S('n52') + 3.5, dict(dead=38134), True),
    (S('n53'), dict(_hd(27, 1), clock='10:00'), False),
    (T_NZ, dict(nuc=7), True),
    (S('n55'), dict(_hd(27, 1), clock='19:12', esc=4), False),
]


def status_pill(fr, t, s):
    sc = next((o for o in SCENES if o['t0'] <= t < o['t1']), None)
    if sc is None or sc.get('card'): return
    if V and any(S(g[0]) - 0.35 <= t <= E(g[-1]) + 0.35 for g in GRIDS.values()): return
    sid = sc['id']
    amber, red, green, blue = ((20, 10, 0), (240, 170, 70)), ((255, 255, 255), (150, 20, 20)), ((255, 255, 255), (20, 100, 55)), ((255, 255, 255), (30, 75, 170))
    txt = None
    if sid == 'open': txt, (fg, bg) = 'TORPEDO IN THE WATER', red
    elif sid == 'strait': txt, (fg, bg) = 'NOT A BLOCKADE, THEY SAY', amber
    elif sid == 'tanks': txt, (fg, bg) = '11 DAYS OF GAS', amber
    elif sid in ('kinmen', 'plan58', 'knives', 'cuba62', 'b59', 'coral57'): txt, (fg, bg) = 'REAL HISTORY', green
    elif sid in ('matsu', 'silent', 'chips'): txt, (fg, bg) = 'REAL EVENTS · 2023 – 2026', green
    elif sid in ('night7', 'fleetin', 'nineteen'): txt, (fg, bg) = '4 DAYS OF GAS', amber
    elif sid in ('lopnur', 'sentence'): txt, (fg, bg) = ('THE FLEET STOPS', red) if t > T_HALT else ('NUCLEAR TEST' if t > T_TEST else 'LOP NUR', red)
    elif sid == 'tally': txt, (fg, bg) = 'REAL NUMBERS', green
    elif sid in ('dark', 'boats'): txt, (fg, bg) = '0 DAYS OF GAS', red
    elif sid == 'deal': txt, (fg, bg) = 'ONE SHIP A DAY', blue
    elif sid == 'valve': txt, (fg, bg) = 'THE LIGHT IS BACK', green
    elif sid == 'pier': txt, (fg, bg) = 'SIXTY WORDS', blue
    elif sid == 'barents': txt, (fg, bg) = 'ALONE', amber
    elif sid == 'antenna': txt, (fg, bg) = 'EVERYBODY CAN HEAR HER', red
    elif sid == 'nobody': txt, (fg, bg) = 'THE RUSSIAN SUBMARINE', red
    elif sid == 'hunt': txt, (fg, bg) = ('ONE TORPEDO' if t > S('il2') else 'GOING DOWN'), red
    elif sid in ('surface', 'trace'): txt, (fg, bg) = '61 PEOPLE', red
    elif sid == 'room': txt, (fg, bg) = 'THE SAME SEA. THE SAME SIZE.', red
    elif sid == 'answer': txt, (fg, bg) = "EUROPE'S ANSWER", red
    elif sid in ('novaya', 'seven'): txt, (fg, bg) = 'THE TESTS ARE BACK', red
    elif sid == 'pier2': txt, (fg, bg) = 'LETTER DAY', blue
    elif sid == 'poll': txt, (fg, bg) = 'SHOULD EUROPE HAVE ANSWERED?', red
    if not txt: return
    x, y = (W // 2, 455) if V else (W - 30, 166)
    pill(fr, txt, x, y, 26 if V else 22, fg, bg, 1, 'cm' if V else 'rm')
