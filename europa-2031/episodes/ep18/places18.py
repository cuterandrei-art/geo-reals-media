# ------------------------------------------------------------------ places
MOSCOW = (37.62, 55.75); BRUX = (4.37, 50.84); LUXB = (6.17, 49.64); WASH = (-77.04, 38.90); BEIJ = (116.40, 39.90); FJL = (47.3, 80.8); LATV = (27.62, 56.88); POLE = (47.3, 84.9); ROTT, MAAS = (4.48, 51.92), (3.99, 51.95)
FIELD, CONS, CRIM = (28.80, 46.90), (28.64, 44.17), (33.3, 45.35)
ROUTE = [(28.8, 44.1), (29.3, 42.6), (29.15, 41.25), (28.4, 40.75), (26.2, 40.0), (25.2, 38.2), (23.2, 36.1), (18.0, 36.2), (11.6, 37.5), (5.0, 37.7), (-2.0, 36.2), (-5.6, 35.95), (-9.6, 36.9), (-10.2, 43.4), (-5.8, 48.8), (-1.5, 49.95), (1.4, 50.95), (3.3, 51.9)]
BASES = [(33.2, 68.4), (39.6, 64.3), (42.1, 52.0), (46.3, 51.4), (58.6, 58.7), (60.4, 55.2), (83.5, 56.0), (104.2, 52.9), (128.6, 51.4), (158.0, 53.2)]       # schematic: these are not real addresses


def kmv(h, v): return v if V else h


