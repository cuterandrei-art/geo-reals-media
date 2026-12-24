# ================================================================== EPISODE 14 · THE FIRST EXIT
import datetime


def fmt(n): return f"{int(round(n)):,}"

def W_(line, key, frac=0.5, nth=1):
    return word_at(line, key, frac, nth)


RADIO_TAG = 'ON AIR'
for _i, _tag in dict(hu1='ON TELEVISION', gm1='AT HOME', es1='ON THE BRIDGE', le1='ON THE BRIDGE', ru1='OFFICIAL STATEMENT', gm2='ON THE BRIDGE').items():
    LN[_i]['meta']['tag'] = _tag
CH_COL.update({'BUDAPEST MA': (60, 120, 90)})

GREY, GREEN, AMBER = (110, 118, 132), (110, 220, 140), (240, 170, 70)
VBLUE, RED_, GOLD = (70, 135, 255), (235, 64, 52), (255, 205, 90)
EUC, ICE, WHT = (120, 170, 255), (190, 220, 245), (232, 238, 246)
STAY, LEAV = (90, 150, 255), (255, 176, 60)                                   # stay = federal blue, leave = amber
CAP = {'BEL': (4.35, 50.85), 'LUX': (6.13, 49.61), 'DEU': (13.4, 52.52), 'ITA': (12.5, 41.9), 'ESP': (-3.7, 40.42), 'PRT': (-9.14, 38.72), 'GRC': (23.73, 37.98),
       'CYP': (33.38, 35.17), 'SVN': (14.51, 46.06), 'HRV': (15.98, 45.81), 'BGR': (23.32, 42.70), 'ROU': (26.10, 44.43), 'POL': (21.01, 52.23), 'LTU': (25.28, 54.69),
       'LVA': (24.11, 56.95), 'EST': (24.75, 59.44), 'FIN': (24.94, 60.17), 'SWE': (18.07, 59.33), 'FRA': (2.35, 48.86), 'HUN': (19.04, 47.50), 'MDA': (28.86, 47.01)}
FED = set(CAP); assert len(FED) == 21
SEVN = ('ESP', 'PRT', 'ITA', 'GRC', 'CYP', 'BGR', 'HUN')                      # the seven that said no in E13 (invented; Hungary is always the last one)

# moments shared with make_audio.py
T_PILL = W_('n3', 'puts', 0.70)
T_LET = W_('n8', 'will', 0.62)
T_MSG = W_('n29', 'Then', 0.32)
T_STOP = W_('n30', 'stop', 0.93)
T_OPENT = W_('n33', 'opens', 0.70) + 0.4
T_LAST = W_('n43', 'Leave', 0.28)
T_ENV = W_('n45', 'opens', 0.90)
T_CARD = W_('n46', 'card', 0.62)
T_MID = W_('n49', 'midnight', 0.12)
T_BOAT = W_('n51', 'boat', 0.72)
T_GM = W_('n53', 'slowly', 0.70)
T_BALLET = W_('n54', 'ballet', 0.80)


def _hd(d, m, y=2036):
    x = datetime.date(y, m, d)
    return dict(date=x.strftime('%d %b %Y').upper(), day=f'ARMISTICE + {(x - datetime.date(2031, 4, 15)).days} DAYS')


ESC = {0: 'PEACE', 1: 'TENSION', 2: 'CRISIS', 3: 'ULTIMATUM', 4: 'NUCLEAR ALERT', 5: 'NUCLEAR WAR', 6: 'COLD WAR'}
RH = dict(day='REAL HISTORY', clock='', dead=0, ref=0, nuc=0)
SIMD = dict(dead=38134, ref=210000, nuc=7)
EVENTS = [
    (0.0, dict(SIMD, **_hd(15, 6), clock='23:58', war=0, esc=2), False),
    (S('ch1'), dict(_hd(28, 1), clock='10:00', esc=4), False),
    (S('n3'), dict(clock='20:00', esc=3), False),
    (S('ch2'), dict(RH, date='8 APR 1933', esc=0), False),
    (S('n7'), dict(date='DEC 1934'), False),
    (S('n8'), dict(date='1935'), False),
    (S('n9'), dict(date='1935 – TODAY'), False),
    (S('ch3'), dict(SIMD, **_hd(11, 2), clock='15:20', esc=2), False),
    (S('n12'), dict(RH, date='DEC 1991', esc=1), False),
    (S('n13'), dict(date='5 DEC 1994', esc=0), False),
    (S('n15'), dict(SIMD, **_hd(11, 2), clock='15:20', esc=2), False),
    (S('ch4'), dict(_hd(14, 4), clock='19:10', esc=1), False),
    (S('n19'), dict(clock='21:40'), False),
    (S('ch5'), dict(RH, date='20 OCT 2024', day='REAL EVENTS', esc=1), False),
    (S('n25'), dict(date='MAR 2026'), False),
    (S('ch6'), dict(SIMD, **_hd(11, 6), clock='01:40', esc=2), False),
    (T_MSG, dict(clock='01:51', esc=3), True),
    (S('n30'), dict(clock='02:20'), False),
    (S('es1') - 0.3, dict(clock='02:31'), False),
    (S('n33'), dict(clock='03:11'), False),
    (S('n34') + 6.0, dict(clock='07:30', esc=2), False),
    (S('ch7'), dict(RH, date='30 OCT 1995', esc=0), False),
    (S('n38'), dict(date='29 JUN 2000'), False),
    (S('n39'), dict(date='19 OCT 2026', day='REAL EVENTS'), False),
    (S('ch8'), dict(SIMD, **_hd(15, 6), clock='14:00', esc=1), False),
    (S('n42'), dict(clock='21:00'), False),
    (W_('n42', 'ten', 0.45), dict(clock='22:00'), False),
    (W_('n42', 'eleven', 0.80), dict(clock='23:00'), False),
    (S('n43'), dict(clock='23:41', esc=2), False),
    (S('ch9'), dict(clock='23:58', esc=2), False),
    (T_MID, dict(_hd(16, 6), clock='00:00', esc=3), True),
    (S('ru1') - 0.3, dict(clock='00:30'), False),
    (S('ch10'), dict(_hd(22, 6), clock='11:00', esc=3), False),
    (S('n52'), dict(clock='20:15'), False),
    (S('n54'), dict(clock='21:00'), False),
    (S('n56'), dict(clock='21:20', esc=3), False),
]
PILLS = {'open': ('ONE ENVELOPE LEFT', 'r'), 'seven': ('SEVEN SAID NO', 'a'), 'ride': ('IODINE FOR EVERY SCHOOL', 'a'), 'pill': ('PRIME MINISTER · FICTIONAL', 'a'), 'article': ('ARTICLE 40', 'b'),
         'waus': ('REAL HISTORY', 'g'), 'voyage': ('REAL HISTORY', 'g'), 'base': ('4 BOMBS', 'r'), 'ukr94': ('REAL HISTORY', 'g'), 'night': ('40 ENVELOPES A NIGHT', 'a'), 'doors': ('"CONCERT TICKETS"', 'a'), 'kitchen': ('LEAVE AND STAY', 'b'),
         'moldova': ('REAL EVENTS', 'g'), 'mbox': ('REAL EVENTS', 'g'), 'mcount': ('REAL EVENTS', 'g'), 'quebec': ('REAL HISTORY', 'g'), 'clear': ('REAL HISTORY', 'g'), 'alberta': ('REAL EVENTS', 'g'), 'day': ('VOTING DAY', 'b'),
         'moscow': ('MOSCOW DENIES IT', 'r'), 'boat': ('THE COURT SAYS STOP', 'b'), 'river2': ('ONE COUNTRY, TWO TRUTHS', 'r'), 'poll': ('IS HUNGARY OUT?', 'r'), 'next': ('BACK TO THE SIMULATION', 'a')}


