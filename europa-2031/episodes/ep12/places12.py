# ------------------------------------------------------------------ places
PARIS = (2.35, 48.86); MOSCOW = (37.62, 55.75); BRUX = (4.37, 50.84); LUXB = (6.17, 49.64); LONDON = (-0.13, 51.51); COPEN = (12.57, 55.68); WASH = (-77.04, 38.90); CONST = (28.65, 44.17)
NUUK = (-51.72, 64.18); THULE = (-68.70, 76.53); CENTURY = (-61.13, 77.17); SABINE = (-19.0, 74.57); SCORES = (-21.97, 70.48); KANGER = (-50.71, 67.01); NARSAR = (-45.43, 61.16); MESTER = (-23.93, 72.23)
ALL = list(COUNTRIES.keys())


def kmv(h, v): return v if V else h


EU_A, EU_B = cam(kmv(18.0, 14.5), 50.5, kmv(3500, 3300)), cam(kmv(16.5, 13.5), 50.2, kmv(3250, 3100))
GR_A, GR_B = cam(kmv(-34.0, -42.0), kmv(71.0, 71.5), kmv(3000, 2100)), cam(kmv(-36.0, -42.0), kmv(71.3, 71.8), kmv(2700, 1900))
ATL_A, ATL_B = cam(kmv(-22.0, -24.0), kmv(58.5, 58.0), kmv(4300, 3700)), cam(kmv(-24.0, -25.0), kmv(59.2, 58.5), kmv(3900, 3450))
WA_A, WA_B = cam(kmv(-42.0, -48.0), kmv(56.0, 55.0), kmv(5200, 4200)), cam(kmv(-44.0, -50.0), kmv(56.5, 55.5), kmv(4700, 3900))
NK_A, NK_B = cam(kmv(-51.62, -51.75), kmv(64.21, 64.17), kmv(70, 56)), cam(kmv(-51.66, -51.75), kmv(64.20, 64.17), kmv(56, 46))
LUX_A, LUX_B = cam(kmv(6.9, 6.17), kmv(49.66, 49.55), kmv(230, 190)), cam(kmv(6.7, 6.17), kmv(49.65, 49.57), kmv(180, 150))
FLAT = cam(0, 0, 2000)
ART = ('open', 'iceworm', 'kitchen', 'closing', 'count4', 'voice', 'lie', 'xmas', 'order', 'kitchen2')      # drawn scenes: no map underneath
SCENES = [
    dict(id='open', t0=0.0, t1=S('title'), a=FLAT, b=FLAT),
    dict(id='title', t0=S('title'), t1=S('ch1'), card=True),
]
_CH = [('ch1', [('ring', 'n1', cam(kmv(8.0, 2.0), kmv(56.0, 56.0), kmv(4300, 4100)), ATL_A),
                ('wash', 'n4', WA_A, WA_B)]),
       ('ch2', [('occ41', 'n6', cam(kmv(-34.0, -34.0), kmv(58.0, 57.0), kmv(5000, 4900)), cam(kmv(-36.0, -36.0), kmv(58.5, 57.5), kmv(4600, 4500))),
                ('sledge', 'n8', cam(kmv(-15.0, -20.5), kmv(74.2, 74.2), kmv(900, 720)), cam(kmv(-16.0, -20.5), kmv(74.4, 74.4), kmv(780, 620))),
                ('gold', 'n10', GR_A, GR_B)]),
       ('ch3', [('century', 'n11', cam(kmv(-69.0, -64.5), 76.8, kmv(620, 480)), cam(kmv(-68.0, -64.0), 76.9, kmv(540, 400))),
                ('iceworm', 'n12', FLAT, FLAT),
                ('bomber', 'n14', cam(kmv(-70.6, -69.4), 76.52, kmv(110, 90)), cam(kmv(-70.2, -69.4), 76.52, kmv(95, 75))),
                ('white', 'n15', GR_A, GR_B)]),
       ('ch4', [('jan26', 'n16', ATL_A, ATL_B),
                ('runways', 'n18', cam(kmv(-49.5, -51.2), kmv(65.6, 65.6), kmv(760, 560)), cam(kmv(-49.8, -51.2), kmv(65.6, 65.6), kmv(680, 500))),
                ('deal26', 'n20', GR_A, GR_B),
                ('poll26', 'n21', NK_A, NK_B)]),
       ('ch5', [('stadium', 'n23', NK_B, cam(kmv(-51.66, -51.73), kmv(64.19, 64.17), kmv(44, 36))),
                ('vote', 'n24', GR_A, GR_B),
                ('result', 'tv1a', ATL_A, ATL_B),
                ('party', 'n27', cam(kmv(-51.66, -51.72), 64.175, kmv(34, 28)), cam(kmv(-51.68, -51.72), 64.177, kmv(27, 23)))]),
       ('ch6', [('offer', 'n29', GR_A, GR_B),
                ('kitchen', 'n32', FLAT, FLAT),
                ('south', 'n33', cam(kmv(-50.0, -57.5), kmv(70.6, 70.6), kmv(2100, 1500)), cam(kmv(-49.0, -56.5), kmv(69.8, 69.8), kmv(1850, 1300)))]),
       ('ch7', [('call3', 'n34', ATL_B, ATL_A),
                ('council', 'n35', EU_A, EU_B),
                ('three', 'n37', cam(kmv(-10.0, -12.0), kmv(56.0, 55.5), kmv(4700, 4500)), cam(kmv(-14.0, -16.0), kmv(57.0, 56.5), kmv(4300, 4100))),
                ('flowers', 'n39', cam(kmv(14.0, 8.0), kmv(56.0, 56.0), kmv(5200, 4900)), cam(kmv(10.0, 4.0), kmv(56.5, 56.5), kmv(4800, 4600)))]),
       ('ch8', [('dusk', 'n41', NK_A, NK_B),
                ('block', 'n42', NK_B, cam(kmv(-51.78, -51.86), kmv(64.15, 64.13), kmv(40, 32))),
                ('closing', 'n43', FLAT, FLAT),
                ('west', 'n45', LUX_A, LUX_B),
                ('count4', 'n47', FLAT, FLAT)]),
       ('ch9', [('voice', 'n48', FLAT, FLAT),
                ('lie', 'n50', FLAT, FLAT),
                ('berg', 'n54', cam(kmv(-51.78, -51.86), kmv(64.15, 64.13), kmv(38, 30)), cam(kmv(-51.74, -51.80), kmv(64.16, 64.14), kmv(58, 46)))]),
       ('ch10', [('xmas', 'n55', FLAT, FLAT),
                 ('moscow2', 'n57', cam(kmv(4.0, 0.0), kmv(58.0, 57.5), kmv(5600, 5300)), cam(kmv(2.0, -2.0), kmv(58.5, 58.0), kmv(5200, 5000))),
                 ('order', 'n58', FLAT, FLAT),
                 ('kitchen2', 'n60', FLAT, FLAT),
                 ('last', 'n61', WA_B, cam(kmv(-46.0, -52.0), kmv(53.0, 52.0), kmv(6200, 5200))),
                 ('poll', 'n62', GR_B, GR_A)])]
for k, (ch, subs) in enumerate(_CH):
    nxt = _CH[k + 1][0] if k + 1 < len(_CH) else None
    SCENES.append(dict(id=ch, t0=S(ch), t1=S(subs[0][1]), card=True))
    for q, (sid, first, a, b) in enumerate(subs):
        end = S(subs[q + 1][1]) if q + 1 < len(subs) else (S(nxt) if nxt else TOTAL + 1)
        if q + 1 < len(subs) and subs[q + 1][0] == 'result': end = S('tv1a') - 0.35
        t0_ = S(first) - (0.35 if sid == 'result' else 0)
        SCENES.append(dict(id=sid, t0=t0_, t1=end, a=a, b=b, poi=None))
