# ------------------------------------------------------------------ places
PARIS = (2.35, 48.86); BERLIN = (13.40, 52.52); CONST = (28.65, 44.17); VILNIUS = (25.28, 54.69); WARSAW = (21.01, 52.23)
LONDON = (-0.12, 51.50); OSLO = (10.75, 59.91); ANKARA = (32.86, 39.93); STOCKHOLM = (18.07, 59.33); BUCH = (26.10, 44.43)
ILELONGUE = (-4.51, 48.305); GOULET = (-4.66, 48.335); FASLANE = (-4.82, 56.07); STDIZIER = (4.90, 48.64); LASK = (19.18, 51.55)
KGD = (20.50, 54.71); TROMSO = (18.95, 69.65); DROP = (23.5, 73.0); BOOM = (39.0, 74.3)
ROUTE = [STDIZIER, (4.2, 52.5), (3.0, 56.5), (3.0, 61.0), (6.5, 65.5), (12.5, 69.5), (18.0, 71.8), DROP]
ALL = list(COUNTRIES.keys())


def kmv(h, v): return v if V else h


SCENES = [
    dict(id='open', t0=0.0, t1=S('title'), a=cam(25.0, 72.3, kmv(1900, 1500)), b=cam(31.0, 73.0, kmv(1600, 1250))),
    dict(id='title', t0=S('title'), t1=S('ch1'), card=True),
]
_CH = [('ch1', 'n1', 'umbrella', cam(21.0, 52.0, kmv(2000, 1900)), cam(16.0, 49.5, kmv(3300, 3000)), None),
       ('ch2', 'n7', 'button', cam(-4.0, 48.4, kmv(800, 760)), cam(9.0, 53.5, kmv(3700, 3300)), None),
       ('ch3', 'n14', 'offer', cam(2.8, 48.9, kmv(900, 850)), cam(kmv(11.5, 11.0), 50.6, kmv(2100, 2300)), None),
       ('ch4', 'n20', 'london', cam(-0.6, 52.0, kmv(1000, 950)), cam(4.0, 52.8, kmv(3000, 2700)), None),
       ('ch5', 'n26', 'harbour', cam(-4.57, 48.33, kmv(110, 80)), cam(-4.72, 48.32, kmv(150, 110)), None),
       ('ch6', 'n31', 'ultimatum', cam(20.5, 54.4, kmv(900, 850)), cam(11.5, 51.6, kmv(2500, 2200)), None),
       ('ch7', 'n37', 'bunker', cam(2.32, 48.87, kmv(260, 240)), cam(2.34, 48.86, kmv(170, 150)), None),
       ('ch8', 'n45', 'flight', cam(6.0, 57.0, kmv(3600, 3000)), cam(27.0, 72.4, kmv(2300, 1900)), None),
       ('ch9', 'n52', 'morning', cam(27.0, 72.3, kmv(2400, 2000)), cam(21.0, 58.5, kmv(4600, 4000)), None),
       ('ch10', 'n59', 'warsaw', cam(20.5, 52.1, kmv(1200, 1100)), cam(22.0, 50.0, kmv(3900, 3500)), None)]
