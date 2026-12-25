# ------------------------------------------------------------------ places
MOSCOW = (37.62, 55.75); BRUX = (4.37, 50.84); LUXB = (6.17, 49.64); WASH = (-77.04, 38.90); BEIJ = (116.40, 39.90); ROST, VORO, V45, TALO, M200 = (39.72, 47.23), (39.20, 51.66), (42.08, 51.37), (40.73, 51.11), (38.10, 54.00)
ANDO, SPITS, OLEN = (16.02, 69.29), (13.5, 77.6), (33.5, 68.15); FOROS, BELB = (33.78, 44.39), (33.57, 44.69); FOR1 = (28.45, 56.85); JANP = (27.62, 56.88)
SITES = [(33.2, 68.4), (39.6, 64.3), (42.1, 52.0), (46.3, 51.4), (35.5, 53.2), (58.6, 58.7), (60.4, 55.2), (83.5, 56.0), (104.2, 52.9), (128.6, 51.4), (135.9, 49.2), (158.0, 53.2)]       # schematic: these are not real addresses


def kmv(h, v): return v if V else h


FLAT = cam(0, 0, 2000)
LUX_A, LUX_B = cam(kmv(6.9, 6.17), kmv(49.66, 49.55), kmv(230, 190)), cam(kmv(6.7, 6.17), kmv(49.65, 49.57), kmv(180, 150))
RU_A, RU_B = cam(kmv(86, 57), kmv(61.5, 59.0), kmv(5600, 5000)), cam(kmv(84, 56), kmv(61.5, 59.0), kmv(5200, 4700))
ART = ('open', 'leave', 'phone16', 'yard', 'saw', 'yard2', 'garage', 'rule', 'gate', 'pot', 'pm', 'old', 'barrels', 'planes', 'give', 'ride', 'arrive', 'inside', 'kostya', 'truck', 'dead2', 'minot', 'look', 'gone', 'lock', 'run', 'chase', 'speech', 'twopics', 'petrol')      # drawn scenes: no map underneath
SCENES = [
    dict(id='open', t0=0.0, t1=S('title'), a=FLAT, b=FLAT),
    dict(id='title', t0=S('title'), t1=S('ch1'), card=True),
]
F_ = lambda sid, first: (sid, first, FLAT, FLAT)
WORLD_A, WORLD_B = cam(kmv(20, 20), kmv(50, 47), kmv(10600, 11000)), cam(kmv(20, 20), kmv(50, 47), kmv(10100, 10600))
BORD_A, BORD_B = cam(kmv(28.6, 28.05), kmv(56.9, 56.88), kmv(170, 150)), cam(kmv(28.45, 28.05), kmv(56.9, 56.88), kmv(140, 128))
SOUTH = [FOR1, (29.4, 55.4), (30.6, 53.8), (31.6, 51.9), (32.4, 50.2), (33.4, 48.4), (32.6, 47.0)]
_CH = [('ch1', [('morse', 'n1', RU_A, RU_B), F_('leave', 'n2'), F_('phone16', 'n3'), ('border', 'n4', BORD_A, BORD_B)]),
       ('ch2', [F_('yard', 'n5'), F_('saw', T_SAW), F_('yard2', T_OUT), F_('garage', T_GAR), F_('yard2', S('n7') - .1), F_('garage', S('n8') - .1), F_('rule', 'n8b')]),
       ('ch3', [('line', 'n9', WORLD_A, WORLD_B)]),
       ('ch4', [('why', 'n14', BORD_B, BORD_A), F_('pm', 'n15'), F_('gate', 'n16'), F_('pot', 'n17'), F_('pm', 'n18')]),
       ('ch5', [F_('old', 'n20'),
                ('kaz', 'n21', WORLD_A if not V else cam(20, 47, 10500), WORLD_B if not V else cam(20, 47, 10000)),
                F_('barrels', 'n22'), F_('planes', W_('n22', 'three', .72) - .4)]),
       ('ch6', [('reach', 'n24', BORD_A, BORD_B), F_('give', 'n25'), F_('ride', 'n26'), F_('arrive', 'n28')]),
       ('ch7', [F_('inside', 'n29'), F_('kostya', 'n30'), F_('truck', 'n32'), F_('dead2', 'n34')]),
       ('ch8', [F_('minot', 'n35'), ('usa', W_('n36', 'morning', .55) - .5, cam(-96, kmv(41.0, 40.5), kmv(3300, 2700)), cam(-96, kmv(40.6, 40.2), kmv(3000, 2500))), F_('look', 'n37'), F_('gone', 'n38')]),
       ('ch9', [F_('lock', 'n39'), F_('run', T_HELI), F_('chase', 'n41'), F_('speech', 'n42'), F_('twopics', 'n43')]),
       ('ch10', [('search', 'n44', cam(kmv(31, 30), kmv(53.6, 53.6), kmv(2100, 1350)), cam(kmv(31, 30), kmv(53.6, 53.6), kmv(1950, 1250))), F_('petrol', 'n46'),
                 ('south', 'n47', cam(kmv(33, 31.6), kmv(50.6, 51.6), kmv(2900, 1600)), cam(kmv(33, 31.6), kmv(49.4, 50.6), kmv(2750, 1500))),
                 ('keys', 'n48', LUX_A, LUX_B),
                 ('army', 'n49', cam(kmv(35, 34.5), kmv(50.4, 51.4), kmv(2900, 1600)), cam(kmv(35, 34.5), kmv(49.6, 50.8), kmv(2750, 1500))),
                 ('poll', 'n50', cam(kmv(26, 26), kmv(53, 52), kmv(3300, 3100)), cam(kmv(28, 28), kmv(53.6, 52.6), kmv(2900, 2750)))])]
_T = lambda q: q if isinstance(q, float) else S(q)
for k, (ch, subs) in enumerate(_CH):
    nxt = _CH[k + 1][0] if k + 1 < len(_CH) else None
    SCENES.append(dict(id=ch, t0=S(ch), t1=_T(subs[0][1]), card=True))
    for q, (sid, first, a, b) in enumerate(subs):
        end = _T(subs[q + 1][1]) if q + 1 < len(subs) else (S(nxt) if nxt else TOTAL + 1)
        SCENES.append(dict(id=sid, t0=_T(first), t1=end, a=a, b=b, poi=None))
