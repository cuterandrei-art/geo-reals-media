# ================================================================== EPISODE 12 · GREENLAND
import datetime


def fmt(n): return f"{int(round(n)):,}"

def W_(line, key, frac=0.5, nth=1):
    return word_at(line, key, frac, nth)


RADIO_TAG = 'CHANNEL 16'
for _i, _tag in dict(us1='PHONE CALL · 20:52 IN NUUK', ma1='TRANSLATED FROM GREENLANDIC', av1='TRANSLATED FROM GREENLANDIC', cl1='AFTER THE VOTE', ru1='OFFICIAL STATEMENT', lt1='KEY ROOM · 15:49').items():
    LN[_i]['meta']['tag'] = _tag

GREY, GREEN, AMBER = (110, 118, 132), (110, 220, 140), (240, 170, 70)
VBLUE, RED_, GOLD = (70, 135, 255), (235, 64, 52), (255, 205, 90)
USC, EUC, ICE = (255, 150, 90), (120, 170, 255), (190, 220, 245)            # American orange, federal blue, ice
CAP = {'BEL': (4.35, 50.85), 'LUX': (6.13, 49.61), 'DEU': (13.4, 52.52), 'ITA': (12.5, 41.9), 'ESP': (-3.7, 40.42), 'PRT': (-9.14, 38.72), 'GRC': (23.73, 37.98),
       'CYP': (33.38, 35.17), 'SVN': (14.51, 46.06), 'HRV': (15.98, 45.81), 'BGR': (23.32, 42.70), 'ROU': (26.10, 44.43), 'POL': (21.01, 52.23), 'LTU': (25.28, 54.69),
       'LVA': (24.11, 56.95), 'EST': (24.75, 59.44), 'FIN': (24.94, 60.17), 'SWE': (18.07, 59.33), 'FRA': (2.35, 48.86), 'HUN': (19.04, 47.50), 'MDA': (28.86, 47.01)}
FED = set(CAP); FED2 = FED
assert len(FED) == 21

# distance between the two ships (metres at a moment of the story)
DIST = [(0, 420), (S('title'), 360), (S('ch8'), 3000), (S('n43') - 0.3, 2300), (W_('n43', 'Two', 0.05), 2000), (W_('n43', 'One', 0.18), 1000), (S('n44'), 960), (E('n44'), 900),
        (S('n47') - 0.2, 830), (W_('n47', 'Eight', 0.05), 800), (W_('n47', 'Six', 0.45), 600), (W_('n47', 'Four', 0.75), 400), (S('n48'), 398), (S('av2'), 370), (S('n50') - 0.3, 306), (W_('n50', 'Three', 0.05), 300),
        (S('n51'), 270), (S('n52'), 150), (S('n53'), 100), (W_('n53', 'Ninety', 0.6), 90)]
def dist(t): return float(np.interp(t, [p[0] for p in DIST], [p[1] for p in DIST]))
T_STOP = W_('n53', 'stop', 0.35)
KNOCK = [W_('n40', 'three', 0.3) + q for q in (0.0, 0.45, 0.90)]
T_YES, T_NO = W_('n36', 'Eleven', 0.05), W_('n36', 'Ten', 0.35)
T_ICE = W_('n51', 'Big', 0.42)


def _hd(d, m, y=2035):
    x = datetime.date(y, m, d)
    return dict(date=x.strftime('%d %b %Y').upper(), day=f'ARMISTICE + {(x - datetime.date(2031, 4, 15)).days} DAYS')