CHD = E('n18') - T_CHAIN
FLAT = cam(0, 0, 2000)
LUX_A, LUX_B = cam(kmv(6.9, 6.17), kmv(49.66, 49.55), kmv(230, 190)), cam(kmv(6.7, 6.17), kmv(49.65, 49.57), kmv(180, 150))
ART = ('open', 'minister', 'basew', 'hut', 'eat', 'plane', 'empty', 'jan', 'chess', 'cold', 'jan2', 'msgr', 'office', 'game', 'gmsg', 'gchain', 'report', 'win', 'story', 'mic', 'ride', 'sat', 'office2', 'two', 'sat2', 'look', 'talk', 'bears', 'backs', 'flash', 'column', 'brun', 'column2', 'wait', 'chess2', 'tvgen', 'video', 'tvtalk', 'paris', 'bed', 'eatm', 'tvnelu', 'stopm', 'flashb', 'house', 'page', 'quote', 'boat', 'pcall', 'femke', 'truck', 'openb', 'femke2', 'mask', 'scale', 'wall', 'alarm', 'siren', 'count', 'mcount', 'bang', 'tvgen2', 'ringw')      # drawn scenes: no map underneath
SCENES = [
    dict(id='open', t0=0.0, t1=S('title'), a=FLAT, b=FLAT),
    dict(id='title', t0=S('title'), t1=S('ch1'), card=True),
]
F_ = lambda sid, first: (sid, first, FLAT, FLAT)
_CH = [('ch1', [('moldova', 'n1', cam(kmv(33, 33.2), kmv(50.5, 50.9), kmv(1900, 1950)), cam(kmv(33, 33.2), kmv(50.3, 50.9), kmv(1750, 1850))), ('votes', 'n2', cam(kmv(20, 14), kmv(51.5, 51), kmv(4700, 3300)), cam(kmv(20, 14), kmv(51.5, 51), kmv(4400, 3100))), F_('minister', 'n3'), ('find', 'n4', cam(kmv(84, 58), kmv(69.5, 66.0), kmv(5200, 5200)), cam(kmv(80, 56), kmv(71.0, 68.5), kmv(4800, 4600))), ('fjl', 'n5', cam(kmv(50, 47.3), kmv(80.2, 80.2), kmv(1150, 760)), cam(kmv(50, 47.3), kmv(80.4, 80.5), kmv(900, 620))), F_('basew', T_BASE)]),
       ('ch2', [F_('hut', 'n6'), F_('eat', 'n7'), F_('plane', T_JULY), F_('empty', 'n9')]),
       ('ch3', [('keys', 'n10', LUX_A, LUX_B), F_('jan', 'n11'), F_('chess', T_CHESS), F_('cold', 'n12'), F_('jan2', 'n13'), F_('msgr', S('se1') - .3), F_('office', T_CMD)]),
       ('ch4', [('phones', 'n15', cam(kmv(20, 20), kmv(46, 47), kmv(11800, 11000)), cam(kmv(20, 20), kmv(46, 47), kmv(11200, 10500)))]),
       ('ch5', [F_('game', 'n16'), F_('gmsg', 'n17'), F_('gchain', 'n18'), F_('report', 'n19')]),
       ('ch6', [F_('win', 'n20'), F_('story', T_STORY), F_('mic', T_MIC), F_('ride', 'n22'), F_('sat', 'n23'), F_('office2', 'n24'), F_('two', 'n25'), F_('sat2', T_DOOR + 1.1), ('keys2', 'n26', LUX_A, LUX_B)]),
       ('ch7', [F_('look', 'n27'), F_('talk', 'km2'), F_('bears', 'n29'), F_('backs', 'n30'), F_('flash', 'n31'), F_('column', T_COL), F_('brun', T_RUN), F_('column2', T_COL2), F_('wait', 'n33'), F_('chess2', S('se3') - .35)]),
       ('ch8', [F_('tvgen', 'n34'), F_('video', T_VID), F_('tvtalk', 'n35'), F_('paris', T_PARIS), F_('bed', T_BED), F_('eatm', 'n36'), F_('tvnelu', T_NTV), F_('stopm', 'n37'), F_('flashb', T_FLASHB), ('route', 'n38', cam(kmv(9, 9), kmv(44.5, 44.5), kmv(3500, 3900)), cam(kmv(9, 9), kmv(44.8, 45.0), kmv(3300, 3700)))]),
       ('ch9', [F_('house', 'n39'), F_('page', 'n40'), F_('quote', 'n41'), F_('boat', 'n42')]),
       ('ch10', [('rott', 'n43', cam(kmv(4.9, 4.4), kmv(52.1, 52.05), kmv(430, 260)), cam(kmv(4.6, 4.3), kmv(52.0, 51.98), kmv(260, 170))), F_('pcall', T_CALLS), F_('femke', 'n44'), F_('truck', T_FOUND), F_('openb', T_OPEN), F_('femke2', T_BACK), F_('mask', T_ONEQ), F_('scale', 'n46'), F_('wall', 'n47'), F_('alarm', S('nl1') - .25), F_('siren', 'n48'), F_('count', T_COUNT), F_('mcount', T_MIH), F_('bang', T_BLACK),
                  ('rott2', S('tv1a') - .3, cam(kmv(4.45, 4.25), kmv(51.99, 51.97), kmv(120, 92)), cam(kmv(4.42, 4.25), kmv(51.98, 51.96), kmv(108, 84))), F_('tvgen2', 'n51'), ('nato', 'n52', cam(kmv(-26, -6), kmv(50, 51), kmv(8000, 6400)), cam(kmv(-28, -6), kmv(50, 51), kmv(7600, 6100))), F_('ringw', T_RING), ('poll', 'n53', cam(kmv(-26, -6), kmv(50, 51), kmv(8000, 6400)), cam(kmv(-24, -6), kmv(50, 51), kmv(7600, 6100)))])]
_T = lambda q: q if isinstance(q, float) else S(q)
for k, (ch, subs) in enumerate(_CH):
    nxt = _CH[k + 1][0] if k + 1 < len(_CH) else None
    SCENES.append(dict(id=ch, t0=S(ch), t1=_T(subs[0][1]), card=True))
    for q, (sid, first, a, b) in enumerate(subs):
        end = _T(subs[q + 1][1]) if q + 1 < len(subs) else (S(nxt) if nxt else TOTAL + 1)
        SCENES.append(dict(id=sid, t0=_T(first), t1=end, a=a, b=b, poi=None))
