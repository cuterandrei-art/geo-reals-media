# ------------------------------------------------------------------ places
MOSCOW = (37.62, 55.75); LUXB = (6.17, 49.64); BUDA = (19.05, 47.50); LOND = (-0.13, 51.50); PERTH, CANB = (115.86, -31.95), (149.13, -35.28)
BASE, BRDG, SLO = (19.75, 46.92), (18.93, 46.81), (15.60, 46.10); KYIV, CHIS = (30.52, 50.45), (28.86, 47.01); QUEB, OTTA, EDMO = (-71.21, 46.81), (-75.70, 45.42), (-113.49, 53.55)


def kmv(h, v): return v if V else h


FLAT = cam(0, 0, 2000)
HU_A, HU_B = cam(kmv(20.4, 19.4), kmv(47.15, 47.05), kmv(820, 640)), cam(kmv(20.2, 19.4), kmv(47.15, 47.05), kmv(740, 590))
ART = ('open', 'ride', 'pill', 'night', 'doors', 'kitchen', 'mbox', 'bridge', 'day', 'river', 'stairs', 'photos', 'boat', 'river2', 'swans')      # drawn scenes: no map underneath
SCENES = [
    dict(id='open', t0=0.0, t1=S('title'), a=FLAT, b=FLAT),
    dict(id='title', t0=S('title'), t1=S('ch1'), card=True),
]
_CH = [('ch1', [('seven', 'n1', cam(kmv(17.0, 14.5), kmv(48.5, 47.5), kmv(5000, 4000)), cam(kmv(17.5, 15.5), kmv(47.8, 47.0), kmv(4500, 3700))),
                ('ride', 'n2', FLAT, FLAT),
                ('pill', 'n3', FLAT, FLAT),
                ('article', 'n4', HU_A, HU_B)]),
       ('ch2', [('waus', 'n6', cam(kmv(132.0, 130.0), kmv(-27.0, -27.0), kmv(5600, 4600)), cam(kmv(130.0, 128.0), kmv(-27.0, -27.0), kmv(5000, 4200))),
                ('voyage', 'n7', cam(kmv(70.0, 62.0), kmv(16.0, 14.0), kmv(16500, 14000)), cam(kmv(66.0, 60.0), kmv(18.0, 14.0), kmv(15500, 13500)))]),
       ('ch3', [('base', 'n10', HU_A, HU_B),
                ('ukr94', 'n12', cam(kmv(36.0, 34.0), kmv(51.0, 51.0), kmv(2900, 2400)), cam(kmv(36.5, 34.5), kmv(51.2, 51.2), kmv(2600, 2200))),
                ('bud94', 'n14', cam(kmv(20.2, 19.05), kmv(47.45, 47.45), kmv(360, 260)), cam(kmv(20.0, 19.05), kmv(47.45, 47.45), kmv(310, 230)))]),
       ('ch4', [('night', 'n16', FLAT, FLAT), ('doors', 'n18', FLAT, FLAT), ('kitchen', 'n19', FLAT, FLAT)]),
       ('ch5', [('moldova', 'n21', cam(kmv(34.5, 32.0), kmv(50.8, 50.8), kmv(2500, 2100)), cam(kmv(34.0, 32.0), kmv(50.6, 50.6), kmv(2250, 1950))),
                ('mbox', 'n23', FLAT, FLAT),
                ('mcount', 'n24', cam(kmv(29.9, 28.6), kmv(47.0, 47.0), kmv(720, 560)), cam(kmv(29.7, 28.6), kmv(47.0, 47.0), kmv(640, 500))),
                ('next', 'n26', cam(kmv(25.0, 24.5), kmv(47.2, 47.2), kmv(1900, 1500)), cam(kmv(21.0, 19.6), kmv(47.2, 47.2), kmv(1150, 900)))]),
       ('ch6', [('convoy', 'n27', cam(kmv(18.6, 18.4), kmv(46.85, 46.65), kmv(560, 440)), cam(kmv(18.7, 18.6), kmv(46.85, 46.70), kmv(480, 390))),
                ('bridge', 'n30', FLAT, FLAT)]),
       ('ch7', [('quebec', 'n35', cam(kmv(-62.0, -70.0), kmv(52.0, 52.0), kmv(4400, 3000)), cam(kmv(-63.0, -70.5), kmv(51.6, 51.6), kmv(4000, 2800))),
                ('clear', 'n38', cam(kmv(-88.0, -88.0), kmv(56.0, 56.0), kmv(6600, 5600)), cam(kmv(-90.0, -90.0), kmv(56.0, 56.0), kmv(6100, 5200))),
                ('alberta', 'n39', cam(kmv(-106.0, -114.5), kmv(54.6, 54.0), kmv(2900, 2100)), cam(kmv(-107.0, -114.5), kmv(54.6, 54.0), kmv(2600, 1950)))]),
       ('ch8', [('day', 'n40', FLAT, FLAT), ('count', 'n42', kmv(HU_A, cam(19.4, 47.62, 640)), kmv(HU_B, cam(19.4, 47.62, 590))), ('river', 'n44', FLAT, FLAT)]),
       ('ch9', [('stairs', 'n45', FLAT, FLAT), ('photos', 'n49', FLAT, FLAT),
                ('moscow', 'ru1', cam(kmv(33.0, 34.0), kmv(52.6, 52.6), kmv(2700, 2200)), cam(kmv(34.5, 35.0), kmv(53.4, 53.4), kmv(2400, 2000)))]),
       ('ch10', [('boat', 'n51', FLAT, FLAT), ('river2', 'n52', FLAT, FLAT), ('swans', 'n54', FLAT, FLAT),
                 ('poll', 'n56', cam(kmv(22, 20.5), kmv(49.0, 47.6), kmv(2700, 2300)), cam(kmv(21.5, 20.0), kmv(48.4, 47.5), kmv(2300, 1900)))])]
for k, (ch, subs) in enumerate(_CH):
    nxt = _CH[k + 1][0] if k + 1 < len(_CH) else None
    SCENES.append(dict(id=ch, t0=S(ch), t1=S(subs[0][1]), card=True))
    for q, (sid, first, a, b) in enumerate(subs):
        end = S(subs[q + 1][1]) if q + 1 < len(subs) else (S(nxt) if nxt else TOTAL + 1)
        SCENES.append(dict(id=sid, t0=S(first), t1=end, a=a, b=b, poi=None))
