# ------------------------------------------------------------------ places
MOSCOW = (37.62, 55.75); BRUX = (4.37, 50.84); LUXB = (6.17, 49.64); WASH = (-77.04, 38.90); BEIJ = (116.40, 39.90); ROST, VORO, V45, TALO, M200 = (39.72, 47.23), (39.20, 51.66), (42.08, 51.37), (40.73, 51.11), (38.10, 54.00)
ANDO, SPITS, OLEN = (16.02, 69.29), (13.5, 77.6), (33.5, 68.15); FOROS, BELB = (33.78, 44.39), (33.57, 44.69); FOR1 = (28.45, 56.85); JANP = (27.62, 56.88)
SITES = [(33.2, 68.4), (39.6, 64.3), (42.1, 52.0), (46.3, 51.4), (35.5, 53.2), (58.6, 58.7), (60.4, 55.2), (83.5, 56.0), (104.2, 52.9), (128.6, 51.4), (135.9, 49.2), (158.0, 53.2)]       # schematic: these are not real addresses


def kmv(h, v): return v if V else h


TIRA, CHIS, FIELD, CRIM, CONS = (29.63, 46.84), (28.86, 47.01), (28.80, 46.90), (33.3, 45.35), (28.64, 44.17)
FLAT = cam(0, 0, 2000)
LUX_A, LUX_B = cam(kmv(6.9, 6.17), kmv(49.66, 49.55), kmv(230, 190)), cam(kmv(6.7, 6.17), kmv(49.65, 49.57), kmv(180, 150))
RU_A, RU_B = cam(kmv(86, 57), kmv(61.5, 59.0), kmv(5600, 5000)), cam(kmv(84, 56), kmv(61.5, 59.0), kmv(5200, 4700))
ART = ('open', 'tvpic', 'sell', 'cops', 'cal', 'plat', 'party', 'depot', 'radar1', 'swarm', 'dud', 'dance', 'hanna', 'guard', 'lid', 'empty', 'tracks', 'radio', 'cup', 'tracks2', 'steppe', 'melon', 'rule', 'sleep', 'rise', 'idea', 'cellar', 'how', 'run', 'gate', 'inside', 'radar2', 'back', 'listen', 'load', 'white', 'crane', 'tvgen', 'phone', 'grey', 'ditch', 'twelve', 'dots', 'lift', 'gone')      # drawn scenes: no map underneath
SCENES = [
    dict(id='open', t0=0.0, t1=S('title'), a=FLAT, b=FLAT),
    dict(id='title', t0=S('title'), t1=S('ch1'), card=True),
]
F_ = lambda sid, first: (sid, first, FLAT, FLAT)
WORLD_A, WORLD_B = cam(kmv(20, 20), kmv(50, 47), kmv(10600, 11000)), cam(kmv(20, 20), kmv(50, 47), kmv(10100, 10600))
_BA, _BB = cam(kmv(28.6, 28.05), kmv(56.9, 56.88), kmv(170, 150)), cam(kmv(28.45, 28.05), kmv(56.9, 56.88), kmv(140, 128))
SOUTH = [FOR1, (29.4, 55.4), (30.6, 53.8), (31.6, 51.9), (32.4, 50.2), (33.4, 48.4), (32.6, 47.0)]
MD_A, MD_B = cam(kmv(29.9, 28.9), kmv(46.95, 46.9), kmv(620, 420)), cam(kmv(29.8, 28.9), kmv(46.95, 46.9), kmv(560, 385))
BES_A, BES_B = cam(kmv(29.4, 28.0), kmv(46.9, 47.0), kmv(1000, 640)), cam(kmv(29.2, 28.0), kmv(46.9, 47.0), kmv(900, 590))
SOUTH = [FOR1, (29.4, 55.4), (30.6, 53.8), (31.6, 51.9), (32.4, 50.2), (33.4, 48.4), (32.6, 47.0)]
_CH = [('ch1', [('south', 'n1', cam(kmv(33, 31.6), kmv(51.0, 52.0), kmv(2900, 1650)), cam(kmv(33, 31.6), kmv(49.6, 50.8), kmv(2700, 1500))), F_('tvpic', 'n2'), F_('sell', 'n3'), F_('cops', 'n4'), ('reason', 'n5', cam(kmv(30.6, 29.2), kmv(47.4, 47.4), kmv(1500, 800)), cam(kmv(30.2, 29.1), kmv(47.2, 47.2), kmv(1300, 700)))]),
       ('ch2', [('bess', 'n6', BES_A, BES_B), ('pencil', 'n7', cam(kmv(26.9, 26.6), kmv(47.95, 47.95), kmv(420, 250)), cam(kmv(26.7, 26.5), kmv(48.0, 48.0), kmv(330, 200))), ('herta', 'n8', cam(kmv(26.40, 26.27), kmv(48.13, 48.12), kmv(130, 84)), cam(kmv(26.36, 26.26), kmv(48.14, 48.13), kmv(110, 74))), ('bess2', 'n9', BES_B, BES_A)]),
       ('ch3', [F_('cal', 'n10'), ('attack', 'n11', cam(kmv(31.4, 30.3), kmv(46.6, 46.6), kmv(900, 560)), cam(kmv(31.0, 30.1), kmv(46.65, 46.6), kmv(820, 520))), F_('plat', 'n12'), ('call', 'n13', cam(kmv(20, 20), kmv(44, 47), kmv(12600, 11000)), cam(kmv(20, 20), kmv(44, 47), kmv(12000, 10500))), ('vote21', 'n14', cam(kmv(20, 14), kmv(51.5, 51), kmv(4700, 3300)), cam(kmv(20, 14), kmv(51.5, 51), kmv(4400, 3100)))]),
       ('ch4', [('dn92', 'n15', MD_A, MD_B), F_('party', 'n16'), F_('depot', 'n17')]),
       ('ch5', [('river', 'n18', cam(kmv(29.06, 29.25), kmv(46.95, 46.95), kmv(142, 135)), cam(kmv(29.10, 29.25), kmv(46.95, 46.95), kmv(130, 124))), F_('radar1', 'n19'), F_('swarm', 'n20'), ('bridges', T_BRID, cam(kmv(29.9, 29.2), kmv(47.35, 47.08), kmv(420, 310)), cam(kmv(29.8, 29.2), kmv(47.35, 47.08), kmv(390, 296))), ('strip', 'n21', cam(kmv(29.9, 29.25), kmv(47.35, 47.06), kmv(390, 300)), cam(kmv(29.8, 29.25), kmv(47.3, 47.06), kmv(360, 285))), F_('dud', T_OLD), F_('dance', 'n22'), F_('hanna', 'n23')]),
       ('ch6', [F_('guard', 'n24'), F_('lid', 'n25'), F_('empty', 'n26'), F_('tracks', 'n27'), F_('radio', 'n28'), F_('cup', 'n29'), F_('tracks2', T_ONLY)]),
       ('ch7', [F_('steppe', 'n30'), F_('melon', 'n33'), F_('rule', 'n34')]),
       ('ch8', [F_('sleep', 'n35'), F_('rise', T_SAT), ('range', T_HAN - .3, cam(kmv(31.6, 31.0), kmv(46.1, 45.8), kmv(860, 660)), cam(kmv(31.4, 31.0), kmv(46.15, 45.8), kmv(800, 630))), F_('idea', 'n36'), F_('cellar', 'n37'), F_('how', 'n38'), F_('run', S('ne1') - .15), F_('gate', W_('n39', 'understands', .45) - .6)]),
       ('ch9', [F_('inside', 'n40'), F_('radar2', T_LASTC), F_('back', 'n41'), F_('listen', 'n42'), F_('load', 'n43'), F_('white', 'n44'), F_('crane', 'n45'), F_('tvgen', 'n46'), F_('phone', T_PHONE)]),
       ('ch10', [F_('grey', 'n47'), F_('ditch', 'n48'), F_('twelve', T_NOTH), F_('dots', 'n49'), ('sea2', 'n50', cam(kmv(31.4, 30.3), kmv(45.6, 45.12), kmv(1100, 780)), cam(kmv(31.2, 30.3), kmv(45.6, 45.12), kmv(1000, 740))), ('keys', T_KEYS, LUX_A, LUX_B), F_('lift', 'n52'), F_('gone', 'n53'),
                 ('poll', 'n54', cam(kmv(26, 26), kmv(53, 52), kmv(3300, 3100)), cam(kmv(28, 28), kmv(53.6, 52.6), kmv(2900, 2750)))])]
_T = lambda q: q if isinstance(q, float) else S(q)
for k, (ch, subs) in enumerate(_CH):
    nxt = _CH[k + 1][0] if k + 1 < len(_CH) else None
    SCENES.append(dict(id=ch, t0=S(ch), t1=_T(subs[0][1]), card=True))
    for q, (sid, first, a, b) in enumerate(subs):
        end = _T(subs[q + 1][1]) if q + 1 < len(subs) else (S(nxt) if nxt else TOTAL + 1)
        SCENES.append(dict(id=sid, t0=_T(first), t1=end, a=a, b=b, poi=None))
