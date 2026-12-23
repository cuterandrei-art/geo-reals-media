
# ================================================================== EPISODE 8 · THE FRENCH ELECTION
import datetime
from data05 import Y05, POP


def fmt(n): return f"{int(round(n)):,}"

def W_(line, key, frac=0.5, nth=1):
    return word_at(line, key, frac, nth)


# not every quote is a government statement: rally, interview, debate, phone video
RADIO_TAG = 'STUDIO AUDIO'
for _i, _tag in dict(pr1='CAMPAIGN RALLY', cl1='LOCAL TV INTERVIEW', pr2='LIVE DEBATE', cl2='LIVE DEBATE', lt1='PHONE VIDEO', cl3='VICTORY SPEECH').items():
    LN[_i]['meta']['tag'] = _tag

T_POLL = [W_('n30', 'Fifty', 0.35, 1), W_('n30', 'Fifty', 0.6, 2), W_('n30', 'Fifty', 0.8, 3), W_('n36', 'fifty', 0.8)]
T_ASK = W_('n33', 'missile', 0.1)
T_VOICE = W_('n38', 'recording', 0.35)
T_FAKE = W_('n39', 'never', 0.05)
T_BOMBS = W_('n46', 'emails', 0.45)
T_OUT = W_('n48', 'table', 0.4)
T_29 = W_('n56', 'sixty', 0.35)
T_75 = W_('n57', 'Paris', 0.8)
T_WIN = S('n58')
T_READY = S('cl3')
T_STOP = W_('n64', 'stops', 0.4)
T_FAKES27 = W_('n67', 'prepare', 0.4)


def _hd(d, m, y=2032):
    """HUD date + days since the armistice (15 April 2031) + days until Poland is free of the treaty (20 May 2032)"""
    x = datetime.date(y, m, d)
    return dict(date=x.strftime('%d %b %Y').upper(), day=f'ARMISTICE + {(x - datetime.date(2031, 4, 15)).days} DAYS')


ESC = {0: 'PEACE', 1: 'TENSION', 2: 'CRISIS', 3: 'ULTIMATUM', 4: 'NUCLEAR ALERT', 5: 'NUCLEAR WAR'}
EVENTS = [
    (0.0, dict(_hd(2, 5), clock='19:58', dead=38000, ref=850000, nuc=3, war=0, esc=2), False),
    (S('ch1'), dict(_hd(29, 2), clock='19:00', ref=1050000), False),
    (S('ch2'), dict(_hd(2, 3), clock='09:00', ref=1050000), False),
    (S('n12'), dict(_hd(11, 3), clock='23:30', ref=1000000), True),
    (S('ch3'), dict(date='29 MAY 2005', day='REAL HISTORY', clock='', dead=0, ref=0, nuc=0, esc=0), False),
    (S('ch4'), dict(dead=38000, nuc=3, esc=2, **_hd(18, 4), clock='20:00', ref=900000), False),
    (S('n22'), dict(clock='20:41'), False),
    (S('ch5'), dict(_hd(21, 4), clock='11:00'), False),
    (S('n28'), dict(_hd(22, 4), clock='07:00'), False),
    (S('ch6'), dict(_hd(28, 4), clock='21:00'), False),
    (S('n33'), dict(clock='23:12'), False),
    (S('n36'), dict(_hd(29, 4), clock='08:00'), False),
    (S('ch7'), dict(_hd(30, 4), clock='23:35'), False),
    (S('n38'), dict(clock='23:36'), False),
    (S('n42'), dict(_hd(1, 5), clock='12:00'), False),
    (S('n44'), dict(_hd(2, 5), clock='07:30'), False),
    (S('ch8'), dict(_hd(2, 5), clock='08:00', ref=850000), False),
    (S('n46'), dict(clock='09:10'), False),
    (S('n49'), dict(clock='10:15'), False),
    (S('n50'), dict(clock='17:00'), False),
    (S('ch9'), dict(clock='20:00'), False),
    (S('n53'), dict(clock='21:10'), False),
    (W_('n53', 'ten', 0.7), dict(clock='22:00'), False),
    (S('n54'), dict(clock='22:45'), False),
    (S('n55'), dict(clock='23:40'), False),
    (S('n57'), dict(clock='23:52'), False),
    (S('ch10'), dict(_hd(2, 5), clock='23:59'), False),
    (S('n62'), dict(_hd(14, 5), clock='10:30', ref=800000, esc=1), False),
]

FOUNDERS = ['BEL', 'LUX', 'DEU', 'ITA', 'ESP', 'PRT', 'GRC', 'CYP', 'SVN', 'HRV', 'BGR', 'ROU', 'POL', 'LTU', 'LVA', 'EST', 'FIN', 'SWE']
EU27 = {'BEL': (4.35, 50.85), 'LUX': (6.13, 49.61), 'DEU': (13.4, 52.52), 'ITA': (12.5, 41.9), 'ESP': (-3.7, 40.42), 'PRT': (-9.14, 38.72), 'GRC': (23.73, 37.98),
        'CYP': (33.38, 35.17), 'SVN': (14.51, 46.06), 'HRV': (15.98, 45.81), 'BGR': (23.32, 42.70), 'ROU': (26.10, 44.43), 'POL': (21.01, 52.23), 'LTU': (25.28, 54.69),
        'LVA': (24.11, 56.95), 'EST': (24.75, 59.44), 'FIN': (24.94, 60.17), 'SWE': (18.07, 59.33), 'FRA': (2.35, 48.86), 'NLD': (4.9, 52.37), 'IRL': (-6.26, 53.35),
        'AUT': (16.37, 48.21), 'MLT': (14.51, 35.90), 'DNK': (12.57, 55.68), 'CZE': (14.42, 50.09), 'SVK': (17.11, 48.15), 'HUN': (19.04, 47.50)}


def status_pill(fr, t, s):
    sc = next((o for o in SCENES if o['t0'] <= t < o['t1']), None)
    if sc is None or sc.get('card'): return
    sid = sc['id']
    amber, red, green = ((20, 10, 0), (240, 170, 70)), ((255, 255, 255), (150, 20, 20)), ((255, 255, 255), (20, 100, 55))
    txt = None
    def pol(n): return f'POLAND IS FREE TO BUILD A BOMB IN {n} DAYS'
    if sid == 'open' and t > S('c0a'):
        left = max(0, 120 * (1 - (t - S('c0a')) / (S('title') - S('c0a'))))
        txt, (fg, bg) = f'RESULT IN {int(left) // 60:02d}:{int(left) % 60:02d}', red
    elif sid == 'europe' and t >= S('n6'): txt, (fg, bg) = pol(81), amber
    elif sid == 'signs' and t >= S('n12'): txt, (fg, bg) = pol(70), amber
    elif sid == 'round1' and t >= S('n23'): txt, (fg, bg) = pol(32), amber
    elif sid == 'warsaw' and t >= S('n27'): txt, (fg, bg) = pol(29), amber
    elif sid == 'debate' and t >= S('n36'): txt, (fg, bg) = pol(21), amber
    elif sid == 'voice':
        if t < S('n40'):
            m = 24 * 60 * (1 - (t - S('n37')) / (S('n40') - S('n37')) * 0.9)
            txt, (fg, bg) = f'CAMPAIGN ENDS IN {int(m) // 60:02d}:{int(m) % 60:02d}', red
    elif sid == 'vilnius': txt, (fg, bg) = 'FRANCE · CAMPAIGN SILENCE', red
    elif sid in ('sunday', 'lille'): txt, (fg, bg) = pol(18), amber
    elif sid in ('count', 'final') and t >= S('n52') and t < T_WIN: txt, (fg, bg) = 'NO WINNER YET', red
    elif sid in ('count', 'final') and t >= T_WIN: txt, (fg, bg) = 'CLAIRE ELECTED PRESIDENT', ((255, 255, 255), (30, 75, 170))
    elif sid == 'union' and t < S('n66'):
        txt, (fg, bg) = (pol(6), amber) if t < T_STOP else ('POLAND · CLOCK STOPPED AT 6 DAYS', green)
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
        val = (f'{v / 1e6:.0f}M' if abs(v1) >= 1e7 else f'{v / 1e6:.2f}M' if abs(v1) >= 1e6 else f'{v:.2f}' if v1 != int(v1) else fmt(v)) + suf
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






