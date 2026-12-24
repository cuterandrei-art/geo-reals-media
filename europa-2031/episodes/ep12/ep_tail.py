# ================================================================== EPISODE 12 · GREENLAND
import datetime


def fmt(n): return f"{int(round(n)):,}"

def W_(line, key, frac=0.5, nth=1):
    return word_at(line, key, frac, nth)


RADIO_TAG = 'CHANNEL 16'
for _i, _tag in dict(us1='PHONE CALL · 20:52 IN NUUK', ma1='TRANSLATED FROM GREENLANDIC', av1='TRANSLATED FROM GREENLANDIC', cl1='AFTER THE VOTE', ru1='OFFICIAL STATEMENT', lt1='KEY ROOM · 15:49').items():
    LN[_i]['meta']['tag'] = _tag

GREY, GREEN, AMBER = (110, 118, 132), (110, 220, 140), (240, 170, 70)
VBLUE, RED_, GOLD = (70, 135, 255), (235, 64, 52), (255, 205, 90)
USC, EUC, ICE = (255, 150, 90), (120, 170, 255), (190, 220, 245)            # American orange, federal blue, ice
CAP = {'BEL': (4.35, 50.85), 'LUX': (6.13, 49.61), 'DEU': (13.4, 52.52), 'ITA': (12.5, 41.9), 'ESP': (-3.7, 40.42), 'PRT': (-9.14, 38.72), 'GRC': (23.73, 37.98),
       'CYP': (33.38, 35.17), 'SVN': (14.51, 46.06), 'HRV': (15.98, 45.81), 'BGR': (23.32, 42.70), 'ROU': (26.10, 44.43), 'POL': (21.01, 52.23), 'LTU': (25.28, 54.69),
       'LVA': (24.11, 56.95), 'EST': (24.75, 59.44), 'FIN': (24.94, 60.17), 'SWE': (18.07, 59.33), 'FRA': (2.35, 48.86), 'HUN': (19.04, 47.50), 'MDA': (28.86, 47.01)}
FED = set(CAP); FED2 = FED
assert len(FED) == 21

# distance between the two ships (metres at a moment of the story)
DIST = [(0, 420), (S('title'), 360), (S('ch8'), 3000), (S('n43') - 0.3, 2300), (W_('n43', 'Two', 0.05), 2000), (W_('n43', 'One', 0.18), 1000), (S('n44'), 960), (E('n44'), 900),
        (S('n47') - 0.2, 830), (W_('n47', 'Eight', 0.05), 800), (W_('n47', 'Six', 0.45), 600), (W_('n47', 'Four', 0.75), 400), (S('n48'), 398), (S('av2'), 370), (S('n50') - 0.3, 306), (W_('n50', 'Three', 0.05), 300),
        (S('n51'), 270), (S('n52'), 150), (S('n53'), 100), (W_('n53', 'Ninety', 0.6), 90)]
def dist(t): return float(np.interp(t, [p[0] for p in DIST], [p[1] for p in DIST]))
T_STOP = W_('n53', 'stop', 0.35)
KNOCK = [W_('n40', 'three', 0.3) + q for q in (0.0, 0.45, 0.90)]
T_YES, T_NO = W_('n36', 'Eleven', 0.05), W_('n36', 'Ten', 0.35)
T_ICE = W_('n51', 'Big', 0.42)


def _hd(d, m, y=2035):
    x = datetime.date(y, m, d)
    return dict(date=x.strftime('%d %b %Y').upper(), day=f'ARMISTICE + {(x - datetime.date(2031, 4, 15)).days} DAYS')


ESC = {0: 'PEACE', 1: 'TENSION', 2: 'CRISIS', 3: 'ULTIMATUM', 4: 'NUCLEAR ALERT', 5: 'NUCLEAR WAR', 6: 'COLD WAR'}
RH = dict(day='REAL HISTORY', clock='', dead=0, ref=0, nuc=0)
SIMD = dict(dead=38000, ref=210000, nuc=3)
EVENTS = [
    (0.0, dict(_hd(21, 12), clock='15:52', dead=38000, ref=210000, nuc=3, war=0, esc=4), False),
    (S('ch1'), dict(_hd(9, 10), clock='23:40', esc=2), False),
    (S('n4'), dict(clock='23:52'), False),
    (S('ch2'), dict(RH, date='9 APR 1941', esc=0), False),
    (S('n8'), dict(date='1941 – 1943'), False),
    (S('n10'), dict(date='1946'), False),
    (S('ch3'), dict(date='1958 – 1962', esc=6), False),
    (S('n14'), dict(date='21 JAN 1968'), False),
    (S('ch4'), dict(date='JAN 2026', day='REAL EVENTS', esc=2), False),
    (S('n18'), dict(date='MAR 2026'), False),
    (S('n20'), dict(date='21 JAN 2026', esc=1), False),
    (W_('n20', 'September', 0.4), dict(date='22 SEP 2026'), False),
    (S('n21'), dict(date='JAN 2025'), False),
    (S('n22'), dict(date='2026'), False),
    (S('ch5'), dict(SIMD, **_hd(1, 12), clock='09:00', esc=1), False),
    (S('n26'), dict(_hd(3, 12), clock='21:00'), False),
    (S('ch6'), dict(_hd(5, 12), clock='18:00', esc=1), False),
    (S('n33'), dict(_hd(6, 12), clock='07:30', esc=2), False),
    (S('ch7'), dict(_hd(12, 12), clock='10:00', esc=2), False),
    (S('n37'), dict(_hd(13, 12), clock='06:00'), False),
    (S('n39'), dict(clock='21:00'), False),
    (S('ch8'), dict(_hd(21, 12), clock='15:30', esc=2), False),
    (S('n43'), dict(clock='15:41', esc=3), False),
    (S('n44'), dict(clock='15:46', esc=4), False),
    (S('n47'), dict(clock='15:50'), False),
    (S('ch9'), dict(clock='15:52'), False),
    (S('n53'), dict(clock='15:54', esc=3), False),
    (S('n54'), dict(clock='16:30', esc=2), False),
    (S('ch10'), dict(_hd(24, 12), clock='19:00', esc=2), False),
    (S('n57'), dict(_hd(28, 12), clock='21:00'), False),
    (S('n58'), dict(_hd(2, 1, 2036), clock='03:00'), False),
    (S('n60'), dict(clock='05:10', esc=1), False),
    (S('n61'), dict(clock='11:00', esc=2), False),
]


def status_pill(fr, t, s):
    sc = next((o for o in SCENES if o['t0'] <= t < o['t1']), None)
    if sc is None or sc.get('card'): return
    if V and any(S(g[0]) - 0.35 <= t <= E(g[-1]) + 0.35 for g in GRIDS.values()): return
    sid = sc['id']
    amber, red, green, blue = ((20, 10, 0), (240, 170, 70)), ((255, 255, 255), (150, 20, 20)), ((255, 255, 255), (20, 100, 55)), ((255, 255, 255), (30, 75, 170))
    txt = None
    if sid == 'open': txt, (fg, bg) = 'NOBODY TURNS', red
    elif sid in ('ring', 'wash'): txt, (fg, bg) = 'ONE MISSED CALL', amber
    elif sid in ('occ41', 'sledge', 'gold', 'century', 'iceworm', 'bomber'): txt, (fg, bg) = 'REAL HISTORY', green
    elif sid == 'white': txt, (fg, bg) = 'REMEMBER THE ICE', blue
    elif sid in ('jan26', 'runways', 'deal26', 'poll26'): txt, (fg, bg) = 'REAL EVENTS · 2025 – 2026', green
    elif sid in ('stadium', 'vote', 'result', 'party'): txt, (fg, bg) = 'SIMULATION · THE VOTE', blue
    elif sid in ('offer', 'kitchen', 'south'): txt, (fg, bg) = '$1,000,000 PER PERSON', amber
    elif sid in ('call3', 'council', 'three'): txt, (fg, bg) = '11 – 10', blue
    elif sid in ('flowers',): txt, (fg, bg) = 'MOSCOW WATCHES', red
    elif sid in ('dusk', 'block'): txt, (fg, bg) = 'NUUK FJORD', amber
    elif sid in ('closing', 'west', 'count4', 'voice', 'lie'): txt, (fg, bg) = ('SHIPS STOPPED', amber) if t > T_STOP else ('RADARS LOCKED' if t > W_('n44', 'locks', 0.3) else 'COLLISION COURSE', red)
    elif sid == 'berg': txt, (fg, bg) = 'NO ICE FOUND', green
    elif sid == 'xmas': txt, (fg, bg) = '90 METRES APART', amber
    elif sid == 'moscow2': txt, (fg, bg) = 'MOSCOW KNOWS', red
    elif sid in ('order', 'kitchen2'): txt, (fg, bg) = 'NEW ORDERS', amber
    elif sid == 'last': txt, (fg, bg) = 'THE FLEET LEAVES', red
    elif sid == 'poll': txt, (fg, bg) = 'WHO PROTECTS GREENLAND?', red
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
PARIS = (2.35, 48.86); MOSCOW = (37.62, 55.75); BRUX = (4.37, 50.84); LUXB = (6.17, 49.64); LONDON = (-0.13, 51.51); COPEN = (12.57, 55.68); WASH = (-77.04, 38.90); CONST = (28.65, 44.17)
NUUK = (-51.72, 64.18); THULE = (-68.70, 76.53); CENTURY = (-61.13, 77.17); SABINE = (-19.0, 74.57); SCORES = (-21.97, 70.48); KANGER = (-50.71, 67.01); NARSAR = (-45.43, 61.16); MESTER = (-23.93, 72.23)
ALL = list(COUNTRIES.keys())


def kmv(h, v): return v if V else h


EU_A, EU_B = cam(kmv(18.0, 14.5), 50.5, kmv(3500, 3300)), cam(kmv(16.5, 13.5), 50.2, kmv(3250, 3100))
GR_A, GR_B = cam(kmv(-34.0, -42.0), kmv(69.7, 71.5), kmv(3150, 2100)), cam(kmv(-36.0, -42.0), kmv(70.0, 71.8), kmv(2850, 1900))
ATL_A, ATL_B = cam(kmv(-22.0, -21.0), kmv(58.5, 58.0), kmv(4300, 4500)), cam(kmv(-24.0, -21.5), kmv(59.2, 58.3), kmv(3900, 4250))
WA_A, WA_B = cam(kmv(-42.0, -60.0), kmv(56.0, 54.0), kmv(5200, 3900)), cam(kmv(-44.0, -62.0), kmv(56.5, 53.8), kmv(4700, 3600))
NK_A, NK_B = cam(kmv(-51.62, -51.75), kmv(64.21, 64.17), kmv(70, 56)), cam(kmv(-51.66, -51.75), kmv(64.20, 64.17), kmv(56, 46))
LUX_A, LUX_B = cam(kmv(6.9, 6.17), kmv(49.66, 49.55), kmv(230, 190)), cam(kmv(6.7, 6.17), kmv(49.65, 49.57), kmv(180, 150))
FLAT = cam(0, 0, 2000)
ART = ('open', 'iceworm', 'kitchen', 'closing', 'count4', 'voice', 'lie', 'xmas', 'order', 'kitchen2')      # drawn scenes: no map underneath
SCENES = [
    dict(id='open', t0=0.0, t1=S('title'), a=FLAT, b=FLAT),
    dict(id='title', t0=S('title'), t1=S('ch1'), card=True),
]
_CH = [('ch1', [('ring', 'n1', cam(kmv(8.0, -3.0), kmv(56.0, 54.5), kmv(4300, 5300)), kmv(cam(-22.0, 58.5, 4300), cam(-23.0, 57.5, 4700))),
                ('wash', 'n4', WA_A, WA_B)]),
       ('ch2', [('occ41', 'n6', cam(kmv(-34.0, -32.0), kmv(58.0, 56.0), kmv(5000, 6200)), cam(kmv(-36.0, -32.5), kmv(58.5, 56.3), kmv(4600, 5900))),
                ('sledge', 'n8', cam(kmv(-15.0, -20.5), kmv(74.2, 74.2), kmv(900, 720)), cam(kmv(-16.0, -20.5), kmv(74.4, 74.4), kmv(780, 620))),
                ('gold', 'n10', GR_A, GR_B)]),
       ('ch3', [('century', 'n11', cam(kmv(-69.0, -64.5), 76.8, kmv(620, 480)), cam(kmv(-68.0, -64.0), 76.9, kmv(540, 400))),
                ('iceworm', 'n12', FLAT, FLAT),
                ('bomber', 'n14', cam(kmv(-70.6, -69.4), 76.52, kmv(110, 90)), cam(kmv(-70.2, -69.4), 76.52, kmv(95, 75))),
                ('white', 'n15', GR_A, GR_B)]),
       ('ch4', [('jan26', 'n16', ATL_A, ATL_B),
                ('runways', 'n18', cam(kmv(-49.5, -51.2), kmv(65.6, 65.05), kmv(760, 780)), cam(kmv(-49.8, -51.2), kmv(65.6, 65.05), kmv(680, 730))),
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
                ('three', 'n37', cam(kmv(-10.0, -13.0), kmv(56.0, 55.5), kmv(4700, 5200)), cam(kmv(-14.0, -17.0), kmv(57.0, 56.5), kmv(4300, 4800))),
                ('flowers', 'n39', cam(kmv(14.0, -6.0), kmv(56.0, 56.0), kmv(5200, 6300)), cam(kmv(10.0, -7.0), kmv(56.5, 56.5), kmv(4800, 6000)))]),
       ('ch8', [('dusk', 'n41', NK_A, NK_B),
                ('block', 'n42', NK_B, cam(kmv(-51.78, -51.86), kmv(64.15, 64.13), kmv(40, 32))),
                ('closing', 'n43', FLAT, FLAT),
                ('west', 'n45', LUX_A, LUX_B),
                ('count4', 'n47', FLAT, FLAT)]),
       ('ch9', [('voice', 'n48', FLAT, FLAT),
                ('lie', 'n50', FLAT, FLAT),
                ('berg', 'n54', cam(kmv(-51.78, -51.86), kmv(64.15, 64.13), kmv(38, 30)), cam(kmv(-51.74, -51.80), kmv(64.16, 64.14), kmv(58, 46)))]),
       ('ch10', [('xmas', 'n55', FLAT, FLAT),
                 ('moscow2', 'n57', cam(kmv(4.0, -14.0), kmv(58.0, 56.5), kmv(5600, 7700)), cam(kmv(2.0, -14.5), kmv(58.5, 57.0), kmv(5200, 7500))),
                 ('order', 'n58', FLAT, FLAT),
                 ('kitchen2', 'n60', FLAT, FLAT),
                 ('last', 'n61', kmv(WA_B, cam(-44.0, 51.0, 5400)), cam(kmv(-46.0, -48.0), kmv(53.0, 50.0), kmv(6200, 6000))),
                 ('poll', 'n62', GR_B, GR_A)])]
