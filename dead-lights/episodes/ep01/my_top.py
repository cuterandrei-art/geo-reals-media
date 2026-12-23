# ================================================================== DEAD LIGHTS · EPISODE 1 · 72 HOURS
BORDER = (92, 104, 128)
BLUE, REDC, ORANGE, CYAN = (45, 105, 225), (215, 38, 32), (235, 125, 35), (80, 220, 230)
AMB, ALARM, GREEN, GREY = (240, 170, 70), (235, 64, 52), (110, 220, 140), (150, 158, 172)
P = 30 if V else 26


#GENERIC#


def kmv(h, v): return v if V else h


CH_COL.update({'VLAANDEREN LIVE': (230, 190, 30)})
RIVERS = _load_rivers()
YY, XX = np.mgrid[0:H, 0:W]
VIG = (1 - 0.45 * np.clip(((XX - W / 2) / (W * 0.75)) ** 2 + ((YY - H * 0.55) / (H * 0.8)) ** 2, 0, 1)).astype(np.float32)
VIG = np.dstack([VIG] * 3)
del XX, YY
ALL = list(COUNTRIES.keys())

# ------------------------------------------------------------------ outbreak model (model.py)
_m = np.load(os.path.join(HERE, 'arrival.npz'))
ARR, AX, AY = _m['arr'].astype(np.float32), int(_m['x0']), int(_m['y0'])
ARR = np.where(ARR > 400, 400, ARR).astype(np.float32)
_s = cv2.GaussianBlur(np.minimum(ARR, 80), (0, 0), 0.8); ARR = np.where(ARR < 80, _s, ARR)
STATS = json.load(open(os.path.join(HERE, 'stats.json')))
TOWNS = sorted(STATS['towns'], key=lambda q: q[4])
_ta = np.array([q[4] for q in TOWNS]); _tp = np.cumsum([q[3] for q in TOWNS]); _tb = np.cumsum([q[3] >= 1e6 for q in TOWNS])
DARK = 3.6           # days until the power fails behind the front
BIG = [q for q in STATS['towns'] if q[3] >= 1.0e6 and q[1] < 40 and q[2] > 35.5]


def people(d):
    k = int(np.searchsorted(_ta, d, 'right'))
    if k == 0: return 0.0
    v = _tp[k - 1]
    if k < len(_ta) and d > 4:      # smooth between towns
        v += (_tp[k] - _tp[k - 1]) * np.clip((d - _ta[k - 1]) / max(_ta[k] - _ta[k - 1], 1e-6), 0, 1) * 0.9
    return float(v)


def bigs(d):
    k = int(np.searchsorted(_ta, d, 'right')); return int(_tb[k - 1]) if k else 0


T_BLACK = S('n32') + 2.2
T_FERRY = S('n38') + 0.2
T_CLOSE = W_('n23', 'closed', 0.55)
T_OPEN = W_('n31', 'opens', 0.35)
T_POLL = S('n39') + 0.2
# simulation day at video time t (piecewise linear)
DAYS = [(0.0, 0.5), (0.5, 0.5), (E('c0a') + 0.2, 28.0), (S('ch1') - 0.01, 28.0),
        (S('ch1'), 0.09), (S('ch2') - 0.01, 0.14), (S('ch2'), 0.19), (S('n8'), 0.24), (S('n9'), 0.354), (S('ch3') - 0.01, 0.37),
        (S('ch3'), 1.30), (S('n11'), 1.327), (S('n12') + 2.0, 1.36), (S('n13') + 1, 1.45), (S('ch4') - 0.01, 1.52),
        (S('ch4'), 1.875), (S('n18') - 0.02, 1.9), (S('n18') - 0.01, 1.0), (W_('n18', 'Fourteen', 0.25), 1.05), (W_('n18', 'Fourteen', 0.25) + 1.2, 2.0),
        (W_('n18', 'More', 0.6), 2.0), (W_('n18', 'More', 0.6) + 1.6, 3.0), (S('ch5') - 0.01, 3.0),
        (S('ch5'), 2.25), (S('de1'), 2.5), (S('n22'), 3.1), (E('n22'), 3.9), (S('ch6') - 0.01, 3.9),
        (S('ch6'), 2.96), (S('ch7') - 0.01, 2.99), (S('ch7'), 3.75), (T_OPEN, 3.835), (S('ch8') - 0.01, 3.95),
        (S('ch8'), 3.986), (S('ch9') - 0.01, 4.0), (S('ch9'), 4.0), (S('n34') + 0.8, 4.0), (E('n34'), 7.0), (S('n35') + 1.2, 14.0),
        (W_('n35', 'Three', 0.5), 15.0), (E('n35') + 0.2, 21.0), (S('n36') + 0.2, 23.0), (S('n36') + 3.0, 28.0), (TOTAL + 9, 28.0)]
