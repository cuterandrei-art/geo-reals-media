
# ================================================================== EPISODE 3 · THE SUWAŁKI GAP
def fmt(n): return f"{int(round(n)):,}"

def W_(line, key, frac=0.5, nth=1):
    return word_at(line, key, frac, nth)


# key moments (word-synced)
T_SUN0 = W_('c0a', 'sun', 0.45)                # cold open: the burst over Lithuania
T_DARK0 = W_('c0b', 'dark', 0.8)
T_GAP = W_('n2', 'Gap', 0.5)
T_65 = W_('n3', 'sixty', 0.3)
T_ISLAND = W_('n4', 'island', 0.5)
T_COLS = S('n5') + 0.4
T_CUT = W_('n8', 'cut', 0.5)
T_EST = W_('n15', 'Christmas', 0.3)
T_BRELL = W_('n16', 'unplugged', 0.4)
T_ANCHOR = W_('n17', 'anchor', 0.4)
T_CABLES = W_('n17', 'dead', 0.5)
T_LAST = W_('n18', 'Gap', 0.5)
T_FIRE = W_('n20', 'fires', 0.5)
T_HITK = [W_('n21', 'bridges', 0.5), W_('n21', 'railway', 0.5), W_('n21', 'substation', 0.6)]
T_MOVE = W_('n23', 'move', 0.4)
T_AIR = S('n24') + 0.6
T_LOSS = W_('n27', 'fourteen', 0.3)
T_PUSH = S('n29') + 0.3
T_NOON = W_('n30', 'noon', 0.4)
T_LAUNCH = W_('n33', 'rises', 0.3)
T_EMP = W_('n34', 'explodes', 0.4)
T_PULSE = W_('n35', 'pulse', 0.4)
T_1962 = W_('n36', 'July', 0.3)
T_BLACK = W_('n37', 'black', 0.5)
T_OFFER = W_('n44', 'offer', 0.5)

ESC = {1: 'TENSION', 2: 'CRISIS', 3: 'REGIONAL WAR', 4: 'BLOC WAR', 5: 'NUCLEAR WAR'}
# (time, values, animate). clock = Vilnius time (= Bucharest time); grid: 0 connected, 1 one link left, 2 island, 3 down
EVENTS = [
    (0.0, dict(date='15 MAR 2031', day=10, clock='13:40', dead=12410, ref=900000, nuc=1, war=35, esc=5, grid=2), False),
    (T_SUN0, dict(nuc=2), True),
    (T_DARK0, dict(grid=3), False),
    (S('ch1'), dict(date='14 MAR 2031', day=9, clock='10:30', dead=9142, ref=760000, nuc=1, grid=0), False),
    (S('ch2'), dict(clock='11:00'), False),
    (S('ch3'), dict(clock='12:00'), False),
    (S('ch4'), dict(clock='23:00'), False),
    (T_CABLES + 0.3, dict(clock='23:58', grid=1), False),
    (S('ch5'), dict(date='15 MAR 2031', day=10, clock='02:00'), False),
    (T_HITK[0] + 0.3, dict(dead=9260), True),
    (T_HITK[2] + 0.3, dict(dead=9310, grid=2), True),
    (S('n23'), dict(clock='04:00', ref=820000), True),
    (S('ch6'), dict(clock='05:00'), False),
    (T_LOSS + 0.3, dict(dead=9356, clock='08:00'), True),
    (S('ch7'), dict(clock='09:00'), False),
    (T_NOON, dict(clock='12:00', dead=12180), True),
    (S('ch8'), dict(clock='13:40'), False),
    (T_EMP, dict(nuc=2), True),
    (T_BLACK, dict(grid=3), False),
    (S('ch9'), dict(clock='18:00', dead=12410, ref=900000), True),
    (S('n41b'), dict(ref=960000), True),
    (S('ch10'), dict(date='16 MAR 2031', day=11, clock='08:00', ref=1050000), True),
]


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

    sub = f'WAR DAY {day}' + (f' · {clock}' if clock else '')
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
        d.text((28, 60), sub, font=font('mono', 22, 500), fill=red)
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



GRID_TXT = {0: ('LITHUANIA GRID · CONNECTED TO EUROPE', (10, 20, 10), (110, 220, 140)),
            1: ('LITHUANIA GRID · ONE LINK LEFT', (20, 10, 0), (240, 170, 70)),
            2: ('LITHUANIA GRID · ISLAND MODE', (20, 10, 0), (240, 170, 70)),
            3: ('LITHUANIA GRID · DOWN · 2.9M WITHOUT POWER', (255, 255, 255), (150, 20, 20))}