for k, (ch, subs) in enumerate(_CH):
    nxt = _CH[k + 1][0] if k + 1 < len(_CH) else None
    SCENES.append(dict(id=ch, t0=S(ch), t1=S(subs[0][1]), card=True))
    for q, (sid, first, a, b) in enumerate(subs):
        end = S(subs[q + 1][1]) if q + 1 < len(subs) else (S(nxt) if nxt else TOTAL + 1)
        if q + 1 < len(subs) and subs[q + 1][0] == 'result': end = S('tv1a') - 0.35
        t0_ = S(first) - (0.35 if sid == 'result' else 0)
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






# ================================================================== drawn scenes: the fjord at night, the kitchen, the town under the ice
SS = 2


def _P(im):
    return np.array(im)


def _ship(kind, w=1500, h=620, lit=True):
    """side view of a (generic, invented) warship, bow to the right; RGBA"""
    im = Image.new('RGBA', (w * SS, h * SS), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    X = lambda q: [(x * SS, y * SS) for x, y in q]
    hull, deck, sup, sup2, edge = ((38, 46, 60), (50, 60, 78), (58, 70, 90), (72, 86, 110), (130, 150, 180)) if kind == 'us' else ((34, 50, 72), (46, 66, 94), (54, 78, 110), (70, 98, 134), (134, 166, 205))
    y0 = 455                                                  # deck line
    if kind == 'us':
        d.polygon(X([(40, y0 + 5), (1180, y0), (1470, y0 - 42), (1395, 600), (70, 600)]), fill=hull)
        d.line(X([(40, y0 + 5), (1180, y0), (1470, y0 - 42)]), fill=edge, width=4 * SS)
        d.polygon(X([(300, y0), (320, 385), (560, 375), (585, y0)]), fill=sup)                       # aft block
        d.polygon(X([(600, y0), (625, 300), (690, 262), (930, 262), (985, 330), (1010, y0)]), fill=sup)      # bridge block
        d.polygon(X([(690, 262), (720, 212), (890, 212), (920, 262)]), fill=sup2)
        d.regular_polygon((930 * SS, 372 * SS, 40 * SS), 8, fill=sup2, outline=edge)                    # flat radar face
        d.polygon(X([(395, 380), (410, 300), (500, 300), (515, 380)]), fill=sup2); d.polygon(X([(560, 372), (575, 285), (650, 285), (655, 372)]), fill=sup2)
        d.line(X([(800, 212), (770, 40)]), fill=sup2, width=12 * SS); d.line(X([(730, 110), (840, 104)]), fill=sup2, width=6 * SS); d.line(X([(745, 160), (850, 154)]), fill=sup2, width=6 * SS)
        d.polygon(X([(1100, y0 - 4), (1108, 410), (1172, 410), (1186, y0 - 6)]), fill=sup2); d.line(X([(1170, 420), (1290, 398)]), fill=sup2, width=9 * SS)
        win = [(708 + 27 * i, 232) for i in range(7)] + [(660 + 30 * i, 286) for i in range(9)] + [(350 + 34 * i, 405) for i in range(6)] + [(650 + 36 * i, 420) for i in range(9)]
    else:
        d.polygon(X([(30, y0 - 6), (1150, y0 - 2), (1465, y0 - 58), (1370, 600), (66, 600)]), fill=hull)
        d.line(X([(30, y0 - 6), (1150, y0 - 2), (1465, y0 - 58)]), fill=edge, width=4 * SS)
        d.polygon(X([(190, y0), (200, 350), (470, 345), (490, y0)]), fill=sup)                        # hangar
        d.polygon(X([(490, y0), (520, 330), (980, 322), (1040, y0)]), fill=sup)
        d.polygon(X([(790, 326), (815, 235), (930, 235), (975, 326)]), fill=sup2)                       # bridge
        d.polygon(X([(560, 332), (580, 262), (690, 262), (700, 332)]), fill=sup2)
        d.polygon(X([(770, 326), (800, 90), (850, 90), (880, 240)]), fill=sup); d.ellipse([775 * SS, 22 * SS, 875 * SS, 122 * SS], fill=sup2, outline=edge, width=3 * SS)     # tower and round radar
        d.polygon(X([(1095, y0 - 8), (1105, 398), (1165, 398), (1180, y0 - 12)]), fill=sup2); d.line(X([(1160, 412), (1275, 384)]), fill=sup2, width=9 * SS)
        d.line(X([(330, 345), (325, 230)]), fill=sup2, width=6 * SS)
        win = [(824 + 24 * i, 262) for i in range(5)] + [(540 + 34 * i, 365) for i in range(13)] + [(560 + 40 * i, 415) for i in range(11)] + [(240 + 40 * i, 400) for i in range(5)]
    d.polygon(X([(60, 575), (1410, 575), (1395, 600), (70, 600)]), fill=(24, 20, 26))
    if lit:
        rng = np.random.default_rng(5 if kind == 'us' else 6)
        for i, (x, y) in enumerate(win):
            if rng.random() < 0.78: d.rectangle([x * SS, y * SS, (x + 13) * SS, (y + 11) * SS], fill=(255, 214, 140) if rng.random() < 0.8 else (255, 240, 205))
    im = im.resize((w, h), Image.LANCZOS)
    a = np.array(im)
    # flag at the stern
    f = np.array(Image.open(os.path.join(A, 'flags', 'us.png' if kind == 'us' else 'fed.png')).convert('RGBA').resize((96, 58), Image.LANCZOS))
    if kind != 'us': f = f[:, ::-1]                          # the frigate is mirrored later
    else: f = f[:, ::1]
    yy = 372 if kind == 'us' else 278
    cv2.line(a, (74, yy - 4), (74, y0), (150, 165, 190, 255), 4, cv2.LINE_AA); fy, fx = yy, 74; a[fy:fy + 58, max(0, fx - 96 + 0):fx] = f[:, 96 - min(96, fx):] if fx < 96 else f
    return a


_ART = {}


def art(name, fn):
    if name not in _ART: _ART[name] = fn()
    return _ART[name]


HY = int(H * (0.60 if V else 0.665))                         # waterline


def _sky():
    g = np.linspace(0, 1, HY, dtype=np.float32)[:, None, None]; im = np.zeros((H, W, 3), np.float32)
    im[:HY] = np.array([5, 9, 22], np.float32) * (1 - g) + np.array([20, 34, 58], np.float32) * g
    rng = np.random.default_rng(12)
    for _ in range(420 if not V else 520):
        x, y = int(W * rng.random()), int(HY * 0.8 * rng.random()); im[y, x] = np.array([190, 205, 230]) * (0.25 + 0.75 * rng.random())
    f = im.clip(0, 255).astype(np.uint8)
    for j, (col, amp, base, sd) in enumerate((((24, 36, 56), 0.20, 0.10, 3), ((13, 20, 34), 0.12, 0.05, 8))):      # mountains around the fjord, snow on the far ones
        r = np.random.default_rng(sd); m_ = 65; ys = np.zeros(m_); ys[0], ys[-1] = r.random(2) * 0.6 + 0.2; st, am = m_ - 1, 0.55
        while st > 1:                                         # midpoint displacement: natural ridges
            for i in range(st // 2, m_, st): ys[i] = (ys[i - st // 2] + ys[i + st // 2]) / 2 + am * (r.random() - 0.5)
            st //= 2; am *= 0.60
        xs = np.linspace(0, 1, m_); ys = (ys - ys.min()) / (ys.max() - ys.min()) * amp * (0.62 if V else 1) + base; q = [(0, HY)] + [(int(x * W), int(HY - y * H * 0.9)) for x, y in zip(xs, ys)] + [(W, HY)]
        cv2.fillPoly(f, [np.array(q, np.int32)], col, cv2.LINE_AA)
        if j == 0:
            for (xa, ya), (xb, yb) in zip(q[1:-2], q[2:-1]):
                h_ = int(24 + 40 * r.random()); cv2.fillPoly(f, [np.array([(xa, ya), (xb, yb), (int((xa + xb) / 2) + 6, max(ya, yb) + h_)], np.int32)], (52, 72, 100), cv2.LINE_AA)
    g = np.linspace(0, 1, H - HY, dtype=np.float32)[:, None, None]
    f[HY:] = (np.array([16, 28, 48], np.float32) * (1 - g) + np.array([4, 7, 15], np.float32) * g).astype(np.uint8)
    return f


def _aurora(fr, t, k):
    if k <= 0: return
    w, h = W // 8, HY // 8; o = np.zeros((h, w, 3), np.float32); xs = np.arange(w)
    X_ = xs / w
    for b, (col, y0, a) in enumerate((((40, 220, 130), 0.34, 1.0), ((60, 160, 190), 0.24, 0.7), ((120, 70, 190), 0.16, 0.5))):
        yc = h * (y0 + 0.07 * np.sin(X_ * 7 + t * 0.35 + b) + 0.03 * np.sin(X_ * 19 - t * 0.5 + b * 2)); s = 0.55 + 0.45 * np.sin(X_ * 31 + t * 0.9 + b * 3) * np.sin(X_ * 11 - t * 0.4)
        yy = np.arange(h)[:, None] - yc[None]; e = np.where(yy < 0, np.exp(yy / (h * 0.16)), np.exp(-yy / (h * 0.035))) * s[None]
        o += e[..., None] * np.array(col, np.float32) * a
    o = cv2.resize(cv2.GaussianBlur(o, (0, 0), 1.6), (W, HY), interpolation=cv2.INTER_LINEAR) * k * 0.62
    m = art('skymask', lambda: _skymask()); reg = fr[:HY].astype(np.float32); fr[:HY] = np.clip(reg + o * m, 0, 255).astype(np.uint8)


def _skymask():
    s = art('sky', _sky)[:HY]; m = np.ones((HY, W), np.float32)
    # everything below the first mountain pixel of a column is not sky
    mt = (np.abs(s.astype(int) - np.array([13, 20, 34])).sum(2) < 4) | (np.abs(s.astype(int) - np.array([24, 36, 56])).sum(2) < 4) | (np.abs(s.astype(int) - np.array([52, 72, 100])).sum(2) < 4)
    mt[:int(HY * 0.45)] = False; return cv2.GaussianBlur((1 - np.maximum.accumulate(mt, 0).astype(np.float32)), (0, 0), 1.2)[..., None]


def _put_ship(fr, glow, spr, bow_x, wl, L, mirror, a=1.0, t=0.0):
    """draw a ship with its bow at bow_x and its waterline at wl, plus the reflection"""
    k = L / 1500; h, w = int(620 * k), int(L)
    s = cv2.resize(spr, (w, h), interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_LINEAR)
    if mirror: s = s[:, ::-1]
    x = int(bow_x - w * (1430 / 1500)) if not mirror else int(bow_x - w * (70 / 1500)); bob = int(2.5 * math.sin(t * 0.9 + (2 if mirror else 0))); top = int(wl - h * (592 / 620)) + bob
    s_ = s[:int(h * 592 / 620)]
    r = s_[::-1][:int(h * 0.62)].copy(); ry = np.arange(r.shape[0]); sh = (3 + ry * 0.05) * np.sin(ry * 0.35 + t * 2.4)
    M = np.meshgrid(np.arange(r.shape[1], dtype=np.float32), ry.astype(np.float32)); r = cv2.remap(r, (M[0] + sh[:, None].astype(np.float32)), M[1], cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0)).astype(np.float32)
    r[..., 3] *= np.linspace(0.42, 0.03, r.shape[0])[:, None]; blit(fr, r.clip(0, 255).astype(np.uint8), x, wl + bob, a)
    blit(fr, s_, x, top, a)
    g = s_.astype(np.float32); hot = ((g[..., 0] > 200) & (g[..., 3] > 100))[..., None] * g[..., :3] * 0.8 * a
    x0, y0, x1, y1 = max(x, 0), max(top, 0), min(x + w, W), min(top + s_.shape[0], H)
    if x1 > x0 and y1 > y0: glow[y0:y1, x0:x1] = np.maximum(glow[y0:y1, x0:x1], hot[y0 - top:y1 - top, x0 - x:x1 - x].astype(np.uint8))
    return x, top, w, h


def seascape(t, d=400, aur=0.35, snow=0.0, lock=0.0, talk=None, lights=1, us_off=0.0, us_a=1.0, foam=1.0, berg=0.0, boats=0.0, fed=True, push=0.0):
    """the two ships, bow to bow, at a distance d in metres"""
    fr = art('sky', _sky).copy(); glow = np.zeros_like(fr); _aurora(fr, t, aur)
    n_ = 90 if V else 150; rng = np.random.default_rng(77)      # glints on the water
    for i in range(n_):
        yy = HY + 6 + (H - HY) * rng.random() ** 1.6; w_ = (8 + 60 * rng.random()) * (0.3 + (yy - HY) / (H - HY)); x = (W * rng.random() + 14 * math.sin(t * 0.7 + i)) % W; b = 0.5 + 0.5 * math.sin(t * 1.8 + i * 1.7)
        cv2.line(fr, (int(x - w_), int(yy)), (int(x + w_), int(yy)), (int(20 + 22 * b), int(38 + 34 * b), int(60 + 42 * b)), 1, cv2.LINE_AA)
    ld = math.log(max(d, 60)); K = lambda a: float(np.interp(ld, [math.log(v) for v in (90, 200, 400, 1000, 2500)], a))
    L = K((640, 560, 480, 290, 170)) if V else K((800, 720, 610, 400, 230)); gap = K((96, 150, 230, 430, 640)) if V else K((130, 260, 440, 860, 1280))
    L *= 1 + 0.03 * push; wl = HY + int(K((46, 40, 30, 16, 8)) * (1.4 if V else 1)); mx = W / 2
    xa, xb = mx - gap / 2 - us_off, mx + gap / 2
    if us_a > 0: _put_ship(fr, glow, art('us', lambda: _ship('us')), xa, wl, L, False, us_a, t)
    if fed: _put_ship(fr, glow, art('eu', lambda: _ship('eu')), xb, wl, L, True, 1.0, t)
    k = L / 1500
    if foam > 0:
        for bx, s_ in ((xa, -1), (xb, 1)):
            for j in range(9): cv2.ellipse(fr, (int(bx + s_ * j * 26 * k * 2), int(wl + 2 + 5 * k * j ** 0.6)), (int(30 * k * 2), int(5 * k * 2 + 1)), 0, 0, 360, tuple(int(v * foam * (1 - j / 10)) for v in (120, 150, 175)), -1, cv2.LINE_AA)
    ba, bb = (int(xa - 640 * k), int(wl - 355 * k)), (int(xb + 560 * k), int(wl - 335 * k))      # the two bridges
    if lock > 0:                                              # fire-control radars: two red cones
        ov = np.zeros_like(fr); f = 0.65 + 0.35 * math.sin(t * 13)
        if lock > 0: cv2.fillPoly(ov, [np.array([ba, (bb[0] + int(80 * k), bb[1] - int(130 * k)), (bb[0] + int(80 * k), bb[1] + int(210 * k))])], (150, 26, 18))
        if lock > 1: cv2.fillPoly(ov, [np.array([bb, (ba[0] - int(80 * k), ba[1] - int(130 * k)), (ba[0] - int(80 * k), ba[1] + int(210 * k))])], (150, 26, 18))
        fr[:] = np.clip(fr.astype(np.float32) + cv2.GaussianBlur(ov, (0, 0), 7).astype(np.float32) * 0.42 * f, 0, 255).astype(np.uint8)
    if talk is not None:                                      # a voice crosses the water
        o, s_, col = (bb, -1, EUC) if talk == 'AV' else (ba, 1, USC)
        for j in range(7):
            r = ((t * 260 + j * 90) % 630) * (1.0 if not V else 0.8); q = 1 - r / 640
            cv2.ellipse(fr, o, (int(r + 20), int(r + 20)), 0, -24 if s_ > 0 else 156, 24 if s_ > 0 else 204, tuple(int(60 + (v - 60) * q) for v in col), 4, cv2.LINE_AA)
        cv2.circle(glow, o, 42, tuple(int(v * 0.8) for v in col), -1, cv2.LINE_AA)
    if berg > 0:                                              # the iceberg that does not exist
        q = np.array([(-0.9, 0), (-0.72, -0.55), (-0.38, -0.75), (-0.20, -1.35), (0.12, -1.05), (0.40, -1.2), (0.62, -0.5), (0.95, 0)]) * (gap * 0.36, gap * 0.42) + (mx, wl)
        pts = [tuple(p) for p in np.concatenate([np.linspace(q[i], q[(i + 1) % len(q)], 14, endpoint=False) for i in range(len(q))])]; bl = berg * (0.6 + 0.4 * math.sin(t * 3)); dashed(fr, pts, tuple(int(v * bl) for v in ICE), 3, 9)
    if boats > 0:
        for i in range(9):
            side = -1 if i % 2 else 1; u = ((t * 0.045 + i * 0.137) % 1); x = mx + side * (gap * 0.25 + (W * 0.40) * u) ; y = wl + 60 + 26 * (i % 4) + (60 if V else 20); s_ = 11 if V else 10
            shipicon(fr, x, y, s_, (225, 70, 60) if i % 3 else (90, 170, 235), side); cv2.circle(glow, (int(x), int(y - s_)), 6, (255, 210, 130), -1, cv2.LINE_AA)
    fr = cv2.add(fr, cv2.GaussianBlur(glow, (0, 0), 9))
    if snow > 0:
        rng = np.random.default_rng(4); n_ = int((420 if V else 460) * snow)
        for i in range(n_):
            z = 0.35 + 0.65 * rng.random(); x = (W * rng.random() - t * 40 * z + 20 * math.sin(t + i)) % W; y = (H * rng.random() + t * 120 * z) % H; cv2.circle(fr, (int(x), int(y)), 1 if z < 0.7 else 2, tuple(int(210 * z) for _ in range(3)), -1, cv2.LINE_AA)
    if push:                                                   # one slow push per scene
        z = 1 + 0.05 * push; fr = cv2.warpAffine(fr, cv2.getRotationMatrix2D((W / 2, HY - 60), 0, z), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    return fr


def dist_tag(fr, t, a, d, y=None, note=None):
    if a <= 0: return
    y = y or (600 if V else 250); s = f'{int(round(d / 10) * 10):,} m' if d > 110 else f'{int(round(d))} m'
    blit(fr, text_spr(s, 'osw', 150 if V else 140, (255, 255, 255) if d > 450 else (255, 110, 90), 700, stroke=5), W // 2, y, a, 'ct')
    if note: blit(fr, text_spr(note, 'mono', 26 if V else 24, (215, 222, 234), 500), W // 2, y + (212 if V else 200), a, 'ct')


# ---- the kitchen in Nuuk
def _kitchen():
    im = Image.new('RGB', (W, H), (30, 38, 46)); d = ImageDraw.Draw(im)
    fl = int(H * (0.74 if V else 0.80))
    for y in range(fl): d.line([(0, y), (W, y)], fill=tuple(int(v * (0.65 + 0.35 * y / fl)) for v in (44, 60, 68)))
    for x in range(0, W, 74): d.line([(x, 0), (x, fl)], fill=(33, 45, 52), width=2)
    d.rectangle([0, fl, W, H], fill=(46, 34, 28)); [d.line([(0, fl + k * k * 3), (W, fl + k * k * 3)], fill=(34, 25, 20), width=2) for k in range(1, 14)]
    return np.array(im)


KW = (W // 2 - (300 if V else 330), int(H * (0.315 if V else 0.21)), W // 2 + (300 if V else 330), int(H * (0.50 if V else 0.52)))      # window


def _view():
    w, h = KW[2] - KW[0], KW[3] - KW[1]; im = Image.new('RGB', (w, h), (10, 18, 36)); d = ImageDraw.Draw(im); r = np.random.default_rng(21)
    d.polygon([(0, int(h * .62)), (int(w * .2), int(h * .34)), (int(w * .38), int(h * .55)), (int(w * .6), int(h * .24)), (int(w * .8), int(h * .5)), (w, int(h * .38)), (w, h), (0, h)], fill=(28, 42, 64)); d.rectangle([0, int(h * .72), w, h], fill=(14, 24, 42))
    for i in range(26):                                        # coloured wooden houses, as in Nuuk
        x, y = int(w * r.random()), int(h * (0.62 + 0.22 * r.random())); s = 13 + int(9 * r.random()); c = [(150, 44, 40), (44, 86, 140), (190, 140, 50), (50, 116, 84)][int(r.integers(4))]
        d.rectangle([x, y, x + s * 2, y + s], fill=c); d.polygon([(x - 3, y), (x + s, y - s * .7), (x + s * 2 + 3, y)], fill=(200, 210, 224)); d.rectangle([x + s * .7, y + s * .35, x + s * 1.15, y + s * .8], fill=(255, 214, 130))
    return np.array(im)


def _person(kind):
    """flat silhouette, sitting, seen from the side of the table"""
    im = Image.new('RGBA', (420 * SS, 560 * SS), (0, 0, 0, 0)); d = ImageDraw.Draw(im); E_ = lambda x0, y0, x1, y1, c: d.ellipse([x0 * SS, y0 * SS, x1 * SS, y1 * SS], fill=c); G = lambda q, c: d.polygon([(x * SS, y * SS) for x, y in q], fill=c)
    skin = (196, 148, 116)
    if kind == 'ma':
        G([(60, 560), (76, 330), (130, 262), (250, 262), (312, 330), (330, 560)], (150, 62, 50)); G([(270, 330), (400, 440), (392, 486), (250, 420)], (134, 54, 44)); E_(376, 428, 420, 484, skin)
        G([(160, 230), (232, 230), (236, 280), (156, 280)], skin); E_(136, 110, 256, 250, skin); G([(130, 172), (140, 112), (196, 84), (252, 112), (262, 168)], (46, 66, 96)); G([(128, 160), (264, 160), (264, 180), (128, 180)], (70, 94, 130)); G([(170, 222), (240, 214), (232, 252), (180, 252)], (52, 40, 36))
    else:
        G([(90, 560), (100, 340), (148, 276), (248, 276), (296, 340), (310, 560)], (52, 104, 118)); G([(262, 340), (396, 446), (386, 488), (244, 424)], (44, 92, 106)); E_(372, 432, 414, 484, skin)
        G([(172, 236), (228, 236), (232, 290), (168, 290)], skin); E_(142, 122, 252, 256, skin); G([(134, 214), (132, 140), (178, 98), (240, 104), (258, 156), (214, 152), (176, 172), (168, 236)], (30, 24, 26)); E_(112, 78, 184, 146, (30, 24, 26))
        for i in range(6): G([(118 + i * 28, 372), (132 + i * 28, 356), (146 + i * 28, 372), (132 + i * 28, 388)], (225, 215, 190))       # knitted pattern
    return np.array(im.resize((420, 560), Image.LANCZOS))


def kitchen(t, left=1.0, right=1.0, coat=1.0, push=0.0, paper_=1.0):
    fr = art('kit', _kitchen).copy(); x0, y0, x1, y1 = KW; v = art('view', _view).copy(); h, w = v.shape[:2]; rng = np.random.default_rng(9)
    for i in range(130): z = 0.4 + 0.6 * rng.random(); x = int((w * rng.random() - t * 16 * z) % w); y = int((h * rng.random() + t * 52 * z) % h); cv2.circle(v, (x, y), 1 if z < .75 else 2, (int(210 * z),) * 3, -1, cv2.LINE_AA)
    fr[y0:y1, x0:x1] = v; cv2.rectangle(fr, (x0 - 10, y0 - 10), (x1 + 10, y1 + 10), (205, 198, 184), 14); cv2.line(fr, ((x0 + x1) // 2, y0), ((x0 + x1) // 2, y1), (205, 198, 184), 9)
    sc = 1.0 if V else 0.92; ty = int(H * (0.685 if V else 0.745)); pw, ph = int(420 * sc), int(560 * sc); cx = W // 2; off = 420 if V else 560
    hk = (86, int(H * 0.40)) if V else (300, int(H * 0.36)); cv2.line(fr, (hk[0] - 40, hk[1]), (hk[0] + 40, hk[1]), (120, 92, 66), 12); cv2.circle(fr, hk, 9, (190, 160, 120), -1, cv2.LINE_AA)
    if coat > 0:
        q = np.array([(-16, 6), (16, 6), (58, 40), (74, 210), (46, 214), (40, 110), (46, 300), (-46, 300), (-40, 110), (-46, 214), (-74, 210), (-58, 40)]) * (1.0 if V else 0.95) + hk; cv2.fillPoly(fr, [q.astype(np.int32)], (255, 165, 62), cv2.LINE_AA); cv2.line(fr, (hk[0], hk[1] + 12), (hk[0], hk[1] + 280), (150, 80, 24), 3, cv2.LINE_AA)
        cv2.polylines(fr, [q.astype(np.int32)], True, (120, 64, 20), 2, cv2.LINE_AA); rect(fr, hk[0] - 42, hk[1] + 226, hk[0] + 42, hk[1] + 238, (240, 236, 220), 0.9)
    for k, spr, mir in ((left, art('ma', lambda: _person('ma')), False), (right, art('av', lambda: _person('av')), True)):
        x = cx - off if not mir else cx + off - pw; cv2.rectangle(fr, (x + (40 if not mir else pw - 76), ty - int(330 * sc)), (x + (76 if not mir else pw - 40), ty + 230), (74, 52, 38), -1)      # chair
        if k > 0: s = cv2.resize(spr, (pw, ph), interpolation=cv2.INTER_AREA); s = s[:, ::-1] if mir else s; blit(fr, s, x, ty - ph + int(150 * sc) + int(2 * math.sin(t * 1.3 + (1 if mir else 0))), k)
    tw = 330 if V else 400
    cv2.rectangle(fr, (cx - tw, ty - 10), (cx + tw, ty + 26), (150, 108, 70), -1); cv2.rectangle(fr, (cx - tw, ty + 26), (cx + tw, ty + 40), (104, 72, 46), -1); [cv2.rectangle(fr, (cx + s * (tw - 40) - 14, ty + 40), (cx + s * (tw - 40) + 14, ty + 260), (92, 62, 40), -1) for s in (-1, 1)]
    for s in (-1, 1): cv2.ellipse(fr, (cx + s * (tw - 120), ty - 12), (40, 9), 0, 0, 360, (225, 225, 220), -1, cv2.LINE_AA); cv2.rectangle(fr, (cx + s * (tw - 190) - 13, ty - 44), (cx + s * (tw - 190) + 13, ty - 12), (200, 70, 60) if s < 0 else (70, 130, 170), -1)
    if paper_ > 0:
        q = np.array([(cx - 74, ty - 12), (cx + 60, ty - 12), (cx + 80, ty - 34), (cx - 46, ty - 34)], np.int32); cv2.fillPoly(fr, [q], (240, 236, 226), cv2.LINE_AA); cv2.polylines(fr, [q], True, (150, 146, 136), 2, cv2.LINE_AA)
    ly = int(H * (0.287 if V else 0.17)); m = np.zeros((H // 4, W // 4), np.float32); cv2.fillPoly(m, [np.array([(cx - 60, ly), (cx + 60, ly), (cx + (560 if V else 760), H), (cx - (560 if V else 760), H)]) // 4], 1.0); m = cv2.resize(cv2.GaussianBlur(m, (0, 0), 16), (W, H))[..., None]
    fl = 1 + 0.02 * math.sin(t * 7.1) * math.sin(t * 3.3); f = fr.astype(np.float32) * (0.42 + 0.72 * m * fl) + np.array([26, 17, 6], np.float32) * m; f[y0:y1, x0:x1] = fr[y0:y1, x0:x1].astype(np.float32) * 0.95; fr = f.clip(0, 255).astype(np.uint8)
    cv2.line(fr, (cx, 0), (cx, ly - 40), (20, 20, 22), 5); cv2.fillPoly(fr, [np.array([(cx - 28, ly - 44), (cx + 28, ly - 44), (cx + 78, ly), (cx - 78, ly)])], (196, 74, 54), cv2.LINE_AA); g = np.zeros_like(fr); cv2.ellipse(g, (cx, ly + 4), (56, 14), 0, 0, 360, (255, 220, 150), -1); fr = cv2.add(cv2.add(fr, g), cv2.GaussianBlur(g, (0, 0), 24))
    z = 1 + 0.05 * push; return cv2.warpAffine(fr, cv2.getRotationMatrix2D((W / 2, H * 0.55), 0, z), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


# ---- the town under the ice (schematic cross-section)
def iceworm(t, u_in, crush, push=0.0):
    sy = int(H * (0.43 if V else 0.375)); fr = np.zeros((H, W, 3), np.float32); g = np.linspace(0, 1, H - sy, dtype=np.float32)[:, None, None]
    fr[:sy] = np.array([10, 16, 32], np.float32); fr[sy:] = np.array([150, 186, 212], np.float32) * (1 - g) + np.array([26, 58, 96], np.float32) * g
    fr = fr.astype(np.uint8); r = np.random.default_rng(3)
    for i in range(16): y = sy + 26 + i * (H - sy) // 15; q = [(x, int(y + 7 * math.sin(x * 0.006 + i * 1.7) + 4 * crush * math.sin(x * 0.02 + i))) for x in range(0, W + 40, 40)]; cv2.polylines(fr, [np.array(q, np.int32)], False, tuple(int(v) for v in fr[min(H - 1, y), 5].astype(int) * 0.88), 2, cv2.LINE_AA)
    q = [(x, int(sy + 6 * math.sin(x * 0.01) + 3 * math.sin(x * 0.037))) for x in range(0, W + 30, 30)]; cv2.polylines(fr, [np.array(q, np.int32)], False, (240, 246, 252), 12, cv2.LINE_AA)
    for x, s_ in ((0.62, 1.0), (0.69, 0.8), (0.84, 1.0)): X = int(W * x); cv2.rectangle(fr, (X, sy - int(34 * s_)), (X + int(80 * s_), sy), (130, 50, 44), -1); cv2.fillPoly(fr, [np.array([(X - 6, sy - int(34 * s_)), (X + int(40 * s_), sy - int(66 * s_)), (X + int(80 * s_) + 6, sy - int(34 * s_))])], (225, 232, 240), cv2.LINE_AA)
    X = int(W * 0.57); cv2.line(fr, (X, sy), (X, sy - 120), (170, 180, 195), 5, cv2.LINE_AA); cv2.circle(fr, (X, sy - 124), 6, (255, 80, 60) if int(t * 2) % 2 else (90, 30, 24), -1, cv2.LINE_AA)
    rows = [0.525, 0.645, 0.765] if not V else [0.488, 0.558, 0.628]; hh = 58 if V else 62; glow = np.zeros_like(fr)
    for j, ry in enumerate(rows):
        y = int(H * ry); k = ease((u_in - j * 0.22) / 0.45); xe = int(W * k)
        if k <= 0: continue
        xs = np.arange(0, xe + 1, 24); n1, n2 = np.sin(xs * 0.011 + j * 2) + 0.6 * np.sin(xs * 0.031 + j), np.sin(xs * 0.013 + j * 3 + 1) + 0.6 * np.sin(xs * 0.027 + j * 2)
        top = y - hh * (1 - crush * (0.62 + 0.26 * n1)); bot = y + hh * 0.75 * (1 - crush * (0.40 + 0.22 * n2)); top = np.minimum(top, bot - 6)
        poly = np.concatenate([np.c_[xs, top], np.c_[xs, bot][::-1]]).astype(np.int32); cv2.fillPoly(fr, [poly], (22, 26, 36), cv2.LINE_AA); cv2.polylines(fr, [poly], True, (225, 238, 248), 3, cv2.LINE_AA)
        for x in range(60, xe, 150): i_ = min(len(xs) - 1, x // 24); cv2.circle(fr, (x, int(top[i_]) + 9), 4, (255, 226, 150), -1, cv2.LINE_AA); cv2.circle(glow, (x, int(top[i_]) + 9), 20, (120, 92, 40), -1, cv2.LINE_AA)
        for m in range(8 if not V else 5):                      # missiles on rails
            v_ = 46 * (1 - crush) * (1 if j % 2 else -1); x = (m * (W + 200) / (8 if not V else 5) + j * 70 + v_ * (t % 1000)) % (W + 200) - 100
            if x > xe - 60 or x < -100: continue
            i_ = int(min(len(xs) - 1, max(0, x // 24))); yy = int(bot[i_] - 16); L = 118 if not V else 104; dr = 1 if j % 2 else -1; tilt = int(16 * crush * math.sin(m * 2.1 + j))
            cv2.line(fr, (int(x - dr * L / 2), yy - 14 + tilt), (int(x + dr * L * 0.30), yy - 14 - tilt), (225, 228, 234), 17, cv2.LINE_AA); cv2.fillPoly(fr, [np.array([(int(x + dr * L * 0.30), yy - 23 - tilt), (int(x + dr * L * 0.56), yy - 14 - tilt), (int(x + dr * L * 0.30), yy - 5 - tilt)])], (235, 64, 52), cv2.LINE_AA); [cv2.circle(fr, (int(x + o), yy + 3), 6, (120, 126, 138), -1, cv2.LINE_AA) for o in (-34, 0, 34)]
    if crush > 0:
        for i in range(14):
            k = ease(crush * 1.6 - i * 0.06); x, y = W * r.random(), sy + 20 + (H * 0.45) * r.random(); q = [(x, y)]
            for _ in range(7): x += 34 * (r.random() - 0.4); y += 30 * r.random() * k; q.append((x, y))
            if k > 0: cv2.polylines(fr, [np.array(q, np.int32)], False, (235, 246, 255), 3, cv2.LINE_AA)
    fr = cv2.add(fr, cv2.GaussianBlur(glow, (0, 0), 10)); z = 1 + 0.05 * push
    return cv2.warpAffine(fr, cv2.getRotationMatrix2D((W / 2, H * 0.5), 0, z), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


# ------------------------------------------------------------------ extra geography: ice, North America, polar map fixes
_XG = {f['properties']['ADM0_A3']: shape(f['geometry']) for f in json.load(open(os.path.join(A, 'ne_10m_admin_0_countries.geojson')))['features'] if f['properties']['ADM0_A3'] in ('GRL', 'USA', 'CAN', 'MEX')}
for _k in ('GRL', 'USA', 'CAN', 'MEX'):                              # the base map only loads Europe
    COUNTRIES[_k] = transform(lambda x, y, z=None: merc(x, y), _XG[_k].intersection(box(-179, 10, -10, 83.5)))
    if _k not in COUNTRIES_RAW: COUNTRIES_RAW.append(_k)
ALL = list(COUNTRIES.keys())
_FEDP = None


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


def sled(fr, x, y, s, col, d=1):
    """a small dog sled: five dogs and a driver"""
    for i in range(5): X = x + d * s * (1.5 + i * 0.85); cv2.ellipse(fr, (int(X), int(y + s * 0.12 * math.sin(i * 2 + x * 0.3))), (int(s * 0.30), int(s * 0.16)), 0, 0, 360, col, -1, cv2.LINE_AA)
    cv2.line(fr, (int(x + d * s * 0.8), int(y)), (int(x + d * s * 4.9), int(y)), tuple(int(v * 0.6) for v in col), 1, cv2.LINE_AA); cv2.line(fr, (int(x - d * s), int(y + s * 0.3)), (int(x + d * s), int(y + s * 0.3)), col, 3, cv2.LINE_AA)
    cv2.line(fr, (int(x - d * s * 0.8), int(y + s * 0.2)), (int(x - d * s * 0.8), int(y - s * 0.6)), col, 4, cv2.LINE_AA); cv2.circle(fr, (int(x - d * s * 0.8), int(y - s * 0.85)), max(2, int(s * 0.22)), col, -1, cv2.LINE_AA)


def track(fr, glow, c, a, b, u, col, curv=0.14, wd=3, head=7, seg=9):
    """a dashed arc that grows from a to b (geographic points); returns the head"""
    pth = bez(scr(*a, c), scr(*b, c), curv, 90); m = int(89 * min(1, max(0, u)))
    if m < 2: return pth[0]
    dashed(fr, [tuple(q) for q in pth[:m:2]], col, wd, seg)
    if head: dot(fr, glow, *pth[m - 1], head, col, 0.8)
    return pth[m - 1]
# ------------------------------------------------------------------ frame
FACTOR = {'ring': 0.7, 'wash': 0.65, 'occ41': 0.35, 'sledge': 0.5, 'gold': 0.6, 'century': 0.6, 'bomber': 0.5, 'white': 0.6, 'jan26': 0.6, 'runways': 0.6, 'deal26': 0.6, 'poll26': 0.9, 'stadium': 0.9, 'vote': 0.8,
          'result': 0.6, 'party': 1.0, 'offer': 0.6, 'south': 0.8, 'call3': 0.65, 'council': 0.7, 'three': 0.6, 'flowers': 0.6, 'dusk': 0.9, 'block': 0.9, 'west': 0.26, 'berg': 0.9, 'moscow2': 0.6, 'last': 0.65, 'poll': 0.6}
FEDS = ('ring', 'wash', 'result', 'call3', 'council', 'three', 'flowers', 'west', 'moscow2', 'last', 'poll', 'offer')
REALS = ('occ41', 'sledge', 'gold', 'century', 'bomber', 'white', 'iceworm')
NKS = ('poll26', 'stadium', 'party', 'dusk', 'block', 'berg', 'bomber')      # close-ups: coast taken from the relief, not from the country polygons


def fills_for(t, sid):
    G = {'GRL'}; U = {'USA'}
    if sid == 'ring': return [(FED, BLUE, 0.30), ({'RUS'}, REDC, 0.18), (G, AMBER, (0.22 + 0.12 * math.sin(t * 5)) * fade_in(t, S('n2'), 0.4))]
    if sid == 'wash': return [(FED, BLUE, 0.22), (U, USC, 0.24 * fade_in(t, W_('n4', 'Washington', 0.6), 0.5)), (G, AMBER, 0.20)]
    if sid == 'occ41': return [({'DEU', 'DNK', 'NOR', 'POL', 'NLD', 'BEL', 'FRA', 'CZE', 'AUT', 'LUX'}, (120, 40, 40), 0.42), (U, USC, 0.24), (G, AMBER, 0.30 * fade_in(t, W_('n6', 'Greenland', 0.85), 0.4))]
    if sid == 'gold': return [(G, GOLD, 0.62 * fade_in(t, W_('n10', 'gold', 0.62), 0.8) * (1 - 0.8 * fade_in(t, W_('n10', 'no.', 0.75), 0.4)))]
    if sid == 'jan26': return [(U, USC, 0.24), (G, AMBER, 0.24), ({'DNK', 'FRA', 'DEU', 'SWE', 'NOR', 'NLD', 'FIN', 'GBR'}, (120, 170, 255), 0.30 * fade_in(t, S('n17'), 0.5))]
    if sid == 'deal26': return [(G, (110, 170, 230), 0.14)]
    if sid == 'vote':
        k = fade_in(t, W_('n26', 'Yes', 0.05), 0.8); return [(G, (225, 60, 60), 0.42 * k)]
    if sid == 'result': return [(FED, BLUE, 0.26), (G, (225, 60, 60), 0.42), (U, USC, 0.14)]
    if sid == 'offer': return [(G, USC, 0.42 * fade_in(t, W_('n31', 'defence', 0.4), 1.6))]
    if sid == 'south': return [(G, AMBER, 0.12)]
    if sid == 'call3': return [(FED, BLUE, 0.30), (G, AMBER, 0.24 + 0.12 * math.sin(t * 5))]
    if sid == 'council':
        o = [(FED, BLUE, 0.16)]
        for i, k in enumerate(YESV): o.append(({k}, (90, 215, 130), 0.42 * fade_in(t, T_YES + 0.07 * i, 0.2)))
        for i, k in enumerate(NOV): o.append(({k}, RED_, 0.42 * fade_in(t, T_NO + 0.07 * i, 0.2)))
        return o
    if sid == 'three': return [(FED, BLUE, 0.30), ({'DNK'}, (110, 220, 140), 0.40 * fade_in(t, W_('n38', 'Denmark', 0.05), 0.4)), (G, AMBER, 0.20), ({'RUS'}, REDC, 0.16)]
    if sid in ('flowers', 'moscow2'): return [(FED, BLUE, 0.26), ({'RUS'}, REDC, 0.34), (U, USC, 0.14), (G, AMBER, 0.20)]
    if sid == 'last': return [(U, USC, 0.24), (FED, BLUE, 0.24), (G, AMBER, 0.14)]
    if sid == 'poll':
        w = [W_('n62', 'One', .5, 2), W_('n62', 'Two', .68), W_('n62', 'Three', .8), 1e9]; col = [USC, BLUE, (110, 220, 140)]
        i = sum(t >= v for v in w) - 1; return [(FED, BLUE, 0.22), (U, USC, 0.22), (G, col[i] if i >= 0 else AMBER, 0.42)]
    return []


YESV = ['FRA', 'DEU', 'POL', 'LTU', 'LVA', 'EST', 'FIN', 'SWE', 'ROU', 'LUX', 'MDA']; NOV = ['ITA', 'ESP', 'PRT', 'GRC', 'CYP', 'SVN', 'HRV', 'BGR', 'BEL', 'HUN']
assert set(YESV) | set(NOV) == FED and len(YESV) == 11


def pushk(t, sid):
    o = next(s for s in SCENES if s['id'] == sid); return ease(min(1, max(0, (t - o['t0']) / (o['t1'] - o['t0']))))


def drawn(t, sid):
    p = pushk(t, sid)
    if sid == 'open': return seascape(t, dist(t), 0.6, 0.35, lock=2 * fade_in(t, W_('c0b', 'orders', 0.15), 0.4), talk='AV' if t < E('open') + 0.2 else None, push=p)
    if sid == 'closing': k = (1 if t > W_('n44', 'locks', 0.3) else 0) + (1 if t > W_('n44', 'Three', 0.55) else 0); return seascape(t, dist(t), 0.45, 0.2, lock=k, push=p)
    if sid == 'count4': return seascape(t, dist(t), 0.30, 0.3, lock=2, push=p)
    if sid == 'voice': who = next((x for i, x in (('n48', 'MA'), ('av2', 'AV'), ('ma2', 'MA'), ('av3', 'AV'), ('ma3', 'MA'), ('av4', 'AV')) if S(i) - 0.1 <= t <= E(i) + 0.15), None); return seascape(t, dist(t), 0.35, 0.35, lock=2 if t < S('n49') else 0, talk=who, push=p)
    if sid == 'lie': return seascape(t, dist(t), 0.35 + 0.3 * fade_in(t, T_STOP, 2), 0.35, lock=2 if t < T_ICE else 0, foam=1 - fade_in(t, T_STOP, 1.2), push=p)
    if sid == 'xmas': return seascape(t, 90, 0.85, 0.8, foam=0, boats=fade_in(t, S('n56'), 0.8), push=p)
    if sid == 'order': u = ease((t - W_('n59', 'leave', 0.3)) / max(3.0, S('n60') - W_('n59', 'leave', 0.3))); return seascape(t, 90 + 60 * u, 0.4, 0.3, foam=0.8 * u, us_off=(520 if V else 700) * u, push=p)
    if sid == 'kitchen': return kitchen(t, 1 - fade_in(t, S('n33') - 0.1, 0.2) if False else 1.0, 1.0, 1.0, p)
    if sid == 'kitchen2': return kitchen(t, fade_in(t, W_('n60', 'Malik', 0.35), 0.8), 1.0, 1.0, p, 0.0)
    if sid == 'iceworm': return iceworm(t, (t - S('n12')) / 2.4, ease((t - W_('n13', 'moves', 0.35)) / 4.0), p)


def render(t):
    sc = next((s for s in SCENES if s['t0'] <= t < s['t1']), SCENES[-1])
    if sc.get('card'):
        return render_card(t, sc)
    sid = sc['id']; c = sc['a']
    if sid in ART:
        fr = drawn(t, sid)
        if sid in ('open', 'count4') or (sid == 'closing' and t > W_('n44', 'locks', 0.3)) or (sid == 'lie' and t < T_STOP):      # alarm: the edges breathe red
            k = 0.16 * (0.5 + 0.5 * math.sin(t * 4.2)); fr = (fr.astype(np.float32) * (1 - k * (1 - VIG * 0.9)) + np.array([200, 20, 16], np.float32) * k * (1 - VIG * 0.9) * 1.6).clip(0, 255).astype(np.uint8)
    else:
        c = shot_cam(sc, t)
        base, lights = scene_map(sc).render(c)
        fr = base.copy()
        if sid not in NKS: draw_rivers(fr, c)
        for isos, col, a in fills_for(t, sid):
            if a <= 0: continue
            ps = scr_polys(isos, c)
            if not ps: continue
            ov = fr.copy(); cv2.fillPoly(ov, ps, col, cv2.LINE_AA)
            cv2.addWeighted(ov, a, fr, 1 - a, 0, fr)
        L = lights.astype(np.float32) * (FACTOR.get(sid, 0.8) / 120.0)
        fr = (np.clip(fr.astype(np.float32) / 255 + L, 0, 1) * 255).astype(np.uint8)
        cv2.polylines(fr, scr_polys([k for k in ALL if not (sid in NKS and k == 'GRL')], c), True, BORDER, 1, cv2.LINE_AA)
        glow = np.zeros_like(fr)
        if sid in FEDS:                                              # the border of the Federation
            ps = scr_polys(FED, c)
            cv2.polylines(fr, ps, True, (130, 175, 255), 2, cv2.LINE_AA); cv2.polylines(glow, ps, True, (48, 88, 184), 3, cv2.LINE_AA)
        scene_fx(fr, glow, sid, t, c)
        fr = cv2.add(fr, cv2.GaussianBlur(glow, (0, 0), 9 if V else 8))
        fr = rotate(fr, scene_angle(sc, t))
    dim = {'west': 0.35, 'poll26': 0.30, 'stadium': 0.30}.get(sid, 0.0)
    if dim > 0: fr = (fr.astype(np.float32) * (1 - dim)).astype(np.uint8)
    if sid in REALS:                                                 # real history: slightly desaturated
        g = fr.mean(2, keepdims=True); fr = (fr.astype(np.float32) * 0.70 + g * np.array([1.06, 1.0, 0.90], np.float32) * 0.30).clip(0, 255).astype(np.uint8)
    fr = (fr.astype(np.float32) * VIG).astype(np.uint8)
    overlays(fr, t, sid, c)
    return fr


SETTL = [(-51.72, 64.18), (-53.68, 66.94), (-51.10, 69.22), (-52.87, 68.71), (-46.04, 60.72), (-45.43, 61.16), (-49.67, 62.0), (-56.15, 72.79), (-52.13, 70.68), (-69.23, 77.47), (-21.97, 70.48), (-37.64, 65.61), (-52.90, 65.42), (-45.24, 60.14), (-53.52, 69.24), (-39.9, 65.9)]
BOXES = [(9, 7, 'heli'), (10, 11, 'heli'), (15, 0, 'heli'), (1, 0, 'boat'), (2, 3, 'boat'), (4, 6, 'boat'), (13, 5, 'boat'), (6, 0, 'boat'), (3, 1, 'boat'), (7, 8, 'boat')]
COASTW = [(-69.6, 76.4), (-66.0, 75.2), (-59.5, 73.6), (-57.0, 71.6), (-55.6, 69.6), (-55.0, 67.4), (-54.2, 65.6), (-52.6, 64.05)]
US_P, EU0, EU1 = (-51.83, 64.137), (-52.15, 64.045), (-51.90, 64.113)
if True: SEA_IN = [(-52.45, 63.99), EU0, (-51.98, 64.085), EU1]


def scene_fx(fr, glow, sid, t, c):
    BL, RD = (60, 130, 245), RED_
    def pt(p, txt, side='r', col=BL, sz=P - 2, a=1.0):
        x, y = scr(*p, c)
        if a > 0 and on_screen(x, y): pin(fr, x, y, txt, sz, side, color=col, alpha=a)
        return x, y
    if sid in ('ring', 'call3'):
        x, y = pt(NUUK, 'NUUK', 't' if V else 'l', AMBER, P, fade_in(t, S('n2') - 0.2, 0.3) if sid == 'ring' else 1); b = pt(BRUX, 'BRUSSELS', 'b', BL, P - 2); pulse(fr, *b, t, AMBER, 110, 3)
        if sid == 'ring':
            q = scr(30.2, 43.9, c)
            for k in range(3):
                r = ((t - S('n1')) * 1.1 + k * 0.28) % 2.2
                if on_screen(*q): cv2.circle(fr, (int(q[0]), int(q[1])), int(r * 90), tuple(int(v * max(0, 1 - r / 2.2)) for v in (255, 140, 115)), 3, cv2.LINE_AA)
            if t < S('n2'): pt((30.2, 43.9), 'KNOCK. KNOCK. KNOCK.', 'l' if not V else 'b', RD, P - 4)
            track(fr, glow, c, NUUK, BRUX, ease((t - S('n2') + 0.2) / 2.0), GOLD, -0.16)
        else: track(fr, glow, c, NUUK, BRUX, ease((t - S('n34')) / 1.0), GREEN if t > W_('n34', 'picks', 0.6) else GOLD, -0.16)
    if sid == 'wash':
        x, y = pt(NUUK, 'NUUK', 'r' if not V else 't', AMBER, P - 2); k = W_('n4', 'Washington', 0.6); pt(BRUX, 'NOBODY', 'b', GREY, P - 6)
        track(fr, glow, c, NUUK, BRUX, 1 - ease((t - S('n4')) / 1.0), (120, 110, 90), -0.16, 2, 0)
        track(fr, glow, c, NUUK, WASH, ease((t - W_('n4', 'dials', 0.35)) / 1.6), GREEN, 0.16); a = pt(WASH, 'WASHINGTON', 'l' if not V else 'b', USC, P, fade_in(t, k, 0.3))
        if t > k: pulse(fr, *a, t, USC, 130, 3)
    if sid == 'occ41':
        pt(COPEN, 'COPENHAGEN · OCCUPIED', 'b', RD, P - 4, fade_in(t, W_('n6', 'Denmark', 0.2), 0.3)); k = fade_in(t, W_('n6', 'envoy', 0.42), 0.3); a = pt(WASH, 'THE ENVOY SIGNS', 'l' if not V else 'b', USC, P - 2, k)
        track(fr, glow, c, WASH, (-45.4, 61.2), ease((t - W_('n6', 'bases', 0.75)) / 1.4), USC, -0.12)
        for i, p in enumerate((NARSAR, KANGER, THULE)): q = fade_in(t, W_('n6', 'bases', 0.75) + 0.4 + 0.25 * i, 0.3); x, y = scr(*p, c); q > 0 and dot(fr, glow, x, y, 8, tuple(int(v * q) for v in GOLD), q)
        if t > W_('n7', 'orders', 0.7): u = ease((t - W_('n7', 'orders', 0.7)) / 1.0); track(fr, glow, c, COPEN, WASH, u, RD, -0.2, 3, 0); u >= 1 and x_mark(fr, *a, 30, RD, 8)
    if sid == 'sledge':
        cst = [(-22.0, 70.6), (-22.6, 72.2), (-20.6, 73.4), (-20.0, 74.4), (-19.3, 75.2), (-18.6, 76.4), (-19.0, 77.2)]; q = [scr(*path_pt(cst, i / 60), c) for i in range(61)]; dashed(fr, q, (170, 200, 225), 2, 8)
        for i in range(4 if not V else 3): u = 0.10 + 0.24 * i + 0.022 * (t - S('n8')); x, y = scr(*path_pt(cst, min(0.98, u)), c); sled(fr, x + (40 if i % 2 else -40), y, 30 if not V else 30, (255, 240, 205), 1 if i % 2 else -1)
        k = fade_in(t, W_('n8', 'secret', 0.88), 0.3); x, y = pt((-18.9, 74.55), 'GERMAN WEATHER STATION', 'r' if not V else 't', RD, P - 2, k)
        if k > 0: pulse(fr, x, y, t, RD, 120, 3)
    if sid == 'gold':
        k = W_('n10', 'no.', 0.75)
        if t > k: x, y = scr(-42.0, 72.0, c); blit(fr, text_spr('NO', 'osw', 260, (255, 255, 255), 700, stroke=8), int(x), int(y), fade_in(t, k, 0.2), 'cm')
    if sid == 'century':
        x, y = pt(THULE, 'THULE AIR BASE', 'b' if V else 'l', USC, P - 2); a = pt(CENTURY, 'CAMP CENTURY', 't', ICE, P, fade_in(t, W_('n11', 'Century', 0.5) - 0.4, 0.3)); track(fr, glow, c, THULE, CENTURY, ease((t - W_('n11', 'dig', 0.3)) / 1.6), (235, 240, 250), -0.10)
        if t > W_('n11', 'reactor', 0.8): pulse(fr, *a, t, (130, 255, 160), 170, 3); cv2.circle(glow, (int(a[0]), int(a[1])), 46, (40, 150, 70), -1, cv2.LINE_AA)
    if sid == 'bomber':
        x, y = pt(THULE, 'THULE AIR BASE', 'r' if not V else 't', USC, P - 2); hit = (-69.35, 76.52); tc = W_('n14', 'crashes', 0.3); u = ease((t - S('n14')) / max(0.8, tc - S('n14'))); a = scr(-70.6, 76.83, c); b = scr(*hit, c)
        px_, py_ = a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u
        if t < tc: plane_icon(fr, glow, px_, py_, math.atan2(b[1] - a[1], b[0] - a[0]), (240, 240, 245), 34)
        else:
            q = t - tc; fire(fr, glow, *b, t, 15); 0 < q < 1.2 and cv2.circle(glow, (int(b[0]), int(b[1])), int(240 * q ** 0.5), tuple(int(v * (1 - q / 1.2)) for v in (255, 170, 80)), -1, cv2.LINE_AA)
            rng = np.random.default_rng(68); k = ease((t - W_('n14', 'open', 0.78)) / 2.0)
            for i in range(int(260 * k)): an = rng.random() * math.tau; r = 120 * rng.random() ** 0.6; cv2.circle(fr, (int(b[0] + r * math.cos(an)), int(b[1] + r * 0.7 * math.sin(an))), 2, (190, 255, 110), -1, cv2.LINE_AA)
            for i in range(4):
                k = fade_in(t, W_('n14', 'four', 0.5) + 0.18 * i, 0.2); an = 0.6 + i * 1.5; X_, Y_ = b[0] + 62 * math.cos(an), b[1] + 46 * math.sin(an); lost = i == 3 and t > W_('n14', 'one', 0.88)
                if k > 0: cv2.circle(fr, (int(X_), int(Y_)), 15, (90, 98, 112) if lost else (255, 214, 60), -1 if not lost else 3, cv2.LINE_AA); lost and blit(fr, text_spr('?', 'osw', 46, (255, 255, 255), 700), int(X_), int(Y_), 1, 'cm')
    if sid == 'jan26':
        x, y = pt(NUUK, 'NUUK', 'l' if not V else 't', AMBER, P - 2); k = fade_in(t, W_('n16', 'military', 0.7), 0.3)
        if k > 0: a = scr(-52.0, 41.0, c) if not V else scr(-50.0, 45.0, c); track(fr, glow, c, (-68.0, 40.0), (-49.0, 61.0), ease((t - W_('n16', 'military', 0.7)) / 1.8), USC, 0.12, 5, 9, 14)
        for i, (p, nm, w, f) in enumerate(((COPEN, 'DENMARK', 'Denmark', .05), (PARIS, 'FRANCE', 'France', .3), ((13.4, 52.5), 'GERMANY', 'Germany', .4), ((18.07, 59.33), 'SWEDEN', 'Sweden', .5))):
            q = W_('n17', w, f); u = ease((t - q) / 2.2)
            if t > q: a = scr(*p, c); on_screen(*a) and pin(fr, *a, nm, P - 6, 'r' if not V else ('b' if i in (1, 2) else 't'), color=BL, alpha=fade_in(t, q, 0.3)); h_ = track(fr, glow, c, p, (-50.6 + i * 0.4, 64.6 + 0.5 * i), u, EUC, -0.10 - 0.03 * i, 2, 0); u < 1 and plane_icon(fr, glow, *h_, math.pi + 0.35, (200, 225, 255), 18)
    if sid == 'runways':
        for i, (p, nm) in enumerate(((KANGER, 'KANGERLUSSUAQ'), (NUUK, 'NUUK'))):
            x, y = pt(p, nm, 'r' if not V else 'b', AMBER, P); k = fade_in(t, W_('n18', 'Explosives', 0.45) + 0.4 * i, 0.3); an = -0.35 + 0.8 * i; L = 74
            a, b = (int(x - L * math.cos(an)), int(y - 50 - L * math.sin(an))), (int(x + L * math.cos(an)), int(y - 50 + L * math.sin(an))); cv2.line(fr, a, b, (70, 78, 92), 22, cv2.LINE_AA); dashed(fr, [(a[0] + (b[0] - a[0]) * s / 20, a[1] + (b[1] - a[1]) * s / 20) for s in range(21)], (235, 235, 235), 2, 8)
            if k > 0:
                for s in (0.2, 0.5, 0.8): X_, Y_ = a[0] + (b[0] - a[0]) * s, a[1] + (b[1] - a[1]) * s; cv2.circle(fr, (int(X_), int(Y_)), 10, tuple(int(v * k) for v in RD), -1, cv2.LINE_AA); int(t * 3) % 2 and cv2.circle(glow, (int(X_), int(Y_)), 22, (150, 30, 20), -1, cv2.LINE_AA)
    if sid == 'deal26':
        for i, (p, nm, s_) in enumerate(((THULE, 'PITUFFIK', 'r' if not V else 'b'), (MESTER, 'MESTERSVIG', 'l'), (NARSAR, 'NARSARSUAQ', 'r' if not V else 'b'))):
            q = W_('n20', 'bases', 0.68) - 0.5 + 0.35 * i; x, y = pt(p, nm, s_, USC, P - 2, fade_in(t, q, 0.3)); t > q and pulse(fr, x, y, t, USC, 90, 2)
    if sid == 'vote':
        k0 = S('n25')
        for i, p in enumerate(SETTL): x, y = scr(*p, c); dot(fr, glow, x, y, 6, GOLD if t < W_('n26', 'Yes', .05) else (255, 255, 255), 0.8)
        if t >= k0 - 0.2 and t < S('n26') + 0.5:
            for i, (a, b, kd) in enumerate(BOXES):
                ts = W_('n25', 'helicopter' if kd == 'heli' else 'boat', 0.3 if kd == 'heli' else 0.4) - 0.3 + 0.1 * i; u = ease((t - ts) / 5.0)
                if t > ts: h_ = track(fr, glow, c, SETTL[a], SETTL[b], u, EUC if kd == 'heli' else (150, 235, 190), 0.12, 2, 5, 7)
            ts = W_('n25', 'dog', 0.5); u = 0.62 * ease((t - ts) / 5.0); 
            if t > ts: x, y = scr(-38.0 - 11 * u, 72.5 - 3.0 * u, c); sled(fr, x, y, 30, (30, 36, 50), -1)
        if t > S('n26'): x, y = scr(*NUUK, c); pulse(fr, x, y, t, (255, 255, 255), 130, 3); pt(NUUK, 'NUUK', 'l' if not V else 'b', RD, P)
    if sid == 'party':
        x, y = scr(*NUUK, c); rng = np.random.default_rng(57); k = 1.0
        for i in range(520): an = rng.random() * math.tau; r = 26 + 130 * rng.random() ** 0.7; cv2.circle(fr, (int(x + r * math.cos(an) + 4 * math.sin(t * 5 + i)), int(y + r * .7 * math.sin(an) + 4 * math.cos(t * 6 + i))), 2, (255, 196, 130) if i % 3 else (255, 255, 255), -1, cv2.LINE_AA)
        k = fade_in(t, W_('n27', 'Aviaja', 0.15), 0.3); pt((NUUK[0] - 0.012, NUUK[1]), 'AVIAJA · 36', 'l' if not V else 't', EUC, P, k); k = fade_in(t, W_('n27', 'Malik', 0.6), 0.3); pt((NUUK[0] + 0.014, NUUK[1] - 0.002), 'MALIK', 'r' if not V else 'b', USC, P, k)
    if sid == 'offer':
        u = ease((t - S('n29')) / 6); rng = np.random.default_rng(1)
        for i, p in enumerate(SETTL): x, y = scr(*p, c); dot(fr, glow, x, y, 7, GOLD, 0.9); pulse(fr, x, y, t + i * 0.3, GOLD, 44, 1)
    if sid == 'south':
        u = 0.04 + 0.93 * ease((t - S('n33') - 0.6) / max(3, S('ch7') - S('n33') - 1.2)); q = [scr(*path_pt(COASTW, u * s / 60), c) for s in range(61)]; dashed(fr, q, USC, 3, 9); x, y = q[-1]; shipicon(fr, x, y, 34 if not V else 30, (255, 225, 205)); pulse(fr, x, y, t, USC, 110); pt(THULE, 'AMERICAN BASE', 'r' if not V else 'b', USC, P - 4); pt(NUUK, 'NUUK', 'r', AMBER, P)
    if sid in ('council',):
        for p in CAP.values(): x, y = scr(*p, c); dot(fr, glow, x, y, 5, (190, 215, 255), 0.7)
    if sid == 'three':
        rt_ = [(8.0, 55.3), (3.0, 58.0), (-8.0, 61.0), (-25.0, 60.5), (-40.0, 58.6), (-50.0, 61.5), (-52.6, 63.9)]; u = 0.05 + 0.55 * ease((t - W_('n37', 'three', 0.5)) / max(3, S('n39') - W_('n37', 'three', 0.5)))
        q = [scr(*path_pt(rt_, u * s / 60), c) for s in range(61)]
        if t > W_('n37', 'three', 0.5):
            dashed(fr, q, EUC, 3, 9)
            for i in range(3): x, y = scr(*path_pt(rt_, max(0, u - 0.05 * i)), c); shipicon(fr, x, y, 26 if V else 24, (200, 222, 255), -1); cv2.circle(glow, (int(x), int(y)), 18, (40, 80, 170), -1, cv2.LINE_AA)
        x, y = scr(31.0, 43.6, c); on_screen(x, y) and pin(fr, x, y, 'THE REST OF THE FLEET', P - 6, 'b' if V else 'l', color=BL, alpha=fade_in(t, W_('n37', 'Black', 0.3), 0.3) * (1 - fade_in(t, S('n38'), 0.3)))
        pt(NUUK, 'NUUK', 't' if V else 'l', AMBER, P - 2)
        if t > S('n38'): [pt(p, n_, s_, GREEN, P - 6, fade_in(t, W_('n38', w, f), 0.3)) for p, n_, s_, w, f in ((COPEN, 'FUEL', 'r' if not V else 'b', 'fuel', .6), ((-6.8, 62.0), 'HARBOURS', 'b', 'harbours', .72), ((-30.0, 60.5), 'ICE MAPS', 'b', 'maps', .9))]
    if sid in ('flowers', 'moscow2'):
        x, y = pt(MOSCOW, 'MOSCOW', 'b', RD, P); pulse(fr, x, y, t, RD, 130, 3)
        if sid == 'flowers':
            track(fr, glow, c, MOSCOW, NUUK, ease((t - W_('n39', 'flowers', 0.9) + 0.4) / 2.0), (255, 150, 190), 0.16, 3, 9)
            if t > S('n40'):
                q = scr(30.8, 43.6, c); on_screen(*q) and pin(fr, *q, 'LOOK HERE', P - 2, 'b', color=RD, alpha=fade_in(t, W_('n40', 'Look', 0.6), 0.3)); g = scr(-42.0, 70.0, c); on_screen(*g) and pin(fr, *g, 'NOT AT THE ICE', P - 2, 'b' if not V else 't', color=ICE, alpha=fade_in(t, W_('n40', 'not', 0.8), 0.3))
                for kt in KNOCK:
                    if 0 <= t - kt < 2.0: cv2.circle(fr, (int(q[0]), int(q[1])), int(300 * (t - kt) / 2), tuple(int(v * (1 - (t - kt) / 2)) for v in (255, 140, 115)), 5, cv2.LINE_AA)
        else:
            a, b = scr(*WASH, c), scr(*BRUX, c); on_screen(*a, 200) and pt(WASH, 'AMERICA', 'b' if V else 'r', USC, P - 2); pt(BRUX, 'EUROPE', 'b', BL, P - 2); m = pt(NUUK, 'NUUK', 't', AMBER, P - 4); dashed(fr, [tuple(q) for q in bez(m, a, 0.14, 60)[::2]], USC, 3, 9); dashed(fr, [tuple(q) for q in bez(m, b, -0.14, 60)[::2]], EUC, 3, 9)
    if sid in ('dusk', 'block', 'berg'):
        x, y = pt(NUUK, 'NUUK', 'r' if not V else 't', AMBER, P)
        if sid in ('block', 'berg'):
            a = scr(*US_P, c); shipicon(fr, *a, 26, (255, 205, 170)); cv2.circle(glow, (int(a[0]), int(a[1])), 26, (120, 60, 24), -1, cv2.LINE_AA)
            u = 0.10 + 0.62 * ease((t - W_('n42', 'comes', 0.38)) / max(4, S('ch9') * 0 + E('it1') - W_('n42', 'comes', 0.38))) if sid == 'block' else 1.0
            b = scr(*path_pt(SEA_IN, u), c); k = fade_in(t, W_('n42', 'Ventotene', 0.30), 0.3) if sid == 'block' else 1
            pin(fr, a[0], a[1] + 14, 'AMERICAN DESTROYER' if sid == 'block' else 'MALIK', P - 6, 'r' if not V else 'b', color=USC, alpha=1)
            if k > 0:
                q = [scr(*path_pt(SEA_IN, u * s / 50), c) for s in range(51)]; dashed(fr, q, tuple(int(v * k) for v in EUC), 2, 8); shipicon(fr, *b, 26, tuple(int(v * k) for v in (200, 222, 255))); cv2.circle(glow, (int(b[0]), int(b[1])), 26, tuple(int(v * k) for v in (30, 64, 140)), -1, cv2.LINE_AA); pin(fr, b[0], b[1] + 14, 'VENTOTENE' if sid == 'block' else 'AVIAJA', P - 6, 'l' if not V else 'b', color=EUC, alpha=k)
            if sid == 'berg':
                rng = np.random.default_rng(1); g = scr(-51.95, 64.20, c); s_ = 60; q = np.array([(-0.9, 0.4), (-0.7, -0.3), (-0.3, -0.5), (-0.1, -1.1), (0.2, -0.8), (0.5, -0.95), (0.7, -0.2), (0.95, 0.4)]) * s_ + g; q = [tuple(p) for p in np.concatenate([np.linspace(q[i], q[(i + 1) % 8], 12, endpoint=False) for i in range(8)])]; k = 0.55 + 0.45 * math.sin(t * 3); dashed(fr, q, tuple(int(v * k) for v in ICE), 3, 7); pin(fr, g[0], g[1] + 26, 'DOES NOT EXIST', P - 4, 'b', color=ICE, alpha=fade_in(t, W_('n54', 'iceberg', 0.4), 0.3))
    if sid == 'west':
        x, y = pt(LUXB, 'LUXEMBOURG · KEY ROOM', 'l' if not V else 'b', RD, P); pulse(fr, x, y, t, RD, 130, 3)
    if sid == 'last':
        u = ease((t - S('n61') - 0.4) / max(4, E('n61') - S('n61')))
        for i, (a, b, cv_) in enumerate((((-52.6, 63.9), (-73, 14), .10), ((-20, 58), (-60, 12), .08), ((-10, 45), (-55, 12), .06), ((2, 57), (-50, 10), .10), ((-60, 38), (-74, 14), .06), ((-30, 40), (-65, 11), .05), ((-9, 36), (-45, 9), .04))):
            h_ = track(fr, glow, c, a, b, u * (0.8 + 0.03 * i), USC, cv_, 2, 0); on_screen(*h_) and shipicon(fr, *h_, 20 if V else 18, (255, 220, 195), -1)
        pt(BRUX, 'BRUSSELS: "WE WON"', 'b', BL, P - 4, fade_in(t, W_('n61', 'won', 0.2), 0.3) * (1 - fade_in(t, W_('n61', 'Nobody', 0.35), 0.3)))
    if sid == 'poll':
        x, y = scr(*NUUK, c); pt(NUUK, 'NUUK', 'l' if not V else 'b', AMBER, P)


def _fed_sprite(w=480, h=300):
    im = np.zeros((h, w, 4), np.uint8); im[:] = (24, 52, 140, 255)
    cx, cy, R = w / 2, h / 2, h * 0.34
    for k in range(20):
        a = math.tau * k / 20 - math.pi / 2; x, y = cx + R * math.cos(a), cy + R * math.sin(a); q = []
        for j in range(10): r = (h * 0.045) * (1 if j % 2 == 0 else 0.42); b = -math.pi / 2 + j * math.pi / 5; q.append((x + r * math.cos(b), y + r * math.sin(b)))
        cv2.fillPoly(im, [np.round(q).astype(np.int32)], (255, 214, 70, 255), cv2.LINE_AA)
    return im

def paper(fr, t, title, sub, items, marks, t0, t1, stamp=None, stamp_t=1e9):
    if t < t0 or t > t1 + 0.4: return
    a = fade_in(t, t0, 0.5) * (1 - fade_in(t, t1, 0.4))
    n = len(items); step = 108 if V else 100
    w, h = (960, 200 + step * n) if V else (860, 190 + step * n)
    x, y = ((W - w) // 2 if V else 80), (510 if V else 206)
    rect(fr, x + 14, y + 14, x + w + 14, y + h + 14, (0, 0, 0), 0.5 * a); rect(fr, x, y, x + w, y + h, (236, 232, 222), a)
    ink, grey = (30, 30, 34), (90, 90, 96)
    blit(fr, text_spr(title, 'osw', 48, ink, 700), x + 50, y + 34, a); blit(fr, text_spr(sub, 'mono', 20, grey, 500), x + 52, y + 104, a)
    for i, it in enumerate(items):
        k = fade_in(t, marks[i], 0.3)
        for j, ln in enumerate(wrap(it, 'mont', 32, w - 110)[:2]): blit(fr, text_spr(ln, 'mont', 32, ink, 800), x + 56, y + 162 + i * step + j * 40, a * k)
    if t >= stamp_t and stamp:
        s_ = Image.new('RGBA', (620, 190), (0, 0, 0, 0)); d = ImageDraw.Draw(s_)
        d.rectangle([12, 12, 608, 178], outline=(200, 25, 25, 255), width=10); d.text((310, 92), stamp, font=font('osw', 84, 700), fill=(200, 25, 25, 255), anchor='mm')
        blit(fr, np.array(s_.rotate(9, expand=True, resample=Image.BICUBIC)), x + w - 330, y + h + 24, a * fade_in(t, stamp_t, 0.2), 'cm')

def calllog(fr, t, t0, t1, rows):
    a = _win(t, t0, t1)
    if a <= 0: return
    w, rh = (1000, 104) if V else (720, 96); h = 84 + rh * max(1, sum(1 for r in rows if t >= r[0])); x, y = (40, 500) if V else (W - w - 40, 206)
    rect(fr, x, y, x + w, y + h, (10, 14, 24), 0.93 * a); rect(fr, x, y, x + w, y + 5, GREEN, a)
    blit(fr, text_spr('EUROPE · ONE PHONE NUMBER', 'osw', 34, (255, 255, 255), 600, track=1), x + 24, y + 18, a); blit(fr, text_spr('SIMULATED', 'mono', 16, (150, 158, 172), 500), x + w - 22, y + 30, a, 'rt')
    for i, (ta, tm, who, note, col) in enumerate(rows):
        k = fade_in(t, ta, 0.3) * a; yy = y + 80 + i * rh
        if k <= 0: continue
        rg = t < ta + 1.4 and int(t * 6) % 2 == 0
        rect(fr, x + 14, yy, x + w - 14, yy + rh - 10, col, (0.34 if rg else 0.14) * k); cv2.circle(fr, (int(x + 52), int(yy + (rh - 10) / 2)), 18, col, -1, cv2.LINE_AA)
        blit(fr, text_spr(who, 'osw', 36, (255, 255, 255), 600), x + 90, yy + 4, k); blit(fr, text_spr(note, 'mono', 20, (205, 210, 220), 500), x + 90, yy + 52, k); blit(fr, text_spr(tm, 'osw', 36, col, 600), x + w - 34, yy + 20, k, 'rt')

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

def counter(fr, t, a, title, val, tot, note, col):
    if a <= 0: return
    w, h = (1000, 300) if V else (700, 280); x, y = panel(fr, w, h, a, col, title, 'SIMULATED')
    blit(fr, text_spr(f'{val:,}', 'osw', 130, (255, 255, 255), 700), x + 26, y + 62, a); blit(fr, text_spr(f'/ {tot:,}', 'osw', 60, (150, 158, 172), 600), x + 46 + text_spr(f'{val:,}', 'osw', 130, (255, 255, 255), 700).shape[1], y + 128, a)
    rect(fr, x + 26, y + h - 58, x + w - 26, y + h - 40, (46, 52, 66), a); rect(fr, x + 26, y + h - 58, x + 26 + (w - 52) * val / max(1, tot), y + h - 40, col, a); blit(fr, text_spr(note, 'mono', 18, (190, 196, 206), 500), x + 26, y + h - 32, a)

KEYS3 = [('KEY 1', 'LENA', 'A SOLDIER'), ('KEY 2', 'THE JUDGE', 'NAPLES'), ('KEY 3', 'RŪTA', 'A CIVILIAN')]
if not os.path.exists(os.path.join(HERE, 'assets/flags/fed.png')): Image.fromarray(_fed_sprite()[:, :, :3]).save(os.path.join(HERE, 'assets/flags/fed.png'))


# ------------------------------------------------------------------ overlays of episode 12
def polldots(fr, t, a):
    """100 people: 85 no, 6 yes, 9 unsure (Verian, January 2025)"""
    if a <= 0: return
    w, h = (1000, 640) if V else (820, 600); x, y = panel(fr, w, h, a, GREEN, 'JOIN THE UNITED STATES?', 'REAL · JAN 2025'); n = 100 * ease((t - W_('n21', 'eighty-five', 0.55) + 0.8) / 1.8); st = (w - 60) / 20
    for i in range(100):
        col = (90, 205, 130) if i < 85 else ((150, 158, 172) if i < 94 else USC); col = col if i < n else (44, 50, 64)
        X, Y = int(x + 30 + (i % 20 + .5) * st), int(y + 120 + (i // 20) * st * 1.25); cv2.circle(fr, (X, Y), int(st * .20), tuple(int(v * a) for v in col), -1, cv2.LINE_AA); cv2.ellipse(fr, (X, int(Y + st * .55)), (int(st * .30), int(st * .34)), 0, 180, 360, tuple(int(v * a) for v in col), -1, cv2.LINE_AA)
    yy = y + h - (170 if V else 158)
    for i, (n_, l_, c_) in enumerate((('85%', 'NO', (120, 230, 155)), ('9%', 'NOT SURE', (190, 196, 206)), ('6%', 'YES', USC))): X = x + 30 + i * (w - 60) / 3; blit(fr, text_spr(n_, 'osw', 88 if i == 0 else 66, c_, 700), X, yy + (0 if i == 0 else 20), a); blit(fr, text_spr(l_, 'mono', 24, (215, 220, 228), 500), X, yy + 116, a)


def stadium(fr, t, a, u):
    if a <= 0: return
    cx, cy = (W // 2, 880) if V else (int(W * 0.66), 560); rx, ry = (470, 330) if V else (520, 300); ov = fr.copy(); cv2.ellipse(ov, (cx, cy), (rx + 26, ry + 26), 0, 0, 360, (26, 32, 44), -1, cv2.LINE_AA); cv2.ellipse(ov, (cx, cy), (int(rx * .52), int(ry * .46)), 0, 0, 360, (30, 40, 40), -1, cv2.LINE_AA)
    pw, ph = int(rx * .40), int(ry * .30); cv2.rectangle(ov, (cx - pw, cy - ph), (cx + pw, cy + ph), (42, 120, 66), -1); cv2.rectangle(ov, (cx - pw, cy - ph), (cx + pw, cy + ph), (215, 230, 215), 2, cv2.LINE_AA); cv2.line(ov, (cx, cy - ph), (cx, cy + ph), (215, 230, 215), 2); cv2.circle(ov, (cx, cy), int(ph * .4), (215, 230, 215), 2, cv2.LINE_AA)
    rng = np.random.default_rng(57); N_ = 2850; k = 0
    for ring_ in range(17):
        f = 0.56 + 0.44 * ring_ / 16; m = int(N_ * f / 13.3)
        for i in range(m):
            if (k * 0.618) % 1 < u: an = math.tau * i / m; q = 0.6 + 0.4 * math.sin(t * 4 - an * 3); col = [(225, 70, 62), (240, 240, 244), (225, 70, 62), (120, 170, 235)][k % 4]; cv2.circle(ov, (int(cx + rx * f * math.cos(an)), int(cy + ry * f * math.sin(an) - 3 * q)), 3, tuple(int(v * (.6 + .4 * q)) for v in col), -1, cv2.LINE_AA)
            k += 1
    cv2.addWeighted(ov, a, fr, 1 - a, 0, fr)
    blit(fr, text_spr(f'{int(57000 * min(1, u)):,}', 'osw', 130, (255, 255, 255), 700, stroke=4), cx, cy - ry - (190 if V else 200), a, 'ct')


def tally21(fr, t, a):
    if a <= 0: return
    w, h = (1000, 330) if V else (760, 300); x, y = panel(fr, w, h, a, VBLUE, 'SEND THE SHIPS?', '21 MEMBERS · SIMULATED'); y_, n_ = (int(sum(t >= T0 + 0.07 * i for i in range(m))) for T0, m in ((T_YES, 11), (T_NO, 10)))
    for j, (v, l_, c_) in enumerate(((y_, 'YES', (110, 225, 145)), (n_, 'NO', (255, 96, 76)))): X = x + w * (0.27 + 0.46 * j); blit(fr, text_spr(str(v), 'osw', 150, c_, 700), X, y + 62, a, 'ct'); blit(fr, text_spr(l_, 'osw', 38, (255, 255, 255), 600), X, y + h - 62, a, 'ct')


def enemybox(fr, t, a):
    if a <= 0: return
    w, h = (1000, 430) if V else (820, 400); x, y = panel(fr, w, h, a, RED_, 'KEY ROOM COMPUTER', 'SIMULATED', None if not V else 660)
    blit(fr, text_spr('CONFIRM TARGET COUNTRY', 'mono', 32, (215, 222, 234), 500), x + 30, y + 92, a); rect(fr, x + 30, y + 146, x + w - 30, y + 226, (24, 32, 48), a); cv2.rectangle(fr, (int(x + 30), int(y + 146)), (int(x + w - 30), int(y + 226)), (120, 140, 175), 2, cv2.LINE_AA)
    if int(t * 2.2) % 2 == 0: rect(fr, x + 48, y + 160, x + 54, y + 212, (255, 255, 255), a)
    k = fade_in(t, W_('n46', 'list', 0.4), 0.3); blit(fr, text_spr('LIST:  1. RUSSIA', 'mono', 32, (255, 214, 120), 500), x + 30, y + 252, a * k); k = fade_in(t, W_('n46', 'America', 0.55), 0.3); blit(fr, text_spr('AMERICA: NOT ON THE LIST', 'mono', 32, (255, 110, 90), 500), x + 30, y + 308, a * k)


def msgcard(fr, t, a):
    if a <= 0: return
    w, h = (1000, 470) if V else (860, 400); x, y = panel(fr, w, h, a, AMBER, 'URGENT MESSAGE', 'SIMULATED', None if not V else 500); T0 = S('n58') + 1.6
    rows = [(T0, 'TO: ALL SHIPS, ATLANTIC', (190, 196, 206)), (T0 + 1.0, 'LEAVE YOUR POSITION TONIGHT', (255, 255, 255)), (T0 + 2.0, 'FULL SPEED. NO EXCEPTIONS.', (255, 255, 255)), (W_('n59', 'other', 0.5), 'NEW AREA: ' + '\u2588' * 6, (255, 110, 90))]
    for i, (ta, tx, col) in enumerate(rows): n = int(len(tx) * min(1, max(0, (t - ta) / 0.6))); blit(fr, text_spr(tx[:n] or ' ', 'mono', 38 if V else 33, col, 500), x + 30, y + 104 + i * (80 if V else 68), a)


N26 = 'REAL'
NOTE_41 = [(S('n7') + 0.8, 'HISTORY · REAL', '12 APR 1941', 'Copenhagen: the deal is void', 'The envoy is called home. He says his government acts under German pressure.', RED_)]
NOTE_SL = [(S('n8') + 1.6, 'HISTORY · REAL', '1941 – 1945', 'The sledge patrol', 'First 15 men: 10 Danes, 4 Greenlanders and 1 Norwegian.', GREEN), (S('n9') + 0.5, 'HISTORY · REAL', 'MARCH 1943', 'A gunfight in the dark', 'One man of the patrol, Eli Knudsen, is killed.', RED_)]
NOTE_68 = [(S('n14') + 5.0, 'HISTORY · REAL', '21 JAN 1968', 'B-52 crash near Thule', 'Six of seven crew survived. Denmark had banned nuclear weapons on its soil.', RED_)]
NOTE_26 = [(S('n16') + 3.6, 'REAL', 'JAN 2026', 'White House', 'All options are being discussed, including the military.', USC), (S('n17') + 4.4, 'REAL', 'JAN 2026', 'Operation Arctic Endurance', 'Small teams from about ten European countries join the Danes.', EUC)]
NOTE_DR = [(S('n18') + 1.0, 'REAL', '20 MAR 2026', 'Danish broadcaster DR', 'Soldiers brought explosives for the runways, and blood supplies.', RED_)]
NOTE_DEAL = [(W_('n20', 'September', 0.4), 'REAL', '22 SEP 2026', 'Signed in New York', 'Two new US defence areas. Denmark\'s parliament votes 109 to 0.', AMBER)]
POLL = [('1', 'AMERICA', 'One million dollars each', USC), ('2', 'EUROPE', 'Three ships and one vote', EUC), ('3', 'NOBODY BUT GREENLAND', 'Fifty-seven thousand people', (110, 220, 140))]


def overlays(fr, t, sid, c):
    global RADIO_TAG
    wall = any(S(ids[0]) - 0.35 <= t <= E(ids[-1]) + 0.35 for ids in GRIDS.values()); yb = 540 if V else 330; ya = 560 if V else 190; NEVER, DONE = 1e9, -1e9
    bt = lambda l1, l2, t0, t1, y=None: big_title(fr, l1, l2, _win(t, t0, t1), y or yb)
    ns = lambda items, t1: notif_stack(fr, t, items if not PART else [(max(i[0], PARTS[PART][0] + 2.4),) + i[1:] for i in items], t1)
    if sid == 'open':
        dist_tag(fr, t, _win(t, W_('c0a', 'warships', 0.55), S('title') - 0.05), dist(t), None, 'AND CLOSING')
    if sid == 'ring':
        T0 = S('n2') + 0.2; n = int(np.clip((t - T0) / max(1, W_('n3', 'nineteen', 0.12) + 0.4 - T0) * 19, 0, 19)); calllog(fr, t, T0, S('n4') - 0.05, [(T0, '23:40', 'GREENLAND', f'RINGING · {n} TIMES' if t < W_('n3', 'officer', 0.45) else 'MISSED CALL', AMBER)])
        if not V: bt('19 RINGS', 'NOBODY ANSWERS', W_('n3', 'nineteen', 0.12), S('n4') - 0.05)
    if sid == 'wash': bt('1 RING', 'WASHINGTON ANSWERS', W_('n4', 'answers', 0.8), S('us1') + 0.6); bt('ONE', 'MISSED CALL', S('n5') + 0.1, W_('n5', 'But', 0.5) - 0.1); bt('A VERY', 'OLD WISH', W_('n5', 'wanted', 0.62), S('ch2') - 0.05)
    if sid == 'occ41':
        bt('APRIL 1941', 'A DEAL WITHOUT PERMISSION' if not V else 'WITHOUT PERMISSION', W_('n6', 'envoy', 0.42), S('n7') - 0.05); ns(NOTE_41, S('n8') - 0.2)
    if sid == 'sledge':
        if not V: bt('15 MEN', '700 MILES OF COAST', W_('n8', 'fifteen', 0.3), S('n9') - 0.05); bt('ONE KILLED', 'ONE PRISONER', S('n9') + 0.3, S('n10') - 0.05)
        else: bt('15 MEN', '700 MILES OF COAST', W_('n8', 'fifteen', 0.3), W_('n8', 'secret', 0.85)); bt('ONE KILLED', 'ONE PRISONER', S('n9') + 0.3, S('n10') - 0.05)
        if not V: ns(NOTE_SL, S('n10') - 0.2)
    if sid == 'gold': bt('1946', 'WASHINGTON WANTS TO BUY' if not V else 'AN OFFER TO BUY', S('n10') + 0.5, W_('n10', 'hundred', 0.5) - 0.1); bt('$100,000,000', 'IN GOLD', W_('n10', 'hundred', 0.5), W_('n10', 'no.', 0.75) if V else S('ch3') - 0.05)
    if sid == 'century': bt('CAMP CENTURY', 'A TOWN UNDER THE ICE' if not V else 'UNDER THE ICE', W_('n11', 'Century', 0.5) - 0.3, W_('n11', 'reactor', 0.8)); bt('A REACTOR', '"FOR SCIENCE"', W_('n11', 'reactor', 0.8) + 0.1, S('n12') - 0.05)
    if sid == 'iceworm':
        y_ = 470 if V else 130
        bt('600 MISSILES', 'PROJECT ICEWORM', W_('n12', 'Iceworm', 0.35), S('n13') - 0.05, y_); bt('ICE MOVES', '1962: THE PLAN IS DROPPED' if not V else 'PLAN DROPPED, 1962', W_('n13', 'moves', 0.3), W_('n13', 'papers', 0.55), y_); bt('NOBODY', 'TOLD DENMARK', W_('n13', 'nobody', 0.85), S('n14') - 0.05, y_)
    if sid == 'bomber':
        bt('21 JANUARY 1968', '4 HYDROGEN BOMBS', W_('n14', 'four', 0.5) - 0.3, W_('n14', 'open', 0.78) - 0.2); bt('ONE PIECE', 'NEVER FOUND', W_('n14', 'one', 0.88), S('n15') - 0.05)
        if not V: ns(NOTE_68, S('n15') - 0.2)
    if sid == 'white': bt('REMEMBER', 'THE ICE', S('n15') + 0.15, S('ch4') - 0.05)
    if sid == 'jan26': bt('JANUARY 2026', 'THIS IS REAL', S('n16') + 0.4, S('n17') - 0.05); ns(NOTE_26 if not V else NOTE_26[1:], S('n18') - 0.2)
    if sid == 'runways': bt('EXPLOSIVES', 'AND BLOOD', W_('n18', 'Explosives', 0.45), S('n19') - 0.05, 880 if V else None); bt('ALLY', 'AGAINST ALLY', S('n19') + 0.5, S('n20') - 0.05, 880 if V else None); (not V) and ns(NOTE_DR, S('n20') - 0.2)
    if sid == 'deal26':
        bt('21 JANUARY', 'NO FORCE', S('n20') + 0.4, W_('n20', 'September', 0.4) - 0.05); bt('A DEAL', 'NO END DATE', W_('n20', 'September', 0.4) + 0.1, S('n21') - 0.05); (not V) and ns(NOTE_DEAL, S('n21') - 0.2)
    if sid == 'poll26': polldots(fr, t, _win(t, S('n21') + 0.8, S('n22') - 0.02)); bt('THIS CHAPTER', 'IS NOT INVENTED', S('n22') + 0.4, S('ch5') - 0.05)
    if sid == 'stadium': stadium(fr, t, _win(t, W_('n23', 'Fifty-seven', 0.5) - 0.3, S('n24') - 0.02), ease((t - W_('n23', 'Fifty-seven', 0.5) + 0.3) / 3.0)); bt('1 DECEMBER 2035', 'GREENLAND VOTES', S('n23') + 0.8, W_('n23', 'Fifty-seven', 0.5) - 0.4)
    if sid == 'vote':
        bt('1982', '53% VOTE TO LEAVE' if not V else '53%: LEAVE', W_('n24', 'nineteen' if False else '1982', 0.35), S('n25') - 0.05); bt('2 DAYS LATE', 'STORM. POLAR BEAR.', W_('n25', 'late', 0.6), S('n26') - 0.05)
        counter(fr, t, _win(t, S('n26') - 0.05, S('tv1a') - 0.4), 'INDEPENDENCE · YES', int(61 * ease((t - S('n26') + 0.2) / 1.8)), 100, 'PERCENT OF THE VOTE', (225, 70, 62))
    if sid == 'party':
        k = _win(t, S('n28') - 0.05, S('ch6') - 0.05); bt('ONE NIGHT', 'OF AGREEMENT', S('n28') + 0.1, S('ch6') - 0.05, None if not V else 600)
    if sid == 'offer':
        bt('$1,000,000', 'FOR EVERY PERSON', W_('n29', 'One', 0.4), S('n31') - 0.2)
        paper(fr, t, 'THE OFFER', 'LAST PAGE · SIMULATED', ['The defence of the island', 'The harbours', 'Everything under the ice'], [W_('n31', 'defence', 0.45), W_('n31', 'harbours', 0.55), W_('n31', 'everything', 0.65)], max(S('n31') + 0.1, (PARTS[PART][0] + 2.4) if PART else 0), S('n32') - 0.35, '99 YEARS', W_('n31', 'ninety-nine', 0.85))
    if sid == 'south': bt('AN AMERICAN', 'WARSHIP', W_('n33', 'destroyer', 0.35), W_('n33', 'Nobody', 0.75) - 0.1); bt('NOBODY', 'ASKED FOR IT', W_('n33', 'Nobody', 0.75), S('ch7') - 0.05)
    if sid == 'call3': calllog(fr, t, S('n34') + 0.2, S('n35') - 0.05, [(S('n34') + 0.2, '09:12', 'GREENLAND', 'RINGING' if t < W_('n34', 'picks', 0.55) else 'ANSWERED · HALF A RING', AMBER if t < W_('n34', 'picks', 0.55) else GREEN)])
    if sid == 'council': tally21(fr, t, _win(t, W_('n35', 'Twenty-one', 0.8), S('n37') - 0.05)); bt('57,000 PEOPLE', 'OR THE STRONGEST ALLY' if not V else 'OR ONE OLD ALLY', W_('n35', 'smallest', 0.3), W_('n35', 'Twenty-one', 0.8) - 0.1)
    if sid == 'three': bt('3 SHIPS', 'THAT IS ALL', W_('n37', 'three', 0.6), S('n38') - 0.05); bt('DENMARK HELPS', 'FROM OUTSIDE', S('n38') + 0.4, S('n39') - 0.05)
    if sid == 'flowers': bt('MOSCOW', 'SENDS FLOWERS', W_('n39', 'flowers', 0.9) - 0.5, S('ru1') - 0.3); bt('3 KNOCKS', 'A TRICK', W_('n40', 'three', 0.35), W_('n40', 'Look', 0.6) + (99 if not V else 0) if W_('n40', 'Look', 0.6) + 99 < S('ch8') else S('ch8') - 0.05)
    if sid == 'dusk': bt('4 HOURS OF SUN', 'THEN NIGHT', W_('n41', 'four', 0.4), S('n42') - 0.05)
    if sid == 'closing':
        dist_tag(fr, t, _win(t, S('n43') - 0.05, S('n45') - 0.05), dist(t), 560 if V else 180); 
        if t < S('n44'): bt('DO NOT SHOOT FIRST' if not V else 'DO NOT SHOOT', 'DO NOT TURN FIRST', W_('n43', 'shoot', 0.6) - 0.3, S('n44') - 0.05, 880 if V else 380)
        else: bt('RADAR LOCK' if t < W_('n44', 'Three', 0.55) else 'BOTH SHIPS', 'ON THE EUROPEANS' if t < W_('n44', 'Three', 0.55) else 'LOCKED ON', W_('n44', 'locks', 0.3), S('n45') - 0.05, 880 if V else 380)
    if sid == 'west': keyroom(fr, t, _win(t, S('n45') + 0.6, S('n46') - 0.02), (NEVER,) * 3, (DONE,) * 3, None, locks=True); enemybox(fr, t, _win(t, S('n46') + 0.1, S('n47') - 0.35)); (not V) and bt('THE ROOM', 'LOOKS WEST', W_('n45', 'first', 0.7), S('n46') - 0.05)
    if sid == 'count4': dist_tag(fr, t, _win(t, S('n47') - 0.1, S('ch9') - 0.05), dist(t))
    if sid == 'voice': dist_tag(fr, t, _win(t, S('n48') + 0.1, S('n49') + 1.0), dist(t)); bt('ONE LANGUAGE', 'TWO WARSHIPS', W_('n49', 'Greenlandic', 0.35), S('av2') - 0.3)
    if sid == 'lie':
        dist_tag(fr, t, _win(t, S('n50') - 0.1, T_ICE - 0.05) + _win(t, S('n53') - 0.1, S('n54') - 0.05), dist(t)); bt('"BIG ICE"', '"STOP THE ENGINES"', T_ICE, S('n52') - 0.05, None if V else 170); bt('RADAR: NOTHING', 'BUT WHO TAKES THE RISK?' if not V else 'WHO TAKES THE RISK?', S('n52') + 0.3, S('n53') - 0.1, None if V else 170)
    if sid == 'berg': bt('ONE LIE', 'STOPPED A WAR', W_('n54', 'stopped', 0.7), S('ch10') - 0.05)
    if sid == 'xmas': bt('CHRISTMAS EVE', 'STILL FACE TO FACE', W_('n55', 'Christmas', 0.35), S('n56') - 0.05, ya); bt('FISH FOR BOTH', 'NOTHING IS SIGNED', W_('n56', 'fish', 0.2), S('n57') - 0.05, ya)
    if sid == 'moscow2': bt('400 METRES', 'FROM THE END', W_('n57', 'Four', 0.4), S('n58') - 0.05, None if V else 560)
    if sid == 'order': msgcard(fr, t, _win(t, S('n58') + 1.2, S('n60') - 0.05))
    if sid == 'last': bt('NOBODY', 'HAS WON', W_('n61', 'Nobody', 0.35), W_('n61', 'Taiwan', 0.96) - 0.6); bt('TAIWAN', 'EVERY SHIP', W_('n61', 'Taiwan', 0.96) - 0.1, S('n62') - 0.02)
    if sid == 'poll':
        act = max([i for i, w in enumerate(['One', 'Two', 'Three']) if t >= W_('n62', w, 0.50 + 0.15 * i, 2 if w == 'One' else 1)], default=-1)
        board(fr, t, 'WHO SHOULD PROTECT GREENLAND?', POLL, S('n62') + 0.5, S('end') + (1.4 if PART else 0.1), act=act, accent=AMBER)
    for lid in ('open', 'us2', 'it1', 'av2', 'ma2', 'av3', 'ma3', 'av4'):
        if in_line(t, lid): RADIO_TAG = {'open': 'CHANNEL 16', 'us2': 'CHANNEL 16', 'it1': 'CHANNEL 16'}.get(lid, 'TRANSLATED FROM GREENLANDIC'); lower_third(fr, t, lid, {'us2': 'AMERICAN CAPTAIN', 'it1': 'FRIGATE VENTOTENE', 'ma2': 'MALIK · AMERICAN SHIP', 'ma3': 'MALIK · AMERICAN SHIP', 'open': 'AVIAJA · NUUK FJORD'}.get(lid, 'AVIAJA · VENTOTENE'), 'IT' if lid == 'it1' else 'EN'); break
    for lid in ('us1', 'ma1', 'av1', 'cl1', 'ru1', 'lt1'): statement(fr, t, lid)
    if not wall: legend(fr, t, sid)
    tv_wall(fr, t)
    draw_hud(fr, t)
    if t >= S('end') + 0.3 and not PART: end_card(fr, t)
    draw_subs(fr, t)
    part_overlay(fr, t)


def legend(fr, t, sid):
    items = []
    if sid in ('open', 'closing', 'count4', 'voice', 'lie', 'xmas'): items = [('DRAWN SCENE · SIMULATION', AMBER)]
    if sid == 'iceworm': items = [('SCHEMATIC · NOT TO SCALE', AMBER)]
    if sid == 'occ41': items = [('OCCUPIED BY GERMANY', (190, 60, 56)), ('US BASES (LATER)', GOLD)]
    if sid == 'jan26': items = [('SENT SOLDIERS (SELECTION)', EUC)]
    if sid == 'deal26': items = [('US DEFENCE AREAS', USC)]
    if sid == 'council': items = [('YES', (90, 215, 130)), ('NO', RED_)]
    if sid in ('three', 'block'): items = [('FEDERATION', EUC), ('AMERICA', USC)] if sid == 'block' else [('FEDERATION SHIPS', EUC)]
    if sid == 'last': items = [('AMERICAN SHIPS', USC)]
    if not items: return
    x, y = (44, 1470) if V else (30, 200 if sid not in ('open', 'closing', 'count4', 'voice', 'lie', 'xmas', 'iceworm') else 1036)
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
    blit(fr, text_spr('NEXT · EPISODE 13', 'mono', 30, (240, 170, 70), 500), W // 2, y, a, 'ct')
    blit(fr, text_spr('THE TAIWAN STRAIT', 'osw', 108 if V else 140, (235, 64, 52), 700), W // 2, y + 40, a, 'ct')
    blit(fr, text_spr('THE FLEET IS GONE', 'osw', 54 if V else 50, (255, 255, 255), 600), W // 2, y + (250 if V else 220), a, 'ct')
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
        blit(fr, text_spr('EPISODE 12 · SEASON 3', 'mono', 34, (240, 170, 70), 500, track=4), W // 2, H // 2 - 190, a, 'ct')
        blit(fr, text_spr('EUROPA 2031', 'osw', int((170 if V else 190) * z), (255, 255, 255), 700, track=6), W // 2, H // 2 - 130, a, 'ct')
        for i, ln in enumerate(wrap('GREENLAND', 'osw', 64, W - 120)):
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




# ------------------------------------------------------------------ TikTok parts (numbered 67–72)
PART_OFS = 66
PARTS = {
    1: (0.0, S('ch2') - 0.3, 'TWO WARSHIPS. ONE BROTHER. ONE SISTER'),
    2: (S('n10') - 0.2, S('ch4') - 0.3, 'AMERICA TRIED TO BUY GREENLAND. WITH GOLD'),
    3: (S('n16') - 0.2, S('ch5') - 0.3, 'THE WAR BETWEEN ALLIES THAT ALMOST HAPPENED'),
    4: (S('n29') - 0.2, S('ch7') - 0.3, 'ONE MILLION DOLLARS FOR EVERY PERSON'),
    5: (S('n47') - 0.3, S('ch10') - 0.3, 'THE LIE THAT STOPPED A WAR'),
    6: (S('n55') - 0.2, TOTAL, 'CHRISTMAS EVE, 90 METRES APART'),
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