_dt, _dv = np.array([a for a, _ in DAYS]), np.array([b for _, b in DAYS])


def day(t): return float(np.interp(t, _dt, _dv))


# ------------------------------------------------------------------ scenes
ANT = (4.40, 51.22); PORT = (4.30, 51.29); HOSP = (4.405, 51.205); BRU = (4.357, 50.845); NATOHQ = (4.42, 50.88); COL = (6.965, 50.94)
AMS = (4.76, 52.31); CDG = (2.55, 49.01); FRA = (8.57, 50.03); ZAV = (4.48, 50.90); LON = (-0.13, 51.51)
MIL = (9.19, 45.46); BER = (13.40, 52.52); MAD = (-3.70, 40.42); HH = (9.99, 53.55); BUD = (19.04, 47.50); PAR = (2.35, 48.86)
DOVER = (1.32, 51.12); CALAIS = (1.85, 50.96); FERRY = (0.55, 50.62)
EUW = (kmv(3300, 3000), kmv(3000, 2650))
SCENES = [dict(id='open', t0=0.0, t1=S('title'), a=cam(9.0, 48.6, kmv(2900, 2700)), b=cam(8.0, 48.8, kmv(2450, 2300))),
          dict(id='title', t0=S('title'), t1=S('ch1'), card=True)]
_CH = [('ch1', 'n1', 'port', cam(4.15, 51.38, kmv(170, 170)), cam(4.30, 51.28, kmv(75, 80))),
       ('ch2', 'n5', 'bite', cam(4.40, 51.21, kmv(70, 75)), cam(4.405, 51.205, kmv(38, 42))),
       ('ch3', 'n10', 'train', cam(4.42, 51.12, kmv(120, 105)), cam(4.38, 50.98, kmv(80, 78))),
       ('ch4', 'n14', 'math', cam(6.0, 50.6, kmv(1500, 1500)), cam(5.6, 50.4, kmv(900, 900))),
       ('ch5', 'n19', 'air', cam(6.0, 50.5, kmv(1200, 1200)), cam(4.5, 48.0, kmv(2500, 2300))),
       ('ch6', 'n24', 'plan', cam(4.42, 50.88, kmv(420, 420)), cam(4.42, 50.88, kmv(230, 240))),
       ('ch7', 'n28', 'rhine', cam(6.9, 50.2, kmv(820, 820)), cam(6.965, 50.94, kmv(210, 230))),
       ('ch8', 'n32', 'dark', cam(4.40, 51.20, kmv(60, 64)), cam(4.39, 51.10, kmv(120, 120))),
       ('ch9', 'n34', 'day28', cam(7.0, 50.0, kmv(1900, 1900)), cam(9.0, 49.2, kmv(3150, 2850)))]
for k, (ch, first, sid, a, b) in enumerate(_CH):
    nxt = _CH[k + 1][0] if k + 1 < len(_CH) else None
    SCENES.append(dict(id=ch, t0=S(ch), t1=S(first), card=True))
    SCENES.append(dict(id=sid, t0=S(first), t1=S(nxt) if nxt else TOTAL + 1, a=a, b=b))


def shot_cam(sc, t):
    """One smooth move per scene, no punch-in cuts. Day 28 finishes the zoom-out early, then drifts."""
    u = (t - sc['t0']) / max(sc['t1'] - sc['t0'], 0.01)
    if sc['id'] == 'day28': u = min(1, (t - sc['t0']) / (S('n36') + 3 - sc['t0'])) * 0.97 + 0.03 * u
    return lerp_cam(sc['a'], sc['b'], min(u, 1))
