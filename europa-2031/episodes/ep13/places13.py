# ------------------------------------------------------------------ places
MOSCOW = (37.62, 55.75); BRUX = (4.37, 50.84); LUXB = (6.17, 49.64); CONST = (28.65, 44.17); WASH = (-77.04, 38.90)
TAIC, TAIPEI, KAOH = (120.50, 24.27), (121.56, 25.04), (120.28, 22.60); KINM, XIAM, MATSU = (118.36, 24.45), (118.10, 24.52), (119.95, 26.16); BEIJ, SHANG = (116.40, 39.90), (121.47, 31.23)
LOPN = (88.70, 41.60); GUAM, YOKO = (144.80, 13.45), (139.67, 35.29); FLT = (130.6, 23.6)                      # the fleet stops about 900 km east of Taiwan
KOLA, CALY, NZ, CHB = (33.4, 69.35), (36.0, 72.6), (54.6, 73.3), (54.7, 70.7)


def kmv(h, v): return v if V else h


TW_A, TW_B = cam(kmv(118.9, 120.0), kmv(24.1, 24.0), kmv(640, 560)), cam(kmv(119.2, 120.1), kmv(24.1, 24.0), kmv(560, 500))
PAC_A, PAC_B = cam(kmv(133.0, 131.0), kmv(21.5, 21.5), kmv(5200, 4000)), cam(kmv(131.0, 129.0), kmv(22.0, 22.0), kmv(4500, 3600))
BAR_A, BAR_B = cam(kmv(31.0, 25.0), kmv(71.8, 70.4), kmv(2100, 1700)), cam(kmv(32.5, 26.5), kmv(71.8, 70.5), kmv(1850, 1520))
LUX_A, LUX_B = cam(kmv(6.9, 6.17), kmv(49.66, 49.55), kmv(230, 190)), cam(kmv(6.7, 6.17), kmv(49.65, 49.57), kmv(180, 150))
FLAT = cam(0, 0, 2000)
ART = ('open', 'tanks', 'knives', 'night7', 'boats', 'valve', 'pier', 'antenna', 'b59', 'nobody', 'hunt', 'surface', 'answer', 'pier2')      # drawn scenes: no map underneath
SCENES = [
    dict(id='open', t0=0.0, t1=S('title'), a=FLAT, b=FLAT),
    dict(id='title', t0=S('title'), t1=S('ch1'), card=True),
]
_CH = [('ch1', [('strait', 'n1', TW_A, TW_B),
                ('tanks', 'n4', FLAT, FLAT)]),
       ('ch2', [('kinmen', 'n6', cam(kmv(118.12, 118.24), kmv(24.45, 24.45), kmv(66, 58)), cam(kmv(118.16, 118.25), kmv(24.45, 24.45), kmv(56, 50))),
                ('plan58', 'n8', cam(kmv(116.5, 119.0), kmv(27.6, 29.3), kmv(1500, 1150)), cam(kmv(116.8, 119.1), kmv(27.6, 29.3), kmv(1330, 1050))),
                ('knives', 'n10', FLAT, FLAT)]),
       ('ch3', [('matsu', 'n11', cam(kmv(120.0, 120.85), kmv(25.75, 25.72), kmv(270, 230)), cam(kmv(120.1, 120.85), kmv(25.75, 25.72), kmv(240, 210))),
                ('silent', 'n13', cam(kmv(126.5, 126.5), kmv(21.5, 21.5), kmv(2900, 2700)), cam(kmv(127.5, 127.5), kmv(21.0, 21.0), kmv(2600, 2450))),
                ('chips', 'n15', kmv(cam(121.4, 24.1, 640), TW_B), kmv(cam(121.3, 24.1, 580), TW_A))]),
       ('ch4', [('night7', 'n16', FLAT, FLAT),
                ('fleetin', 'tv1a', PAC_A, PAC_B),
                ('nineteen', 'n19', cam(kmv(110, 108), kmv(33, 33), kmv(5600, 4600)), cam(kmv(103, 101), kmv(36, 36), kmv(4700, 4000)))]),
       ('ch5', [('lopnur', 'n20', cam(kmv(86.0, 88.7), kmv(41.4, 41.2), kmv(1750, 1300)), cam(kmv(86.6, 88.7), kmv(41.4, 41.2), kmv(1520, 1150))),
                ('tally', 'n22', cam(kmv(70, 80), kmv(47, 50), kmv(6800, 5600)), cam(kmv(75, 85), kmv(47, 50), kmv(6300, 5200))),
                ('sentence', 'n24', cam(kmv(106, 111), kmv(32.0, 26.0), kmv(4300, 4700)), cam(kmv(110, 113), kmv(31.0, 25.5), kmv(3900, 4400)))]),
       ('ch6', [('dark', 'n26', cam(kmv(119.6, 120.6), kmv(24.6, 24.4), kmv(1150, 900)), cam(kmv(119.8, 120.7), kmv(24.5, 24.3), kmv(1000, 800))),
                ('boats', 'n27', FLAT, FLAT),
                ('deal', 'n30', cam(kmv(124.0, 124.5), kmv(23.6, 23.4), kmv(1500, 1350)), cam(kmv(124.6, 125.0), kmv(23.6, 23.4), kmv(1380, 1250))),
                ('valve', 'n31', FLAT, FLAT)]),
       ('ch7', [('pier', 'n32', FLAT, FLAT),
                ('barents', 'n35', BAR_A, BAR_B),
                ('antenna', 'n37', FLAT, FLAT)]),
       ('ch8', [('cuba62', 'n38', cam(kmv(-75.0, -72.0), kmv(26.0, 26.0), kmv(2700, 2400)), cam(kmv(-73.5, -71.0), kmv(26.2, 26.2), kmv(2400, 2200))),
                ('b59', 'n39', FLAT, FLAT),
                ('coral57', 'n41', cam(kmv(52.5, 54.5), kmv(71.9, 71.8), kmv(900, 700)), cam(kmv(53.2, 54.6), kmv(71.5, 71.4), kmv(720, 580))),
                ('nobody', 'n42', FLAT, FLAT)]),
       ('ch9', [('hunt', 'n43', FLAT, FLAT),
                ('surface', 'n46', FLAT, FLAT),
                ('trace', 'n47', BAR_B, BAR_A)]),
       ('ch10', [('room', 'n48', LUX_A, LUX_B),
                 ('answer', 'n52', FLAT, FLAT),
                 ('novaya', 'n53', cam(kmv(46.0, 52.0), kmv(72.6, 72.6), kmv(1700, 1300)), cam(kmv(47.5, 53.0), kmv(72.8, 72.8), kmv(1500, 1180))),
                 ('seven', 'n54', cam(kmv(52, 56), kmv(63.5, 64.0), kmv(4700, 4300)), cam(kmv(54, 57), kmv(63.8, 64.2), kmv(4450, 4100))),
                 ('pier2', 'n55', FLAT, FLAT),
                 ('poll', 'n56', cam(kmv(22, 24), kmv(62, 62), kmv(3400, 3300)), cam(kmv(24, 25), kmv(63, 63), kmv(3100, 3000)))])]
for k, (ch, subs) in enumerate(_CH):
    nxt = _CH[k + 1][0] if k + 1 < len(_CH) else None
    SCENES.append(dict(id=ch, t0=S(ch), t1=S(subs[0][1]), card=True))
    for q, (sid, first, a, b) in enumerate(subs):
        end = S(subs[q + 1][1]) if q + 1 < len(subs) else (S(nxt) if nxt else TOTAL + 1)
        if q + 1 < len(subs) and subs[q + 1][0] == 'fleetin': end = S('tv1a') - 0.35
        t0_ = S(first) - (0.35 if sid == 'fleetin' else 0)
        SCENES.append(dict(id=sid, t0=t0_, t1=end, a=a, b=b, poi=None))