def status_pill(fr, t, s):
    sc = next((o for o in SCENES if o['t0'] <= t < o['t1']), None)
    if sc is None or sc.get('card'): return
    if V and any(S(g[0]) - 0.35 <= t <= E(g[-1]) + 0.35 for g in GRIDS.values()): return
    sid = sc['id']; COL = dict(a=((20, 10, 0), (240, 170, 70)), r=((255, 255, 255), (150, 20, 20)), g=((255, 255, 255), (20, 100, 55)), b=((255, 255, 255), (30, 75, 170)))
    q = PILLS.get(sid)
    if sid == 'bud94': q = ('REAL HISTORY', 'g') if t < S('n15') else ('4 BOMBS', 'r')
    elif sid == 'convoy': q = ('EVERYBODY KNOWS', 'r') if t > T_MSG else ('SECRET', 'a')
    elif sid == 'bridge': q = ('ALL EMPTY', 'a') if t > S('le1') else ('12 TRUCKS · 9,000 PEOPLE', 'r') if t > T_STOP else ('DO NOT STOP', 'r')
    elif sid == 'count': q = ('LEAVE WINS BY 3,412', 'r') if t > T_LAST + 3 else ('COUNTING', 'a')
    elif sid == 'river': q = ('LEAVE WINS BY 3,412', 'r')
    elif sid == 'stairs': q = ('NOT A TICKET', 'r') if t > S('n46') else ('ONE ENVELOPE LEFT', 'a')
    elif sid == 'photos': q = ('IT BOUGHT THE DOUBT', 'r') if t > W_('n50', 'doubt', 0.7) else ('MIDNIGHT', 'r')
    elif sid == 'swans': q = ('REAL HISTORY: 1982 · 1984 · 1985', 'g') if t > S('n55') else ('MOSCOW IS SILENT', 'r')
    if not q: return
    fg, bg = COL[q[1]]; x, y = (W // 2, 455) if V else (W - 30, 166)
    pill(fr, q[0], x, y, 26 if V else 22, fg, bg, 1, 'cm' if V else 'rm')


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
        xs = [350, 560, 800, 1050]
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






# ================================================================== drawn scenes: the staircase, the street, the doors, the desk, the kitchen, the ballot box, the bridge at night, the river, the swans
SS = 2
_ART = {}
YEL, SKIN, HAIR, INK = (250, 196, 40), (214, 168, 138), (38, 28, 30), (18, 22, 32)
HUF = ((206, 41, 57), (240, 240, 240), (71, 112, 80))                       # red, white, green


def art(name, fn):
    if name not in _ART: _ART[name] = fn()
    return _ART[name]


def _push(fr, p, cy=0.5, k=0.05):
    z = 1 + k * p; return cv2.warpAffine(fr, cv2.getRotationMatrix2D((W / 2, H * cy), 0, z), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


def pg(fr, q, c, x=0, y=0, s=1.0, d=1):
    cv2.fillPoly(fr, [np.round(np.array([(x + a * s * d, y + b * s) for a, b in q])).astype(np.int32)], c, cv2.LINE_AA)


def ci(fr, a, b, r, c, x=0, y=0, s=1.0, d=1):
    cv2.circle(fr, (int(x + a * s * d), int(y + b * s)), max(1, int(r * s)), c, -1, cv2.LINE_AA)


def li(fr, a, b, c, w, x=0, y=0, s=1.0, d=1):
    cv2.line(fr, (int(x + a[0] * s * d), int(y + a[1] * s)), (int(x + b[0] * s * d), int(y + b[1] * s)), c, max(1, int(w * s)), cv2.LINE_AA)


def grad(h, w, c0, c1):
    g = np.linspace(0, 1, h, dtype=np.float32)[:, None, None]; return np.repeat((np.array(c0, np.float32) * (1 - g) + np.array(c1, np.float32) * g), w, 1).clip(0, 255).astype(np.uint8)


def light(fr, x, y, rx, ry, col, k):
    """a soft pool of light"""
    m = np.zeros((H // 8, W // 8), np.float32); cv2.ellipse(m, (int(x / 8), int(y / 8)), (max(1, int(rx / 8)), max(1, int(ry / 8))), 0, 0, 360, 1.0, -1); m = cv2.resize(cv2.GaussianBlur(m, (0, 0), max(2, min(rx, ry) / 22)), (W, H))[..., None]
    return (fr.astype(np.float32) + m * np.array(col, np.float32) * k).clip(0, 255).astype(np.uint8)


# ---- people (flat, no faces)
def cyclist(fr, x, y, s, t, cargo=False, box=True, granny=False, run=1.0):
    """x, y = the ground under the bicycle; rides to the right"""
    a = t * 6.0 * run; R = 62; fx = 100 if not cargo else 238; bob = 2 * math.sin(t * 5) * run; bk = (196, 52, 44)
    for wx in (-100, fx):
        cv2.circle(fr, (int(x + wx * s), int(y - R * s)), int(R * s), (24, 26, 32), max(2, int(7 * s)), cv2.LINE_AA); cv2.circle(fr, (int(x + wx * s), int(y - R * s)), int((R - 7) * s), (120, 126, 138), max(1, int(2 * s)), cv2.LINE_AA)
        for k in range(6): q = a + k * math.pi / 3; li(fr, (wx, -R), (wx + (R - 8) * math.cos(q), -R + (R - 8) * math.sin(q)), (120, 126, 138), 1.6, x, y, s)
    if cargo:
        pg(fr, [(66, -58), (206, -58), (222, -150), (52, -150)], (120, 78, 46), x, y, s); [li(fr, (56 + 4 * k, -150 + 30 * k + 14), (218 - 4 * k, -150 + 30 * k + 14), (92, 58, 34), 3, x, y, s) for k in range(3)]; li(fr, (222, -70), (fx, -R), bk, 7, x, y, s); li(fr, (0, -58), (66, -58), bk, 8, x, y, s)
        if granny:
            pg(fr, [(92, -148), (98, -214), (120, -236), (160, -236), (182, -212), (188, -148)], (126, 44, 62), x, y + bob * s, s); ci(fr, 140, -262, 27, SKIN, x, y + bob * s, s); pg(fr, [(112, -262), (112, -286), (128, -300), (154, -300), (170, -284), (168, -268), (150, -282), (126, -276)], (226, 226, 230), x, y + bob * s, s); ci(fr, 118, -296, 14, (226, 226, 230), x, y + bob * s, s); pg(fr, [(150, -196), (196, -170), (190, -158), (146, -180)], (106, 36, 52), x, y + bob * s, s)
    li(fr, (-100, -R), (-6, -R - 4), bk, 7, x, y, s); li(fr, (-100, -R), (-40, -140), bk, 6, x, y, s); li(fr, (-6, -R - 4), (-44, -152), bk, 7, x, y, s); li(fr, (-6, -R - 4), (66, -142), bk, 7, x, y, s); li(fr, (-40, -140), (66, -146), bk, 7, x, y, s)
    if not cargo: li(fr, (100, -R), (64, -168), bk, 7, x, y, s)
    li(fr, (64, -168), (52, -182), (40, 44, 52), 6, x, y, s); li(fr, (52, -182), (78, -186), (40, 44, 52), 7, x, y, s); pg(fr, [(-64, -158), (-22, -158), (-26, -150), (-58, -148)], (24, 26, 32), x, y, s)
    hip = (-40, -166)
    for ph, c in ((math.pi, (30, 40, 62)), (0, (44, 58, 88))):                   # the two legs
        fo = (-6 + 24 * math.cos(a + ph), -R - 4 + 24 * math.sin(a + ph)); mid = np.array([(hip[0] + fo[0]) / 2, (hip[1] + fo[1]) / 2]); v = np.array([fo[0] - hip[0], fo[1] - hip[1]]); L = max(1, np.hypot(*v)); h_ = math.sqrt(max(0, 58 ** 2 - (L / 2) ** 2)); kn = mid + h_ * np.array([v[1], -v[0]]) / L * (1 if v[1] > 0 else -1)
        li(fr, hip, kn, c, 20, x, y, s); li(fr, kn, fo, c, 16, x, y, s); pg(fr, [(fo[0] - 12, fo[1] - 6), (fo[0] + 20, fo[1] - 2), (fo[0] + 20, fo[1] + 8), (fo[0] - 12, fo[1] + 8)], (225, 228, 234), x, y, s)
    Y = y + bob * s
    pg(fr, [(-62, -164), (-30, -268), (14, -276), (26, -240), (-14, -160)], YEL, x, Y, s); pg(fr, [(-47, -212), (22, -232), (24, -220), (-51, -200)], (236, 240, 244), x, Y, s)
    if box: pg(fr, [(-134, -290), (-46, -304), (-28, -214), (-116, -198)], (34, 66, 120), x, Y, s); pg(fr, [(-134, -290), (-46, -304), (-44, -292), (-132, -278)], (62, 104, 170), x, Y, s)
    li(fr, (4, -256), (42, -208), YEL, 19, x, Y, s); li(fr, (42, -208), (72, -186), SKIN, 12, x, Y, s)
    ci(fr, 22, -304, 26, SKIN, x, Y, s); pg(fr, [(-8, -304), (-4, -330), (18, -340), (42, -330), (46, -314), (20, -318), (6, -296), (0, -282)], HAIR, x, Y, s); w_ = 6 * math.sin(t * 7) * run; pg(fr, [(-6, -314), (-34, -300 + w_), (-52, -272 + w_), (-30, -286 + w_), (0, -296)], HAIR, x, Y, s)
    pg(fr, [(-10, -318), (-2, -344), (22, -354), (46, -340), (50, -320)], (206, 50, 42), x, Y, s)


def stander(fr, x, y, s, col, d=1, hair=(60, 44, 38), legs=(34, 40, 54), arm=None, cap=None, bun=False, tall=1.0):
    """a person seen from the side; x, y = the feet; d = the direction"""
    S_ = s * tall
    pg(fr, [(-24, 0), (-20, -120), (22, -120), (24, 0), (6, 0), (0, -96), (-8, 0)], legs, x, y, S_, d); pg(fr, [(-32, -112), (-34, -210), (-18, -238), (18, -238), (34, -208), (32, -112)], col, x, y, S_, d)
    if arm is None: pg(fr, [(-6, -226), (14, -226), (18, -118), (0, -118)], tuple(int(v * 0.82) for v in col), x, y, S_, d); ci(fr, 9, -112, 9, SKIN, x, y, S_, d)
    else: li(fr, (4, -218), (arm[0] * 0.55, (arm[1] - 200) / 2 - 4), tuple(int(v * 0.82) for v in col), 19, x, y, S_, d); li(fr, (arm[0] * 0.55, (arm[1] - 200) / 2 - 4), arm, tuple(int(v * 0.82) for v in col), 15, x, y, S_, d); ci(fr, arm[0], arm[1], 9, SKIN, x, y, S_, d)
    ci(fr, 4, -266, 26, SKIN, x, y, S_, d); pg(fr, [(-24, -252), (-26, -284), (-6, -300), (20, -296), (32, -276), (6, -278), (-6, -258), (-14, -240)], hair, x, y, S_, d)
    if bun: ci(fr, -24, -284, 13, hair, x, y, S_, d)
    if cap: pg(fr, [(-26, -278), (-22, -302), (22, -304), (30, -284), (52, -276), (28, -274)], cap, x, y, S_, d)


# ---- the staircase
def _stairs():
    im = grad(H, W, (24, 28, 40), (40, 38, 44)); gy = int(H * (0.70 if V else 0.86)); cv2.rectangle(im, (0, gy), (W, H), (34, 30, 32), -1)
    n = 9; sw, sh = (126, 66) if V else (150, 72); x0 = int(W * (0.30 if V else 0.36))
    for i in range(n):                                          # the steps climb to the right
        x, yt = x0 + i * sw, gy - (i + 1) * sh; cv2.rectangle(im, (x, yt), (W, gy), tuple(int(v * (1 - 0.045 * i)) for v in (74, 68, 70)), -1); cv2.rectangle(im, (x - 8, yt), (W, yt + 12), tuple(int(v * (1 - 0.04 * i)) for v in (112, 102, 100)), -1); cv2.line(im, (x, yt + 12), (x, yt + sh), (48, 44, 48), 3)
    for i in range(n): x = x0 + i * sw + sw // 2; cv2.line(im, (x, gy - (i + 1) * sh), (x, gy - (i + 1) * sh - 190), (26, 24, 28), 7, cv2.LINE_AA)
    cv2.line(im, (x0 - 20, gy - 205), (x0 + n * sw, gy - 205 - n * sh), (92, 62, 42), 18, cv2.LINE_AA)
    wx, wy, ww, wh = int(W * (0.09 if V else 0.10)), int(H * (0.27 if V else 0.17)), (240 if V else 300), (430 if V else 400); v = grad(wh, ww, (14, 24, 52), (44, 66, 104)); cv2.circle(v, (int(ww * .66), int(wh * .26)), 30, (238, 238, 224), -1, cv2.LINE_AA); r = np.random.default_rng(3)
    for k in range(9): bx = int(ww * k / 8) - 20; bh = int(wh * (.16 + .20 * r.random())); cv2.rectangle(v, (bx, wh - bh), (bx + 44, wh), (12, 18, 32), -1); [cv2.rectangle(v, (bx + 8 + 14 * (q % 2), wh - bh + 14 + 22 * (q // 2)), (bx + 15 + 14 * (q % 2), wh - bh + 24 + 22 * (q // 2)), (255, 208, 130), -1) for q in range(6) if r.random() < .5]
    im[wy:wy + wh, wx:wx + ww] = v; cv2.rectangle(im, (wx, wy), (wx + ww, wy + wh), (120, 104, 92), 12); cv2.line(im, (wx + ww // 2, wy), (wx + ww // 2, wy + wh), (120, 104, 92), 7); cv2.line(im, (wx, wy + wh // 2), (wx + ww, wy + wh // 2), (120, 104, 92), 7)
    for k in range(6): bx = int(W * (0.09 if V else 0.44)) + (k % 3) * 62; by = int(H * (0.565 if V else 0.20)) + (k // 3) * 74; cv2.rectangle(im, (bx, by), (bx + 52, by + 62), (92, 84, 80), -1); cv2.rectangle(im, (bx + 10, by + 14), (bx + 42, by + 20), (30, 28, 30), -1)      # letter boxes
    return im


def stairs(t, open_=0.0, push=0.0, bright=1.0):
    fr = art('stairs', _stairs).copy(); gy = int(H * (0.70 if V else 0.86)); sw, sh = (126, 66) if V else (150, 72); x0 = int(W * (0.30 if V else 0.36)); s = 1.42 if V else 1.35
    bx = int(W * (0.17 if V else 0.17)); by = gy + 8                               # the bicycle leans at the bottom
    for wx in (-100, 100): cv2.circle(fr, (int(bx + wx * 1.1), int(by - 68)), 68, (20, 22, 28), 8, cv2.LINE_AA); cv2.circle(fr, (int(bx + wx * 1.1), int(by - 68)), 60, (92, 98, 110), 2, cv2.LINE_AA)
    for a, b in (((-100, -62), (-6, -66)), ((-100, -62), (-40, -140)), ((-6, -66), (-44, -152)), ((-6, -66), (66, -142)), ((-40, -140), (66, -146)), ((100, -62), (64, -172)), ((56, -184), (84, -188))): li(fr, a, b, (170, 46, 40), 7, bx, by, 1.1)
    X, Y = x0 + 1.85 * sw, gy - 2 * sh; br = 1.5 * math.sin(t * 1.4)                      # she sits on the second step, looking left
    pg(fr, [(52, 2), (120, 6), (122, -78), (58, -80)], (34, 66, 120), X, Y, s); pg(fr, [(52, -80), (122, -78), (118, -58), (60, -60)], (62, 104, 170), X, Y, s)            # the bag
    pg(fr, [(30, 4), (-50, -34), (-66, -20), (-60, 62), (-36, 62), (-30, 10), (20, 34)], (30, 40, 62), X, Y, s); pg(fr, [(34, 0), (30, -40), (-40, -58), (-62, -42), (-40, 92), (-16, 92), (-22, -10), (10, 10)], (44, 58, 88), X, Y, s); pg(fr, [(-44, 90), (-14, 90), (-14, 104), (-62, 104)], (225, 228, 234), X, Y, s)
    pg(fr, [(40, 2), (46, -92), (26, -142 + br), (-12, -146 + br), (-26, -110), (-10, -30), (0, 2)], YEL, X, Y, s); pg(fr, [(-22, -92), (46, -84), (46, -72), (-18, -80)], (236, 240, 244), X, Y, s)
    ci(fr, -8, -174 + br, 27, SKIN, X, Y, s); pg(fr, [(24, -172 + br), (26, -196 + br), (4, -212 + br), (-24, -206 + br), (-36, -188 + br), (-10, -190 + br), (4, -170 + br), (12, -150 + br)], HAIR, X, Y, s); pg(fr, [(18, -186 + br), (44, -172 + br), (52, -138 + br), (34, -152 + br), (16, -162 + br)], HAIR, X, Y, s)
    ex, ey = -66, -84; li(fr, (6, -126 + br), (-20, -78), (222, 172, 32), 19, X, Y, s); li(fr, (-20, -78), (ex + 12, ey + 6), (222, 172, 32), 16, X, Y, s); ci(fr, ex + 10, ey + 6, 9, SKIN, X, Y, s)
    pg(fr, [(ex - 38, ey - 22), (ex + 20, ey - 32), (ex + 26, ey + 4), (ex - 32, ey + 14)], (240, 236, 226), X, Y, s); li(fr, (ex - 38, ey - 22), (ex - 4, ey - 4), (170, 164, 152), 2, X, Y, s); li(fr, (ex + 20, ey - 32), (ex - 4, ey - 4), (170, 164, 152), 2, X, Y, s)
    if open_ > 0: pg(fr, [(ex - 38, ey - 22), (ex + 20, ey - 32), (ex - 14, ey - 32 - 24 * open_)], (222, 216, 204), X, Y, s)
    f = (fr.astype(np.float32) * 0.62 * bright).astype(np.uint8); fl = 1 + 0.03 * math.sin(t * 13) * math.sin(t * 3.7)
    f = light(f, X - 10 * s, Y - 70 * s, 260, 260, (104, 82, 48), 0.62 * fl)                                         # the lamp on the wall
    if open_ > 0: f = light(f, X + ex * s, Y + ey * s, 90, 80, (255, 214, 130), 0.55 * open_)
    return _push(f, push, 0.62 if not V else 0.56)


def money(fr, t, a, u, y=None):
    """what is inside the envelope: bank notes (invented) and one card"""
    if a <= 0: return
    w, h = 760, 400; x = (W - w) // 2 if V else W - w - 90; y = y or (600 if V else 290)
    rect(fr, x - 26, y - 230, x + w + 26, y + h + 26, (4, 7, 14), 0.62 * a); ov = fr.copy(); pg(ov, [(0, 0), (w, 0), (w, h), (0, h)], (206, 198, 182), x, y); up = 210 * ease(u)
    for k in range(5): q = np.array([(60 + 26 * k, 40), (420 + 26 * k, 26), (428 + 26 * k, 210), (68 + 26 * k, 224)], float); q[:, 1] -= up * (1 - 0.08 * k); pg(ov, q, ((112, 150, 128), (126, 164, 142))[k % 2], x, y); cv2.polylines(ov, [np.round(q + (x, y)).astype(np.int32)], True, (70, 100, 84), 3, cv2.LINE_AA); ci(ov, 240 + 26 * k, 118 - up * (1 - 0.08 * k), 34, (90, 124, 106), x, y)
    blit(ov, text_spr('100,000', 'osw', 62, (30, 52, 42), 700), x + 262, y + 60 - up * 0.68, 1); cu = 190 * ease(u - 0.6); q = np.array([(500, 60), (700, 74), (684, 300), (484, 286)], float); q[:, 1] -= cu; pg(ov, q, (250, 248, 242), x, y); s_ = Image.fromarray(text_spr('LEAVE', 'osw', 64, (200, 30, 30), 700)).rotate(-4, expand=True, resample=Image.BICUBIC); blit(ov, np.array(s_), x + 592, y + 158 - cu, 1, 'cm')
    pg(ov, [(0, 70), (w / 2, 250), (w, 70), (w, h), (0, h)], (236, 230, 216), x, y); pg(ov, [(0, h), (w / 2, 210), (w, h)], (226, 219, 203), x, y); cv2.addWeighted(ov, a, fr, 1 - a, 0, fr)


# ---- the street in Budapest
def _facade(day):
    w = W * 2; h = int(H * (0.62 if V else 0.80)); im = grad(h, w, (120, 160, 200), (190, 210, 224)) if day else grad(h, w, (10, 14, 30), (22, 30, 52)); r = np.random.default_rng(14); x = 0; pal = [(150, 118, 84), (120, 110, 116), (142, 96, 80), (104, 120, 112), (156, 138, 104)] ; lit = np.zeros_like(im); n = 7; bw = w // n
    for b in range(n):
        x0, x1 = b * bw, (b + 1) * bw if b < n - 1 else w; top = int(h * (0.02 + 0.12 * r.random())); c = np.array(pal[b % 5]) * (1.0 if day else 0.42); cv2.rectangle(im, (x0, top), (x1, h), tuple(int(v) for v in c), -1); cv2.rectangle(im, (x0, top), (x1, top + 22), tuple(int(v * 1.25) for v in c), -1); cv2.rectangle(im, (x0, top - 12), (x1, top), tuple(int(v * 0.55) for v in c), -1)
        door = int(r.integers(3)); cw = (x1 - x0) / 3; fh = (h - top) / (5 if V else 4)
        for f in range(5 if V else 4):
            for k in range(3):
                cx = int(x0 + (k + .5) * cw); y0 = int(top + f * fh + 50); gnd = f == (4 if V else 3)
                if gnd and k == door:
                    cv2.rectangle(im, (cx - 62, y0 - 6), (cx + 62, h), tuple(int(v * 0.40) for v in c), -1); cv2.ellipse(im, (cx, y0 - 6), (62, 46), 0, 180, 360, tuple(int(v * 0.40) for v in c), -1, cv2.LINE_AA); cv2.rectangle(im, (cx - 50, y0), (cx - 3, h), (74, 46, 34) if day else (40, 26, 22), -1); cv2.rectangle(im, (cx + 3, y0), (cx + 50, h), (74, 46, 34) if day else (40, 26, 22), -1); cv2.ellipse(lit, (cx, y0 - 8), (46, 32), 0, 180, 360, (255, 190, 100), -1, cv2.LINE_AA); continue
                hh = int(fh * 0.56); cv2.rectangle(im, (cx - 44, y0 - 8), (cx + 44, y0 + hh + 8), tuple(int(v * 1.22) for v in c), -1); on = r.random() < (0.10 if day else 0.42); g = (74, 96, 122) if day else (20, 28, 44); cv2.rectangle(im, (cx - 34, y0), (cx + 34, y0 + hh), g, -1)
                if on: cv2.rectangle(lit, (cx - 34, y0), (cx + 34, y0 + hh), (255, 206, 128), -1)
                cv2.line(im, (cx, y0), (cx, y0 + hh), tuple(int(v * 1.22) for v in c), 5); cv2.line(lit, (cx, y0), (cx, y0 + hh), (0, 0, 0), 5)
    if not day: im = np.maximum(im, (lit * 0.92).astype(np.uint8)); im = cv2.add(im, cv2.GaussianBlur(lit // 3, (0, 0), 14))
    return im


def street(t, day=False, cargo=False, granny=False, box=True, push=0.0, dist=None):
    f = art('fac%d' % day, lambda: _facade(day)); gy = int(H * (0.62 if V else 0.80)); o = int((t * 210 if dist is None else dist) % f.shape[1]); fr = np.zeros((H, W, 3), np.uint8); fr[:gy] = np.concatenate([f, f[:, :W]], 1)[:, o:o + W]
    top = grad(gy, W, (0, 0, 0), (1, 1, 1)); del top
    fr[gy:] = (120, 118, 116) if day else (40, 42, 50); cv2.rectangle(fr, (0, gy), (W, gy + 26), (150, 146, 142) if day else (56, 58, 68), -1); cv2.rectangle(fr, (0, gy + 80), (W, H), (84, 86, 92) if day else (24, 27, 36), -1); d_ = t * 330 if dist is None else dist * 1.57
    for k in range(-1, int(W / 260) + 2): x = int(k * 260 - d_ % 260); pg(fr, [(x, gy + 190), (x + 130, gy + 190), (x + 122, gy + 202), (x - 8, gy + 202)], (170, 170, 170) if day else (86, 88, 98))
    glow = np.zeros_like(fr)
    for k in range(-1, int(W / 620) + 2):                            # street lamps
        x = int(k * 620 + 200 - d_ % 620); cv2.line(fr, (x, gy + 30), (x, gy - 330), (30, 34, 42), 10); cv2.line(fr, (x, gy - 330), (x + 60, gy - 350), (30, 34, 42), 8, cv2.LINE_AA); 
        if not day: cv2.circle(fr, (x + 66, gy - 342), 13, (255, 226, 160), -1, cv2.LINE_AA); cv2.circle(glow, (x + 66, gy - 342), 60, (150, 110, 50), -1); cv2.ellipse(glow, (x + 66, gy + 46), (210, 26), 0, 0, 360, (70, 52, 26), -1)
    cyclist(fr, W * (0.46 if not cargo else 0.40), gy + 96, 1.55 if V else 1.42, t, cargo, box, granny)
    if not day:
        x = W * (0.46 if not cargo else 0.40) + 104 * (1.55 if V else 1.42); y = gy + 96 - 158 * 1.45; m = np.zeros_like(fr); pg(m, [(x, y), (x + 520, y + 130), (x + 520, y + 330)], (92, 84, 56)); glow = cv2.add(glow, m)
        fr = cv2.add((fr.astype(np.float32) * 0.86).astype(np.uint8), cv2.resize(cv2.GaussianBlur(cv2.resize(glow, (W // 4, H // 4)), (0, 0), 7), (W, H)))
    return _push(fr, push, 0.6)


# ---- the doors
DOORC = [(150, 62, 48), (52, 92, 120), (64, 104, 74), (128, 96, 52), (96, 70, 112), (70, 74, 86)]
RES = [((92, 100, 128), (120, 116, 120)), ((150, 84, 72), (70, 46, 36)), ((74, 120, 110), (214, 210, 206)), ((196, 160, 96), (34, 26, 28)), ((110, 84, 130), (140, 96, 58)), ((62, 86, 130), (52, 40, 38))]


def doorpic(w, h, sd, hand=1.0, opened=1.0, t=0.0):
    """a flat door in a staircase: somebody opens, Eszter hands over an envelope"""
    r = np.random.default_rng(sd + 5); k = h / 600; im = grad(h, w, (92, 86, 80), (70, 64, 62)); fl = int(h * 0.90); cv2.rectangle(im, (0, fl), (w, h), (54, 46, 44), -1); cv2.rectangle(im, (0, int(h * .62)), (w, int(h * .635)), (60, 54, 52), -1); cx = w * (0.60 if w > h * 0.9 else 0.64); dw = 128 * k; y0 = h * 0.16; c = DOORC[sd % 6]
    cv2.rectangle(im, (int(cx - dw - 14 * k), int(y0 - 14 * k)), (int(cx + dw + 14 * k), fl), (126, 112, 98), -1); cv2.rectangle(im, (int(cx - dw), int(y0)), (int(cx + dw), fl), (255, 208, 132), -1); cv2.rectangle(im, (int(cx - dw), int(fl - 60 * k)), (int(cx + dw), fl), (214, 160, 96), -1)
    if opened > 0.5: col, hair = RES[(sd * 7 + 1) % 6]; stander(im, cx + 34 * k, fl - 2, 1.42 * k * (0.90 + 0.14 * r.random()), col, -1, hair, arm=(66 + 20 * (1 - hand), -172), bun=sd % 6 == 2)
    ow = 2 * dw * (1 - 0.82 * opened); pg(im, [(cx + dw - ow, y0), (cx + dw, y0), (cx + dw, fl), (cx + dw - ow, fl)], c)
    if opened > 0.9: pg(im, [(cx + dw, y0), (cx + dw + 78 * k, y0 - 26 * k), (cx + dw + 78 * k, fl + 26 * k), (cx + dw, fl)], c); ci(im, cx + dw + 62 * k, h * .55, 7 * k, (230, 200, 110))
    blit(im, text_spr(str(3 + (sd * 13) % 38), 'osw', max(12, int(34 * k)), (236, 226, 200), 600), cx - dw - 46 * k, h * 0.30, 1, 'ct')
    ex = w * (0.30 if w > h * 0.9 else 0.27); s = 1.42 * k; stander(im, ex, fl + 6 * k, s, YEL, 1, HAIR, (44, 58, 88), arm=(78 + 30 * hand, -176), bun=True); pg(im, [(-26, -232), (-84, -236), (-86, -146), (-28, -140)], (34, 66, 120), ex, fl + 6 * k, s); pg(im, [(-26, -272), (-20, -300), (8, -310), (34, -296), (36, -278)], (206, 50, 42), ex, fl + 6 * k, s)
    hx, hy = ex + (92 + 30 * hand) * s, fl + 6 * k - 182 * s; pg(im, [(-26, -16), (30, -20), (32, 16), (-24, 20)], (246, 244, 236), hx, hy, s); li(im, (-26, -16), (4, 4), (180, 174, 160), 2, hx, hy, s); li(im, (30, -20), (4, 4), (180, 174, 160), 2, hx, hy, s)
    return im


def doors(t, T0, push=0.0):
    """one door after the other, every 2.9 seconds"""
    q = max(0, t - T0); n = int(q / 2.9); u = q / 2.9 - n; im = doorpic(W, H, n + 1, ease((u - 0.25) * 3.2), ease(u * 5), t) if not V else None
    if V:
        im = np.zeros((H, W, 3), np.uint8); hh = int(H * 0.50); p = doorpic(W, hh, n + 1, ease((u - 0.25) * 3.2), ease(u * 5), t); y0 = int(H * 0.215); im[:y0] = p[0:1]; im[y0:y0 + hh] = p; im[y0 + hh:] = p[-1:]
    k = max(0, 1 - u * 8); im = (im.astype(np.float32) * 0.80 * (1 - k)).clip(0, 255).astype(np.uint8); return _push(im, push, 0.55)


def photos(t, T0, push=0.0, red=0.0):
    """midnight: every newspaper gets the same pictures"""
    fr = art('pbg', lambda: grad(H, W, (16, 20, 30), (8, 10, 16))).copy(); nx, ny = (3, 6) if V else (6, 4); pw, ph = (330, 236) if V else (300, 214); gx, gy = W / nx, (H * 0.58 if V else H * 0.77) / ny; y0 = H * (0.225 if V else 0.135); rng = np.random.default_rng(77); order = rng.permutation(nx * ny)
    for j, i in enumerate(order):
        a = t - T0 - 0.05 - 5.0 * (1 - (1 - j / (nx * ny)) ** 0.55) * 0.9
        if a <= 0: continue
        p = art('ph%d' % i, lambda i=i: doorpic(pw - 20, ph - 20, i * 5 + 2)); u = ease(a / 0.28); im = np.full((ph, pw, 4), 255, np.uint8); im[..., :3] = (236, 234, 228); im[10:-10, 10:-10, :3] = p; k = max(0, 1 - a / 0.25); im[..., :3] = np.maximum(im[..., :3], int(250 * k)); ang = float(rng.normal()) * 0 + ((i * 37) % 13 - 6) * 0.9
        b = cv2.warpAffine(im, cv2.getRotationMatrix2D((pw / 2, ph / 2), ang, 0.97), (pw, ph), borderValue=(0, 0, 0, 0)); blit(fr, b, int((i % nx + .5) * gx), int(y0 + (i // nx + .5) * gy - 40 * (1 - u)), u, 'cm')
        if red > 0: blit(fr, text_spr(f'#{(i * 397 + 211) % 3500:04d}', 'mono', 20, (255, 90, 76), 500), int((i % nx + .5) * gx) - pw // 2 + 18, int(y0 + (i // nx + .5) * gy) + ph // 2 - 40, red)
    return _push(fr, push, 0.5, 0.08)


# ---- the desk of the prime minister
def desk(t, kind, u, push=0.0):
    fr = art('desk', _desk).copy(); ty = int(H * (0.615 if V else 0.74)); cx = W // 2; br = 2 * math.sin(t * 1.2); s = 2.1 if V else 1.9; Y = ty + 6 + br
    pg(fr, [(-120, 0), (-112, -100), (-66, -142), (66, -142), (112, -100), (120, 0)], (36, 42, 60), cx, Y, s); pg(fr, [(-26, -142), (26, -142), (0, -64)], (236, 238, 242), cx, Y, s); pg(fr, [(-8, -134), (8, -134), (12, -72), (0, -56), (-12, -72)], (120, 34, 44), cx, Y, s); pg(fr, [(-18, -176), (18, -176), (22, -138), (-22, -138)], (196, 152, 124), cx, Y, s)
    pg(fr, [(-38, -232), (38, -232), (40, -190), (20, -160), (-20, -160), (-40, -190)], SKIN, cx, Y, s); pg(fr, [(-42, -206), (-44, -240), (-20, -262), (24, -262), (44, -238), (42, -206), (34, -232), (-32, -234)], (142, 142, 148), cx, Y, s)
    cv2.rectangle(fr, (0, ty), (W, H), (92, 62, 44), -1); cv2.rectangle(fr, (0, ty), (W, ty + 14), (134, 94, 66), -1); [cv2.line(fr, (0, ty + 40 + k * k * 7), (W, ty + 40 + k * k * 7), (82, 54, 38), 3) for k in range(1, 9)]
    fr = (fr.astype(np.float32) * 0.58).astype(np.uint8); cx += 0 if V else 330; fr = light(fr, cx, ty + (90 if not V else 130), 380, 74, (120, 96, 66), 0.8); py = ty + (96 if not V else 140); k = ease(u / 0.35); dz = int((1 - k) * 260); bounce = int(16 * abs(math.sin(min(u, 1.2) * 9)) * math.exp(-u * 4)) if u > 0.3 else 0
    if u > 0 and kind == 'pill':
        cv2.ellipse(fr, (cx, py + 26), (62, 15), 0, 0, 360, (24, 18, 14), -1, cv2.LINE_AA); y = py - dz - bounce; cv2.ellipse(fr, (cx, y + 14), (54, 26), 0, 0, 360, (190, 192, 198), -1, cv2.LINE_AA); cv2.ellipse(fr, (cx, y), (54, 26), 0, 0, 360, (250, 250, 252), -1, cv2.LINE_AA); cv2.line(fr, (cx - 44, y), (cx + 44, y), (196, 198, 206), 4, cv2.LINE_AA)
    if u > 0 and kind == 'boat':
        z = 1.7; y = py + 10 - dz - bounce; pg(fr, [(-120, 22), (120, 22), (90, 34), (-90, 34)], (24, 18, 14), cx, py + 4, z); pg(fr, [(0, -112), (62, -22), (-62, -22)], (250, 248, 240), cx, y, z); pg(fr, [(0, -112), (62, -22), (0, -22)], (222, 218, 206), cx, y, z); pg(fr, [(-128, -40), (0, -14), (128, -40), (74, 22), (-74, 22)], (244, 241, 232), cx, y, z); pg(fr, [(0, -14), (128, -40), (74, 22), (0, 22)], (214, 209, 196), cx, y, z)
        for i in range(4): li(fr, (-62 + 6 * i, -10 + 8 * i), (-12, -4 + 7 * i), (150, 150, 156), 2, cx, y, z)
    return _push(fr, push, 0.62)


def _desk():
    im = grad(H, W, (30, 34, 48), (18, 20, 30)); x0 = int(W * (0.06 if V else 0.12)); fw = int(W * (0.30 if V else 0.17)); y0, y1 = int(H * 0.10), int(H * (0.62 if V else 0.74))
    for k, c in enumerate(HUF): x = x0 + k * fw // 3; cv2.rectangle(im, (x, y0), (x + fw // 3, y1), tuple(int(v * 0.62) for v in c), -1)
    for x in range(x0, x0 + fw, 26): cv2.line(im, (x, y0), (x + 8, y1), (20, 20, 26), 5, cv2.LINE_AA)
    b = im[y0:y1, x0:x0 + fw]; im[y0:y1, x0:x0 + fw] = cv2.GaussianBlur(b, (0, 0), 4); X = int(W * (0.60 if V else 0.68)); im2 = im.copy()
    for k in range(3): cv2.rectangle(im2, (X + k * int(W * .10), y0 + 40), (X + k * int(W * .10) + int(W * .08), y1 - 120), (52, 66, 98), -1)
    return cv2.GaussianBlur(im2, (0, 0), 6)


# ---- the kitchen
KW = (W // 2 - (280 if V else 330), int(H * (0.30 if V else 0.20)), W // 2 + (280 if V else 330), int(H * (0.47 if V else 0.50)))


def _kitchen():
    fl = int(H * (0.74 if V else 0.82)); im = grad(H, W, (74, 66, 50), (104, 92, 68)); 
    for x in range(0, W, 86): cv2.line(im, (x, 0), (x, fl), (88, 78, 58), 2)
    cv2.rectangle(im, (0, fl), (W, H), (66, 46, 36), -1); x0, y0, x1, y1 = KW; v = grad(y1 - y0, x1 - x0, (12, 18, 38), (34, 46, 76)); f = cv2.resize(art('fac0', lambda: _facade(False)), None, fx=0.34, fy=0.34, interpolation=cv2.INTER_AREA); h_ = int((y1 - y0) * 0.72); v[-h_:] = (f[20:20 + h_, 40:40 + v.shape[1]] * 0.8).astype(np.uint8); im[y0:y1, x0:x1] = v; cv2.rectangle(im, (x0 - 10, y0 - 10), (x1 + 10, y1 + 10), (206, 198, 180), 14); cv2.line(im, ((x0 + x1) // 2, y0), ((x0 + x1) // 2, y1), (206, 198, 180), 9)
    for s_ in (-1, 1): X = x0 - 10 if s_ < 0 else x1 + 10; pg(im, [(X, y0 - 20), (X + s_ * -70, y0 - 20), (X + s_ * -30, y1 + 10), (X, y1 + 10)], (188, 92, 78))
    sx = int(W * (0.05 if V else 0.08)); [cv2.rectangle(im, (sx, int(H * (0.33 + .075 * k))), (sx + (150 if V else 260), int(H * (0.33 + .075 * k)) + 10), (92, 64, 44), -1) for k in range(2)]; [cv2.circle(im, (sx + 34 + 46 * k, int(H * 0.33) - 22), 20, ((214, 216, 220), (96, 130, 170))[k % 2], -1, cv2.LINE_AA) for k in range(3 if V else 5)]
    return im


def _sit(kind):
    im = np.zeros((560, 420, 3), np.uint8); m = np.zeros((560, 420, 3), np.uint8)
    def g(q, c): pg(im, q, c); pg(m, q, (255, 255, 255))
    def c_(a, b, r, c): ci(im, a, b, r, c); ci(m, a, b, r, (255, 255, 255))
    if kind == 'gm':
        w_ = (226, 226, 230); g([(80, 560), (92, 340), (142, 280), (244, 280), (296, 340), (312, 560)], (126, 44, 62)); g([(262, 340), (396, 446), (386, 488), (244, 424)], (106, 36, 52)); c_(396, 458, 24, SKIN); g([(172, 240), (228, 240), (232, 292), (168, 292)], SKIN); c_(198, 192, 62, SKIN); g([(136, 214), (130, 150), (170, 112), (236, 112), (262, 160), (222, 152), (176, 166), (162, 226)], w_); c_(134, 132, 32, w_); g([(150, 286), (240, 286), (226, 326), (164, 326)], (220, 208, 190))
        for i in range(3): c_(200, 356 + 50 * i, 6, (230, 210, 170))
    else:
        g([(86, 560), (98, 340), (146, 276), (246, 276), (298, 340), (312, 560)], YEL); g([(92, 420), (308, 420), (310, 446), (90, 446)], (236, 240, 244)); g([(264, 340), (396, 446), (386, 488), (246, 424)], (222, 172, 32)); c_(396, 458, 24, SKIN); g([(172, 236), (228, 236), (232, 290), (168, 290)], SKIN); c_(198, 190, 62, SKIN); g([(134, 214), (130, 140), (176, 98), (240, 104), (262, 156), (214, 152), (176, 172), (168, 236)], HAIR); g([(140, 150), (96, 190), (84, 270), (112, 236), (146, 200)], HAIR)
    return np.dstack([im, m[..., 0]])


def kitchen(t, wash=0.0, push=0.0):
    fr = art('kit', _kitchen).copy(); sc = 1.0 if V else 0.94; ty = int(H * (0.66 if V else 0.76)); pw, ph = int(420 * sc), int(560 * sc); cx = W // 2; off = 430 if V else 580
    for k, (kind, mir) in enumerate((('gm', False), ('es', True))):
        spr = art('sit' + kind, lambda kind=kind: _sit(kind)); x = cx - off if not mir else cx + off - pw; cv2.rectangle(fr, (x + (40 if not mir else pw - 76), ty - int(330 * sc)), (x + (76 if not mir else pw - 40), ty + 230), (74, 50, 36), -1); s = cv2.resize(spr, (pw, ph), interpolation=cv2.INTER_AREA); s = s[:, ::-1] if mir else s; blit(fr, s, x, ty - ph + int(150 * sc) + int(3 * math.sin(t * 1.5 + 2 * k) + 3 * math.sin(t * 5 + k) * (1 - wash)), 1)
    tw = 330 if V else 420; cv2.rectangle(fr, (cx - tw, ty - 10), (cx + tw, ty + 26), (158, 112, 72), -1); cv2.rectangle(fr, (cx - tw, ty + 26), (cx + tw, ty + 40), (108, 74, 48), -1); [cv2.rectangle(fr, (cx + q * (tw - 40) - 14, ty + 40), (cx + q * (tw - 40) + 14, ty + 260), (94, 64, 42), -1) for q in (-1, 1)]
    n = 1 + int(6 * wash)
    for i in range(n): cv2.ellipse(fr, (cx, ty - 14 - 10 * i), (62, 11), 0, 0, 360, (232, 234, 238), -1, cv2.LINE_AA); cv2.ellipse(fr, (cx, ty - 14 - 10 * i), (62, 11), 0, 0, 360, (150, 160, 180), 2, cv2.LINE_AA)
    for q in (-1, 1): cv2.rectangle(fr, (cx + q * (tw - 150) - 14, ty - 48), (cx + q * (tw - 150) + 14, ty - 12), (196, 72, 60) if q < 0 else (70, 124, 170), -1)
    ly = int(H * (0.265 if V else 0.155)); m = np.zeros((H // 4, W // 4), np.float32); cv2.fillPoly(m, [np.array([(cx - 60, ly), (cx + 60, ly), (cx + (560 if V else 780), H), (cx - (560 if V else 780), H)]) // 4], 1.0); m = cv2.resize(cv2.GaussianBlur(m, (0, 0), 16), (W, H))[..., None]
    fr = (fr.astype(np.float32) * (0.44 + 0.60 * m) + np.array([26, 17, 6], np.float32) * m).clip(0, 255).astype(np.uint8); cv2.line(fr, (cx, 0), (cx, ly - 40), (20, 20, 22), 5); pg(fr, [(-28, -44), (28, -44), (78, 0), (-78, 0)], (64, 104, 90), cx, ly); g = np.zeros_like(fr); cv2.ellipse(g, (cx, ly + 4), (56, 14), 0, 0, 360, (255, 220, 150), -1); fr = cv2.add(cv2.add(fr, g), cv2.GaussianBlur(g, (0, 0), 24))
    return _push(fr, push, 0.55)


# ---- the ballot box
def ballot(t, fill, code='md', push=0.0, day=False):
    fr = grad(H, W, (96, 100, 108), (70, 72, 80)) if True else None; fl = int(H * (0.66 if V else 0.80)); cv2.rectangle(fr, (0, fl), (W, H), (92, 72, 56), -1)
    for k in range(3 if V else 5):                                 # voting booths
        x = int(W * (0.02 + (0.34 if V else 0.205) * k)); w = int(W * (0.28 if V else 0.165)); cv2.rectangle(fr, (x, int(H * (.26 if V else .20))), (x + w, fl), (126, 110, 92), -1); cv2.rectangle(fr, (x + 14, int(H * (.28 if V else .23))), (x + w - 14, fl - 90), (58, 78, 120) if code == 'md' else (110, 52, 58), -1)
        for q in range(6): xx = x + 14 + int((w - 28) * (q + .5) / 6 + 4 * math.sin(t * 0.8 + q + k)); cv2.line(fr, (xx, int(H * (.28 if V else .23))), (xx, fl - 90), (46, 62, 98) if code == 'md' else (88, 40, 46), 6)
    fr = cv2.GaussianBlur(fr, (0, 0), 3); cx = W // 2; bw, bh = (270, 420) if V else (270, 400); by = fl + (70 if V else 60); cv2.ellipse(fr, (cx, by + 4), (bw + 60, 30), 0, 0, 360, (54, 42, 34), -1, cv2.LINE_AA); x0, x1, y0 = cx - bw, cx + bw, by - bh
    ov = fr.copy(); cv2.rectangle(ov, (x0, y0), (x1, by), (196, 214, 226), -1); cv2.addWeighted(ov, 0.30, fr, 0.70, 0, fr); r = np.random.default_rng(5); n = 230; lim = by - 20 - (bh - 110) * fill
    for i in range(n):
        yy = by - 22 - (bh - 110) * i / n
        if yy < lim: break
        x = cx + (bw - 62) * (2 * r.random() - 1); a = r.random() * 3; c = int(226 + 24 * r.random()); q = np.array([(-46, -15), (46, -15), (46, 15), (-46, 15)]) @ np.array([[math.cos(a), math.sin(a)], [-math.sin(a), math.cos(a)]]) * (1, 0.62) + (x, yy); cv2.fillPoly(fr, [q.astype(np.int32)], (c, c, c - 8), cv2.LINE_AA); cv2.polylines(fr, [q.astype(np.int32)], True, (160, 164, 172), 1, cv2.LINE_AA)
    cv2.rectangle(fr, (x0, y0), (x1, by), (226, 236, 244), 5, cv2.LINE_AA); cv2.rectangle(fr, (x0 - 14, y0 - 30), (x1 + 14, y0), (52, 64, 92), -1); cv2.rectangle(fr, (cx - 90, y0 - 24), (cx + 90, y0 - 14), (12, 14, 20), -1); fg = flag(code, 84); blit(fr, fg, cx, y0 + 66, 0.95, 'ct')
    n_ = int(t / 1.7); u = t / 1.7 - n_; col = [(150, 62, 50), (52, 92, 130), (70, 110, 80), (126, 44, 62), (90, 92, 104)][n_ % 5]; d = 1 if n_ % 2 else -1; z = ease(min(u * 2.4, 1)) * (1 - ease((u - 0.62) * 3)); hx, hy = cx + d * (40 + 420 * (1 - z)), y0 - 96 - 130 * (1 - z)
    if u < 0.62: py = y0 - 74 + 70 * ease((u - 0.40) * 5); xx = cx if u > 0.36 else hx - d * 40; yy = py if u > 0.36 else hy + 22; c = y0 - 20; h_ = min(56, max(0, c - yy + 30)); cv2.rectangle(fr, (int(xx) - 60, int(yy) - 30), (int(xx) + 60, int(yy) - 30 + int(h_)), (246, 246, 240), -1) if h_ > 2 else None
    pg(fr, [(0, -20), (d * 460, -210), (d * 500, -120), (0, 26)], col, hx, hy); ci(fr, 0, 2, 28, SKIN, hx, hy)
    return _push((fr.astype(np.float32) * (0.72 if not day else 0.86)).astype(np.uint8), push, 0.6)


# ---- the bridge over the Danube, eleven minutes past two
BGY = int(H * (0.60 if V else 0.72))


def _bridge():
    im = np.zeros((H, W, 3), np.uint8); hz = BGY - int(H * 0.06); im[:hz] = grad(hz, W, (5, 9, 20), (22, 34, 56)); r = np.random.default_rng(8)
    for _ in range(260): im[int(hz * .8 * r.random()), int(W * r.random())] = int(70 + 150 * r.random())
    q = [(0, hz)] + [(int(W * i / 16), int(hz - 26 - 20 * math.sin(i * 1.3) - 14 * r.random())) for i in range(17)] + [(W, hz)]; cv2.fillPoly(im, [np.array(q, np.int32)], (10, 15, 24), cv2.LINE_AA); im[hz:] = grad(H - hz, W, (20, 34, 54), (6, 10, 18)); st = (62, 74, 94)
    for a in range(-1, 3):                                       # steel arches
        x0 = int(W * (a * 0.62 - 0.12) if V else W * (a * 0.44 - 0.14)); L = int(W * (0.62 if V else 0.44)); hh = int(H * (0.16 if V else 0.30)); pts = [(x0 + int(L * u), int(BGY - 20 - hh * 4 * u * (1 - u))) for u in np.linspace(0, 1, 40)]; cv2.polylines(im, [np.array(pts)], False, st, 14, cv2.LINE_AA)
        for k in range(1, 12): u = k / 12; x = x0 + int(L * u); y = int(BGY - 20 - hh * 4 * u * (1 - u)); cv2.line(im, (x, y), (x, BGY), (44, 54, 72), 5, cv2.LINE_AA); k < 11 and cv2.line(im, (x, y), (x0 + int(L * (k + 1) / 12), BGY), (34, 42, 58), 3, cv2.LINE_AA)
        cv2.rectangle(im, (x0 - 26, BGY + 50), (x0 + 26, H), (36, 42, 54), -1)
    cv2.rectangle(im, (0, BGY), (W, BGY + 54), (48, 54, 68), -1); cv2.rectangle(im, (0, BGY), (W, BGY + 8), (90, 100, 120), -1)
    return im


def truck(fr, glow, x, y, s, open_=0.0, lamps=1.0):
    """side view, facing right; x = the front bumper"""
    c, c2 = (74, 84, 70), (54, 62, 52); pg(fr, [(-430, -36), (-126, -36), (-126, -218), (-430, -218)], c, x, y, s); [li(fr, (-430 + 38 * k, -218), (-430 + 38 * k, -36), c2, 3, x, y, s) for k in range(1, 8)]
    if open_ > 0:                                                  # the side is rolled up: nothing inside
        hh = 164 * open_; pg(fr, [(-414, -46), (-142, -46), (-142, -46 - hh), (-414, -46 - hh)], (212, 190, 140), x, y, s); pg(fr, [(-414, -46), (-142, -46), (-168, -70), (-388, -70)], (150, 128, 90), x, y, s); hh > 60 and [li(fr, (-388 + 73 * k, -70), (-388 + 73 * k, -46 - hh), (180, 158, 114), 3, x, y, s) for k in range(4)]; pg(glow, [(-414, -46), (-142, -46), (-142, -46 - hh), (-414, -46 - hh)], (70, 56, 30), x, y, s)
    pg(fr, [(-116, -36), (0, -36), (0, -104), (-30, -176), (-116, -176)], c, x, y, s); pg(fr, [(-92, -112), (-22, -112), (-42, -162), (-92, -162)], (150, 176, 196), x, y, s); pg(fr, [(-440, -36), (6, -36), (6, -20), (-440, -20)], (30, 34, 34), x, y, s)
    for wx in (-380, -310, -62): ci(fr, wx, -22, 30, (16, 18, 20), x, y, s); ci(fr, wx, -22, 13, (110, 116, 118), x, y, s)
    if lamps > 0: ci(fr, 0, -56, 11, (255, 246, 214), x, y, s); ci(glow, 0, -56, 40, (190, 170, 120), x, y, s); pg(glow, [(4, -58), (430, -130), (430, 0)], tuple(int(v * lamps) for v in (66, 60, 42)), x, y, s)


def bridge(t, T_IN, T_OPEN, push=0.0):
    fr = art('bridge', _bridge).copy(); glow = np.zeros_like(fr); y = BGY + 6; s = 1.10 if V else 1.12; u = ease((t - T_IN + 1.5) / 4.0); xs = W * (0.40 if V else 0.47) - (1 - u) * W * 0.55; op = ease((t - T_OPEN) / 1.0)
    for k in range(3, 0, -1): truck(fr, glow, xs - k * 475 * s, y, s, 0, 0.8)
    truck(fr, glow, xs, y, s, op, 1.0)
    rng = np.random.default_rng(90); x0 = W * (0.62 if V else 0.60); n = 60 if V else 110
    for i in range(n):                                             # the crowd: back rows first
        z = i / n; x = x0 + 40 + (W - x0 + 60) * rng.random() * (1 if i < n * .85 else 1); yy = y - 34 * (1 - z); c = [(120, 130, 160), (150, 96, 104), (110, 140, 120), (170, 160, 130), (96, 104, 140), (140, 120, 160)][int(rng.integers(6))]; sc = s * (0.60 + 0.14 * rng.random()) * (0.86 + .14 * z); col = tuple(int(v * (0.30 + 0.34 * z)) for v in c); bob = 2 * math.sin(t * 1.7 + i)
        stander(fr, x, yy + bob, sc, col, -1, tuple(int(v * .5) for v in (70, 54, 48)), tuple(int(v * .8) for v in col), arm=(40, -170) if i % 2 else None)
        if i % 2: fx, fy = x - 42 * sc, yy + bob - 186 * sc; f = 0.8 + 0.2 * math.sin(t * 11 + i * 2); cv2.ellipse(fr, (int(fx), int(fy - 8)), (4, 9), 0, 0, 360, (255, 226, 150), -1, cv2.LINE_AA); cv2.circle(glow, (int(fx), int(fy - 8)), 22, (int(170 * f), int(110 * f), int(40 * f)), -1)
    for q in range(2): bx = x0 + W * (0.12 + .16 * q); pg(fr, [(-30, -16), (22, -22), (34, -40), (46, -30), (40, -14), (26, 0), (18, 0), (16, -8), (-20, -6), (-22, 0), (-30, 0)], (120, 92, 66), bx, y + 2, s, -1)          # dogs
    ex = x0 - (12 if not V else 0); stander(fr, ex, y + 8, s * 0.98, YEL, -1, HAIR, (44, 58, 88), arm=(64, -140), bun=True); pg(fr, [(-26, -272), (-20, -300), (8, -310), (34, -296), (36, -278)], (206, 50, 42), ex, y + 8, s * .98, -1)
    bx = ex - 92 * s
    for wx in (-78, 78): cv2.circle(fr, (int(bx + wx * s), int(y + 8 - 48 * s)), int(48 * s), (150, 156, 168), 4, cv2.LINE_AA)
    for a, b in (((-78, -48), (-6, -52)), ((-78, -48), (-34, -112)), ((-6, -52), (-34, -112)), ((-6, -52), (52, -114)), ((-34, -112), (52, -114)), ((78, -48), (50, -134)), ((42, -140), (64, -142))): li(fr, a, b, (206, 54, 46), 6, bx, y + 8, s)
    k = ease((t - T_OPEN + 2.2) / 1.6)                                    # Lena climbs down
    if k > 0: stander(fr, xs + 34 * s - (150 * s) * ease((t - T_OPEN + 1.0) / 1.6), y + 8 - 60 * (1 - k), s * 1.0, (70, 84, 72), -1 if t > T_OPEN - 1.0 else 1, (190, 160, 96), (52, 60, 52), arm=(60, -196) if t > T_OPEN - .4 else None, cap=(52, 62, 54))
    g = cv2.resize(cv2.GaussianBlur(cv2.resize(glow, (W // 4, H // 4)), (0, 0), 6), (W, H)); fr = cv2.add(fr, g); wy = BGY + 54; h_ = min(H - wy, 300); r = fr[wy - h_:wy][::-1]; k_ = np.linspace(.28, 0, h_)[:, None, None]; fr[wy:wy + h_] = (fr[wy:wy + h_].astype(np.float32) + r * k_ * (0.8 + 0.2 * np.sin(np.arange(h_) * 0.35 + t * 3))[:, None, None]).clip(0, 255).astype(np.uint8)
    return _push(fr, push, 0.6)


# ---- the river: Buda on the left, Pest on the right
RY = int(H * (0.605 if V else 0.70))


def _river():
    im = np.zeros((H, W, 3), np.uint8); im[:RY] = grad(RY, W, (6, 10, 24), (30, 40, 66)); r = np.random.default_rng(18); lit = np.zeros_like(im)
    for _ in range(240): im[int(RY * .55 * r.random()), int(W * r.random())] = int(70 + 140 * r.random())
    u = W / 1920 if not V else W / 1300; k = 1.0 if not V else 0.82
    hill = [(0, RY), (0, RY - 286 * k), (W * .10, RY - 292 * k), (W * .27, RY - 280 * k), (W * .315, RY - 170 * k), (W * .345, RY - 40), (W * .36, RY)]; cv2.fillPoly(im, [np.array(hill, np.int32)], (30, 46, 48), cv2.LINE_AA)
    bx, by = W * .03, RY - 316 * k; w_ = W * .24; c = (150, 122, 78); cv2.rectangle(im, (int(bx), int(by - 86 * k)), (int(bx + w_), int(by + 30)), c, -1); pg(im, [(0, 0), (w_, 0), (w_ - 14, -26), (14, -26)], (70, 96, 90), bx, by - 86 * k); mx = bx + w_ / 2; cv2.rectangle(im, (int(mx - 36), int(by - 130 * k)), (int(mx + 36), int(by - 60 * k)), c, -1); cv2.ellipse(im, (int(mx), int(by - 130 * k)), (36, int(46 * k)), 0, 180, 360, (84, 120, 112), -1, cv2.LINE_AA); cv2.line(im, (int(mx), int(by - 176 * k)), (int(mx), int(by - 204 * k)), (84, 120, 112), 4)
    for q in range(int(w_ / 22)): [cv2.rectangle(lit, (int(bx + 8 + q * 22), int(by - 70 * k + j * 36 * k)), (int(bx + 16 + q * 22), int(by - 54 * k + j * 36 * k)), (255, 208, 120), -1) for j in range(3)]
    for q in range(60): x = W * .33 * r.random(); y = RY - 20 - 200 * k * r.random() * (1 - x / (W * .4)); cv2.rectangle(lit, (int(x), int(y)), (int(x) + 5, int(y) + 7), (230, 180, 100), -1)
    px, pw = W * .69, W * .33; c = (196, 176, 140); hh = 128 * k; cv2.rectangle(im, (int(px), int(RY - hh)), (W, RY), c, -1); pg(im, [(0, 0), (pw, 0), (pw, -30 * k), (20, -30 * k)], (112, 62, 56), px, RY - hh)
    for q in range(12): x = px + pw * (q + .3) / 11.5; pg(im, [(-7, 0), (7, 0), (5, -40 * k), (0, -78 * k), (-5, -40 * k)], c, x, RY - hh)
    dx = px + pw * .52; cv2.rectangle(im, (int(dx - 56 * k), int(RY - hh - 96 * k)), (int(dx + 56 * k), int(RY - hh)), c, -1); cv2.ellipse(im, (int(dx), int(RY - hh - 96 * k)), (int(56 * k), int(84 * k)), 0, 180, 360, (142, 70, 60), -1, cv2.LINE_AA); pg(im, [(-9, 0), (9, 0), (0, -90 * k)], (196, 176, 140), dx, RY - hh - 172 * k)
    for q in range(int(pw / 18)): [cv2.rectangle(lit, (int(px + 6 + q * 18), int(RY - hh + 16 + j * 34 * k)), (int(px + 12 + q * 18), int(RY - hh + 34 + j * 34 * k)), (255, 220, 140), -1) for j in range(3)]
    im[RY:] = grad(H - RY, W, (22, 32, 54), (8, 12, 22)); im = np.maximum(im, lit); return cv2.add(im, cv2.GaussianBlur(lit, (0, 0), 7))


def river(t, left=1.0, right=1.0, party=0.0, es=0.0, gm=0.0, push=0.0):
    fr = art('river', _river).copy(); glow = np.zeros_like(fr); dy = RY - int(H * (0.012 if V else 0.02)); x0, x1 = W * .335, W * .705; t0_, t1_ = x0 + (x1 - x0) * .20, x0 + (x1 - x0) * .80; th = H * (0.10 if V else 0.21); st = (128, 132, 140)
    if party > 0:                                                    # fireworks over Pest
        for i in range(7):
            q = (t * 0.55 + i * 0.37) % 1.6; X, Y = W * (.72 + .25 * ((i * 53) % 100) / 100), H * ((.26 if V else .16) + .12 * ((i * 31) % 100) / 100); c = HUF[i % 3]
            if q < 1.1: [cv2.circle(fr, (int(X + math.cos(a) * 120 * ease(q)), int(Y + math.sin(a) * 120 * ease(q) + 46 * q * q)), 3, tuple(int(v * party * (1 - q / 1.1)) for v in c), -1, cv2.LINE_AA) for a in np.linspace(0, math.tau, 26, endpoint=False)]; cv2.circle(glow, (int(X), int(Y)), int(50 + 60 * q), tuple(int(v * .30 * party * (1 - q / 1.1)) for v in c), -1)
    cb = lambda x: dy - th * 0.94 + (th * 0.80) * (1 - ((x - (t0_ + t1_) / 2) / ((t1_ - t0_) / 2)) ** 2)
    pts = [(int(x), int(cb(x))) for x in np.linspace(t0_, t1_, 50)]; cv2.polylines(fr, [np.array(pts)], False, st, 7, cv2.LINE_AA)
    for a, b in ((t0_, x0 - 30), (t1_, x1 + 30)): cv2.line(fr, (int(a), int(dy - th * .94)), (int(b), dy), st, 7, cv2.LINE_AA)
    for x in np.linspace(t0_ + 20, t1_ - 20, 22): cv2.line(fr, (int(x), int(cb(x))), (int(x), dy), (96, 102, 114), 2, cv2.LINE_AA); cv2.circle(fr, (int(x), int(cb(x))), 3, (255, 226, 160), -1, cv2.LINE_AA); cv2.circle(glow, (int(x), int(cb(x))), 9, (90, 66, 30), -1)
    for x in (t0_, t1_): pg(fr, [(-30, 0), (30, 0), (26, -th * 1.04), (-26, -th * 1.04)], (164, 156, 140), x, dy); pg(fr, [(-13, 0), (13, 0), (13, -th * .46), (0, -th * .56), (-13, -th * .46)], (34, 40, 56), x, dy); cv2.rectangle(fr, (int(x - 34), int(dy - th * 1.08)), (int(x + 34), int(dy - th * 1.0)), (186, 178, 160), -1); cv2.rectangle(fr, (int(x - 40), dy + 14), (int(x + 40), dy + int(H * .05)), (110, 106, 98), -1)
    cv2.rectangle(fr, (int(x0 - 20), dy), (int(x1 + 20), dy + 16), (120, 122, 128), -1)
    rng = np.random.default_rng(44)
    for side, amt in ((0, left), (1, right)):                          # the people on the two banks
        for i in range(int(420 * amt)):
            x = (W * .355 * rng.random() if side == 0 else W * (.685 + .315 * rng.random())); z = rng.random(); y = RY + 4 + 40 * z; j = (abs(math.sin(t * 5 + i)) * 9 * party if side else 0) + 1.5 * math.sin(t * 2 + i); c = (((70, 120, 255), (255, 210, 70))[i % 3 == 0] if side == 0 else HUF[i % 3]); k = (0.55 + .45 * math.sin(t * 3 + i * 1.7)) * (0.45 if side == 0 and party > 0 else 1); cv2.circle(fr, (int(x), int(y - j)), 4, tuple(int(v * (0.35 + .65 * k)) for v in c), -1, cv2.LINE_AA); i % 3 == 0 and cv2.circle(glow, (int(x), int(y - j)), 12, tuple(int(v * .30 * k) for v in c), -1)
        for i in range(int(9 * amt)):                                      # flags
            x = (W * (.02 + .034 * i) if side == 0 else W * (.70 + .034 * i)); y = RY + 6; a = 5 * math.sin(t * 3 + i); cv2.line(fr, (int(x), y + 18), (int(x), y - 62), (190, 194, 200), 3)
            if side == 0: pg(fr, [(0, -62), (52, -58 + a), (52, -26 + a), (0, -30)], (30, 66, 170), x, y); ci(fr, 26, -44 + a / 2, 9, (255, 214, 70), x, y); ci(fr, 26, -44 + a / 2, 6, (30, 66, 170), x, y)
            else: [pg(fr, [(0, -62 + 11 * q), (52, -58 + a + 11 * q), (52, -47 + a + 11 * q), (0, -51 + 11 * q)], HUF[q], x, y) for q in range(3)]
    if es > 0:
        s = (0.42 if V else 0.50); mx = (x0 + x1) / 2; gx = x1 + 30 - (x1 + 30 - mx - 34 * s * 2) * gm; pg(glow, [(mx - 20, 0), (mx + 20, 0), (mx + 80, dy), (mx - 80, dy)], tuple(int(v * es) for v in (34, 36, 40))); stander(fr, mx, dy, s, YEL, 1, HAIR, (44, 58, 88), bun=True); gm > 0 and stander(fr, gx, dy + (2 * math.sin(t * 6) if gm < 1 else 0), s * .92, (150, 52, 74), -1, (226, 226, 230), (70, 50, 60), bun=True, arm=(40, -150)); cv2.circle(glow, (int(mx), int(dy - 60)), 60, tuple(int(v * es) for v in (70, 60, 34)), -1)
    fr = cv2.add(fr, cv2.resize(cv2.GaussianBlur(cv2.resize(glow, (W // 4, H // 4)), (0, 0), 5), (W, H))); wy = RY + 50; h_ = min(H - wy, int(H * .28)); r = cv2.GaussianBlur(fr[wy - h_:wy][::-1], (0, 0), 2.2); xs = np.arange(W, dtype=np.float32); mpx = np.repeat(xs[None], h_, 0) + (6 * np.sin(np.arange(h_) * .22 + t * 2.6))[:, None].astype(np.float32); mpy = np.repeat(np.arange(h_, dtype=np.float32)[:, None], W, 1); r = cv2.remap(r, mpx, mpy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    fr[wy:wy + h_] = (fr[wy:wy + h_].astype(np.float32) * .8 + r * np.linspace(.62, .10, h_)[:, None, None]).clip(0, 255).astype(np.uint8); return _push(fr, push, 0.6, 0.09 if es > 0 else 0.05)


# ---- a living room in Russia: the ballet on every channel
def _dancer(fr, x, y, s, a, col=(240, 244, 250)):
    """a dancer in a white tutu; a = the arms"""
    li(fr, (0, 0), (0, -92), col, 7, x, y, s); li(fr, (2, -86), (46 + 10 * a, -58 - 30 * a), col, 7, x, y, s); pg(fr, [(-58, -92), (58, -92), (40, -110), (12, -122), (-12, -122), (-40, -110)], col, x, y, s); pg(fr, [(-11, -118), (11, -118), (13, -164), (-13, -164)], col, x, y, s); ci(fr, 0, -184, 12, (222, 190, 168), x, y, s); ci(fr, 0, -192, 10, (30, 26, 30), x, y, s)
    for d in (-1, 1): li(fr, (d * 10, -158), (d * (44 - 8 * a), -170 - 34 * a), (226, 196, 176), 7, x, y, s); li(fr, (d * (44 - 8 * a), -170 - 34 * a), (d * (26 + 40 * (1 - a)), -196 - 44 * a), (226, 196, 176), 6, x, y, s)


def _swan(fr, x, y, s, d=1):
    c = (244, 247, 252); cv2.ellipse(fr, (int(x), int(y)), (int(46 * s), int(18 * s)), 0, 0, 360, c, -1, cv2.LINE_AA); pg(fr, [(-44, -4), (-66, -22), (-20, -26), (24, -10)], c, x, y, s, d); q = [(34, -4), (50, -26), (40, -48), (46, -64), (62, -62)]; [li(fr, q[i], q[i + 1], c, 9, x, y, s, d) for i in range(4)]; pg(fr, [(62, -68), (82, -58), (62, -56)], (230, 130, 50), x, y, s, d)


def swans(t, on, push=0.0):
    """on = seconds since the ballet began (negative: the news has not started)"""
    fr = grad(H, W, (36, 34, 40), (24, 22, 28)); fl = int(H * (0.66 if V else 0.82)); cv2.rectangle(fr, (0, fl), (W, H), (30, 22, 20), -1)
    for x in range(0, W, 110): [cv2.circle(fr, (x + (55 if (j % 2) else 0), 60 + j * 110), 12, (46, 42, 50), -1, cv2.LINE_AA) for j in range(int(fl / 110))]
    tw, th = (820, 560) if V else (900, 600); x0 = W // 2 - tw // 2; y0 = int(H * (0.27 if V else 0.135)); cv2.rectangle(fr, (x0 - 130, y0 + th + 64), (x0 + tw + 130, fl + 60), (58, 38, 28), -1); cv2.rectangle(fr, (x0 - 46, y0 - 40), (x0 + tw + 46, y0 + th + 64), (66, 48, 38), -1); cv2.rectangle(fr, (x0 - 14, y0 - 12), (x0 + tw + 14, y0 + th + 12), (16, 16, 20), -1)
    sc = np.zeros((th, tw, 3), np.uint8)
    if on < 0: sc[:] = (14, 20, 36); blit(sc, text_spr('21:00', 'osw', 150, (90, 110, 150), 700), tw // 2, th // 2, 1, 'cm')
    else:
        hz = int(th * .52); sc[:hz] = grad(hz, tw, (12, 24, 66), (60, 96, 160)); sc[hz:] = grad(th - hz, tw, (40, 70, 124), (12, 22, 52)); cv2.circle(sc, (int(tw * .74), int(th * .20)), 44, (238, 242, 236), -1, cv2.LINE_AA); g_ = np.zeros_like(sc); cv2.circle(g_, (int(tw * .74), int(th * .20)), 90, (90, 100, 110), -1); sc = cv2.add(sc, cv2.GaussianBlur(g_, (0, 0), 28)); r = np.random.default_rng(6)
        for i in range(16): bx = int(tw * i / 15); pg(sc, [(-26, 0), (26, 0), (0, -70 - 50 * r.random())], (10, 18, 40), bx, hz + 4)
        for i in range(12): yy = hz + 20 + i * 18; xx = tw * .74 + 12 * math.sin(t * 2 + i); cv2.line(sc, (int(xx - 60 + 3 * i), yy), (int(xx + 60 - 3 * i), yy), (130, 160, 196), 2, cv2.LINE_AA)
        for i in range(3): _swan(sc, ((t * 26 + i * 250) % (tw + 160)) - 80, hz + 34 + 14 * i, 0.62 + 0.10 * i)
        a = 0.5 + 0.5 * math.sin(on * 1.5)
        for i, x in enumerate((.18, .34, .50, .66, .82)): _dancer(sc, tw * x + 16 * math.sin(on * 0.75), th * .96 - (8 if i % 2 else 0), 1.02 + (0.16 if i == 2 else 0), a if i % 2 == 0 else 1 - a)
        k = max(0.0, 1 - on / 0.35); sc = (sc.astype(np.float32) * (1 - k) + 235 * k).clip(0, 255).astype(np.uint8)
    sc[::3] = (sc[::3] * 0.86).astype(np.uint8); fr[y0:y0 + th, x0:x0 + tw] = sc; g = np.zeros_like(fr); g[y0:y0 + th, x0:x0 + tw] = sc // 2; f = 0.9 + 0.1 * math.sin(t * 9) * math.sin(t * 2.3); fr = cv2.add(fr, (cv2.resize(cv2.GaussianBlur(cv2.resize(g, (W // 8, H // 8)), (0, 0), 14), (W, H)) * f).astype(np.uint8))
    ty = int(H * (0.735 if V else 0.93)); cv2.rectangle(fr, (0, ty), (W, H), (52, 36, 30), -1); cv2.rectangle(fr, (0, ty), (W, ty + 10), (104, 78, 60), -1); px = int(W * .30); cv2.ellipse(fr, (px, ty + 26), (130, 24), 0, 0, 360, (206, 210, 218), -1, cv2.LINE_AA); cv2.ellipse(fr, (px, ty + 24), (84, 14), 0, 0, 360, (176, 60, 60), -1, cv2.LINE_AA); fx = px + 190; li(fr, (fx, ty + 34), (fx + 150, ty + 24), (190, 194, 202), 6); [li(fr, (fx + 146, ty + 24 + q), (fx + 184, ty + 21 + q), (190, 194, 202), 2.4) for q in (-7, 0, 7)]
    return _push(fr, push, 0.42 if V else 0.40, 0.10)


# ------------------------------------------------------------------ geography: the whole world, not only Europe
for _f in json.load(open(os.path.join(A, 'ne_10m_admin_0_countries.geojson')))['features']:
    _k = _f['properties']['ADM0_A3']
    if _k in COUNTRIES and _k not in ('RUS', 'NOR', 'FRA', 'KAZ', 'IND', 'CHN', 'SAU', 'IRN', 'PAK'): continue
    _g = shape(_f['geometry']).intersection(box(-170, -45, 179.9, 83.5))
    if _g.is_empty: continue
    COUNTRIES[_k] = transform(lambda x, y, z=None: merc(x, y), _g.simplify(0.004, preserve_topology=False))
    if _k not in COUNTRIES_RAW: COUNTRIES_RAW.append(_k)
# Crimea: Natural Earth draws it with Russia; the internationally recognised border is the Ukrainian one
from shapely.ops import unary_union as _uu
_q = [merc(32.2, 46.35), merc(36.75, 44.2)]; _bx = box(min(float(p[0]) for p in _q), min(float(p[1]) for p in _q), max(float(p[0]) for p in _q), max(float(p[1]) for p in _q)); _ps = list(getattr(COUNTRIES['RUS'], 'geoms', [COUNTRIES['RUS']])); _cr = [p for p in _ps if _bx.contains(p.centroid) and _bx.buffer(2).contains(p)]
if _cr: print('Crimea parts', len(_cr)); COUNTRIES['RUS'] = _uu([p for p in _ps if p not in _cr]); COUNTRIES['UKR'] = _uu([COUNTRIES['UKR'].buffer(0.02)] + [p.buffer(0.02) for p in _cr])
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


# ---- parts of countries: Western Australia, Quebec, Alberta, the counties of Hungary
def _adm(fn, want):
    o = {}
    for f in json.load(open(os.path.join(A, fn)))['features']:
        n = f['properties']['name']
        if want(f['properties']):
            g = shape(f['geometry']); o[n] = o.get(n, []) + [np.c_[merc(np.asarray(p.exterior.coords)[:, 0], np.asarray(p.exterior.coords)[:, 1])] for p in getattr(g, 'geoms', [g]) if p.area > 0.002]
    return o


ADM = _adm('adm1_50.geojson', lambda p: p['name'] in ('Western Australia', 'Alberta') or p['name'].startswith('Qu\u00e9bec')); ADM['Quebec'] = ADM.pop('Qu\u00e9bec')
HUC = _adm('hun_adm1.geojson', lambda p: True)
AUSS = _adm('adm1_50.geojson', lambda p: p['adm0_a3'] in ('AUS', 'CAN'))


def scr_arr(arrs, c):
    return [np.round(np.c_[(q[:, 0] - c[0]) * c[2] + W / 2, (q[:, 1] - c[1]) * c[2] + H * FY]).astype(np.int32) for q in arrs]


def fill_arr(fr, glow, arrs, c, col, a, edge=2):
    ps = scr_arr(arrs, c); ov = fr.copy(); cv2.fillPoly(ov, ps, col, cv2.LINE_AA); cv2.addWeighted(ov, a, fr, 1 - a, 0, fr)
    if edge: cv2.polylines(fr, ps, True, col, edge, cv2.LINE_AA); cv2.polylines(glow, ps, True, tuple(int(v * .45) for v in col), edge + 1, cv2.LINE_AA)
# ------------------------------------------------------------------ frame
FACTOR = {'seven': 0.55, 'article': 0.30, 'waus': 0.8, 'voyage': 0.5, 'base': 0.30, 'ukr94': 0.40, 'bud94': 0.16, 'moldova': 0.45, 'mcount': 0.30, 'next': 0.40, 'convoy': 0.24, 'quebec': 0.55, 'clear': 0.45, 'alberta': 0.5, 'count': 0.10, 'moscow': 0.40, 'poll': 0.45}
FEDS = ('seven', 'article', 'base', 'next', 'convoy', 'count', 'moscow', 'poll')
REALS = ('waus', 'voyage', 'ukr94', 'bud94', 'moldova', 'mbox', 'mcount', 'quebec', 'clear', 'alberta')


def fills_for(t, sid):
    HU = {'HUN'}
    if sid == 'seven': return [(FED, BLUE, 0.30), ({'RUS'}, REDC, 0.26)]
    if sid in ('article', 'base', 'convoy'): return [(FED - HU, BLUE, 0.20), (HU, LEAV, 0.20)]
    if sid == 'waus': return [({'AUS'}, (70, 110, 90), 0.35)]
    if sid == 'voyage': return [({'AUS'}, (70, 110, 90), 0.35), ({'GBR'}, REDC, 0.50 + 0.2 * fade_in(t, T_LET, 0.4))]
    if sid == 'ukr94': return [({'UKR'}, GOLD, 0.26), ({'RUS'}, REDC, 0.26)]
    if sid == 'bud94': return [(HU, LEAV, 0.10)]
    if sid == 'moldova': return [({'MDA'}, STAY, 0.55), ({'RUS'}, REDC, 0.30)]
    if sid == 'mcount': return [({'MDA'}, STAY, 0.30)]
    if sid == 'next': return [({'MDA'}, STAY, 0.45 * (1 - fade_in(t, W_('n26', 'another', 0.45), 0.6))), (HU, LEAV, 0.42 * fade_in(t, W_('n26', 'another', 0.45), 0.6))]
    if sid in ('quebec', 'clear', 'alberta'): return [({'CAN'}, REDC, 0.20)]
    if sid == 'count': return [(FED - HU, BLUE, 0.14)]
    if sid == 'moscow': return [(FED - HU, BLUE, 0.26), ({'RUS'}, REDC, 0.36), (HU, LEAV, 0.42)]
    if sid == 'poll': return [(FED - HU, BLUE, 0.28), ({'RUS'}, REDC, 0.28), (HU, LEAV if int(t * 1.2) % 2 else BLUE, 0.50)]
    return []


def pushk(t, sid):
    o = next(s for s in SCENES if s['id'] == sid); return ease(min(1, max(0, (t - o['t0']) / (o['t1'] - o['t0']))))


def drawn(t, sid):
    p = pushk(t, sid)
    if sid == 'open': return stairs(t, ease((t - W_('c0b', 'opens', 0.45)) / 0.8), p)
    if sid == 'ride': return street(t, day=True, push=p)
    if sid == 'pill': return desk(t, 'pill', t - T_PILL, p)
    if sid == 'night': return street(t, push=p)
    if sid == 'doors': return doors(t, S('n18') - 0.1, p)
    if sid == 'kitchen': return kitchen(t, ease((t - W_('n20', 'wash', 0.75)) / 2.0), p)
    if sid == 'mbox': return ballot(t, 0.35 + 0.35 * p, 'md', p)
    if sid == 'bridge': return bridge(t, T_STOP - 2.2, T_OPENT, p)
    if sid == 'day': return street(t, True, True, True, False, p) if t < W_('n41', 'One', 0.38) else ballot(t, 0.55 + 0.35 * p, 'hu', p, True)
    if sid == 'river': return river(t, 1, 1, 1 - 0.6 * fade_in(t, W_('n44', 'other', 0.45), 1.2), push=p)
    if sid == 'stairs': return stairs(t, ease((t - T_ENV) / 0.8), p)
    if sid == 'photos': return photos(t, T_MID - 0.2, p, fade_in(t, W_('n50', 'found', 0.25), 0.5))
    if sid == 'boat': return desk(t, 'boat', t - T_BOAT, p)
    if sid == 'river2': return river(t, 1, 1, 0, fade_in(t, S('n53'), 0.8), ease((t - T_GM) / max(1.5, S('gm2') - T_GM + 0.4)), p)
    if sid == 'swans': return swans(t, t - T_BALLET + 0.3, p)


def render(t):
    sc = next((s for s in SCENES if s['t0'] <= t < s['t1']), SCENES[-1])
    if sc.get('card'):
        return render_card(t, sc)
    sid = sc['id']; c = sc['a']
    if sid in ART:
        fr = drawn(t, sid)
        if sid == 'photos' and t < S('n50'):                          # alarm: the edges breathe red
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
        fr = (np.clip(fr.astype(np.float32) / 255 + L, 0, 1) * 255).astype(np.uint8)
        cv2.polylines(fr, scr_polys(ALL, c), True, BORDER, 1, cv2.LINE_AA)
        glow = np.zeros_like(fr)
        if sid in FEDS:                                              # the border of the Federation
            ps = scr_polys(FED, c)
            cv2.polylines(fr, ps, True, (130, 175, 255), 2, cv2.LINE_AA); cv2.polylines(glow, ps, True, (48, 88, 184), 3, cv2.LINE_AA)
        scene_fx(fr, glow, sid, t, c)
        fr = cv2.add(fr, cv2.GaussianBlur(glow, (0, 0), 9 if V else 8))
        fr = rotate(fr, scene_angle(sc, t))
    dim = {'mcount': 0.15, 'clear': 0.25}.get(sid, 0.0)
    if dim > 0: fr = (fr.astype(np.float32) * (1 - dim)).astype(np.uint8)
    if sid in REALS:                                                 # real history: slightly desaturated
        g = fr.mean(2, keepdims=True); fr = (fr.astype(np.float32) * 0.70 + g * np.array([1.06, 1.0, 0.90], np.float32) * 0.30).clip(0, 255).astype(np.uint8)
    fr = (fr.astype(np.float32) * VIG).astype(np.uint8)
    overlays(fr, t, sid, c)
    return fr


UA_D = [(24.7, 49.2), (30.9, 48.1), (32.1, 46.9), (26.9, 49.4), (34.6, 48.5), (28.6, 50.3), (33.4, 49.6)]                      # schematic depots
TRAINS = [((26.9, 49.4), (39.0, 53.2)), ((30.9, 48.1), (44.6, 51.5)), ((34.6, 48.5), (47.5, 54.0)), ((28.6, 50.3), (36.2, 55.5))]
MD_P = [(27.9, 47.75), (28.3, 47.2), (28.86, 47.01), (28.2, 46.3), (28.8, 46.0), (27.3, 48.1), (29.2, 46.9), (28.6, 46.6), (29.6, 46.85)]
ORDER = ['Szabolcs-Szatmár-Bereg', 'Békés', 'Nógrád', 'Heves', 'Jász-Nagykun-Szolnok', 'Hajdú-Bihar', 'Borsod-Abaúj-Zemplén', 'Somogy', 'Tolna', 'Bács-Kiskun', 'Zala', 'Fejér', 'Baranya', 'Komárom-Esztergom', 'Vas', 'Veszprém', 'Csongrád', 'Gyor-Moson-Sopron', 'Pest', 'Budapest']
STAYC = ('Budapest', 'Pest', 'Gyor-Moson-Sopron', 'Csongrád', 'Veszprém', 'Vas', 'Komárom-Esztergom')


def leave_pct(t):
    """the count of 15 June 2036 (invented)"""
    a, b, c_, d = S('n42') + 0.3, W_('n42', 'ten', 0.45), W_('n42', 'cities', 0.68), W_('n42', 'eleven', 0.80)
    return float(np.interp(t, [a, a + 1.2, b, b + 0.8, c_, d + 0.8, S('n43'), T_LAST, T_LAST + 0.4], [54.1, 53.0, 52.7, 52.0, 51.4, 50.0, 49.99, 49.99, 50.03]))


def scene_fx(fr, glow, sid, t, c):
    BL, RD = (60, 130, 245), RED_
    def pt(p, txt, side='r', col=BL, sz=P - 2, a=1.0):
        x, y = scr(*p, c)
        if a > 0 and on_screen(x, y): pin(fr, x, y, txt, sz, side, color=col, alpha=a)
        return x, y
    if sid == 'seven':
        for i, k in enumerate(SEVN):
            a = fade_in(t, W_('n1', 'Seven', 0.72) - 0.2 + (0.13 * i if k != 'HUN' else W_('n1', 'Hungary', 0.88) - W_('n1', 'Seven', 0.72)), 0.25)
            if a <= 0: continue
            ov = fr.copy(); cv2.fillPoly(ov, scr_polys({k}, c), LEAV, cv2.LINE_AA); q = (0.42 if k != 'HUN' else 0.80) * a; cv2.addWeighted(ov, q, fr, 1 - q, 0, fr); x, y = scr(*CAP[k], c)
            if k != 'HUN': blit(fr, text_spr('NO', 'osw', 34 if V else 30, (255, 255, 255), 700, stroke=3), x, y, a, 'cm')
            else: pin(fr, x, y, 'HUNGARY', P + 6, 'r', color=LEAV, alpha=a); pulse(fr, x, y, t, LEAV, 90, 2)
        for i, k in enumerate(sorted(FED)): a = fade_in(t, W_('n1', 'Twenty-one', 0.52) - 0.2 + 0.05 * i, 0.2); x, y = scr(*CAP[k], c); a > 0 and k not in SEVN and dot(fr, glow, x, y, 6, tuple(int(v * a) for v in EUC), 0.8)
    if sid in ('article', 'base'):
        pt(BUDA, 'BUDAPEST', 't', LEAV, P)
        if sid == 'base':
            a = fade_in(t, W_('n10', 'bunker', 0.70) - 0.3, 0.4); x, y = pt(BASE, 'AIR BASE (INVENTED BUNKER)', 'r' if not V else 'b', RD, P - 2, a)
            for i in range(4): k = fade_in(t, W_('n10', 'Four', 0.42) + 0.18 * i, 0.25); xx, yy = x + (i - 1.5) * 44, y - 54; k > 0 and (cv2.circle(fr, (int(xx), int(yy)), 15, tuple(int(v * k) for v in GOLD), -1, cv2.LINE_AA), cv2.circle(glow, (int(xx), int(yy)), 26, tuple(int(v * .4 * k) for v in GOLD), -1), blit(fr, text_spr(str(i + 1), 'osw', 22, (20, 16, 6), 700), xx, yy, k, 'cm'))
            if t > S('n11'): pulse(fr, x, y - 54, t, GOLD, 130, 3)
    if sid == 'waus':
        for n, q in AUSS.items(): cv2.polylines(fr, scr_arr(q, c), True, (110, 124, 140), 1, cv2.LINE_AA)
        a = fade_in(t, W_('n6', 'Western', 0.42), 0.5); go = fade_in(t, W_('n6', 'go', 0.95) - 0.2, 0.4)
        if a > 0: fill_arr(fr, glow, ADM['Western Australia'], c, LEAV, 0.30 * a + 0.30 * go, 3)
        pt(PERTH, 'PERTH', 'l' if not V else 'b', LEAV, P, a); pt(CANB, 'CANBERRA', 'b', WHT, P - 4)
    if sid == 'voyage':
        fill_arr(fr, glow, ADM['Western Australia'], c, LEAV, 0.42, 2); pt(PERTH, 'PERTH', 'b', LEAV, P); pt(LOND, 'LONDON', 't' if V else 'l', RD, P); u = ease((t - S('n7') - 0.2) / 6.0); way = [PERTH, (92, -10), (70, 8), (50, 13.0), (42.5, 13.0), (33.5, 28), (32.5, 31.8), (14, 35.5), (-5.6, 35.9), (-10.5, 43), LOND]; q = np.array([scr(*p, c) for p in way], float); d_ = np.r_[0, np.cumsum(np.hypot(*(q[1:] - q[:-1]).T))]; s_ = np.linspace(0, d_[-1], 160); pth = np.c_[np.interp(s_, d_, q[:, 0]), np.interp(s_, d_, q[:, 1])]; m = max(2, int(159 * u)); dashed(fr, [tuple(p) for p in pth[:m:2]], GOLD, 4, 9); dot(fr, glow, *pth[m - 1], 9, GOLD, 1.0)
        if u < 1: shipicon(fr, pth[m - 1][0], pth[m - 1][1] - 26, 20, WHT, -1)
    if sid == 'ukr94':
        pt(KYIV, 'KYIV', 't', GOLD, P); pt(MOSCOW, 'MOSCOW', 'r', RD, P); left = fade_in(t, W_('n13', 'gave', 0.18), 0.5); gone = fade_in(t, W_('n13', 'reached', 0.85), 0.6)
        for i, p in enumerate(UA_D):
            k = fade_in(t, W_('n12', 'nineteen', 0.50) + 0.1 * i, 0.2) * (1 - gone); x, y = scr(*p, c); k > 0 and (dot(fr, glow, x, y, 11, tuple(int(v * k) for v in GOLD), 1.0), pulse(fr, x, y, t + i, tuple(int(v * k) for v in GOLD), 46, 1))
        if left > 0:
            u = np.clip((t - W_('n13', 'last', 0.68)) / 3.4, 0, 1)
            for i, (a, b) in enumerate(TRAINS): track(fr, glow, c, a, b, 0.25 + 0.75 * ease(u - 0.06 * i) if u > 0 else 0.25 * left, GOLD, 0.05, 4, 9)
    if sid == 'bud94': x, y = pt(BUDA, 'BUDAPEST', 'b' if V else 'l', LEAV, P + 4); t > W_('n14', 'Budapest', 0.92) - 0.2 and t < S('n15') and pulse(fr, x, y, t, GOLD, 160, 3)
    if sid == 'moldova':
        pt(MOSCOW, 'MOSCOW', 't', RD, P); pt(CHIS, 'MOLDOVA', 'l' if not V else 'b', STAY, P); T0 = W_('n22', 'thirty-nine', 0.22)
        if t > T0:
            for i, p in enumerate(MD_P):
                pth = bez(scr(*MOSCOW, c), scr(*p, c), 0.10 + 0.035 * (i % 5) * (1 if i % 2 else -1), 60); a = fade_in(t, T0 + 0.12 * i, 0.4); cv2.polylines(fr, [pth.astype(np.int32)], False, tuple(int(v * .55 * a) for v in GOLD), 2, cv2.LINE_AA)
                for j in range(3): q = ((t - T0) * 0.42 + j / 3 + i * 0.11) % 1; x, y = pth[int(59 * q)]; a > 0.5 and dot(fr, glow, x, y, 6, GOLD, 1.0)
    if sid == 'mcount':
        pt(CHIS, 'CHIȘINĂU', 'l' if not V else 'b', STAY, P); T0 = W_('n24', 'abroad', 0.42) - 0.4
        if S('n24') < t < S('n25'):
            for i in range(16): a = i * math.tau / 16; q = np.clip((t - T0 - 0.05 * i) / 1.5, 0, 1); x, y = scr(*CHIS, c); r = 760 * (1 - ease(q)); 0 < q < 1 and dot(fr, glow, x + r * math.cos(a), y + r * math.sin(a) * .7, 7, EUC, 1.0)
    if sid == 'next': pt(BUDA, 'HUNGARY', 't', LEAV, P + 4, fade_in(t, W_('n26', 'another', 0.45), 0.4)); pt(CHIS, 'MOLDOVA', 'b', STAY, P)
    if sid == 'convoy':
        pt(BASE, 'AIR BASE', 'r' if not V else 'b', RD, P); pt(BUDA, 'BUDAPEST', 't', LEAV, P - 4); pt(BRDG, 'BRIDGE OVER THE DANUBE', 't' if not V else 'b', WHT, P - 4, fade_in(t, S('n28'), 0.4)); q = np.array([scr(*p, c) for p in (BASE, (19.45, 46.86), (19.2, 46.87), BRDG, (18.4, 46.6), (17.6, 46.45), (16.8, 46.45), SLO)], float); d_ = np.r_[0, np.cumsum(np.hypot(*(q[1:] - q[:-1]).T))]; lb = d_[3]; at = lambda s: (np.interp(s, d_, q[:, 0]), np.interp(s, d_, q[:, 1])); dashed(fr, [at(s) for s in np.linspace(0, d_[-1], 40)], (150, 160, 178), 3, 8); u = lb * (0.02 + 0.90 * ease((t - S('n27') - 0.5) / (S('n30') - S('n27'))))
        for i in range(12): s = u - i * 13; x, y = at(max(0, s)); s > 0 and (cv2.circle(fr, (int(x), int(y)), 6, GOLD if i == 0 else (222, 228, 236), -1, cv2.LINE_AA), cv2.circle(glow, (int(x), int(y)), 12, (120, 100, 50), -1))
        k = (t - T_MSG) / 1.3
        if k > 0:                                                    # every phone in the country lights up
            r = np.random.default_rng(29); x0, y0 = at(u); ps = scr_polys({'HUN'}, c); big = max(ps, key=cv2.contourArea); bx, by, bw, bh = cv2.boundingRect(big); n = 0
            while n < 420:
                x, y = bx + bw * r.random(), by + bh * r.random(); z = r.random()
                if cv2.pointPolygonTest(big.astype(np.float32), (x, y), False) < 0: continue
                n += 1; d = np.hypot(x - x0, y - y0) / max(bw, 1); a = min(1, max(0, (k - d * 1.4) * 4)); a > 0 and on_screen(x, y) and (cv2.rectangle(fr, (int(x) - 4, int(y) - 7), (int(x) + 4, int(y) + 7), tuple(int(v * a * (.6 + .4 * z)) for v in (255, 236, 190)), -1), cv2.circle(glow, (int(x), int(y)), 12, tuple(int(v * a * .30) for v in (255, 170, 80)), -1))
            if k < 3: cv2.circle(fr, (int(x0), int(y0)), int(bw * k * .7), tuple(int(v * max(0, 1 - k / 3)) for v in (255, 150, 90)), 4, cv2.LINE_AA)
    if sid in ('quebec', 'clear', 'alberta'):
        for n, q in AUSS.items(): cv2.polylines(fr, scr_arr(q, c), True, (120, 128, 146), 1, cv2.LINE_AA)
        if sid != 'alberta': fill_arr(fr, glow, ADM['Quebec'], c, EUC, 0.34, 3)
        if sid == 'quebec': pt(QUEB, 'QUEBEC', 'r' if not V else 'b', EUC, P); pt(OTTA, 'OTTAWA', 'l' if not V else 'b', WHT, P - 6)
        if sid == 'alberta': fill_arr(fr, glow, ADM['Alberta'], c, LEAV, 0.36, 3); pt(EDMO, 'ALBERTA', 'l' if not V else 'b', LEAV, P)
    if sid == 'count':
        T1, T2 = S('n42') + 0.2, W_('n42', 'eleven', 0.80); n = len(ORDER); alln = [k for k in HUC if k not in ORDER]
        ps = scr_polys({'HUN'}, c); ov = fr.copy(); cv2.fillPoly(ov, ps, (40, 46, 60), cv2.LINE_AA); cv2.addWeighted(ov, 0.8, fr, 0.2, 0, fr)
        for i, k in enumerate(ORDER):
            a = fade_in(t, T1 + (T2 - T1) * (i / n) ** 0.9, 0.35)
            if a > 0: fill_arr(fr, glow, HUC[k], c, STAY if k in STAYC else LEAV, 0.62 * a, 0)
        for k in alln:                                               # the big towns come last
            a = fade_in(t, W_('n42', 'cities', 0.68) + 0.05 * alln.index(k), 0.3); a > 0 and fill_arr(fr, glow, HUC[k], c, STAY if k not in ('Hódmezôvásárhely', 'Salgótarján', 'Békéscsaba', 'Dunaújváros') else LEAV, 0.75 * a, 0)
        for k, q in HUC.items(): cv2.polylines(fr, scr_arr(q, c), True, (14, 18, 26), 2, cv2.LINE_AA)
        x, y = scr(20.95, 48.05, c)
        if t > S('n43') - 0.1: pulse(fr, x, y, t, WHT, 110, 3); dot(fr, glow, x, y, 9, WHT if t < T_LAST else LEAV, 1.4); pin(fr, x, y, 'THE LAST VILLAGE', P, 't', color=RD, alpha=fade_in(t, S('n43'), 0.3))
        if t < S('n43'): pt(BUDA, 'BUDAPEST', 't', STAY, P - 2)
    if sid == 'moscow': x, y = pt(MOSCOW, 'MOSCOW', 'r' if not V else 't', RD, P + 4); pulse(fr, x, y, t, RD, 150, 3); pt(BUDA, 'BUDAPEST', 'b', LEAV, P)
    if sid == 'poll': pt(BUDA, 'BUDAPEST', 'b', LEAV, P); pt(LUXB, 'LUXEMBOURG', 't', EUC, P - 6)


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

if not os.path.exists(os.path.join(HERE, 'assets/flags/fed.png')): Image.fromarray(_fed_sprite()[:, :, :3]).save(os.path.join(HERE, 'assets/flags/fed.png'))


# ------------------------------------------------------------------ overlays of episode 14
def split(fr, t, a, title, note, l1, v1, c1, l2, c2, foot=None, y=None, dec=2):
    """two sides of one vote, with the 50% line"""
    if a <= 0: return
    w, h = (1000, 330) if V else (780, 300); x, y = panel(fr, w, h, a, c1 if v1 >= 50 else c2, title, note, y); v2 = 100 - v1; X = x + 24 + (w - 48) * v1 / 100; yy = y + h - 104
    blit(fr, text_spr(f'{v1:.{dec}f}%', 'osw', 92 if V else 84, c1, 700), x + 24, y + 62, a); blit(fr, text_spr(f'{v2:.{dec}f}%', 'osw', 92 if V else 84, c2, 700), x + w - 24, y + 62, a, 'rt')
    rect(fr, x + 24, yy, X - 2, yy + 44, c1, a); rect(fr, X + 2, yy, x + w - 24, yy + 44, c2, a); rect(fr, x + w / 2 - 2, yy - 14, x + w / 2 + 2, yy + 58, (255, 255, 255), a)
    blit(fr, text_spr(l1, 'osw', 28, (12, 14, 20), 700), x + 38, yy + 22, a, 'lm'); blit(fr, text_spr(l2, 'osw', 28, (12, 14, 20), 700), x + w - 38, yy + 22, a, 'rm')
    if foot: blit(fr, text_spr(foot, 'mono', 22 if V else 20, (190, 196, 206), 500), x + w / 2, y + h - 38, a, 'ct')


def paper(fr, t, title, sub, items, marks, a, stamp=None, stamp_t=1e9):
    if a <= 0: return
    n = len(items); step = 108 if V else 92; w, h = (900, 190 + step * n) if V else (760, 190 + step * n); x, y = ((W - w) // 2 if V else W - w - 50), (510 if V else 215)
    rect(fr, x + 14, y + 14, x + w + 14, y + h + 14, (0, 0, 0), 0.5 * a); rect(fr, x, y, x + w, y + h, (236, 232, 222), a); ink, grey = (30, 30, 34), (90, 90, 96); blit(fr, text_spr(title, 'osw', 48, ink, 700), x + 50, y + 34, a); blit(fr, text_spr(sub, 'mono', 20, grey, 500), x + 52, y + 104, a)
    for i, it in enumerate(items):
        k = fade_in(t, marks[i], 0.3)
        for j, l_ in enumerate(wrap(it, 'mont', 32, w - 110)[:2]): blit(fr, text_spr(l_, 'mont', 32, ink, 800), x + 56, y + 158 + i * step + j * 40, a * k)
    if t >= stamp_t and stamp:
        s_ = Image.new('RGBA', (620, 190), (0, 0, 0, 0)); d = ImageDraw.Draw(s_); d.rectangle([12, 12, 608, 178], outline=(200, 25, 25, 255), width=10); d.text((310, 92), stamp, font=font('osw', 92, 700), fill=(200, 25, 25, 255), anchor='mm'); blit(fr, np.array(s_.rotate(9, expand=True, resample=Image.BICUBIC)), x + w // 2, y + h // 2 + 50, a * fade_in(t, stamp_t, 0.2), 'cm')


def numbox(fr, t, a, title, note, val, foot, col, y=None):
    if a <= 0: return
    w, h = (900, 280) if V else (700, 270); x, y = panel(fr, w, h, a, col, title, note, y); blit(fr, text_spr(val, 'osw', 132, (255, 255, 255), 700), x + 26, y + 58, a); blit(fr, text_spr(foot, 'mono', 22, (205, 210, 220), 500), x + 28, y + h - 42, a)


def mid_title(fr, l1, l2, a):
    if a <= 0: return
    if V: return big_title(fr, l1, l2, a, 485)
    blit(fr, text_spr(l1, 'osw', 104, (255, 255, 255), 700, stroke=4), W // 2, 170, a, 'ct'); blit(fr, text_spr(l2, 'osw', 80, (235, 64, 52), 700, stroke=4), W // 2, 298, a, 'ct')


def _qc(t): return float(np.interp(t, [W_('n36', 'yes', 0.05), W_('n36', 'no', 0.18), W_('n36', 'yes', 0.28, 2), W_('n36', 'end', 0.40), W_('n36', 'together', 0.5)], [53.4, 48.9, 50.6, 49.6, 49.42]))
def _md(t): return float(np.interp(t, [S('n24'), W_('n24', 'hours', 0.2), W_('n24', 'abroad', 0.42), W_('n24', 'wins', 0.55)], [44.0, 45.5, 47.5, 50.35]))


POLL = [('1', 'YES, IT IS OUT', 'A vote is a vote', LEAV), ('2', 'NO, IT STAYS', 'You cannot buy a door', EUC), ('3', 'VOTE AGAIN', 'And count every hand', (110, 220, 140))]
NOTE_MD = [(W_('n22', 'police', 0.05) + 0.6, 'REAL', '25 OCT 2024', 'Moldovan police', 'About 138,000 people got the money. Paid by bank app, or by couriers.', AMBER)]
NOTE_FN = [(S('n25') + 0.5, 'REAL', '31 MAR 2026', 'Drochia court', '10,000 lei, sent by app to a 69-year-old voter. The fine: 37,500 lei.', AMBER)]
NOTE_CV = [(T_MSG, 'UNKNOWN SENDER', '01:51', 'They are stealing our bombs', 'Twelve trucks. This is the road. Send it to everybody.', RED_)]
NOTE_CV2 = NOTE_CV + [(T_MSG + 1.1, 'FAMILY GROUP', '01:52', 'Mum', 'Are you awake?? Look at this map', AMBER), (T_MSG + 2.0, 'NEIGHBOURS', '01:53', 'We are going to the bridge', 'Bring candles.', (110, 220, 140))]
NOTE_SW = [(W_('n55', '1982', 0.45), 'HISTORY · REAL', 'NOV 1982', 'Soviet television', 'Music and ballet instead of the usual programme.', GREEN), (W_('n55', '1984', 0.55), 'HISTORY · REAL', 'FEB 1984', 'Soviet television', 'Again.', GREEN), (W_('n55', '1985', 0.65), 'HISTORY · REAL', 'MAR 1985', 'Soviet television', 'And again.', GREEN)]


def overlays(fr, t, sid, c):
    global RADIO_TAG
    wall = any(S(ids[0]) - 0.35 <= t <= E(ids[-1]) + 0.35 for ids in GRIDS.values()); yb = 540 if V else 330; ya = 485 if V else 190; cn = lambda l1, l2, t0, t1: mid_title(fr, l1, l2, _win(t, t0, t1))
    bt = lambda l1, l2, t0, t1, y=None: big_title(fr, l1, l2, _win(t, t0, t1), y or yb)
    ns = lambda items, t1: notif_stack(fr, t, items if not PART else [(max(i[0], PARTS[PART][0] + 2.4),) + i[1:] for i in items], t1)
    if sid == 'open':
        bt('HUNGARY', 'LEAVES EUROPE', W_('c0a', 'Hungary', 0.45), W_('c0a', 'three', 0.65), ya); bt('3,412', 'VOTES', W_('c0a', 'three', 0.65) + 0.1, S('c0b') + 0.2, ya); bt('SINCE APRIL', 'THOUSANDS' if V else 'THOUSANDS OF ENVELOPES', W_('c0b', 'thousands', 0.60), S('c0d') - 0.1, ya)
    if sid == 'seven': bt('21 VOTED', '7 SAID NO', W_('n1', 'Seven', 0.72), S('n2') - 0.05, 500 if V else None)
    if sid == 'ride': bt('400 BOXES', 'IODINE PILLS', W_('n2', 'four', 0.18), W_('n2', 'may', 0.38), ya); bt('ESZTER', 'THE LAST VOTE OF 2033' if not V else 'THE LAST VOTE', W_('n2', 'Three', 0.48), S('n3') - 0.05, ya)
    if sid == 'pill': bt('ONE PILL', 'ON THE TABLE', T_PILL + 0.4, S('hu1') - 0.3, ya)
    if sid == 'article': paper(fr, t, 'ARTICLE 40', 'CONSTITUTION OF THE FEDERATION · 2033 · SIMULATED', ['1. One more vote.', '2. Two years of waiting.', '3. The country is out.'], [W_('n4', 'more', 0.50), W_('n4', 'years', 0.62), W_('n4', 'out', 0.75)], _win(t, W_('n4', 'Article', 0.28), S('ch2') - 0.05), 'NEVER USED', S('n5') + 0.8)
    if sid == 'waus': split(fr, t, _win(t, W_('n6', 'Two', 0.72), S('n7') - 0.05), 'LEAVE AUSTRALIA?', 'REAL · 8 APRIL 1933', 'YES', 50 + 16.23 * ease((t - W_('n6', 'Two', 0.72)) / 1.2), LEAV, 'NO', (150, 160, 178)); bt('1933', 'WESTERN AUSTRALIA', S('n6') + 1.2, W_('n6', 'Two', 0.72) - 0.1)
    if sid == 'voyage': bt('A LETTER', 'TO THE KING', W_('n7', 'king', 0.5), S('n8') - 0.05, None if V else 640); bt('WE COULD', 'BUT WE WILL NOT', T_LET, S('n9') - 0.05, None if V else 640); bt('WINNING', 'IS THE EASY PART', W_('n9', 'Winning', 0.55), S('ch3') - 0.05, None if V else 640)
    if sid == 'base': bt('4 BOMBS', '1 HOUR FROM BUDAPEST', W_('n10', 'Four', 0.42), S('n11') - 0.05, 640 if not V else None); bt('WHOSE', 'ARE THEY?', S('n11') + 0.4, S('n12') - 0.05, 640 if not V else None)
    if sid == 'ukr94': bt('~1,900', 'NUCLEAR WARHEADS', W_('n12', 'nineteen', 0.50), S('n13') - 0.05); bt('5 DEC 1994', 'UKRAINE GIVES THEM UP', W_('n13', 'gave', 0.18), W_('n13', 'last', 0.68) - 0.1); bt('JUNE 1996', 'THE LAST TRAIN', W_('n13', 'last', 0.68), S('n14') - 0.05)
    if sid == 'bud94': paper(fr, t, 'BUDAPEST MEMORANDUM', 'REAL · 5 DECEMBER 1994 · SUMMARY', ['Ukraine gives up its warheads.', 'America, Britain and Russia respect its borders.'], [S('n14'), S('n14') + 0.7], _win(t, S('n14') + 0.2, S('n15') - 0.05), 'BROKEN 2014', W_('n14', 'happened', 0.35)); bt('HE HAS', 'COUNTED THEM', W_('n15', 'counted', 0.9) - 0.3, S('ch4') - 0.05)
    if sid == 'night': bt('A NEW CUSTOMER', 'NO FACE' if V else 'NO NAME, NO FACE', W_('n16', 'customer', 0.4), S('n17') - 0.05, ya); bt('40 ENVELOPES', 'EVERY EVENING', W_('n17', 'forty', 0.18), W_('n17', 'Concert', 0.6), ya); bt('"CONCERT', 'TICKETS"', W_('n17', 'Concert', 0.6) + 0.1, S('n18') - 0.05, ya)
    if sid == 'doors': bt('"WHICH', 'BAND?"', W_('n18', 'Which', 0.88), S('n19') - 0.05, 980 if V else 640)
    if sid == 'kitchen': bt('87', 'NOT FOR SALE', W_('n19', 'sale', 0.38), W_('n19', 'seven,', 0.58), 490 if V else ya); bt('1956', 'SOVIET TANKS', W_('n19', '1956', 0.82) - 0.5, S('gm1') - 0.3, 490 if V else ya); bt('LEAVE', 'AND STAY', S('n20') + 0.6, S('ch5') - 0.05, 490 if V else ya)
    if sid == 'moldova': bt('HOW DO YOU', 'BUY A VOTE?', S('n21') + 0.2, W_('n21', 'October', 0.45)); bt('$39 MILLION', '138,000 PEOPLE', W_('n22', 'thirty-nine', 0.22), S('n23') - 0.05); (not V) and ns(NOTE_MD, S('n23') - 0.2)
    if sid == 'mbox': bt('WHERE DO I GET', 'MY MONEY?', W_('n23', 'asking', 0.70), S('n24') - 0.05, ya)
    if sid == 'mcount': split(fr, t, _win(t, S('n24') + 0.2, S('n25') - 0.05), 'MOLDOVA · 20 OCTOBER 2024', 'REAL · COUNT SCHEMATIC', 'YES', _md(t), STAY, 'NO', LEAV, '~11,000 VOTES' if t > W_('n24', 'eleven', 0.88) else None); bt('ALMOST €2,000', 'FOR ONE VOTE', W_('n25', 'fine', 0.62), S('n26') - 0.05); (not V) and ns(NOTE_FN, S('n26') - 0.2)
    if sid == 'next': bt('THE SAME NIGHT', 'THE OTHER WAY', W_('n26', 'goes', 0.80), S('ch6') - 0.05)
    if sid == 'convoy':
        bt('12 TRUCKS', '01:40', W_('n27', 'twelve', 0.60), S('n28') - 0.05, None if not V else 500); bt('DO NOT', 'STOP', W_('n28', 'Do', 0.75), S('n29') - 0.05, None if not V else 500); ns(NOTE_CV2, S('n30') - 0.2) if not V else (t > T_MSG and notif_stack(fr, t, [(i[0],) + i[1:] for i in NOTE_CV], S('n30') - 0.2))
    if sid == 'bridge':
        bt('9,000 PEOPLE', 'IN PYJAMAS', W_('n30', 'nine', 0.35), S('n31') - 0.05, ya); bt('SHE WANTS', 'THE BOMBS TO GO', W_('n31', 'wants', 0.45), S('es1') - 0.3, ya); bt('40 MINUTES', 'NOBODY MOVES', W_('n32', 'Forty', 0.25), S('n33') - 0.1, ya); bt('SHE OPENS', 'THE TRUCK', T_OPENT - 0.5, S('le1') - 0.3, ya); bt('THEY LIED', '+4 POINTS FOR LEAVE' if not V else '+4 FOR LEAVE', W_('n34', 'lied', 0.45), S('ch7') - 0.05, ya)
    if sid == 'quebec':
        a = _win(t, S('n36') + 0.1, S('n37') - 0.05); split(fr, t, a, 'LEAVE CANADA?', 'REAL · COUNT SCHEMATIC', 'YES', _qc(t), LEAV, 'NO', EUC, '54,288 VOTES' if t > W_('n36', 'fifty-four', 0.68) else None); bt('30 OCT 1995', '93.5% COME TO VOTE', W_('n35', 'ninety-three', 0.68) - 0.2, S('n36') - 0.05); numbox(fr, t, _win(t, W_('n37', 'eighty-six', 0.06), S('n38') - 0.05), 'REJECTED BALLOTS', 'REAL', '86,501', '54,288 WAS THE DIFFERENCE', AMBER)
    if sid == 'clear': bt('A CLEAR QUESTION', 'A CLEAR MAJORITY', W_('n38', 'clear', 0.45), W_('n38', 'How', 0.70) - 0.05); bt('HOW MUCH', 'IS CLEAR?', W_('n38', 'How', 0.70), S('n39') - 0.05)
    if sid == 'alberta': split(fr, t, _win(t, W_('n39', 'Start', 0.38), S('ch8') - 0.05), 'STAY IN CANADA?', 'REAL · 19 OCTOBER 2026', 'STAY', 50 + 25 * ease((t - W_('n39', 'Seventy-five', 0.65) + 0.2) / 1.0), EUC, 'LEAVE?', LEAV, dec=0)
    if sid == 'day': bt('15 JUNE 2036', '34 DEGREES', W_('n40', 'June', 0.35), S('n41') - 0.05, ya if V else None); bt('ONE LEAVES', 'ONE STAYS', W_('n41', 'One', 0.38) + 0.2, S('n42') - 0.05, ya if V else 640)
    if sid == 'count' and not wall:
        v = leave_pct(t); split(fr, t, _win(t, S('n42') + 0.2, S('tv1a') - 0.4), 'SHOULD HUNGARY LEAVE?', 'SIMULATED', 'LEAVE', v, LEAV, 'STAY', STAY, 'DIFFERENCE: 3,412 VOTES' if t > W_('n43', 'Three', 0.62) else None, 500 if V else 660)
    if sid == 'river' and not wall: cn('THEY DANCE', 'IN PEST', S('n44') + 0.2, W_('n44', 'other', 0.45) - 0.05); cn('THEY SIT DOWN', 'IN BUDA', W_('n44', 'other', 0.45), S('ch9') - 0.05)
    if sid == 'stairs':
        bt('23:58', 'THE LAST ENVELOPE', S('n45') + 0.4, W_('n45', 'first', 0.75), ya if V else None); money(fr, t, _win(t, S('n46') + 0.3, S('n47') - 0.05), (t - W_('n46', 'one', 0.25)) / 1.3 if t < T_CARD else 1.6 + (t - T_CARD), 700 if V else None)
        n = int(2800 * ease((t - W_('n47', 'Forty', 0.12)) / max(1.5, W_('n47', 'hundred', 0.62) - W_('n47', 'Forty', 0.12)))); numbox(fr, t, _win(t, W_('n47', 'Forty', 0.12), S('n48') - 0.05), 'ENVELOPES · ESZTER', '40 × 70 NIGHTS', fmt(n), 'THE DIFFERENCE WAS 3,412', LEAV, 500 if V else 330); bt('IF SHE TALKS', 'LEAVE HAS LOST', S('n48') + 0.3, W_('n48', 'silent', 0.45) - 0.2, ya if V else None); bt('IF SHE IS SILENT', 'A STOLEN VOTE', W_('n48', 'silent', 0.45) - 0.1, S('n49') - 0.05, ya if V else None)
    if sid == 'photos': bt('00:00', 'EVERY NEWSPAPER', T_MID + 0.2, W_('n49', 'Thousands', 0.75), 700 if V else 400); bt('HE WANTED', 'TO BE FOUND', W_('n50', 'found', 0.25) - 0.4, W_('n50', 'did', 0.55), 700 if V else 400); bt('NOT THE RESULT', 'THE DOUBT', W_('n50', 'doubt', 0.75) - 0.2, S('ru1') - 0.3, 700 if V else 400)
    if sid == 'boat': bt('STOP', 'SAYS THE COURT', W_('n51', 'stops', 0.38), T_BOAT - 0.6, ya if V else None); bt('WE VOTED', 'WE ARE OUT', W_('n51', 'voted', 0.86) - 0.2, S('n52') - 0.05, 700 if V else None)
    if sid == 'river2': cn('200,000', 'ON EACH SIDE', W_('n52', 'hundred', 0.80), S('n53') - 0.05); cn('A THIEF', 'OR A WITNESS', W_('n53', 'thief', 0.35), T_GM - 0.1)
    if sid == 'swans': bt('MOSCOW', 'IS SILENT', W_('n54', 'stops', 0.2), T_BALLET - 0.5, 980 if V else 690); bt('EVERY CHANNEL', 'WHITE SWANS', W_('n54', 'White', 0.92), S('n55') - 0.05, 980 if V else 690); (not V) and ns(NOTE_SW, S('n56') - 0.3); bt('EACH TIME', 'HE WAS DEAD', W_('n55', 'Each', 0.78), S('n56') - 0.05, 980 if V else 690)
    if sid == 'poll':
        act = max([i for i, w in enumerate(['One:', 'Two:', 'Three:']) if t >= W_('n56', w, 0.42 + 0.2 * i)], default=-1); board(fr, t, 'IS HUNGARY OUT?', POLL, S('n56') + 0.4, S('end') + (1.4 if PART else 0.1), act=act, accent=AMBER)
    if in_line(t, 'open'): RADIO_TAG = 'ON AIR'; lower_third(fr, t, 'open', 'BUDAPEST MA', 'HU')
    for lid in ('hu1', 'gm1', 'es1', 'le1', 'ru1', 'gm2'): statement(fr, t, lid)
    if not wall: legend(fr, t, sid)
    tv_wall(fr, t)
    draw_hud(fr, t)
    if t >= S('end') + 0.3 and not PART: end_card(fr, t)
    draw_subs(fr, t)
    part_overlay(fr, t)


def legend(fr, t, sid):
    items = []
    if sid in ART: items = [('DRAWN SCENE · SIMULATION' if sid != 'mbox' else 'DRAWN SCENE · REAL EVENTS', AMBER)]
    if sid == 'seven': items = [('SAID NO (INVENTED)', LEAV), ('SAID YES', BLUE)]
    if sid == 'voyage': items = [('ROUTE SCHEMATIC', GOLD)]
    if sid == 'ukr94': items = [('WARHEADS · PLACES SCHEMATIC', GOLD)]
    if sid == 'moldova': items = [('MONEY (SCHEMATIC)', GOLD)]
    if sid == 'convoy': items = [('THE CONVOY', GOLD), ('PHONES', (255, 236, 190))]
    if sid == 'count': items = [('LEAVE', LEAV), ('STAY', STAY)]
    if sid == 'poll': items = [('FEDERATION', BLUE), ('HUNGARY: IN OR OUT?', LEAV)]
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
    blit(fr, text_spr('NEXT · EPISODE 15', 'mono', 30, (240, 170, 70), 500), W // 2, y, a, 'ct')
    blit(fr, text_spr('THE KREMLIN CLOCK', 'osw', 108 if V else 140, (235, 64, 52), 700), W // 2, y + 40, a, 'ct')
    blit(fr, text_spr('WHO HAS THE CODES NOW?', 'osw', 54 if V else 50, (255, 255, 255), 600), W // 2, y + (250 if V else 220), a, 'ct')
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
        blit(fr, text_spr('EPISODE 14 · SEASON 3', 'mono', 34, (240, 170, 70), 500, track=4), W // 2, H // 2 - 190, a, 'ct')
        blit(fr, text_spr('EUROPA 2031', 'osw', int((170 if V else 190) * z), (255, 255, 255), 700, track=6), W // 2, H // 2 - 130, a, 'ct')
        for i, ln in enumerate(wrap('THE FIRST EXIT', 'osw', 64, W - 120)):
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




# ------------------------------------------------------------------ TikTok parts (numbered 79–84)
PART_OFS = 78
PARTS = {
    1: (0.0, S('ch2') - 0.3, 'THE FIRST COUNTRY LEAVES. BY 3,412 VOTES'),
    2: (S('n16') - 0.2, S('ch5') - 0.3, 'SHE DELIVERS 40 ENVELOPES A NIGHT. WHAT IS INSIDE?'),
    3: (S('n27') - 0.2, S('ch7') - 0.3, '12 TRUCKS. 4 NUCLEAR BOMBS. DO NOT STOP'),
    4: (S('n40') - 0.2, S('ch9') + 2.5, 'ONE VILLAGE DECIDES FOR ALL OF EUROPE'),
    5: (S('n45') - 0.2, S('ch10') - 0.3, 'IT WAS NEVER A CONCERT TICKET'),
    6: (S('n51') - 0.2, TOTAL, 'ONE COUNTRY. TWO TRUTHS. ONE BRIDGE'),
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

