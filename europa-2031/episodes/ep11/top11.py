# ================================================================== EPISODE 11 · THE EUROPEAN BOMB
import datetime


def fmt(n): return f"{int(round(n)):,}"

def W_(line, key, frac=0.5, nth=1):
    return word_at(line, key, frac, nth)


RADIO_TAG = 'KEY ROOM'
for _i, _tag in dict(cl1='ÉLYSÉE PALACE', lt1='INTERVIEW · ONE QUESTION', lv1='PHONE CALL · 03:14', lt2='KEY ROOM · 03:15', le1='THE MORNING AFTER', ru1='OFFICIAL STATEMENT').items():
    LN[_i]['meta']['tag'] = _tag

GREY, GREEN, AMBER = (110, 118, 132), (110, 220, 140), (240, 170, 70)
VBLUE, RED_ = (70, 135, 255), (235, 64, 52)
CAP = {'BEL': (4.35, 50.85), 'LUX': (6.13, 49.61), 'DEU': (13.4, 52.52), 'ITA': (12.5, 41.9), 'ESP': (-3.7, 40.42), 'PRT': (-9.14, 38.72), 'GRC': (23.73, 37.98),
       'CYP': (33.38, 35.17), 'SVN': (14.51, 46.06), 'HRV': (15.98, 45.81), 'BGR': (23.32, 42.70), 'ROU': (26.10, 44.43), 'POL': (21.01, 52.23), 'LTU': (25.28, 54.69),
       'LVA': (24.11, 56.95), 'EST': (24.75, 59.44), 'FIN': (24.94, 60.17), 'SWE': (18.07, 59.33), 'FRA': (2.35, 48.86), 'HUN': (19.04, 47.50)}
FED = set(CAP)
assert len(FED) == 20
FED2 = FED | {'MDA'}                                        # Moldova is in by October 2035

# the countdown in the key room (seconds left at a moment of the story)
CD8 = [(S('n47'), 240), (E('n47'), 200), (S('n48'), 170), (S('n49'), 140), (S('n50'), 118), (S('n51'), 104), (S('n52'), 78), (S('n53') - 0.4, 56), (S('n53') + 0.6, 51), (S('lt2'), 26),
       (W_('n54', 'Ten', 0.05), 10), (W_('n54', 'Five', 0.45), 5), (W_('n54', 'Zero', 0.85), 0)]
T_ZERO = CD8[-1][0]
T_K1, T_K2 = W_('n48', 'turns', 0.15), W_('n49', 'second', 0.7)      # two keys turn
def sec_left(t):
    if t < S('ch1'): return max(0, 51 - max(0, t - W_('c0b', 'fifty-one', 0.9)))
    return float(np.interp(t, [p[0] for p in CD8], [p[1] for p in CD8]))
KNOCK = [E('n64') + q for q in (0.30, 0.85, 1.40, 2.45, 3.00, 3.55)]


def _hd(d, m, y=2035):
    x = datetime.date(y, m, d)
    return dict(date=x.strftime('%d %b %Y').upper(), day=f'ARMISTICE + {(x - datetime.date(2031, 4, 15)).days} DAYS')


ESC = {0: 'PEACE', 1: 'TENSION', 2: 'CRISIS', 3: 'ULTIMATUM', 4: 'NUCLEAR ALERT', 5: 'NUCLEAR WAR', 6: 'COLD WAR'}
RH = dict(day='REAL HISTORY', clock='', dead=0, ref=0, nuc=0)
SIMD = dict(dead=38000, ref=210000, nuc=3)
EVENTS = [
    (0.0, dict(_hd(14, 9), clock='03:15', dead=38000, ref=210000, nuc=3, war=0, esc=4), False),
    (S('ch1'), dict(RH, date='25 JAN 1995', esc=0), False),
    (S('n3'), dict(esc=4), False),
    (S('n6'), dict(esc=0), False),
    (S('ch2'), dict(SIMD, **_hd(14, 10, 2033), clock='10:00', esc=2), False),
    (S('n11'), dict(_hd(12, 1, 2034), clock='18:00'), False),
    (S('ch3'), dict(RH, date='1957', esc=6), False),
    (S('n13'), dict(date='1964 – 1965'), False),
    (S('n15'), dict(date='1968'), False),
    (S('n17'), dict(SIMD, **_hd(12, 1, 2034), clock='23:00', esc=2), False),
    (S('ch4'), dict(_hd(14, 2, 2034), clock='11:00', esc=2), False),
    (S('n21'), dict(_hd(20, 2, 2034), clock='09:00'), False),
    (S('n23'), dict(RH, date='2026', day='REAL DATA', esc=1), False),
    (S('n24'), dict(SIMD, **_hd(3, 4, 2035), clock='12:00', esc=1), False),
    (S('n25'), dict(_hd(21, 4, 2034), clock='05:40'), False),
    (S('ch5'), dict(_hd(9, 10, 2034), clock='09:00', esc=1), False),
    (S('n32'), dict(_hd(24, 10, 2034), clock='22:00'), False),
    (S('ch6'), dict(RH, date='10 SEP 2025', day='REAL EVENTS', esc=1), False),
    (S('n34'), dict(date='2024'), False),
    (S('n36'), dict(SIMD, **_hd(2, 11, 2034), clock='02:10', esc=1), False),
    (S('n39'), dict(_hd(17, 1, 2035), clock='04:20', esc=2), False),
    (S('ch7'), dict(RH, date='DEC 2025', day='REAL WAR GAME', esc=1), False),
    (S('n43'), dict(SIMD, **_hd(18, 6), clock='14:00', esc=0), False),
    (S('ch8'), dict(_hd(14, 9), clock='03:12', esc=1), False),
    (S('n47'), dict(esc=4), False),
    (S('n49'), dict(clock='03:13'), False),
    (S('n52'), dict(clock='03:14'), False),
    (S('n53'), dict(clock='03:15'), False),
    (S('n55'), dict(clock='03:16', esc=2), False),
    (S('ch9'), dict(clock='12:00', esc=1), False),
    (S('n57'), dict(RH, date='9 NOV 1979', esc=4), False),
    (S('n58'), dict(SIMD, **_hd(14, 9), clock='13:00', esc=1), False),
    (S('ru1') - 0.2, dict(clock='21:00', esc=2), False),
    (S('ch10'), dict(_hd(9, 10), clock='21:30', esc=1), False),
    (S('n64'), dict(clock='23:00', esc=2), False),
    (S('n66'), dict(clock='23:20'), False),
    (S('n67'), dict(clock='23:40', esc=2), False),
]


