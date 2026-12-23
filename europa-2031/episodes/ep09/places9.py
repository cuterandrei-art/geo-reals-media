# ------------------------------------------------------------------ places
VENTO = (13.43, 40.796); PARIS = (2.35, 48.86); CONST = (28.65, 44.17); VILNIUS = (25.28, 54.69); NAPLES = (14.25, 40.85); POTSDAM = (13.06, 52.40)
MOSCOW = (37.62, 55.75); BUDA = (19.04, 47.50); SCHOOL = (19.0425, 47.4735); TALLINN = (24.75, 59.44); NICOSIA = (33.38, 35.17); GAETA = (13.57, 41.21)
ALL = list(COUNTRIES.keys())


def kmv(h, v): return v if V else h


SCENES = [
    dict(id='open', t0=0.0, t1=S('title'), a=cam(19.05, 47.49, kmv(60, 50)), b=cam(19.06, 47.48, kmv(90, 78))),
    dict(id='title', t0=S('title'), t1=S('ch1'), card=True),
]
EU_A, EU_B = cam(kmv(16.0, 12.5), 50.5, kmv(3300, 3300)), cam(kmv(18.0, 13.5), 50.0, kmv(3700, 3650))
# chapter card, then one or more scenes: (id, first line, camera a, camera b)
_CH = [('ch1', [('axis', 'n1', cam(kmv(13.0, 11.5), 48.5, kmv(2900, 2700)), cam(13.2, kmv(45.0, 42.6), kmv(2200, 2100))),
                ('island', 'n3', cam(kmv(13.404, 13.430), 40.796, kmv(6.4, 6.0)), cam(kmv(13.396, 13.432), 40.796, kmv(8.2, 7.6))),
                ('boat', 'n5', cam(13.45, kmv(41.05, 40.95), kmv(150, 130)), cam(kmv(13.2, 13.1), kmv(41.35, 41.02), kmv(260, 230)))]),
       ('ch2', [('ferry', 'n7', EU_A, cam(13.4, 45.5, kmv(2700, 2700))),
                ('convention', 'n8', cam(kmv(13.391, 13.432), 40.797, kmv(9.5, 8.6)), cam(kmv(13.403, 13.430), 40.796, kmv(6.6, 6.2)))]),
       ('ch3', [('oldnos', 'n13', cam(kmv(9.5, 7.0), 51.0, kmv(1700, 1650)), cam(kmv(10.5, 7.5), 50.7, kmv(1950, 1900))),
                ('rule', 'n15', EU_A, EU_B),
                ('moscow', 'n18', cam(kmv(33.0, 30.0), 54.0, kmv(3000, 2900)), cam(kmv(28.0, 24.0), 53.0, kmv(3500, 3500)))]),
       ('ch4', [('phones', 'n19', EU_B, EU_A),
                ('fakemihai', 'n22', cam(28.55, 44.2, kmv(420, 380)), cam(28.3, 44.3, kmv(620, 560))),
                ('home', 'n25', EU_A, EU_B)]),
       ('ch5', [('crane', 'n27', cam(28.66, 44.13, kmv(46, 40)), cam(28.66, 44.15, kmv(62, 54))),
                ('square', 'n29', cam(28.6525, kmv(44.1766, 44.1772), kmv(1.05, 0.95)), cam(28.6525, kmv(44.1764, 44.1768), kmv(1.3, 1.15))),
                ('hands', 'n31', cam(kmv(22.5, 21.0), 47.8, kmv(2400, 2200)), cam(kmv(21.5, 20.5), 48.0, kmv(2650, 2450)))]),
       ('ch6', [('sunday', 'n33', EU_B, EU_A),
                ('potsdam', 'n34', cam(13.06, 52.41, kmv(80, 70)), cam(13.15, 52.43, kmv(120, 105))),
                ('noon', 'n36', EU_A, EU_B)]),
       ('ch7', [('eleven', 'n38', EU_A, EU_B),
                ('france', 'n41', cam(2.6, 46.8, kmv(1500, 1400)), cam(kmv(4.2, 3.6), 47.0, kmv(1750, 1650)))]),
       ('ch8', [('holes', 'n43', cam(kmv(10.0, 7.5), 50.3, kmv(2500, 2350)), cam(kmv(12.5, 9.5), 50.0, kmv(2850, 2700)))]),
       ('ch9', [('law', 'n49', cam(19.4, 47.1, kmv(760, 700)), cam(19.4, 47.1, kmv(620, 570))),
                ('queue', 'n55', cam(kmv(19.0455, 19.0425), kmv(47.4715, 47.4717), kmv(0.95, 0.95)), cam(kmv(19.0462, 19.0425), kmv(47.4713, 47.4714), kmv(1.2, 1.15)))]),
       ('ch10', [('last', 'n57', cam(19.3, 47.3, kmv(300, 270)), cam(19.4, 47.1, kmv(560, 520))),
                 ('horns', 'n62', cam(28.72, 44.12, kmv(70, 60)), cam(28.78, 44.12, kmv(95, 84))),
                 ('light', 'n63', cam(13.428, 40.796, kmv(6.0, 5.6)), cam(13.430, 40.796, kmv(7.0, 6.5))),
                 ('born', 'n64', EU_A, EU_B),
                 ('train', 'n65', cam(kmv(36.0, 35.0), 56.6, kmv(1300, 1200)), cam(kmv(33.5, 33.0), 56.2, kmv(1550, 1450))),
                 ('poll', 'n66', EU_A, EU_B)])]
for k, (ch, subs) in enumerate(_CH):
    nxt = _CH[k + 1][0] if k + 1 < len(_CH) else None
    SCENES.append(dict(id=ch, t0=S(ch), t1=S(subs[0][1]), card=True))
    for q, (sid, first, a, b) in enumerate(subs):
        end = S(subs[q + 1][1]) if q + 1 < len(subs) else (S(nxt) if nxt else TOTAL + 1)
        SCENES.append(dict(id=sid, t0=S(first), t1=end, a=a, b=b, poi=None))