# ------------------------------------------------------------------ France by department
GREY, GREEN, AMBER = (110, 118, 132), (110, 220, 140), (240, 170, 70)
VBLUE = (70, 135, 255)


def _load_depts():
    out = {}
    for ft in json.load(open(os.path.join(A, 'departements-version-simplifiee.geojson')))['features']:
        g = shape(ft['geometry'])
        ps = []
        for p in getattr(g, 'geoms', [g]):
            xy = np.asarray(p.exterior.coords, float); x, y = merc(xy[:, 0], xy[:, 1]); ps.append(np.c_[x, y])
        c = g.representative_point()
        out[ft['properties']['code']] = dict(polys=ps, geom=g, c=(c.x, c.y))
    return out


DPT = _load_depts()
BUMP = {'29': 6.9, '22': 4, '56': 3, '35': 3, '44': 3, '93': 9, '94': 4, '31': 4, '33': 4, '59': 1, '67': 1, '13': 1.5, '64': 2, '62': -2, '02': -2, '83': -4,
        '06': -4, '66': -2, '84': -1, '2A': -4, '2B': -4, '60': -1, '27': -1}
PTOT = sum(POP.values())


def _r32(target=50.4):
    lo, hi = -5.0, 15.0
    f = lambda k: {c: min(max(Y05[c] + BUMP.get(c, 0) + k, 20), 80) for c in Y05}
    for _ in range(50):
        m = (lo + hi) / 2; r = f(m)
        if sum(r[c] * POP[c] for c in r) / PTOT < target: lo = m
        else: hi = m
    return f(hi)


R32 = _r32()                                   # simulated second round: % for Claire
assert sum(1 for v in R32.values() if v > 50) == 35, sum(1 for v in R32.values() if v > 50)
_CITY = ['44', '67', '31', '69', '33', '35', '13', '59', '34', '38', '49', '92', '78', '91', '94', '93', '95', '77']
_first = {'44': W_('n54', 'Nantes', 0.2), '67': W_('n54', 'Strasbourg', 0.35), '31': W_('n54', 'Toulouse', 0.5), '69': W_('n54', 'Lyon', 0.65)}
_rest = [c for c in _CITY if c not in _first]
TREV = {c: _first[c] for c in _first}
for _i, _c in enumerate(_rest): TREV[_c] = _first['69'] + 0.35 + _i * (E('n54') - 0.2 - _first['69']) / len(_rest)
_rural = sorted([c for c in Y05 if c not in TREV and c not in ('29', '75')], key=lambda c: (R32[c] + 0.004 * POP[c]) + 6 * math.sin(hash(c + 'q') % 97 if False else int(c.replace('A', '1').replace('B', '2'))))
_t0r, _t1r = S('n52') + 0.55 * LN['n52']['dur'], E('n53') + 0.1
for _i, _c in enumerate(_rural): TREV[_c] = _t0r + (_t1r - _t0r) * _i / len(_rural)
TREV['29'], TREV['75'] = T_29, T_75


def shade(r, blue=None, amber=None):
    """colour of a department from Claire's share: the clearer the win, the brighter the colour"""
    base = np.array(blue or (50, 115, 255) if r > 50 else amber or (245, 165, 55), float)
    k = min(1.0, 0.64 + abs(r - 50) / 18.0)
    return tuple(int(v) for v in base * k)


def dept_layer(fr, c, colour, alpha=0.62, line=(12, 16, 26)):
    """colour(code) -> (rgb, amount 0..1) or None"""
    if alpha <= 0: return
    ov = fr.copy(); any_ = False
    for code, d in DPT.items():
        q = colour(code)
        if q is None: continue
        col, k = q
        if k <= 0: continue
        if k < 1: col = tuple(int(v * k + 26 * (1 - k)) for v in col)
        ps = [np.round(np.c_[(p[:, 0] - c[0]) * c[2] + W / 2, (p[:, 1] - c[1]) * c[2] + H * FY]).astype(np.int32) for p in d['polys']]
        cv2.fillPoly(ov, ps, col, cv2.LINE_AA); any_ = True
    if any_: cv2.addWeighted(ov, alpha, fr, 1 - alpha, 0, fr)


def dept_lines(fr, c, col=(70, 82, 106), w=1):
    ps = [np.round(np.c_[(p[:, 0] - c[0]) * c[2] + W / 2, (p[:, 1] - c[1]) * c[2] + H * FY]).astype(np.int32) for d in DPT.values() for p in d['polys']]
    cv2.polylines(fr, ps, True, col, w, cv2.LINE_AA)


def dept_xy(code, c): return scr(*DPT[code]['c'], c)


def counted(t):
    """(Claire %, counted %, vote gap: positive = Claire leads) at time t"""
    w = {k: POP[k] * ease((t - TREV[k]) / 0.5) for k in TREV}
    s = sum(w.values())
    if s <= 0: return 0.0, 0.0, 0
    b = sum(w[k] * R32[k] for k in w) / s
    return b, 100 * s / PTOT, (2 * b - 100) / 100 * 35e6 * s / PTOT


def _dots(n, seed=5):
    from shapely.geometry import Point
    rng = np.random.default_rng(seed); out = []
    codes = list(DPT); pw = np.array([POP[c] ** 0.45 for c in codes]); pw /= pw.sum()
    while len(out) < n:
        g = DPT[codes[rng.choice(len(codes), p=pw)]]['geom']; b = g.bounds
        for _ in range(12):
            p = Point(rng.uniform(b[0], b[2]), rng.uniform(b[1], b[3]))
            if g.contains(p): out.append((p.x, p.y)); break
    return out


SIGN_DOTS, BOMB_DOTS = _dots(511), _dots(400, 9)


# ------------------------------------------------------------------ frame
def fills_for(t, sid):
    if sid == 'europe':
        return [(set(FOUNDERS), BLUE, 0.30 * fade_in(t, S('n4') + 0.8, 0.8)), ({'FRA'}, AMBER, 0.38), ({'POL'}, REDC, 0.40 * fade_in(t, W_('n5', 'Poland', 0.2), 0.6))]
    if sid == 'warsaw':
        k = fade_in(t, W_('n25', 'join', 0.35), 0.8)
        return [(set(FOUNDERS), BLUE, 0.22), ({'FRA'}, AMBER, 0.32 * (1 - k)), ({'FRA'}, BLUE, 0.34 * k), ({'POL'}, REDC, 0.30)]
    if sid == 'debate':
        return [(set(FOUNDERS), BLUE, 0.18), ({'FRA'}, AMBER, 0.24), ({'RUS', 'BLR'}, REDC, 0.14), ({'POL'}, REDC, 0.30 * fade_in(t, T_ASK, 0.5))]
    if sid == 'union':
        k = fade_in(t, W_('n65', 'Nineteen', 0.7), 0.8); q = fade_in(t, S('n66'), 0.8); m = fade_in(t, T_FAKES27, 0.8)
        o = [(set(FOUNDERS), BLUE, 0.30 * (1 - q)), ({'FRA'}, CYAN, 0.36 * k * (1 - q))]
        if q > 0: o += [(set(EU27), AMBER, 0.24 * q)]
        return o + [({'RUS'}, REDC, 0.12 + 0.16 * m)]
    return []