ESC = {0: 'PEACE', 1: 'TENSION', 2: 'CRISIS', 3: 'ULTIMATUM', 4: 'NUCLEAR ALERT', 5: 'NUCLEAR WAR', 6: 'COLD WAR'}
RH = dict(day='REAL HISTORY', clock='', dead=0, ref=0, nuc=0)
SIMD = dict(dead=38000, ref=210000, nuc=3)
EVENTS = [
    (0.0, dict(_hd(21, 12), clock='15:52', dead=38000, ref=210000, nuc=3, war=0, esc=4), False),
    (S('ch1'), dict(_hd(9, 10), clock='23:40', esc=2), False),
    (S('n4'), dict(clock='23:52'), False),
    (S('ch2'), dict(RH, date='9 APR 1941', esc=0), False),
    (S('n8'), dict(date='1941 – 1943'), False),
    (S('n10'), dict(date='1946'), False),
    (S('ch3'), dict(date='1958 – 1962', esc=6), False),
    (S('n14'), dict(date='21 JAN 1968'), False),
    (S('ch4'), dict(date='JAN 2026', day='REAL EVENTS', esc=2), False),
    (S('n18'), dict(date='MAR 2026'), False),
    (S('n20'), dict(date='21 JAN 2026', esc=1), False),
    (W_('n20', 'September', 0.4), dict(date='22 SEP 2026'), False),
    (S('n21'), dict(date='JAN 2025'), False),
    (S('n22'), dict(date='2026'), False),
    (S('ch5'), dict(SIMD, **_hd(1, 12), clock='09:00', esc=1), False),
    (S('n26'), dict(_hd(3, 12), clock='21:00'), False),
    (S('ch6'), dict(_hd(5, 12), clock='18:00', esc=1), False),
    (S('n33'), dict(_hd(6, 12), clock='07:30', esc=2), False),
    (S('ch7'), dict(_hd(12, 12), clock='10:00', esc=2), False),
    (S('n37'), dict(_hd(13, 12), clock='06:00'), False),
    (S('n39'), dict(clock='21:00'), False),
    (S('ch8'), dict(_hd(21, 12), clock='15:30', esc=2), False),
    (S('n43'), dict(clock='15:41', esc=3), False),
    (S('n44'), dict(clock='15:46', esc=4), False),
    (S('n47'), dict(clock='15:50'), False),
    (S('ch9'), dict(clock='15:52'), False),
    (S('n53'), dict(clock='15:54', esc=3), False),
    (S('n54'), dict(clock='16:30', esc=2), False),
    (S('ch10'), dict(_hd(24, 12), clock='19:00', esc=2), False),
    (S('n57'), dict(_hd(28, 12), clock='21:00'), False),
    (S('n58'), dict(_hd(2, 1, 2036), clock='03:00'), False),
    (S('n60'), dict(clock='05:10', esc=1), False),
    (S('n61'), dict(clock='11:00', esc=2), False),
]


def status_pill(fr, t, s):
    sc = next((o for o in SCENES if o['t0'] <= t < o['t1']), None)
    if sc is None or sc.get('card'): return
    if V and any(S(g[0]) - 0.35 <= t <= E(g[-1]) + 0.35 for g in GRIDS.values()): return
    sid = sc['id']
    amber, red, green, blue = ((20, 10, 0), (240, 170, 70)), ((255, 255, 255), (150, 20, 20)), ((255, 255, 255), (20, 100, 55)), ((255, 255, 255), (30, 75, 170))
    txt = None
    if sid == 'open': txt, (fg, bg) = 'NOBODY TURNS', red
    elif sid in ('ring', 'wash'): txt, (fg, bg) = 'ONE MISSED CALL', amber
    elif sid in ('occ41', 'sledge', 'gold', 'century', 'iceworm', 'bomber'): txt, (fg, bg) = 'REAL HISTORY', green
    elif sid == 'white': txt, (fg, bg) = 'REMEMBER THE ICE', blue
    elif sid in ('jan26', 'runways', 'deal26', 'poll26'): txt, (fg, bg) = 'REAL EVENTS · 2025 – 2026', green
    elif sid in ('stadium', 'vote', 'result', 'party'): txt, (fg, bg) = 'SIMULATION · THE VOTE', blue
    elif sid in ('offer', 'kitchen', 'south'): txt, (fg, bg) = '$1,000,000 PER PERSON', amber
    elif sid in ('call3', 'council', 'three'): txt, (fg, bg) = '11 – 10', blue
    elif sid in ('flowers',): txt, (fg, bg) = 'MOSCOW WATCHES', red
    elif sid in ('dusk', 'block'): txt, (fg, bg) = 'NUUK FJORD', amber
    elif sid in ('closing', 'west', 'count4', 'voice', 'lie'): txt, (fg, bg) = ('SHIPS STOPPED', amber) if t > T_STOP else ('RADARS LOCKED' if t > W_('n44', 'locks', 0.3) else 'COLLISION COURSE', red)
    elif sid == 'berg': txt, (fg, bg) = 'NO ICE FOUND', green
    elif sid == 'xmas': txt, (fg, bg) = '90 METRES APART', amber
    elif sid == 'moscow2': txt, (fg, bg) = 'MOSCOW KNOWS', red
    elif sid in ('order', 'kitchen2'): txt, (fg, bg) = 'NEW ORDERS', amber
    elif sid == 'last': txt, (fg, bg) = 'THE FLEET LEAVES', red
    elif sid == 'poll': txt, (fg, bg) = 'WHO PROTECTS GREENLAND?', red
    if not txt: return
    x, y = (W // 2, 455) if V else (W - 30, 166)
    pill(fr, txt, x, y, 26 if V else 22, fg, bg, 1, 'cm' if V else 'rm')
