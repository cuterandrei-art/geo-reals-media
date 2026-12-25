# ------------------------------------------------------------------ places
MOSCOW = (37.62, 55.75); BRUX = (4.37, 50.84); LUXB = (6.17, 49.64); WASH = (-77.04, 38.90); BEIJ = (116.40, 39.90); ROST, VORO, V45, TALO, M200 = (39.72, 47.23), (39.20, 51.66), (42.08, 51.37), (40.73, 51.11), (38.10, 54.00)
ANDO, SPITS, OLEN = (16.02, 69.29), (13.5, 77.6), (33.5, 68.15); FOROS, BELB = (33.78, 44.39), (33.57, 44.69); FOR1 = (28.45, 56.85); JANP = (27.62, 56.88)
SITES = [(33.2, 68.4), (39.6, 64.3), (42.1, 52.0), (46.3, 51.4), (35.5, 53.2), (58.6, 58.7), (60.4, 55.2), (83.5, 56.0), (104.2, 52.9), (128.6, 51.4), (135.9, 49.2), (158.0, 53.2)]       # schematic: these are not real addresses


def kmv(h, v): return v if V else h


FLAT = cam(0, 0, 2000)
LUX_A, LUX_B = cam(kmv(6.9, 6.17), kmv(49.66, 49.55), kmv(230, 190)), cam(kmv(6.7, 6.17), kmv(49.65, 49.57), kmv(180, 150))
RU_A, RU_B = cam(kmv(86, 57), kmv(61.5, 59.0), kmv(5600, 5000)), cam(kmv(84, 56), kmv(61.5, 59.0), kmv(5200, 4700))
ART = ('open', 'call', 'page1', 'ambul', 'morning', 'door53', 'table', 'men', 'dacha', 'deal', 'cases', 'phone', 'vault', 'news', 'book', 'order', 'soup', 'split3', 'c1917', 'repair', 'song', 'square', 'near', 'bells', 'quiet', 'dust', 'dawn', 'forest')      # drawn scenes: no map underneath
SCENES = [
    dict(id='open', t0=0.0, t1=S('title'), a=FLAT, b=FLAT),
    dict(id='title', t0=S('title'), t1=S('ch1'), card=True),
]
F_ = lambda sid, first: (sid, first, FLAT, FLAT)
_CH = [('ch1', [F_('call', 'n1'), F_('page1', 'n3'), F_('ambul', 'n4'), F_('morning', 'n5')]),
       ('ch2', [F_('door53', 'n6'), F_('table', 'n9')]),
       ('ch3', [F_('men', 'n11'), F_('dacha', 'n15'), F_('deal', 'n16')]),
       ('ch4', [F_('cases', 'n18'),
                ('rocket95', 'n19', cam(kmv(24, 23), kmv(72.6, 72.6), kmv(1950, 1600)), cam(kmv(23, 22), kmv(73.0, 73.0), kmv(1750, 1450))),
                ('foros', 'n21', cam(kmv(39.0, 36.0), kmv(49.6, 50.4), kmv(2300, 1500)), cam(kmv(39.0, 36.0), kmv(49.6, 50.6), kmv(2120, 1380)))]),
       ('ch5', [F_('phone', 'n23'),
                ('world', 'n25b', cam(kmv(20, 20), kmv(50, 47), kmv(9800, 10500)), cam(kmv(20, 20), kmv(50, 47), kmv(9100, 9800))),
                ('keys', 'n26', LUX_A, LUX_B)]),
       ('ch6', [('march', 'n27', cam(kmv(42.0, 40.0), kmv(50.9, 51.6), kmv(1620, 1000)), cam(kmv(42.0, 40.0), kmv(51.0, 51.6), kmv(1480, 920))),
                F_('vault', 'n30')]),
       ('ch7', [F_('news', 'n31'), F_('book', 'n32'), F_('order', 'n33'), F_('soup', 'n34'), ('viral', 'n35', RU_A, RU_B), F_('split3', 'n35b')]),
       ('ch8', [F_('c1917', 'n37'), F_('repair', 'n38'), F_('song', 'n39')]),
       ('ch9', [('road', 'n40', cam(kmv(41.0, 38.4), kmv(53.8, 53.6), kmv(760, 640)), cam(kmv(40.2, 38.2), kmv(54.3, 54.2), kmv(620, 540))),
                F_('square', 'n41'), F_('near', 'n42'), F_('bells', 'n43'), F_('quiet', 'n44'), F_('dust', 'so2')]),
       ('ch10', [F_('dawn', 'n47'),
                 ('bases', 'n48', RU_A, RU_B),
                 ('border', 'n50', cam(kmv(28.6, 28.05), kmv(56.9, 56.88), kmv(170, 150)), cam(kmv(28.45, 28.05), kmv(56.9, 56.88), kmv(140, 128))),
                 F_('forest', T_OTHER),
                 ('poll', 'n52', cam(kmv(26, 26), kmv(53, 52), kmv(3300, 3100)), cam(kmv(28, 28), kmv(53.6, 52.6), kmv(2900, 2750)))])]
_T = lambda q: q if isinstance(q, float) else S(q)
for k, (ch, subs) in enumerate(_CH):
    nxt = _CH[k + 1][0] if k + 1 < len(_CH) else None
    SCENES.append(dict(id=ch, t0=S(ch), t1=_T(subs[0][1]), card=True))
    for q, (sid, first, a, b) in enumerate(subs):
        end = _T(subs[q + 1][1]) if q + 1 < len(subs) else (S(nxt) if nxt else TOTAL + 1)
        SCENES.append(dict(id=sid, t0=_T(first), t1=end, a=a, b=b, poi=None))