def dept_fill(fr, t, sid, c):
    if sid == 'open':
        a = 0.40 * fade_in(t, 0.2, 0.8)
        def col(k):
            u = 0.5 + 0.5 * math.sin(t * 1.7 + Y05[k] * 3.1 + sum(map(ord, k)))
            return (tuple(int(p * u + q * (1 - u)) for p, q in zip((50, 115, 255), (245, 165, 55))), 0.75)
        dept_layer(fr, c, col, a)
    elif sid == 'signs':
        dept_layer(fr, c, lambda k: ((60, 90, 150), 0.6), 0.25)
    elif sid == 'oldno':
        t1 = W_('n14', 'Almost', 0.7)
        a = 1 - 0.45 * fade_in(t, S('n16'), 0.8)
        order = sorted(Y05, key=lambda k: DPT[k]['c'][1])
        def col(k):
            return (shade(Y05[k] if abs(Y05[k] - 50) > 0.001 else 49.9), fade_in(t, t1 + 1.6 * order.index(k) / 96, 0.35))
        dept_layer(fr, c, col, 0.66 * a)
    elif sid == 'round1':
        t1 = S('n20') + 0.4
        order = sorted(R32, key=lambda k: R32[k])
        def col(k):
            lead = R32[k] > 57
            if lead: return ((50, 115, 255), fade_in(t, W_('n21', 'Brittany', 0.75) + 0.1 * (k != '29'), 0.4)) if t > W_('n21', 'Brittany', 0.75) else ((90, 96, 110), 0.7 * fade_in(t, t1, 0.4))
            return ((245, 165, 55) if R32[k] < 45 else (205, 135, 45), fade_in(t, t1 + 1.5 * order.index(k) / 96, 0.35))
        dept_layer(fr, c, col, 0.60)
    elif sid in ('count', 'final'):
        def col(k):
            u = fade_in(t, TREV[k], 0.45)
            if u <= 0: return ((40, 46, 60), 1.0) if t >= S('n52') else None
            f = 1 - fade_in(t, TREV[k] + 0.15, 0.5)
            base = shade(R32[k])
            return (tuple(int(v * (1 - 0.6 * f) + 255 * 0.6 * f) for v in base), u)
        a = 0.68
        dept_layer(fr, c, col, a)
    elif sid in ('sunday', 'voice'):
        dept_layer(fr, c, lambda k: ((60, 90, 150), 0.6), 0.22)


DEPT_SCENES = ('open', 'signs', 'oldno', 'round1', 'count', 'final', 'sunday', 'voice')


def render(t):
    sc = next((s for s in SCENES if s['t0'] <= t < s['t1']), SCENES[-1])
    if sc.get('card'):
        return render_card(t, sc)
    sid = sc['id']
    c = shot_cam(sc, t)
    base, lights = scene_map(sc).render(c)
    fr = base.copy()
    draw_rivers(fr, c)
    for isos, col, a in fills_for(t, sid):
        if a <= 0: continue
        ps = scr_polys(isos, c)
        if not ps: continue
        ov = fr.copy(); cv2.fillPoly(ov, ps, col, cv2.LINE_AA)
        cv2.addWeighted(ov, a, fr, 1 - a, 0, fr)
    if sid in DEPT_SCENES: dept_fill(fr, t, sid, c)
    L = lights.astype(np.float32) * (1 / 120.0)
    L *= {'count': 0.30, 'final': 0.30, 'oldno': 0.30, 'round1': 0.32, 'open': 0.7, 'signs': 0.6, 'brest': 0.95, 'codes': 0.55, 'lille': 0.6, 'posters': 0.75, 'rally': 0.75}.get(sid, 1.0)
    f = fr.astype(np.float32) / 255 + L
    fr = (np.clip(f, 0, 1) * 255).astype(np.uint8)
    if sid in DEPT_SCENES: dept_lines(fr, c, (16, 20, 32) if sid in ('count', 'final', 'oldno', 'round1') else (58, 70, 96))
    cv2.polylines(fr, scr_polys(ALL, c), True, BORDER, 1, cv2.LINE_AA)
    glow = np.zeros_like(fr)
    scene_fx(fr, glow, sid, t, c)
    fr = cv2.add(fr, cv2.GaussianBlur(glow, (0, 0), 9 if V else 8))
    fr = rotate(fr, scene_angle(sc, t))
    dim = 0.0
    if sid == 'debate': dim = 0.45 * (1 - fade_in(t, S('n33') - 0.2, 0.5))
    if sid == 'voice': dim = 0.30
    if dim > 0: fr = (fr.astype(np.float32) * (1 - dim)).astype(np.uint8)
    fr = (fr.astype(np.float32) * VIG).astype(np.uint8)
    if sid == 'final' and T_75 <= t < T_75 + 1.2:         # Paris: a short blue flash
        k = 0.45 * (1 - ease((t - T_75) / 1.2))
        fr = (fr.astype(np.float32) * (1 - k) + np.array([70, 135, 255], np.float32) * k).astype(np.uint8)
    if sid in ('sunday', 'lille') and t >= S('n49') - 0.3: rain(fr, t, fade_in(t, S('n49') - 0.3, 0.8))
    overlays(fr, t, sid, c)
    return fr


_RAIN = np.random.default_rng(3).random((260, 3))


def rain(fr, t, a):
    ov = fr.copy()
    for x, y, v in _RAIN:
        yy = int(((y + t * (0.9 + 0.7 * v)) % 1.0) * (H + 80)) - 40; xx = int(x * (W + 60) - 0.12 * yy)
        cv2.line(ov, (xx, yy), (xx - 5, yy + 26 + int(18 * v)), (170, 190, 220), 1, cv2.LINE_AA)
    cv2.addWeighted(ov, 0.42 * a, fr, 1 - 0.42 * a, 0, fr)


def fly(fr, glow, c, pts, u, col, n=1, trail=True):
    """aircraft along a lon/lat polyline, u in 0..1"""
    u = min(max(u, 0), 1)
    if trail:
        tr = [scr(*path_pt(pts, u * k / 40), c) for k in range(41)]
        dashed(fr, tr, col, 2, 9)
    p0, p1 = path_pt(pts, max(u - 0.01, 0)), path_pt(pts, min(u + 0.01, 1))
    x0, y0 = scr(*p0, c); x1, y1 = scr(*p1, c); ang = math.atan2(y1 - y0, x1 - x0)
    x, y = scr(*path_pt(pts, u), c)
    for k in range(n):
        plane_icon(fr, glow, x - k * 26 * math.cos(ang) + k * 20 * math.sin(ang), y - k * 26 * math.sin(ang) - k * 20 * math.cos(ang), ang, col)
    return x, y


def pulse(fr, x, y, t, col, r=70, n=2):
    for k in range(n):
        q = ((t * 45 + k * r / n) % r)
        cv2.circle(fr, (int(x), int(y)), int(q) + 10, tuple(int(v * (1 - q / r)) for v in col), 2, cv2.LINE_AA)


def dept_tag(fr, code, txt, c, col, a, side='t'):
    x, y = dept_xy(code, c)
    if on_screen(x, y, 40): pin(fr, x, y, txt, P - 4, side, color=col, alpha=a)


