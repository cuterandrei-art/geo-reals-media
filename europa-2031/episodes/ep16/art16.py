# ================================================================== drawn scenes: the Kremlin tower, the clock room, the book, the room without windows, the briefcases, the red phone, the television, the belfry, the stairs, the forest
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
def stander(fr, x, y, s, col, d=1, hair=(60, 44, 38), legs=(34, 40, 54), arm=None, cap=None, bun=False, tall=1.0):
    """a person seen from the side; x, y = the feet; d = the direction"""
    S_ = s * tall
    pg(fr, [(-24, 0), (-20, -120), (22, -120), (24, 0), (6, 0), (0, -96), (-8, 0)], legs, x, y, S_, d); pg(fr, [(-32, -112), (-34, -210), (-18, -238), (18, -238), (34, -208), (32, -112)], col, x, y, S_, d)
    if arm is None: pg(fr, [(-6, -226), (14, -226), (18, -118), (0, -118)], tuple(int(v * 0.82) for v in col), x, y, S_, d); ci(fr, 9, -112, 9, SKIN, x, y, S_, d)
    else: li(fr, (4, -218), (arm[0] * 0.55, (arm[1] - 200) / 2 - 4), tuple(int(v * 0.82) for v in col), 19, x, y, S_, d); li(fr, (arm[0] * 0.55, (arm[1] - 200) / 2 - 4), arm, tuple(int(v * 0.82) for v in col), 15, x, y, S_, d); ci(fr, arm[0], arm[1], 9, SKIN, x, y, S_, d)
    ci(fr, 4, -266, 26, SKIN, x, y, S_, d); pg(fr, [(-24, -252), (-26, -284), (-6, -300), (20, -296), (32, -276), (6, -278), (-6, -258), (-14, -240)], hair, x, y, S_, d)
    if bun: ci(fr, -24, -284, 13, hair, x, y, S_, d)
    if cap: pg(fr, [(-26, -278), (-22, -302), (22, -304), (30, -284), (52, -276), (28, -274)], cap, x, y, S_, d)


def _dancer(fr, x, y, s, a, col=(240, 244, 250)):
    """a dancer in a white tutu; a = the arms"""
    li(fr, (0, 0), (0, -92), col, 7, x, y, s); li(fr, (2, -86), (46 + 10 * a, -58 - 30 * a), col, 7, x, y, s); pg(fr, [(-58, -92), (58, -92), (40, -110), (12, -122), (-12, -122), (-40, -110)], col, x, y, s); pg(fr, [(-11, -118), (11, -118), (13, -164), (-13, -164)], col, x, y, s); ci(fr, 0, -184, 12, (222, 190, 168), x, y, s); ci(fr, 0, -192, 10, (30, 26, 30), x, y, s)
    for d in (-1, 1): li(fr, (d * 10, -158), (d * (44 - 8 * a), -170 - 34 * a), (226, 196, 176), 7, x, y, s); li(fr, (d * (44 - 8 * a), -170 - 34 * a), (d * (26 + 40 * (1 - a)), -196 - 44 * a), (226, 196, 176), 6, x, y, s)


def _swan(fr, x, y, s, d=1):
    c = (244, 247, 252); cv2.ellipse(fr, (int(x), int(y)), (int(46 * s), int(18 * s)), 0, 0, 360, c, -1, cv2.LINE_AA); pg(fr, [(-44, -4), (-66, -22), (-20, -26), (24, -10)], c, x, y, s, d); q = [(34, -4), (50, -26), (40, -48), (46, -64), (62, -62)]; [li(fr, q[i], q[i + 1], c, 9, x, y, s, d) for i in range(4)]; pg(fr, [(62, -68), (82, -58), (62, -56)], (230, 130, 50), x, y, s, d)


GOLD_, BRK, STONE = (232, 190, 92), (134, 48, 40), (206, 196, 180)


