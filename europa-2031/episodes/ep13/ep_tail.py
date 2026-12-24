# ================================================================== EPISODE 13 · THE TAIWAN STRAIT
import datetime


def fmt(n): return f"{int(round(n)):,}"

def W_(line, key, frac=0.5, nth=1):
    return word_at(line, key, frac, nth)


RADIO_TAG = 'ON BOARD'
for _i, _tag in dict(cn1='OFFICIAL STATEMENT', cn2='ONE SENTENCE', ro1='FAMILY MESSAGE', ru1='OFFICIAL STATEMENT', lt1='KEY ROOM · 11:40', le1='KEY ROOM · 11:40').items():
    LN[_i]['meta']['tag'] = _tag
CH_COL.update({'FORMOSA LIVE': (30, 140, 110), 'FRANCE DIRECT': (50, 90, 190)})

GREY, GREEN, AMBER = (110, 118, 132), (110, 220, 140), (240, 170, 70)
VBLUE, RED_, GOLD = (70, 135, 255), (235, 64, 52), (255, 205, 90)
USC, EUC, ICE = (255, 150, 90), (120, 170, 255), (190, 220, 245)            # American orange, federal blue, ice
TWC, WHT = (80, 210, 160), (232, 238, 246)                                    # Taiwan green, coast guard white
CAP = {'BEL': (4.35, 50.85), 'LUX': (6.13, 49.61), 'DEU': (13.4, 52.52), 'ITA': (12.5, 41.9), 'ESP': (-3.7, 40.42), 'PRT': (-9.14, 38.72), 'GRC': (23.73, 37.98),
       'CYP': (33.38, 35.17), 'SVN': (14.51, 46.06), 'HRV': (15.98, 45.81), 'BGR': (23.32, 42.70), 'ROU': (26.10, 44.43), 'POL': (21.01, 52.23), 'LTU': (25.28, 54.69),
       'LVA': (24.11, 56.95), 'EST': (24.75, 59.44), 'FIN': (24.94, 60.17), 'SWE': (18.07, 59.33), 'FRA': (2.35, 48.86), 'HUN': (19.04, 47.50), 'MDA': (28.86, 47.01)}
FED = set(CAP); assert len(FED) == 21

# moments shared with make_audio.py
T_CUTS = [W_('n11', 'cut,', 0.45), W_('n11', 'six', 0.52)]
T_TEST = W_('n20', 'jumps', 0.38)
T_HALT = W_('n25', 'stops', 0.92)
T_DARK = W_('n26', 'dark', 0.52)
T_VALVE = W_('n31', 'valve', 0.25)
T_TUBE = W_('n43', 'door', 0.80)
T_FLASH = E('n45') + 1.0                                                   # the pause after the cat
T_DOME = W_('n46', 'white', 0.14)
T_KEY1, T_KEY2, T_KEY3 = W_('n50', 'turns', 0.08), W_('n50', 'turns', 0.40, 2), W_('n51', 'turns', 0.4)
T_ANSW = W_('n52', 'white', 0.22)
T_NZ = W_('n53', 'jumps', 0.12)


def _hd(d, m, y=2036):
    x = datetime.date(y, m, d)
    return dict(date=x.strftime('%d %b %Y').upper(), day=f'ARMISTICE + {(x - datetime.date(2031, 4, 15)).days} DAYS')


ESC = {0: 'PEACE', 1: 'TENSION', 2: 'CRISIS', 3: 'ULTIMATUM', 4: 'NUCLEAR ALERT', 5: 'NUCLEAR WAR', 6: 'COLD WAR'}
RH = dict(day='REAL HISTORY', clock='', dead=0, ref=0, nuc=0)
SIMD = dict(dead=38000, ref=210000)
EVENTS = [
    (0.0, dict(_hd(24, 1), clock='04:17', dead=38000, ref=210000, nuc=4, war=0, esc=4), False),
    (S('ch1'), dict(_hd(2, 1), clock='08:00', nuc=3, esc=2), False),
    (S('cn1'), dict(clock='09:00'), False),
    (S('n4'), dict(clock='21:00'), False),
    (S('ch2'), dict(RH, date='23 AUG 1958', esc=3), False),
    (S('n8'), dict(date='SEP 1958'), False),
    (S('n10'), dict(date='1958 – TODAY', esc=1), False),
    (S('ch3'), dict(date='FEB 2023', day='REAL EVENTS', esc=1), False),
    (S('n13'), dict(date='NOV 2026', esc=2), False),
    (S('n15'), dict(date='2026'), False),
    (S('ch4'), dict(SIMD, **_hd(9, 1), clock='22:00', nuc=3, esc=2), False),
    (S('n18'), dict(_hd(10, 1), clock='07:00', esc=3), False),
    (S('ch5'), dict(_hd(11, 1), clock='05:59', esc=3), False),
    (T_TEST, dict(clock='06:00', nuc=4, esc=4), True),
    (S('cn2') - 0.3, dict(clock='07:30'), False),
    (S('n25'), dict(clock='12:10'), False),
    (S('ch6'), dict(_hd(13, 1), clock='21:00', esc=3), False),
    (S('n27'), dict(clock='23:15'), False),
    (S('n29'), dict(_hd(14, 1), clock='00:40'), False),
    (S('n30'), dict(clock='18:00', esc=2), False),
    (S('n31'), dict(_hd(15, 1), clock='04:00', esc=1), False),
    (S('ch7'), dict(_hd(20, 1), clock='19:12', esc=1), False),
    (S('n35'), dict(_hd(22, 1), clock='02:00'), False),
    (S('n36'), dict(_hd(23, 1), clock='23:05', esc=2), False),
    (S('n37'), dict(_hd(24, 1), clock='03:58', esc=3), False),
    (S('ch8'), dict(RH, date='27 OCT 1962', esc=4), False),
    (S('n41'), dict(date='10 OCT 1957', esc=6), False),
    (S('n42'), dict(SIMD, **_hd(24, 1), clock='04:09', nuc=4, esc=4), False),
    (S('ch9'), dict(clock='04:17', esc=4), False),
    (T_FLASH, dict(clock='04:19', nuc=5, esc=5), True),
    (S('n46') + 2.0, dict(dead=38061), True),
    (S('ru1') - 0.3, dict(clock='09:00'), False),
    (S('n47'), dict(clock='12:00'), False),
    (S('ch10'), dict(_hd(25, 1), clock='11:00', esc=5), False),
    (T_ANSW, dict(clock='14:00', nuc=6), True),
    (S('n52') + 3.5, dict(dead=38134), True),
    (S('n53'), dict(_hd(27, 1), clock='10:00'), False),
    (T_NZ, dict(nuc=7), True),
    (S('n55'), dict(_hd(27, 1), clock='19:12', esc=4), False),
]


def status_pill(fr, t, s):
    sc = next((o for o in SCENES if o['t0'] <= t < o['t1']), None)
    if sc is None or sc.get('card'): return
    if V and any(S(g[0]) - 0.35 <= t <= E(g[-1]) + 0.35 for g in GRIDS.values()): return
    sid = sc['id']
    amber, red, green, blue = ((20, 10, 0), (240, 170, 70)), ((255, 255, 255), (150, 20, 20)), ((255, 255, 255), (20, 100, 55)), ((255, 255, 255), (30, 75, 170))
    txt = None
    if sid == 'open': txt, (fg, bg) = 'TORPEDO IN THE WATER', red
    elif sid == 'strait': txt, (fg, bg) = 'NOT A BLOCKADE, THEY SAY', amber
    elif sid == 'tanks': txt, (fg, bg) = '11 DAYS OF GAS', amber
    elif sid in ('kinmen', 'plan58', 'knives', 'cuba62', 'b59', 'coral57'): txt, (fg, bg) = 'REAL HISTORY', green
    elif sid in ('matsu', 'silent', 'chips'): txt, (fg, bg) = 'REAL EVENTS · 2023 – 2026', green
    elif sid in ('night7', 'fleetin', 'nineteen'): txt, (fg, bg) = '4 DAYS OF GAS', amber
    elif sid in ('lopnur', 'sentence'): txt, (fg, bg) = ('THE FLEET STOPS', red) if t > T_HALT else ('NUCLEAR TEST' if t > T_TEST else 'LOP NUR', red)
    elif sid == 'tally': txt, (fg, bg) = 'REAL NUMBERS', green
    elif sid in ('dark', 'boats'): txt, (fg, bg) = '0 DAYS OF GAS', red
    elif sid == 'deal': txt, (fg, bg) = 'ONE SHIP A DAY', blue
    elif sid == 'valve': txt, (fg, bg) = 'THE LIGHT IS BACK', green
    elif sid == 'pier': txt, (fg, bg) = 'SIXTY WORDS', blue
    elif sid == 'barents': txt, (fg, bg) = 'ALONE', amber
    elif sid == 'antenna': txt, (fg, bg) = 'EVERYBODY CAN HEAR HER', red
    elif sid == 'nobody': txt, (fg, bg) = 'THE RUSSIAN SUBMARINE', red
    elif sid == 'hunt': txt, (fg, bg) = ('ONE TORPEDO' if t > S('il2') else 'GOING DOWN'), red
    elif sid in ('surface', 'trace'): txt, (fg, bg) = '61 PEOPLE', red
    elif sid == 'room': txt, (fg, bg) = 'THE SAME SEA. THE SAME SIZE.', red
    elif sid == 'answer': txt, (fg, bg) = "EUROPE'S ANSWER", red
    elif sid in ('novaya', 'seven'): txt, (fg, bg) = 'THE TESTS ARE BACK', red
    elif sid == 'pier2': txt, (fg, bg) = 'LETTER DAY', blue
    elif sid == 'poll': txt, (fg, bg) = 'SHOULD EUROPE HAVE ANSWERED?', red
    if not txt: return
    x, y = (W // 2, 455) if V else (W - 30, 166)
    pill(fr, txt, x, y, 26 if V else 22, fg, bg, 1, 'cm' if V else 'rm')


def draw_hud(fr, t):
    if os.environ.get('NOHUD'): return
    s = hud_state(t)
    spr = hud_sprite(s['date'], s['day'], s.get('clock', ''), int(s['dead']), int(s['ref']), int(round(s['nuc'])),
                     int(round(s['war'])), s['esc'], False)
    if V:
        blit(fr, spr, 40, 150)
    else:
        blit(fr, spr, 0, 0)
        blit(fr, text_spr('SIMULATION · NOT REAL', 'mono', 18, (240, 170, 70), 500), W - 30, 112, 1, 'rt')
    status_pill(fr, t, s)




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


def blackout(c, t, sid):
    return np.ones((H, W), np.float32)


def hud_state(t):
    st, prev, tch = {}, {}, {}
    for te, vals, anim in EVENTS:
        if te > t: break
        for k, v in vals.items():
            prev[k] = st.get(k, v) if anim else v
            st[k] = v; tch[k] = te
    out = dict(st)
    for k in ('dead', 'ref', 'nuc', 'war'):
        if k in tch:
            u = ease((t - tch[k]) / 1.4)
            out[k] = prev[k] + (st[k] - prev[k]) * u
    return out


@lru_cache(maxsize=512)
def hud_sprite(date, day, clock, dead, ref, nuc, war, esc, blink):
    w, h = (1000, 270) if V else (1920, 104)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, w, h], fill=(6, 9, 15, 205))
    d.line([0, h - 1, w, h - 1], fill=(120, 130, 150, 120), width=2)
    red, amber, yel, wht, grey = (235, 64, 52), (240, 170, 70), (255, 214, 92), (240, 242, 245), (140, 148, 160)
    lab = font('mono', 19 if V else 17, 500)

    def col(x, y, label, val, color, vs):
        d.text((x, y), label, font=lab, fill=grey)
        d.text((x, y + (24 if V else 20)), val, font=font('osw', vs, 600), fill=color)

    sub = (f'WAR DAY {day}' if isinstance(day, int) else str(day)) + (f' · {clock}' if clock else '')
    cols = [(255, 200, 80), (245, 160, 60), (240, 110, 50), (230, 60, 45), (200, 20, 30)]
    if V:
        d.text((28, 16), date, font=font('osw', 52, 600), fill=wht)
        d.text((30, 86), sub, font=font('mono', 26, 500), fill=red)
        tag = 'SIMULATION · NOT REAL'
        tw = font('mono', 18, 500).getlength(tag)
        d.rectangle([w - tw - 44, 22, w - 20, 54], outline=amber, width=2)
        d.text((w - tw - 32, 26), tag, font=font('mono', 18, 500), fill=amber)
        xs = [28, 268, 520, 760]
        col(xs[0], 128, 'DEAD', fmt(dead), wht, 40); col(xs[1], 128, 'REFUGEES', fmt(ref), amber, 40)
        col(xs[2], 128, 'NUCLEAR', fmt(nuc), yel, 40); col(xs[3], 128, 'AT WAR', fmt(war), red, 40)
        by, sx, sw = 222, 190, 108
        d.text((28, by + 2), 'ESCALATION', font=lab, fill=grey)
        for i in range(5):
            on = i < esc; c = cols[i]
            if on and i == esc - 1 and blink: c = tuple(min(255, int(v * 1.25)) for v in c)
            d.rectangle([sx + i * (sw + 6), by, sx + i * (sw + 6) + sw, by + 22], fill=c + (255,) if on else (40, 44, 52, 255))
        d.text((sx + 5 * (sw + 6) + 10, by - 2), f'{esc} · {ESC[esc]}', font=font('osw', 24, 600), fill=red if esc >= 4 else amber)
    else:
        d.text((26, 6), date, font=font('osw', 40, 600), fill=wht)
        d.text((28, 62), sub, font=font('mono', 18, 500), fill=red)
        xs = [360, 590, 860, 1060]
        col(xs[0], 14, 'DEAD', fmt(dead), wht, 42); col(xs[1], 14, 'REFUGEES', fmt(ref), amber, 42)
        col(xs[2], 14, 'NUCLEAR DETONATIONS', fmt(nuc), yel, 42); col(xs[3], 14, 'COUNTRIES AT WAR', fmt(war), red, 42)
        d.text((1340, 14), 'ESCALATION', font=lab, fill=grey)
        sx, sw = 1340, 96
        for i in range(5):
            on = i < esc; c = cols[i]
            if on and i == esc - 1 and blink: c = tuple(min(255, int(v * 1.25)) for v in c)
            d.rectangle([sx + i * (sw + 6), 40, sx + i * (sw + 6) + sw, 58], fill=c + (255,) if on else (40, 44, 52, 255))
        d.text((sx, 64), f'{esc} · {ESC[esc]}', font=font('osw', 24, 600), fill=red if esc >= 4 else amber)
    return np.array(im)


def hud_on(t):
    return True



def _load_rivers():
    out = []
    for fn in ('ne_10m_rivers.geojson', 'ne_10m_rivers_europe.geojson'):
        p = os.path.join(A, fn)
        if not os.path.exists(p): continue
        for ft in json.load(open(p))['features']:
            g = shape(ft['geometry'])
            if not g.intersects(box(-12, 34, 50, 72)): continue
            for ln in getattr(g, 'geoms', [g]):
                xy = np.asarray(ln.coords)
                x, y = merc(xy[:, 0], xy[:, 1])
                out.append((np.c_[x, y], ft['properties'].get('scalerank', 6) or 6))
    return out


RIVERS = _load_rivers()


def kmv(h, v): return v if V else h


def scene_map(sc):
    if sc.get('map') is None:
        for o in SCENES:
            if o is not sc and o.get('map') is not None:
                o['map'] = None
        import gc; gc.collect()
        print('scene', sc['id'], flush=True)
        cams = [sc['a'], sc['b']]
        if V and sc.get('poi'):
            cams.append(cam(*sc['poi']))
        sc['map'] = HiResMap(cams)
    return sc['map']


# ------------------------------------------------------------------ camera: never still
SHOT = 3.0          # vertical cut length (s): ~20 cuts a minute in the TikTok parts
_PUNCH = [(1.00, 0.00, 0.00), (1.32, 0.10, -0.06), (1.18, -0.12, 0.05), (1.45, 0.04, 0.10), (1.10, -0.06, -0.10)]


def shot_cam(sc, t):
    """Base move a->b with ease; whip-in at the start of each scene; punch-in cuts every SHOT seconds in 9:16;
    a close-up on a place for the first seconds of a TikTok part."""
    u = (t - sc['t0']) / max(sc['t1'] - sc['t0'], 0.01)
    c = lerp_cam(sc['a'], sc['b'], min(u, 1))
    w = t - sc['t0']
    if w < 0.45 and not V:  # whip: fast pan settling on the opening frame (16:9 only)
        k = (1 - ease(w / 0.45))
        c = c + np.array([k * 0.55 * W / c[2], -k * 0.12 * H / c[2], 0])
    if V:  # 9:16: one smooth, slow push-in per scene
        c = np.array([c[0], c[1], c[2] * (1 + 0.06 * ease(min(u, 1)))])
    return c


def scene_angle(sc, t):
    u = (t - sc['t0']) / max(sc['t1'] - sc['t0'], 0.01)
    return (-1.6 + 3.2 * ease(min(u, 1))) * (1 if sum(map(ord, sc['id'])) % 2 else -1)


def rotate(fr, ang):
    M = cv2.getRotationMatrix2D((W / 2, H * FY), ang, 1.07)
    return cv2.warpAffine(fr, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


YY, XX = np.mgrid[0:H, 0:W]
HATCH = (((XX + YY) % 26) < 3)
VIG = (1 - 0.5 * np.clip(((XX - W / 2) / (W * 0.75)) ** 2 + ((YY - H * 0.55) / (H * 0.8)) ** 2, 0, 1)).astype(np.float32)[..., None]
del XX, YY
BORDER = (92, 104, 128)
BLUE, REDC, ORANGE, CYAN = (45, 105, 225), (215, 38, 32), (235, 125, 35), (80, 220, 230)
P = 30 if V else 26


def fade_in(t, t0, d=0.6):
    return min(max((t - t0) / d, 0), 1)


def km_px(lat, c):
    return 1000 / (40075016.686 * math.cos(math.radians(lat)) / Z8) * c[2]


def draw_rivers(fr, c):
    for xy, rank in RIVERS:
        if rank > (8 if c[2] > 0.8 else 5): continue
        q = np.empty_like(xy)
        q[:, 0] = (xy[:, 0] - c[0]) * c[2] + W / 2; q[:, 1] = (xy[:, 1] - c[1]) * c[2] + H * FY
        if q[:, 0].max() < 0 or q[:, 0].min() > W or q[:, 1].max() < 0 or q[:, 1].min() > H: continue
        cv2.polylines(fr, [np.round(q).astype(np.int32)], False, (30, 52, 86), 2 if c[2] > 0.8 else 1, cv2.LINE_AA)


def dashed(fr, pts, color, w=2, seg=16):
    for i in range(len(pts) - 1):
        p0, p1 = np.array(pts[i], float), np.array(pts[i + 1], float)
        n = max(1, int(np.hypot(*(p1 - p0)) / seg))
        for j in range(0, n, 2):
            a0 = p0 + (p1 - p0) * j / n; a1 = p0 + (p1 - p0) * min(j + 1, n) / n
            cv2.line(fr, tuple(a0.astype(int)), tuple(a1.astype(int)), color, w, cv2.LINE_AA)


# ------------------------------------------------------------------ widgets
@lru_cache(maxsize=256)
def card_spr(w, h, r, fill, outline=None):
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle([0, 0, w - 1, h - 1], r, fill=fill, outline=outline, width=2 if outline else 0)
    return np.array(im)


@lru_cache(maxsize=128)
def notif_spr(app, when, title, body, accent):
    w = 900 if V else 680
    lines = wrap(body, 'mont', 22, w - 110)[:2]
    h = 96 + 30 * len(lines)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 22, fill=(28, 32, 42, 236), outline=(70, 78, 96, 255), width=2)
    d.rounded_rectangle([22, 22, 62, 62], 10, fill=accent + (255,))
    d.text((34, 22), '!', font=font('osw', 30, 700), fill=(255, 255, 255))
    d.text((78, 18), app, font=font('mono', 18, 500), fill=(150, 158, 172))
    d.text((w - 24 - font('mono', 18, 500).getlength(when), 18), when, font=font('mono', 18, 500), fill=(150, 158, 172))
    d.text((78, 42), title, font=font('mont', 23 if not V else 25, 800), fill=(245, 246, 248))
    for i, ln in enumerate(lines):
        d.text((78, 80 + 30 * i), ln, font=font('mont', 22, 500), fill=(200, 205, 214))
    return np.array(im)