def scene_fx(fr, glow, sid, t, c):
    BL, RD = (60, 130, 245), (235, 64, 52)
    def pt(p, txt, side='r', col=BL, sz=P - 2, a=1.0):
        x, y = scr(*p, c)
        if a > 0 and on_screen(x, y): pin(fr, x, y, txt, sz, side, color=col, alpha=a)
        return x, y
    if sid == 'open':
        x, y = pt(PARIS, 'PARIS · 19:58', 'r', RD, P)
        pulse(fr, x, y, t, RD, 120)
    if sid == 'rally':
        x, y = pt(PARIS, 'PARIS', 'l' if not V else 'b', AMBER, P)
        pulse(fr, x, y, t, AMBER, 110)
    if sid == 'europe':
        pt(PARIS, 'FRANCE · ALONE', 'b' if V else 'l', AMBER, P - 2, 1)
        if t >= W_('n5', 'Poland', 0.2):
            x, y = pt(WARSAW, 'WARSAW', 'r', RD, P - 2, fade_in(t, W_('n5', 'Poland', 0.2), 0.3)); pulse(fr, x, y, t, RD, 120)
    if sid == 'brest':
        x, y = pt(BREST, 'BREST', 'r', BL, P, 1 - fade_in(t, S('n8'), 0.3))
        x, y = pt(ILELONGUE, 'ÎLE LONGUE · HARBOUR OPEN', 'b' if V else 'l', GREEN, P - 6, fade_in(t, S('n7') + 0.8, 0.4) * (1 - fade_in(t, S('n8') + 1.0, 0.4)))
        if t >= S('n8'):
            x, y = pt((-4.505, 48.375), 'CLAIRE · NAVAL HOSPITAL', 't', AMBER, P - 4, fade_in(t, S('n8') + 0.3, 0.3)); pulse(fr, x, y, t, AMBER, 90)
        if t < S('n8') + 2:
            for i in range(3):       # submarines leave the harbour again
                u = min(1, max(0, (t - S('n7') - 0.6 * i) / 7)); xx, yy = scr(*path_pt([(-4.53, 48.315), (-4.60, 48.335), (-4.80, 48.325)], u), c)
                cv2.ellipse(fr, (int(xx), int(yy)), (16, 6), 0, 0, 360, CYAN, -1, cv2.LINE_AA); cv2.ellipse(glow, (int(xx), int(yy)), (20, 8), 0, 0, 360, (40, 120, 130), -1)
    if sid == 'signs':
        t0, t1 = S('n11') + 0.5, E('n12') - 0.6
        n = int(511 * ease((t - t0) / (t1 - t0)))
        for i, (lo, la) in enumerate(SIGN_DOTS[:n]):
            x, y = scr(lo, la, c); new = i > n - 14
            cv2.circle(fr, (int(x), int(y)), 6 if new else 4, (255, 240, 190) if new else AMBER, -1, cv2.LINE_AA)
            cv2.circle(glow, (int(x), int(y)), 9 if new else 5, (220, 150, 60), -1)
            if i % 9 == 0 and t >= S('n12'):   # the mayors drive to Brest at night
                a0 = scr(*BREST, c); u = ((t * 0.16 + i * 0.137) % 1.0)
                cv2.circle(fr, (int(x + (a0[0] - x) * u), int(y + (a0[1] - y) * u)), 3, (255, 250, 230), -1, cv2.LINE_AA)
        pt(BREST, 'BREST', 't', BL, P - 2)
    if sid == 'oldno' and t < S('n16') and t >= S('n15'):
        for code, nm, key, sd in (('75', 'PARIS', 'Paris', 'r'), ('69', 'LYON', 'Lyon', 'r'), ('67', 'STRASBOURG', 'Strasbourg', 'l'), ('35', 'BRITTANY', 'Brittany', 'b')):
            dept_tag(fr, code, nm + ' · YES', c, BL, fade_in(t, W_('n15', key, 0.4), 0.25), sd)
    if sid == 'round1' and t >= W_('n21', 'Brittany', 0.75) and t < S('tv1a') - 0.3:
        dept_tag(fr, '29', 'FINISTÈRE · CLAIRE', c, BL, fade_in(t, W_('n21', 'Brittany', 0.75), 0.3), 'r' if V else 'b')
    if sid == 'warsaw':
        x, y = pt(WARSAW, 'WARSAW', 'r', RD if t < S('n25') else BL, P); pulse(fr, x, y, t, RD if t < S('n25') else BL, 110)
        if t >= W_('n25', 'nuclear', 0.6):
            t0 = W_('n25', 'nuclear', 0.6)
            pt(STDIZIER, 'FRENCH JETS', 'b', BL, P - 6, fade_in(t, t0, 0.3))
            for i in range(4):
                u = ease((t - t0 - 0.5 * i) / 6.5)
                if u > 0: fly(fr, glow, c, [STDIZIER, (12.0, 50.9 + 0.35 * i), (LASK[0] + 0.3 * i, LASK[1] + 0.12 * i)], u, (120, 180, 255), 1)
            pt(LASK, 'POLISH AIR BASE', 'b', BL, P - 6, fade_in(t, t0 + 3, 0.3))
    if sid == 'posters':
        pt(PARIS, 'PARIS', 'b', AMBER, P)
    if sid == 'debate':
        pt(WARSAW, 'WARSAW', 't' if V else 'r', RD if t >= T_ASK else BL, P)
        if t >= T_ASK and t < S('n36'):
            p = [tuple(q) for q in bez(scr(27.8, 56.4, c), scr(*WARSAW, c), -0.12, 140)]
            u = min(0.80, 0.10 + 0.70 * (t - T_ASK) / max(S('n35') - T_ASK, 1))
            draw_missile(fr, glow, np.array(p), u, (255, 120, 90))
            x, y = scr(*WARSAW, c); r = 26 + 7 * math.sin(t * 5)
            cv2.circle(fr, (int(x), int(y)), int(r), RD, 3, cv2.LINE_AA)
            pt(PARIS, 'PARIS · ONE BUTTON', 'b', AMBER, P - 4, fade_in(t, S('n33') + 1.8, 0.4))
    if sid == 'vilnius':
        x, y = pt(VILNIUS, 'VILNIUS · RŪTA', 'r' if not V else 't', AMBER, P); pulse(fr, x, y, t, AMBER, 130, 3)
    if sid == 'sunday':
        k = ease((t - T_BOMBS) / 1.6)
        for i, (lo, la) in enumerate(BOMB_DOTS):
            x, y = scr(lo, la, c)
            cv2.circle(fr, (int(x), int(y)), 4, (120, 170, 255), -1, cv2.LINE_AA)
            if k > 0 and i < 400 * k:
                b = 0.55 + 0.45 * math.sin(t * 6 + i)
                cv2.circle(fr, (int(x), int(y)), 6, (235, 64, 52), -1, cv2.LINE_AA); cv2.circle(glow, (int(x), int(y)), 9, (int(200 * b), int(40 * b), int(30 * b)), -1)
    if sid == 'lille':
        x, y = pt(LILLE, 'LILLE · POLLING STATION 34', 'b' if V else 'r', GREEN if t >= T_OUT else RD, P - 2); pulse(fr, x, y, t, GREEN if t >= T_OUT else RD, 110)
        if t >= S('n49'):
            rng = np.random.default_rng(4); n = int(90 * ease((t - S('n49')) / 3))
            for i in range(n):
                xx, yy = scr(3.0 + rng.normal(0, 1.1), 50.35 + rng.normal(0, 0.55), c); cv2.circle(fr, (int(xx), int(yy)), 5, GREEN, -1, cv2.LINE_AA); cv2.circle(glow, (int(xx), int(yy)), 8, (40, 110, 60), -1)
    if sid == 'count' and t >= S('n54'):
        for code, nm in (('44', 'NANTES'), ('67', 'STRASBOURG'), ('31', 'TOULOUSE'), ('69', 'LYON')):
            dept_tag(fr, code, nm, c, BL, fade_in(t, TREV[code], 0.25), 'l' if code == '67' else 'b')
    if sid == 'final':
        if t < S('cl3') - 0.3:
            for code, nm, tk, sd in (('29', 'FINISTÈRE', T_29, 'r' if V else 'b'), ('75', 'PARIS', T_75, 'r')):
                done = t >= tk
                txt = nm + (' · 62% CLAIRE' if done and code == '29' else ' · 71% CLAIRE' if done else ' · ?')
                x, y = dept_xy(code, c); pulse(fr, x, y, t, BL if done else (255, 255, 255), 90)
                dept_tag(fr, code, txt, c, BL if done else (200, 205, 214), fade_in(t, S('n55') + (1.6 if code == '29' else 3.2), 0.3) if not done else 1, sd)
    if sid == 'codes':
        x, y = pt((2.316, 48.870), 'ÉLYSÉE PALACE', 'b' if V else 'r', BL, P, fade_in(t, S('n62'), 0.4))
        if t < S('n62'):
            rng = np.random.default_rng(int(t * 3))
            for i in range(5):       # fireworks over the city
                p = np.random.default_rng(i * 7 + int(t / 1.6 + i * 0.37)).random(3); age = (t + i * 0.6) % 1.6
                x, y = W * (0.06 + 0.88 * p[0]), H * (0.30 + 0.50 * p[1]); col = [(120, 190, 255), (255, 255, 255), (255, 120, 100)][i % 3]; k = max(0, 1 - age / 1.6)
                for j in range(14):
                    r = 90 * ease(age / 1.0); q = j * math.tau / 14
                    cv2.circle(glow, (int(x + r * math.cos(q)), int(y + r * math.sin(q) + 18 * age * age)), 9, tuple(int(v * k) for v in col), -1)
    if sid == 'union':
        if t < S('n66'):
            pt(WARSAW, 'WARSAW', 't', GREEN if t >= T_STOP else RD, P - 2)
            if t >= S('n65'): pt(CONST, 'CONSTANȚA · MIHAI', 'l' if V else 'b', AMBER, P - 2, fade_in(t, S('n65'), 0.3))
        if t >= S('n67') - 0.2 and t < S('n68'):
            m = scr(*MOSCOW, c)
            for i, p in enumerate(EU27.values()):
                u = ease((t - T_FAKES27 - 0.05 * i) / 1.0)
                if u <= 0: continue
                pth = bez(m, scr(*p, c), 0.10, 50); draw_line = [tuple(q) for q in pth[:max(2, int(50 * u)):2]]
                dashed(fr, draw_line, (235, 90, 75), 2, 9)
                x, y = pth[max(0, int(49 * u))]; cv2.circle(fr, (int(x), int(y)), 5, (255, 130, 110), -1, cv2.LINE_AA); cv2.circle(glow, (int(x), int(y)), 10, (200, 50, 40), -1)
            pt(MOSCOW, 'MOSCOW', 'l' if V else 'r', RD, P)
        elif t >= S('n66'):
            for i, p in enumerate(EU27.values()):
                x, y = scr(*p, c); k = fade_in(t, W_('n66', 'Everywhere', 0.8) + 0.03 * i, 0.3)
                if k > 0 and on_screen(x, y): cv2.circle(fr, (int(x), int(y)), 6, (255, 214, 92), -1, cv2.LINE_AA); cv2.circle(glow, (int(x), int(y)), 10, (200, 150, 50), -1)