def fin(fr, glow, s=6):
    return cv2.add(fr, cv2.resize(cv2.GaussianBlur(cv2.resize(glow, (W // 4, H // 4)), (0, 0), s), (W, H)))


def mul(c, k): return tuple(int(min(255, v * k)) for v in c)


def gear(fr, x, y, R, n, a, c, w=0.13):
    q = []
    for k in range(n):
        b, d = a + k * math.tau / n, math.tau / n
        for f, r in ((0, 1 - w), (.24, 1 - w), (.34, 1), (.64, 1), (.74, 1 - w)): q.append((x + R * r * math.cos(b + d * f), y + R * r * math.sin(b + d * f)))
    q = np.array(q); cv2.fillPoly(fr, [np.round(q + (5, 8)).astype(np.int32)], mul(c, .35), cv2.LINE_AA); cv2.fillPoly(fr, [np.round(q).astype(np.int32)], c, cv2.LINE_AA)
    X, Y = int(x), int(y); cv2.circle(fr, (X, Y), int(R * .74), mul(c, .42), -1, cv2.LINE_AA)
    for k in range(6): b = a + k * math.tau / 6; cv2.line(fr, (X, Y), (int(x + R * .78 * math.cos(b)), int(y + R * .78 * math.sin(b))), c, max(3, int(R * .10)), cv2.LINE_AA)
    cv2.circle(fr, (X, Y), int(R * .20), mul(c, 1.25), -1, cv2.LINE_AA); cv2.circle(fr, (X, Y), int(R * .08), mul(c, .4), -1, cv2.LINE_AA)


ROM = ['XII', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI']


def _face(R):
    n = 2 * R + 24; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = n // 2; g = GOLD_ + (255,)
    d.ellipse([c - R, c - R, c + R, c + R], fill=(14, 16, 22, 255)); d.ellipse([c - R, c - R, c + R, c + R], outline=g, width=max(3, R // 13)); r = int(R * .60); d.ellipse([c - r, c - r, c + r, c + r], outline=g, width=max(1, R // 40))
    for k in range(60): a = k * math.tau / 60; r0, r1 = R * (.86 if k % 5 else .82), R * .91; d.line([c + r0 * math.sin(a), c - r0 * math.cos(a), c + r1 * math.sin(a), c - r1 * math.cos(a)], fill=g, width=max(1, R // (60 if k % 5 else 22)))
    f = font('osw', max(9, int(R * .23)), 700)
    for k, s in enumerate(ROM):
        t_ = Image.new('RGBA', (int(R * .5), int(R * .4)), (0, 0, 0, 0)); ImageDraw.Draw(t_).text((t_.width / 2, t_.height / 2), s, font=f, fill=g, anchor='mm'); t_ = t_.rotate(-30 * k, expand=True, resample=Image.BICUBIC); a = k * math.tau / 12; im.alpha_composite(t_, (max(0, int(c + R * .715 * math.sin(a) - t_.width / 2)), max(0, int(c - R * .715 * math.cos(a) - t_.height / 2))))
    return np.array(im)


def clockface(fr, glow, x, y, R, hm, lit=1.0):
    """hm = the time in hours (3.517 = 3:31)"""
    R = int(R); s = art(f'face{R}', lambda: _face(R)); k = 0.22 + 0.78 * lit
    if k < 0.99: s = s.copy(); s[..., :3] = (s[..., :3] * k).astype(np.uint8)
    blit(fr, s, x, y, 1, 'cm'); g = mul(GOLD_, k * 1.05)
    for a, L, w in ((hm / 12 * math.tau, .50, .055), (hm % 1 * math.tau, .80, .036)):
        q = [(-w, .14), (w, .14), (w * 1.5, -L * .62), (0, -L), (-w * 1.5, -L * .62)]; cv2.fillPoly(fr, [np.round([(x + R * (p * math.cos(a) - o * math.sin(a)), y + R * (p * math.sin(a) + o * math.cos(a))) for p, o in q]).astype(np.int32)], g, cv2.LINE_AA)
    cv2.circle(fr, (int(x), int(y)), max(2, int(R * .06)), g, -1, cv2.LINE_AA); cv2.circle(glow, (int(x), int(y)), int(R * .9), mul((92, 70, 28), lit), -1, cv2.LINE_AA)


def onion(im, x, y, s, c, c2):
    pg(im, [(-34, 0), (34, 0), (34, -120), (-34, -120)], mul(c2, .8), x, y, s); pg(im, [(-30, -120), (30, -120), (52, -152), (50, -186), (24, -216), (6, -238), (0, -262), (-6, -238), (-24, -216), (-50, -186), (-52, -152)], c, x, y, s)
    for k in range(3): li(im, (-34 + 26 * k, -122), (-12 + 14 * k, -222), mul(c, .62), 7, x, y, s)
    li(im, (0, -258), (0, -292), GOLD_, 5, x, y, s)


def _tower(u, cx, gy, sky, lit):
    c0, c1 = {'night': ((6, 9, 20), (30, 38, 62)), 'day': ((84, 128, 178), (186, 206, 222)), 'dawn': ((34, 40, 66), (208, 128, 92)), 'old': ((58, 54, 50), (128, 116, 98))}[sky]; im = np.zeros((H, W, 3), np.uint8); im[:] = grad(H, W, c0, c1); r = np.random.default_rng(31); amb = {'night': .40, 'day': 1.0, 'dawn': .55, 'old': .72}[sky]
    if sky == 'night':
        for _ in range(230): im[int(gy * .8 * r.random()), int(W * r.random())] = int(60 + 150 * r.random())
    k = amb; sky0 = im.copy()
    for dx, s, c, c2 in ((470, 1.5, (56, 120, 96), (150, 70, 58)), (620, 1.9, (60, 96, 160), (150, 70, 58)), (770, 1.45, (190, 150, 60), (150, 70, 58)), (560, 1.1, (170, 70, 60), (190, 180, 160))): onion(im, cx + dx * u, gy, s * u * 1.15, mul(c, k * .8), mul(c2, k * .8))
    b = BRK; wt = STONE; w0 = 210 * u
    cv2.rectangle(im, (0, int(gy - w0)), (W, int(gy)), mul(b, k * .74), -1)
    for q in range(-30, 40):                                       # the wall and its swallow-tail merlons
        x = cx + q * 58 * u
        if -60 < x < W + 60: pg(im, [(0, 0), (0, -58), (9, -66), (18, -52), (27, -66), (36, -58), (36, 0)], mul(b, k * .74), x, gy - w0 + 1, u)
    cv2.line(im, (0, int(gy - w0 * .82)), (W, int(gy - w0 * .82)), mul(wt, k * .42), max(2, int(6 * u)))
    P_ = lambda q, c, f=1.0: pg(im, q, mul(c, k * f), cx, gy, u); R_ = lambda x0, y0, x1, y1, c, f=1.0: P_([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], c, f)
    R_(-172, -400, 172, 0, b); R_(-182, -412, 182, -392, wt); [pg(im, [(0, 0), (0, -44), (8, -52), (16, -40), (24, -52), (32, -44), (32, 0)], mul(wt, k * .95), cx + (-180 + 46 * q) * u, gy - 410 * u, u) for q in range(8)]
    R_(-150, -640, 150, -410, b, .96); [R_(x, -636, x + 12, -414, wt, .92) for x in (-150, -96, -42, 30, 84, 138)]; [R_(x, -570, x + 26, -490, (24, 24, 32), 1.0) for x in (-78, 52)]
    [pg(im, [(-13, 0), (13, 0), (10, -58), (0, -98), (-10, -58)], mul(wt, k), cx + x * u, gy - 640 * u, u) for x in (-150, -118, 118, 150)]; R_(-160, -654, 160, -636, wt)
    R_(-128, -905, 128, -650, b, 1.02); R_(-128, -905, -112, -650, wt); R_(112, -905, 128, -650, wt); R_(-138, -918, 138, -900, wt)
    R_(-98, -1010, 98, -916, b, .95); [P_([(x - 17, -918), (x - 17, -972), (x, -992), (x + 17, -972), (x + 17, -918)], (255, 214, 140) if lit > .5 or sky != 'night' else (30, 30, 40), (1.0 if sky != 'night' else 2.4 * lit)) for x in (-62, 0, 62)]; R_(-104, -1020, 104, -1006, wt)
    P_([(-92, -1018), (92, -1018), (13, -1196), (-13, -1196)], (52, 108, 84)); [li(im, (x, -1020), (x * .14, -1194), mul((36, 78, 62), k), 4, cx, gy, u) for x in (-60, -30, 0, 30, 60)]; ci(im, 0, -1204, 11, mul(GOLD_, max(k, .7)), cx, gy, u)
    P_([(-74, 0), (-74, -140), (-46, -194), (0, -214), (46, -194), (74, -140), (74, 0)], wt); P_([(-58, 0), (-58, -134), (-36, -178), (0, -194), (36, -178), (58, -134), (58, 0)], (16, 14, 18), 1.0); R_(-22, -300, 22, -244, (220, 190, 120), .8)
    if lit > 0 and sky in ('night', 'dawn'):                                      # floodlights from below
        yy = np.arange(H, dtype=np.float32)[:, None]; xx = np.arange(W, dtype=np.float32)[None]; m = (np.abs(im.astype(np.int16) - sky0).max(2) > 2).astype(np.float32); m *= np.where(np.abs(xx - cx) < 186 * u, 1.0, .55 * np.exp(-((xx - cx) / (1000 * u)) ** 2)); f = (1.35 + 0.75 * np.clip(1 - (gy - yy) / (1100 * u), 0, 1)) * m.clip(0, 1) * lit; im = (im.astype(np.float32) * (1 + f[..., None] * np.array([1.0, .84, .62], np.float32))).clip(0, 255).astype(np.uint8)
    g0, g1 = {'night': ((46, 44, 52), (18, 19, 27)), 'day': ((132, 126, 120), (104, 100, 98)), 'dawn': ((92, 74, 74), (40, 38, 48)), 'old': ((96, 88, 76), (66, 60, 54))}[sky]
    if gy < H:
        im[int(gy):] = grad(H - int(gy), W, g0, g1)
        for q in range(1, 9): y = int(gy + (H - gy) * (q / 9) ** 1.6); cv2.line(im, (0, y), (W, y), mul(g1, 1.18), 2)
        for q in range(-14, 15): cv2.line(im, (int(cx + q * 74 * u), int(gy)), (int(cx + q * 270 * u), H), mul(g1, 1.14), 1, cv2.LINE_AA)
    return im


TV_H = (0.65, 0.60, 925) if not V else (0.68, 0.50, 1275)                                 # the usual view of the tower: scale, centre, ground


def tower(t, hm, u=None, cx=None, gy=None, sky='night', lit=1.0, ring=0.0):
    u = u or TV_H[0]; cx = (cx or TV_H[1]) * W; gy = gy or TV_H[2]; f = lambda l_: art(f'tw{u:.2f}{cx:.0f}{gy:.0f}{sky}{l_}', lambda: _tower(u, cx, gy, sky, l_))
    fr = f(1).copy() if lit > .99 else f(0).copy() if lit < .01 else cv2.addWeighted(f(1), lit, f(0), 1 - lit, 0); glow = np.zeros_like(fr); y = gy - 1238 * u
    st = [(cx + (36 if k % 2 == 0 else 14) * u * math.sin(k * math.pi / 5), y - (36 if k % 2 == 0 else 14) * u * math.cos(k * math.pi / 5)) for k in range(10)]; sl = lit if sky in ('night', 'dawn') else 1
    if sky == 'old':                                                   # before 1935 there was an eagle, not a star
        [pg(fr, [(0, 26), (10, 4), (40, 14), (52, -34), (26, -22), (18, -44), (6, -30), (0, -34)], mul(GOLD_, .62), cx, y, u, d_) for d_ in (-1, 1)]
    else: cv2.fillPoly(fr, [np.round(st).astype(np.int32)], mul((230, 40, 34), .35 + .65 * sl), cv2.LINE_AA); cv2.circle(glow, (int(cx), int(y)), int(46 * u), mul((140, 16, 12), sl), -1)
    clockface(fr, glow, cx, gy - 776 * u, 106 * u, hm, lit if sky in ('night', 'dawn') else 1.0 if sky == 'day' else .72)
    if ring > 0:
        for k in range(5): q = (t * 0.75 + k / 5) % 1; cv2.ellipse(fr, (int(cx), int(gy - 965 * u)), (int(120 * u + 900 * u * q), int(60 * u + 460 * u * q)), 0, 0, 360, tuple(int(a + (b - a) * ring * (1 - q) * .55) for a, b in zip((40, 40, 60), GOLD_)), 2 + int(3 * (1 - q)), cv2.LINE_AA)
    return fr, glow


def rusflag(fr, x, y, s, t, i=0):
    a = 5 * math.sin(t * 3 + i); li(fr, (0, 0), (0, -170), (150, 154, 160), 4, x, y, s)
    for q, c in enumerate(((226, 228, 232), (40, 70, 160), (190, 40, 44))): pg(fr, [(0, -170 + 18 * q), (76, -166 + a + 18 * q), (76, -148 + a + 18 * q), (0, -152 + 18 * q)], c, x, y, s)


def tank(fr, x, y, s, d, c=(74, 84, 66), up=0.0):
    pg(fr, [(-118, -10), (-104, -44), (104, -44), (120, -22), (104, 0), (-104, 0)], mul(c, .45), x, y, s, d); [ci(fr, -92 + 37 * k, -16, 15, mul(c, .75), x, y, s, d) for k in range(6)]
    pg(fr, [(-122, -44), (124, -44), (96, -70), (-112, -70)], c, x, y, s, d); pg(fr, [(-58, -70), (56, -70), (40, -106), (-44, -106)], mul(c, 1.14), x, y, s, d); li(fr, (44, -92), (176, -98 - 70 * up), mul(c, .82), 9, x, y, s, d); ci(fr, -12, -110, 10, mul(c, .8), x, y, s, d)


def soldier(fr, x, y, s, c, d=1, aim=True):
    stander(fr, x, y, s, c, d, mul(c, .6), mul(c, .8), arm=(46, -196) if aim else None); pg(fr, [(-28, -272), (-24, -300), (4, -312), (30, -298), (34, -274)], mul(c, .72), x, y, s, d); aim and li(fr, (18, -202), (104, -206), (26, 26, 28), 8, x, y, s, d)


def square(t, T0, T_CEASE, T_FIRE, near=False, push=0.0):
    """three armies in front of the tower; bells stop the shooting, one tank starts it again"""
    dead = t > T_FIRE; lit = 1.0 if not dead else max(0.0, 1 - (t - T_FIRE - 0.25) / 0.5) if t > T_FIRE + .25 else 1.0; ring = fade_in(t, T_CEASE, 0.3) * (1 if not dead else max(0, 1 - (t - T_FIRE) / .3)); hm = 3 + min(31, 20 + 11 * max(0, t - T0) / max(1, T_FIRE - T0)) / 60
    u, cx, gy = (TV_H if not near else ((.92, .60, 985) if not V else (0.86, .5, 1272))); fr, glow = tower(t, hm, u, cx, gy, 'night', lit, ring); X, s = cx * W, u * (0.86 if not near else .74); rng = np.random.default_rng(70); fight = (T0 + 1.0 < t < T_CEASE + .2)
    for q in range(3): rusflag(fr, X + ((-760, -235, 640) if not V else (-600, -235, 440))[q] * u, gy + 4, u * 1.75, t, q)
    ent = ease((t - T0) / 3.0); gx = lambda g: X + ((-20 if g == 0 else -590 if g == 1 else 560)) * u
    for i in range(9): soldier(fr, X + (-120 + 30 * i) * u, gy + 6 + 5 * (i % 2), s * .72, (52, 56, 70), -1 if i < 5 else 1, ring < .5)          # the guards at the gate
    for q in range(3): tank(fr, X - (1050 - 230 * q - 330 * ent) * u, gy + (46 + 20 * q) * u, s * 1.45, 1, up=0.0 if q < 2 else ease((t - T_FIRE + 1.2) / .9))
    for i in range(11): soldier(fr, X + (930 + 52 * i - 460 * ent - (i % 3) * 14) * u, gy + (34 + 16 * (i % 4)) * u, s, (150, 128, 88), -1, ring < .5)
    if fight:
        for k in range(7):
            f = int(t * 11) * 7 + k; r = np.random.default_rng(f)
            if r.random() < .34: side = k % 3; x = (X - 250 * u, X + 60 * u, X + 400 * u)[side] + 90 * u * r.random(); y = gy - (150 if side == 0 else 118) * u * (.8 + .3 * r.random()); cv2.circle(fr, (int(x), int(y)), int(9 * u), (255, 240, 190), -1, cv2.LINE_AA); cv2.circle(glow, (int(x), int(y)), int(60 * u), (190, 140, 60), -1); x2 = x + (260 if side != 2 else -260) * u; cv2.line(fr, (int(x), int(y)), (int(x2), int(y - 20 * u + 40 * u * r.random())), (255, 220, 140), 2, cv2.LINE_AA)
    k = t - T_FIRE
    if 0 <= k:
        bx, by = X - (1050 - 460 - 330 - 250) * u, gy - 130 * u; cl = (X, gy - 776 * u)
        if k < .30: cv2.circle(fr, (int(bx), int(by)), int(46 * u * (1 - k)), (255, 236, 180), -1, cv2.LINE_AA); cv2.circle(glow, (int(bx), int(by)), int(230 * u), (240, 180, 90), -1); q = min(1, k / .2); cv2.circle(fr, (int(bx + (cl[0] - bx) * q), int(by + (cl[1] - by) * q)), int(9 * u), (255, 240, 200), -1, cv2.LINE_AA)
        if k > .2:
            g = k - .2; e = math.exp(-g * 2.6); cv2.circle(glow, (int(cl[0]), int(cl[1])), int((60 + 240 * ease(g * 2)) * u), mul((255, 170, 80), e), -1); r = np.random.default_rng(5)
            for i in range(34): a, v = r.random() * math.tau, (90 + 300 * r.random()) * u; x, y = cl[0] + v * math.cos(a) * min(g, 1.6), cl[1] + v * math.sin(a) * min(g, 1.6) + 260 * u * g * g; y < gy and cv2.circle(fr, (int(x), int(y)), int((3 + 6 * r.random()) * u) + 1, mul((150, 96, 70), .5 + e), -1, cv2.LINE_AA)
            sm = np.zeros((H // 4, W // 4), np.float32)
            for i in range(9): cv2.circle(sm, (int((cl[0] + 40 * u * math.sin(i * 2 + t * .4) + 20 * u * g) / 4), int((cl[1] - (26 * i * min(1, g)) * u) / 4)), int((30 + 9 * i) * u * min(1, g * 1.3) / 4) + 1, 1.0, -1)
            sm = cv2.resize(cv2.GaussianBlur(sm, (0, 0), 9), (W, H))[..., None] * .55 * min(1, g); fr = (fr.astype(np.float32) * (1 - sm) + np.array([58, 54, 58], np.float32) * sm).astype(np.uint8)
    return _push(fin(fr, glow), push, .55)


# ---- busts, facing right
def _bust(kind):
    im = np.zeros((1120, 840, 3), np.uint8); m = np.zeros((1120, 840, 3), np.uint8); sk = {'pavel': (206, 160, 132), 'sonya': (222, 178, 150)}.get(kind, SKIN)
    def g(q, c): pg(im, q, c, 0, 0, 2); pg(m, q, (255, 255, 255), 0, 0, 2)
    def c_(a, b, r, c): ci(im, a, b, r, c, 0, 0, 2); ci(m, a, b, r, (255, 255, 255), 0, 0, 2)
    def l_(a, b, c, w): li(im, a, b, c, w, 0, 0, 2); li(m, a, b, (255, 255, 255), w, 0, 0, 2)
    coat = dict(pavel=(74, 92, 116), sonya=(206, 98, 66), general=(84, 96, 66), guard=(30, 33, 42), money=(150, 136, 112), janis=(64, 98, 88), janis0=(64, 98, 88), man=(58, 54, 56), beria=(44, 42, 46), rich=(150, 136, 112))[kind]
    g([(80, 560), (92, 340), (142, 280), (244, 280), (296, 340), (312, 560)], coat); g([(262, 340), (396, 446), (386, 488), (244, 424)], mul(coat, .82)); c_(396, 458, 24, sk); g([(172, 240), (228, 240), (232, 292), (168, 292)], mul(sk, .92)); c_(200, 192, 62, sk); g([(256, 186), (274, 206), (256, 212)], sk)
    if kind == 'pavel':
        g([(138, 200), (136, 160), (156, 140), (166, 176), (160, 214), (148, 226)], (214, 214, 218)); g([(212, 218), (262, 214), (272, 232), (236, 238), (208, 236)], (222, 222, 226)); l_((214, 186), (264, 184), (40, 40, 46), 4); c_(240, 190, 15, (40, 40, 46)); c_(240, 190, 11, (196, 214, 226)); l_((150, 184), (226, 186), (40, 40, 46), 3); g([(158, 280), (200, 330), (238, 280)], (206, 200, 184)); g([(108, 420), (170, 420), (166, 470), (112, 470)], mul(coat, .8)); l_((126, 414), (126, 440), GOLD_, 4)
    if kind == 'sonya':
        h = (104, 58, 40); g([(136, 216), (130, 146), (172, 104), (238, 110), (262, 158), (216, 152), (176, 176), (170, 240), (178, 330), (140, 372), (112, 340), (124, 260)], h); g([(150, 276), (250, 276), (232, 322), (166, 322)], mul(coat, .86)); l_((182, 316), (178, 380), (240, 236, 226), 4); l_((220, 316), (224, 372), (240, 236, 226), 4)
    if kind == 'general':
        g([(132, 176), (128, 138), (166, 116), (240, 116), (268, 142), (264, 166), (298, 180), (262, 186)], (70, 80, 56)); g([(130, 176), (132, 156), (264, 154), (266, 176)], (150, 36, 36)); g([(236, 172), (304, 182), (296, 194), (240, 190)], (22, 22, 26)); c_(222, 146, 10, GOLD_); g([(96, 330), (148, 284), (164, 300), (116, 346)], GOLD_); [g([(212 + 24 * q, 372), (230 + 24 * q, 372), (230 + 24 * q, 386), (212 + 24 * q, 386)], ((190, 40, 40), (60, 90, 170), (230, 190, 80))[q]) for q in range(3)]; g([(136, 186), (150, 182), (154, 226), (142, 226)], (120, 116, 112)); g([(170, 286), (200, 316), (234, 286), (226, 340), (180, 340)], (196, 190, 160)); g([(194, 306), (210, 306), (212, 380), (202, 392), (192, 380)], (40, 46, 34))
    if kind == 'guard':
        g([(136, 200), (134, 152), (172, 124), (236, 128), (258, 156), (180, 160), (160, 206)], (34, 30, 30)); g([(168, 284), (202, 372), (238, 284)], (236, 238, 242)); g([(194, 300), (212, 300), (214, 366), (203, 378), (192, 366)], (24, 26, 34)); c_(152, 200, 6, (230, 230, 230)); l_((152, 204), (146, 262), (220, 220, 220), 3)
    if kind == 'money':
        g([(134, 206), (128, 150), (170, 118), (244, 124), (264, 152), (190, 150), (166, 176), (158, 220)], (72, 60, 54)); g([(158, 282), (200, 350), (246, 282)], (240, 238, 232)); g([(186, 284), (200, 330), (216, 284)], sk); g([(366, 436), (384, 450), (374, 470), (356, 456)], GOLD_)
    if kind == 'janis0': g([(136, 206), (130, 146), (172, 108), (238, 112), (264, 154), (214, 148), (176, 168), (164, 220)], (196, 160, 96)); g([(134, 280), (254, 280), (238, 320), (150, 320)], mul(coat, .7)); l_((146, 286), (252, 290), (30, 32, 38), 13); c_(152, 306, 28, (30, 32, 38)); c_(152, 306, 18, (200, 60, 50)); c_(246, 312, 26, (30, 32, 38)); c_(246, 312, 17, (200, 60, 50))
    if kind == 'janis':
        g([(136, 206), (130, 146), (172, 108), (238, 112), (264, 154), (214, 148), (176, 168), (164, 220)], (196, 160, 96)); l_((160, 116), (222, 112), (30, 32, 38), 14); c_(170, 196, 30, (30, 32, 38)); c_(170, 196, 20, (200, 60, 50)); l_((150, 126), (158, 176), (30, 32, 38), 12); g([(134, 280), (254, 280), (238, 320), (150, 320)], mul(coat, .7))
    if kind in ('man', 'beria'):
        g([(136, 200), (132, 150), (172, 122), (238, 126), (260, 154), (184, 158), (160, 206)], (70, 62, 58) if kind == 'man' else (30, 26, 28)); g([(172, 284), (202, 350), (234, 284)], (226, 222, 210)); g([(196, 300), (210, 300), (211, 356), (203, 366), (194, 356)], (90, 40, 40))
        if kind == 'beria': l_((214, 186), (264, 184), (26, 26, 28), 5); c_(240, 190, 14, (26, 26, 28)); c_(240, 190, 9, (216, 222, 226))
    return np.dstack([im, m[..., 0]])


def bust(fr, kind, x, y, h, d=1, k=1.0, a=1.0):
    """x = the middle of the chest, y = the lower edge"""
    h = int(h); w = int(h * .75); s = art(f'b{kind}{h}', lambda: cv2.resize(art('B' + kind, lambda: _bust(kind)), (w, h), interpolation=cv2.INTER_AREA)); s = s if d > 0 else s[:, ::-1]
    if abs(k - 1) > .01: s = s.copy(); s[..., :3] = (s[..., :3] * k).clip(0, 255).astype(np.uint8)
    blit(fr, s, int(x - w * (.47 if d > 0 else .53)), int(y - h), a)


# ---- the clock room
def _clockroom():
    im = grad(H, W, (44, 34, 32), (26, 22, 24)); r = np.random.default_rng(4); bh = 30
    for j in range(H // bh + 1):
        for i in range(-1, W // 76 + 1): x = i * 76 + (38 if j % 2 else 0); c = mul((86, 50, 42), .55 + .16 * r.random()); cv2.rectangle(im, (x + 2, j * bh + 2), (x + 73, j * bh + bh - 2), c, -1)
    wx, wy, ww, wh = (int(W * .60), int(H * .15), 210, 330) if not V else (int(W * .66), int(H * .275), 230, 330); v = grad(wh, ww, (10, 16, 36), (50, 62, 96)); [cv2.rectangle(v, (int(ww * q / 7), int(wh * (.72 - .10 * r.random()))), (int(ww * q / 7) + 30, wh), (18, 24, 40), -1) for q in range(7)]; onion(v, ww * .34, wh, .62, (34, 60, 62), (30, 34, 50)); [cv2.circle(v, (int(ww * r.random()), int(wh * (.78 + .2 * r.random()))), 2, (255, 210, 130), -1) for _ in range(40)]
    m = np.zeros((wh, ww), np.uint8); cv2.rectangle(m, (0, ww // 2), (ww, wh), 255, -1); cv2.circle(m, (ww // 2, ww // 2), ww // 2, 255, -1); cv2.ellipse(im, (wx + ww // 2, wy + ww // 2), (ww // 2 + 16, ww // 2 + 16), 0, 180, 360, (120, 104, 90), -1, cv2.LINE_AA); cv2.rectangle(im, (wx - 16, wy + ww // 2), (wx + ww + 16, wy + wh + 14), (120, 104, 90), -1); p = im[wy:wy + wh, wx:wx + ww]; p[m > 0] = v[m > 0]; cv2.line(im, (wx + ww // 2, wy), (wx + ww // 2, wy + wh), (70, 60, 54), 6); cv2.line(im, (wx, wy + wh // 2), (wx + ww, wy + wh // 2), (70, 60, 54), 6)
    return im


CRD = dict(dx=.74, dy=.80, g=(.25, .47), s=1.0) if not V else dict(dx=.60, dy=.655, g=(.30, .40), s=.92)


def clockroom(t, ring=0.0, writing=0.0, sonya=0.0, phone=0.0, old=False, push=0.0, tea=0.0, run=1.0):
    fr = art('croom', _clockroom).copy(); glow = np.zeros_like(fr); gx, gy = W * CRD['g'][0], H * CRD['g'][1]; k = 1.0 if not V else .92; a = t * .22 * run; br = (176, 138, 74)
    cv2.rectangle(fr, (int(gx - 330 * k), int(gy + 250 * k)), (int(gx + 340 * k), int(gy + 286 * k)), (58, 58, 64), -1); [cv2.rectangle(fr, (int(gx + q * k - 16), int(gy - 250 * k)), (int(gx + q * k + 16), int(gy + 286 * k)), (46, 46, 52), -1) for q in (-290, 300)]
    pa = 0.16 * math.sin(t * math.pi / 1.5) * run; px, py = gx + 40 * k, gy - 210 * k; L = 560 * k; ex, ey = px + L * math.sin(pa), py + L * math.cos(pa); cv2.line(fr, (int(px), int(py)), (int(ex), int(ey)), (150, 140, 120), 10, cv2.LINE_AA)
    gear(fr, gx - 120 * k, gy - 20 * k, 176 * k, 36, a, br); gear(fr, gx + 98 * k, gy - 118 * k, 84 * k, 17, -a * 36 / 17 + .09, (196, 160, 96)); gear(fr, gx + 150 * k, gy + 70 * k, 112 * k, 23, a * 36 / 23 + .05, (150, 116, 66)); gear(fr, gx - 200 * k, gy + 176 * k, 70 * k, 14, -a * 36 / 14, (160, 128, 80))
    cv2.circle(fr, (int(ex), int(ey)), int(66 * k), (150, 112, 44), -1, cv2.LINE_AA); cv2.circle(fr, (int(ex - 6), int(ey - 6)), int(58 * k), GOLD_, -1, cv2.LINE_AA); cv2.circle(fr, (int(ex - 20 * k), int(ey - 20 * k)), int(16 * k), (255, 238, 180), -1, cv2.LINE_AA)
    dx, dy, s = W * CRD['dx'], H * CRD['dy'], CRD['s']
    if old:                                                            # 1918: a watchmaker on a ladder
        lx = gx + 330 * k; [li(fr, (q, 330), (q * .7, -330), (120, 84, 50), 13, lx, gy, k) for q in (-46, 46)]; [li(fr, (-42 + 3 * q, 260 - 90 * q), (42 - 3 * q, 260 - 90 * q), (120, 84, 50), 10, lx, gy, k) for q in range(7)]; stander(fr, lx, gy + 70 * k, 1.25 * k, (74, 66, 60), -1, (60, 48, 42), (48, 44, 44), arm=(92 + 8 * math.sin(t * 3), -230 + 10 * math.sin(t * 3)), cap=(50, 46, 46)); dy = H * 1.2
    else:
        bust(fr, 'pavel', dx + (60 if not V else 90) * s, dy + 34 * s + 2 * math.sin(t * 1.3), 500 * s, -1); sonya > 0 and bust(fr, 'sonya', dx - (520 if not V else 440) * s - 60 * (1 - sonya), dy + 40 * s + 2 * math.sin(t * 1.5 + 1), 480 * s, 1, a=sonya)
        cv2.rectangle(fr, (int(dx - 590 * s) if not V else 0, int(dy)), (int(dx + 340 * s) if V else W, int(dy + 34 * s)), (142, 98, 62), -1); cv2.rectangle(fr, (int(dx - 590 * s) if not V else 0, int(dy + 34 * s)), (W, H), (66, 46, 34), -1)
        if V: cv2.rectangle(fr, (0, int(dy)), (W, int(dy + 34 * s)), (142, 98, 62), -1)
        bx, by = dx - 120 * s, dy - 4 * s; pg(fr, [(-108, 0), (108, 0), (92, -26), (0, -14), (-92, -26)], (124, 40, 36), bx, by + 6, s); pg(fr, [(-96, -4), (0, -12), (0, -34), (-88, -28)], (240, 232, 210), bx, by, s); pg(fr, [(96, -4), (0, -12), (0, -34), (88, -28)], (228, 219, 196), bx, by, s); [li(fr, (-80, -24 + 5 * q), (-10, -29 + 5 * q), (70, 90, 160), 2, bx, by, s) for q in range(4)]
        if writing > 0: q = 14 * math.sin(t * 9); li(fr, (20 + q, -28), (52 + q, -84), (30, 34, 60), 6, bx, by, s); ci(fr, 48 + q, -72, 17, (206, 160, 132), bx, by, s); li(fr, (52 + q, -68), (128, -30), mul((74, 92, 116), .82), 26, bx, by, s)
        lx = dx - 300 * s; li(fr, (0, 0), (0, -190), (64, 104, 90), 9, lx, dy, s); li(fr, (0, -190), (70, -230), (64, 104, 90), 9, lx, dy, s); pg(fr, [(40, -196), (124, -196), (100, -250), (62, -250)], (70, 120, 100), lx, dy, s); ci(glow, 82, -192, 34, (255, 220, 150), lx, dy, s); pg(glow, [(46, -194), (118, -194), (330, -6), (-60, -6)], (52, 42, 22), lx, dy, s)
        x = dx + (250 if not V else 260) * s; sh = 5 * math.sin(t * 60) * ring; pg(fr, [(-62, 0), (62, 0), (50, -48), (-50, -48)], (28, 28, 34), x + sh, dy, s); ci(fr, 0, -26, 17, (200, 200, 206), x + sh, dy, s); up = 90 * phone + 7 * ring * abs(math.sin(t * 24)); pg(fr, [(-76, -54), (-44, -62), (44, -62), (76, -54), (72, -76), (-72, -76)], (40, 40, 48), x + sh, dy - up * s, s)
        if ring > 0: [cv2.ellipse(fr, (int(x), int(dy - 40 * s)), (int((90 + 34 * q) * s), int((80 + 30 * q) * s)), 0, 200, 340, mul((255, 210, 120), ring * (.4 + .6 * math.sin(t * 20 + q) ** 2)), 4, cv2.LINE_AA) for q in range(3)]
        if tea > 0: pg(fr, [(-24, 0), (24, 0), (28, -46), (-28, -46)], (214, 220, 226), dx - 220 * s, dy, s)
        if sonya > 0: pg(fr, [(-50, 0), (50, 0), (62, -40), (-62, -40)], (196, 74, 58), dx - 400 * s, dy, s, 1); [cv2.ellipse(fr, (int(dx - 400 * s + 10 * math.sin(t * 2 + q)), int(dy - (70 + 26 * q) * s)), (int(9 * s), int(16 * s)), 0, 0, 360, (92, 80, 74), 2, cv2.LINE_AA) for q in range(3)]
    fr = (fr.astype(np.float32) * .62).astype(np.uint8); fr = light(fr, dx - 120 * s, min(dy, H * .8) - 60 * s, 470 * s, 330 * s, (96, 72, 40), .62) if not old else light(fr, gx + 160 * k, gy, 620 * k, 480 * k, (96, 76, 44), .62)
    return _push(fin(fr, (glow * .7).astype(np.uint8)), push, .56)


def bookpage(t, lines, push=0.0, photo=0.0):
    """close-up of the clock book; lines = (moment, clock time, Russian handwriting, English)"""
    fr = art('desk15', lambda: grad(H, W, (58, 40, 30), (34, 24, 20))).copy(); w, h = (1240, 760) if not V else (980, 900); x, y = (W - w) // 2 + (110 if not V else 0), (190 if not V else 500); pg(fr, [(-26, -20), (w + 26, -20), (w + 26, h + 24), (-26, h + 24)], (110, 34, 32), x, y); rect(fr, x, y, x + w, y + h, (238, 230, 208), 1); mx = x + int(w * (.22 if not V else .26))
    st = 172 if not V else 206; n = int(h / 57)
    for q in range(1, n): cv2.line(fr, (x + 10, y + q * 57), (x + w - 10, y + q * 57), (196, 204, 216), 1, cv2.LINE_AA)
    cv2.line(fr, (mx, y), (mx, y + h), (220, 130, 120), 3); blit(fr, text_spr('19 ИЮНЯ 2036, ЧЕТВЕРГ', 'hand', 54 if not V else 50, (60, 60, 70), 700), x + w // 2, y + 14, 1, 'ct'); ink = (28, 50, 150)
    for i, (T, hm, ru, en) in enumerate(lines):
        u = min(1, max(0, (t - T) / 1.3)); yy = y + 102 + i * st
        if u <= 0: continue
        blit(fr, text_spr(hm, 'hand', 88, ink, 700), mx - 18, yy - 12, min(1, u * 3), 'rt'); s = text_spr(ru, 'hand', 76 if not V else 64, ink, 700); c = s[:, :max(2, int(s.shape[1] * u))]; blit(fr, c, mx + 26, yy, 1); blit(fr, text_spr(en, 'mono', 27, (120, 40, 36), 500), mx + 30, yy + 88, fade_in(t, T + .5, .4))
        if u < 1: px, py = mx + 26 + c.shape[1], yy + 52; li(fr, (0, 0), (70, -150), (40, 40, 52), 14, px, py)
    fr = light((fr.astype(np.float32) * .60).astype(np.uint8), x + w * .42, y + h * .40, w * .52, h * .60, (110, 92, 60), .62)
    if photo > 0:                                                    # the phone takes a picture
        k = max(0, 1 - photo * 3.2) if photo < .35 else 0; a = 26; [cv2.line(fr, p, q, (255, 255, 255), 6, cv2.LINE_AA) for p, q in (((x + a, y + a), (x + a + 90, y + a)), ((x + a, y + a), (x + a, y + a + 90)), ((x + w - a, y + h - a), (x + w - a - 90, y + h - a)), ((x + w - a, y + h - a), (x + w - a, y + h - a - 90)), ((x + w - a, y + a), (x + w - a - 90, y + a)), ((x + w - a, y + a), (x + w - a, y + a + 90)), ((x + a, y + h - a), (x + a + 90, y + h - a)), ((x + a, y + h - a), (x + a, y + h - a - 90)))]; fr = (fr.astype(np.float32) * (1 - k) + 255 * k).astype(np.uint8)
    return _push(fr, push, .5, .07)


# ---- the room without windows
def case(fr, x, y, s, op=0.0, screen=0.0, t=0.0):
    """a black briefcase from the front; op = the lid"""
    if op > 0:
        h = 150 * op; pg(fr, [(-120, -70), (120, -70), (112, -70 - h), (-112, -70 - h)], (34, 34, 40), x, y, s); pg(fr, [(-108, -76), (108, -76), (102, -66 - h + 12), (-102, -66 - h + 12)], (62, 66, 76), x, y, s)
        if op > .8: pg(fr, [(-84, -88), (84, -88), (80, -196), (-80, -196)], (12, 30, 26), x, y, s); [li(fr, (-70, -184 + 18 * q), (-70 + (90 + 37 * q) % 130, -184 + 18 * q), mul((90, 230, 150), .35 + .65 * screen * (.7 + .3 * math.sin(t * 5 + q))), 5, x, y, s) for q in range(5)]
    pg(fr, [(-124, 0), (124, 0), (120, -72), (-120, -72)], (22, 22, 27), x, y, s); pg(fr, [(-120, -72), (120, -72), (116, -60), (-116, -60)], (48, 48, 56), x, y, s); [pg(fr, [(q - 12, -46), (q + 12, -46), (q + 12, -30), (q - 12, -30)], GOLD_, x, y, s) for q in (-74, 74)]
    if op <= 0: li(fr, (-34, -72), (-28, -96), (30, 30, 36), 9, x, y, s); li(fr, (-28, -96), (28, -96), (30, 30, 36), 9, x, y, s); li(fr, (28, -96), (34, -72), (30, 30, 36), 9, x, y, s)


def bunker(t, hl=None, apart=0.0, push=0.0):
    """three men at a table; hl = who is in the light (0 guard, 1 general, 2 money, None = all)"""
    fr = art('bunk', lambda: _bunker()).copy(); ty = int(H * (.655 if not V else .60)); h0 = 520 if not V else 470; P_ = [(.235, 0, 1), (.50, -96 if not V else -190, 1), (.765, 0, -1)]
    for i, kd in ((1, 'general'), (0, 'guard'), (2, 'money')):
        x, o, d = P_[i]; d = -d if apart > .5 and i != 1 else d; k = .95 if hl is None else 1.12 if hl == i else .34; k *= (1 - .35 * apart); bust(fr, kd, W * x + (d * 0), ty + 36 + o * .25 + 2 * math.sin(t * 1.2 + i * 2), h0 * (1 if i != 1 else .90), d, k)
    m = fr.copy(); cv2.ellipse(m, (W // 2, ty + (120 if not V else 130)), (int(W * (.44 if not V else .56)), 128 if not V else 150), 0, 0, 360, (92, 62, 44), -1, cv2.LINE_AA); cv2.ellipse(m, (W // 2, ty + (110 if not V else 118)), (int(W * (.44 if not V else .56)), 124 if not V else 146), 0, 0, 360, (124, 86, 60), -1, cv2.LINE_AA); fr = m; s = 1.0 if not V else .80; yy = ty + 130
    q = lambda i: .95 if hl is None or hl == i else .4
    for i, X in ((0, .27), (1, .50)): o = fr.copy(); case(o, W * X, yy + (0 if i == 0 else -30), s * (1 if i == 0 else .9)); cv2.addWeighted(o, q(i), fr, 1 - q(i), 0, fr)
    o = fr.copy(); X = W * .74
    for k in range(6): pg(o, [(-60 + 5 * (k % 2), 0), (54 + 5 * (k % 2), 0), (54 + 5 * (k % 2), -12), (-60 + 5 * (k % 2), -12)], ((120, 156, 134), (98, 134, 112))[k % 2], X, yy - 12 * k * s, s)
    pg(o, [(80, 6), (120, 0), (128, -70), (88, -66)], (18, 20, 28), X, yy, s); pg(o, [(86, 0), (114, -5), (121, -62), (93, -59)], (110, 160, 220), X, yy, s); cv2.addWeighted(o, q(2), fr, 1 - q(2), 0, fr)
    ly = int(H * (.13 if not V else .255)); f = 1 + .04 * math.sin(t * 17) * math.sin(t * 3.1); cx = W * (.5 if hl is None else (.27, .5, .74)[hl]); mm = np.zeros((H // 4, W // 4), np.float32); hw = (840 if not V else 640) if hl is None else 330; cv2.fillPoly(mm, [np.array([(W / 2 - 50, ly), (W / 2 + 50, ly), (cx + hw, H * .92), (cx - hw, H * .92)]).astype(np.int32) // 4], 1.0); mm = cv2.resize(cv2.GaussianBlur(mm, (0, 0), 15), (W, H))[..., None]
    fr = (fr.astype(np.float32) * (.36 + .62 * mm * f) + np.array([30, 22, 9] if apart < .5 else [38, 8, 6], np.float32) * mm).clip(0, 255).astype(np.uint8); cv2.line(fr, (W // 2, 0), (W // 2, ly - 30), (18, 18, 20), 5); pg(fr, [(-24, -40), (24, -40), (70, 0), (-70, 0)], (90, 94, 100), W / 2, ly); g = np.zeros_like(fr); cv2.ellipse(g, (W // 2, ly + 4), (52, 13), 0, 0, 360, (255, 226, 160), -1); return _push(fin(cv2.add(fr, g), g), push, .55)


def _bunker():
    im = grad(H, W, (44, 50, 54), (24, 27, 32)); [cv2.line(im, (x, 0), (x, H), (34, 39, 44), 3) for x in range(0, W, 240)]; [cv2.line(im, (0, y), (W, y), (36, 41, 46), 3) for y in range(120, H, 210)]; r = np.random.default_rng(2); [cv2.circle(im, (x + 20, y + 20), 5, (30, 34, 40), -1) for x in range(0, W, 240) for y in range(120, H, 210)]
    X = int(W * (.80 if not V else .74)); Y = int(H * (.10 if not V else .27)); cv2.rectangle(im, (X, Y), (X + 230, Y + 90), (30, 34, 40), -1); [cv2.line(im, (X + 10, Y + 14 + 15 * q), (X + 220, Y + 14 + 15 * q), (56, 62, 70), 5) for q in range(5)]; return im          # an air duct, no window


def dacha(t, T_PH, push=0.0):
    """the country house of the prime minister: birches, a man at the window, somebody takes the phone"""
    fr = art('dacha', _dacha).copy(); g_ = int(H * (.80 if not V else .665)); s = 1.0 if not V else .82; cx = W * (.62 if not V else .56); u = ease((t - T_PH) / 1.2)
    stander(fr, cx - 330 * s, g_ + 16, 1.22 * s, (150, 160, 176), 1, (120, 116, 114), (70, 76, 90), arm=(84 - 30 * u, -186 + 30 * u)); stander(fr, cx - (90 + 80 * (1 - u) * 0) * s, g_ + 20, 1.34 * s, (30, 33, 42), -1, (34, 30, 30), (24, 26, 34), arm=(96 - 40 * u, -190)); stander(fr, cx + 420 * s, g_ + 8, 1.2 * s, (30, 33, 42), -1, (34, 30, 30), (24, 26, 34))
    x = cx - 330 * s + 104 * s + (cx - 90 * s - 74 * s - (cx - 330 * s + 104 * s)) * u; y = g_ + 16 - (228 + 12 * math.sin(u * 3)) * s; pg(fr, [(-12, 24), (12, 20), (12, -26), (-12, -22)], (16, 18, 24), x, y, s); pg(fr, [(-9, 18), (9, 15), (9, -21), (-9, -18)], (140, 190, 240) if u < .9 else (40, 46, 56), x, y, s); return _push(fr, push, .6)


def _dacha():
    im = grad(H, W, (92, 130, 160), (206, 200, 176)); g_ = int(H * (.80 if not V else .665)); r = np.random.default_rng(9); s = 1.0 if not V else .82; cx = W * (.62 if not V else .56)
    for q in range(46): x = W * r.random(); h = H * (.25 + .2 * r.random()); pg(im, [(-50, 0), (50, 0), (0, -h)], (44 + q % 3 * 8, 82 + q % 4 * 6, 60), x, g_ - 10)
    cv2.rectangle(im, (0, g_ - 30), (W, H), (96, 128, 72), -1); c = (150, 104, 66); X = lambda q, k: pg(im, q, k, cx, g_, s); X([(-20, 0), (520, 0), (520, -330), (-20, -330)], c); [li(im, (-20, -30 * q), (520, -30 * q), mul(c, .78), 4, cx, g_, s) for q in range(1, 11)]; X([(-70, -326), (570, -326), (420, -520), (80, -520)], (120, 58, 50)); X([(240, 0), (340, 0), (340, -210), (240, -210)], (86, 54, 38))
    for x in (50, 390): X([(x - 12, -120), (x + 112, -120), (x + 112, -260), (x - 12, -260)], (226, 222, 206)); X([(x, -130), (x + 100, -130), (x + 100, -250), (x, -250)], (90, 124, 150)); li(im, (x + 50, -130), (x + 50, -250), (226, 222, 206), 7, cx, g_, s)
    for q in range(9 if not V else 6):                                           # birches
        x = W * (.03 + .058 * q if q < 6 else .90 + .035 * (q - 6)) if not V else W * (.02 + .07 * q if q < 3 else .88 + .05 * (q - 3)); w = 13 + 6 * r.random(); cv2.rectangle(im, (int(x - w), 0), (int(x + w), g_ + 30), (226, 226, 220), -1); [cv2.line(im, (int(x - w), int(y)), (int(x - w + 2 * w * r.random()), int(y) + 4), (50, 50, 54), 5) for y in np.arange(20, g_, 46) + 20 * r.random()]
    return (cv2.GaussianBlur(im, (0, 0), 1.0) * .80).astype(np.uint8)


# ---- 1953
def corridor(t, T0, T_IN, push=0.0):
    """a closed door, two guards, and a clock that runs from noon to half past ten"""
    fr = grad(H, W, (74, 56, 42), (50, 38, 30)); fl = int(H * (.80 if not V else .66)); cx = W * (.62 if not V else .5); s = 1.0 if not V else .92; cv2.rectangle(fr, (0, fl), (W, H), (58, 30, 28), -1); cv2.rectangle(fr, (0, fl), (W, fl + 12), (96, 70, 50), -1)
    for x in range(0, W, 150): cv2.rectangle(fr, (x + 16, int(fl - 300 * s)), (x + 134, fl - 24), (62, 46, 34), 4)
    op = ease((t - T_IN) / 1.4); X = lambda q, k: pg(fr, q, k, cx, fl, s); X([(-150, 0), (150, 0), (150, -500), (-150, -500)], (110, 78, 52)); X([(-128, 0), (128, 0), (128, -478), (-128, -478)], (255, 214, 140) if op > 0 else (30, 22, 18)); X([(-128, 0), (128 - 214 * op, 24 * op), (128 - 214 * op, -478 - 24 * op), (-128, -478)], (92, 60, 40)); op < .1 and [X([(a, b), (a + 92, b), (a + 92, b - 180), (a, b - 180)], (80, 50, 34)) for a in (-108, 16) for b in (-40, -260)]; ci(fr, 104 - 206 * op, -240, 9, GOLD_, cx, fl, s)
    glow = np.zeros_like(fr); op > 0 and pg(glow, [(-86, 0), (128, 0), (330, H - fl), (-250, H - fl)], mul((120, 88, 40), op), cx, fl, 1)
    hm = 12 + 10.5 * ease((t - T0) / max(1, T_IN - T0)); cy = fl - 590 * s; clockface(fr, glow, cx, cy, 74 * s, hm % 12 if hm < 24 else 0, .9)
    for d in (-1, 1): stander(fr, cx + d * 260 * s, fl + 26, 1.42 * s, (92, 100, 76), -d, (70, 54, 44), (52, 58, 70), cap=(60, 80, 120))
    return _push(fin((fr.astype(np.float32) * .74).astype(np.uint8), glow), push, .5)


def table53(t, T_BTN, T_DOOR, push=0.0):
    """June 1953: a meeting, a button, a door"""
    fr = grad(H, W, (66, 58, 48), (44, 38, 34)); ty = int(H * (.70 if not V else .60)); s = 1.0 if not V else .80; dx = W * (.86 if not V else .84); op = ease((t - T_DOOR) / .6)
    cv2.rectangle(fr, (int(W * .08), int(ty - 520 * s)), (int(W * .30), int(ty - 300 * s)), (96, 84, 66), -1); cv2.rectangle(fr, (int(W * .09), int(ty - 508 * s)), (int(W * .29), int(ty - 312 * s)), (70, 86, 92), -1)
    pg(fr, [(-120, 60), (120, 60), (120, -430), (-120, -430)], (104, 74, 50), dx, ty, s); pg(fr, [(-102, 60), (102, 60), (102, -412), (-102, -412)], (250, 216, 150) if op > 0 else (74, 50, 36), dx, ty, s)
    for i in range(4): k = ease((t - T_DOOR - .25 - .35 * i) / 1.0); k > 0 and stander(fr, dx + (40 - (70 + 105 * i) * k + (105 * i) * 0) * s, ty + 40, 1.40 * s, (92, 104, 72) if i else (104, 116, 82), -1, (70, 60, 54), (60, 66, 52), arm=(70, -190), cap=(80, 92, 62))
    n = 6 if not V else 5
    for i in range(n): X = W * (.10 + (.105 if not V else .15) * i); b = i == (3 if not V else 2); k = (.42 if t > T_DOOR and not b else .9); bust(fr, 'beria' if b else 'man', X, ty + 60 + 2 * math.sin(t + i), 400 * s, 1 if i < 3 else -1, k * (1.15 if b else 1))
    cv2.rectangle(fr, (0, ty + 18), (int(W * .78), ty + 60), (60, 92, 66), -1); cv2.rectangle(fr, (0, ty + 60), (int(W * .78), H), (62, 42, 32), -1); glow = np.zeros_like(fr); bx, by = W * (.055 if not V else .07), ty + 14; on = 0 < t - T_BTN < 2.6; pg(fr, [(-40, 8), (40, 8), (34, -8), (-34, -8)], (40, 40, 44), bx, by, s); ci(fr, 0, -12 + 5 * on, 17, (240, 60, 46) if on else (150, 34, 30), bx, by, s); on and cv2.circle(glow, (int(bx), int(by - 12)), int(90 + 30 * math.sin(t * 12)), (190, 30, 20), -1)
    return _push(fin((fr.astype(np.float32) * .80).astype(np.uint8), glow), push, .5)


# ---- the three briefcases
def cases(t, marks, op, push=0.0):
    fr = art('casebg', lambda: grad(H, W, (28, 32, 44), (14, 16, 24))).copy(); glow = np.zeros_like(fr); L = [('PRESIDENT', 1), ('MINISTER OF DEFENCE', 2), ('CHIEF OF THE GENERAL STAFF', 3)]
    if not V: cv2.rectangle(fr, (0, int(H * .74)), (W, H), (52, 40, 34), -1); cv2.rectangle(fr, (0, int(H * .74)), (W, int(H * .74) + 10), (92, 72, 58), -1)
    for i, (n, k) in enumerate(L):
        a = fade_in(t, marks[i], .3); x, y, s = (W * (.19 + .31 * i), H * .80, 1.55) if not V else (W * .5, H * (.42 + .125 * i), .98)
        o = fr.copy(); case(o, x, y, s, op, op, t); k_ = .18 + .82 * a; cv2.addWeighted(o, k_, fr, 1 - k_, 0, fr); a > 0 and cv2.ellipse(glow, (int(x), int(y - 100 * s)), (int(150 * s), int(90 * s)), 0, 0, 360, mul((36, 34, 24) if op < .5 else (18, 46, 34), a), -1); blit(fr, text_spr(n, 'osw', 38 if not V else 34, (255, 255, 255), 700), x, y + (26 if not V else 12), a, 'ct')
    return _push(fin(fr, glow), push, .6)


# ---- the red phone in Brussels
def redphone(t, ring=0.0, lift=0.0, push=0.0):
    fr = art('rphone', _rphone).copy(); glow = np.zeros_like(fr); x, y, s = (W * .36, H * .72, 1.55) if not V else (W * .5, H * .645, 1.22); sh = 4 * math.sin(t * 60) * ring; c = (196, 34, 30); cv2.ellipse(fr, (int(x), int(y + 6)), (int(210 * s), int(26 * s)), 0, 0, 360, (30, 20, 16), -1, cv2.LINE_AA)
    pg(fr, [(-170, 0), (170, 0), (118, -124), (-118, -124)], c, x + sh, y, s); pg(fr, [(-170, 0), (170, 0), (166, 14), (-166, 14)], mul(c, .6), x + sh, y, s); ci(fr, 0, -56, 47, (236, 232, 222), x + sh, y, s); ci(fr, 0, -56, 19, c, x + sh, y, s); [ci(fr, 34 * math.cos(q * .56 - 2.6), -56 + 34 * math.sin(q * .56 - 2.6), 6.5, (90, 30, 28), x + sh, y, s) for q in range(10)]; [pg(fr, [(q - 20, -124), (q + 20, -124), (q + 14, -146), (q - 14, -146)], mul(c, .8), x + sh, y, s) for q in (-78, 78)]
    up = (118 if not V else 70) * lift + 12 * ring * abs(math.sin(t * 25)); hy = y - up * s; pg(fr, [(-176, -138), (-126, -168), (126, -168), (176, -138), (170, -196), (110, -206), (-110, -206), (-170, -196)], mul(c, 1.08), x + sh, hy, s); [pg(fr, [(q - 34, -132), (q + 34, -132), (q + 28, -160), (q - 28, -160)], mul(c, .74), x + sh, hy, s) for q in (-146, 146)]
    if lift > .5: pts = [(x + (150 + 16 * math.sin(k * .9 + 0)) * s, hy - 140 * s + (y - 20 * s - hy + 140 * s) * k / 22) for k in range(23)]; cv2.polylines(fr, [np.round(pts).astype(np.int32)], False, mul(c, .55), 7, cv2.LINE_AA)
    if ring > 0 or lift > .5: [cv2.ellipse(fr, (int(x + (0 if ring > 0 else 170 * s)), int(hy - 170 * s)), (int((150 if ring > 0 else 50) * s + 46 * q * s), int((90 if ring > 0 else 50) * s + 40 * q * s)), 0, 205 if ring > 0 else -60, 335 if ring > 0 else 60, mul((255, 206, 120), (.35 + .65 * math.sin(t * (18 if ring > 0 else 9) - q) ** 2) * max(ring, lift)), 6, cv2.LINE_AA) for q in range(3)]
    ring > 0 and cv2.circle(glow, (int(x), int(hy - 160 * s)), int(200 * s), mul((120, 20, 14), ring * (.5 + .5 * math.sin(t * 18))), -1); return _push(fin(fr, glow), push, .6)


def _rphone():
    im = grad(H, W, (26, 34, 60), (18, 22, 38)); ty = int(H * (.70 if not V else .63)); r = np.random.default_rng(6); x0, y0, x1, y1 = (int(W * .05), int(H * .12), int(W * .56), int(H * .50)) if not V else (int(W * .08), int(H * .255), int(W * .92), int(H * .455)); v = grad(y1 - y0, x1 - x0, (14, 20, 44), (60, 70, 104))
    for q in range(16): bx = int((x1 - x0) * q / 15) - 30; bh = int((y1 - y0) * (.2 + .4 * r.random())); cv2.rectangle(v, (bx, y1 - y0 - bh), (bx + 66, y1 - y0), (20, 26, 46), -1); [cv2.rectangle(v, (bx + 8 + 14 * (j % 4), y1 - y0 - bh + 12 + 20 * (j // 4)), (bx + 15 + 14 * (j % 4), y1 - y0 - bh + 22 + 20 * (j // 4)), (255, 214, 140), -1) for j in range(24) if r.random() < .4]
    im[y0:y1, x0:x1] = v; cv2.rectangle(im, (x0, y0), (x1, y1), (70, 78, 100), 10); [cv2.line(im, (x0 + (x1 - x0) * q // 3, y0), (x0 + (x1 - x0) * q // 3, y1), (70, 78, 100), 7) for q in (1, 2)]; cv2.rectangle(im, (0, ty), (W, H), (84, 58, 42), -1); cv2.rectangle(im, (0, ty), (W, ty + 12), (124, 88, 64), -1); return (im * .72).astype(np.uint8)


def vault(t, push=0.0):
    """a closed steel door"""
    fr = art('vault', _vault).copy(); glow = np.zeros_like(fr); cx, cy = int(W * (.62 if not V else .5)), int(H * (.50 if not V else .43)); k = .5 + .5 * math.sin(t * 3); R = 300 if not V else 320
    a = .12 * math.sin(t * .8); [cv2.line(fr, (int(cx + 34 * math.cos(a + q * math.tau / 5)), int(cy + 34 * math.sin(a + q * math.tau / 5))), (int(cx + 130 * math.cos(a + q * math.tau / 5)), int(cy + 130 * math.sin(a + q * math.tau / 5))), (176, 182, 190), 17, cv2.LINE_AA) for q in range(5)]; cv2.circle(fr, (cx, cy), 134, (176, 182, 190), 15, cv2.LINE_AA); cv2.circle(fr, (cx, cy), 40, (206, 210, 216), -1, cv2.LINE_AA)
    lx, ly = cx, cy - R - 74; cv2.circle(fr, (lx, ly), 24, mul((255, 60, 46), .45 + .55 * k), -1, cv2.LINE_AA); cv2.circle(glow, (lx, ly), 130, mul((190, 26, 18), k), -1); return _push(fin(fr, glow, 9), push, .5)


def _vault():
    im = grad(H, W, (58, 62, 66), (34, 37, 42)); cx, cy = int(W * (.62 if not V else .5)), int(H * (.50 if not V else .43)); R = 300 if not V else 320; r = np.random.default_rng(3); im = (im * (0.92 + .10 * cv2.GaussianBlur(r.random((H, W)).astype(np.float32), (0, 0), 7)[..., None] * 2)).clip(0, 255).astype(np.uint8); [cv2.line(im, (0, y), (W, y), (44, 47, 52), 4) for y in range(90, H, 230)]; cv2.circle(im, (cx + 10, cy + 16), R + 50, (22, 24, 28), -1, cv2.LINE_AA); cv2.circle(im, (cx, cy), R + 46, (92, 98, 106), -1, cv2.LINE_AA); cv2.circle(im, (cx, cy), R + 6, (40, 43, 48), -1, cv2.LINE_AA); cv2.circle(im, (cx, cy), R, (124, 131, 140), -1, cv2.LINE_AA); cv2.circle(im, (cx, cy), int(R * .74), (108, 115, 124), -1, cv2.LINE_AA); cv2.circle(im, (cx, cy), int(R * .74), (84, 90, 98), 5, cv2.LINE_AA)
    for q in range(16): a = q * math.tau / 16; cv2.circle(im, (int(cx + R * .87 * math.cos(a)), int(cy + R * .87 * math.sin(a))), 14, (76, 82, 90), -1, cv2.LINE_AA)
    cv2.rectangle(im, (0, int(H * (.90 if not V else .66))), (W, H), (28, 30, 35), -1); return (im * .80).astype(np.uint8)


# ---- the television
def tvset(t, kind, on=9.0, push=0.0):
    fr = grad(H, W, (36, 34, 40), (24, 22, 28)); fl = int(H * (0.66 if V else 0.82)); cv2.rectangle(fr, (0, fl), (W, H), (30, 22, 20), -1)
    for x in range(0, W, 110): [cv2.circle(fr, (x + (55 if (j % 2) else 0), 60 + j * 110), 12, (46, 42, 50), -1, cv2.LINE_AA) for j in range(int(fl / 110))]
    tw, th = (860, 580) if V else (900, 600); x0 = W // 2 - tw // 2 + (0 if V else 180); y0 = int(H * (0.262 if V else 0.135)); cv2.rectangle(fr, (x0 - 130, y0 + th + 64), (x0 + tw + 130, fl + 60), (58, 38, 28), -1); cv2.rectangle(fr, (x0 - 46, y0 - 40), (x0 + tw + 46, y0 + th + 64), (66, 48, 38), -1); cv2.rectangle(fr, (x0 - 14, y0 - 12), (x0 + tw + 14, y0 + th + 12), (16, 16, 20), -1); sc = np.zeros((th, tw, 3), np.uint8)
    if kind == 'news':
        sc[:] = grad(th, tw, (18, 26, 52), (8, 12, 26)); bx = tw // 2; cv2.rectangle(sc, (bx - 130, 60), (bx + 130, 380), (206, 206, 210), -1); cv2.rectangle(sc, (bx - 118, 72), (bx + 118, 368), (92, 98, 110), -1); pg(sc, [(-96, 0), (-84, -84), (-44, -112), (44, -112), (84, -84), (96, 0)], (44, 48, 58), bx, 368); cv2.circle(sc, (bx, 196), 58, (58, 62, 72), -1, cv2.LINE_AA); pg(sc, [(60, 0), (130, -70), (130, -34), (96, 0)], (10, 10, 12), bx, 380); blit_(sc, text_spr('20:40', 'osw', 84, (255, 255, 255), 700), bx, 398); cv2.rectangle(sc, (0, th - 76), (tw, th), (150, 26, 28), -1); blit_(sc, text_spr('ВО СНЕ · IN HIS SLEEP', 'osw', 42, (255, 255, 255), 700), bx, th - 66)
    elif kind == 'order':
        sc[:] = (26, 30, 44); pg(sc, [(0, 0), (tw - 260, 0), (tw - 260, th - 40), (0, th - 40)], (238, 234, 224), 130, 20); blit_(sc, text_spr('ПРИКАЗ', 'osw', 58, (30, 30, 36), 700), tw // 2, 34); [cv2.rectangle(sc, (180, 130 + 36 * q), (tw - 180 - (70 * (q % 3)), 154 + 36 * q), (16, 16, 20), -1) for q in range(6)]; k = fade_in(on, 0, .4)
        if k > 0: blit_(sc, text_spr('21 ИЮНЯ · СУББОТА', 'osw', 46, (190, 26, 28), 700), tw // 2 - 60, th - 214); p = [(int(tw * .56 + 7 * q), int(th - 96 + 26 * math.sin(q * 1.1) * math.exp(-q * .05))) for q in range(int(26 * min(1, on / .8)) + 2)]; cv2.polylines(sc, [np.array(p)], False, (28, 50, 150), 5, cv2.LINE_AA)
    elif kind == 'news16':
        sc[:] = grad(th, tw, (60, 20, 24), (22, 10, 14)); b_ = art('Bgeneral', lambda: _bust('general')); q_ = cv2.resize(b_, (420, 560), interpolation=cv2.INTER_AREA); m_ = q_[:th - 40, :, 3:4].astype(np.float32) / 255; x_ = tw // 2 - 200; r_ = sc[40:, x_:x_ + 420]; sc[40:, x_:x_ + 420] = (r_ * (1 - m_) + q_[:th - 40, :, :3] * m_).astype(np.uint8); cv2.rectangle(sc, (0, th - 76), (tw, th), (150, 26, 28), -1); blit_(sc, text_spr('ГЕНЕРАЛ · THE GENERAL', 'osw', 42, (255, 255, 255), 700), tw // 2, th - 66)
    elif kind == 'thief': _thief(sc, t); cv2.rectangle(sc, (0, th - 76), (tw, th), (150, 26, 28), -1); blit_(sc, text_spr('ВОР · THE THIEF', 'osw', 42, (255, 255, 255), 700), tw // 2, th - 66)
    else:
        hz = int(th * .52); sc[:hz] = grad(hz, tw, (12, 24, 66), (60, 96, 160)); sc[hz:] = grad(th - hz, tw, (40, 70, 124), (12, 22, 52)); cv2.circle(sc, (int(tw * .74), int(th * .20)), 44, (238, 242, 236), -1, cv2.LINE_AA); r = np.random.default_rng(6)
        for i in range(16): pg(sc, [(-26, 0), (26, 0), (0, -70 - 50 * r.random())], (10, 18, 40), int(tw * i / 15), hz + 4)
        for i in range(3): _swan(sc, ((t * 26 + i * 250) % (tw + 160)) - 80, hz + 34 + 14 * i, 0.62 + 0.10 * i)
        a = 0.5 + 0.5 * math.sin(t * 1.5); [_dancer(sc, tw * x + 16 * math.sin(t * 0.75), th * .96 - (8 if i % 2 else 0), 1.02 + (0.16 if i == 2 else 0), a if i % 2 == 0 else 1 - a) for i, x in enumerate((.18, .34, .50, .66, .82))]
    sc[::3] = (sc[::3] * 0.86).astype(np.uint8); fr[y0:y0 + th, x0:x0 + tw] = sc; g = np.zeros_like(fr); g[y0:y0 + th, x0:x0 + tw] = sc // 2; fr = cv2.add(fr, cv2.resize(cv2.GaussianBlur(cv2.resize(g, (W // 8, H // 8)), (0, 0), 14), (W, H)))
    ty = int(H * (0.735 if V else 0.93)); cv2.rectangle(fr, (0, ty), (W, H), (52, 36, 30), -1); cv2.rectangle(fr, (0, ty), (W, ty + 10), (104, 78, 60), -1); return _push(fr, push, 0.42 if V else 0.40, 0.08)


def blit_(sc, s, x, y):
    """text on a small picture (centred)"""
    h, w = s.shape[:2]; x, y = int(x - w / 2), int(y); a = s[..., 3:4].astype(np.float32) / 255; h = min(h, sc.shape[0] - y); r = sc[y:y + h, x:x + w].astype(np.float32); sc[y:y + h, x:x + w] = (r * (1 - a[:h, :r.shape[1]]) + s[:h, :r.shape[1], :3] * a[:h, :r.shape[1]]).astype(np.uint8)


# ---- the belfry
def bellp(fr, glow, x, y, s, a, c=(168, 126, 66)):
    R = lambda q: [(p * math.cos(a) - o * math.sin(a), p * math.sin(a) + o * math.cos(a)) for p, o in q]
    pg(fr, R([(-16, 0), (16, 0), (16, 26), (-16, 26)]), mul(c, .6), x, y, s); pg(fr, R([(-30, 24), (30, 24), (52, 48), (62, 110), (76, 160), (104, 196), (104, 212), (-104, 212), (-104, 196), (-76, 160), (-62, 110), (-52, 48)]), c, x, y, s); pg(fr, R([(-104, 196), (104, 196), (104, 212), (-104, 212)]), mul(c, 1.3), x, y, s); pg(fr, R([(-40, 50), (-24, 40), (-34, 120), (-46, 176), (-64, 178), (-50, 110)]), mul(c, 1.45), x, y, s); q = R([(0, 216)])[0]; b = a * 1.6; ci(fr, q[0] - 30 * math.sin(b), q[1] + 6, 19, mul(c, .5), x, y, s)


def bells(t, T_ON, push=0.0, song=False):
    fr = art('belfry', _belfry).copy(); glow = np.zeros_like(fr); rg = np.zeros_like(fr); on = min(1, max(0, (t - T_ON) / 1.0)); on = 1.0 if song else on; k = 1.0 if not V else .82; cx = W * (.56 if not V else .5); y0 = H * (.13 if not V else .27)
    cv2.rectangle(fr, (0, int(y0 - 40)), (W, int(y0 + 6)), (74, 50, 36), -1); cv2.rectangle(fr, (0, int(y0 - 40)), (W, int(y0 - 30)), (110, 78, 56), -1); L = [(-470, .82, 2.3), (-250, 1.05, 1.9), (30, 1.62, 1.35), (330, 1.15, 1.75), (570, .78, 2.5)] if not V else [(-400, .80, 2.3), (-205, .98, 1.9), (30, 1.50, 1.35), (270, 1.02, 1.75), (440, .74, 2.5)]
    for i, (x, s, w) in enumerate(L): a = .30 * on * math.sin((t - T_ON) * w * 2.1 + i); bellp(fr, glow, cx + x * k, y0, s * k * 1.12, a, ((168, 126, 66), (150, 118, 74))[i % 2]); on > 0 and [cv2.ellipse(rg, (int(cx + x * k), int(y0 + 170 * s * k)), (int((130 + 150 * q_) * s * k), int((110 + 120 * q_) * s * k)), 0, 0, 360, mul(GOLD_, on * .38 * (1 - q_)), 3, cv2.LINE_AA) for q_ in ((t * .9 + i * .23) % 1, (t * .9 + i * .23 + .5) % 1)]
    fr = cv2.add(fr, rg)
    if not song:
        fy = H * (.90 if not V else .655); s = 1.55 if not V else 1.30; px = W * (.20 if not V else .22); pull = ease((t - T_ON + .5) / .6); li(fr, (66, 0), (66, -150), (70, 74, 82), 15, px, fy, s); li(fr, (66, -150), (66 + 80 * (1 - 2 * pull), -250 + 40 * pull), (190, 60, 46), 13, px, fy, s); stander(fr, px - 34 * s, fy + 4, s, (74, 92, 116), 1, (214, 214, 218), (46, 52, 66), arm=(96 + 70 * (1 - 2 * pull), -240 + 40 * pull)); stander(fr, W * (.88 if not V else .82), fy + 4, s * .98, (206, 98, 66), -1, (104, 58, 40), (52, 60, 84), bun=True)
        fr = light((fr.astype(np.float32) * .74).astype(np.uint8), px + 60, fy - 200, 300, 330, (80, 60, 34), .5)
    return _push(fr, push, .45)


def _belfry():
    im = grad(H, W, (10, 15, 34), (44, 54, 88)); r = np.random.default_rng(12); hz = int(H * (.80 if not V else .60))
    for q in range(50): x = int(W * r.random()); h = int(H * (.04 + .12 * r.random())); cv2.rectangle(im, (x, hz - h), (x + 50, hz), mul((26, 34, 56), .8 + .4 * r.random()), -1); [cv2.rectangle(im, (x + 6 + 12 * (j % 4), hz - h + 8 + 16 * (j // 4)), (x + 11 + 12 * (j % 4), hz - h + 15 + 16 * (j // 4)), (240, 196, 120), -1) for j in range(16) if r.random() < .35 and 8 + 16 * (j // 4) < h]
    fl = int(H * (.90 if not V else .655)); cv2.rectangle(im, (0, hz), (W, fl), (92, 40, 36), -1); [cv2.line(im, (0, y), (W, y), (70, 30, 28), 2) for y in range(hz, fl, 22)]; cv2.rectangle(im, (0, hz - 12), (W, hz + 8), (160, 150, 134), -1); cv2.rectangle(im, (0, fl), (W, H), (50, 40, 40), -1)
    for x in ((-.02, .10), (.34, .385), (.70, .745), (.93, 1.02)) if not V else ((-.02, .06), (.47, .53), (.94, 1.02)): cv2.rectangle(im, (int(W * x[0]), 0), (int(W * x[1]), fl), (104, 46, 40), -1); cv2.rectangle(im, (int(W * x[0]), 0), (int(W * x[0]) + 8, fl), (150, 78, 66), -1)
    return (im * .84).astype(np.uint8)


# ---- the stairs of the tower, after the shot
def dust(t, T_LIGHT, push=0.0):
    fr = art('dustbg', _dust).copy(); s = 1.45 if not V else 1.32; gy = int(H * (.86 if not V else .66)); X, Y = W * (.60 if not V else .58), gy - (120 if not V else 118); br = 1.6 * math.sin(t * 1.5)
    c, w_ = (150, 158, 168), (222, 222, 224); pg(fr, [(30, 4), (-50, -30), (-66, -16), (-58, 66), (-34, 66), (-30, 12), (20, 34)], (108, 112, 120), X, Y, s); pg(fr, [(34, 0), (30, -40), (-40, -56), (-62, -40), (-40, 90), (-16, 90), (-22, -10), (10, 10)], (124, 128, 136), X, Y, s); pg(fr, [(42, 2), (50, -92), (28, -140 + br), (-12, -142 + br), (-28, -108), (-10, -30), (0, 2)], c, X, Y, s)
    ci(fr, -8, -172 + br, 27, (214, 186, 168), X, Y, s); pg(fr, [(24, -170 + br), (24, -192 + br), (8, -198 + br), (8, -176 + br), (14, -154 + br)], w_, X, Y, s); pg(fr, [(-36, -160 + br), (-10, -162 + br), (-8, -150 + br), (-34, -150 + br)], w_, X, Y, s); pg(fr, [(-60, -36), (4, -44), (6, -108), (-58, -100)], (150, 58, 52), X, Y + br, s); pg(fr, [(-56, -40), (0, -47), (2, -104), (-54, -97)], (178, 78, 68), X, Y + br, s); li(fr, (12, -120 + br), (-14, -70), mul(c, .85), 19, X, Y, s); li(fr, (-14, -70), (-44, -66), mul(c, .85), 15, X, Y, s); ci(fr, -46, -66, 9, (214, 186, 168), X, Y, s)
    k = ease((t - T_LIGHT) / .9); sx = W * (.16 if not V else .13) + (W * (.10 if not V else .10)) * k; stander(fr, sx, gy + 6, s * .98, (206, 98, 66), 1, (104, 58, 40), (52, 60, 84), arm=(84, -196), bun=True); hx, hy = sx + 94 * s, gy - 196 * s; m = np.zeros((H // 4, W // 4), np.float32); cv2.fillPoly(m, [np.array([(hx, hy - 8), (hx, hy + 8), (X + 200 * s, Y + 40 * s), (X + 200 * s, Y - 250 * s)]).astype(np.int32) // 4], 1.0); m = cv2.resize(cv2.GaussianBlur(m, (0, 0), 7), (W, H))[..., None] * k; fr = (fr.astype(np.float32) * (.34 + .74 * m) + np.array([44, 42, 34], np.float32) * m).clip(0, 255).astype(np.uint8); cv2.circle(fr, (int(hx), int(hy)), 9, (255, 250, 230), -1, cv2.LINE_AA)
    r = np.random.default_rng(1)
    for i in range(150): x = (W * r.random() + 14 * math.sin(t * .6 + i)) % W; y = (H * r.random() + t * (14 + 22 * r.random())) % H; b = .22 + .78 * float(m[int(y), int(x), 0]); cv2.circle(fr, (int(x), int(y)), 2 if i % 3 else 3, mul((200, 196, 188), b), -1, cv2.LINE_AA)
    return _push(fr, push, .55)


def _dust():
    im = grad(H, W, (70, 60, 58), (52, 46, 48)); r = np.random.default_rng(8); gy = int(H * (.86 if not V else .66)); bh = 58
    for j in range(H // bh + 1): [cv2.rectangle(im, (i * 128 + (64 if j % 2 else 0) + 2, j * bh + 2), (i * 128 + (64 if j % 2 else 0) + 125, j * bh + bh - 2), mul((112, 98, 92), .72 + .22 * r.random()), -1) for i in range(-1, W // 128 + 1)]
    cv2.rectangle(im, (0, gy), (W, H), (76, 70, 70), -1); x0 = int(W * (.50 if not V else .44)); [(cv2.rectangle(im, (x0 + i * 150, gy - (i + 1) * 60), (W, gy - i * 60), mul((148, 140, 136), 1 - .06 * i), -1), cv2.rectangle(im, (x0 + i * 150 - 6, gy - (i + 1) * 60), (W, gy - (i + 1) * 60 + 11), (182, 174, 168), -1)) for i in range(8)]
    for _ in range(36): x = W * r.random(); q = 8 + 26 * r.random(); pg(im, [(-q, 0), (q, 0), (q * .5, -q), (-q * .6, -q * .8)], mul((132, 100, 90), .7 + .4 * r.random()), x, gy + 10 + (H - gy) * .3 * r.random())
    return im


# ---- the forest at the border
def forest(t, T_OFF, push=0.0):
    """Jānis listens; the lamp of the train goes out when the generator stops"""
    fr = art('forbg', _forest).copy(); glow = np.zeros_like(fr); on = 1.0 if t < T_OFF else max(0, 1 - (t - T_OFF) / .5); on *= 1 if t < T_OFF - 1.2 else (.55 + .45 * math.sin(t * 40)); gy = int(H * (.74 if not V else .60)); x, s = W * (.70 if not V else .62), 1.0 if not V else .80
    for q in range(3): pg(fr, [(-150, 0), (150, 0), (150, -96), (-150, -96)], mul((58, 70, 60), .62), x + (q - 1) * 316 * s, gy - 16, s); [ci(fr, d, 0, 15, (16, 18, 20), x + (q - 1) * 316 * s, gy - 16, s) for d in (-104, -66, 66, 104)]
    for q in (-1, 0, 1): lx = x + q * 316 * s; cv2.circle(fr, (int(lx), int(gy - 128 * s)), 8, mul((255, 214, 130), .12 + .88 * on), -1, cv2.LINE_AA); cv2.circle(glow, (int(lx), int(gy - 120 * s)), int(78 * s), mul((170, 116, 46), on), -1)
    fr2 = art('forfr', _forest_front); a = fr2[..., 3:4].astype(np.float32) / 255; fr = (fr * (1 - a) + fr2[..., :3] * a).astype(np.uint8)
    for k in range(3): mx = W * (.36 + .10 * k) if not V else W * (.50 + .16 * k); my = gy + (100 + 30 * k) * s; li(fr, (0, 0), (0, -150), (120, 128, 136), 7, mx, my, s); cv2.ellipse(fr, (int(mx), int(my - 160 * s)), (int(24 * s), int(34 * s)), 0, 0, 360, (62, 70, 80), -1, cv2.LINE_AA); cv2.circle(fr, (int(mx), int(my - 160 * s)), 5, mul((90, 230, 140), .4 + .6 * (int(t * 2 + k) % 2)), -1, cv2.LINE_AA)
    by = H * (1.02 if not V else .70); bust(fr, 'janis', W * (.17 if not V else .20), by, 620 if not V else 500, 1, .80)
    if V: fr[int(by):] = (fr[int(by):] * .8).astype(np.uint8); cv2.rectangle(fr, (0, int(by) - 26), (int(W * .56), int(by) + 8), (74, 66, 58), -1)
    wx, wy, ww = (int(W * .40), int(H * .22), int(W * .54)) if not V else (70, 572, W - 140); rect(fr, wx, wy - 62, wx + ww, wy + 62, (6, 12, 14), .72); xs = np.linspace(0, 1, 260); tt = t - (1 - xs) * 3.2; am = np.where(tt < T_OFF, 1.0, np.maximum(0, 1 - (tt - T_OFF) / .35)); yy = wy + 40 * am * np.sin(tt * 34) * (.75 + .25 * np.sin(tt * 5.1)) + 2 * np.sin(tt * 90 + xs * 40)
    cv2.polylines(fr, [np.stack([wx + xs * ww, yy], 1).astype(np.int32)], False, (110, 240, 160) if t < T_OFF + .4 else (255, 90, 70), 4, cv2.LINE_AA); blit(fr, text_spr('GENERATOR' if t < T_OFF + .4 else 'NO SOUND', 'mono', 24, (110, 240, 160) if t < T_OFF + .4 else (255, 90, 70), 500), wx + 16, wy - 56, 1); return _push(fin(fr, glow), push, .6)


def _pines(im, r, y, n, h0, c, mask=None):
    for _ in range(n):
        x = W * r.random(); h = h0 * (.75 + .5 * r.random()); w = h * .20
        for q in range(4): a, b = y - h * (.12 + .22 * q), y - h * (.12 + .22 * q) - h * .34; T_ = np.array([(x - w * (1 - .2 * q), a), (x + w * (1 - .2 * q), a), (x, b)]).astype(np.int32); cv2.fillPoly(im, [T_], mul(c, .85 + .06 * q), cv2.LINE_AA); mask is not None and cv2.fillPoly(mask, [T_], 255, cv2.LINE_AA)


def _forest():
    im = grad(H, W, (8, 14, 28), (40, 56, 72)); r = np.random.default_rng(22); gy = int(H * (.74 if not V else .60)); [im.__setitem__((int(gy * .6 * r.random()), int(W * r.random())), int(60 + 130 * r.random())) for _ in range(200)]; _pines(im, r, gy - 30, 60, H * .30, (22, 38, 42)); _pines(im, r, gy - 10, 44, H * .34, (16, 30, 32)); cv2.rectangle(im, (0, gy - 14), (W, H), (18, 28, 26), -1); return im


def _forest_front():
    im = np.zeros((H, W, 3), np.uint8); m = np.zeros((H, W), np.uint8); r = np.random.default_rng(5); gy = int(H * (.74 if not V else .60))
    for x, h in ((.44, .50), (.535, .44), (.66, .56), (.80, .47), (.91, .55), (.985, .5)) if not V else ((.40, .30), (.56, .27), (.74, .33), (.92, .30)):
        X = W * x; w = H * h * .16; cv2.rectangle(im, (int(X - 7), int(gy - 40)), (int(X + 7), int(gy + 50)), (20, 18, 18), -1); cv2.rectangle(m, (int(X - 7), int(gy - 40)), (int(X + 7), int(gy + 50)), 255, -1)
        for q in range(5): a = gy - 60 - H * h * .16 * q; T_ = np.array([(X - w * (1 - .17 * q), a), (X + w * (1 - .17 * q), a), (X, a - H * h * .26)]).astype(np.int32); cv2.fillPoly(im, [T_], (9, 18, 20), cv2.LINE_AA); cv2.fillPoly(m, [T_], 255, cv2.LINE_AA)
    fy = int(gy + 70); im[fy:] = (12, 20, 20); m[fy:] = 255
    for x in range(0, W, 64): cv2.line(im, (x, fy - 70), (x, fy + 10), (70, 78, 84), 5); cv2.line(m, (x, fy - 70), (x, fy + 10), 255, 5)
    for q in range(4): cv2.line(im, (0, fy - 64 + 20 * q), (W, fy - 64 + 20 * q), (70, 78, 84), 2); cv2.line(m, (0, fy - 64 + 20 * q), (W, fy - 64 + 20 * q), 255, 2)
    return np.dstack([im, m])


# ---- small stories in front of the tower
def redsq(t, kind, push=0.0, T_A=0.0):
    """ambulance = the night of 19 June, morning = silent bells, 1917 = the shell, dawn = the general walks in"""
    u, cx, gy = TV_H
    if kind == 'ambulance':
        fr, glow = tower(t, 3 + 40 / 60); X = cx * W; q = max(0, t - T_A); x = X + 40 * u - (20 + 46 * q) * (1.6 if not V else 1.0); y = gy + 60 * u; s = 1.35 * u * 1.3; pg(fr, [(-150, -20), (96, -20), (96, -140), (-150, -140)], (226, 230, 234), x, y, s, -1); pg(fr, [(96, -20), (150, -20), (146, -74), (116, -124), (96, -130)], (214, 219, 224), x, y, s, -1); pg(fr, [(104, -76), (138, -76), (114, -118), (104, -120)], (60, 80, 100), x, y, s, -1); pg(fr, [(-150, -64), (96, -64), (96, -50), (-150, -50)], (190, 40, 40), x, y, s, -1); pg(fr, [(-46, -122), (-28, -122), (-28, -76), (-46, -76)], (190, 40, 40), x, y, s, -1); pg(fr, [(-60, -108), (-14, -108), (-14, -90), (-60, -90)], (190, 40, 40), x, y, s, -1); pg(fr, [(-20, -140), (30, -140), (26, -156), (-16, -156)], (44, 58, 96), x, y, s, -1); [ci(fr, d, -20, 24, (18, 20, 24), x, y, s, -1) for d in (-96, 98)]; [ci(fr, d, -20, 10, (130, 136, 142), x, y, s, -1) for d in (-96, 98)]; pg(glow, [(150, -56), (520, -100), (520, 20)], (66, 60, 42), x, y, s, -1)
        for d in (-130, 130): soldier(fr, X + d * u, gy + 8, 1.0 * u, (52, 56, 70), -1 if d > 0 else 1, False)
    elif kind == 'morning':
        fr, glow = tower(t, 9.02, sky='day', lit=1.0); glow[:] = 0; X = cx * W; rng = np.random.default_rng(17); n = 13 if not V else 9
        for i in range(n): c = [(90, 110, 150), (160, 92, 80), (110, 140, 110), (180, 160, 120), (120, 96, 130)][i % 5]; k = (i + .5) / n; st = i % 3; x = W * (k * .96 + .02) + (26 * math.sin(t * .3 + i) if st else 0); d = 1 if x < X else -1; stander(fr, x, gy + (50 + 90 * ((i * 37 % 10) / 10)) * u, (1.0 + .4 * ((i * 37 % 10) / 10)) * u * 1.05, c, d, [(60, 44, 38), (150, 120, 80), (40, 34, 36)][i % 3], (50, 56, 72))
        fr = (fr * .86).astype(np.uint8)
    elif kind == '1917':
        k = t - T_A; fr, glow = tower(t, 11 + (30 + min(8, 2 * max(0, 5 + min(k, 0)))) / 60, sky='old', lit=1.0); X, Y = cx * W, gy - 776 * u; r = np.random.default_rng(6)
        for i in range(12): soldier(fr, W * (.02 + .028 * i) if i < 7 else W * (.90 + .025 * (i - 7)), gy + (20 + 22 * (i % 4)) * u, 1.0 * u, (96, 86, 70), 1 if i < 7 else -1)
        if 0 < k < 5: e = math.exp(-k * 1.8); cv2.circle(glow, (int(X), int(Y)), int((70 + 200 * ease(k * 2)) * u), mul((255, 180, 90), e), -1); [cv2.circle(fr, (int(X + (r.random() - .5) * 700 * u * min(k, 1.5)), int(Y + (-160 * r.random() * k + 230 * k * k) * u)), 5, (90, 70, 56), -1, cv2.LINE_AA) for i in range(26)]
        if k > 0: cv2.line(fr, (int(X - 60 * u), int(Y - 40 * u)), (int(X + 20 * u), int(Y + 10 * u)), (40, 36, 32), 4, cv2.LINE_AA); cv2.line(fr, (int(X + 20 * u), int(Y + 10 * u)), (int(X + 66 * u), int(Y + 52 * u)), (40, 36, 32), 4, cv2.LINE_AA)
    else:
        fr, glow = tower(t, 3 + 31 / 60, sky='dawn', lit=0.0); X = cx * W; r = np.random.default_rng(3); [tank(fr, X + d * u, gy + 40 * u, 1.5 * u, 1 if d < 0 else -1) for d in (-640, 610)]; [soldier(fr, X + d * u, gy + 14, .98 * u, (84, 96, 66), 1 if d < 0 else -1, False) for d in (-330, -270, -210, -150, 150, 210, 270, 330)]; q = min(1, max(0, (t - T_A) / 6)); stander(fr, X - 20 * u, gy + (150 * (1 - q)) * u, (1.95 - .75 * q) * u, (84, 96, 66), 1, (120, 116, 112), (60, 70, 50), cap=(70, 80, 56)); fr = (fr * .92).astype(np.uint8)
        sm = np.zeros((H // 4, W // 4), np.float32); [cv2.circle(sm, (int((X + (30 * i + 26 * math.sin(t * .3 + i)) * u) / 4), int((gy - (800 + 60 * i) * u) / 4)), int((50 + 22 * i) * u / 4), 1.0, -1) for i in range(8)]; sm = cv2.resize(cv2.GaussianBlur(sm, (0, 0), 14), (W, H))[..., None] * .5; fr = (fr * (1 - sm) + np.array([70, 62, 66], np.float32) * sm).astype(np.uint8)
    return _push(fin(fr, glow), push, .5)