def notif_stack(fr, t, items, t_end):
    """items: (t_appear, app, when, title, body, accent); newest on top, slides in."""
    shown = [it for it in items if it[0] <= t < t_end + 0.4]
    if not shown: return
    a_end = 1 - fade_in(t, t_end, 0.4)
    x0 = (W - 900) // 2 if V else W - 720
    y = 860 if V else 206
    for it in reversed(shown[-3:] if V else shown[-4:]):
        spr = notif_spr(*it[1:])
        u = ease((t - it[0]) / 0.45)
        dx = 0 if V else int((1 - u) * 760)
        dy = int((1 - u) * -60) if V else 0
        blit(fr, spr, x0 + dx, y + dy, u * a_end)
        y += spr.shape[0] + 14


def timeline_bar(fr, t, year, a=1.0):
    if a <= 0: return
    y = 300 if V else 42
    x0, x1 = (90, W - 90) if V else (420, W - 420)
    rect(fr, x0 - 30, y - 28, x1 + 30, y + 46, (6, 9, 15), 0.7 * a)
    cv2.line(fr, (x0, y), (x1, y), (120, 130, 150), 2, cv2.LINE_AA)
    for yr in range(2026, 2032):
        x = x0 + (x1 - x0) * (yr - 2026) / 5
        cv2.line(fr, (int(x), y - 8), (int(x), y + 8), (120, 130, 150), 2, cv2.LINE_AA)
        blit(fr, text_spr(str(yr), 'mono', 20, (190, 196, 206), 500), x, y + 14, a, 'ct')
    x = x0 + (x1 - x0) * (min(max(year, 2026), 2031) - 2026) / 5
    cv2.line(fr, (x0, y), (int(x), y), (235, 64, 52), 4, cv2.LINE_AA)
    cv2.circle(fr, (int(x), y), 10, (235, 64, 52), -1, cv2.LINE_AA)
    cv2.circle(fr, (int(x), y), 4, (255, 255, 255), -1, cv2.LINE_AA)


def army_panel(fr, t, title, rows, t0, t1, note='ESTIMATES · SIMULATED', side='r'):
    """rows: (flag or None, label, v0, v1, ta, tb, color, suffix)"""
    if not (t0 <= t <= t1 + 0.4): return
    a = fade_in(t, t0, 0.4) * (1 - fade_in(t, t1, 0.4))
    w = 1000 if V else 560
    x = 40 if V else (W - w - 40 if side == 'r' else 30)
    y = 500 if V else (206 if side == 'r' else 250)
    h = 74 + 76 * len(rows)
    rect(fr, x, y, x + w, y + h, (6, 9, 15), 0.84 * a)
    rect(fr, x, y, x + w, y + 5, (240, 170, 70), a)
    blit(fr, text_spr(title, 'osw', 30, (255, 255, 255), 600, track=1), x + 22, y + 16, a)
    blit(fr, text_spr(note, 'mono', 16, (150, 158, 172), 500), x + w - 20, y + 26, a, 'rt')
    a_all = a
    for i, (fl, lab, v0, v1, ta, tb, col, suf) in enumerate(rows):
        yy = y + 70 + 76 * i
        tx = x + 22
        a = a_all * fade_in(t, ta - 0.25, 0.25)      # rows appear when they are spoken
        if a <= 0: continue
        if fl:
            f = flag(fl, 40); blit(fr, f, tx, yy + 10, a); tx += f.shape[1] + 16
        blit(fr, text_spr(lab, 'mono', 20, (190, 196, 206), 500), tx, yy + 4, a)
        u = ease((t - ta) / max(tb - ta, 0.01))
        v = v0 + (v1 - v0) * u
        val = (f'{v / 1e6:.0f}M' if abs(v1) >= 1e7 else f'{v / 1e6:.2f}M' if abs(v1) >= 1e6 else f'{v:.1f}' if v1 != int(v1) else fmt(v)) + suf
        blit(fr, text_spr(val, 'osw', 40, col, 600), x + w - 22, yy - 2, a, 'rt')
        bw = (w - 44) * min(1, abs(v) / max(abs(v0), abs(v1), 1))
        rect(fr, x + 22, yy + 54, x + 22 + bw, yy + 60, col, 0.8 * a)


TICK = ['EU STOCKS −11.2%', 'GAS (TTF) +210%', 'BRENT +38%', 'GOLD +9.4%', 'EUR/USD −4.1%', 'RON/EUR −6.3%',
        'BLACK SEA WAR-RISK INSURANCE ×10', 'FLIGHTS CANCELLED 14,200', 'WHEAT +44%', 'DEFENCE STOCKS +31%']


def ticker(fr, t, t0, t1, items=TICK):
    if not (t0 <= t <= t1): return
    a = fade_in(t, t0, 0.4) * (1 - fade_in(t, t1 - 0.4, 0.4))
    y = 1620 if V else H - 48
    rect(fr, 0, y, W, y + 48, (8, 10, 16), 0.9 * a)
    rect(fr, 0, y, 170, y + 48, (200, 30, 40), a)
    blit(fr, text_spr('MARKETS', 'osw', 26, (255, 255, 255), 700), 85, y + 24, a, 'cm')
    xx = 190 - ((t - t0) * 110) % 3000
    while xx < W:
        for it in items:
            col = (235, 80, 70) if '−' in it or 'CANCEL' in it else (110, 220, 140) if '+' in it else (240, 170, 70)
            s_ = text_spr(it, 'mono', 24, col, 500)
            if xx + s_.shape[1] > 0: blit(fr, s_, xx, y + 24, a, 'lm')
            xx += s_.shape[1] + 60
            if xx > W: break
    rect(fr, 0, y, 170, y + 48, (200, 30, 40), a)
    blit(fr, text_spr('MARKETS', 'osw', 26, (255, 255, 255), 700), 85, y + 24, a, 'cm')



