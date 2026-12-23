# ------------------------------------------------------------------ places
PARIS = (2.35, 48.86); CONST = (28.65, 44.17); VILNIUS = (25.28, 54.69); WARSAW = (21.01, 52.23); BREST = (-4.49, 48.39)
ILELONGUE = (-4.51, 48.305); STDIZIER = (4.90, 48.64); LASK = (19.18, 51.55); LILLE = (3.06, 50.63); MOSCOW = (37.62, 55.75)
ALL = list(COUNTRIES.keys())


def kmv(h, v): return v if V else h


SCENES = [
    dict(id='open', t0=0.0, t1=S('title'), a=cam(2.4, kmv(47.4, 47.0), kmv(1250, 1180)), b=cam(2.35, 48.3, kmv(820, 800))),
    dict(id='title', t0=S('title'), t1=S('ch1'), card=True),
]
FR_A, FR_B = cam(kmv(4.4, 2.5), kmv(46.4, 46.5), kmv(1220, 1130)), cam(kmv(4.0, 2.4), 46.6, kmv(1120, 1060))
# chapter card, then one or more scenes: (id, first line, camera a, camera b)
_CH = [('ch1', [('rally', 'n1', cam(2.35, 48.86, kmv(320, 300)), cam(2.35, 48.75, kmv(520, 500))),
                ('europe', 'n4', cam(9.0, 49.5, kmv(2500, 2300)), cam(kmv(17.0, 14.5), 50.5, kmv(3000, 2700)))]),
       ('ch2', [('brest', 'n7', cam(-4.50, 48.36, kmv(60, 50)), cam(-4.35, 48.37, kmv(110, 90))),
                ('signs', 'n11', FR_A, FR_B)]),
       ('ch3', [('oldno', 'n13', FR_A, FR_B)]),
       ('ch4', [('round1', 'n19', FR_A, FR_B)]),
       ('ch5', [('warsaw', 'n24', cam(20.5, 52.1, kmv(1000, 900)), cam(kmv(14.5, 12.5), 50.8, kmv(1900, 1900))),
                ('posters', 'n28', cam(2.4, 48.86, kmv(260, 240)), cam(2.6, 48.8, kmv(420, 400)))]),
       ('ch6', [('debate', 'n31', cam(kmv(17.5, 17.0), 52.6, kmv(1500, 1400)), cam(kmv(14.5, 14.0), 51.6, kmv(2100, 2000)))]),
       ('ch7', [('voice', 'n37', FR_B, FR_A),
                ('vilnius', 'n43', cam(25.28, 54.69, kmv(90, 80)), cam(25.0, 54.7, kmv(170, 150)))]),
       ('ch8', [('sunday', 'n45', FR_A, FR_B),
                ('lille', 'n48', cam(3.06, 50.60, kmv(110, 95)), cam(3.0, 50.2, kmv(300, 280)))]),
       ('ch9', [('count', 'n51', cam(kmv(-1.2, 2.5), 46.4, kmv(1290, 1130)), cam(kmv(-0.7, 2.4), 46.5, kmv(1240, 1060))),
                ('final', 'n55', cam(kmv(-1.7, 0.6), kmv(47.2, 47.6), kmv(1080, 960)), cam(kmv(-0.7, 2.4), 46.6, kmv(1220, 1080)))]),
       ('ch10', [('codes', 'n61', cam(2.33, 48.86, kmv(130, 115)), cam(2.36, 48.85, kmv(210, 190))),
                 ('union', 'n64', cam(kmv(17.0, 15.0), 50.5, kmv(2600, 2400)), cam(kmv(21.0, 17.0), 50.5, kmv(3500, 3500)))])]
for k, (ch, subs) in enumerate(_CH):
    nxt = _CH[k + 1][0] if k + 1 < len(_CH) else None
    SCENES.append(dict(id=ch, t0=S(ch), t1=S(subs[0][1]), card=True))
    for q, (sid, first, a, b) in enumerate(subs):
        end = S(subs[q + 1][1]) if q + 1 < len(subs) else (S(nxt) if nxt else TOTAL + 1)
        SCENES.append(dict(id=sid, t0=S(first), t1=end, a=a, b=b, poi=None))
