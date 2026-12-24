# ------------------------------------------------------------------ places
PARIS = (2.35, 48.86); CONST = (28.65, 44.17); VILNIUS = (25.28, 54.69); MOSCOW = (37.62, 55.75); BRUX = (4.37, 50.84); BERLIN = (13.4, 52.52); WARSAW = (21.01, 52.23)
LUXB = (6.17, 49.64); LONDON = (-0.13, 51.51); REZ = (27.33, 56.51); ANDOYA = (16.02, 69.29); MURM = (33.08, 68.97); MARI = (23.35, 54.56); NUUK = (-51.72, 64.18); NAPLES = (14.25, 40.85)
F1, F2, F3 = (28.45, 56.85), (28.75, 53.32), (21.1, 54.75)      # three (simulated) forests: Pskov region, Belarus, Kaliningrad
ALL = list(COUNTRIES.keys())


def kmv(h, v): return v if V else h


EU_A, EU_B = cam(kmv(18.0, 14.5), 50.5, kmv(3500, 3300)), cam(kmv(16.5, 13.5), 50.2, kmv(3250, 3100))
IN_A, IN_B = cam(kmv(24.0, 23.0), 52.3, kmv(3000, 2700)), cam(kmv(22.5, 22.0), 52.0, kmv(2650, 2400))
EAST_A, EAST_B = cam(kmv(26.5, 26.0), 55.2, kmv(1700, 1400)), cam(kmv(26.0, 25.6), 55.1, kmv(1500, 1250))
LUX_A, LUX_B = cam(kmv(6.9, 6.17), kmv(49.66, 49.55), kmv(230, 190)), cam(kmv(6.7, 6.17), kmv(49.65, 49.57), kmv(180, 150))
SEA_A, SEA_B = cam(kmv(30.4, 29.65), 43.95, kmv(420, 330)), cam(kmv(30.1, 29.62), 43.95, kmv(350, 285))
SCENES = [
    dict(id='open', t0=0.0, t1=S('c0a'), a=cam(kmv(7.0, 6.17), 49.7, kmv(420, 330)), b=cam(kmv(6.8, 6.17), 49.68, kmv(360, 290))),
    dict(id='incoming', t0=S('c0a'), t1=S('title'), a=IN_A, b=IN_B),
    dict(id='title', t0=S('title'), t1=S('ch1'), card=True),
]
# chapter card, then one or more scenes: (id, first line, camera a, camera b)
_CH = [('ch1', [('andoya', 'n1', cam(kmv(19.0, 16.5), kmv(68.6, 68.5), kmv(1500, 1200)), cam(kmv(18.0, 16.3), kmv(68.8, 68.8), kmv(1250, 1000))),
                ('radar95', 'n3', cam(kmv(33.0, 29.0), kmv(66.8, 67.5), kmv(2300, 1900)), cam(kmv(32.0, 28.5), 66.5, kmv(2050, 1700))),
                ('wait95', 'n5', cam(kmv(29.0, 24.0), kmv(70.5, 71.0), kmv(2200, 1800)), cam(kmv(27.0, 22.0), kmv(71.0, 71.6), kmv(1950, 1600)))]),
       ('ch2', [('trains', 'n7', EAST_A, EAST_B),
                ('call', 'n8', cam(kmv(16.0, 12.5), 50.0, kmv(3600, 3400)), cam(kmv(17.0, 13.5), 50.2, kmv(3350, 3200))),
                ('who', 'n11', EU_A, EU_B)]),
       ('ch3', [('fig', 'n12', cam(kmv(9.0, 8.5), 47.5, kmv(2300, 1900)), cam(kmv(8.5, 8.0), 47.6, kmv(2050, 1700))),
                ('ship64', 'n13', cam(kmv(8.0, 6.0), 40.5, kmv(2700, 2300)), cam(kmv(9.0, 7.5), 40.5, kmv(2450, 2100))),
                ('door68', 'n15', cam(kmv(13.0, 11.0), 50.0, kmv(3900, 3600)), cam(kmv(14.0, 12.0), 50.2, kmv(3600, 3350))),
                ('now', 'n17', EU_A, EU_B)]),
       ('ch4', [('paris', 'n18', cam(2.50, 48.86, kmv(130, 110)), cam(2.44, 48.86, kmv(105, 90))),
                ('bombtv', 'tv1a', EU_A, EU_B),
                ('warsaw', 'n21', cam(kmv(10.5, 10.0), 51.8, kmv(2200, 1850)), cam(kmv(9.5, 9.5), 51.9, kmv(2000, 1700))),
                ('share', 'n23', cam(kmv(18.0, 17.0), 46.5, kmv(3500, 3200)), cam(kmv(17.0, 16.0), 47.2, kmv(3250, 3000))),
                ('train1', 'n25', EAST_A, EAST_B)]),
       ('ch5', [('lux', 'n26', LUX_A, LUX_B),
                ('ruta', 'n30', cam(kmv(26.0, 25.28), kmv(54.75, 54.62), kmv(330, 260)), cam(kmv(25.8, 25.28), kmv(54.73, 54.64), kmv(270, 215)))]),
       ('ch6', [('poland25', 'n33', cam(kmv(23.5, 22.5), 51.8, kmv(1200, 1000)), cam(kmv(23.0, 22.2), 51.9, kmv(1050, 880))),
                ('ukr', 'n34', cam(kmv(32.0, 31.0), 49.2, kmv(1700, 1450)), cam(kmv(31.5, 30.8), 49.3, kmv(1500, 1280))),
                ('wall', 'n36', cam(kmv(29.0, 26.5), 55.5, kmv(4300, 3300)), cam(kmv(28.0, 26.0), 55.3, kmv(3900, 3000))),
                ('geese', 'n37', cam(kmv(27.9, 27.4), 56.5, kmv(430, 360)), cam(kmv(27.8, 27.35), 56.52, kmv(360, 300))),
                ('swarm', 'n39', cam(kmv(26.4, 25.6), 54.0, kmv(820, 680)), cam(kmv(26.0, 25.4), 54.0, kmv(720, 600)))]),
       ('ch7', [('game25', 'n40', cam(kmv(24.6, 23.6), 54.6, kmv(620, 520)), cam(kmv(24.3, 23.5), 54.6, kmv(540, 450))),
                ('game35', 'n43', EU_A, EU_B)]),
       ('ch8', [('alarm', 'n46', IN_A, IN_B),
                ('room', 'n48', LUX_A, LUX_B),
                ('memory', 'n51', cam(kmv(25.0, 24.2), 55.2, kmv(700, 600)), cam(kmv(24.8, 24.1), 55.2, kmv(620, 520))),
                ('askwall', 'n52', cam(kmv(18.0, 16.5), 53.4, kmv(2300, 2000)), cam(kmv(17.5, 16.2), 53.4, kmv(2100, 1800))),
                ('count', 'n53', IN_B, IN_A),
                ('dawn', 'n55', cam(kmv(21.3, 21.0), 52.23, kmv(160, 130)), cam(kmv(21.2, 21.0), 52.23, kmv(135, 110)))]),
       ('ch9', [('file', 'n56', LUX_B, LUX_A),
                ('norad', 'n57', cam(kmv(-99.0, -103.0), 40.0, kmv(3900, 3000)), cam(kmv(-100.5, -104.0), 39.8, kmv(3500, 2700))),
                ('ghost', 'n58', IN_A, IN_B),
                ('answer', 'le1', cam(kmv(24.0, 23.0), 53.5, kmv(3400, 3000)), cam(kmv(26.0, 25.0), 54.0, kmv(3100, 2700)))]),
       ('ch10', [('shield', 'n61', SEA_A, SEA_B),
                 ('subs', 'n63', SEA_B, cam(kmv(30.0, 29.62), 43.95, kmv(300, 255))),
                 ('vil2', 'n66', cam(kmv(25.6, 25.28), 54.68, kmv(150, 125)), cam(kmv(25.5, 25.28), 54.685, kmv(125, 105))),
                 ('phone', 'n67', cam(kmv(-12.0, -22.0), kmv(57.0, 55.5), kmv(5600, 5300)), cam(kmv(-16.0, -24.0), kmv(58.0, 56.5), kmv(5100, 5000))),
                 ('poll', 'n68', EU_B, EU_A)])]
for k, (ch, subs) in enumerate(_CH):
    nxt = _CH[k + 1][0] if k + 1 < len(_CH) else None
    SCENES.append(dict(id=ch, t0=S(ch), t1=S(subs[0][1]), card=True))
    for q, (sid, first, a, b) in enumerate(subs):
        end = S(subs[q + 1][1]) if q + 1 < len(subs) else (S(nxt) if nxt else TOTAL + 1)
        if q + 1 < len(subs) and subs[q + 1][0] == 'bombtv': end = S('tv1a') - 0.35
        t0_ = S(first) - (0.35 if sid == 'bombtv' else 0)
        SCENES.append(dict(id=sid, t0=t0_, t1=end, a=a, b=b, poi=None))