def big_title(fr, l1, l2, a, y=None):
    if a <= 0: return
    if V:
        y = min(y or 520, 980)
        blit(fr, text_spr(l1, 'osw', 112, (255, 255, 255), 700, stroke=4), W // 2, y, a, 'ct')
        blit(fr, text_spr(l2, 'osw', 84, (235, 64, 52), 700, stroke=4), W // 2, y + 134, a, 'ct')
    else:
        y = y or 330
        blit(fr, text_spr(l1, 'osw', 104, (255, 255, 255), 700, stroke=4), 80, y, a, 'lt')
        blit(fr, text_spr(l2, 'osw', 80, (235, 64, 52), 700, stroke=4), 80, y + 128, a, 'lt')


def glitch(fr, t, t0, d=0.35):
    if not (t0 <= t < t0 + d): return
    k = 1 - (t - t0) / d
    sh = int(18 * k)
    fr[:, :, 0] = np.roll(fr[:, :, 0], sh, 1)
    fr[:, :, 2] = np.roll(fr[:, :, 2], -sh, 1)
    rng = np.random.default_rng(int(t * 100))
    for _ in range(int(8 * k)):
        y = rng.integers(0, H - 20); h = rng.integers(4, 18)
        fr[y:y + h] = np.roll(fr[y:y + h], rng.integers(-60, 60), 1)



def poly_mask(isos, c, q=4):
    m = np.zeros((H // q, W // q), np.uint8)
    ps = scr_polys(isos, c)
    if ps:
        cv2.fillPoly(m, [np.round(p / q).astype(np.int32) for p in ps], 255, cv2.LINE_AA)
    return m.astype(np.float32) / 255


def draw_line_geo(fr, pts, c, col, w):
    q = np.array([scr(lo, la, c) for lo, la in pts], np.int32)
    cv2.polylines(fr, [q], False, col, w, cv2.LINE_AA)


def path_pt(pts, u):
    pts = np.asarray(pts, float)
    seg = np.hypot(*(pts[1:] - pts[:-1]).T); L = seg.sum(); d = min(max(u, 0), 1) * L
    for i, s in enumerate(seg):
        if d <= s or i == len(seg) - 1:
            return pts[i] + (pts[i + 1] - pts[i]) * min(d / max(s, 1e-9), 1)
        d -= s


def fire(fr, glow, x, y, t, size):
    fl = 0.75 + 0.25 * math.sin(t * 23) * math.sin(t * 7.3)
    cv2.circle(glow, (int(x), int(y)), int(size * 2.4 * fl), (255, 120, 30), -1, cv2.LINE_AA)
    cv2.circle(fr, (int(x), int(y)), int(size * 0.5), (255, 200, 120), -1, cv2.LINE_AA)


def on_screen(x, y, m=0):
    return -m <= x < W + m and -m <= y < H + m


def x_mark(fr, x, y, r, col=(235, 64, 52), w=4):
    cv2.line(fr, (int(x - r), int(y - r)), (int(x + r), int(y + r)), col, w, cv2.LINE_AA)
    cv2.line(fr, (int(x - r), int(y + r)), (int(x + r), int(y - r)), col, w, cv2.LINE_AA)


def plane_icon(fr, glow, x, y, ang, col=(250, 220, 90), s=None):
    s = s or (14 if V else 12)
    ca, sa = math.cos(ang), math.sin(ang)
    body = [(x + s * ca, y + s * sa), (x - s * ca, y - s * sa)]
    wing = [(x - 0.1 * s * ca - s * 0.9 * sa, y - 0.1 * s * sa + s * 0.9 * ca), (x - 0.1 * s * ca + s * 0.9 * sa, y - 0.1 * s * sa - s * 0.9 * ca)]
    cv2.line(fr, tuple(map(int, body[0])), tuple(map(int, body[1])), col, 3, cv2.LINE_AA)
    cv2.line(fr, tuple(map(int, wing[0])), tuple(map(int, wing[1])), col, 3, cv2.LINE_AA)
    cv2.circle(glow, (int(x), int(y)), 6, col, -1, cv2.LINE_AA)






# ================================================================== drawn scenes: under the sea, the night sea, the city, the gas terminal, Mihai's window, the smithy
SS = 2
_ART = {}


def art(name, fn):
    if name not in _ART: _ART[name] = fn()
    return _ART[name]


def _push(fr, p, cy=0.5):
    z = 1 + 0.05 * p; return cv2.warpAffine(fr, cv2.getRotationMatrix2D((W / 2, H * cy), 0, z), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


def _rot_spr(spr, ang, k):
    s = cv2.resize(spr, (max(2, int(spr.shape[1] * k)), max(2, int(spr.shape[0] * k))), interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_LINEAR)
    if abs(ang) < 0.05: return s
    h, w = s.shape[:2]; M = cv2.getRotationMatrix2D((w / 2, h / 2), ang, 1); return cv2.warpAffine(s, M, (w, h), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))


# ---- submarines (generic, invented), bow to the right
def _sub(kind):
    w, h = 1300, 460; im = Image.new('RGBA', (w * SS, h * SS), (0, 0, 0, 0)); d = ImageDraw.Draw(im); X = lambda q: [(x * SS, y * SS) for x, y in q]
    hull, top, edge, sail = {'eu': ((34, 58, 88), (52, 84, 122), (140, 180, 225), (44, 72, 106)), 'ru': ((40, 34, 40), (62, 50, 56), (190, 120, 110), (52, 42, 48)), '62': ((52, 54, 48), (76, 78, 68), (180, 180, 150), (64, 66, 58))}[kind]
    cy, r = 270, 74
    q = [(60, cy - 6), (180, cy - 52), (330, cy - r), (1080, cy - r), (1180, cy - 60), (1240, cy - 30), (1258, cy), (1240, cy + 30), (1180, cy + 60), (1080, cy + r), (330, cy + r), (180, cy + 46), (60, cy + 6)]
    if kind == '62': q = [(50, cy - 20), (200, cy - 46), (1100, cy - 62), (1262, cy - 60), (1230, cy + 10), (1130, cy + 58), (330, cy + 66), (180, cy + 40), (50, cy)]
    d.polygon(X(q), fill=hull); d.polygon(X([p for p in q if p[1] <= cy] + [(1200, cy - 22), (330, cy - 30), (150, cy - 14)]), fill=top); d.line(X([p for p in q if p[1] < cy]), fill=edge, width=4 * SS)
    sx = {'eu': 800, 'ru': 690, '62': 640}[kind]; d.polygon(X([(sx, cy - r + 6), (sx + 14, cy - r - 96), (sx + (150 if kind != 'ru' else 220), cy - r - 96), (sx + (178 if kind != 'ru' else 290), cy - r + 6)]), fill=sail); d.line(X([(sx + 14, cy - r - 96), (sx + (150 if kind != 'ru' else 220), cy - r - 96)]), fill=edge, width=4 * SS)
    for o, hh in ((50, 58), (80, 82), (104, 44)): d.line(X([(sx + o, cy - r - 96), (sx + o, cy - r - 96 - hh)]), fill=sail, width=7 * SS)
    d.polygon(X([(80, cy - 10), (56, cy - 104), (128, cy - 104), (190, cy - 40)]), fill=sail); d.polygon(X([(80, cy + 10), (62, cy + 92), (128, cy + 92), (190, cy + 40)]), fill=hull); d.polygon(X([(sx + 30, cy - r - 52), (sx + 150, cy - r - 52), (sx + 140, cy - r - 40), (sx + 40, cy - r - 40)]), fill=edge)
    for x in range(360, 1080, 60): d.line(X([(x, cy - r + 8), (x, cy + r - 8)]), fill=tuple(int(v * 0.86) for v in hull), width=2 * SS)
    if kind == 'eu':
        f = Image.open(os.path.join(A, 'flags', 'fed.png')).convert('RGB').resize((58 * SS, 36 * SS)); im.paste(f, ((sx + 56) * SS, (cy - r - 34) * SS))
    a = np.array(im.resize((w, h), Image.LANCZOS)); return a


def _deep():
    g = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]; im = np.array([14, 52, 84], np.float32) * (1 - g) ** 1.7 + np.array([2, 6, 14], np.float32); im = np.repeat(im, W, 1)
    xs = np.arange(W, dtype=np.float32) / W; ys = np.linspace(0, 1, H, dtype=np.float32)[:, None]
    for k, (x0, s, w_, a) in enumerate(((0.18, 0.18, 0.035, 26), (0.36, 0.05, 0.05, 20), (0.62, -0.10, 0.04, 24), (0.84, -0.22, 0.03, 18))): im += (np.exp(-((xs[None] - x0 - s * ys) / (w_ * (1 + 2 * ys))) ** 2) * (1 - ys).clip(0, 1) ** 2.2)[..., None] * np.array([0.35, 0.8, 1.0], np.float32) * a
    im = im.clip(0, 255).astype(np.uint8); r = np.random.default_rng(31)
    for j, (c, b, am) in enumerate((((7, 20, 32), 0.10, 0.07), ((4, 11, 19), 0.045, 0.05))):
        n = 40; q = [(0, H)] + [(int(W * i / n), int(H * (1 - b - am * (0.5 + 0.5 * math.sin(i * 0.5 + j * 2)) * r.random()))) for i in range(n + 1)] + [(W, H)]; cv2.fillPoly(im, [np.array(q, np.int32)], c, cv2.LINE_AA)
    return im


def _motes(fr, t, n, col=(120, 160, 185), v=9):
    rng = np.random.default_rng(8)
    for i in range(n):
        z = 0.3 + 0.7 * rng.random(); x = (W * rng.random() - t * v * z + 8 * math.sin(t * 0.6 + i)) % W; y = (H * rng.random() + t * 6 * z) % H; cv2.circle(fr, (int(x), int(y)), 1 if z < 0.75 else 2, tuple(int(c * z * 0.8) for c in col), -1, cv2.LINE_AA)


def torpedo(fr, glow, x, y, s, t, d=1, trail=1.0):
    """d = 1: it runs to the right"""
    rng = np.random.default_rng(int(t * 14))
    for i in range(int(70 * trail)):
        u = i / 70; X_ = x - d * s * (1.2 + 13 * u) + 6 * rng.normal(); Y_ = y + s * (0.05 + 0.5 * u) * rng.normal() - 24 * u * u; k = (1 - u); cv2.circle(fr, (int(X_), int(Y_)), max(1, int(s * 0.10 * (0.5 + 1.6 * u))), (int(70 + 120 * k), int(110 + 120 * k), int(130 + 115 * k)), 1 if i % 3 else -1, cv2.LINE_AA)
    q = lambda p: np.array([(x + d * a * s, y + b * s) for a, b in p], np.int32)
    cv2.fillPoly(fr, [q([(-1.5, -0.17), (1.1, -0.17), (1.42, -0.08), (1.5, 0), (1.42, 0.08), (1.1, 0.17), (-1.5, 0.17)])], (178, 182, 190), cv2.LINE_AA); cv2.fillPoly(fr, [q([(0.62, -0.17), (1.1, -0.17), (1.42, -0.08), (1.5, 0), (1.42, 0.08), (1.1, 0.17), (0.62, 0.17)])], RED_, cv2.LINE_AA)
    cv2.fillPoly(fr, [q([(-1.5, -0.17), (-1.75, -0.40), (-1.30, -0.17)])], (120, 126, 138), cv2.LINE_AA); cv2.fillPoly(fr, [q([(-1.5, 0.17), (-1.75, 0.40), (-1.30, 0.17)])], (120, 126, 138), cv2.LINE_AA); cv2.circle(glow, (int(x + d * 1.1 * s), int(y)), int(s * 0.5), (150, 34, 22), -1, cv2.LINE_AA)


def undersea(t, kind='eu', y=0.52, x=0.5, ang=0.0, size=0.62, ping_=0.0, torp=None, charges=0.0, white=0.0, push=0.0, dark=1.0, far=None, antenna=0.0, tx=0.0):
    """a submarine seen from the side. torp = 0..1: a torpedo comes from the left behind; far = 0..1: a second boat in the dark; white = 0..1: the flash"""
    fr = art('deep', _deep).copy()
    if dark != 1.0: fr = (fr.astype(np.float32) * dark).clip(0, 255).astype(np.uint8)
    glow = np.zeros_like(fr); _motes(fr, t, 190 if V else 240); k = size * W / 1300 * (1.25 if V else 1.0); cx, cy = W * x, H * y + 5 * math.sin(t * 0.8)
    if far is not None and far > 0:
        s = _rot_spr(art('sub_ru', lambda: _sub('ru')), 0, k * 0.42); blit(fr, s, int(W * (0.17 if not V else 0.20)), int(H * (0.70 if not V else 0.655)), 0.62 * far, 'cm')
    if antenna > 0:                                          # surface line and mast
        yy = int(H * (0.215 if not V else 0.36)); q = [(xx, int(yy + 5 * math.sin(xx * 0.02 + t * 2) + 3 * math.sin(xx * 0.05 - t))) for xx in range(0, W + 30, 30)]; cv2.fillPoly(fr, [np.array([(0, 0)] + q + [(W, 0)], np.int32)], (8, 13, 26), cv2.LINE_AA); cv2.polylines(fr, [np.array(q, np.int32)], False, (150, 200, 230), 3, cv2.LINE_AA)
        mx = cx + 215 * k; my = cy - 160 * k; cv2.line(fr, (int(mx), int(my)), (int(mx), int(my + (yy - 34 - my) * antenna)), (170, 190, 215), 5, cv2.LINE_AA)
        if tx > 0:
            for j in range(4): r = (t * 190 + j * 80) % 320; cv2.ellipse(fr, (int(mx), yy - 34), (int(r), int(r)), 0, 200, 340, tuple(int(v * tx * (1 - r / 320)) for v in (120, 230, 150)), 4, cv2.LINE_AA)
    if ping_ > 0:
        for j in range(4):
            r = (t * 210 + j * 170) % 680; cv2.ellipse(fr, (int(cx + 560 * k), int(cy + 40 * k)), (int(r), int(r)), 0, -40, 40, tuple(int(v * ping_ * (1 - r / 680)) for v in (90, 210, 230)), 3, cv2.LINE_AA)
    s = _rot_spr(art('sub_' + kind, lambda: _sub(kind)), ang, k); blit(fr, s, int(cx), int(cy), 1, 'cm')
    a_ = math.radians(ang); px, py = cx - 600 * k * math.cos(a_) , cy + 40 * k + 600 * k * math.sin(a_); pr = 56 * k * abs(math.cos(t * 9)); cv2.ellipse(fr, (int(px), int(py)), (int(8 * k + 2), int(pr + 6)), 0, 0, 360, (150, 170, 195), -1, cv2.LINE_AA)
    if torp is not None:
        x0, x1 = -0.08 * W, px - 90 * k; X_ = x0 + (x1 - x0) * torp; Y_ = H * (0.70 if not V else 0.655) + (py - H * (0.70 if not V else 0.655)) * torp; torpedo(fr, glow, X_, Y_, 34 if not V else 30, t)
    if charges > 0:
        for i in range(6):
            u = (t * 0.22 + i * 0.37) % 1.0; X_ = cx + (-520 + 215 * i) * k; Y_ = H * (0.10 + 0.05 * (i % 2)) + (cy - 210 * k - H * 0.10) * min(1, u / 0.7)
            if u < 0.7: rect(fr, X_ - 9, Y_ - 12, X_ + 9, Y_ + 12, (150, 150, 140), 1)
            else: v = (u - 0.7) / 0.3; cv2.circle(glow, (int(X_), int(Y_)), int(26 + 70 * v), tuple(int(c * (1 - v)) for c in (190, 210, 220)), -1, cv2.LINE_AA); cv2.circle(fr, (int(X_), int(Y_)), int(20 + 90 * v), tuple(int(c * (1 - v) + 20) for c in (150, 180, 200)), 3, cv2.LINE_AA)
    fr = cv2.add(fr, cv2.GaussianBlur(glow, (0, 0), 10))
    if push: fr = _push(fr, push, y)
    if white > 0:
        X_, Y_ = int(px), int(py); m = np.zeros((H // 4, W // 4), np.float32); cv2.circle(m, (X_ // 4, Y_ // 4), int((60 + 1500 * white ** 1.6) / 4), 1.0, -1); m = cv2.resize(cv2.GaussianBlur(m, (0, 0), 4 + 26 * white), (W, H))[..., None]; fr = (fr.astype(np.float32) * (1 - m) + np.array([236, 246, 252], np.float32) * m).clip(0, 255).astype(np.uint8)
    return fr


# ---- the sea at night, seen from the surface
NHY = int(H * (0.56 if V else 0.60))


def _nsky(seed=5, moon=True):
    g = np.linspace(0, 1, NHY, dtype=np.float32)[:, None, None]; im = np.zeros((H, W, 3), np.float32); im[:NHY] = np.array([4, 7, 18], np.float32) * (1 - g) + np.array([22, 36, 60], np.float32) * g; rng = np.random.default_rng(seed)
    for _ in range(430): x, y = int(W * rng.random()), int(NHY * 0.9 * rng.random()); im[y, x] = np.array([190, 205, 230]) * (0.2 + 0.8 * rng.random())
    g = np.linspace(0, 1, H - NHY, dtype=np.float32)[:, None, None]; im[NHY:] = np.array([20, 36, 58], np.float32) * (1 - g) + np.array([4, 7, 15], np.float32) * g; return im.clip(0, 255).astype(np.uint8)


def _glints(fr, t, n=150, col=(20, 38, 60)):
    rng = np.random.default_rng(77)
    for i in range(n): yy = NHY + 5 + (H - NHY) * rng.random() ** 1.6; w_ = (8 + 70 * rng.random()) * (0.25 + (yy - NHY) / (H - NHY)); x = (W * rng.random() + 14 * math.sin(t * 0.7 + i)) % W; b = 0.5 + 0.5 * math.sin(t * 1.8 + i * 1.7); cv2.line(fr, (int(x - w_), int(yy)), (int(x + w_), int(yy)), tuple(int(c + (20 + 14 * j) * b) for j, c in enumerate(col)), 1, cv2.LINE_AA)


def cutter(fr, glow, x, y, s, t, d=1, light=True):
    """white coast guard ship"""
    q = lambda p: np.array([(x + d * a * s, y + b * s) for a, b in p], np.int32); wh = (214, 220, 228)
    cv2.fillPoly(fr, [q([(-1.5, -0.22), (1.15, -0.24), (1.62, -0.46), (1.42, 0.05), (-1.42, 0.05)])], wh, cv2.LINE_AA); cv2.fillPoly(fr, [q([(0.62, -0.23), (0.86, -0.27), (0.70, 0.05), (0.46, 0.05)])], (205, 48, 44), cv2.LINE_AA); cv2.fillPoly(fr, [q([(0.92, -0.28), (1.02, -0.31), (0.86, 0.05), (0.76, 0.05)])], (52, 92, 190), cv2.LINE_AA)
    cv2.fillPoly(fr, [q([(-0.9, -0.22), (-0.86, -0.55), (0.42, -0.55), (0.56, -0.22)])], (186, 194, 206), cv2.LINE_AA); cv2.fillPoly(fr, [q([(-0.25, -0.55), (-0.2, -0.84), (0.26, -0.84), (0.36, -0.55)])], (200, 207, 217), cv2.LINE_AA); cv2.line(fr, tuple(q([(0, -0.84)])[0]), tuple(q([(0, -1.35)])[0]), (170, 178, 190), max(1, int(s * 0.05)), cv2.LINE_AA)
    for i in range(5): p = q([(-0.7 + 0.24 * i, -0.40)])[0]; cv2.circle(fr, tuple(int(v) for v in p), max(1, int(s * 0.045)), (255, 214, 140), -1, cv2.LINE_AA)
    if light: c = (235, 40, 40) if int(t * 3 + x) % 2 else (50, 90, 250); p = q([(0, -1.35)])[0]; cv2.circle(glow, (int(p[0]), int(p[1])), int(s * 0.32), tuple(int(v * 0.8) for v in c), -1, cv2.LINE_AA); cv2.circle(fr, (int(p[0]), int(p[1])), max(2, int(s * 0.07)), c, -1, cv2.LINE_AA)
    cv2.ellipse(fr, (int(x), int(y + s * 0.12)), (int(s * 1.4), max(1, int(s * 0.08))), 0, 0, 360, (90, 110, 135), -1, cv2.LINE_AA)


def gasship(fr, glow, x, y, s, t, d=1):
    q = lambda p: np.array([(x + d * a * s, y + b * s) for a, b in p], np.int32)
    for i in range(4): cx_, cy_ = int(x + d * (-0.55 + 0.52 * i) * s), int(y - 0.36 * s); cv2.circle(fr, (cx_, cy_), int(0.245 * s), (214, 150, 74), -1, cv2.LINE_AA); cv2.ellipse(fr, (cx_ - int(0.05 * s), cy_ - int(0.06 * s)), (int(0.15 * s), int(0.12 * s)), 0, 0, 360, (238, 182, 106), -1, cv2.LINE_AA)
    cv2.fillPoly(fr, [q([(-1.62, -0.30), (1.45, -0.30), (1.72, -0.42), (1.5, 0.06), (-1.5, 0.06)])], (150, 54, 46), cv2.LINE_AA); cv2.fillPoly(fr, [q([(-1.55, -0.30), (-1.52, -0.92), (-1.05, -0.92), (-1.02, -0.30)])], (218, 222, 228), cv2.LINE_AA)
    for i in range(3): p = q([(-1.44 + 0.14 * i, -0.78)])[0]; cv2.circle(fr, (int(p[0]), int(p[1])), max(2, int(s * .03)), (255, 214, 140), -1, cv2.LINE_AA)
    cv2.circle(glow, (int(x - d * 1.3 * s), int(y - 0.8 * s)), int(0.2 * s), (120, 96, 50), -1, cv2.LINE_AA)


def fishboat(fr, glow, x, y, s, t, i, d=1):
    y = y + s * 0.10 * math.sin(t * 1.9 + i * 1.3); q = lambda p: np.array([(x + d * a * s, y + b * s) for a, b in p], np.int32); c = [(46, 104, 150), (150, 60, 50), (60, 130, 96), (190, 150, 70)][i % 4]
    cv2.fillPoly(fr, [q([(-1.1, -0.30), (0.9, -0.30), (1.3, -0.58), (0.95, 0.12), (-0.95, 0.12)])], c, cv2.LINE_AA); cv2.fillPoly(fr, [q([(-0.75, -0.30), (-0.72, -0.86), (-0.12, -0.86), (-0.08, -0.30)])], (196, 198, 196), cv2.LINE_AA); cv2.fillPoly(fr, [q([(-0.62, -0.74), (-0.24, -0.74), (-0.24, -0.52), (-0.62, -0.52)])], (40, 48, 62), cv2.LINE_AA)
    for k, (px_, col) in enumerate(((0.18, (170, 60, 90)), (0.52, (70, 80, 120)))):            # people on deck
        if s < 26: break
        p = q([(px_, -0.52)])[0]; cv2.ellipse(fr, (int(p[0]), int(p[1] + s * 0.12)), (int(s * .12), int(s * .20)), 0, 0, 360, col, -1, cv2.LINE_AA); cv2.circle(fr, (int(p[0]), int(p[1] - s * 0.14)), int(s * .09), (205, 160, 130) if k else (225, 225, 228), -1, cv2.LINE_AA)


def boats40(t, u, part_=0.0, home=0.0, push=0.0):
    """forty fishing boats and the line of white ships. u: how far they are; part_: the captain moves aside; home: the gas ship comes in"""
    fr = art('nsky', _nsky).copy(); glow = np.zeros_like(fr); mxy = (int(W * 0.80), int(H * (0.17 if V else 0.19))); cv2.circle(fr, mxy, 40, (226, 230, 224), -1, cv2.LINE_AA); cv2.circle(glow, mxy, 78, (60, 66, 72), -1, cv2.LINE_AA); _glints(fr, t)
    ly = NHY + (30 if V else 34); s = 74 if V else 92; n = 3 if V else 5
    if home > 0 or part_ > 0 or u > 0.05: gasship(fr, glow, W * (0.5 + 0.16 * (1 - home)), NHY + 6 + (150 if V else 120) * home, (120 if V else 135) * (1 + 1.1 * home), t, -1)
    for i in range(n):
        o = i - (n - 1) / 2; x = W * (0.5 + o * (0.34 if V else 0.215)); mid = abs(o) < 0.1
        if mid: x += W * (0.26 if V else 0.13) * part_
        cutter(fr, glow, x + 6 * math.sin(t * 0.5 + i), ly + (8 * part_ if mid else 0), s, t, 1 if o <= 0 else -1)
    rng = np.random.default_rng(40); L = []
    for i in range(40):
        z = rng.random(); x0 = rng.random(); yb = H * (0.97 - (0.12 if V else 0.02) - 0.03 * (i % 5)) if False else ly + 60 + (H * (0.80 if V else 0.95) - ly - 60) * (0.18 + 0.82 * z); y = yb - (yb - ly - 40) * 0.72 * u * (0.55 + 0.45 * rng.random()); x = W * (0.5 + (x0 - 0.5) * (1.05 - 0.45 * u)); L.append((y, x, i))
    for y, x, i in sorted(L): q = (y - ly) / (H - ly); fishboat(fr, glow, x, y, (18 + 78 * q) * (1.0 if not V else 0.92), t, i, 1 if x < W / 2 else -1)
    fr = cv2.add(fr, cv2.GaussianBlur(glow, (0, 0), 10)); return _push(fr, push, 0.6)


def whitesea(t, u, snow=0.6, ship=0.0, push=0.0):
    """an empty polar sea; u (seconds since the explosion, or None): a hill of water stands up and falls"""
    fr = art('nsky2', lambda: _nsky(9)).copy(); glow = np.zeros_like(fr); _glints(fr, t, 170)
    if u is not None and u > 0:
        cx = W // 2; R = (400 if V else 520); f = max(0.0, 1 - u / 0.9); up = ease(u / 1.3); dn = ease((u - 2.6) / 3.2); hh = (430 if V else 400) * up * (1 - 0.94 * dn); rng = np.random.default_rng(3); wd = R * (0.55 + 0.45 * up + 0.35 * dn)
        m = np.zeros((H // 2, W // 2), np.float32); xs = np.linspace(-1, 1, 60); q = [(cx + wd * a, NHY + 26 - hh * (1 - abs(a) ** 2.3) * (1 + 0.05 * math.sin(a * 23 + t * 3))) for a in xs] + [(cx + wd, NHY + 34), (cx - wd, NHY + 34)]; cv2.fillPoly(m, [(np.array(q) / 2).astype(np.int32)], 1.0, cv2.LINE_AA)
        n_ = cv2.resize(art('spray', lambda: (lambda q: np.concatenate([q, q[::-1]]))(np.random.default_rng(6).random((13, 150)).astype(np.float32))), (W // 2, H // 2), interpolation=cv2.INTER_CUBIC); m = cv2.GaussianBlur(m, (0, 0), 5) * (0.70 + 0.30 * np.roll(n_, int(-t * 26), 0)); m = cv2.resize(m, (W, H))[..., None]; m[NHY + 40:] *= 0.6
        fr = (fr.astype(np.float32) * (1 - 0.95 * m) + np.array([228, 238, 246], np.float32) * m).clip(0, 255).astype(np.uint8)
        for i in range(260): a = rng.normal() * 0.5; v = rng.random(); y = NHY - hh * (0.4 + 0.9 * v) + 60 * dn * v; x = cx + wd * a * (1 + 0.3 * v); cv2.circle(fr, (int(x), int(min(y, NHY + 20))), 1 + int(3 * rng.random()), tuple(int(c * (0.9 - 0.7 * dn)) for c in (215, 228, 238)), -1, cv2.LINE_AA)
        cv2.ellipse(fr, (cx, NHY + 34), (int(min(W, 120 + 230 * u)), int(8 + 13 * u)), 0, 0, 360, tuple(int(c * max(0.25, 1 - u / 9)) for c in (180, 200, 216)), 4, cv2.LINE_AA)
        if f > 0: fr = (fr.astype(np.float32) * (1 - f) + 245 * f).clip(0, 255).astype(np.uint8)
    fr = cv2.add(fr, cv2.GaussianBlur(glow, (0, 0), 10)); rng = np.random.default_rng(4)
    for i in range(int(420 * snow)): z = 0.35 + 0.65 * rng.random(); x = (W * rng.random() - t * 60 * z + 20 * math.sin(t + i)) % W; y = (H * rng.random() + t * 110 * z) % H; cv2.circle(fr, (int(x), int(y)), 1 if z < 0.7 else 2, (int(200 * z),) * 3, -1, cv2.LINE_AA)
    return _push(fr, push, 0.6)


# ---- the city
CGY = int(H * (0.72 if V else 0.80))


def _city():
    """blocks: x, y, w, h, colour, threshold at which their light goes out"""
    r = np.random.default_rng(66); o = []
    for row, (hh, c, s) in enumerate((((0.30, 0.44), (20, 28, 44), 1.0), ((0.17, 0.33), (27, 37, 56), 1.15), ((0.07, 0.20), (36, 48, 70), 1.3))):
        x = -30
        while x < W:
            w = int((62 + 86 * r.random()) * s * (0.95 if V else 1.05)); h = int(H * (hh[0] + (hh[1] - hh[0]) * r.random()) * (0.84 if V else 1.0)); o.append((x, CGY - h, w, h, tuple(int(v * (0.88 + 0.24 * r.random())) for v in c), r.random(), int(r.integers(1 << 30)))); x += w + int(4 + 12 * r.random())
    return o


def _citymask():
    dark = np.zeros((H, W, 3), np.uint8); g = np.linspace(0, 1, CGY, dtype=np.float32)[:, None, None]; dark[:CGY] = (np.array([5, 8, 18], np.float32) * (1 - g) + np.array([18, 28, 46], np.float32) * g).astype(np.uint8); dark[CGY:] = (8, 11, 18); rng = np.random.default_rng(2)
    for _ in range(300): dark[int(CGY * 0.6 * rng.random()), int(W * rng.random())] = int(80 + 150 * rng.random())
    q = [(0, CGY)] + [(int(W * i / 14), int(CGY - H * (0.40 + 0.12 * math.sin(i * 1.1) + 0.05 * math.sin(i * 2.7)) * (0.8 if V else 1))) for i in range(15)] + [(W, CGY)]; cv2.fillPoly(dark, [np.array(q, np.int32)], (13, 20, 34), cv2.LINE_AA)
    lit = np.zeros((H, W, 3), np.uint8); th = np.full((H, W), 2.0, np.float32); hosp = None
    for j, (x, y, w, h, c, thr, sd) in enumerate(art('blocks', _city)):
        cv2.rectangle(dark, (x, y), (x + w, y + h), c, -1); cv2.line(dark, (x, y), (x + w, y), tuple(int(v * 1.5) for v in c), 2); cv2.rectangle(lit, (x, y), (x + w, y + h), (0, 0, 0), -1); cv2.rectangle(th, (x, y), (x + w, y + h), thr, -1); r = np.random.default_rng(sd); col = [(255, 206, 128), (255, 226, 170), (200, 222, 255)][sd % 3]
        for yy in range(y + 14, y + h - 16, 24):
            for xx in range(x + 10, x + w - 14, 20):
                if r.random() < 0.66: f = 0.55 + 0.45 * r.random(); cv2.rectangle(lit, (xx, yy), (xx + 9, yy + 12), tuple(int(v * f) for v in col), -1)
    hx, hy, hw, hh = int(W * (0.56 if V else 0.62)), CGY - int(H * 0.125), 190, int(H * 0.125); cv2.rectangle(dark, (hx, hy), (hx + hw, hy + hh), (72, 86, 108), -1); cv2.rectangle(lit, (hx, hy), (hx + hw, hy + hh), (0, 0, 0), -1); cv2.rectangle(th, (hx, hy), (hx + hw, hy + hh), -5.0, -1)      # the hospital keeps its light
    for yy in range(hy + 44, hy + hh - 10, 24): [cv2.rectangle(lit, (xx, yy), (xx + 11, yy + 12), (235, 244, 255), -1) for xx in range(hx + 12, hx + hw - 14, 22)]
    cv2.rectangle(lit, (hx + hw // 2 - 5, hy + 8), (hx + hw // 2 + 5, hy + 36), (235, 60, 52), -1); cv2.rectangle(lit, (hx + hw // 2 - 14, hy + 17), (hx + hw // 2 + 14, hy + 27), (235, 60, 52), -1)
    for i in range(0, W, 74): cv2.circle(lit, (i + 20, CGY + 30), 5, (255, 200, 120), -1, cv2.LINE_AA); th[CGY + 14:CGY + 46, i:i + 74] = 0.12 + 0.8 * ((i * 7919) % 101) / 101
    return dark, lit, cv2.resize(cv2.GaussianBlur(cv2.resize(lit, (W // 2, H // 2)), (0, 0), 7), (W, H)), th


def city(t, on, push=0.0, hosp=True):
    """on = share of the blocks that have light"""
    dark, lit, gl, th = art('city', _citymask); m = np.clip((on - th) * 22 + 0.5, 0, 1); 
    if not hosp: m = np.where(th < -1, 0, m)
    m = m[..., None]; fl = 1 + 0.03 * math.sin(t * 17) * math.sin(t * 5.3); fr = dark.astype(np.float32) * (0.80 + 0.35 * on) + lit.astype(np.float32) * m * fl + gl.astype(np.float32) * m * 1.5
    r = fr[CGY - 1:CGY - 1 - (H - CGY):-1][:H - CGY]; k = np.linspace(0.30, 0.03, r.shape[0])[:, None, None]; fr[CGY:CGY + r.shape[0]] += r * k * 0.9
    return _push(fr.clip(0, 255).astype(np.uint8), push, 0.6)


# ---- the gas terminal
def terminal(t, lvl, push=0.0, warn_=0.0):
    fr = np.zeros((H, W, 3), np.uint8); fl = int(H * (0.70 if V else 0.78)); g = np.linspace(0, 1, fl, dtype=np.float32)[:, None, None]; fr[:fl] = (np.array([8, 14, 28], np.float32) * (1 - g) + np.array([34, 52, 78], np.float32) * g).astype(np.uint8); fr[fl:] = (16, 21, 32); glow = np.zeros_like(fr); n = 3; rw = int(W * (0.128 if V else 0.115)); hh = int(H * (0.20 if V else 0.38))
    for i in range(n):
        cx = int(W * ((i + 0.5) / n * (0.98 if V else 0.90) + (0.01 if V else 0.05))); top, bot = fl - hh, fl + 6; cv2.ellipse(fr, (cx, bot), (rw, int(rw * 0.16)), 0, 0, 360, (104, 114, 130), -1, cv2.LINE_AA); cv2.rectangle(fr, (cx - rw, top), (cx + rw, bot), (150, 160, 176), -1); sh = np.linspace(1.08, 0.55, 2 * rw, dtype=np.float32)[None, :, None]; fr[top:bot, cx - rw:cx + rw] = (fr[top:bot, cx - rw:cx + rw] * sh).clip(0, 255).astype(np.uint8)
        cv2.ellipse(fr, (cx, top), (rw, int(rw * 0.30)), 0, 180, 360, (176, 186, 200), -1, cv2.LINE_AA)
        x0, x1, y0, y1 = cx - int(rw * 0.62), cx + int(rw * 0.62), top + 26, bot - 30; cv2.rectangle(fr, (x0, y0), (x1, y1), (16, 24, 38), -1); q = np.clip(lvl * n - i, 0, 1) if False else lvl; yl = int(y1 - (y1 - y0) * q); c = (70, 170, 230) if q > 0.4 else (240, 170, 70) if q > 0.12 else (235, 64, 52)
        if yl < y1 - 1: pts = [(x, int(yl + 4 * math.sin(x * 0.05 + t * 2 + i))) for x in range(x0, x1 + 1, 6)]; cv2.fillPoly(fr, [np.array([(x0, y1)] + pts + [(x1, y1)], np.int32)], c, cv2.LINE_AA); cv2.rectangle(glow, (x0, yl), (x1, y1), tuple(int(v * 0.12) for v in c), -1)
        for k in range(12): yy = int(y0 + (y1 - y0) * k / 11); cv2.line(fr, (x1 - (26 if k % 11 else 44), yy), (x1, yy), (190, 200, 214), 2, cv2.LINE_AA)
        cv2.line(fr, (cx + rw + 8, bot - 20), (cx + rw + 8, top - 40), (120, 130, 146), 5); cv2.circle(fr, (cx + rw + 8, top - 44), 6, (255, 80, 60) if int(t * 2 + i) % 2 else (90, 30, 24), -1, cv2.LINE_AA)
    cv2.line(fr, (0, fl + 34), (W, fl + 34), (120, 132, 150), 12, cv2.LINE_AA); cv2.line(fr, (0, fl + 58), (W, fl + 58), (96, 106, 124), 8, cv2.LINE_AA)
    return _push(cv2.add(fr, cv2.GaussianBlur(glow, (0, 0), 14)), push, 0.55)


# ---- Mihai's window in Constanta
MW = (W // 2 - (330 if V else 440), int(H * (0.29 if V else 0.15)), W // 2 + (330 if V else 440), int(H * (0.52 if V else 0.56)))


def _mroom():
    im = Image.new('RGB', (W, H), (30, 34, 40)); d = ImageDraw.Draw(im); fl = int(H * (0.76 if V else 0.84))
    for y in range(fl): d.line([(0, y), (W, y)], fill=tuple(int(v * (0.62 + 0.38 * y / fl)) for v in (70, 62, 52)))
    for x in range(0, W, 92): d.line([(x, 0), (x, fl)], fill=(52, 46, 39), width=2)
    d.rectangle([0, fl, W, H], fill=(38, 30, 26)); return np.array(im)


def _mview():
    w, h = MW[2] - MW[0], MW[3] - MW[1]; im = Image.new('RGB', (w, h), (12, 18, 34)); d = ImageDraw.Draw(im); r = np.random.default_rng(4)
    for y in range(int(h * .7)): d.line([(0, y), (w, y)], fill=tuple(int(a + (b - a) * y / (h * .7)) for a, b in ((10, 34), (15, 44), (30, 66))))
    d.rectangle([0, int(h * .70), w, h], fill=(14, 24, 40)); G = (200, 160, 60)
    for x0, s in ((int(w * .16), 1.0), (int(w * .70), 0.72)):                            # port cranes
        b = int(h * .74); T = int(b - h * .56 * s); d.line([(x0, b), (x0, T)], fill=G, width=9); d.line([(x0 + int(70 * s), b), (x0 + int(70 * s), T)], fill=G, width=9); d.line([(x0 - int(80 * s), T), (x0 + int(250 * s), T)], fill=G, width=8); d.line([(x0 + int(35 * s), T - int(60 * s)), (x0 + int(250 * s), T)], fill=G, width=4); d.line([(x0 + int(35 * s), T - int(60 * s)), (x0 - int(80 * s), T)], fill=G, width=4); d.line([(x0 + int(190 * s), T), (x0 + int(190 * s), T + int(110 * s))], fill=(180, 186, 196), width=3); d.rectangle([x0 + int(165 * s), T + int(110 * s), x0 + int(215 * s), T + int(140 * s)], fill=(180, 60, 50)); d.line([(x0, b), (x0 + int(70 * s), T)], fill=G, width=4)
    for i in range(22): x = int(w * r.random()); c = [(170, 60, 50), (50, 96, 150), (70, 130, 96), (190, 150, 60)][int(r.integers(4))]; y = int(h * .74) - 20 * int(r.integers(1, 3)); d.rectangle([x, y, x + 46, y + 18], fill=c)
    for i in range(16): x, y = int(w * r.random()), int(h * (.72 + .03 * r.random())); d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(255, 214, 140)); d.line([(x, int(h * .78)), (x, int(h * (.82 + .14 * r.random())))], fill=(92, 80, 56), width=2)
    return np.array(im)


def _mihai():
    im = Image.new('RGBA', (460 * SS, 560 * SS), (0, 0, 0, 0)); d = ImageDraw.Draw(im); E_ = lambda x0, y0, x1, y1, c: d.ellipse([x0 * SS, y0 * SS, x1 * SS, y1 * SS], fill=c); G = lambda q, c: d.polygon([(x * SS, y * SS) for x, y in q], fill=c); skin = (204, 156, 124)
    G([(56, 560), (74, 330), (132, 262), (262, 262), (322, 336), (336, 560)], (44, 72, 110)); G([(270, 330), (416, 446), (404, 492), (246, 424)], (38, 62, 96)); E_(388, 436, 434, 490, skin); G([(74, 402), (330, 402), (332, 428), (72, 428)], (226, 190, 70))                                   # work jacket with a reflective band
    G([(162, 232), (236, 232), (240, 282), (158, 282)], skin); E_(138, 110, 262, 256, skin); G([(134, 190), (132, 136), (174, 98), (238, 102), (258, 140), (212, 142), (172, 150), (160, 200)], (150, 150, 154)); G([(212, 212), (262, 206), (258, 226), (214, 230)], (150, 150, 154)); G([(230, 168), (252, 166), (252, 172), (230, 174)], (90, 80, 76))
    return np.array(im.resize((460, 560), Image.LANCZOS))


def _cat():
    im = Image.new('RGBA', (260 * SS, 200 * SS), (0, 0, 0, 0)); d = ImageDraw.Draw(im); E_ = lambda x0, y0, x1, y1, c: d.ellipse([x0 * SS, y0 * SS, x1 * SS, y1 * SS], fill=c); c, c2 = (216, 132, 62), (176, 98, 42)
    E_(30, 60, 210, 200, c); E_(150, 30, 232, 108, c); d.polygon([(x * SS, y * SS) for x, y in ((158, 50), (162, 12), (186, 36))], fill=c); d.polygon([(x * SS, y * SS) for x, y in ((200, 36), (226, 12), (226, 52))], fill=c); d.arc([4 * SS, 120 * SS, 110 * SS, 204 * SS], 60, 220, fill=c2, width=16 * SS)
    for i in range(4): d.arc([(60 + 26 * i) * SS, 62 * SS, (110 + 26 * i) * SS, 150 * SS], 200, 300, fill=c2, width=6 * SS)
    d.line([(176 * SS, 70 * SS), (188 * SS, 70 * SS)], fill=(50, 34, 24), width=4 * SS); d.line([(204 * SS, 70 * SS), (216 * SS, 70 * SS)], fill=(50, 34, 24), width=4 * SS); return np.array(im.resize((260, 200), Image.LANCZOS))


def pier(t, write=0.0, ring_=0.0, rain_=0.5, push=0.0):
    fr = art('mroom', _mroom).copy(); x0, y0, x1, y1 = MW; v = art('mview', _mview).copy(); h, w = v.shape[:2]; rng = np.random.default_rng(9)
    for i in range(int(150 * rain_)): x = int((w * rng.random() - t * 40) % w); y = int((h * rng.random() + t * 420) % h); cv2.line(v, (x, y), (x - 3, y + 16), (90, 106, 130), 1, cv2.LINE_AA)
    fr[y0:y1, x0:x1] = v; cv2.rectangle(fr, (x0 - 10, y0 - 10), (x1 + 10, y1 + 10), (176, 168, 150), 14); cv2.line(fr, ((x0 + x1) // 2, y0), ((x0 + x1) // 2, y1), (176, 168, 150), 9); cv2.rectangle(fr, (x0 - 40, y1 + 14), (x1 + 40, y1 + 34), (190, 182, 164), -1)
    ct = art('cat', _cat); br = 1 + 0.02 * math.sin(t * 1.7); ct = cv2.resize(ct, (int(260 * (0.86 if V else 0.95)), int(200 * (0.86 if V else 0.95) * br)), interpolation=cv2.INTER_AREA); blit(fr, ct, x1 - (250 if V else 280), y1 + 18, 1, 'lb')
    ty = int(H * (0.70 if V else 0.765)); sc = 1.0 if V else 0.95; pw, ph = int(460 * sc), int(560 * sc); cx = W // 2; X = cx - (470 if V else 600); cv2.rectangle(fr, (X + 40, ty - int(330 * sc)), (X + 78, ty + 260), (70, 50, 36), -1); blit(fr, cv2.resize(art('mih', _mihai), (pw, ph), interpolation=cv2.INTER_AREA), X, ty - ph + int(78 * sc) + int(2 * math.sin(t * 1.2)))
    tw = 440 if V else 560; cv2.rectangle(fr, (cx - tw + 60, ty - 10), (cx + tw, ty + 26), (140, 100, 64), -1); cv2.rectangle(fr, (cx - tw + 60, ty + 26), (cx + tw, ty + 40), (98, 68, 44), -1); [cv2.rectangle(fr, (x_ - 14, ty + 40), (x_ + 14, ty + 300), (88, 60, 40), -1) for x_ in (cx - tw + 100, cx + tw - 40)]
    px = cx - (50 if V else 80); q = np.array([(px - 90, ty - 12), (px + 84, ty - 12), (px + 104, ty - 40), (px - 62, ty - 40)], np.int32); cv2.fillPoly(fr, [q], (240, 236, 226), cv2.LINE_AA)
    for i in range(3): u = np.clip(write * 3 - i, 0, 1); yy = ty - 34 + 8 * i; u > 0 and cv2.line(fr, (px - 56 - 8 * i, yy), (int(px - 56 - 8 * i + 130 * u), yy), (60, 66, 90), 2, cv2.LINE_AA)
    rx = cx + (190 if V else 250); cv2.rectangle(fr, (rx, ty - 92), (rx + 170, ty - 10), (46, 52, 60), -1); cv2.circle(fr, (rx + 46, ty - 50), 28, (28, 32, 38), -1, cv2.LINE_AA); cv2.rectangle(fr, (rx + 88, ty - 78), (rx + 156, ty - 54), (240, 176, 80), -1); cv2.line(fr, (rx + 150, ty - 92), (rx + 178, ty - 180), (150, 156, 166), 4, cv2.LINE_AA)         # port radio
    fx = cx + (70 if V else 110); bz = 3 * math.sin(t * 60) * ring_ * (1 if (t % 1.7) < 0.9 else 0); on = ring_ * (1 if (t % 1.7) < 0.9 else 0.35); cv2.fillPoly(fr, [np.array([(fx + bz - 28, ty - 12), (fx + bz + 34, ty - 12), (fx + bz + 46, ty - 26), (fx + bz - 14, ty - 26)], np.int32)], tuple(int(40 + (v - 40) * on) for v in (150, 210, 255)), cv2.LINE_AA)
    ly = int(H * (0.262 if V else 0.12)); m = np.zeros((H // 4, W // 4), np.float32); cv2.fillPoly(m, [np.array([(cx - 60, ly), (cx + 60, ly), (cx + (560 if V else 800), H), (cx - (560 if V else 800), H)]) // 4], 1.0); m = cv2.resize(cv2.GaussianBlur(m, (0, 0), 16), (W, H))[..., None]
    f = fr.astype(np.float32) * (0.44 + 0.70 * m) + np.array([26, 17, 6], np.float32) * m; f[y0:y1, x0:x1] = f[y0:y1, x0:x1] * 0.35 + fr[y0:y1, x0:x1].astype(np.float32) * 0.65; fr = f.clip(0, 255).astype(np.uint8)
    cv2.line(fr, (cx, 0), (cx, ly - 40), (20, 20, 22), 5); cv2.fillPoly(fr, [np.array([(cx - 28, ly - 44), (cx + 28, ly - 44), (cx + 78, ly), (cx - 78, ly)])], (60, 110, 96), cv2.LINE_AA); g = np.zeros_like(fr); cv2.ellipse(g, (cx, ly + 4), (56, 14), 0, 0, 360, (255, 220, 150), -1)
    if ring_ > 0: cv2.circle(g, (fx, ty - 20), 40, tuple(int(v * 0.5 * on) for v in (120, 180, 255)), -1, cv2.LINE_AA)
    return _push(cv2.add(cv2.add(fr, g), cv2.GaussianBlur(g, (0, 0), 24)), push, 0.55)


# ---- the smithy: a shell becomes a knife
def smithy(t, u, push=0.0):
    fr = np.zeros((H, W, 3), np.float32); yy, xx = np.mgrid[0:H:4, 0:W:4].astype(np.float32); cx, cy = W * 0.5, H * (0.60 if V else 0.62); g = np.exp(-(((xx - cx) / (W * 0.42)) ** 2 + ((yy - cy) / (H * 0.34)) ** 2)); fl = 1 + 0.07 * math.sin(t * 11) * math.sin(t * 4.1); fr += np.array([14, 13, 17], np.float32) + cv2.resize(g, (W, H))[..., None] * np.array([120, 50, 16], np.float32) * fl; fr = fr.clip(0, 255).astype(np.uint8); glow = np.zeros_like(fr)
    ay = int(H * (0.66 if V else 0.74)); cv2.fillPoly(fr, [np.array([(cx - 330, ay), (cx + 260, ay), (cx + 380, ay + 26), (cx + 230, ay + 60), (cx + 110, ay + 76), (cx + 120, ay + 170), (cx + 200, ay + 214), (cx - 200, ay + 214), (cx - 120, ay + 170), (cx - 110, ay + 76), (cx - 330, ay + 46)], np.int32)], (52, 56, 66), cv2.LINE_AA); cv2.line(fr, (int(cx - 330), ay), (int(cx + 260), ay), (120, 126, 140), 4, cv2.LINE_AA)
    k = ease(u); hot = math.sin(math.pi * min(1, max(0, u))) ; q0 = np.array([(-250, -40), (120, -40), (200, -28), (262, 0), (200, 28), (120, 40), (-250, 40), (-250, 0)], np.float32); q1 = np.array([(-120, -58), (150, -52), (228, -30), (262, 4), (150, 14), (-120, 14), (-300, 8), (-300, -30)], np.float32); p = q0 + (q1 - q0) * k; oy = ay - 44 + 26 * k; col = np.array([150, 152, 150]) * (1 - hot) + np.array([255, 130, 40]) * hot if u < 1 else np.array([205, 212, 222]); q = (p + (cx, oy)).astype(np.int32)
    cv2.fillPoly(fr, [q], tuple(int(v) for v in col), cv2.LINE_AA); hot > 0.05 and cv2.fillPoly(glow, [q], tuple(int(v * hot * 0.8) for v in (255, 110, 30)), cv2.LINE_AA)
    if k > 0.6: a = (k - 0.6) / 0.4; h_ = np.array([(-300, -30), (-120, -34), (-120, 8), (-300, 8)]) + (cx, oy); cv2.fillPoly(fr, [h_.astype(np.int32)], tuple(int(v * a + 90 * (1 - a)) for v in (116, 76, 46)), cv2.LINE_AA)
    else: cv2.rectangle(fr, (int(cx - 210), int(oy - 40)), (int(cx - 196), int(oy + 40)), (190, 140, 60), -1)
    hb = abs(math.sin(t * 3.6)) if u < 1 else 1; hx, hy = cx + 40, oy - 70 - 190 * hb; cv2.line(fr, (int(hx), int(hy)), (int(hx + 330), int(hy - 90)), (112, 78, 50), 20, cv2.LINE_AA); cv2.rectangle(fr, (int(hx - 44), int(hy - 40)), (int(hx + 44), int(hy + 40)), (92, 98, 112), -1)
    rng = np.random.default_rng(int(t * 3.6 / math.pi)); age = (t * 3.6 / math.pi % 1)
    if u < 1:
        for i in range(60): an = -math.pi * rng.random(); v = 150 + 520 * rng.random(); X_, Y_ = hx + v * age * math.cos(an), oy - 30 + v * age * math.sin(an) + 420 * age * age; b = max(0, 1 - age * 1.2); b > 0.15 and cv2.circle(fr, (int(X_), int(Y_)), 3, tuple(int(c * b + 20) for c in (255, 190, 90)), -1, cv2.LINE_AA); cv2.circle(glow, (int(X_), int(Y_)), 6, tuple(int(c * b * 0.6) for c in (255, 140, 40)), -1, cv2.LINE_AA)
    return _push(cv2.add(fr, cv2.GaussianBlur(glow, (0, 0), 12)), push, 0.6)


# ------------------------------------------------------------------ geography: the whole world, not only Europe
for _f in json.load(open(os.path.join(A, 'ne_10m_admin_0_countries.geojson')))['features']:
    _k = _f['properties']['ADM0_A3']
    if _k in COUNTRIES and _k not in ('RUS', 'NOR', 'FRA', 'KAZ', 'IND', 'CHN', 'SAU', 'IRN', 'PAK'): continue
    _g = shape(_f['geometry']).intersection(box(-170, -45, 179.9, 83.5))
    if _g.is_empty: continue
    COUNTRIES[_k] = transform(lambda x, y, z=None: merc(x, y), _g.simplify(0.004, preserve_topology=False))
    if _k not in COUNTRIES_RAW: COUNTRIES_RAW.append(_k)
polys.cache_clear()
ALL = list(COUNTRIES.keys())


def _ice_polys():
    if 'ice' not in _ART:
        o = []
        for f in json.load(open(os.path.join(A, 'glac_50m.geojson')))['features']:
            g = shape(f['geometry'])
            for p in getattr(g, 'geoms', [g]):
                if p.bounds[2] < -10 and p.bounds[3] > 59: q = np.asarray(p.exterior.coords); o.append(np.c_[merc(q[:, 0], q[:, 1])])
        _ART['ice'] = o
    return _ART['ice']


def pulse(fr, x, y, t, col, r=70, n=2):
    for k in range(n):
        q = ((t * 45 + k * r / n) % r)
        cv2.circle(fr, (int(x), int(y)), int(q) + 10, tuple(int(v * (1 - q / r)) for v in col), 2, cv2.LINE_AA)


def dot(fr, glow, x, y, r, col, g=1.0):
    cv2.circle(fr, (int(x), int(y)), int(r), col, -1, cv2.LINE_AA)
    if g > 0: cv2.circle(glow, (int(x), int(y)), int(r * 1.7), tuple(int(v * 0.6 * g) for v in col), -1, cv2.LINE_AA)


def shipicon(fr, x, y, s, col, d=1):
    I = lambda q: np.round(np.array([(a * d, b) for a, b in q]) * s + (x, y)).astype(np.int32)
    cv2.fillPoly(fr, [I([(-1.1, 0), (1.25, 0), (0.95, 0.42), (-0.95, 0.42)])], col, cv2.LINE_AA); cv2.fillPoly(fr, [I([(-0.45, -0.45), (0.3, -0.45), (0.42, 0), (-0.5, 0)])], col, cv2.LINE_AA)
    cv2.line(fr, tuple(I([(-0.05, -0.45)])[0]), tuple(I([(-0.05, -0.95)])[0]), col, max(1, int(s * 0.12)), cv2.LINE_AA)


def subicon(fr, x, y, s, col, d=1):
    cv2.ellipse(fr, (int(x), int(y)), (int(s * 1.35), int(s * 0.32)), 0, 0, 360, col, -1, cv2.LINE_AA); cv2.rectangle(fr, (int(x - s * 0.25), int(y - s * 0.62)), (int(x + s * 0.25), int(y)), col, -1)


def track(fr, glow, c, a, b, u, col, curv=0.14, wd=3, head=7, seg=9):
    """a dashed arc that grows from a to b (geographic points); returns the head"""
    pth = bez(scr(*a, c), scr(*b, c), curv, 90); m = int(89 * min(1, max(0, u)))
    if m < 2: return pth[0]
    dashed(fr, [tuple(q) for q in pth[:m:2]], col, wd, seg)
    if head: dot(fr, glow, *pth[m - 1], head, col, 0.8)
    return pth[m - 1]
# ------------------------------------------------------------------ frame
FACTOR = {'strait': 0.55, 'kinmen': 0.20, 'plan58': 0.32, 'matsu': 0.5, 'silent': 0.45, 'chips': 0.4, 'fleetin': 0.42, 'nineteen': 0.45, 'lopnur': 0.6, 'tally': 0.3, 'sentence': 0.45, 'dark': 0.6, 'deal': 0.5, 'barents': 0.6,
          'cuba62': 0.35, 'coral57': 0.3, 'trace': 0.6, 'room': 0.26, 'novaya': 0.5, 'seven': 0.5, 'poll': 0.55}
FEDS = ('barents', 'trace', 'room', 'novaya', 'seven', 'poll')
REALS = ('kinmen', 'plan58', 'knives', 'cuba62', 'b59', 'coral57')
WCL = ('strait', 'kinmen', 'matsu', 'dark', 'chips')      # close-ups


def fills_for(t, sid):
    C, T, U = {'CHN'}, {'TWN'}, {'USA'}
    if sid in ('strait', 'chips'): return [(C, REDC, 0.16), (T, TWC, 0.30)]
    if sid == 'kinmen': return [(C, REDC, 0.18), (T, TWC, 0.55)]
    if sid == 'plan58': return [(C, REDC, 0.20), (T, TWC, 0.42)]
    if sid == 'matsu': return [(C, REDC, 0.16), (T, TWC, 0.36)]
    if sid in ('silent', 'fleetin', 'deal'): return [(C, REDC, 0.24), (T, TWC, 0.50), ({'JPN'}, USC, 0.12)]
    if sid == 'nineteen': return [(C, REDC, 0.24 + 0.16 * fade_in(t, W_('n19', 'card', 0.5), 0.6)), (T, TWC, 0.50)]
    if sid in ('lopnur', 'sentence'): return [(C, REDC, 0.24), (T, TWC, 0.50)]
    if sid == 'tally': return [(C, REDC, 0.16), ({'RUS'}, REDC, 0.12), ({'PRK'}, AMBER, 0.75 * fade_in(t, W_('n23', 'North', 0.85), 0.4))]
    if sid == 'dark': return [(C, REDC, 0.12), (T, TWC, 0.24 * (1 - fade_in(t, T_DARK, 2.0)))]
    if sid in ('barents', 'trace', 'novaya', 'poll'): return [(FED, BLUE, 0.28), ({'RUS'}, REDC, 0.30)]
    if sid == 'cuba62': return [({'USA'}, BLUE, 0.22), ({'CUB'}, REDC, 0.55)]
    if sid == 'coral57': return [({'RUS'}, REDC, 0.22)]
    if sid == 'seven': return [(FED, BLUE, 0.26), ({'RUS'}, REDC, 0.24), (C, REDC, 0.18)]
    if sid == 'room': return [(FED, BLUE, 0.16)]
    return []


def pushk(t, sid):
    o = next(s for s in SCENES if s['id'] == sid); return ease(min(1, max(0, (t - o['t0']) / (o['t1'] - o['t0']))))


def drawn(t, sid):
    p = pushk(t, sid)
    if sid == 'open': return undersea(t, x=0.60 if not V else 0.57, torp=0.05 + 0.62 * ease((t - E('open') + 0.6) / max(4, S('title') - E('open'))), far=1.0, dark=0.72 if not V else 0.95, push=p)
    if sid == 'tanks': return terminal(t, 0.985 - 0.02 * p, p)
    if sid == 'knives': return smithy(t, (t - W_('n10', 'turn', 0.35)) / 4.2, p)
    if sid == 'night7': return city(t, 1.05 - 0.63 * ease((t - S('n16') - 0.4) / 3.5) - 0.22 * ease((t - W_('n17', 'Then', 0.3)) / 3.0), p)
    if sid == 'boats': return boats40(t, 0.05 + 0.95 * ease((t - S('n27')) / max(6, S('n28') + 4 - S('n27'))), ease((t - W_('n29', 'aside', 0.95) + 0.3) / 2.2), 0.30 * ease((t - W_('n29', 'aside', 0.95)) / 2.5), p)
    if sid == 'valve': return city(t, 0.02 + 1.03 * ease((t - T_VALVE - 0.2) / 5.0), p)
    if sid == 'pier': return pier(t, ease((t - S('n32')) / max(5, S('ro1') - S('n32'))), 0.0, 0.5, p)
    if sid == 'antenna':
        u = ease((t - W_('n37', 'up,', 0.4)) / 5.0); return undersea(t, y=(0.66 if not V else 0.60) - (0.245 if not V else 0.10) * u, ang=4.0 * math.sin(math.pi * u), antenna=max(0.001, ease((t - S('n37') - 7.0) / 2.0)) if u > 0.05 else 0.001, tx=fade_in(t, W_('n37', 'They', 0.93), 0.4), dark=0.9, push=p)
    if sid == 'b59':
        u = ease((t - W_('n40', 'comes', 0.55)) / 3.5); return undersea(t, '62', y=(0.62 if not V else 0.56) - 0.14 * u, ang=5.0 * math.sin(math.pi * u), charges=1 if t < W_('n40', 'calms', 0.3) else 0, dark=0.8 + 0.3 * u, push=p)
    if sid == 'nobody': return undersea(t, 'ru', x=0.5, y=0.54, dark=0.55, push=p)
    if sid == 'hunt':
        u = ease((t - W_('n43', 'going', 0.6)) / 3.0); w_ = max(0.0, (t - T_FLASH) / 1.0); run = (t - S('il2') + 0.6) / max(6, T_FLASH - S('il2') + 0.6)
        im = undersea(t, x=0.60 if not V else 0.57, y=0.46 + 0.05 * u, ang=-3.5 * math.sin(math.pi * u), far=fade_in(t, T_TUBE - 0.3, 1.2), torp=min(1, 0.02 + 0.97 * run) if t > S('il2') - 0.6 else None, ping_=0.0, dark=0.72, white=min(1.2, w_), push=p); z = ease((t - T_FLASH - 0.75) / 0.8)
        return (im.astype(np.float32) * (1 - z) + np.array([6, 9, 16], np.float32) * z).astype(np.uint8) if z > 0 else im
    if sid == 'surface': return whitesea(t, t - T_DOME, 0.6, push=p)
    if sid == 'answer': return whitesea(t, t - T_ANSW, 0.25, push=p)
    if sid == 'pier2': return pier(t, ease((t - W_('n55', 'writes', 0.88)) / 2.5), 1.0 if t < W_('n55', 'sits', 0.78) else 0.0, 1.0, p)


def render(t):
    sc = next((s for s in SCENES if s['t0'] <= t < s['t1']), SCENES[-1])
    if sc.get('card'):
        return render_card(t, sc)
    sid = sc['id']; c = sc['a']
    if sid in ART:
        fr = drawn(t, sid)
        if sid == 'open' or (sid == 'hunt' and S('il2') < t < T_FLASH):      # alarm: the edges breathe red
            k = 0.20 * (0.5 + 0.5 * math.sin(t * 4.2)); fr = (fr.astype(np.float32) * (1 - k * (1 - VIG * 0.9)) + np.array([200, 20, 16], np.float32) * k * (1 - VIG * 0.9) * 1.6).clip(0, 255).astype(np.uint8)
    else:
        c = shot_cam(sc, t)
        base, lights = scene_map(sc).render(c)
        fr = base.copy()
        for isos, col, a in fills_for(t, sid):
            if a <= 0: continue
            ps = scr_polys(isos, c)
            if not ps: continue
            ov = fr.copy(); cv2.fillPoly(ov, ps, col, cv2.LINE_AA)
            cv2.addWeighted(ov, a, fr, 1 - a, 0, fr)
        L = lights.astype(np.float32) * (FACTOR.get(sid, 0.6) / 120.0)
        if sid in ('dark', 'deal'):                                 # the island goes dark, block by block
            k = 0.35 + 0.65 * (1 - ease((t - T_DARK) / 2.2)) if sid == 'dark' else 0.45
            if sid == 'dark' and t > T_DARK: k *= max(0.02, 1 - ease((t - T_DARK) / 2.2)) if True else 1
            m = poly_mask({'TWN'}, c); m = cv2.resize(cv2.GaussianBlur(cv2.dilate(m, np.ones((5, 5))), (0, 0), 2), (W, H))[..., None]; L *= 1 - m * (1 - k)
        fr = (np.clip(fr.astype(np.float32) / 255 + L, 0, 1) * 255).astype(np.uint8)
        cv2.polylines(fr, scr_polys(ALL, c), True, BORDER, 1, cv2.LINE_AA)
        glow = np.zeros_like(fr)
        if sid in FEDS:                                              # the border of the Federation
            ps = scr_polys(FED, c)
            cv2.polylines(fr, ps, True, (130, 175, 255), 2, cv2.LINE_AA); cv2.polylines(glow, ps, True, (48, 88, 184), 3, cv2.LINE_AA)
        scene_fx(fr, glow, sid, t, c)
        fr = cv2.add(fr, cv2.GaussianBlur(glow, (0, 0), 9 if V else 8))
        fr = rotate(fr, scene_angle(sc, t))
    dim = {'room': 0.35, 'chips': 0.25, 'tally': 0.40}.get(sid, 0.0)
    if dim > 0: fr = (fr.astype(np.float32) * (1 - dim)).astype(np.uint8)
    if sid in REALS:                                                 # real history: slightly desaturated
        g = fr.mean(2, keepdims=True); fr = (fr.astype(np.float32) * 0.70 + g * np.array([1.06, 1.0, 0.90], np.float32) * 0.30).clip(0, 255).astype(np.uint8)
    fr = (fr.astype(np.float32) * VIG).astype(np.uint8)
    overlays(fr, t, sid, c)
    if sid == 'surface' and t < T_DOME: fr = (fr.astype(np.float32) * (1 - 0.0)).astype(np.uint8)
    return fr


_R13 = np.random.default_rng(13)
LINE1 = [(119.62 + 0.10 * math.sin(i * 1.7) - 0.0, 25.55 - 0.40 * i) if i < 8 else (120.05, 22.2) for i in range(8)]      # the white line west of the island
LINE1 = [(120.55 - 0.115 * i - (0.25 if i > 5 else 0) * (i - 5) * 0, 25.55 - 0.42 * i) for i in range(8)]
LINE2 = [(x - 0.42, y + 0.06) for x, y in LINE1]
TRAFF = [((118.6 + 0.35 * i, 21.6 + 0.30 * (i % 3)), (119.3 + 0.14 * i, 23.0 + 0.36 * i)) for i in range(5)]
PLA = [(121.0 + 2.3 * math.cos(a) * (1.0 + 0.25 * (i % 3)), 23.7 + 2.5 * math.sin(a) * (1.0 + 0.2 * (i % 2))) for i, a in enumerate(np.linspace(0, math.tau, 46, endpoint=False))] + [(126 + 13 * q[0], 14.5 + 12 * q[1]) for q in _R13.random((44, 2))] + [(116.5 + 3.5 * q[0], 18 + 3 * q[1]) for q in _R13.random((14, 2))]
AIRB = [(118.0, 24.7), (119.3, 26.0), (117.6, 26.4), (120.6, 27.9), (116.6, 23.5), (118.9, 28.9)]
ROUTES = [((5.0, 72.6), 0), ((8.0, 73.6), 1), ((3.0, 71.4), 2), ((10.0, 71.0), 3), ((1.0, 70.3), 4), ((6.0, 69.7), 5), ((12.0, 74.6), 6), ((-1.0, 73.2), 7), ((14.0, 72.4), 8), ((-3.0, 71.6), 9), ((16.0, 73.6), 10)]
SEVEN = [((30.7, 43.75), 'BLACK SEA', 'b'), ((23.9, 55.6), 'LITHUANIA', 'l'), ((39.0, 74.3), 'BARENTS · FRANCE', 't'), (LOPN, 'LOP NUR', 'b'), ((36.0, 72.3), 'CALYPSO', 'l'), ((37.5, 70.6), 'THE ANSWER', 'r'), (NZ, 'NOVAYA ZEMLYA', 'r')]


def scene_fx(fr, glow, sid, t, c):
    BL, RD = (60, 130, 245), RED_
    def pt(p, txt, side='r', col=BL, sz=P - 2, a=1.0):
        x, y = scr(*p, c)
        if a > 0 and on_screen(x, y): pin(fr, x, y, txt, sz, side, color=col, alpha=a)
        return x, y
    def ln(p, a_, s=16, d=1):
        x, y = scr(*p, c); shipicon(fr, x, y, s, a_, d)
    if sid == 'strait':
        pt(TAIC, 'TAICHUNG · MEI', 'r', TWC, P); k = fade_in(t, W_('n2', 'line', 0.3), 0.6); g = fade_in(t, W_('n2', 'grey', 0.78), 0.6)
        for i, (a, b) in enumerate(TRAFF):
            u = min(1, 0.25 + 0.10 * (t - S('n1'))) if True else 1; u = 0.62 * ease((t - S('n1') + 2) / 8.0) + 0.05 * i; x, y = scr(a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u, c); shipicon(fr, x, y, 15 if not V else 17, GOLD, 1); t > S('n3') and int(t * 2 + i) % 2 and blit(fr, text_spr('WAIT', 'mono', 18, (255, 214, 120), 500), x, y + 14, 1, 'ct')
        for i, p in enumerate(LINE1):
            q = fade_in(t, W_('n2', 'line', 0.3) - 0.3 + 0.08 * i, 0.3)
            if q > 0: x, y = scr(p[0] - 0.55, p[1], c); shipicon(fr, x, y, 18 if not V else 20, tuple(int(v * q) for v in WHT), -1); cv2.circle(glow, (int(x), int(y)), 14, tuple(int(v * q * 0.35) for v in WHT), -1, cv2.LINE_AA)
        if k > 0: dashed(fr, [scr(p[0] - 0.55, p[1], c) for p in LINE1], tuple(int(v * k * 0.7) for v in WHT), 2, 7)
        if g > 0:
            for i, p in enumerate(LINE2): x, y = scr(p[0] - 0.75, p[1], c); shipicon(fr, x, y, 22, tuple(int(v * g) for v in (126, 136, 152)), -1)
        if t > S('n3'): x, y = scr(119.75, 24.1, c); 
    if sid == 'kinmen':
        a, b = pt(XIAM, 'CHINA', 'l' if not V else 't', RD, P), pt((118.38, 24.44), 'KINMEN · TAIWAN', 'r' if not V else 'b', TWC, P)
        if S('n6') < t < S('n7'): k = fade_in(t, W_('n6', 'kilometres', 0.9) - 0.4, 0.4); q0, q1 = scr(118.165, 24.47, c), scr(118.285, 24.45, c); k > 0 and (cv2.line(fr, tuple(map(int, q0)), tuple(map(int, q1)), (255, 255, 255), 3, cv2.LINE_AA), blit(fr, text_spr('A FEW KM', 'osw', 30, (255, 255, 255), 600, stroke=3), (q0[0] + q1[0]) / 2, q0[1] - 50, k, 'ct'))
        if t > W_('n7', 'fire', 0.35):
            T0 = W_('n7', 'fire', 0.35); rng = np.random.default_rng(23)
            for i in range(150):
                ta = T0 + i * 0.055; u = (t - ta) / 1.1; s0 = [(118.05, 24.60), (118.22, 24.62), (118.42, 24.62), (118.02, 24.42)][i % 4]; e0 = (118.32 + 0.13 * rng.random(), 24.41 + 0.075 * rng.random())
                if 0 < u < 1: pth = bez(scr(*s0, c), scr(*e0, c), 0.22 if s0[0] < e0[0] else -0.2, 24); m = int(23 * u); cv2.line(fr, tuple(map(int, pth[max(0, m - 3)])), tuple(map(int, pth[m])), (255, 210, 130), 3, cv2.LINE_AA); cv2.circle(glow, tuple(map(int, pth[m])), 7, (200, 100, 40), -1, cv2.LINE_AA)
                elif 1 <= u < 2.4: x, y = scr(*e0, c); q = (u - 1) / 1.4; cv2.circle(fr, (int(x), int(y)), int(4 + 12 * q), tuple(int(v * (1 - q)) for v in (255, 190, 90)), 2, cv2.LINE_AA); cv2.circle(glow, (int(x), int(y)), int(12 + 10 * q), tuple(int(v * (1 - q)) for v in (230, 110, 30)), -1, cv2.LINE_AA)
    if sid == 'plan58':
        pt((118.36, 24.45), 'KINMEN', 'b' if V else 'l', TWC, P - 4); off = fade_in(t, W_('n9', 'not', 0.12), 0.4)
        for i, p in enumerate(AIRB):
            k = fade_in(t, W_('n8', 'air', 0.45) + 0.12 * i, 0.3) * (1 - 0.75 * off); x, y = scr(*p, c)
            if k > 0: cv2.circle(fr, (int(x), int(y)), int(26 + 4 * math.sin(t * 4 + i)), tuple(int(v * k) for v in RD), 3, cv2.LINE_AA); cv2.line(fr, (int(x) - 36, int(y)), (int(x) + 36, int(y)), tuple(int(v * k) for v in RD), 2); cv2.line(fr, (int(x), int(y) - 36), (int(x), int(y) + 36), tuple(int(v * k) for v in RD), 2)
        k = fade_in(t, W_('n8', 'Shanghai', 0.95) - 0.3, 0.3); x, y = pt(SHANG, 'SHANGHAI', 'r' if not V else 't', RD, P, k)
        if k > 0 and off < 1: pulse(fr, x, y, t, RD, 120, 3)
        if off > 0: x, y = scr(118.6, 27.2 if not V else 30.4, c); blit(fr, text_spr('NOT YET', 'osw', 120, (255, 255, 255), 700, stroke=6), int(x), int(y), off * (1 - fade_in(t, W_('n9', 'secret', 0.45), 0.4)), 'cm')
    if sid == 'matsu':
        a = pt(MATSU, 'MATSU ISLANDS', 't' if V else 'l', TWC, P); pt(TAIPEI, 'TAIPEI', 'r' if not V else 'b', TWC, P - 4)
        for i, (e, cv_) in enumerate((((121.42, 25.18), 0.16), ((121.05, 25.05), -0.10))):
            pth = bez(scr(*MATSU, c), scr(*e, c), cv_, 80); cut = t > T_CUTS[i]; m = 34 + 10 * i; col = (110, 220, 255) if not cut else (92, 100, 116)
            if not cut: cv2.polylines(fr, [pth.astype(np.int32)], False, col, 4, cv2.LINE_AA); [cv2.circle(glow, tuple(map(int, pth[int((t * 30 + 20 * j) % 80)])), 9, (60, 150, 190), -1, cv2.LINE_AA) for j in range(4)]
            else: cv2.polylines(fr, [pth[:m - 2].astype(np.int32)], False, col, 4, cv2.LINE_AA); cv2.polylines(fr, [pth[m + 2:].astype(np.int32)], False, col, 4, cv2.LINE_AA); x_mark(fr, *pth[m], 24, RD, 7)
            x, y = pth[m]; s_ = -1 if i else 1; X_ = x - s_ * (130 * (1 - ease((t - S('n11') - 1.5) / max(1, T_CUTS[i] - S('n11') - 1.5))) - 60 * ease((t - T_CUTS[i]) / 4)); shipicon(fr, X_, y - 26, 24, (255, 150, 130), s_)
    if sid == 'silent':
        n = int(len(PLA) * ease((t - W_('n13', 'hundred', 0.35) + 0.8) / 3.2)); pt((121.0, 23.7), 'TAIWAN', 'l', TWC, P - 2); pt(GUAM, 'GUAM · US BASE', 'l' if not V else 'b', USC, P - 4)
        for i, p in enumerate(PLA[:n]): x, y = scr(p[0] + 0.12 * math.sin(t * 0.4 + i), p[1] + 0.10 * math.cos(t * 0.5 + i * 2), c); shipicon(fr, x, y, 12 if not V else 13, WHT if i % 3 == 0 else (255, 130, 110), 1 if i % 2 else -1)
        k = fade_in(t, W_('n14', 'closing', 0.7), 0.8)
        if k > 0: x, y = scr(121.0, 23.7, c); r = km_px(23.7, c) * 330; cv2.circle(fr, (int(x), int(y)), int(r), tuple(int(v * k) for v in RD), 4, cv2.LINE_AA); cv2.circle(glow, (int(x), int(y)), int(r), tuple(int(v * k * .5) for v in RD), 7, cv2.LINE_AA)
    if sid == 'chips' and not V: pt((120.95, 24.78), 'TAIWAN', 'b', TWC, P - 2)
    if sid == 'fleetin':
        pt((121.0, 23.7), 'TAIWAN', 'l' if not V else 'b', TWC, P - 2); u0 = S('n18')
        for i, p in enumerate(PLA[:46]): x, y = scr(*p, c); cv2.circle(fr, (int(x), int(y)), 4, (255, 130, 110), -1, cv2.LINE_AA)
        for i, (a, w, f, nm, cv_, sd) in enumerate(((YOKO, 'Japan', 0.30, 'JAPAN', 0.10, 'r' if not V else 't'), ((158.0, 20.5), 'Hawaii', 0.38, 'HAWAII', -0.08, 't'), ((103.0, 2.0), 'Atlantic', 0.46, 'ATLANTIC', 0.10, 'b'))):
            q = W_('n18', w, f); u = ease((t - q) / 4.0)
            if t > q - 0.2:
                h_ = track(fr, glow, c, a, (FLT[0] - 1.5 + i * 1.2, FLT[1] - 1.2 * i), u * 0.94, USC, cv_, 4, 0, 10); [shipicon(fr, h_[0] - 24 * j, h_[1] + 16 * (j % 2), 20, (255, 220, 195), -1) for j in range(3)]; x, y = scr(*a, c)
                if on_screen(x, y): pin(fr, x, y, nm, P - 4, sd, color=USC, alpha=fade_in(t, q, 0.3))
        k = fade_in(t, W_('n18', 'gas', 0.72), 0.3); x, y = scr(126.4, 22.0, c); k > 0 and (dot(fr, glow, x, y, 9, GOLD), pin(fr, x, y, 'GAS SHIP', P - 6, 'b', color=GOLD, alpha=k))
    if sid == 'nineteen':
        x, y = pt(BEIJ, 'BEIJING', 't', RD, P); pulse(fr, x, y, t, RD, 130, 3); k = fade_in(t, W_('n19', 'card', 0.5), 0.5); x, y = scr(*LOPN, c); k > 0 and (pulse(fr, x, y, t, GOLD, 150, 3), dot(fr, glow, x, y, 10, GOLD, k)); track(fr, glow, c, BEIJ, LOPN, ease((t - W_('n19', 'card', 0.5)) / 2.0), RD, 0.14)
    if sid in ('lopnur', 'sentence'):
        x, y = scr(*LOPN, c); q = t - T_TEST
        if sid == 'lopnur':
            if q > 0:
                sh = 9 * math.exp(-q * 1.6) * math.sin(q * 60); fr[:] = np.roll(fr, int(sh), 1)
                for j in range(7):
                    r = (q - 0.30 * j) * 210
                    if 0 < r < W: cv2.ellipse(fr, (int(x), int(y)), (int(r), int(r * 0.80)), 0, 0, 360, tuple(int(v * max(0, 1 - r / (W * 0.7))) for v in (255, 170, 90)), 4 if j < 2 else 2, cv2.LINE_AA)
                b_ = max(0.35, 1 - q / 3); cv2.circle(glow, (int(x), int(y)), int(70 * b_), tuple(int(v * b_) for v in (255, 130, 40)), -1, cv2.LINE_AA); cv2.circle(fr, (int(x), int(y)), 12, (255, 235, 190), -1, cv2.LINE_AA)
            pt(LOPN, 'LOP NUR', 'r' if not V else 'b', RD, P + 2)
        else:
            pt(LOPN, 'LOP NUR', 'l' if not V else 't', RD, P - 2); pulse(fr, x, y, t, GOLD, 120, 3); pt((121.0, 23.7), 'TAIWAN', 'l' if not V else 'b', TWC, P - 4)
            u = ease((t - S('n24')) / max(3, T_HALT - S('n24'))); a = scr(FLT[0] + 13 * (1 - u), FLT[1] - 3 * (1 - u), c); k = fade_in(t, W_('n24', 'reader', 0.72), 0.3); track(fr, glow, c, LOPN, (FLT[0] + 13 * (1 - u), FLT[1] - 3 * (1 - u)), ease((t - W_('n24', 'reader', 0.72)) / 1.4), RD, -0.20, 3, 0)
            for i in range(7): shipicon(fr, a[0] + (28 + 15 * (i // 2)) * (0 if i == 0 else 1) * (1 if i % 2 else 0.6), a[1] + (18 * (i // 2) * (1 if i % 2 else -1)), 20 if i == 0 else 15, (255, 220, 195), -1)
            if on_screen(*a): pin(fr, a[0], a[1] + 44, 'AMERICAN FLEET' if t < T_HALT else 'STOP', P - 4, 'b', color=USC if t < T_HALT else RD, alpha=1)
            if t > S('n25'): q0 = scr(121.6, 23.6, c); dashed(fr, [q0, a], (255, 255, 255), 2, 9); blit(fr, text_spr('900 KM', 'osw', 34, (255, 255, 255), 600, stroke=3), (q0[0] + a[0]) / 2, (q0[1] + a[1]) / 2 - 56, fade_in(t, S('n25') + 0.2, 0.3), 'ct')
    if sid == 'tally':
        for i, (p, col) in enumerate(((LOPN, RD), (NZ, RD), ((78.0, 50.1), RD), ((129.1, 41.3), AMBER))): x, y = scr(*p, c); on_screen(x, y) and (dot(fr, glow, x, y, 8, col), pulse(fr, x, y, t + i, col, 70, 2))
    if sid == 'dark': pt(TAIPEI, 'TAIPEI', 'r', TWC, P - 2, 1 - fade_in(t, T_DARK, 1.0)); pt(KAOH, 'KAOHSIUNG', 'l' if not V else 'b', TWC, P - 2, 1 - fade_in(t, T_DARK, 1.0)); pt((118.1, 24.6), 'CHINA', 'l' if not V else 't', RD, P - 4)
    if sid == 'deal':
        pt((121.0, 23.8), 'TAIWAN', 'l' if not V else 'b', TWC, P - 2); u = ease((t - W_('n30', 'one', 0.3)) / 4.5); p0, p1 = (126.5, 20.6), (120.45, 22.5); track(fr, glow, c, p0, p1, 1, (90, 80, 50), -0.12, 2, 0); pth = bez(scr(*p0, c), scr(*p1, c), -0.12, 90); q = pth[int(89 * u)]; shipicon(fr, *q, 24, GOLD, -1); cv2.circle(glow, tuple(map(int, q)), 24, (120, 90, 30), -1, cv2.LINE_AA)
        for i, p in enumerate(LINE1): x, y = scr(p[0] - 0.75, p[1], c); shipicon(fr, x, y, 15, WHT, -1)
        k = fade_in(t, W_('n30', 'American', 0.62), 0.5)
        if k > 0:
            for i in range(9): x, y = scr(128.6 + 0.9 * (i % 3), 25.4 - 0.95 * (i // 3) - 0.3 * (i % 2), c); shipicon(fr, x, y, 17, tuple(int(v * k) for v in (255, 200, 165)), -1)
            x, y = scr(129.5, 23.0, c); pin(fr, x, y, 'THE FLEET STAYS', P - 4, 'b', color=USC, alpha=k)
    if sid in ('barents', 'trace', 'poll'):
        pt(KOLA, 'RUSSIAN SUBMARINE BASES', 'r' if not V else 'b', RD, P - 4)
        if sid == 'barents':
            x, y = pt(CALY, 'CALYPSO', 't', EUC, P); subicon(fr, x, y, 22, (205, 225, 255)); pulse(fr, x, y, t, (90, 210, 230), 150, 3); k = fade_in(t, W_('n36', 'Eleven', 0.45), 0.5)
            if t > W_('n36', 'engines', 0.2):
                for p, i in ROUTES[:11]:
                    ta = W_('n36', 'engines', 0.2) if i == 0 else W_('n36', 'Eleven', 0.45) + 0.12 * i; u = ease((t - ta) / 5.5) * (0.72 + 0.03 * (i % 4))
                    if t > ta: h_ = track(fr, glow, c, (KOLA[0] + 0.3 * (i % 3), KOLA[1] + 0.3), p, u + 0.04, RD, 0.10 + 0.018 * i, 2, 0, 8); subicon(fr, *h_, 15, (255, 140, 120)); cv2.circle(glow, tuple(map(int, h_)), 14, (130, 30, 20), -1, cv2.LINE_AA)
            q = scr(4.0, 70.0, c); k = fade_in(t, W_('n36', 'empty', 0.93), 0.3); k > 0 and on_screen(*q) and blit(fr, text_spr('EMPTY OCEAN', 'osw', 44, (160, 180, 210), 600, track=6), int(q[0]), int(q[1]), k, 'cm')
        else:
            x, y = scr(*CALY, c); u = t - S('n47')
            for j in range(3): r = (t * 30 + 50 * j) % 150; cv2.circle(fr, (int(x), int(y)), int(r), tuple(int(v * (1 - r / 150)) for v in (255, 214, 120)), 3, cv2.LINE_AA)
            dot(fr, glow, x, y, 10, GOLD); pin(fr, x, y, 'CALYPSO', P, 't' if not V else 'r', color=EUC, alpha=1)
            if sid == 'trace':
                rng = np.random.default_rng(47); k = ease(u / 5)
                for i in range(420): z = rng.random(); d_ = k * z; X_ = x - (90 + 620 * d_) * z * (0.8 if V else 1.0) + 60 * rng.normal() * z; Y_ = y + 180 * d_ * z + 70 * rng.normal() * (0.3 + z); cv2.circle(fr, (int(X_), int(Y_)), 2, (210, 240, 120) if i % 3 else (255, 220, 110), -1, cv2.LINE_AA)
                pth = bez(scr(17.5, 66.5, c), scr(28.5, 72.8, c), -0.16, 90); m = int(89 * ease(u / max(3, W_('n47', 'traces', 0.35) - S('n47') + 0.5))); q = pth[m]; b = pth[max(0, m - 3)]; dashed(fr, [tuple(v) for v in pth[:m + 1:2]], EUC, 2, 8); plane_icon(fr, glow, *q, math.atan2(q[1] - b[1], q[0] - b[0] + 1e-6), (210, 230, 255), 26); pin(fr, *scr(18.07, 65.6, c), 'SWEDEN', P - 6, 'b', color=BL, alpha=1)
    if sid == 'cuba62':
        pt((-79.5, 21.8), 'CUBA', 'b' if not V else 'l', RD, P); b = pt((-66.0, 27.0), 'SOVIET SUBMARINE', 'b', RD, P - 2, fade_in(t, W_('n38', 'Soviet', 0.42), 0.3)); T0 = W_('n38', 'ships', 0.38)
        if t > T0 - 0.3:
            for i in range(11): an = math.tau * i / 11 + t * 0.05; r = 150 + 420 * (1 - ease((t - T0) / 4)); x, y = b[0] + r * math.cos(an), b[1] + r * 0.75 * math.sin(an); shipicon(fr, x, y, 19, (170, 200, 255), 1 if x < b[0] else -1)
            if t > W_('n38', 'drop', 0.5): rng = np.random.default_rng(int(t * 3)); an = math.tau * rng.random(); q = (t * 3) % 1; x, y = b[0] + 70 * math.cos(an), b[1] + 50 * math.sin(an); cv2.circle(fr, (int(x), int(y)), int(10 + 40 * q), tuple(int(v * (1 - q)) for v in (200, 225, 240)), 3, cv2.LINE_AA)
    if sid == 'coral57':
        a = scr(54.2, 70.15, c); b = scr(*CHB, c); T0 = W_('n41', 'fired', 0.62); u = min(1, max(0, (t - T0) / max(1.5, W_('n41', 'sank', 0.85) - T0))); subicon(fr, *a, 26, (255, 170, 150)); pin(fr, a[0], a[1] + 22, 'SUBMARINE', P - 6, 'b', color=RD, alpha=1); pt(CHB, 'OLD SHIPS', 'r' if not V else 't', GREY, P - 4)
        for i in range(5): x, y = b[0] + 34 * (i - 2), b[1] - 14 * (i % 2); (u < 1 or i > 2) and shipicon(fr, x, y, 14, (170, 178, 190), 1)
        if 0 < u < 1: q = (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u); dashed(fr, [a, q], (255, 230, 190), 3, 8); dot(fr, glow, *q, 8, RD)
        if u >= 1: draw_blast(fr, glow, b[0], b[1], t - T0 - max(1.5, W_('n41', 'sank', 0.85) - T0), 26); q = fade_in(t, W_('n41', 'sank', 0.85), 0.4); blit(fr, text_spr('10 KM', 'osw', 34, (255, 255, 255), 600, stroke=3), (a[0] + b[0]) / 2 + 60, (a[1] + b[1]) / 2, q, 'lm')
    if sid == 'room':
        x, y = pt(LUXB, 'LUXEMBOURG · KEY ROOM', 'l' if not V else 'b', RD, P); pulse(fr, x, y, t, RD, 130, 3)
    if sid == 'novaya':
        x, y = scr(*NZ, c); q = t - T_NZ
        if q > 0:
            fr[:] = np.roll(fr, int(16 * math.exp(-q * 1.2) * math.sin(q * 55)), 0)
            for j in range(9):
                r = (q - 0.28 * j) * 260
                if 0 < r < W: cv2.ellipse(fr, (int(x), int(y)), (int(r), int(r * 0.85)), 0, 0, 360, tuple(int(v * max(0, 1 - r / (W * 0.8))) for v in (255, 120, 70)), 6 if j < 3 else 2, cv2.LINE_AA)
            b_ = max(0.4, 1 - q / 4); cv2.circle(glow, (int(x), int(y)), int(130 * b_), tuple(int(v * b_) for v in (255, 110, 40)), -1, cv2.LINE_AA)
        pt(NZ, 'NOVAYA ZEMLYA', 'l' if not V else 'b', RD, P + 2); X_ = scr(*CALY, c); on_screen(*X_) and dot(fr, glow, *X_, 6, GOLD, 0.5)
    if sid == 'seven':
        T0 = S('n54') + 0.2; T1 = W_('n54', 'Now,', 0.45)
        for i, (p, nm, sd) in enumerate(SEVEN):
            q = T0 + 0.35 * i if i < 3 else T1 + 0.45 * (i - 3); k = fade_in(t, q, 0.25); x, y = scr(*p, c)
            if k > 0: dot(fr, glow, x, y, 12, GOLD if i < 3 else (255, 110, 80), 1.2); pulse(fr, x, y, t + i * 0.4, GOLD if i < 3 else RD, 80, 2); draw_blast(fr, glow, x, y, (t - q) * 1.5, 12); blit(fr, text_spr(str(i + 1), 'osw', 46, (255, 255, 255), 700, stroke=4), x + (-34 if i == 4 else 30), y - 34, k, 'cm')
    if sid == 'poll':
        x, y = scr(*NZ, c); on_screen(x, y) and pulse(fr, x, y, t, RD, 130, 3)


def _fed_sprite(w=480, h=300):
    im = np.zeros((h, w, 4), np.uint8); im[:] = (24, 52, 140, 255)
    cx, cy, R = w / 2, h / 2, h * 0.34
    for k in range(20):
        a = math.tau * k / 20 - math.pi / 2; x, y = cx + R * math.cos(a), cy + R * math.sin(a); q = []
        for j in range(10): r = (h * 0.045) * (1 if j % 2 == 0 else 0.42); b = -math.pi / 2 + j * math.pi / 5; q.append((x + r * math.cos(b), y + r * math.sin(b)))
        cv2.fillPoly(im, [np.round(q).astype(np.int32)], (255, 214, 70, 255), cv2.LINE_AA)
    return im

def _win(t, t0, t1, d=0.35):
    """fade window; in a TikTok part it waits for the hook card and leaves room for the 'next part' card"""
    if PART:
        p0, p1 = PARTS[PART][0], PARTS[PART][1]
        if t0 < p0 + 2.4: t0 = p0 + 2.4
        if PART < 6: t1 = min(t1, p1 - 2.3)
    return fade_in(t, t0, d) * (1 - fade_in(t, t1 - d, d)) if t1 > t0 else 0

def panel(fr, w, h, a, col, title=None, note=None, y=None):
    x, y = ((W - w) // 2 if V else W - w - 40), (y or (500 if V else 206))
    rect(fr, x, y, x + w, y + h, (6, 9, 15), 0.90 * a); rect(fr, x, y, x + w, y + 5, col, a)
    if title: blit(fr, text_spr(title, 'osw', 36, (255, 255, 255), 600, track=1), x + 24, y + 16, a)
    if note: blit(fr, text_spr(note, 'mono', 18, (150, 158, 172), 500), x + w - 22, y + 30, a, 'rt')
    return x, y

def keyglyph(fr, x, y, s, ang, col, a=1.0):
    ov = fr.copy(); ca, sa = math.cos(ang), math.sin(ang); R = lambda q: np.round([(x + s * (u * ca - v * sa), y + s * (u * sa + v * ca)) for u, v in q]).astype(np.int32)
    b = R([(0, -0.78)])[0]; cv2.circle(ov, tuple(int(v) for v in b), int(s * 0.34), col, max(3, int(s * 0.15)), cv2.LINE_AA)
    cv2.fillPoly(ov, [R([(-0.10, -0.44), (0.10, -0.44), (0.10, 0.80), (-0.10, 0.80)])], col, cv2.LINE_AA)
    for v in (0.38, 0.62): cv2.fillPoly(ov, [R([(0.08, v), (0.36, v), (0.36, v + 0.14), (0.08, v + 0.14)])], col, cv2.LINE_AA)
    cv2.addWeighted(ov, a, fr, 1 - a, 0, fr)

def keyroom(fr, t, a, turn, shown=(0, 0, 0), timer=None, focus=False, locks=False):
    """three locks; a key turns by 90 degrees and its lamp becomes green"""
    if a <= 0: return
    w, h = (1000, 590) if V else (840, 545); x, y = panel(fr, w, h, a, RED_ if timer is not None else VBLUE, 'THREE KEYS' if timer is None else 'KEY ROOM', 'ALL 3 MUST TURN' if timer is None else None)
    if timer is not None:
        s = int(math.ceil(timer)); blit(fr, text_spr(f'{s // 60}:{s % 60:02d}', 'osw', 84, RED_ if s <= 60 else (255, 255, 255), 700), x + w - 26, y + 4, a, 'rt'); blit(fr, text_spr('IMPACT IN', 'mono', 20, (190, 196, 206), 500), x + w - (225 if s < 600 else 260), y + 46, a, 'rt')
    r = 92 if V else 82
    for i, (n, who, wt) in enumerate(KEYS3):
        kn = fade_in(t, shown[i], 0.35) * a; k = a if locks else kn; cx_, cy_ = int(x + w * (i + 0.5) / 3), y + (290 if V else 268)
        if k <= 0: continue
        u = ease((t - turn[i]) / 0.55); on = u > 0.9; third = timer is not None and not on; bl = 0.55 + 0.45 * math.sin(t * 7)
        lamp = (90, 225, 130) if on else (tuple(int(v * bl) for v in (255, 70, 56)) if third else (92, 100, 116))
        ov = fr.copy(); cv2.circle(ov, (cx_, cy_), r + 26, (20, 26, 40), -1, cv2.LINE_AA); cv2.circle(ov, (cx_, cy_), r + 26, lamp, 5, cv2.LINE_AA)
        for q in range(8): an = math.tau * q / 8; cv2.circle(ov, (int(cx_ + (r + 10) * math.cos(an)), int(cy_ + (r + 10) * math.sin(an))), 4, (70, 80, 100), -1, cv2.LINE_AA)
        cv2.addWeighted(ov, k, fr, 1 - k, 0, fr)
        sh = 2.5 * math.sin(t * 31) if (third and focus and i == 2) else 0
        keyglyph(fr, cx_ + sh, cy_, r * 0.88, math.pi / 2 * u, (255, 214, 110) if not on else (150, 240, 175), k)
        blit(fr, text_spr(n, 'mono', 22, lamp if on or third else (170, 178, 192), 500), cx_, y + (128 if V else 116), k, 'ct')
        blit(fr, text_spr(who, 'osw', 44 if V else 40, (255, 255, 255), 700), cx_, y + h - 150, kn, 'ct'); blit(fr, text_spr(wt, 'mono', 22, (180, 188, 200), 500), cx_, y + h - 84, kn, 'ct')
        if locks and kn < a: blit(fr, text_spr('?', 'osw', 60, (150, 158, 172), 700), cx_, y + h - 160, a - kn, 'ct')

KEYS3 = [('KEY 1', 'LENA', 'A SOLDIER'), ('KEY 2', 'THE JUDGE', 'NAPLES'), ('KEY 3', 'RŪTA', 'A CIVILIAN')]
if not os.path.exists(os.path.join(HERE, 'assets/flags/fed.png')): Image.fromarray(_fed_sprite()[:, :, :3]).save(os.path.join(HERE, 'assets/flags/fed.png'))


# ------------------------------------------------------------------ overlays of episode 13
def gasdays(fr, t, a, n, y=None):
    """eleven boxes: the days of gas that are left"""
    if a <= 0: return
    w, h = (1000, 250) if V else (820, 236); x, y = panel(fr, w, h, a, TWC if n > 5 else AMBER if n > 1 else RED_, 'DAYS OF GAS LEFT', '11 = REAL FIGURE', y); st = (w - 48) / 11
    for i in range(11): on = i < n; rect(fr, x + 24 + i * st, y + 88, x + 24 + (i + 1) * st - 10, y + h - 84, (TWC if n > 5 else AMBER) if on else (44, 50, 64), a)
    blit(fr, text_spr(str(n), 'osw', 64, (255, 255, 255), 700), x + 24, y + h - 82, a); blit(fr, text_spr('OF 11', 'mono', 24, (170, 178, 192), 500), x + 34 + text_spr(str(n), 'osw', 64, (255, 255, 255), 700).shape[1], y + h - 44, a)


TESTS = [('us', 'UNITED STATES', 1030, 'One'), ('ru', 'SOVIET UNION', 715, 'Soviet'), ('fr', 'FRANCE', 210, 'China,'), ('cn', 'CHINA', 45, 'China,'), ('gb', 'UNITED KINGDOM', 45, 'China,'), (None, 'INDIA + PAKISTAN', 5, 'China,'), (None, 'NORTH KOREA · SINCE 2006', 6, 'North')]


def tally(fr, t, a):
    if a <= 0: return
    rh = 76 if V else 72; w, h = (1000, 96 + rh * 7 + 34) if V else (940, 96 + rh * 7 + 34); x, y = panel(fr, w, h, a, GOLD, 'NUCLEAR TESTS SINCE 1945', '2,056 IN TOTAL · REAL')
    T = [W_('n22', 'America', 0.45), W_('n22', 'Soviet', 0.62)] + [W_('n22', 'China', 0.86) + 0.15 * i for i in range(4)] + [W_('n23', 'North', 0.85)]
    for i, (fl, nm, v, _) in enumerate(TESTS):
        k = fade_in(t, T[i] - 0.2, 0.3) * a; yy = y + 84 + i * rh; col = GOLD if i < 6 else RED_
        if k <= 0: continue
        if fl: blit(fr, flag(fl, 30), x + 20, yy + 6, k)
        blit(fr, text_spr(nm, 'mono', 22, (215, 220, 228), 500), x + 90, yy + 4, k); u = ease((t - T[i]) / 1.2); bw = (w - 250) * v / 1030 * u; rect(fr, x + 90, yy + 38, x + 90 + max(4, bw), yy + 56, col, k); blit(fr, text_spr(fmt(v * u), 'osw', 42, (255, 255, 255), 700), x + w - 24, yy + 6, k, 'rt')
    blit(fr, text_spr('SOURCE: ARMS CONTROL ASSOCIATION', 'mono', 16, (150, 158, 172), 500), x + 24, y + h - 30, a)


def chip(fr, t, a, u):
    """a wafer of 100 chips: 90 are made in Taiwan"""
    if a <= 0: return
    w, h = (690, 730) if V else (720, 760); x, y = panel(fr, w, h, a, TWC, "WORLD'S MOST ADVANCED CHIPS", None); s = (w - 60) / 10; n = 90 * u
    for i in range(100):
        r, q = divmod(i, 10); X, Y = x + 30 + q * s, y + 84 + r * s * 0.86; on = i < n; col = (60, 190, 140) if on else (52, 58, 74); rect(fr, X, Y, X + s - 8, Y + s * 0.86 - 8, col, a * (0.9 if on else 0.8)); on and rect(fr, X + s * .28, Y + s * .22, X + s * .60, Y + s * .52, (190, 250, 225), a * (0.5 + 0.4 * math.sin(t * 3 + i)))
    blit(fr, text_spr(f'~{int(n)}%', 'osw', 72, (255, 255, 255), 700), x + 30, y + h - 104, a, 'lt'); blit(fr, text_spr('MADE IN TAIWAN · REAL', 'mono', 24, (190, 240, 215), 500), x + 230, y + h - 62, a)


def seismo(fr, t, a, T0, title, note, amp=1.0, y=None):
    if a <= 0: return
    w, h = (1000, 270) if V else (760, 250); x, y = panel(fr, w, h, a, RED_, title, note, y); mid = y + h // 2 + 26; n = 220; pts = []
    for i in range(n): tt = t - (n - i) * 0.022; q = tt - T0; e = 0.03 if q < 0 else (0.2 + 0.8 * math.exp(-q * 0.9)) * min(1, q / 0.08); pts.append((x + 20 + i * (w - 40) / n, mid + 78 * amp * e * math.sin(tt * 61) * math.sin(tt * 23 + 1)))
    ov = fr.copy(); cv2.polylines(ov, [np.array(pts, np.int32)], False, (255, 120, 90), 3, cv2.LINE_AA); cv2.addWeighted(ov, a, fr, 1 - a, 0, fr)


def waterfall(fr, t, a, n):
    """sonar picture: every bright line is an engine"""
    if a <= 0: return
    w, h = (1000, 420) if V else (640, 470); x, y = panel(fr, w, h, a, (90, 210, 230), 'SONAR · CALYPSO', 'SIMULATED'); gh, gw = (h - 100) // 4, (w - 40) // 4; r = np.random.default_rng(int(t * 12)); base = art('wf%d' % gw, lambda: np.random.default_rng(1).random((400, gw)).astype(np.float32)); o = int(t * 14) % 300; im = np.roll(base, o, 0)[:gh] * 0.34; xs = np.arange(gw)
    for i in range(min(11, int(math.ceil(n)))): k = min(1, n - i); c0 = gw * ((0.10 + 0.083 * i * 1.0) % 1.0); yy = np.arange(gh); cen = c0 + 5 * np.sin((yy + t * 14) * 0.03 + i); im += k * 0.9 * np.exp(-((xs[None] - cen[:, None]) / 1.3) ** 2)
    im = im.clip(0, 1)[..., None] * np.array([90, 235, 190], np.float32); im = cv2.resize(im.astype(np.uint8), (w - 40, h - 100), interpolation=cv2.INTER_LINEAR); blit(fr, np.dstack([im, np.full(im.shape[:2], 255, np.uint8)]), x + 20, y + 70, a); blit(fr, text_spr(f'ENGINES: {min(11, int(math.ceil(n)))}', 'mono', 24, (255, 255, 255), 500), x + 24, y + h - 66 + 34 - 6, a)


def letter(fr, t, a, words, T0, dt, n_=60, y=None, foot='CANNOT BE ANSWERED'):
    if a <= 0: return
    w, h = (900, 320) if V else (440, 440); x, y = (W - w) // 2 if V else W - w - 26, y or (492 if V else 215); fz = 46 if V else 36; rect(fr, x + 12, y + 12, x + w + 12, y + h + 12, (0, 0, 0), 0.5 * a); rect(fr, x, y, x + w, y + h, (240, 236, 226), a); k = int(np.clip((t - T0) / dt, 0, 1) * len(words.split()) + 0.001); s = ' '.join(words.split()[:k])
    blit(fr, text_spr('FAMILY MESSAGE · MAX 60 WORDS', 'mono', 22 if V else 19, (110, 110, 116), 500), x + 34, y + 24, a)
    for i, l_ in enumerate(wrap(s, 'mont', fz, w - 80)[:5]): blit(fr, text_spr(l_, 'mont', fz, (30, 32, 44), 700), x + 34, y + 76 + i * int(fz * 1.3), a)
    blit(fr, text_spr(f'{k} / {n_}', 'osw', 40, (200, 40, 36), 700), x + w - 34, y + h - 66, a, 'rt'); blit(fr, text_spr(foot, 'mono', 20, (110, 110, 116), 500), x + 34, y + h - 48, a)


def vote2(fr, t, a, yes, no, ty):
    if a <= 0: return
    w, h = (1000, 330) if V else (760, 300); x, y = panel(fr, w, h, a, VBLUE, 'ONE BOMB FOR ONE SUBMARINE?', '21 VOTES'); y_, n_ = (int(sum(t >= ty + d + 0.07 * i for i in range(m))) for d, m in ((0, yes), (0.5, no)))
    for j, (v, l_, c_) in enumerate(((y_, 'YES', (110, 225, 145)), (n_, 'NO', (255, 96, 76)))): X = x + w * (0.27 + 0.46 * j); blit(fr, text_spr(str(v), 'osw', 150, c_, 700), X, y + 62, a, 'ct'); blit(fr, text_spr(l_, 'osw', 38, (255, 255, 255), 600), X, y + h - 62, a, 'ct')


CREW = 'MATTEO 41,JULIE 33,PIOTR 29,ANNA 36,LUKAS 27,SOFIA 31,ANDREI 38,HANNA 26,TOMAS 45,ELENA 30,MIKKO 28,CLARA 34,DAVID 25,IRINA 39,JONAS 32,MARTA 28,PAUL 47,LAURA 29,NIKOS 35,EMMA 27'.split(',')


def names(fr, t, a, T0):
    if a <= 0: return
    w, h = (1000, 420) if V else (560, 470); x, y = panel(fr, w, h, a, (150, 158, 172), 'SUBMARINE CALYPSO · 61', 'FICTIONAL'); k = (t - T0) * 5.2
    for i in range(int(max(0, k - 8)), int(k) + 1):
        yy = y + 76 + (i - (k - (6 if not V else 5))) * 54; nm = CREW[i % 20]
        if y + 66 < yy < y + h - 56: blit(fr, text_spr(nm, 'osw', 38, (225, 230, 238), 600), x + 34, yy, a * min(1, (yy - y - 60) / 40))


POLL = [('1', 'YES, THE SAME BOMB', 'Fear is the only language left', RED_), ('2', 'YES, BUT WITHOUT IT', 'Answer, and stop at seven', EUC), ('3', 'NO', 'Somebody has to be the last one', (110, 220, 140))]
NOTE_58 = [(W_('n9', 'secret', 0.45) + 0.3, 'HISTORY · REAL', 'MAY 2021', 'National Security Archive', 'The 1966 study: the US came "fairly close" to using tactical nuclear weapons.', AMBER)]
NOTE_MT = [(S('n12') + 0.4, 'REAL', 'FEB – MAR 2023', 'Matsu: the backup is slow', 'People stand outside the phone company at night to catch the signal.', TWC)]
NOTE_SI = [(W_('n13', 'Routine', 0.93), 'REAL', '29 OCT 2026', 'Defence ministry, Beijing', '"An annual routine", not aimed at any country.', RED_), (S('n14') + 0.6, 'REAL', '10 NOV 2026', 'Defence minister, Taipei', 'China did practise "area denial" in the western Pacific.', TWC)]
NOTE_LN = [(W_('n21', 'last', 0.45), 'REAL', 'FEB 2026', 'Washington accuses', 'The US says China did a tiny secret test in 2020. China denies it.', AMBER)]
NOTE_62 = [(W_('n40', 'His', 0.35) + 0.6, 'HISTORY · REAL', '27 OCT 1962', 'Submarine B-59', 'Witnesses do not agree on every detail. The nuclear torpedo was real.', GREEN)]


def overlays(fr, t, sid, c):
    global RADIO_TAG
    wall = any(S(ids[0]) - 0.35 <= t <= E(ids[-1]) + 0.35 for ids in GRIDS.values()); yb = 540 if V else 330; ya = 560 if V else 190; NEVER, DONE = 1e9, -1e9
    bt = lambda l1, l2, t0, t1, y=None: big_title(fr, l1, l2, _win(t, t0, t1), y or yb)
    ns = lambda items, t1: notif_stack(fr, t, items if not PART else [(max(i[0], PARTS[PART][0] + 2.4),) + i[1:] for i in items], t1)
    if sid == 'open': bt('200 METRES DOWN', 'BARENTS SEA', S('c0a') + 1.2, W_('c0a', 'Ilinca', 0.4), ya); bt('RUSSIAN', 'TORPEDO', W_('c0b', 'torpedo', 0.25), W_('c0b', 'American', 0.45), ya); bt('THE AMERICANS', 'ARE GONE', W_('c0b', 'American', 0.45) + 0.1, S('c0d'), ya)
    if sid == 'strait': bt('ALL THE SHIPS', 'STOP', W_('n1', 'today,', 0.85), S('n2') + 0.8); bt('NOBODY FIRES', 'A SHOT', W_('n2', 'Nobody', 0.85), S('cn1') - 0.3); bt('ONE CHECK', 'THREE WEEKS', W_('n3', 'three', 0.85), S('n4') - 0.05)
    if sid == 'tanks': bt('ALMOST HALF', 'OF THE POWER IS GAS', W_('n4', 'half', 0.3), W_('n4', 'tanks', 0.65), 560 if V else 150); gasdays(fr, t, _win(t, W_('n4', 'tanks', 0.65), S('ch2') - 0.05), int(11 * ease((t - W_('n4', 'tanks', 0.65)) / 1.6)), 560 if V else None)
    if sid == 'kinmen': bt('KINMEN', 'IN FRONT OF CHINA', W_('n6', 'Kinmen', 0.3), S('n7') - 0.05, None if not V else 520); bt('44 DAYS', '~500,000 SHELLS', W_('n7', 'forty-four', 0.45), S('n8') - 0.05, None if not V else 520)
    if sid == 'plan58':
        bt('THE PLAN', 'NUCLEAR WEAPONS' if V else 'NUCLEAR WEAPONS FIRST', W_('n8', 'nuclear', 0.3), S('n9') - 0.05, None if not V else 520); bt('AMERICA CAME', '"FAIRLY CLOSE"', W_('n9', 'fairly', 0.75) - 0.4, S('n10') - 0.05, None if not V else 520); (not V) and ns(NOTE_58, S('n10') - 0.2)
    if sid == 'knives': bt('400,000', 'KITCHEN KNIVES', W_('n10', 'four', 0.6), S('ch3') - 0.05, ya)
    if sid == 'matsu': bt('FEBRUARY 2023', 'TWO CABLES ARE CUT', W_('n11', 'cables', 0.25), W_('n11', 'Taiwan', 0.65)); bt('50 DAYS', '20 MINUTES PER TEXT', S('n12') + 0.2, S('n13') - 0.05); (not V) and ns(NOTE_MT, S('n13') - 0.2)
    if sid == 'silent':
        bt('100+ SHIPS', 'NO NAME', W_('n13', 'hundred', 0.35), S('n14') - 0.05, None if V else 640); bt('A REHEARSAL?', 'CLOSE THE ISLAND', W_('n14', 'rehearsal', 0.35), S('n15') - 0.05, None if V else 640); (not V) and ns(NOTE_SI, S('n15') - 0.2)
    if sid == 'chips': chip(fr, t, _win(t, W_('n15', 'Because', 0.15), S('ch4') - 0.05), ease((t - W_('n15', 'ninety', 0.3) + 0.3) / 1.8)); (not V) and bt('YOUR PHONE', 'AND THIS VOICE', W_('n15', 'phone', 0.75), S('ch4') - 0.05)
    if sid == 'night7': gasdays(fr, t, _win(t, W_('n16', 'number', 0.55), S('n17') - 0.05), 11 - int(7 * ease((t - W_('n16', 'number', 0.55)) / 1.6)), None if V else 150); bt('2 HOURS OF POWER', 'A DAY', W_('n17', 'two', 0.5), W_('n17', 'Germany', 0.75) - 0.1, ya); bt('GERMANY', '3 CAR FACTORIES STOP' if not V else 'FACTORIES STOP', W_('n17', 'Germany', 0.75), S('tv1a') - 0.4, ya)
    if sid == 'fleetin' and not wall: bt('THE FLEET', 'IS COMING', S('n18') + 0.2, W_('n18', 'gas', 0.72) - 0.1, None if V else 640); bt('ONE GAS SHIP', 'TWO WARSHIPS', W_('n18', 'gas', 0.72), S('n19') - 0.05, None if V else 640)
    if sid == 'nineteen': bt('ONE CARD', 'NOT PLAYED SINCE 1996', W_('n19', 'card', 0.5), S('ch5') - 0.05)
    if sid == 'lopnur':
        seismo(fr, t, _win(t, S('n20') + 0.2, S('n21') - 0.05), T_TEST, 'SEISMIC STATION', 'SIMULATED'); bt('NUCLEAR TEST', 'CHINA', W_('n21', 'nuclear', 0.25), W_('n21', 'last', 0.45) + 0.2); bt('THE LAST ONE', '29 JULY 1996', W_('n21', 'last', 0.45) + 0.3, S('n22') - 0.05); (not V) and ns(NOTE_LN, S('n22') - 0.2)
    if sid == 'tally': tally(fr, t, _win(t, S('n22') + 0.3, S('n24') - 0.05)); (not V) and bt('2,000+ BOMBS', 'TESTED', W_('n22', 'two', 0.25), S('n23') - 0.1); (not V) and bt('THIS CENTURY', 'ONLY ONE COUNTRY', W_('n23', 'century', 0.4), S('n24') - 0.05)
    if sid == 'sentence': bt('NOT A WEAPON', 'A SENTENCE', W_('n24', 'sentence', 0.6), S('cn2') - 0.3); bt('THE FLEET', 'STOPS', T_HALT - 0.3, S('ch6') - 0.05)
    if sid == 'dark': bt('DAY 11', '0 DAYS LEFT', S('n26') + 0.3, T_DARK - 0.1); bt('23 MILLION', 'IN THE DARK', W_('n26', 'million', 0.65), S('n27') - 0.05)
    if sid == 'boats': bt('40 BOATS', 'NO LIGHTS', W_('n27', 'Forty', 0.4), S('n28') - 0.05, ya); bt('GRANDMOTHERS', 'AND SOUP', W_('n28', 'grandmothers', 0.2), W_('n28', 'other', 0.4), ya); bt('6 MINUTES', 'NO ANSWER FROM BEIJING' if not V else 'NO ANSWER', W_('n29', 'six', 0.6), W_('n29', 'aside', 0.95) - 0.3, ya); bt('HE MOVES', 'ASIDE', W_('n29', 'aside', 0.95) - 0.2, S('n30') - 0.02, ya)
    if sid == 'deal': bt('ONE SHIP', 'A DAY', W_('n30', 'one', 0.3), W_('n30', 'American', 0.62) - 0.1); bt('THE FLEET', 'HAS TO STAY', W_('n30', 'American', 0.62), S('n31') - 0.05)
    if sid == 'valve': bt('04:00', 'STREET AFTER STREET', T_VALVE, W_('n31', 'other', 0.6), ya); bt('AN OCEAN', 'IS EMPTY', W_('n31', 'ocean', 0.82), S('ch7') - 0.05, ya)
    if sid == 'pier':
        bt('MIHAI', 'CONSTANȚA', W_('n32', 'Mihai', 0.22), W_('n32', 'daughter', 0.65), 520 if V else 760); letter(fr, t, _win(t, S('n33') + 1.0, S('n35') - 0.05), 'The crane is fixed. The cat is fat. Come home.', W_('n33', 'sixty', 0.45), max(3.0, S('ro1') - W_('n33', 'sixty', 0.45)), y=None)
    if sid == 'barents': bt('61 PEOPLE', 'ALONE', S('n35') + 0.5, W_('n35', 'Americans', 0.7)); (not V) and waterfall(fr, t, _win(t, S('n36') + 0.4, S('n37') - 0.05), 0.02 + min(1, max(0, t - W_('n36', 'engines', 0.2)) * 2) + 10 * ease((t - W_('n36', 'Eleven', 0.45)) / 1.6)); bt('11 SUBMARINES', 'ONE NIGHT', W_('n36', 'Eleven', 0.45) + 0.2, S('n37') - 0.05)
    if sid == 'antenna': bt('TO SEND', 'IS TO BE HEARD', W_('n37', 'anybody', 0.62), W_('n37', 'captain', 0.85) - 0.1, 500 if V else 780); bt('THEY GO UP', '03:58', W_('n37', 'They', 0.93), S('ch8') - 0.05, 500 if V else 780)
    if sid == 'cuba62': bt('27 OCTOBER 1962', 'CUBAN MISSILE CRISIS' if not V else 'CUBA', S('n38') + 0.8, W_('n38', 'Inside', 0.8)); bt('SO HOT', 'THAT MEN FAINT', W_('n38', 'Inside', 0.8) + 0.1, S('n39') - 0.05)
    if sid == 'b59':
        bt('ON BOARD', '1 NUCLEAR TORPEDO', W_('n39', 'nuclear', 0.3), S('n40') - 0.05, ya); bt('VASILI ARKHIPOV', 'SAID NO', W_('n40', 'name', 0.38), W_('n40', 'world', 0.7), ya); (not V) and ns(NOTE_62, S('n41') - 0.2)
    if sid == 'coral57': bt('NEVER USED', 'IN A WAR', S('n41') + 0.4, W_('n41', '1957', 0.35)); bt('1957', 'BUT THEY WORK', W_('n41', '1957', 0.35) + 0.1, S('n42') - 0.05)
    if sid == 'nobody': bt('HE SAYS NO', 'NOBODY LISTENS', W_('n42', 'He', 0.6), S('ch9') - 0.05, ya)
    if sid == 'hunt':
        bt('11 POSITIONS', 'SENT', W_('n43', 'Eleven', 0.3), W_('n43', 'going', 0.6), ya); bt('ONE TORPEDO', 'NOT TWO', S('n44') + 0.3, W_('n44', 'You', 0.6), ya); bt('ONE', 'IS ENOUGH', W_('n44', 'enough', 0.93) - 0.5, S('n45') + 0.6, ya)
        letter(fr, t, _win(t, W_('n45', 'paper', 0.62), T_FLASH + 0.1), 'The crane is fixed. The cat is fat. Come home.', -5, 1, y=540 if V else 600)
    if sid == 'surface': bt('61 PEOPLE', '04:19', W_('n46', 'Sixty-one', 0.88), S('ru1') - 0.3, ya)
    if sid == 'trace': bt('WATER HAS', 'A MEMORY', S('n47') + 0.2, W_('n47', 'Swedish', 0.3)); bt('NOT AN ACCIDENT', 'A NUCLEAR BOMB', W_('n47', 'small', 0.7), S('ch10') - 0.05)
    if sid == 'room':
        vote2(fr, t, _win(t, W_('n49', 'Twenty-one', 0.75) - 0.2, S('n50') - 0.05), 14, 7, W_('n49', 'Fourteen', 0.88)); (not V) and bt('NO COUNTDOWN', 'A WHOLE DAY', S('n48') + 0.4, S('n49') - 0.05); bt('THE SAME SEA', 'THE SAME SIZE', W_('n49', 'same', 0.25), W_('n49', 'Twenty-one', 0.75) - 0.25)
        if t > S('n50') - 0.1:
            nm = _win(t, W_('n50', 'reads', 0.18), T_KEY2 - 0.2); keyroom(fr, t, _win(t, S('n50') - 0.05, S('n52') - 0.05) * (1 - (nm if V else 0)), (T_KEY1, T_KEY2, T_KEY3), (DONE,) * 3, None, locks=True, focus=True); names(fr, t, nm, W_('n50', 'reads', 0.18)) if V else names13(fr, t, nm, W_('n50', 'reads', 0.18))
    if sid == 'answer': bt('25 JANUARY', '14:00', S('n52') + 0.3, T_ANSW + 0.2, ya); bt('73 PEOPLE', 'ONE HOUR FROM HOME', W_('n52', 'seventy-three', 0.6), W_('n52', 'Somebody', 0.75), ya); bt('SOMEBODY WROTE', 'TO THEM, TOO', W_('n52', 'Somebody', 0.75) + 0.1, S('n53') - 0.05, ya)
    if sid == 'novaya': seismo(fr, t, _win(t, S('n53') + 0.1, W_('n53', '1990', 0.55)), T_NZ, 'SEISMIC STATION', 'SIMULATED', 1.25); bt('100 TIMES', 'BIGGER', W_('n53', 'hundred', 0.6), W_('n53', 'America', 0.85) - 0.1); bt('AMERICA', 'WILL TEST AGAIN', W_('n53', 'America', 0.85), S('n54') - 0.05)
    if sid == 'seven': bt('3', 'THREE WEEKS AGO', S('n54') + 0.3, W_('n54', 'Now,', 0.45) - 0.05, None if not V else 860); bt('7', 'NOW', W_('n54', 'seven', 0.55), S('n55') - 0.05, None if not V else 860)
    if sid == 'pier2': letter(fr, t, _win(t, W_('n55', 'writes', 0.88), S('n56') - 0.02), 'Ilinca, it is Dad. Can anybody hear me?', S('ro2'), max(1.5, LN['ro2']['dur']), foot='NOT DELIVERED')
    if sid == 'poll':
        act = max([i for i, w in enumerate(['One:', 'Two:', 'Three:']) if t >= W_('n56', w, 0.50 + 0.15 * i)], default=-1)
        board(fr, t, 'SHOULD EUROPE HAVE ANSWERED?', POLL, S('n56') + 0.5, S('end') + (1.4 if PART else 0.1), act=act, accent=AMBER)
    for lid in ('open', 'il2', 'cp1', 'il3', 'ro2'):
        if in_line(t, lid): RADIO_TAG = 'PORT RADIO' if lid == 'ro2' else 'ON BOARD THE CALYPSO'; lower_third(fr, t, lid, {'cp1': 'THE CAPTAIN', 'ro2': 'MIHAI · CONSTANȚA'}.get(lid, 'ILINCA · SONAR'), 'RO' if lid == 'ro2' else 'EN'); break
    for lid in ('cn1', 'cn2', 'ro1', 'ru1', 'lt1', 'le1'): statement(fr, t, lid)
    if not wall: legend(fr, t, sid)
    tv_wall(fr, t)
    draw_hud(fr, t)
    if t >= S('end') + 0.3 and not PART: end_card(fr, t)
    draw_subs(fr, t)
    part_overlay(fr, t)


def names13(fr, t, a, T0):
    """16:9: the list of names on the left, the keys stay on the right"""
    if a <= 0: return
    x, y, w, h = 80, 300, 520, 430; rect(fr, x, y, x + w, y + h, (6, 9, 15), 0.88 * a); rect(fr, x, y, x + w, y + 5, (150, 158, 172), a); blit(fr, text_spr('SUBMARINE CALYPSO · 61', 'osw', 34, (255, 255, 255), 600, track=1), x + 24, y + 16, a); k = (t - T0) * 5.2
    for i in range(int(max(0, k - 8)), int(k) + 1):
        yy = y + 80 + (i - (k - 5)) * 54
        if y + 68 < yy < y + h - 56: blit(fr, text_spr(CREW[i % 20], 'osw', 38, (225, 230, 238), 600), x + 34, yy, a * min(1, (yy - y - 60) / 40))


def legend(fr, t, sid):
    items = []
    if sid in ART: items = [('DRAWN SCENE · SIMULATION' if sid not in ('knives', 'b59') else 'DRAWN SCENE · REAL HISTORY', AMBER)]
    if sid == 'strait': items = [('CHINESE COAST GUARD', WHT), ('NAVY', (126, 136, 152)), ('CARGO SHIPS', GOLD)] if V else [('CHINESE COAST GUARD', WHT), ('CHINESE NAVY', (126, 136, 152)), ('SHIPS THAT HAVE TO WAIT', GOLD)]
    if sid == 'plan58': items = [('AIR BASES (SCHEMATIC)', RED_)]
    if sid == 'matsu': items = [('INTERNET CABLES (SCHEMATIC)', (110, 220, 255))]
    if sid == 'silent': items = [('NAVY', (255, 130, 110)), ('COAST GUARD (POSITIONS SCHEMATIC)', WHT)] if not V else [('SHIPS · POSITIONS SCHEMATIC', (255, 130, 110))]
    if sid in ('fleetin', 'sentence', 'deal'): items = [('AMERICAN SHIPS', USC)]
    if sid == 'barents': items = [('RUSSIAN SUBMARINES', RED_), ('CALYPSO', EUC)]
    if sid == 'trace': items = [('RADIOACTIVE TRACES', (210, 240, 120))]
    if sid == 'seven': items = [('BEFORE', GOLD), ('SINCE 11 JANUARY', (255, 110, 80))]
    if not items: return
    x, y = (44, 1470) if V else (30, 200 if sid not in ART else 1036)
    if V: rect(fr, 24, y - 10, 24 + sum(58 + text_spr(n_, 'mono', 20, (215, 220, 228), 500).shape[1] for n_, _ in items) + 14, y + 40, (6, 9, 15), 0.8)
    for name, col in items:
        rect(fr, x, y + 4, x + 22, y + 26, col, 0.9)
        s_ = text_spr(name, 'mono', 20 if V else 18, (215, 220, 228), 500)
        blit(fr, s_, x + 32, y, 1)
        if V: x += 32 + s_.shape[1] + 26
        else: y += 30


def end_card(fr, t):
    a = fade_in(t, S('end') + 0.3, 0.5)
    rect(fr, 0, int(H * 0.28), W, int(H * 0.28) + (560 if V else 440), (3, 5, 10), 0.86 * a)
    y = int(H * 0.28) + 40
    blit(fr, text_spr('NEXT · EPISODE 14', 'mono', 30, (240, 170, 70), 500), W // 2, y, a, 'ct')
    blit(fr, text_spr('THE FIRST EXIT', 'osw', 108 if V else 140, (235, 64, 52), 700), W // 2, y + 40, a, 'ct')
    blit(fr, text_spr('ONE COUNTRY HAS SEEN ENOUGH', 'osw', 54 if V else 50, (255, 255, 255), 600), W // 2, y + (250 if V else 220), a, 'ct')
    blit(fr, text_spr("SUBSCRIBE SO YOU DON'T MISS IT", 'mono', 30, (240, 170, 70), 500), W // 2, y + (350 if V else 310), a, 'ct')


def board(fr, t, title, opts, t0, t1, act=-1, struck=(), struck_t=1e9, accent=(235, 64, 52)):
    if t < t0 or t > t1 + 0.3: return
    a = fade_in(t, t0, 0.5) * (1 - fade_in(t, t1, 0.3))
    w = 1000 if V else 760
    x = 40 if V else W - w - 40
    y = 560 if V else 250
    rect(fr, x, y, x + w, y + 70 + len(opts) * 100, (6, 9, 15), 0.88 * a)
    rect(fr, x, y, x + w, y + 5, accent, a)
    blit(fr, text_spr(title, 'osw', 34, (255, 255, 255), 600, track=2), x + 24, y + 16, a)
    for i, (n, tt, sub, col) in enumerate(opts):
        yy = y + 76 + i * 100
        on = i == act
        dim = 1 if (on or act < 0) else 0.55
        if on: rect(fr, x + 10, yy - 6, x + w - 10, yy + 88, col, 0.18 * a)
        rect(fr, x + 24, yy, x + 84, yy + 60, col, a * dim)
        blit(fr, text_spr(n, 'osw', 40, (10, 10, 10), 700), x + 54, yy + 30, a, 'cm')
        blit(fr, text_spr(tt, 'osw', 32, (255, 255, 255), 600), x + 104, yy - 2, a * dim)
        blit(fr, text_spr(sub, 'mont', 22, (200, 205, 214), 600), x + 104, yy + 42, a * dim)
        if i in struck and t >= struck_t:
            k = ease((t - struck_t) / 0.5)
            cv2.line(fr, (x + 16, yy + 30), (int(x + 16 + (w - 32) * k), yy + 30), (235, 64, 52), 7, cv2.LINE_AA)



def render_card(t, sc):
    fr = np.zeros((H, W, 3), np.uint8)
    u = (t - sc['t0']) / (sc['t1'] - sc['t0'])
    a = min(1, u / 0.15, (1 - u) / 0.12 + 0.15)
    z = 1.0 + 0.06 * u                                      # cards breathe too: slow push
    if sc['id'] == 'title':
        blit(fr, text_spr('EPISODE 13 · SEASON 3', 'mono', 34, (240, 170, 70), 500, track=4), W // 2, H // 2 - 190, a, 'ct')
        blit(fr, text_spr('EUROPA 2031', 'osw', int((170 if V else 190) * z), (255, 255, 255), 700, track=6), W // 2, H // 2 - 130, a, 'ct')
        for i, ln in enumerate(wrap('THE TAIWAN STRAIT', 'osw', 64, W - 120)):
            blit(fr, text_spr(ln, 'osw', 64, (235, 64, 52), 600, track=4), W // 2, H // 2 + 110 + i * 74, a, 'ct')
        blit(fr, text_spr('A SIMULATION · NOT REAL EVENTS', 'mono', 22, (150, 158, 172), 500), W // 2, H // 2 + 280, a, 'ct')
    else:
        m = LN[sc['id']]['meta']
        blit(fr, text_spr(f"CHAPTER {m['num']}", 'mono', 30, (150, 158, 172), 500, track=4), W // 2, H // 2 - 130, a, 'ct')
        sz = int((110 if V else 130) * z)
        for i, ln in enumerate(wrap(m['title'], 'osw', sz, W - 100)[:2]):
            blit(fr, text_spr(ln, 'osw', sz, (255, 255, 255), 700, track=4), W // 2, H // 2 - 80 + i * (sz + 10), a, 'ct')
        blit(fr, text_spr(m['when'], 'mono', 30 if V else 34, (235, 64, 52), 500), W // 2, H // 2 + 110 + (60 if V and len(m['title']) > 12 else 0), a, 'ct')
        rect(fr, W // 2 - 60, H // 2 + 170, W // 2 + 60, H // 2 + 174, (235, 64, 52), a)
    glitch(fr, t, sc['t0'], 0.3)
    draw_hud(fr, t) if V else None
    part_overlay(fr, t)      # a part may end on a chapter card
    return fr




# ------------------------------------------------------------------ TikTok parts (numbered 73–78)
PART_OFS = 72
PARTS = {
    1: (0.0, S('ch2') - 0.3, 'RUSSIA FIRES. AMERICA IS NOT THERE'),
    2: (S('n6') - 0.2, S('ch3') - 0.3, 'AMERICA PLANNED TO NUKE CHINA. IN 1958'),
    3: (S('n20') - 0.2, S('ch6') - 0.3, 'CHINA TESTS A NUCLEAR BOMB. FIRST SINCE 1996'),
    4: (S('n32') - 0.2, S('ch8') - 0.3, 'SHE CAN READ HIS LETTERS. SHE CANNOT ANSWER'),
    5: (S('n42') - 0.2, S('ch10') - 0.3, 'ONE TORPEDO. ONLY ONE'),
    6: (S('n50') - 0.2, TOTAL, 'THREE KEYS. ONE ANSWER'),
}


def part_overlay(fr, t):
    if not PART: return
    t0, t1, hook = PARTS[PART]
    y = 64 if V else 140
    if V:
        pill(fr, f'EUROPA 2031 · PART {PART + PART_OFS}', W // 2, y, 30, (255, 255, 255), (150, 20, 20), 1, 'cm')
    if t < t0 + 2.4:
        a = 1 - fade_in(t, t0 + 1.9, 0.5)
        rect(fr, 0, int(H * 0.36), W, int(H * 0.36) + (330 if V else 250), (3, 5, 10), 0.72 * a)
        for i, ln in enumerate(wrap(hook, 'osw', 84 if V else 76, W - 120)[:3]):
            blit(fr, text_spr(ln, 'osw', 84 if V else 76, (255, 255, 255), 700, stroke=3), W // 2,
                 int(H * 0.36) + 30 + i * 98, a, 'ct')
    if PART < 6 and t > t1 - 2.4:
        a = fade_in(t, t1 - 2.4, 0.3)
        rect(fr, 0, int(H * 0.40), W, int(H * 0.40) + 260, (3, 5, 10), 0.82 * a)
        blit(fr, text_spr(f'PART {PART + PART_OFS + 1}', 'osw', 130, (235, 64, 52), 700), W // 2, int(H * 0.40) + 20, a, 'ct')
        blit(fr, text_spr('IS ON MY PROFILE', 'osw', 60, (255, 255, 255), 600), W // 2, int(H * 0.40) + 170, a, 'ct')


# ------------------------------------------------------------------ TikTok subtitles: 1–2 words, bold white, black outline
_draw_subs_base = draw_subs


def _pairs():
    out = []
    by = {}
    for w in WORDS:
        by.setdefault(w['line'], []).append(w)
    for lid, ws in by.items():
        i = 0
        while i < len(ws):
            n = 1 if (len(ws[i]['w']) > 8 or i + 1 >= len(ws) or ws[i]['w'][-1:] in '.,?:!') else 2
            grp = ws[i:i + n]
            e = ws[i + n]['s'] if i + n < len(ws) else grp[-1]['e'] + 0.15
            out.append((grp[0]['s'], e, ' '.join(g['w'] for g in grp).upper().strip(' ,')))
            i += n
    return sorted(out)


PAIRS = _pairs() if V else []


def draw_subs(fr, t):
    if os.environ.get('NOSUBS'):
        return
    if not V:
        return _draw_subs_base(fr, t)
    ln = next((x for x in LN_LIST if x['start'] - 0.05 <= t < x['start'] + x['dur'] + 0.1), None)
    if ln is not None and ln.get('orig'):
        return _draw_subs_base(fr, t)
    for a, b, txt in PAIRS:
        if a - 0.04 <= t < b:
            u = ease(min(1, (t - a + 0.04) / 0.08))
            sz = 96
            s_ = text_spr(txt, 'mont', int(sz * (0.9 + 0.1 * u)), (255, 255, 255), 900, stroke=9)
            while s_.shape[1] > W - 60 and sz > 48:
                sz -= 8
                s_ = text_spr(txt, 'mont', int(sz * (0.9 + 0.1 * u)), (255, 255, 255), 900, stroke=9)
            blit(fr, s_, W // 2, int(H * 0.705), 1.0, 'cm')
            return


# ------------------------------------------------------------------ main
def main():
    global T_FROM, T_TO
    if '--frame' in sys.argv:
        t = float(sys.argv[sys.argv.index('--frame') + 1])
        cv2.imwrite(OUT, cv2.cvtColor(render(t), cv2.COLOR_RGB2BGR)); return
    if SHEET:
        ts = [float(x) for x in sys.argv[sys.argv.index('--sheet') + 1].split(',')]
        ims = []
        for t in ts:
            im = cv2.resize(render(t), (W // 3, H // 3), interpolation=cv2.INTER_AREA)
            cv2.putText(im, f'{t:.1f}', (6, 22), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
            ims.append(im)
        cols = 6 if V else 3
        while len(ims) % cols: ims.append(np.zeros_like(ims[0]))
        sheet = np.concatenate([np.concatenate(ims[i:i + cols], 1) for i in range(0, len(ims), cols)], 0)
        cv2.imwrite(OUT, cv2.cvtColor(sheet, cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 85]); return
    if PART:
        T_FROM, T_TO = PARTS[PART][0], PARTS[PART][1]
        json.dump(dict(t0=T_FROM, t1=T_TO), open(os.path.join(HERE, f'part{PART}.json'), 'w'))
    t1 = T_TO if T_TO else TOTAL
    n = int((t1 - T_FROM) * FPS)
    import subprocess
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                          '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20',
                          '-pix_fmt', 'yuv420p', OUT], stdin=subprocess.PIPE)
    t0 = time.time()
    for i in range(n):
        p.stdin.write(render(T_FROM + i / FPS).tobytes())
        if i % 300 == 0:
            print(f'{i}/{n} {time.time() - t0:.0f}s', flush=True)
    p.stdin.close(); p.wait()
    print('done', round(time.time() - t0))


if __name__ == '__main__':
    main()