# ------------------------------------------------------------------ overlays
def _win(t, t0, t1, d=0.35): return fade_in(t, t0, d) * (1 - fade_in(t, t1 - d, d))


def poster(fr, t, t0, t1, big, small, foot, col, x=None, graf=None, graf_t=0):
    a = _win(t, t0, t1)
    if a <= 0: return
    w, h = (760, 560) if V else (620, 470)
    x = (W - w) // 2 if V else (x or 90); y = 520 if V else 200
    u = ease((t - t0) / 0.5); y += int((1 - u) * 40)
    rect(fr, x + 14, y + 14, x + w + 14, y + h + 14, (0, 0, 0), 0.5 * a)
    rect(fr, x, y, x + w, y + h, (240, 238, 232), a)
    rect(fr, x, y, x + w, y + 22, (30, 60, 140), a); rect(fr, x, y + h - 74, x + w, y + h, col, a)
    sz = 116 if len(big) < 14 else 84
    ls = wrap(big, 'osw', sz, w - 60)
    for i, ln in enumerate(ls[:3]): blit(fr, text_spr(ln, 'osw', sz, (22, 26, 40), 700), x + w // 2, y + (40 if len(ls) > 1 else 90) + i * int(sz * 1.18), a, 'ct')
    if not graf: blit(fr, text_spr(small, 'mont', 34, (90, 94, 108), 700), x + w // 2, y + h - 126, a, 'ct')
    blit(fr, text_spr(foot, 'mono', 22, (255, 255, 255), 500), x + w // 2, y + h - 50, a, 'ct')
    if graf and t >= graf_t:
        s_ = Image.new('RGBA', (520, 160), (0, 0, 0, 0)); ImageDraw.Draw(s_).text((260, 80), graf, font=font('osw', 96, 700), fill=(205, 25, 25, 255), anchor='mm')
        blit(fr, np.array(s_.rotate(-6, expand=True, resample=Image.BICUBIC)), x + w // 2, y + 312 + (40 if V else 0), a * fade_in(t, graf_t, 0.15), 'cm')


def gauge(fr, t, t0, t1):
    """the count: two bars that meet, percentage counted and gap in votes"""
    a = _win(t, t0, t1)
    if a <= 0: return
    b, cnt, gap = counted(t)
    w = 1000 if V else 640; x = 40; y = 500 if V else 128; h = 206
    rect(fr, x, y, x + w, y + h, (6, 9, 15), 0.90 * a)
    blit(fr, text_spr('THE PRESIDENT', 'osw', 30, AMBER, 600, track=1), x + 22, y + 12, a)
    blit(fr, text_spr('CLAIRE', 'osw', 30, VBLUE, 600, track=1), x + w - 22, y + 12, a, 'rt')
    if cnt > 0:
        blit(fr, text_spr(f'{100 - b:.1f}%', 'osw', 60, (255, 255, 255), 700), x + 22, y + 46, a)
        blit(fr, text_spr(f'{b:.1f}%', 'osw', 60, (255, 255, 255), 700), x + w - 22, y + 46, a, 'rt')
        xm = x + 22 + (w - 44) * (100 - b) / 100
        rect(fr, x + 22, y + 134, xm, y + 158, AMBER, a); rect(fr, xm, y + 134, x + w - 22, y + 158, VBLUE, a)
    else: rect(fr, x + 22, y + 134, x + w - 22, y + 158, (50, 56, 70), a)
    rect(fr, x + w / 2 - 2, y + 124, x + w / 2 + 2, y + 168, (255, 255, 255), a)
    blit(fr, text_spr(f'COUNTED {cnt:.0f}%', 'mono', 22, (170, 178, 192), 500), x + 22, y + 168, a)
    lab = f'GAP {fmt(round(abs(gap) / 10000) * 10000)} VOTES' if cnt > 0 else 'BASED ON THE REAL 2005 MAP'
    blit(fr, text_spr(lab, 'mono', 22, (170, 178, 192), 500), x + w - 22, y + 168, a, 'rt')
    if cnt > 0 and t < T_WIN: blit(fr, text_spr('50%', 'mono', 20, (255, 255, 255), 500), x + w / 2, y + 96, a, 'ct')


_IDF = ['75', '92', '93', '94', '78', '91', '95', '77']


def inset(fr, t, t0, t1):
    """Paris region, enlarged: its departments are too small on the national map"""
    a = _win(t, t0, t1)
    if a <= 0: return
    w, h = (330, 280) if V else (360, 300); x, y = (W - w - 34, 1480) if V else (W - w - 40, 640)
    rect(fr, x, y, x + w, y + h + 34, (6, 9, 15), 0.9 * a)
    allp = np.concatenate([p for k in _IDF for p in DPT[k]['polys']]); lo, hi = allp.min(0), allp.max(0)
    s = min((w - 20) / (hi[0] - lo[0]), (h - 20) / (hi[1] - lo[1])); q = np.array([x + w / 2, y + 34 + h / 2]) - (lo + hi) / 2 * s
    for k in _IDF:
        ps = [np.round(p * s + q).astype(np.int32) for p in DPT[k]['polys']]
        cv2.fillPoly(fr, ps, shade(R32[k]) if t >= TREV[k] else (58, 64, 80), cv2.LINE_AA); cv2.polylines(fr, ps, True, (12, 16, 26), 2, cv2.LINE_AA)
    blit(fr, text_spr('PARIS REGION', 'mono', 20, (190, 196, 206), 500), x + 12, y + 8, a)


def poll_chart(fr, t, t0, t1, pts):
    """pts: (t_appear, label, president %)"""
    a = _win(t, t0, t1)
    if a <= 0: return
    w, h = (1000, 520) if V else (820, 460); x, y = (40, 510) if V else (W - w - 40, 206)
    rect(fr, x, y, x + w, y + h, (6, 9, 15), 0.90 * a); rect(fr, x, y, x + w, y + 5, AMBER, a)
    blit(fr, text_spr('SECOND ROUND · POLLS', 'osw', 32, (255, 255, 255), 600, track=1), x + 24, y + 16, a)
    blit(fr, text_spr('SIMULATED', 'mono', 18, (150, 158, 172), 500), x + w - 22, y + 28, a, 'rt')
    X = lambda i: x + 110 + i * (w - 220) / (len(pts) - 1)
    Yv = lambda v: y + h - 70 - (v - 40) / 20 * (h - 170)
    for v in (45, 50, 55): cv2.line(fr, (x + 24, int(Yv(v))), (x + w - 24, int(Yv(v))), (90, 98, 116) if v == 50 else (38, 44, 58), 2 if v == 50 else 1, cv2.LINE_AA)
    for sg, col in ((1, AMBER), (-1, VBLUE)):
        prev = None
        for i, (tk, lab, v) in enumerate(pts):
            k = ease((t - tk) / 0.5)
            if k <= 0: break
            vv = v if sg > 0 else 100 - v; p = (X(i), Yv(vv))
            if prev is not None: cv2.line(fr, (int(prev[0]), int(prev[1])), (int(prev[0] + (p[0] - prev[0]) * k), int(prev[1] + (p[1] - prev[1]) * k)), col, 6, cv2.LINE_AA)
            if k > 0.9 or i == 0:
                cv2.circle(fr, (int(p[0]), int(p[1])), 10, col, -1, cv2.LINE_AA)
                if not (vv == 50 and sg < 0): blit(fr, text_spr(f'{vv:.0f}', 'osw', 44, (255, 255, 255) if vv == 50 else col, 700), p[0], p[1] - 62 if sg > 0 else p[1] + 12, a, 'ct')
            if sg > 0: blit(fr, text_spr(lab, 'mono', 20, (170, 178, 192), 500), p[0], y + h - 40, a * k, 'ct')
            prev = p


def recording(fr, t):
    """the fake: a voice message with a waveform, then the stamp"""
    t0, t1 = T_VOICE, S('n40') - 0.1
    a = _win(t, t0, t1)
    if a <= 0: return
    w, h = (960, 400) if V else (860, 380); x, y = (60, 520) if V else (90, 210)
    rect(fr, x, y, x + w, y + h, (14, 18, 28), 0.94 * a); rect(fr, x, y, x + w, y + 6, (235, 64, 52), a)
    blit(fr, text_spr('LEAKED · 23:36', 'mono', 24, (235, 64, 52), 500), x + 30, y + 26, a)
    blit(fr, text_spr('"CLAIRE" · PHONE CALL WITH BRUSSELS', 'osw', 40, (255, 255, 255), 600), x + 30, y + 62, a)
    n = 58
    for i in range(n):
        v = abs(math.sin(i * 0.9) * math.sin(i * 0.37 + 1)) * (0.55 + 0.45 * math.sin(t * 8 + i * 0.8)); hh = 12 + 105 * v; bx = x + 34 + i * (w - 68) / n
        on = i / n < ((t - t0) / 6.0) % 1.0
        rect(fr, bx, y + 220 - hh / 2, bx + 8, y + 220 + hh / 2, (235, 64, 52) if on else (96, 104, 122), a)
    views = 900000 * ease((t - t0) / (t1 - t0))
    blit(fr, text_spr(f'{fmt(round(views / 1000) * 1000)} VIEWS', 'mono', 26, (240, 170, 70), 500), x + 30, y + h - 56, a)
    if t >= T_FAKE:
        k = fade_in(t, T_FAKE, 0.2)
        s_ = Image.new('RGBA', (560, 170), (0, 0, 0, 0)); d = ImageDraw.Draw(s_)
        d.rectangle([10, 10, 548, 158], fill=(14, 18, 28, 210), outline=(235, 40, 35, 255), width=10)
        d.text((280, 82), 'A.I. FAKE', font=font('osw', 100, 700), fill=(235, 40, 35, 255), anchor='mm')
        blit(fr, np.array(s_.rotate(7, expand=True, resample=Image.BICUBIC)), x + w // 2, y + 220, a * k, 'cm')


def duel(fr, t, t0, t1):
    """debate night: two chairs"""
    a = _win(t, t0, t1)
    if a <= 0: return
    w, h = (480, 330) if V else (620, 330); g = 40 if V else 120; x0 = (W - 2 * w - g) // 2; y = 560 if V else 250
    for i, (nm, sub, col, l) in enumerate((('THE PRESIDENT', 'HE FIRED ONCE', AMBER, 'ALONE'), ('CLAIRE', 'NAVY DOCTOR', VBLUE, 'TOGETHER'))):
        x = x0 + i * (w + g)
        rect(fr, x, y, x + w, y + h, (8, 12, 20), 0.92 * a); rect(fr, x, y, x + w, y + 10, col, a)
        blit(fr, text_spr(sub, 'mono', 22, (150, 158, 172), 500), x + w // 2, y + 34, a, 'ct')
        blit(fr, text_spr(nm, 'osw', 62 if V else 72, (255, 255, 255), 700), x + w // 2, y + 70, a, 'ct')
        blit(fr, text_spr(l, 'osw', 48, col, 700, track=4), x + w // 2, y + 196, a, 'ct')
    blit(fr, text_spr('VS', 'osw', 54, (235, 64, 52), 700, stroke=4), W // 2, y + h // 2, a, 'cm')
    for i, (nm, key) in enumerate((('PRICES', 'prices'), ('FARMS', 'farms'), ('PENSIONS', 'pensions'))):
        k = a * fade_in(t, W_('n32', key, 0.3 + 0.12 * i), 0.25)
        pill(fr, nm, W // 2 + (i - 1) * (300 if V else 330), y + h + 60, 34, (255, 255, 255), (40, 48, 66), k, 'cm')


def two_clocks(fr, t, t0, t1):
    a = _win(t, t0, t1)
    if a <= 0: return
    w = 480 if V else 400; h = 300; x0 = 40 if V else W - 2 * w - 80; y = 520 if V else 206
    for i, (nm, d, left, col, key) in enumerate((('THE FRENCH VOTE', '2 MAY', 11, VBLUE, 'vote'), ('THE POLISH BOMB', '20 MAY', 29, (235, 64, 52), 'bomb'))):
        x = x0 + i * (w + 40); k = a * fade_in(t, W_('n27', key, 0.4 + 0.3 * i), 0.3)
        rect(fr, x, y, x + w, y + h, (8, 12, 20), 0.92 * k); rect(fr, x, y, x + w, y + 8, col, k)
        blit(fr, text_spr(nm, 'osw', 36, (200, 206, 216), 600), x + w // 2, y + 26, k, 'ct')
        blit(fr, text_spr(d, 'osw', 100, (255, 255, 255), 700), x + w // 2, y + 76, k, 'ct')
        blit(fr, text_spr(f'IN {left} DAYS', 'mono', 28, col, 500), x + w // 2, y + 236, k, 'ct')


REAL_RULE = [(S('n11') + 0.8, 'RULE · REAL', 'FRANCE', '500 signatures to run for president', 'From elected officials in at least 30 departments.', (60, 130, 245))]
NOTE_DANZIG = [(S('n29') + 1.0, 'HISTORY · REAL', '4 MAY 1939', '"Mourir pour Dantzig ?"', 'A French newspaper asks if Danzig is worth a war. Germany attacks on 1 September.', (240, 170, 70))]
NOTE_LEAK = [(S('n40') + 1.2, 'HISTORY · REAL', '5 MAY 2017', '20,000 campaign emails leaked', 'Two days before the vote. The campaign says fakes were mixed in.', (60, 130, 245)),
             (S('n41') + 0.6, 'STATEMENT · REAL', '29 APR 2025', 'Paris blames APT28, a GRU unit', 'Russian military intelligence. It cites the 2017 French elections.', (235, 64, 52))]
NOTE_BOMB = [(S('n46') + 0.6, 'POLICE · SIMULATION', '09:10', 'Bomb threat: 400 polling stations', 'Same email, same minute, 71 departments.', (235, 64, 52))]
NOTE_US = [(S('n47') + 1.6, 'HISTORY · REAL', '5 NOV 2024', 'Fake bomb threats at US polling places', 'The FBI: many appear to come from Russian email domains.', (60, 130, 245))]
NOTE_CONST = [(S('n66') + 1.4, 'HISTORY · REAL', '1992 – 2008', 'Six changes to the French constitution', 'All of them needed for Europe: from Maastricht to Lisbon.', (60, 130, 245))]
ROUNDS = [('1', 'FIRST ROUND', 'Everybody runs. The top two stay.', (150, 158, 172)),
          ('2', 'SECOND ROUND', 'Two weeks later. Two names.', (90, 160, 255)),
          ('½', 'MORE THAN HALF', 'Of all valid votes. One vote is enough.', (240, 170, 70))]
POLL = [('1', 'JOIN EUROPE', 'France in the federation', (90, 160, 255)),
        ('2', 'FRANCE ALONE', 'Keep the bomb, keep the distance', (240, 170, 70)),
        ('3', 'STAY AT HOME', 'No vote at all', (150, 158, 172))]


def overlays(fr, t, sid, c):
    wall = any(S(ids[0]) - 0.35 <= t <= E(ids[-1]) + 0.35 for ids in GRIDS.values())
    BLU, RD = (90, 160, 255), (235, 64, 52)
    if sid == 'open':
        big_title(fr, 'TOO CLOSE', 'TO SAY IT', _win(t, S('c0b') + 0.2, S('title') - 0.2))
    if sid == 'rally':
        army_panel(fr, t, 'HOW POPULAR IS HE?', [('fr', 'BEFORE THE SHOT', 0, 34, S('n1') + 1.6, S('n1') + 2.4, (150, 158, 172), '%'),
                                                  ('fr', 'AFTER THE SHOT', 34, 61, S('n2') + 3.0, S('n2') + 4.6, AMBER, '%')], S('n1') + 1.2, S('n3') - 0.2, note='SIMULATED · 2032')
        poster(fr, t, W_('n3', 'posters', 0.4), S('ch1') + 999 if False else S('n4') - 0.05, 'PROTÉGÉS', '"Protected"', 'THE PRESIDENT · 2032', (30, 60, 140))
    if sid == 'europe':
        army_panel(fr, t, 'THE FEDERATION', [('eu', 'FOUNDING COUNTRIES', 0, 18, W_('n4', 'eighteen', 0.45), W_('n4', 'eighteen', 0.45) + 1, BLU, ''),
                                              ('eu', 'NUCLEAR WEAPONS', 0, 0, W_('n4', 'single', 0.8), W_('n4', 'single', 0.8) + 0.4, RD, '')], S('n4') + 0.8, S('n5') - 0.2, note='SIMULATED · 2032')
        if S('n5') <= t:
            big_title(fr, 'POLAND QUITS', 'THE NUCLEAR TREATY', _win(t, W_('n5', 'notice', 0.5), S('n6') - 0.1), 540 if V else 330)
            big_title(fr, '20 MAY 2032', 'FREE TO BUILD A BOMB', _win(t, S('n6') + 0.3, S('ch2') - 0.1), 540 if V else 330)
    if sid == 'brest':
        army_panel(fr, t, 'ONE ANSWER, NINE SECONDS', [('fr', 'VIEWS IN THREE DAYS', 0, 60e6, S('n10') + 0.3, S('n10') + 3.0, BLU, '')], S('n10') + 0.1, S('n11') - 0.2, note='SIMULATED')
    if sid == 'signs':
        notif_stack(fr, t, REAL_RULE, S('n12') - 0.3)
        army_panel(fr, t, 'THE RACE TO RUN', [('fr', 'SIGNATURES (500 NEEDED)', 0, 511, S('n12') - 0.2, E('n12') - 0.6, AMBER, ''),
                                               ('fr', 'DEPARTMENTS (30 NEEDED)', 0, 74, S('n12') - 0.2, E('n12') - 1.2, BLU, '')], S('n12') - 0.2, S('ch3') - 0.2, note='SIMULATED')
    if sid == 'oldno':
        army_panel(fr, t, 'REFERENDUM · 29 MAY 2005', [('fr', 'NO', 0, 54.67, W_('n14', 'Almost', 0.7), W_('n14', 'Almost', 0.7) + 1.2, AMBER, '%'),
                                                        ('fr', 'YES', 0, 45.33, W_('n14', 'Almost', 0.7) + 0.8, W_('n14', 'Almost', 0.7) + 1.8, BLU, '%')], S('n14') + 0.6, S('n16') - 0.2, note='REAL RESULT')
        act = max([i for i, (w, f) in enumerate((('rounds', 0.35), ('second', 0.6), ('winner', 0.8))) if t >= W_('n16', w, f)], default=-1)
        board(fr, t, 'HOW FRANCE ELECTS A PRESIDENT', ROUNDS, S('n16') + 0.4, S('n17') - 0.2, act=act, accent=(60, 130, 245))
        army_panel(fr, t, 'CLOSEST RACE EVER · 1974', [('fr', 'DIFFERENCE IN VOTES', 0, 424599, W_('n17', 'four', 0.5), W_('n17', 'four', 0.5) + 1.6, RD, '')], S('n17') + 0.5, S('ch4') - 0.2, note='REAL')
    if sid == 'round1':
        army_panel(fr, t, 'FIRST ROUND · 18 APRIL 2032', [('fr', 'THE PRESIDENT', 0, 36, W_('n20', 'thirty', 0.5), W_('n20', 'thirty', 0.5) + 1, AMBER, '%'),
                                                           ('fr', 'CLAIRE', 0, 23, S('n22') + 0.2, S('n22') + 1.2, BLU, '%'),
                                                           ('fr', 'LEAD OVER THIRD PLACE', 0, 90000, W_('n22', 'ninety', 0.7), W_('n22', 'ninety', 0.7) + 0.8, (200, 205, 214), '')],
                   S('n20') + 0.6, S('tv1a') - 0.5, note='SIMULATED')
        big_title(fr, '13 POINTS BEHIND', '14 DAYS LEFT', _win(t, S('n23') + 0.2, S('ch5') - 0.1), 540 if V else 330)
    if sid == 'warsaw':
        a_ = S('n25')
        big_title(fr, 'FRANCE JOINS', 'THE JETS STAY', _win(t, W_('n25', 'time', 0.85) - 1.2, S('n26') - 0.05), 540 if V else 640)
        big_title(fr, 'FRENCH BUTTON', 'EUROPEAN SHIELD', _win(t, S('n26') + 0.4, S('pl1') - 0.2), 540 if V else 640)
        two_clocks(fr, t, S('n27') + 0.3, S('n28') - 0.05)
    if sid == 'posters':
        poster(fr, t, W_('n28', 'question', 0.55), S('n29') + 0.7, 'MOURIR POUR VARSOVIE ?', '"Die for Warsaw?"', 'PARIS · 22 APRIL 2032', (150, 30, 30))
        notif_stack(fr, t, NOTE_DANZIG, S('n30') - 0.2)
        poll_chart(fr, t, S('n30') + 0.2, S('ch6') - 0.05, [(T_POLL[0], '22 APR', 56), (T_POLL[1], '24 APR', 54), (T_POLL[2], '27 APR', 52)])
    if sid == 'debate':
        duel(fr, t, S('n31') + 0.2, S('n33') - 0.05)
        big_title(fr, 'A MISSILE FLIES', 'DO YOU FIRE?', _win(t, T_ASK, S('pr2') - 0.2), 540 if V else 330)
        big_title(fr, 'DETERRENCE', 'IS DOUBT', _win(t, W_('n35', 'deterrence', 0.35), S('n36') - 0.1), 540 if V else 330)
        poll_chart(fr, t, S('n36') + 0.1, S('n36b') + 0.05, [(0, '22 APR', 56), (0, '24 APR', 54), (0, '27 APR', 52), (T_POLL[3], '29 APR', 50)])
    if sid == 'debate' and t >= S('n36b'): poster(fr, t, S('n36b') + 0.1, S('ch7') - 0.05, 'PROTÉGÉS', '"Protected"', 'LYON · 29 APRIL 2032', (30, 60, 140), x=(W - 620) // 2, graf='DE QUOI ?', graf_t=W_('n36b', 'Protected', 0.7))
    if sid == 'voice':
        big_title(fr, '24 MINUTES', 'THEN SILENCE', _win(t, S('n37') + 1.0, T_VOICE - 0.05), 540 if V else 330)
        recording(fr, t)
        notif_stack(fr, t, NOTE_LEAK, S('n42') - 0.2)
        army_panel(fr, t, 'THE FAKE VOICE', [(None, 'VIEWS BY SATURDAY NOON', 900000, 30e6, S('n42') + 0.3, S('n42') + 2.6, RD, '')], S('n42') + 0.1, S('n42b') - 0.1, note='SIMULATED')
        big_title(fr, 'NOT HER VOICE', 'NOTE REMOVED BY POLICE', _win(t, W_('n42b', 'note', 0.25), S('n43') - 0.05), 540 if V else 330)
    if sid == 'vilnius':
        army_panel(fr, t, 'SUNDAY, 07:30', [('fr', 'THE FAKE, VIEWS', 30e6, 33e6, S('n44') + 0.2, S('n44') + 1.5, RD, ''), ('lt', 'RŪTA, VIEWS', 0, 41e6, S('n44') + 0.4, S('n44') + 2.4, GREEN, '')],
                   S('n44') + 0.1, S('ch8') - 0.1, note='SIMULATED')
    if sid == 'sunday':
        notif_stack(fr, t, NOTE_BOMB, S('n47') + 0.9)
        notif_stack(fr, t, NOTE_US, S('n48') - 0.2)
        big_title(fr, 'FRANCE VOTES', '2 MAY 2032', _win(t, S('n45') + 0.5, S('n46') - 0.1), 540 if V else 330)
    if sid == 'lille':
        big_title(fr, 'VOTE OUTSIDE', 'IN THE RAIN', _win(t, S('n49') + 0.2, S('n50') - 0.05), 540 if V else 330)
        army_panel(fr, t, 'TURNOUT AT 17:00', [('fr', 'VOTED SO FAR', 0, 79, S('n50') + 0.4, S('n50') + 2.0, GREEN, '%')], S('n50') + 0.2, S('ch9') - 0.1, note='SIMULATED')
    if sid == 'count':
        big_title(fr, '20:00', 'NO FACE ON THE SCREEN', _win(t, S('n51') + 0.8, S('tv2a') - 0.4), 540 if V else 330)
        gauge(fr, t, S('n52') + 0.1, S('n55') + 0.35)
        inset(fr, t, S('n54') - 0.2, S('n55') + 0.35)
    if sid == 'final':
        gauge(fr, t, S('n55') - 0.4, S('n59') - 0.05)
        inset(fr, t, S('n55') - 0.4, S('n59') - 0.05)
        army_panel(fr, t, 'THE CLOSEST RUNOFFS', [('fr', '1974 · REAL', 424599, 424599, S('n59') + 0.2, S('n59') + 0.4, (200, 205, 214), ''),
                                                        ('fr', '2032 · SIMULATED', 0, 280000, W_('n59', 'two', 0.2), W_('n59', 'two', 0.2) + 1.4, BLU, '')], S('n59') + 0.05, S('n60') - 0.1, note='GAP IN VOTES', side='l')
        army_panel(fr, t, 'DEPARTMENTS WON, OF 96', [('fr', 'THE PRESIDENT', 0, 61, S('n60') + 0.4, S('n60') + 1.4, AMBER, ''), ('fr', 'CLAIRE', 0, 35, W_('n60', 'thirty', 0.35), W_('n60', 'thirty', 0.35) + 1, BLU, '')],
                   S('n60') + 0.1, S('cl3') - 0.3, note='SIMULATED', side='l')
        big_title(fr, 'FRANCE', 'IS READY', _win(t, T_READY, S('ch10') - 0.05), 540 if V else 330)
    if sid == 'codes':
        big_title(fr, 'HALF SINGS', 'HALF IS SILENT', _win(t, S('n61') + 0.5, S('n62') - 0.1), 540 if V else 330)
        big_title(fr, 'THE CODES', 'CHANGE HANDS', _win(t, W_('n62', 'codes', 0.55), S('n63') - 0.05), 540 if V else 330)
        big_title(fr, '"FROM NOW ON,', 'YOU WILL SLEEP BADLY"', _win(t, W_('n63', 'From', 0.5), S('n64') - 0.05), 540 if V else 330)
    if sid == 'union':
        army_panel(fr, t, 'THE FEDERATION', [('eu', 'FOUNDING COUNTRIES', 0, 18, W_('n65', 'Eighteen', 0.55), W_('n65', 'Eighteen', 0.55) + 0.8, BLU, ''),
                                              ('fr', 'WITH FRANCE', 18, 19, W_('n65', 'Nineteen', 0.7), W_('n65', 'Nineteen', 0.7) + 0.6, CYAN, '')], W_('n65', 'counts', 0.5), S('n66') - 0.2, note='SIMULATED')
        notif_stack(fr, t, NOTE_CONST, W_('n66', 'people', 0.65) - 0.2)
        big_title(fr, 'ONE NIGHT', '27 REFERENDUMS', _win(t, W_('n66', 'Everywhere', 0.85), S('n67') - 0.05), 540 if V else 640)
        big_title(fr, '27 VOTES', '27 FAKE VOICES', _win(t, T_FAKES27, S('n68') - 0.05), 540 if V else 640)
        act = max([i for i, w in enumerate(['One', 'Two', 'Three']) if t >= W_('n68', w + ':', 0.45 + 0.17 * i)], default=-1)
        board(fr, t, 'HOW WOULD YOU VOTE? 1, 2 OR 3', POLL, S('n68') + 0.2, S('end') + (1.4 if PART else 0.1), act=act, accent=AMBER)
    lower_third(fr, t, 'open', 'ELECTION DESK · PARIS', 'FR')
    for lid in ('pr1', 'cl1', 'pl1', 'pr2', 'cl2', 'lt1', 'cl3'):
        statement(fr, t, lid)
    if not wall:
        legend(fr, t, sid)
    tv_wall(fr, t)
    draw_hud(fr, t)
    if t >= S('end') + 0.3 and not PART:
        end_card(fr, t)
    draw_subs(fr, t)
    part_overlay(fr, t)


def legend(fr, t, sid):
    items = []
    if sid == 'europe': items = [('18 FOUNDERS', BLUE), ('OUTSIDE', AMBER)] + ([('LEAVING THE TREATY', REDC)] if t >= W_('n5', 'Poland', 0.2) else [])
    if sid == 'oldno' and t >= W_('n14', 'Almost', 0.7): items = [('YES · 2005', VBLUE), ('NO · 2005', AMBER)]
    if sid == 'round1' and t >= S('n20') and t < S('tv1a'): items = [('PRESIDENT LEADS', AMBER)] + ([('CLAIRE LEADS', VBLUE)] if t >= W_('n21', 'Brittany', 0.75) else [])
    if sid == 'union' and t < S('n66'): items = [('18 FOUNDERS', BLUE)] + ([('FRANCE', CYAN)] if t >= W_('n65', 'Nineteen', 0.7) else [])
    if not items: return
    x, y = (44, 1470) if V else (30, 200)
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
    blit(fr, text_spr('NEXT · EPISODE 9', 'mono', 30, (240, 170, 70), 500), W // 2, y, a, 'ct')
    blit(fr, text_spr('27 REFERENDUMS', 'osw', 104 if V else 120, (235, 64, 52), 700), W // 2, y + 50, a, 'ct')
    blit(fr, text_spr('ONE NIGHT DECIDES EUROPE', 'osw', 54 if V else 50, (255, 255, 255), 600), W // 2, y + (250 if V else 220), a, 'ct')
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
        blit(fr, text_spr('EPISODE 8 · SEASON 2', 'mono', 34, (240, 170, 70), 500, track=4), W // 2, H // 2 - 190, a, 'ct')
        blit(fr, text_spr('EUROPA 2031', 'osw', int((170 if V else 190) * z), (255, 255, 255), 700, track=6), W // 2, H // 2 - 130, a, 'ct')
        for i, ln in enumerate(wrap('THE FRENCH ELECTION', 'osw', 64, W - 120)):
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
    return fr




# ------------------------------------------------------------------ TikTok parts (numbered 43–48)
PART_OFS = 42
PARTS = {
    1: (0.0, S('ch2') - 0.3, 'ONE VOTE DECIDES IF EUROPE HAS A BOMB'),
    2: (S('n7') - 0.2, S('ch3') - 0.3, 'ONE QUESTION. 60 MILLION PEOPLE HEARD IT'),
    3: (S('n19') - 0.2, S('n28') - 0.3, 'AN UNKNOWN DOCTOR VS THE MAN WHO USED THE BOMB'),
    4: (S('n31') - 0.2, S('n40') - 0.3, 'A MISSILE FLIES TO WARSAW. DO YOU FIRE?'),
    5: (S('n51') - 0.2, S('ch10') - 0.1, 'FRANCE IS SPLIT IN HALF. ONE CITY DECIDES'),
    6: (S('n61') - 0.2, TOTAL, 'SHE WON. NOW SHE GETS THE NUCLEAR CODES'),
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