def grid_pill(fr, t, s):
    sc = next((o for o in SCENES if o['t0'] <= t < o['t1']), None)
    if sc is None or sc['id'] in ('gap', 'brigade', 'reading', 'title', 'ch1', 'ch2', 'ch3'): return
    if sc['id'] == 'cables' and t < T_ANCHOR: return
    txt, fg, bg = GRID_TXT[s.get('grid', 0)]
    if s.get('grid', 0) == 3 and int(t * 2) % 2 == 0:
        bg = (215, 38, 32)
    x, y = (W // 2, 455) if V else (W - 30, 150)
    pill(fr, txt, x, y, 26 if V else 22, fg, bg, 1, 'cm' if V else 'rm')


def draw_hud(fr, t):
    if os.environ.get('NOHUD'): return          # clean frames for thumbnails and covers
    s = hud_state(t)
    blink = (s['esc'] >= 4) and int(t * 2) % 2 == 0
    spr = hud_sprite(s['date'], s['day'], s.get('clock', ''), int(s['dead']), int(s['ref']), int(round(s['nuc'])),
                     int(round(s['war'])), s['esc'], blink)
    if V:
        blit(fr, spr, 40, 150)
    else:
        blit(fr, spr, 0, 0)
        blit(fr, text_spr('SIMULATION · NOT REAL', 'mono', 18, (240, 170, 70), 500), W - 30, 112, 1, 'rt')
    grid_pill(fr, t, s)


# ------------------------------------------------------------------ places
SUWALKI = (22.93, 54.10); ELK = (22.36, 53.83); ALYTUS = (24.05, 54.40); VILNIUS = (25.28, 54.69)
RUDN = (25.05, 54.40); KALIN = (20.51, 54.71); BALTIYSK = (19.91, 54.65); GRODNO = (23.83, 53.68)
KAUNAS = (23.90, 54.90); RIGA = (24.11, 56.95); TALLINN = (24.75, 59.44); HELSINKI = (24.94, 60.17)
WARSAW = (21.01, 52.23); MINSK = (27.56, 53.90); MOSCOW = (37.62, 55.75); KLAIPEDA = (21.13, 55.70)
BXL = (4.35, 50.85); WASH = (-77.04, 38.90); BURST = (23.95, 55.25)
GAP_N = (22.79, 54.36); GAP_S = (23.50, 53.89); GAP_MID = (23.12, 54.14)
BALTS = {'LTU', 'LVA', 'EST'}
ALL = list(COUNTRIES.keys())
CH_COL.update({'BALTIJOS ŽINIOS': (20, 140, 90), 'NOVOSTI 1': (120, 30, 30)})
# real interconnectors (approximate landing points); BRELL = the old ring with Russia/Belarus
CABLES = [('ESTLINK 1', [(24.56, 59.42), (24.62, 59.80), (24.70, 60.15)]),
          ('ESTLINK 2', [(27.05, 59.36), (26.30, 59.80), (25.40, 60.38)]),
          ('NORDBALT', [(21.13, 55.70), (19.0, 56.0), (17.2, 56.4), (15.90, 56.75)])]
LITPOL = [(24.05, 54.40), (23.55, 54.22), (22.95, 54.02), (22.36, 53.83)]
BRELL = [[(27.0, 59.0), (28.2, 59.4)], [(26.6, 56.5), (28.5, 56.2)], [(25.5, 54.3), (26.6, 54.1)], [(24.3, 53.95), (24.6, 53.6)]]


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



SCENES = [
    dict(id='open', t0=0.0, t1=S('title'), a=cam(25.10, 54.75, kmv(190, 220)), b=cam(23.9, 55.15, kmv(820, 900)),
         poi=(25.28, 54.69, 70)),
    dict(id='title', t0=S('title'), t1=S('ch1'), card=True),
]
# (chapter card, first line, scene id, camera from, camera to, close-up for a TikTok part opening)
_CH = [('ch1', 'n1', 'gap', cam(24.5, 55.6, kmv(1500, 1700)), cam(23.10, 54.12, kmv(260, 300)), (22.93, 54.10, 60)),
       ('ch2', 'n6', 'brigade', cam(24.5, 54.35, kmv(420, 480)), cam(25.10, 54.48, kmv(150, 170)), (25.05, 54.40, 45)),
       ('ch3', 'n10', 'reading', cam(25.6, 54.8, kmv(700, 800)), cam(31.0, 55.2, kmv(1700, 1900)), (25.28, 54.69, 60)),
       ('ch4', 'n14', 'cables', cam(21.0, 58.6, kmv(1500, 1700)), cam(22.8, 55.6, kmv(820, 900)), (21.13, 55.70, 60)),
       ('ch5', 'n20', 'kalin', cam(20.55, 54.70, kmv(260, 300)), cam(22.6, 54.15, kmv(420, 480)), (20.51, 54.71, 50)),
       ('ch6', 'n24', 'sky', cam(22.4, 54.4, kmv(820, 900)), cam(23.0, 54.2, kmv(480, 560)), (23.0, 54.2, 110)),
       ('ch7', 'n29', 'corridor', cam(23.3, 54.05, kmv(420, 480)), cam(23.1, 54.15, kmv(200, 230)), (23.1, 54.12, 55)),
       ('ch8', 'n33', 'emp', cam(21.5, 54.9, kmv(700, 760)), cam(23.9, 55.15, kmv(1300, 1450)), (20.51, 54.71, 70)),
       ('ch9', 'n39', 'darknorth', cam(25.28, 54.69, kmv(120, 140)), cam(24.2, 55.0, kmv(700, 780)), (25.28, 54.69, 35)),
       ('ch10', 'n44', 'offer', cam(30.0, 54.5, kmv(2600, 2800)), cam(12.0, 50.0, kmv(3600, 3900)), (37.62, 55.75, 120))]
for k, (ch, first, sid, a, b, poi) in enumerate(_CH):
    nxt = _CH[k + 1][0] if k + 1 < len(_CH) else None
    SCENES.append(dict(id=ch, t0=S(ch), t1=S(first), card=True))
    SCENES.append(dict(id=sid, t0=S(first), t1=S(nxt) if nxt else TOTAL + 1, a=a, b=b, poi=poi))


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
    if w < 0.45:  # whip: fast pan settling on the opening frame
        k = (1 - ease(w / 0.45))
        c = c + np.array([k * 0.55 * W / c[2], -k * 0.12 * H / c[2], 0])
    if V:
        n = int(w // SHOT)
        z, dx, dy = _PUNCH[n % len(_PUNCH)] if n else _PUNCH[0]
        uu = (w % SHOT) / SHOT
        z *= 1 + 0.05 * uu                              # slow push inside each shot
        c = np.array([c[0] + dx * W / c[2] * 0.5, c[1] + dy * H / c[2] * 0.5, c[2] * z])
    if PART and sc.get('poi'):
        p0 = PARTS[PART][0]
        if p0 - 0.5 <= t < p0 + 2.6:                   # parts open on a close-up, never the wide map
            k = 1 - ease(max(0.0, (t - p0 - 1.6) / 1.0))
            cp = cam(*sc['poi']); cp[2] *= 1 + 0.06 * min(1, (t - p0 + 0.5) / 2.6)
            c = lerp_cam(c, cp, k) if k < 1 else cp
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



_MASK_CACHE = {}


def poly_mask(isos, c, q=4):
    m = np.zeros((H // q, W // q), np.uint8)
    ps = scr_polys(isos, c)
    if ps:
        cv2.fillPoly(m, [np.round(p / q).astype(np.int32) for p in ps], 255, cv2.LINE_AA)
    return m.astype(np.float32) / 255


def dark_u(t, sid):
    """0..1 progress of the Lithuanian blackout for this scene."""
    if sid == 'open':
        return ease((t - T_SUN0 - 0.3) / max(T_DARK0 - T_SUN0 + 0.6, 0.5)) if t > T_SUN0 else 0.0
    if sid == 'emp':
        return ease((t - T_PULSE) / 3.2) if t > T_PULSE else 0.0
    if sid in ('darknorth', 'offer'):
        return 1.0
    return 0.0


def blackout(c, t, sid):
    m = np.ones((H, W), np.float32)
    u = dark_u(t, sid)
    if sid in ('kalin', 'sky', 'corridor', 'emp') and u < 1:
        m *= 1 - 0.18 * poly_mask({'LTU'}, c, 8).repeat(8, 0).repeat(8, 1)[:H, :W] * (fade_in(t, T_HITK[2], 1.0) if sid == 'kalin' else 1)
    if u <= 0: return m
    q = 4
    lt = poly_mask({'LTU'}, c, q) + 0.45 * poly_mask({'LVA'}, c, q)
    bx, by = scr(*BURST, c)
    yy, xx = np.mgrid[0:H // q, 0:W // q]
    d = np.hypot(xx * q - bx, yy * q - by)
    rmax = 520 * km_px(BURST[1], c)
    front = u * rmax
    rng = np.random.default_rng(7)
    noise = cv2.resize(rng.random((12, 20)).astype(np.float32), (W // q, H // q), interpolation=cv2.INTER_NEAREST)
    k = np.clip((front - d * (0.75 + 0.5 * noise)) / (0.08 * rmax + 1), 0, 1)       # city by city, not one clean ring
    if u >= 1: k[:] = 1
    flick = 1.0 if u >= 1 else (0.75 + 0.25 * (np.sin(t * 50) > 0))
    dk = np.clip(lt * k * flick, 0, 1)
    dk = cv2.resize(dk, (W, H), interpolation=cv2.INTER_LINEAR)
    return m * (1 - 0.97 * dk)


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


# ------------------------------------------------------------------ NATO-style unit symbols (friendly rectangle, hostile diamond)
FR_FILL, HO_FILL = (128, 200, 255), (255, 120, 110)


def unit(fr, x, y, side, kind='arm', label='', a=1.0, s=None):
    if a <= 0 or not on_screen(x, y, 60): return
    s = s or (26 if V else 22)
    ov = fr.copy()
    if side == 'f':
        x0, y0, x1, y1 = int(x - s * 1.4), int(y - s), int(x + s * 1.4), int(y + s)
        cv2.rectangle(ov, (x0, y0), (x1, y1), FR_FILL, -1)
        cv2.rectangle(ov, (x0, y0), (x1, y1), (10, 14, 22), 3)
        if kind in ('inf', 'mech'):
            cv2.line(ov, (x0, y0), (x1, y1), (10, 14, 22), 2, cv2.LINE_AA); cv2.line(ov, (x0, y1), (x1, y0), (10, 14, 22), 2, cv2.LINE_AA)
        if kind in ('arm', 'mech'):
            cv2.ellipse(ov, (int(x), int(y)), (int(s * 0.85), int(s * 0.45)), 0, 0, 360, (10, 14, 22), 3, cv2.LINE_AA)
        cv2.putText(ov, 'X', (int(x - 7), y0 - 6), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (240, 242, 245), 2, cv2.LINE_AA)
    else:
        r = int(s * 1.35)
        pts = np.array([[x, y - r], [x + r, y], [x, y + r], [x - r, y]], np.int32)
        cv2.fillPoly(ov, [pts], HO_FILL, cv2.LINE_AA)
        cv2.polylines(ov, [pts], True, (10, 14, 22), 3, cv2.LINE_AA)
        if kind in ('inf', 'mech'):
            cv2.line(ov, (int(x - r * 0.5), int(y - r * 0.5)), (int(x + r * 0.5), int(y + r * 0.5)), (10, 14, 22), 2, cv2.LINE_AA)
            cv2.line(ov, (int(x - r * 0.5), int(y + r * 0.5)), (int(x + r * 0.5), int(y - r * 0.5)), (10, 14, 22), 2, cv2.LINE_AA)
        if kind in ('arm', 'mech'):
            cv2.ellipse(ov, (int(x), int(y)), (int(r * 0.55), int(r * 0.3)), 0, 0, 360, (10, 14, 22), 3, cv2.LINE_AA)
    cv2.addWeighted(ov, a, fr, 1 - a, 0, fr)
    if label:
        blit(fr, text_spr(label, 'mono', 17 if V else 15, (240, 242, 245), 500, stroke=2), x, y + s * 1.5, a, 'ct')


# (side, kind, label, path, t0, t1, appear)
def _units():
    hostile = [('h', 'arm', 'RU', [(23.95, 53.75), (23.60, 53.95), (23.25, 54.08)], T_MOVE, T_MOVE + 9, T_COLS),
               ('h', 'mech', 'BY', [(24.20, 53.85), (23.75, 54.02), (23.40, 54.12)], T_MOVE + 0.6, T_MOVE + 10, T_COLS + 0.4),
               ('h', 'mech', 'RU', [(21.95, 54.48), (22.40, 54.32), (22.85, 54.20)], T_MOVE + 0.3, T_MOVE + 9, T_COLS + 0.8),
               ('h', 'arm', 'RU', [(22.30, 54.62), (22.65, 54.42), (22.98, 54.26)], T_MOVE + 0.9, T_MOVE + 10, T_COLS + 1.2)]
    friendly = [('f', 'arm', 'DE 45', [(25.05, 54.40), (24.40, 54.32), (23.55, 54.22)], T_PUSH, T_NOON, 0.0),
                ('f', 'arm', 'PL', [(22.10, 53.60), (22.55, 53.85), (22.98, 54.05)], T_PUSH + 0.3, T_NOON, 0.0),
                ('f', 'mech', 'PL', [(22.70, 53.50), (23.00, 53.78), (23.20, 54.02)], T_PUSH + 0.6, T_NOON, 0.0),
                ('f', 'mech', 'LT', [(24.30, 54.60), (23.90, 54.42), (23.40, 54.26)], T_PUSH + 0.9, T_NOON, 0.0)]
    return hostile, friendly


HOSTILE, FRIENDLY = _units()


def draw_units(fr, t, c, which, a=1.0):
    for side, kind, lab, pts, t0, t1, ap in which:
        if t < ap: continue
        u = ease((t - t0) / max(t1 - t0, 0.1)) if t > t0 else 0.0
        if side == 'h' and t > T_PUSH:       # pushed back a little by the counter-attack
            u = u - 0.25 * ease((t - T_PUSH) / 6)
        lo, la = path_pt(pts, u)
        x, y = scr(lo, la, c)
        unit(fr, x, y, side, kind, lab, a * fade_in(t, ap, 0.5))


def corridor(fr, t, c, a):
    """The 8 km corridor the counter-attack opens through the gap."""
    if a <= 0: return
    k = ease((t - T_PUSH - 1.0) / max(T_NOON - T_PUSH, 1.0)) if t < T_NOON + 1 else 1.0
    path = [(22.55, 53.88), (22.98, 54.05), (23.30, 54.18), (23.75, 54.30)]
    n = max(2, int(2 + k * 18))
    pts = [path_pt(path, i / 19 * k) for i in range(n)]
    q = np.array([scr(lo, la, c) for lo, la in pts], np.int32)
    w = max(4, int(8 * km_px(54.1, c)))
    ov = fr.copy(); cv2.polylines(ov, [q], False, (90, 160, 255), w, cv2.LINE_AA)
    cv2.addWeighted(ov, 0.35 * a, fr, 1 - 0.35 * a, 0, fr)
    dashed(fr, [tuple(p) for p in q], (180, 215, 255), 2, 14)


# ------------------------------------------------------------------ tankers (anchors) and jets
TANKERS = [((24.6, 59.65), (24.66, 59.72)), ((26.5, 59.72), (26.2, 59.86)), ((18.6, 56.05), (18.1, 56.15))]


def draw_tankers(fr, glow, t, c):
    for k, (p0, p1) in enumerate(TANKERS):
        stop = T_ANCHOR + 0.3 * k
        u = min(1, max(0, (t - S('n14')) / max(stop - S('n14'), 0.1)))
        lo = p0[0] + (p1[0] - p0[0]) * u; la = p0[1] + (p1[1] - p0[1]) * u
        x, y = scr(lo, la, c)
        if not on_screen(x, y): continue
        col = (240, 150, 50)
        L = 15 if V else 13
        ang = math.atan2(*(np.array(scr(*p1, c)) - np.array(scr(*p0, c)))[::-1])
        tri = np.array([[x + L * math.cos(ang), y + L * math.sin(ang)], [x + L * 0.55 * math.cos(ang + 2.5), y + L * 0.55 * math.sin(ang + 2.5)],
                        [x + L * 0.55 * math.cos(ang - 2.5), y + L * 0.55 * math.sin(ang - 2.5)]], np.int32)
        cv2.fillPoly(fr, [tri], col, cv2.LINE_AA)
        cv2.circle(glow, (int(x), int(y)), 9, col, -1, cv2.LINE_AA)
        if t >= stop:
            r = int(10 + 30 * ((t - stop) % 1.2))
            cv2.circle(fr, (int(x), int(y)), r, (240, 150, 50), 1, cv2.LINE_AA)
            if k == 0:
                pill(fr, 'ANCHORS DOWN', x + 22, y - 26, P - 6, (20, 10, 0), (240, 150, 50), fade_in(t, stop, 0.4), 'lm')


_jr = np.random.default_rng(11)
JETS = [('f', 21.6 + 0.9 * _jr.random(), 53.9 + 0.7 * _jr.random(), 0.25 + 0.2 * _jr.random(), _jr.random() * 6.28) for _ in range(18)] + \
       [('h', 23.9 + 0.9 * _jr.random(), 53.9 + 0.7 * _jr.random(), 0.25 + 0.2 * _jr.random(), _jr.random() * 6.28) for _ in range(15)]


def draw_jets(fr, glow, t, c):
    if t < T_AIR - 0.5: return
    w0 = T_AIR + 2.0
    w1 = E('n27')
    for k, (side, lo, la, r, ph) in enumerate(JETS):
        # red jets fall one after another; three blue ones too
        kill = None
        if side == 'h' and k % 18 < 13: kill = w0 + (w1 - w0) * ((k * 7) % 13) / 13
        if side == 'f' and k in (2, 9, 14): kill = w0 + (w1 - w0) * (0.3 + 0.25 * (k % 3))
        lo = lo + (0.5 * ease((t - T_AIR) / 4) if side == 'f' else -0.4 * ease((t - T_AIR) / 4))
        ang = ph + (t - T_AIR) * (0.9 if k % 2 else -0.9)
        x, y = scr(lo + r * math.cos(ang) * 1.6, la + r * math.sin(ang), c)
        if not on_screen(x, y, 40): continue
        if kill is not None and t >= kill:
            if t - kill < 2.0: draw_blast(fr, glow, x, y, t - kill, 10)
            continue
        col = (120, 180, 255) if side == 'f' else (255, 110, 90)
        hd = ang + (math.pi / 2 if k % 2 else -math.pi / 2)
        s = 11 if V else 10
        ca, sa = math.cos(hd), math.sin(hd)
        pts = np.array([[x + s * ca, y + s * sa], [x - s * ca - 0.7 * s * sa, y - s * sa + 0.7 * s * ca],
                        [x - 0.5 * s * ca, y - 0.5 * s * sa], [x - s * ca + 0.7 * s * sa, y - s * sa - 0.7 * s * ca]], np.int32)
        cv2.fillPoly(fr, [pts], col, cv2.LINE_AA)
        cv2.circle(glow, (int(x), int(y)), 5, col, -1, cv2.LINE_AA)
        # missile trails now and then
        if side == 'f' and int((t + k * 0.37) * 1.3) % 4 == 0 and T_AIR + 1 < t < w1:
            tgt = JETS[18 + (k % 15)]
            tx, ty = scr(tgt[1], tgt[2], c)
            p = ((t + k * 0.37) * 1.3) % 1
            pts2 = bez((x, y), (tx, ty), 0.2)
            draw_missile(fr, glow, pts2, p, (255, 240, 180))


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
    y = 860 if V else 140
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
    y = 500 if V else (150 if side == 'r' else 250)
    h = 74 + 76 * len(rows)
    rect(fr, x, y, x + w, y + h, (6, 9, 15), 0.84 * a)
    rect(fr, x, y, x + w, y + 5, (240, 170, 70), a)
    blit(fr, text_spr(title, 'osw', 30, (255, 255, 255), 600, track=1), x + 22, y + 16, a)
    blit(fr, text_spr(note, 'mono', 16, (150, 158, 172), 500), x + w - 20, y + 26, a, 'rt')
    for i, (fl, lab, v0, v1, ta, tb, col, suf) in enumerate(rows):
        yy = y + 70 + 76 * i
        tx = x + 22
        if fl:
            f = flag(fl, 40); blit(fr, f, tx, yy + 10, a); tx += f.shape[1] + 16
        blit(fr, text_spr(lab, 'mono', 20, (190, 196, 206), 500), tx, yy + 4, a)
        u = ease((t - ta) / max(tb - ta, 0.01))
        v = v0 + (v1 - v0) * u
        val = (f'{v / 1e6:.2f}M' if abs(v1) >= 1e6 else fmt(v)) + suf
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
        y = y or 520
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



# ------------------------------------------------------------------ frame
FLASHES = []   # filled after the scenes are known: (time, strength)


def render(t):
    sc = next((s for s in SCENES if s['t0'] <= t < s['t1']), SCENES[-1])
    if sc.get('card'):
        return render_card(t, sc)
    sid = sc['id']
    c = shot_cam(sc, t)
    for tb, amp, dur in [(T_SUN0, 16, 1.4), (T_EMP, 20, 1.6), (T_HITK[0], 6, 0.5), (T_HITK[2], 6, 0.5)]:
        if tb <= t < tb + dur:
            k = (1 - (t - tb) / dur) * amp
            c = c + np.array([math.sin(t * 91) * k / c[2], math.cos(t * 77) * k / c[2], 0])
    base, lights = scene_map(sc).render(c)
    fr = base.copy()
    draw_rivers(fr, c)
    fills = []
    if sid == 'gap':
        fills += [(RED, REDC, 0.22 * fade_in(t, T_GAP, 0.8)), (BALTS, (240, 170, 70), 0.22 * fade_in(t, T_ISLAND, 0.8)),
                  ({'POL'}, BLUE, 0.14 * fade_in(t, T_GAP, 0.8))]
    if sid in ('kalin', 'corridor', 'sky', 'brigade'):
        fills += [(RED, REDC, 0.18), ({'POL', 'LTU'}, BLUE, 0.10)]
    if sid == 'reading':
        fills += [({'LTU'}, BLUE, 0.18), (RED, REDC, 0.16 * fade_in(t, S('n12'), 0.8))]
    if sid == 'offer':
        k = fade_in(t, T_OFFER, 0.8)
        eu = {'FRA', 'DEU', 'ITA', 'ESP', 'POL', 'ROU', 'NLD', 'BEL', 'AUT', 'CZE', 'SVK', 'HUN', 'BGR', 'GRC', 'PRT', 'SWE',
              'FIN', 'DNK', 'LTU', 'LVA', 'EST', 'IRL', 'HRV', 'SVN', 'LUX', 'GBR', 'NOR'}
        fills += [(RED, REDC, 0.22), (eu, (240, 170, 70), 0.26 * k)]
    for isos, col, a in fills:
        if a <= 0: continue
        ps = scr_polys(isos, c)
        if not ps: continue
        ov = fr.copy(); cv2.fillPoly(ov, ps, col, cv2.LINE_AA)
        cv2.addWeighted(ov, a, fr, 1 - a, 0, fr)
    L = lights.astype(np.float32) * (1 / 120.0) * blackout(c, t, sid)[..., None]
    f = fr.astype(np.float32) / 255 + L
    fr = (np.clip(f, 0, 1) * 255).astype(np.uint8)
    cv2.polylines(fr, scr_polys(ALL, c), True, BORDER, 1, cv2.LINE_AA)
    if sid in ('gap', 'kalin', 'sky', 'corridor', 'brigade'):
        cv2.polylines(fr, scr_polys({'LTU', 'POL'}, c), True, (90, 140, 230), 2, cv2.LINE_AA)
        cv2.polylines(fr, scr_polys(RED, c), True, (215, 60, 50), 2, cv2.LINE_AA)
    glow = np.zeros_like(fr)
    scene_fx(fr, glow, sid, t, c)
    fr = cv2.add(fr, cv2.GaussianBlur(glow, (0, 0), 9 if V else 8))
    fr = rotate(fr, scene_angle(sc, t))
    if sid == 'offer':
        fr = (fr.astype(np.float32) * (1 - 0.45 * fade_in(t, S('ru3') - 0.2, 1.0))).astype(np.uint8)
    fr = (fr.astype(np.float32) * VIG).astype(np.uint8)
    for tf in (T_SUN0, T_EMP):
        if tf <= t < tf + 1.6:
            a = math.exp(-(t - tf) * 2.6)
            fr[:] = (fr.astype(np.float32) * (1 - a) + np.array([255, 250, 238], np.float32) * a).astype(np.uint8)
    overlays(fr, t, sid, c)
    return fr


def fire(fr, glow, x, y, t, size):
    fl = 0.75 + 0.25 * math.sin(t * 23) * math.sin(t * 7.3)
    cv2.circle(glow, (int(x), int(y)), int(size * 2.4 * fl), (255, 120, 30), -1, cv2.LINE_AA)
    cv2.circle(fr, (int(x), int(y)), int(size * 0.5), (255, 200, 120), -1, cv2.LINE_AA)


def on_screen(x, y, m=0):
    return -m <= x < W + m and -m <= y < H + m


def sub_icon(fr, x, y, col=(90, 160, 255)):
    s_ = 14 if V else 12
    pts = np.array([[x - s_ * 1.6, y], [x - s_, y - s_ * 0.5], [x + s_, y - s_ * 0.5], [x + s_ * 1.6, y],
                    [x + s_, y + s_ * 0.5], [x - s_, y + s_ * 0.5]], np.int32)
    cv2.fillPoly(fr, [pts], col, cv2.LINE_AA)
    cv2.rectangle(fr, (int(x - 3), int(y - s_ * 1.1)), (int(x + 5), int(y - s_ * 0.5)), col, -1)


def x_mark(fr, x, y, r, col=(235, 64, 52), w=4):
    cv2.line(fr, (int(x - r), int(y - r)), (int(x + r), int(y + r)), col, w, cv2.LINE_AA)
    cv2.line(fr, (int(x - r), int(y + r)), (int(x + r), int(y - r)), col, w, cv2.LINE_AA)



def gap_band(fr, glow, t, c, a=1.0):
    """The 65 km strip between Belarus and Kaliningrad, with its measuring line."""
    if a <= 0: return
    p0, p1 = scr(*GAP_N, c), scr(*GAP_S, c)
    k = ease((t - T_65) / 1.2) if t >= T_65 else 0
    cv2.line(glow, tuple(map(int, p0)), tuple(map(int, p1)), (240, 170, 70), 10, cv2.LINE_AA)
    cv2.line(fr, tuple(map(int, p0)), tuple(map(int, p1)), (240, 170, 70), 3, cv2.LINE_AA)
    for p in (p0, p1):
        cv2.circle(fr, (int(p[0]), int(p[1])), 7, (255, 230, 170), -1, cv2.LINE_AA)
    if k > 0:
        mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
        pill(fr, f'{int(65 * k)} KM', mx + 26, my, P + 4, (20, 10, 0), (240, 170, 70), a * fade_in(t, T_65, 0.3), 'lm')


def scene_fx(fr, glow, sid, t, c):
    if sid == 'open':
        x, y = scr(*VILNIUS, c); pin(fr, x, y, 'VILNIUS', P, 'r', color=(60, 130, 245))
        x, y = scr(*KAUNAS, c)
        if on_screen(x, y): pin(fr, x, y, 'KAUNAS', P - 4, 'l', color=(60, 130, 245))
        if t >= T_SUN0 - 0.2:
            emp_burst(fr, glow, c, t - T_SUN0, fade_in(t, T_SUN0 + 0.8) * (1 - fade_in(t, S('c0c'), 0.5)))
    if sid == 'gap':
        x, y = scr(*SUWALKI, c); pin(fr, x, y, 'SUWAŁKI', P, 'l', color=(60, 130, 245))
        x, y = scr(*KALIN, c)
        if on_screen(x, y): pin(fr, x, y, 'KALININGRAD · RUSSIA', P - 2, 'l')
        x, y = scr(*GRODNO, c)
        if on_screen(x, y): pin(fr, x, y, 'BELARUS', P - 2, 'r')
        x, y = scr(*VILNIUS, c)
        if on_screen(x, y): pin(fr, x, y, 'VILNIUS', P - 4, 'r', color=(60, 130, 245))
        if t >= T_GAP: gap_band(fr, glow, t, c, fade_in(t, T_GAP, 0.5))
        if t >= T_ISLAND:
            x, y = scr(24.8, 57.2, c)
            if on_screen(x, y):
                pill(fr, '6 MILLION PEOPLE · ONE ROAD', x, y, P, (20, 10, 0), (240, 170, 70), fade_in(t, T_ISLAND, 0.4), 'cm')
        if S('n4b') <= t < S('n5'):
            kx, ky = scr(*KALIN, c)
            r = int(500 * km_px(KALIN[1], c) * ease((t - S('n4b')) / 1.5))
            a = 1 - fade_in(t, S('n5') - 0.4, 0.4)
            pts = [(kx + r * math.cos(u), ky + r * math.sin(u)) for u in np.linspace(0, 2 * math.pi, 90)]
            dashed(fr, pts, (235, 64, 52), 2, 12)
            pill(fr, 'ISKANDER · ~500 KM', kx, ky - r - 18, P - 4, (255, 255, 255), (150, 20, 20), a * fade_in(t, S('n4b') + 0.8, 0.4), 'cm')
        if S('n4c') <= t < S('n5') + 1.0:
            x, y = scr(28.0, 53.4, c)
            if on_screen(x, y, 80):
                pill(fr, 'ORESHNIK · ON DUTY SINCE DEC 2025 (RUSSIAN CLAIM)', x, y, P - 4, (255, 255, 255), (150, 20, 20),
                     fade_in(t, S('n4c') + 0.6, 0.4) * (1 - fade_in(t, S('n5') + 0.6, 0.4)), 'cm')
        draw_units(fr, t, c, HOSTILE)
    if sid == 'brigade':
        x, y = scr(*VILNIUS, c); pin(fr, x, y, 'VILNIUS', P, 'r', color=(60, 130, 245))
        x, y = scr(*RUDN, c)
        unit(fr, x, y, 'f', 'arm', 'PANZERBRIGADE 45', fade_in(t, S('n6') + 0.6))
        draw_units(fr, t, c, HOSTILE, 0.8)
        if t >= T_CUT:
            p = scr(24.0, 54.3, c)
            if on_screen(*p, 100):
                x_mark(fr, p[0], p[1], 22, w=6)
                pill(fr, 'CUT OFF FROM THE SOUTH', p[0], p[1] + P * 2, P - 2, (255, 255, 255), (150, 20, 20), fade_in(t, T_CUT, 0.4), 'cm')
    if sid == 'reading':
        x, y = scr(*VILNIUS, c); pin(fr, x, y, 'VILNIUS', P, 'r', color=(60, 130, 245))
        x, y = scr(*MOSCOW, c)
        if on_screen(x, y):
            pin(fr, x, y, 'MOSCOW', P, 'l')
            if t >= S('n12'):
                for i in range(3):
                    ph = ((t * 0.5) + i / 3) % 1
                    cv2.circle(fr, (int(x), int(y)), int(20 + 120 * ph), (235, 64, 52), max(1, int(4 * (1 - ph))), cv2.LINE_AA)
    if sid == 'cables':
        for name, pts in CABLES:
            cut = T_ANCHOR + 0.3 * CABLES.index((name, pts)) + 0.8
            est2_early = name == 'ESTLINK 2' and T_EST <= t < T_BRELL
            dead = t >= cut or est2_early
            col = (235, 64, 52) if dead else CYAN
            draw_line_geo(fr, pts, c, col, 4)
            q = [scr(*p, c) for p in pts]
            if not dead:
                draw_line_geo(glow, pts, c, CYAN, 8)
            mid = q[len(q) // 2]
            if on_screen(*mid):
                blit(fr, text_spr(name, 'mono', 18 if V else 16, (200, 230, 240), 500, stroke=2), mid[0] + 14, mid[1] - 22, 1, 'lm')
                if dead: x_mark(fr, mid[0], mid[1], 12)
        if T_EST <= t < T_BRELL:
            mid = scr(26.30, 59.80, c)
            pill(fr, '25 DEC 2024 · REAL', mid[0], mid[1] + P * 1.8, P - 4, (255, 255, 255), (30, 110, 60), fade_in(t, T_EST, 0.4), 'cm')
        if t >= T_BRELL - 0.2:
            k = fade_in(t, T_BRELL, 0.6)
            for seg in BRELL:
                a, b = scr(*seg[0], c), scr(*seg[1], c)
                dashed(fr, [a, b], (215, 60, 50), 3, 10)
                if k > 0.5: x_mark(fr, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, 9, (240, 170, 70), 3)
        lit = (240, 170, 70)
        if t >= T_LAST:
            lit = (255, 210, 100) if int(t * 3) % 2 else (240, 150, 50)
            draw_line_geo(glow, LITPOL, c, lit, 12)
        draw_line_geo(fr, LITPOL, c, lit, 4)
        if t >= T_LAST:
            x, y = scr(*LITPOL[1], c)
            pill(fr, 'LAST LINK · THROUGH THE GAP', x + 24, y, P - 2, (20, 10, 0), (240, 170, 70), fade_in(t, T_LAST, 0.4), 'lm')
        draw_tankers(fr, glow, t, c)
        for nm, p in (('VILNIUS', VILNIUS), ('RIGA', RIGA), ('TALLINN', TALLINN), ('HELSINKI', HELSINKI)):
            x, y = scr(*p, c)
            if on_screen(x, y): pin(fr, x, y, nm, P - 6, 'r', color=(60, 130, 245))
    if sid == 'kalin':
        x, y = scr(*KALIN, c); pin(fr, x, y, 'KALININGRAD', P, 'l')
        x, y = scr(*SUWALKI, c)
        if on_screen(x, y): pin(fr, x, y, 'SUWAŁKI', P - 2, 'r', color=(60, 130, 245))
        x, y = scr(*ELK, c)
        if on_screen(x, y): pin(fr, x, y, 'EŁK', P - 2, 'b', color=(60, 130, 245))
        lp = (235, 64, 52) if t >= T_HITK[2] + 0.4 else (240, 170, 70)
        draw_line_geo(fr, LITPOL, c, lp, 3)
        tg = [SUWALKI, (22.98, 54.13), ELK, (22.40, 53.86)]
        for k, dst in enumerate(tg):
            ta = T_FIRE + 0.4 * k
            hit = T_HITK[min(k, 2)] if k < 3 else T_HITK[2]
            if t >= ta:
                p = min((t - ta) / max(hit - ta, 0.6), 1)
                pts = bez(scr(*KALIN, c), scr(*dst, c), 0.25 if k % 2 else -0.2)
                draw_missile(fr, glow, pts, p, (255, 110, 90))
                if p >= 1:
                    dx, dy = scr(*dst, c)
                    draw_blast(fr, glow, dx, dy, t - hit, 16)
                    if t - hit > 0.8: fire(fr, glow, dx, dy, t + k, 6)
        draw_units(fr, t, c, HOSTILE)
        if t >= T_MOVE:
            for src, dst in ((GRODNO, GAP_MID), ((22.0, 54.5), GAP_MID)):
                pts = bez(scr(*src, c), scr(*dst, c), 0.1)
                draw_arrow(fr, glow, pts, ease((t - T_MOVE) / 2.5), (225, 45, 38), 11 if V else 10)
    if sid == 'sky':
        gap_band(fr, glow, T_65 + 5, c, 0.5)
        draw_jets(fr, glow, t, c)
        x, y = scr(*SUWALKI, c)
        if on_screen(x, y): pin(fr, x, y, 'SUWAŁKI', P - 4, 'r', color=(60, 130, 245))
    if sid == 'corridor':
        x, y = scr(*SUWALKI, c)
        if on_screen(x, y): pin(fr, x, y, 'SUWAŁKI', P - 4, 'l', color=(60, 130, 245))
        corridor(fr, t, c, fade_in(t, T_PUSH + 0.8, 0.6))
        for k, (nm, p) in enumerate([('PUŃSK', (23.18, 54.25)), ('SEJNY', (23.35, 54.11)), ('LAZDIJAI', (23.52, 54.23))]):
            tk = S('n30b') + 2.6 + 0.8 * k
            if t >= tk:
                x, y = scr(*p, c)
                if on_screen(x, y):
                    pin(fr, x, y, nm, P - 4, 'r' if k != 1 else 'b', color=(240, 170, 70), alpha=fade_in(t, tk, 0.3))
                    if t >= tk + 0.5:
                        draw_blast(fr, glow, x + 8, y - 6, (t - tk - 0.5) % 2.2, 8)
        draw_units(fr, t, c, HOSTILE)
        draw_units(fr, t, c, FRIENDLY)
        if t >= T_NOON:
            x, y = scr(23.3, 54.4, c)
            pill(fr, 'CORRIDOR OPEN · 8 KM WIDE', x, y, P, (255, 255, 255), (30, 70, 170), fade_in(t, T_NOON, 0.4), 'cm')
        if t >= S('ru2') - 0.2:
            x, y = scr(*KALIN, c)
            if on_screen(x, y, 50): pin(fr, x, y, 'KALININGRAD', P - 2, 'l')
    if sid == 'emp':
        x, y = scr(*KALIN, c)
        if on_screen(x, y): pin(fr, x, y, 'KALININGRAD', P - 2, 'l')
        x, y = scr(*VILNIUS, c)
        if on_screen(x, y): pin(fr, x, y, 'VILNIUS', P - 2, 'r', color=(60, 130, 245))
        if T_LAUNCH <= t < T_EMP + 0.2:
            p = min((t - T_LAUNCH) / max(T_EMP - T_LAUNCH, 0.5), 1)
            k0, k1 = scr(*KALIN, c), scr(*BURST, c)
            top = ((k0[0] + k1[0]) / 2, min(k0[1], k1[1]) - 260)
            n = 60; uu = np.linspace(0, p, n)
            pts = [((1 - u) ** 2 * k0[0] + 2 * (1 - u) * u * top[0] + u * u * k1[0],
                    (1 - u) ** 2 * k0[1] + 2 * (1 - u) * u * top[1] + u * u * k1[1] - 120 * u) for u in uu]
            dashed(fr, pts, (255, 220, 150), 3, 10)
            cv2.circle(glow, tuple(map(int, pts[-1])), 14, (255, 200, 120), -1, cv2.LINE_AA)
        if t >= T_EMP - 0.1:
            emp_burst(fr, glow, c, t - T_EMP, fade_in(t, T_EMP + 0.8) * (1 - fade_in(t, S('n36'), 0.5)))
    if sid == 'darknorth':
        x, y = scr(*VILNIUS, c); pin(fr, x, y, 'VILNIUS · DARK', P, 'r', color=(60, 130, 245))
        rng = np.random.default_rng(4)
        for i in range(9):                                   # a few hospitals on generators
            lo, la = VILNIUS[0] + rng.normal(0, 0.06), VILNIUS[1] + rng.normal(0, 0.035)
            hx, hy = scr(lo, la, c)
            if not on_screen(hx, hy): continue
            on = (i % 3 != 2) or (math.sin(t * 9 + i) > 0.3)
            if on:
                cv2.circle(glow, (int(hx), int(hy)), 7, (255, 190, 110), -1, cv2.LINE_AA)
                cv2.circle(fr, (int(hx), int(hy)), 3, (255, 230, 180), -1, cv2.LINE_AA)
        x, y = scr(*RUDN, c)
        unit(fr, x, y, 'f', 'arm', 'DE 45', fade_in(t, S('n41'), 0.5))
        corridor(fr, T_NOON + 2, c, fade_in(t, S('n43'), 0.6))
    if sid == 'offer':
        x, y = scr(*MOSCOW, c); pin(fr, x, y, 'MOSCOW', P, 'r')
        bx, by = scr(*BXL, c)
        if on_screen(bx, by): pin(fr, bx, by, 'EUROPE', P, 'l', color=(240, 170, 70))
        if t >= T_OFFER:
            pts = bez((x, y), (bx, by), 0.18)
            draw_arrow(fr, glow, pts, ease((t - T_OFFER) / 2.0), (240, 170, 70), 10)
        if t >= W_('n44', 'Washington', 0.3):
            wx, wy = W * (0.22 if V else 0.12), H * 0.42
            pts = bez((x, y), (wx, wy), -0.12)
            draw_arrow(fr, glow, pts, ease((t - W_('n44', 'Washington', 0.3)) / 1.2), (150, 158, 172), 8)
            x_mark(fr, wx + 30, wy, 22, w=6)
            blit(fr, text_spr('NOT THE US', 'osw', 34, (235, 64, 52), 700, stroke=3), wx + 30, wy + 34, fade_in(t, W_('n44', 'Washington', 0.5), 0.3), 'ct')


def emp_burst(fr, glow, c, age, label_a):
    bx, by = scr(*BURST, c)
    km = km_px(BURST[1], c)
    if age < 0: return
    core = int(max(4, km * (5 + 4 * ease(age / 1.5)) * max(0.35, math.exp(-age / 20))))
    pulse = 1 + 0.06 * math.sin(age * 6)
    cv2.circle(glow, (int(bx), int(by)), int(core * 5 * pulse), (255, 235, 190), -1, cv2.LINE_AA)
    cv2.circle(fr, (int(bx), int(by)), core, (255, 250, 235), -1, cv2.LINE_AA)
    for i in range(4):                                       # the pulse: rings racing out over the whole country
        a = age - i * 0.45
        if 0 < a < 4.5:
            r = int(km * (20 + 560 * ease(a / 4.0)))
            cv2.circle(fr, (int(bx), int(by)), r, (170, 220, 255), max(1, int(6 * (1 - a / 4.5))), cv2.LINE_AA)
            cv2.circle(glow, (int(bx), int(by)), r, (90, 160, 255), max(2, int(10 * (1 - a / 4.5))), cv2.LINE_AA)
    if label_a > 0:
        pill(fr, 'NUCLEAR BURST · 100 KM UP' if V else 'NUCLEAR BURST · 100 KM UP · NO BLAST ON THE GROUND', bx, by - km * 140, P - 2, (20, 10, 0), (255, 205, 70), label_a, 'cm')


NOTE_EST = [(T_EST, 'NEWS ALERT · REAL', '25 DEC 2024', 'Estlink 2 power cable cut',
             'Finnish police suspect the anchor of the tanker Eagle S.', (110, 220, 140))]
NOTE_BRELL = [(T_BRELL, 'NEWS ALERT · REAL', '8–9 FEB 2025', 'Baltic states leave Russia\'s grid',
               'Lithuania, Latvia and Estonia sync with continental Europe via Poland.', (110, 220, 140))]
NOTE_2025 = [(W_('n26', 'September', 0.3), 'NEWS ALERT · REAL', '10 SEP 2025', 'Russian drones shot down over Poland',
              'Poland invokes Article 4. NATO launches Eastern Sentry.', (110, 220, 140))]
NOTE_1962 = [(T_1962, 'HISTORY · REAL', '9 JUL 1962', 'Starfish Prime: 1.4 Mt, 400 km up',
              '~1,450 km away in Hawaii, ~300 streetlights fail and a phone link goes down.', (110, 220, 140))]
NOTE_EMP = [(S('n38') + 0.2, 'EMERGENCY ALERT · SIMULATION', '15 MAR 2031', 'Lithuania: national power failure',
             'Only this message got through. Stay indoors. Help points at fire stations.', (235, 64, 52))]
NOTE_COLD = [(S('n39') + 0.4, 'EMERGENCY ALERT · SIMULATION', '15 MAR 2031 · 18:00', 'Vilnius −4 °C · no heating',
              'Warm shelters open in 14 schools. Bring water containers.', (235, 64, 52))]

TERMS = ['1 · FREEZE ALL LINES WHERE THEY ARE', '2 · CORRIDOR OPEN UNDER NEUTRAL OBSERVERS', '3 · US TROOPS LEAVE THE BALTIC STATES']
POLL = [('1', 'YES', 'Sign it without America', (240, 170, 70)),
        ('2', 'NO', 'NATO stays together', (90, 160, 255)),
        ('3', 'ONLY IF', 'Washington agrees', (150, 158, 172))]


def offer_doc(fr, t):
    t0 = S('n45') - 0.3
    if t < t0 or t > S('n48') + 0.2: return
    a = fade_in(t, t0, 0.5) * (1 - fade_in(t, S('n48'), 0.4))
    w, h = (940, 740) if V else (980, 620)
    x, y = (W - w) // 2, (530 if V else 170)
    rect(fr, x + 14, y + 14, x + w + 14, y + h + 14, (0, 0, 0), 0.5 * a)
    rect(fr, x, y, x + w, y + h, (236, 232, 222), a)
    ink, grey = (30, 30, 34), (90, 90, 96)
    blit(fr, text_spr('PROPOSAL · IMMEDIATE CEASEFIRE', 'mono', 26, ink, 500), x + 50, y + 46, a)
    blit(fr, text_spr('TO: THE EUROPEAN STATES · NOT TO: THE UNITED STATES', 'mono', 20, grey, 500), x + 50, y + 90, a)
    marks = [S('n45') + 0.6, W_('n45', 'corridor', 0.2), W_('n45', 'American', 0.2)]
    yy = y + 160
    for i, tx in enumerate(TERMS):
        k = fade_in(t, marks[i], 0.3)
        if i == 2 and k > 0:
            rect(fr, x + 36, yy - 10, x + w - 36, yy + (60 if V else 56), (255, 226, 120), 0.55 * a * k)
        blit(fr, text_spr(tx, 'mont', 32 if V else 30, ink, 800), x + 56, yy, a * k)
        yy += 110 if V else 95
    sx, sy = x + w - 330, y + h - 140
    cv2.rectangle(fr, (sx, sy), (sx + 270, sy + 84), (200, 30, 40), 5, cv2.LINE_AA)
    blit(fr, text_spr('DAY 11 · 08:00', 'osw', 44, (200, 30, 40), 700), sx + 135, sy + 42, a, 'cm')
    if t >= W_('n46', 'wedge', 0.3):
        pill(fr, 'A WEDGE BETWEEN EUROPE AND AMERICA', x + 50, y + h - 96, 28, (255, 255, 255), (200, 30, 40),
             fade_in(t, W_('n46', 'wedge', 0.3)), 'lm')


def grid_panel(fr, t):
    """Rūta's control-room view: what still feeds Lithuania."""
    t0, t1 = S('n19') - 0.2, S('ch5') - 0.3
    if not (t0 <= t <= t1 + 0.3): return
    a = fade_in(t, t0, 0.4) * (1 - fade_in(t, t1, 0.3))
    rows = [('NORDBALT · SWEDEN', 0), ('ESTLINK 1 · 2 · FINLAND', 0), ('LITPOL · POLAND', 1), ('OWN POWER PLANTS', 1)]
    w = 1000 if V else 560
    x, y = (40, 520) if V else (W - w - 40, 190)
    rect(fr, x, y, x + w, y + 74 + 64 * len(rows), (6, 9, 15), 0.86 * a)
    rect(fr, x, y, x + w, y + 5, (240, 170, 70), a)
    blit(fr, text_spr('VILNIUS GRID CONTROL', 'osw', 30, (255, 255, 255), 600, track=1), x + 22, y + 16, a)
    blit(fr, text_spr('SIMULATED', 'mono', 16, (150, 158, 172), 500), x + w - 20, y + 26, a, 'rt')
    for i, (lab, ok) in enumerate(rows):
        yy = y + 76 + 64 * i
        col = (110, 220, 140) if ok else (235, 64, 52)
        cv2.circle(fr, (x + 36, yy + 20), 11, col, -1, cv2.LINE_AA)
        blit(fr, text_spr(lab, 'mono', 22, (215, 220, 228), 500), x + 60, yy + 6, a)
        blit(fr, text_spr('ONLINE' if ok else 'CUT', 'osw', 28, col, 600), x + w - 22, yy + 2, a, 'rt')


def overlays(fr, t, sid, c):
    wall = any(S(ids[0]) - 0.35 <= t <= E(ids[-1]) + 0.35 for ids in GRIDS.values())
    if sid == 'open':
        big_title(fr, 'ONE FLASH', 'A COUNTRY GOES DARK', fade_in(t, S('c0c'), 0.5))
    if sid == 'brigade':
        army_panel(fr, t, 'GERMAN BRIGADE · LITHUANIA', [('de', 'SOLDIERS · PLAN FOR 2027', 0, 4800, S('n8') + 0.2, S('n8') + 2.2, (90, 160, 255), ''),
                                                         ('de', 'CIVILIAN STAFF', 0, 200, S('n8') + 0.6, S('n8') + 2.4, (90, 160, 255), '')],
                   S('n7') + 0.4, S('n9') - 0.2, note='INAUGURATED 22 MAY 2025 · REAL', side='l')
    if sid == 'reading':
        t0 = S('n10') + 0.3
        if t0 <= t < S('lt1') - 0.2:
            a = fade_in(t, t0, 0.4) * (1 - fade_in(t, S('lt1') - 0.6, 0.3))
            x, y = (W // 2, 620) if V else (W // 2, 300)
            rect(fr, x - (470 if V else 520), y - 30, x + (470 if V else 520), y + (190 if V else 130), (236, 232, 222), 0.95 * a)
            blit(fr, text_spr('LEAKED MEMO · PAGE 3', 'mono', 22, (90, 90, 96), 500), x, y - 14, a, 'ct')
            for i, ln in enumerate(wrap('"Constanța is not worth a nuclear exchange."', 'mont', 40, 900 if V else 1000)):
                blit(fr, text_spr(ln, 'mont', 40, (30, 30, 34), 800), x, y + 30 + i * 52, a, 'ct')
        if S('n11') + 0.4 <= t < S('lt1') - 0.2:
            big_title(fr, 'WHAT ARE', 'WE WORTH?', fade_in(t, W_('n11', 'what', 0.1), 0.4) * (1 - fade_in(t, S('lt1') - 0.6, 0.3)),
                      1100 if V else 640)
    if sid == 'cables':
        notif_stack(fr, t, NOTE_EST, T_BRELL - 0.4)
        notif_stack(fr, t, NOTE_BRELL, S('n17') - 0.2)
        grid_panel(fr, t)
    if sid == 'kalin':
        army_panel(fr, t, 'THE GAP · FORCES', [('ru', 'RUSSIA & BELARUS · TANKS', 0, 610, T_MOVE, T_MOVE + 2, (235, 64, 52), ''),
                                               ('pl', 'POLAND & ALLIES · TANKS', 0, 540, T_MOVE + 0.4, T_MOVE + 2.4, (90, 160, 255), ''),
                                               ('de', 'CUT OFF IN LITHUANIA', 0, 5000, T_MOVE + 0.8, T_MOVE + 2.8, (240, 170, 70), '')],
                   T_MOVE - 0.2, S('ru1') - 0.3, note='ESTIMATES · SIMULATED')
    if sid == 'sky':
        notif_stack(fr, t, NOTE_2025, S('radio1') - 0.3)
        if S('n25') + 0.2 <= t < S('n26'):
            a = fade_in(t, S('n25') + 0.2, 0.3) * (1 - fade_in(t, S('n26') - 0.3, 0.3))
            fl = ['pl', 'fi', 'se', 'de', 'it', 'nl', 'no']
            x0 = W // 2 - (len(fl) * (96 if V else 104)) // 2
            y = 640 if V else 220
            rect(fr, x0 - 20, y - 70, x0 + len(fl) * (96 if V else 104) + 10, y + 80, (6, 9, 15), 0.8 * a)
            blit(fr, text_spr('IN THE AIR · ALMOST ALL EUROPEAN', 'osw', 30, (255, 255, 255), 600, track=1), W // 2, y - 58, a, 'ct')
            for i, f in enumerate(fl):
                if t >= S('n25') + 0.3 + 0.25 * i:
                    blit(fr, flag(f, 52), x0 + i * (96 if V else 104), y, a * fade_in(t, S('n25') + 0.3 + 0.25 * i, 0.2))
        army_panel(fr, t, 'AIR BATTLE · 3 HOURS', [(None, 'EUROPEAN JETS LOST', 0, 14, T_LOSS, T_LOSS + 1.2, (90, 160, 255), ''),
                                                   ('ru', 'RUSSIAN JETS LOST', 0, 31, W_('n27', 'thirty', 0.3), W_('n27', 'thirty', 0.3) + 1.2, (235, 64, 52), '')],
                   T_LOSS - 0.3, S('ch7') - 0.3, note='SIMULATED')
        if t >= S('n28'):
            big_title(fr, 'EUROPE, ON', 'ITS OWN', fade_in(t, S('n28') + 0.3, 0.4) * (1 - fade_in(t, S('ch7') - 0.4, 0.3)), 1100 if V else 640)
    if sid == 'corridor' and t >= S('n32'):
        big_title(fr, 'MEANS NATO', 'CANNOT MATCH', fade_in(t, S('n32'), 0.5) * (1 - fade_in(t, S('ch8') - 0.4, 0.3)), 1100 if V else 600)
    if sid == 'emp':
        notif_stack(fr, t, NOTE_1962, S('n37') - 0.2)
        notif_stack(fr, t, NOTE_EMP, S('ch9') - 0.3)
        if S('n35') + 0.4 <= t < S('n36'):
            items = ['POWER LINES', 'TRANSFORMERS', 'PHONE MASTS', 'CARS']
            marks = [W_('n35', 'Power', 0.1), W_('n35', 'Transformers', 0.1), W_('n35', 'Phone', 0.1), W_('n35', 'Cars', 0.1)]
            x, y = (W // 2, 1180) if V else (W - 60, 260)
            for i, it in enumerate(items):
                if t >= marks[i]:
                    pill(fr, it + ' · DOWN', x, y + i * (74 if V else 64), P, (255, 255, 255), (150, 20, 20),
                         fade_in(t, marks[i], 0.25) * (1 - fade_in(t, S('n36') - 0.3, 0.3)), 'cm' if V else 'rm')
        if t >= S('n38'):
            big_title(fr, '2.9 MILLION', 'NO POWER. IN MARCH.', fade_in(t, S('n38'), 0.4) * (1 - fade_in(t, S('ch9') - 0.4, 0.3)), 1100 if V else 640)
    if sid == 'darknorth':
        notif_stack(fr, t, NOTE_COLD, S('n41') - 0.2)
    if sid == 'offer':
        offer_doc(fr, t)
        board(fr, t, 'SHOULD EUROPE SIGN? COMMENT 1, 2 OR 3', POLL, S('n48') + 0.2, S('end') + 1.4,
              act=max([i for i, (w, nth) in enumerate([('One', 1), ('Two', 1), ('Three', 1)]) if t >= W_('n48', w, 0.1, nth)], default=-1),
              accent=(240, 170, 70))
    lower_third(fr, t, 'open', 'GRID CONTROL · VILNIUS', 'LT')
    lower_third(fr, t, 'radio1', 'AIR NET · NORTH', 'EN')
    for lid in ('de1', 'lt1', 'ru1', 'pl1', 'ru2', 'ru3'):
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
    if sid == 'gap':
        items += [('RUSSIA & BELARUS', REDC), ('BALTIC STATES', (240, 170, 70)), ('THE GAP · 65 KM', (255, 230, 170))]
    if sid in ('kalin', 'corridor'):
        items += [('NATO UNITS', FR_FILL), ('RUSSIAN UNITS', HO_FILL)]
    if sid == 'cables':
        items += [('WORKING LINK', CYAN), ('CUT', REDC), ('LITPOL LINE', (240, 170, 70))]
    if sid == 'sky':
        items += [('EUROPEAN JETS', (120, 180, 255)), ('RUSSIAN JETS', (255, 110, 90))]
    if sid in ('emp', 'darknorth'):
        items += [('LIGHTS ON', (255, 210, 140)), ('NO POWER', (60, 64, 72))]
    if not items: return
    x, y = (44, 1300) if V else (30, 200)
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
    blit(fr, text_spr('NEXT · EPISODE 4', 'mono', 30, (240, 170, 70), 500), W // 2, y, a, 'ct')
    blit(fr, text_spr('BLACKOUT', 'osw', 140 if V else 130, (235, 64, 52), 700), W // 2, y + 50, a, 'ct')
    blit(fr, text_spr('THE WAR COMES HOME', 'osw', 54 if V else 50, (255, 255, 255), 600), W // 2, y + (250 if V else 220), a, 'ct')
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
        blit(fr, text_spr('EPISODE 3', 'mono', 34, (240, 170, 70), 500, track=4), W // 2, H // 2 - 190, a, 'ct')
        blit(fr, text_spr('EUROPA 2031', 'osw', int((170 if V else 190) * z), (255, 255, 255), 700, track=6), W // 2, H // 2 - 130, a, 'ct')
        for i, ln in enumerate(wrap('THE SUWAŁKI GAP', 'osw', 64, W - 120)):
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



# ------------------------------------------------------------------ TikTok parts (numbered 13–18, after E1's 1–6 and E2's 7–12)
PART_OFS = 12
PARTS = {
    1: (0.0, S('n4b') - 0.3, 'A NUKE JUST SWITCHED OFF A WHOLE COUNTRY'),
    2: (S('n6') - 0.2, S('n12b') - 0.2, '5,000 GERMAN SOLDIERS ARE CUT OFF IN LITHUANIA'),
    3: (S('n14') - 0.2, S('n22') - 0.3, 'SOMEONE JUST CUT EVERY POWER CABLE IN THE BALTIC'),
    4: (S('n24') - 0.2, S('n30b') - 0.3, 'EUROPE JUST FOUGHT AN AIR WAR WITHOUT AMERICA'),
    5: (S('n33') - 0.2, S('n41') - 0.3, 'RUSSIA JUST SET OFF A NUKE ABOVE LITHUANIA'),
    6: (S('n44') - 0.2, TOTAL, 'RUSSIA JUST OFFERED EUROPE A DEAL. WITHOUT AMERICA.'),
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
            s_ = text_spr(txt, 'mont', int(96 * (0.9 + 0.1 * u)), (255, 255, 255), 900, stroke=9)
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

