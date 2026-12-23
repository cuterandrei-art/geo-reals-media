# ------------------------------------------------------------------ places
PARIS = (2.35, 48.86); CONST = (28.65, 44.17); VILNIUS = (25.28, 54.69); MOSCOW = (37.62, 55.75); BRUX = (4.37, 50.84); BERLIN = (13.4, 52.52); LISBON = (-9.14, 38.72)
NARVA = (28.2010, 59.3745); REZ = (27.33, 56.51); NY = (-73.968, 40.749); MOURM = (4.36, 49.13); CHIS = (28.86, 47.01)
F1, F2, F3 = (28.45, 56.85), (28.75, 53.32), (21.1, 54.75)      # three (simulated) forests: Pskov region, Belarus, Kaliningrad
ALL = list(COUNTRIES.keys())


def kmv(h, v): return v if V else h


SCENES = [
    dict(id='open', t0=0.0, t1=S('c0a'), a=cam(28.0, kmv(56.75, 56.35), kmv(330, 280)), b=cam(28.2, kmv(56.8, 56.5), kmv(270, 230))),
    dict(id='newborn', t0=S('c0a'), t1=S('c0d'), a=cam(kmv(16.0, 14.0), 50.5, kmv(3700, 3300)), b=cam(kmv(19.0, 18.5), 52.0, kmv(3300, 2900))),
    dict(id='openforest', t0=S('c0d'), t1=S('title'), a=cam(28.35, 56.85, kmv(210, 170)), b=cam(28.42, 56.85, kmv(170, 140))),
    dict(id='title', t0=S('title'), t1=S('ch1'), card=True),
]
EU_A, EU_B = cam(kmv(16.0, 12.5), 50.5, kmv(3300, 3300)), cam(kmv(18.0, 13.5), 50.0, kmv(3700, 3650))
EAST_A, EAST_B = cam(kmv(25.5, 25.0), 55.2, kmv(1500, 1250)), cam(kmv(25.0, 24.8), 55.0, kmv(1750, 1400))
# chapter card, then one or more scenes: (id, first line, camera a, camera b)
_CH = [('ch1', [('twomays', 'n1', cam(kmv(20.0, 24.0), 52.5, kmv(3700, 3600)), cam(kmv(22.0, 25.0), 53.0, kmv(3300, 3300))),
                ('schuman', 'n3', cam(kmv(5.0, 5.0), 49.6, kmv(900, 850)), cam(kmv(6.5, 6.5), 49.9, kmv(1150, 1080))),
                ('nophoto', 'n6', cam(2.40, 48.86, kmv(90, 80)), cam(2.36, 48.86, kmv(70, 62)))]),
       ('ch2', [('narva', 'n7', cam(kmv(27.6, 28.0), 59.3, kmv(420, 330)), cam(kmv(27.95, 28.15), 59.35, kmv(230, 190))),
                ('bridge', 'n9', cam(28.2010, 59.3752, kmv(0.95, 0.72)), cam(28.2008, 59.3748, kmv(0.82, 0.62))),
                ('birth', 'tv1a', EU_A, EU_B)]),
       ('ch3', [('brussels', 'n13', cam(4.45, 50.85, kmv(150, 130)), cam(4.40, 50.85, kmv(110, 95))),
                ('calls', 'n16', cam(kmv(15.0, 13.0), 51.5, kmv(3500, 3300)), cam(kmv(17.0, 14.5), 51.8, kmv(3850, 3650))),
                ('press', 'n20', cam(27.0, 56.6, kmv(560, 480)), cam(27.2, 56.55, kmv(430, 370)))]),
       ('ch4', [('num1', 'n21', EU_A, EU_B),
                ('num2', 'n23', cam(kmv(18.0, 12.0), 51.0, kmv(3900, 3500)), cam(kmv(16.0, 13.0), 50.0, kmv(3500, 3200))),
                ('num3', 'n25', cam(kmv(14.0, 14.0), 49.0, kmv(3200, 3100)), cam(kmv(16.0, 13.5), 50.5, kmv(3600, 3450))),
                ('num4', 'n27', cam(kmv(22.0, 20.0), 52.5, kmv(4200, 3700)), cam(kmv(20.0, 18.5), 51.5, kmv(3800, 3500)))]),
       ('ch5', [('janis', 'n29', cam(27.5, 56.55, kmv(420, 360)), cam(27.8, 56.6, kmv(520, 450))),
                ('follow', 'n32', cam(kmv(35.5, 35.0), 57.0, kmv(1350, 1200)), cam(kmv(33.0, 32.0), 56.9, kmv(1150, 1000))),
                ('forest', 'n33', cam(28.42, 56.85, kmv(150, 130)), cam(28.44, 56.85, kmv(110, 95))),
                ('three', 'n35', cam(27.6, 56.6, kmv(700, 600)), EAST_B)]),
       ('ch6', [('order', 'n36', cam(kmv(14.0, 13.5), 51.5, kmv(2500, 2300)), cam(kmv(15.0, 14.5), 52.0, kmv(2750, 2550))),
                ('old22', 'n37', cam(kmv(12.5, 12.0), 48.8, kmv(2300, 2100)), cam(kmv(14.0, 13.5), 48.3, kmv(2600, 2400))),
                ('road', 'n38', cam(kmv(9.5, 9.0), 50.6, kmv(1300, 1200)), cam(kmv(12.5, 12.0), 51.0, kmv(1500, 1400))),
                ('hands', 'n40', cam(14.0, 51.2, kmv(620, 560)), cam(14.6, 51.2, kmv(500, 450)))]),
       ('ch7', [('parade', 'n43', cam(37.62, 55.75, kmv(120, 105)), cam(37.62, 55.755, kmv(85, 75))),
                ('launch', 'n47', cam(kmv(30.5, 29.0), 55.6, kmv(2000, 1800)), EAST_B)]),
       ('ch8', [('ny', 'n48', cam(kmv(-73.70, -73.95), 40.75, kmv(95, 85)), cam(kmv(-73.79, -73.97), 40.75, kmv(65, 58))),
                ('ny2', 'n53', cam(kmv(-73.81, -73.97), 40.75, kmv(58, 52)), cam(kmv(-73.77, -73.96), 40.75, kmv(72, 64)))]),
       ('ch9', [('table', 'n54', cam(4.42, 50.86, kmv(120, 105)), cam(4.38, 50.84, kmv(85, 75))),
                ('photo', 'n58', EU_A, EU_B),
                ('answer', 'ru2', cam(kmv(33.0, 31.0), 55.3, kmv(2500, 2300)), cam(kmv(30.0, 28.5), 55.0, kmv(2200, 2050)))]),
       ('ch10', [('vilnius', 'n59', cam(26.6, kmv(55.6, 55.2), 760), cam(26.4, kmv(55.5, 55.25), kmv(640, 680))),
                 ('mihai', 'n63', cam(28.70, 44.14, kmv(80, 68)), cam(28.72, 44.15, kmv(62, 54))),
                 ('moldova', 'n64', cam(28.0, 46.9, kmv(1100, 950)), cam(28.3, 47.0, kmv(900, 800))),
                 ('narva2', 'n65', cam(28.2008, 59.3750, kmv(0.78, 0.60)), cam(28.2010, 59.3750, kmv(0.92, 0.70))),
                 ('button', 'n66', EU_A, EU_B),
                 ('poll', 'n67', EU_B, EU_A)])]
for k, (ch, subs) in enumerate(_CH):
    nxt = _CH[k + 1][0] if k + 1 < len(_CH) else None
    SCENES.append(dict(id=ch, t0=S(ch), t1=S(subs[0][1]), card=True))
    for q, (sid, first, a, b) in enumerate(subs):
        end = S(subs[q + 1][1]) if q + 1 < len(subs) else (S(nxt) if nxt else TOTAL + 1)
        if sid == 'bridge': end = S('tv1a') - 0.35
        t0_ = S(first) - (0.35 if sid == 'birth' else 0)
        SCENES.append(dict(id=sid, t0=t0_, t1=end, a=a, b=b, poi=None))