def status_pill(fr, t, s):
    sc = next((o for o in SCENES if o['t0'] <= t < o['t1']), None)
    if sc is None or sc.get('card'): return
    if V and any(S(g[0]) - 0.35 <= t <= E(g[-1]) + 0.35 for g in GRIDS.values()): return
    sid = sc['id']
    amber, red, green, blue = ((20, 10, 0), (240, 170, 70)), ((255, 255, 255), (150, 20, 20)), ((255, 255, 255), (20, 100, 55)), ((255, 255, 255), (30, 75, 170))
    txt = None
    if sid in ('open', 'incoming'): txt, (fg, bg) = '2 KEYS TURNED · 1 LEFT', red
    elif sid in ('andoya', 'radar95', 'wait95', 'fig', 'ship64', 'door68', 'poland25', 'ukr', 'norad'): txt, (fg, bg) = 'REAL HISTORY', green
    elif sid in ('trains', 'call', 'who'): txt, (fg, bg) = 'WHO PRESSES THE BUTTON?', amber
    elif sid == 'now': txt, (fg, bg) = 'THE DOOR IS OPEN', blue
    elif sid in ('paris', 'bombtv', 'warsaw'): txt, (fg, bg) = 'THE BOMB CHANGES HANDS', amber
    elif sid == 'share': txt, (fg, bg) = ('REAL · 2026 DATA', green) if t < S('n24') else ('SIMULATION · 2035', blue)
    elif sid == 'train1': txt, (fg, bg) = '2 TRAINS LEFT', amber
    elif sid in ('lux', 'ruta'): txt, (fg, bg) = '3 KEYS · 3 PEOPLE', blue
    elif sid in ('wall', 'geese', 'swarm'): txt, (fg, bg) = 'SIMULATION · THE WALL', blue
    elif sid == 'game25': txt, (fg, bg) = 'REAL WAR GAME', green
    elif sid == 'game35': txt, (fg, bg) = '1,000 GAMES', blue
    elif sid in ('alarm', 'room', 'askwall', 'count'): txt, (fg, bg) = ('NO IMPACT' if t >= T_ZERO + 0.3 else 'NUCLEAR ALERT'), red
    elif sid == 'memory': txt, (fg, bg) = 'NUCLEAR ALERT', red
    elif sid == 'dawn': txt, (fg, bg) = 'NO IMPACT', green
    elif sid in ('file', 'ghost'): txt, (fg, bg) = 'FALSE ALARM', amber
    elif sid == 'answer': txt, (fg, bg) = 'MOSCOW KNOWS', red
    elif sid == 'shield': txt, (fg, bg) = 'EXERCISE · BLACK SEA SHIELD', blue
    elif sid == 'subs': txt, (fg, bg) = '4 SUBMARINES', red
    elif sid in ('vil2', 'phone'): txt, (fg, bg) = 'KEY 3 · VILNIUS' if sid == 'vil2' else 'ONE PHONE NUMBER', amber
    elif sid == 'poll': txt, (fg, bg) = 'WOULD YOU TURN IT?', red
    if not txt: return
    x, y = (W // 2, 455) if V else (W - 30, 166)
    pill(fr, txt, x, y, 26 if V else 22, fg, bg, 1, 'cm' if V else 'rm')
