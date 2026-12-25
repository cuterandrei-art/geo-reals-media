# ================================================================== drawn scenes of episode 17: the ice cream truck, the village, the platform, the drinking enemies, the depot, the barn, the party, box number four, the steppe of 1954, the camp, the cellar, the crane, the grey morning
PINK, SUNF, HAN = (240, 130, 160), (236, 180, 50), dict(col=(74, 92, 82), hair=(176, 140, 88), legs=(58, 72, 64))
CAMO = ((92, 104, 72), (78, 96, 104), (110, 102, 78), (70, 92, 74), (98, 96, 90))


def _stars(im, gy, n=240, seed=31, k=1.0):
    r = np.random.default_rng(seed); [im.__setitem__((int(gy * .9 * r.random()), int(W * r.random())), int((60 + 130 * r.random()) * k)) for _ in range(n)]; return im


def note(fr, x, y, s, c, kind=0, a=1.0):
    if a < .08: return
    c = mul(c, a); w = max(2, int(6 * s)); cv2.ellipse(fr, (int(x), int(y)), (int(15 * s), int(11 * s)), -20, 0, 360, c, -1, cv2.LINE_AA); cv2.line(fr, (int(x + 13 * s), int(y - 3 * s)), (int(x + 13 * s), int(y - 58 * s)), c, w, cv2.LINE_AA)
    if kind: cv2.ellipse(fr, (int(x + 48 * s), int(y - 8 * s)), (int(15 * s), int(11 * s)), -20, 0, 360, c, -1, cv2.LINE_AA); cv2.line(fr, (int(x + 61 * s), int(y - 11 * s)), (int(x + 61 * s), int(y - 66 * s)), c, w, cv2.LINE_AA); cv2.line(fr, (int(x + 13 * s), int(y - 57 * s)), (int(x + 61 * s), int(y - 65 * s)), c, w * 2, cv2.LINE_AA)
    else: cv2.line(fr, (int(x + 13 * s), int(y - 57 * s)), (int(x + 32 * s), int(y - 36 * s)), c, w, cv2.LINE_AA)


def notes(fr, glow, x, y, s, t, k=1.0, d=-1, c=(255, 214, 120), n=6, wob=0.0):
    """the song: notes fly out of the loudspeaker and stay behind"""
    if k <= 0: return
    for i in range(n):
        u = (t * .34 + i / n) % 1; px = x + d * u * 430 * s; py = y - 150 * s * math.sin(u * 1.9) - 26 * s * math.sin(u * 9 + i) + wob * 40 * s * math.sin(i * 2.3 + t); a = min(1, u * 6) * (1 - u) ** .7 * k; note(fr, px, py, s * (.62 + .5 * u), c, i % 2, min(1, a * 1.5)); cv2.circle(glow, (int(px), int(py - 20 * s)), int(34 * s), mul(c, .30 * a), -1)


def ntruck(fr, glow, x, y, s, d=1, lamps=0.0, back=0.0, hatch=1.0, dirt=0.0):
    """Nelu's truck: ice cream on the side, a window with a striped roof, a loudspeaker"""
    icetruck(fr, glow, x, y, s, d, lamps, sign=True, back=back); q = -20; pg(fr, [(q - 40, -130), (q + 90, -130), (q + 90, -226), (q - 40, -226)], (70, 60, 58) if lamps <= 0 else (255, 220, 150), x, y, s, d)
    for i in range(6): pg(fr, [(q - 48 + 24.5 * i, -230), (q - 48 + 24.5 * (i + 1), -230), (q - 56 + 27 * (i + 1), -196), (q - 56 + 27 * i, -196)], PINK if i % 2 else (246, 244, 240), x, y, s, d)
    pg(fr, [(-60, -280), (-40, -280), (-40, -300), (-60, -300)], (80, 84, 90), x, y, s, d); pg(fr, [(-62, -304), (-38, -318), (-38, -284)], (150, 156, 164), x, y, s, d); pg(fr, [(-62, -302), (-104, -334), (-104, -268), (-62, -298)], (190, 196, 204), x, y, s, d)


def runner(fr, x, y, s, c, ph, d=1, pack=True):
    a, b = math.sin(ph), math.cos(ph); y = y - 10 * s * abs(a); k = mul(c, .72)
    for q, h in ((a, k), (-a, mul(c, .55))): kx, ky = 34 * q + 8, -62; li(fr, (0, -112), (kx, ky), h, 21, x, y, s, d); li(fr, (kx, ky), (kx - 26 - 20 * max(0, -q) + 14 * q, -4 - 26 * max(0, -q)), h, 17, x, y, s, d)
    pg(fr, [(-20, -106), (-8, -208), (4, -232), (36, -226), (44, -200), (24, -104)], c, x, y, s, d); pack and pg(fr, [(-44, -130), (-12, -126), (0, -214), (-34, -214)], mul(c, .62), x, y, s, d)
    li(fr, (22, -212), (22 - 34 * a, -168), mul(c, .84), 16, x, y, s, d); li(fr, (22 - 34 * a, -168), (54 - 34 * a, -160 - 10 * b), mul(c, .84), 13, x, y, s, d); ci(fr, 34, -256, 24, SKIN, x, y, s, d); pg(fr, [(4, -254), (8, -284), (34, -294), (62, -278), (64, -260)], mul(c, .78), x, y, s, d)


def _sunfl(fr, x, y, s, k=1.0, bend=0.0):
    li(fr, (0, 0), (bend, -170), mul((62, 104, 54), k), 9, x, y, s); [pg(fr, [(0, -70 - 34 * j), (dd * 52, -92 - 34 * j), (dd * 20, -60 - 34 * j)], mul((66, 116, 58), k), x, y, s) for j, dd in enumerate((1, -1))]; [pg(fr, [(bend + 24 * math.cos(q), -178 + 24 * math.sin(q)), (bend + 46 * math.cos(q + .2), -178 + 46 * math.sin(q + .2)), (bend + 24 * math.cos(q + .5), -178 + 24 * math.sin(q + .5))], mul(SUNF, k), x, y, s) for q in np.arange(0, 6.2, .45)]; ci(fr, bend, -178, 27, mul((84, 54, 34), k), x, y, s)


def _strip(day):
    """two layers for the parallax: low hills with a village light, and sunflowers"""
    o = []; w = 2600; r = np.random.default_rng(17)
    h = int(H * .16); im = np.zeros((h, w, 4), np.uint8); p = [(x, int(h * (.45 + .18 * math.sin(x / w * math.tau * 2) + .12 * math.sin(x / w * math.tau * 5 + 1)))) for x in range(0, w + 1, 20)]; cv2.fillPoly(im, [np.array(p + [(w, h), (0, h)])], (*((20, 34, 42) if not day else (120, 146, 96)), 255), cv2.LINE_AA)
    for _ in range(13): x = int(r.random() * w); cv2.circle(im, (x, int(h * .8)), 3, (250, 210, 130, 255), -1) if not day else None
    o.append((im, .12)); h = int(230 * (1.0 if not V else 1.1)); im = np.zeros((h, w, 3), np.uint8)
    for i in range(76):
        x_, z_, b_ = w * i / 76 + 12 * r.random(), (.86 + .30 * r.random()) * (1.0 if not V else 1.1), 8 * r.random(); [_sunfl(im, x_ + q, h + 6, z_, .54 if not day else 1.0, b_) for q in ((0, -w, w) if i < 3 or i > 72 else (0,))]
    m = (im.max(2) > 0).astype(np.uint8) * 255; o.append((np.dstack([im, m]), .72)); return o


def _roll(fr, im, off, ybase):
    o = int(off) % im.shape[1]; w = np.take(im, (np.arange(W) + o) % im.shape[1], axis=1); y0 = int(ybase - im.shape[0]); a = w[..., 3:4].astype(np.float32) / 255; b = fr[y0:y0 + im.shape[0]]; fr[y0:y0 + im.shape[0]] = (b * (1 - a) + w[..., :3][:b.shape[0]] * a).astype(np.uint8)


def run17(t, kind='many', push=0.0, music=1.0, T=0.0):
    """the field at night: many = soldiers run after the truck; alone = the truck goes back; load = the last soldiers climb in"""
    gy = gyo(.80, .635); sky = art('rsky', lambda: _stars(grad(H, W, (7, 12, 30), (44, 52, 84)), gyo(.80, .635))); fr = sky.copy(); glow = np.zeros_like(fr); d = -1 if kind == 'alone' else 1; sp = 0 if kind == 'load' else 420; s = 1.06 if not V else .92; hills, sun = art('rst', lambda: _strip(False)); _roll(fr, hills[0], t * sp * hills[1] * d + 500, gy + 6); _roll(fr, sun[0], t * sp * sun[1] * d, gy + 16); cv2.rectangle(fr, (0, gy), (W, H), (24, 26, 28), -1); cv2.rectangle(fr, (0, gy + 8), (W, gy + int(150 * s)), (46, 44, 44), -1)
    for x in np.arange(-200 - (t * sp * d) % 260, W + 200, 260): cv2.ellipse(fr, (int(x), int(gy + 84 * s)), (60, 5), 0, 0, 360, (60, 57, 54), -1)
    tx = W * (.70 if not V else .66) if kind == 'many' else W * (.52 if not V else .50); ty = gy + 92 * s; b = 4 * math.sin(t * 17) * (sp > 0)
    if kind == 'many':
        n = 19 if not V else 12; r = np.random.default_rng(4)
        for row, (yy, k, z) in enumerate(((gy + 44 * s, .62, .72), (gy + 86 * s, .80, .84), (gy + 142 * s, 1.0, 1.0))):
            for i in range(n):
                x = tx - (330 + 40 * row) * s - i * (112 if row else 92) * s - 30 * r.random(); x += 16 * math.sin(t * .8 + i + row)
                if x > -120: runner(fr, x, yy, s * z, mul(CAMO[(i * 2 + row) % 5], .55 + .35 * k), t * 9.5 + i * 1.7 + row, 1)
    if kind == 'load':
        for i in range(6): x = tx - (330 + 78 * i) * s + ease((t - T) / 3.0) * 60 * s; stander(fr, x, gy + (96 + 10 * (i % 2)) * s, .92 * s, CAMO[i % 5], 1, (60, 44, 38), mul(CAMO[i % 5], .7), arm=(60, -170) if i == 0 else None, cap=mul(CAMO[i % 5], .7))
        tank(fr, tx + 620 * s if not V else tx + 480 * s, gy + 60 * s, 1.3 * s, -1, (52, 62, 58))
    ntruck(fr, glow, tx, ty + b, s * 1.12, d, .5 if kind != 'many' else .35, back=1.0 if kind == 'load' else 0); notes(fr, glow, tx - 100 * s * d, ty - 360 * s, s * 1.15, t, music, -d, n=7 if not V else 6); return _push(fin(fr, glow, 9), push, .6)


def nelu(fr, x, y, s, d=1, arm=None): stander(fr, x, y, s, (238, 238, 236), d, (190, 190, 194), (70, 80, 104), arm=arm, cap=(240, 130, 160)); pg(fr, [(8, -252), (32, -252), (30, -244), (10, -244)], (190, 190, 194), x, y, s, d)


def cone(fr, x, y, s, c): pg(fr, [(-11, 0), (11, 0), (0, 36)], (226, 170, 96), x, y, s); ci(fr, 0, -8, 15, c, x, y, s)


def _village():
    im = grad(H, W, (106, 160, 206), (240, 214, 170)); gy = gyo(.80, .635); r = np.random.default_rng(12); p = [(x, int(gy - H * (.12 + .04 * math.sin(x * .004) + .02 * math.sin(x * .011)))) for x in range(0, W + 20, 20)]; cv2.fillPoly(im, [np.array(p + [(W, H), (0, H)])], (142, 168, 104), cv2.LINE_AA); s = 1.0 if not V else .9
    for i, x in enumerate(np.linspace(.08, .95, 5 if not V else 3) * W):
        c = ((90, 170, 190), (236, 226, 200), (120, 150, 210), (232, 200, 150), (150, 190, 160))[i % 5]; pg(im, [(-130, 0), (130, 0), (130, -150), (-130, -150)], c, x, gy, s); pg(im, [(-154, -146), (154, -146), (96, -236), (-96, -236)], (150, 74, 56), x, gy, s); [(pg(im, [(q - 26, -46), (q + 26, -46), (q + 26, -112), (q - 26, -112)], (246, 246, 244), x, gy, s), pg(im, [(q - 19, -52), (q + 19, -52), (q + 19, -106), (q - 19, -106)], (74, 98, 120), x, gy, s)) for q in (-72, 72)]; pg(im, [(-22, 0), (22, 0), (22, -98), (-22, -98)], (110, 74, 50), x, gy, s)
    for x in np.arange(0, W, 52): pg(im, [(0, 0), (30, 0), (30, -60), (15, -76), (0, -60)], (70, 120, 160), x, gy + 16, .9 * s)
    cv2.rectangle(im, (0, gy + 14), (W, H), (178, 160, 130), -1); return im


def village(t, kind='sell', push=0.0, T=0.0):
    """day: Nelu sells ice cream; police = the back door is open and every policeman gets one"""
    fr = art('vil', _village).copy(); glow = np.zeros_like(fr); gy = gyo(.80, .635); s = 1.22 if not V else .98; X = W * (.50 if not V else .52); y = gy + 110 * s
    ntruck(fr, glow, X, y, 1.12 * s, 1, 0, back=1.0 if kind == 'police' else 0)
    if kind == 'sell':
        nelu(fr, X + 24 * s, y + 6 * s, 1.0 * s, -1, arm=(64, -196)); cone(fr, X + (24 - 72) * s, y - 208 * s, s, (250, 240, 214)); C = ((224, 96, 70), (80, 130, 190), (236, 190, 70), (120, 170, 110), (180, 110, 170))
        for i in range(5 if not V else 3): stander(fr, X - (190 + 92 * i) * s, y + (22 + 8 * (i % 2)) * s - 14 * s * abs(math.sin(t * 5 + i * 1.3)), (.62 + .05 * (i % 3)) * s, C[i], 1, ((110, 74, 46), (50, 38, 34), (170, 130, 80))[i % 3], (70, 80, 110), arm=(46, -270 + 20 * math.sin(t * 5 + i)))
    else:
        for i in range(4 if not V else 3):
            x = X + ((-470, -640, 420, 590)[i] if not V else (-380, 360, 470)[i]) * s; d = 1 if x < X else -1; k = fade_in(t, T + .55 * i, .3); stander(fr, x, y + (24 + 10 * (i % 2)) * s, 1.04 * s, (40, 62, 112), d, (50, 38, 34), (28, 36, 62), arm=(56, -206) if k > 0 else None, cap=(30, 44, 84)); k > 0 and cone(fr, x + 58 * s * d, y - (196 - 10 * (i % 2)) * s, 1.0 * s, ((250, 240, 214), (110, 66, 46), (214, 50, 70), (250, 240, 214))[i])
        nelu(fr, X - 250 * s, y + 34 * s, 1.04 * s, -1 if (t - T) % 1.6 < .8 else 1, arm=(60, -190)); [cone(fr, X - (262 + 17 * q) * 1.12 * s, y - (120 + 46 * (q % 3)) * s, .7 * s, ((250, 240, 214), (110, 66, 46), (214, 50, 70))[q % 3]) for q in range(4)]
    not V and notes(fr, glow, X - 112 * s, y - 360 * s, s, t, 1.0 if kind == 'sell' else 0, -1, (230, 80, 120), 5); return _push(fr if kind != 'sell' else fr, push, .55)


def _icecar(sc, t):
    """the picture of the general: Nelu's truck in a village, with a red ring"""
    h, w = sc.shape[:2]; v = art('icv%d%d' % (h, w), lambda: _icepic(h, w)); sc[:] = v; cv2.ellipse(sc, (int(w * .5), int(h * .55)), (int(w * .37), int(h * .33)), 0, 0, 360 * min(1, .2 + (t % 6) * .8), (235, 60, 48), 9, cv2.LINE_AA)


def _icepic(h, w):
    v = village(0.0, 'sell'); X, Y = W * (.50 if not V else .52), gyo(.80, .635) - 40; hh = 330 if not V else 300; ww = hh * w / h; q = v[int(max(0, Y - hh)):int(Y + hh), int(max(0, X - ww)):int(min(W, X + ww))]; q = cv2.resize(q, (w, h), interpolation=cv2.INTER_AREA); g = q.mean(2, keepdims=True); q = (q * .5 + g * .45).clip(0, 255).astype(np.uint8); q[::4] = (q[::4] * .84).astype(np.uint8); return q


def _sea(fr, y0, t, c0, c1, k=1.0, seed=3):
    fr[y0:] = grad(H - y0, W, c0, c1); r = np.random.default_rng(seed)
    for _ in range(150): u = r.random() ** 1.6; y = y0 + 6 + (H - y0) * u; x = (W * r.random() + t * 26 * (.4 + u)) % (W + 200) - 100; w = 14 + 90 * u * r.random(); cv2.line(fr, (int(x), int(y)), (int(x + w), int(y)), mul(c0, 1.35 * k), 2, cv2.LINE_AA)


def platform(t, T, push=0.0):
    """a gas platform at night: the lights go out, one after the other"""
    y0 = gyo(.72, .60); fr = _stars(grad(H, W, (8, 14, 32), (46, 58, 86)), y0, 200, 6); glow = np.zeros_like(fr); _sea(fr, y0, t, (24, 40, 62), (8, 16, 30)); s = 1.25 if not V else .92; X = W * .52; c = (70, 78, 88); y = y0 + 40 * s
    for q in (-230, -80, 80, 230): li(fr, (q, 0), (q, -210), c, 20, X, y, s)
    for a, b in ((-230, -80), (80, 230)): li(fr, (a, -10), (b, -200), mul(c, .8), 9, X, y, s); li(fr, (b, -10), (a, -200), mul(c, .8), 9, X, y, s)
    pg(fr, [(-290, -200), (290, -200), (290, -246), (-290, -246)], (196, 150, 50), X, y, s); pg(fr, [(-250, -246), (-60, -246), (-60, -350), (-250, -350)], mul(c, 1.3), X, y, s); pg(fr, [(-20, -246), (120, -246), (120, -310), (-20, -310)], mul(c, 1.1), X, y, s); [li(fr, (q, -246), (190, -560), mul(c, 1.2), 9, X, y, s) for q in (150, 230)]; [li(fr, (150 + 40 * j / 5 * .98, -246 - 63 * j), (230 - 40 * j / 5 * .98, -246 - 63 * j), mul(c, 1.2), 5, X, y, s) for j in range(5)]; li(fr, (-250, -330), (-420, -470), mul(c, 1.1), 12, X, y, s)
    L = [(-230 + 34 * i, -320) for i in range(5)] + [(-230 + 34 * i, -284) for i in range(5)] + [(-270 + 60 * i, -222) for i in range(10)] + [(0 + 34 * i, -280) for i in range(4)] + [(190, -400), (190, -480), (190, -560)]
    for i, (a, b) in enumerate(L):
        on = 1 - fade_in(t, T + .10 * i, .12)
        if on > .05: x_, y_ = X + a * s, y + b * s; cv2.circle(fr, (int(x_), int(y_)), int(7 * s), mul((255, 226, 160), on), -1, cv2.LINE_AA); cv2.circle(glow, (int(x_), int(y_)), int(26 * s), mul((170, 130, 70), on), -1)
    f = 1 - fade_in(t, T + 1.2, .8); fx, fy = X - 420 * s, y - 470 * s
    if f > .03: h = (90 + 14 * math.sin(t * 11)) * f; pg(fr, [(-16 * f, 0), (16 * f, 0), (20 * f, -h * .5), (6 * math.sin(t * 7), -h), (-20 * f, -h * .45)], (255, 170, 60), fx, fy, s); cv2.circle(glow, (int(fx), int(fy - 40 * s)), int(100 * s * f) + 1, mul((220, 120, 40), f), -1)
    return _push(fin(fr, glow, 9), push, .5)


def bottle(fr, x, y, s, c=(60, 110, 70)): pg(fr, [(-9, 0), (9, 0), (9, -34), (4, -46), (4, -60), (-4, -60), (-4, -46), (-9, -34)], c, x, y, s); pg(fr, [(-9, -10), (9, -10), (9, -26), (-9, -26)], (232, 224, 200), x, y, s)


def party92(t, n, push=0.0):
    """n = 0: by day they shoot; n = 1: at night they drink together"""
    gy = gyo(.80, .635); d_, n_ = art('p92d', lambda: grad(H, W, (150, 176, 190), (222, 206, 172))), art('p92n', lambda: _stars(grad(H, W, (8, 12, 28), (40, 42, 66)), gyo(.80, .635))); fr = cv2.addWeighted(d_, 1 - n, n_, n, 0); glow = np.zeros_like(fr); s = 1.15 if not V else .86; X = W * .5; k = 1 - .55 * n
    p = [(x, int(gy - H * (.06 + .025 * math.sin(x * .006)))) for x in range(0, W + 20, 20)]; cv2.fillPoly(fr, [np.array(p + [(W, H), (0, H)])], mul((110, 130, 88), k), cv2.LINE_AA); cv2.rectangle(fr, (0, gy), (W, H), mul((132, 118, 88), k), -1); m1, m2 = (86, 104, 74), (124, 104, 74)
    if n < .5:
        for q, c in ((-1, m1), (1, m2)):
            bx = X + q * (560 if not V else 400) * s
            for j in range(3): [cv2.ellipse(fr, (int(bx + (i - (2 - j / 2)) * 62 * s), int(gy + 40 * s - 34 * s * j)), (int(36 * s), int(19 * s)), 0, 0, 360, mul((176, 160, 122), .9 + .05 * ((i + j) % 3)), -1, cv2.LINE_AA) for i in range(5 - j)]
            for i in range(2): xx = bx + q * (70 + 110 * i) * s; soldier(fr, xx, gy + 70 * s, 1.0 * s, c, -q)
            for i in range(3):
                u = (t * 1.5 + i * .37 + (q > 0) * .2) % 1; a = bx - q * 40 * s; e = X + q * 60 * s; xx = a + (X * 2 - bx + q * 60 * s - a) * u; yy = gy - (142 + 14 * i) * s - 26 * s * math.sin(u * math.pi); li(fr, (0, 0), (-q * 64, 0), (255, 232, 150), 5, xx, yy, s); cv2.circle(glow, (int(xx), int(yy)), int(24 * s), (120, 90, 40), -1)
    else:
        a = (n - .5) * 2; fx, fy = X, gy + 60 * s; fr = light(fr, fx, fy - 80 * s, 700 * s, 330 * s, (120, 74, 30), .8 * a); glow = np.zeros_like(fr); S_ = ((-330, m1, 1), (-210, m2, 1), (-430, m2, 1), (215, m1, -1), (335, m2, -1), (440, m1, -1)) if not V else ((-300, m1, 1), (-180, m2, 1), (190, m1, -1), (310, m2, -1))
        for i, (q, c, d) in enumerate(S_): lift = max(0, math.sin(t * 1.6 + i * 1.1)); ax, ay = 62, -170 - 50 * lift; yy = gy + (62 + 12 * (i % 2)) * s; stander(fr, X + q * s, yy, 1.02 * s, c, d, (60, 44, 38), mul(c, .75), arm=(ax, ay)); bottle(fr, X + (q + d * ax) * s, yy + (ay + 26) * 1.02 * s, 1.05 * s, (60, 110, 70) if i % 2 else (150, 90, 50))
        [li(fr, (-60 + 20 * j, 6), (50 - 26 * j, -16), (84, 54, 36), 14, fx, fy, s) for j in range(3)]; h = 1 + .12 * math.sin(t * 9); [pg(fr, [(-44 * z, -8), (44 * z, -8), (22 * z, -70 * z * h), (4 * math.sin(t * 6), -130 * z * h), (-26 * z, -64 * z * h)], c, fx, fy, s) for z, c in ((1.0, (232, 104, 40)), (.66, (250, 170, 60)), (.36, (255, 236, 170)))]; cv2.circle(glow, (int(fx), int(fy - 60 * s)), int(90 * s), (110, 56, 20), -1)
    return _push(fin(fr, glow, 9), push, .6)


def _depot():
    im = np.zeros((H, W, 3), np.uint8); im[:] = (62, 60, 56); gy = gyo(.80, .635); [cv2.line(im, (x, 0), (x, gy), (50, 48, 46), 6) for x in range(30, W, 90)]; s = 1.0 if not V else .86; r = np.random.default_rng(22); n = 13 if not V else 9
    for j in range(6 if not V else 7):
        for i in range(n):
            if i in (n // 2 - 1, n // 2, n // 2 + 1) and j > (0 if not V else 1): continue
            x = W * (i + .5) / n + 6 * (r.random() - .5); y = gy - 66 * s * j; w = W / n * .47; c = mul((104, 112, 76), .62 + .3 * r.random()); cv2.rectangle(im, (int(x - w), int(y - 60 * s)), (int(x + w), int(y)), c, -1); cv2.rectangle(im, (int(x - w), int(y - 60 * s)), (int(x + w), int(y)), mul(c, .6), 4); [cv2.line(im, (int(x + q * w * .6), int(y - 60 * s)), (int(x + q * w * .6), int(y)), mul(c, .72), 7) for q in (-1, 1)]; (i + j) % 3 == 0 and cv2.rectangle(im, (int(x - w * .35), int(y - 40 * s)), (int(x + w * .35), int(y - 20 * s)), mul((210, 200, 170), .7), -1)
    cv2.rectangle(im, (0, gy), (W, H), (74, 70, 66), -1); return im


def depot(t, T=None, push=0.0):
    """old crates to the ceiling; T = somebody tries one shell: click"""
    fr = art('dep', _depot).copy(); glow = np.zeros_like(fr); gy = gyo(.80, .635); s = 1.2 if not V else 1.0; X = W * .5; sw = 30 * math.sin(t * .8); lx, ly = X + sw, H * (.17 if not V else .30); cv2.line(fr, (int(X), 0), (int(lx), int(ly)), (24, 24, 26), 5); cv2.circle(fr, (int(lx), int(ly)), 16, (255, 236, 190), -1, cv2.LINE_AA); cv2.circle(glow, (int(lx), int(ly)), 90, (120, 90, 50), -1)
    if T is None:
        for i, q in enumerate((-150, 150)): stander(fr, X + q * s, gy + 120 * s, 1.1 * s, (58, 86, 130) if i == 0 else (120, 92, 60), 1 - 2 * i, (60, 44, 38), (44, 52, 78), arm=(58, -176))
        pg(fr, [(-40, 0), (40, 0), (40, -56), (-40, -56)], (240, 236, 222), X, gy - 60 * s, s); [li(fr, (-28, -44 + 13 * j), (24 - 8 * (j % 2), -44 + 13 * j), (90, 90, 96), 4, X, gy - 60 * s, s) for j in range(3)]
    else:
        k = fade_in(t, T, .15); sh = 5 * math.exp(-max(0, t - T) * 5) * math.sin(t * 60) * (t > T); [soldier(fr, X + q * s, gy + (118 + 10 * (i % 2)) * s, 1.05 * s, (104, 112, 76), 1 if q < 0 else -1, aim=False) for i, q in enumerate((-420, -290, 290, 420) if not V else (-300, 290))]; pg(fr, [(-170, 0), (170, 0), (170, -70), (-170, -70)], (112, 104, 70), X, gy + 120 * s, s); pg(fr, [(-170, -70), (170, -70), (150, -84), (-150, -84)], (84, 78, 54), X, gy + 120 * s, s); pg(fr, [(-120, 0), (60, 0), (120, -17), (60, -36), (-120, -36)], (150, 122, 66), X + sh, gy + 28 * s, s); pg(fr, [(60, 0), (120, -17), (60, -36)], (120, 60, 46), X + sh, gy + 28 * s, s); [ci(fr, -110 + 230 * u, -30 * v, 5, (120, 82, 48), X + sh, gy + 28 * s, s) for u, v in ((.1, .3), (.3, .8), (.42, .2), (.6, .6))]
        if k > 0: u = min(1, (t - T) / 2.2); [cv2.circle(fr, (int(X + (150 + 34 * j) * s + 40 * u * s), int(gy + (6 - 70 * u - 14 * j) * s)), int((8 + 20 * u + 5 * j) * s), mul((150, 146, 138), 1 - .45 * u), 3, cv2.LINE_AA) for j in range(3)] if u < 1 else None
    fr = (fr.astype(np.float32) * np.array([1.0, .96, .86], np.float32)).clip(0, 255).astype(np.uint8); return _push(fin(fr, glow, 11), push, .6)


def quad(fr, glow, x, y, s, t, i):
    c = (28, 34, 44); w = 13 * abs(math.sin(t * 40 + i)); li(fr, (-24, 0), (24, 0), c, 7, x, y, s); [li(fr, (q - w, -9), (q + w, -9), (120, 130, 142), 4, x, y, s) for q in (-24, 24)]; ci(fr, 0, 3, 8, c, x, y, s); cv2.circle(fr, (int(x), int(y + 8 * s)), max(1, int(3 * s)), (120, 190, 255), -1); s > .5 and cv2.circle(glow, (int(x), int(y + 8 * s)), int(12 * s), (30, 70, 130), -1)


def swarm(t, T, push=0.0):
    """dawn: drones rise out of a barn and from a car park"""
    gy = gyo(.82, .645); fr = grad(H, W, (52, 74, 118), (244, 176, 116)); glow = np.zeros_like(fr); p = [(x, int(gy - H * (.05 + .02 * math.sin(x * .005)))) for x in range(0, W + 20, 20)]; cv2.fillPoly(fr, [np.array(p + [(W, H), (0, H)])], (62, 72, 66), cv2.LINE_AA); cv2.rectangle(fr, (0, gy), (W, H), (52, 54, 52), -1); s = 1.2 if not V else .92; bx = W * (.26 if not V else .30); cx = W * (.76 if not V else .78)
    pg(fr, [(-230, 0), (230, 0), (230, -190), (0, -320), (-230, -190)], (110, 62, 50), bx, gy + 20, s); pg(fr, [(-250, -184), (0, -334), (250, -184), (250, -206), (0, -360), (-250, -206)], (64, 48, 46), bx, gy + 20, s); pg(fr, [(-110, 0), (110, 0), (110, -170), (-110, -170)], (24, 22, 26), bx, gy + 20, s)
    for i in range(4 if not V else 3): x = cx + (-210 + 140 * i) * s * (1 if not V else .9); pg(fr, [(-64, 0), (64, 0), (66, -26), (40, -32), (22, -56), (-34, -56), (-52, -30), (-66, -26)], ((150, 60, 54), (196, 200, 206), (60, 90, 140), (90, 96, 104))[i], x, gy + 60 * s, s); [ci(fr, q, 0, 13, (20, 22, 26), x, gy + 60 * s, s) for q in (-38, 38)]
    r = np.random.default_rng(2)
    for i in range(170 if not V else 120):
        t0 = T + .035 * i; u = t - t0
        if u <= 0: continue
        a = i % 5 < 3; x0, y0 = (bx + (r.random() - .5) * 150 * s, gy - 60 * s) if a else (cx + (r.random() - .5) * 480 * s, gy + 10 * s); vx = (170 + 110 * r.random()) if a else (-60 + 220 * r.random()); vy = 120 + 130 * r.random(); x = x0 + vx * u * .8 + 20 * math.sin(u * 2 + i); y = y0 - vy * u ** 1.05 - 30; z = max(.32, 1.2 - .20 * u)
        if -50 < x < W + 50 and y > -50: quad(fr, glow, x, y, s * z, t, i)
    return _push(fin(fr, glow, 6), push, .55)


def _firework(fr, glow, x, y, u, c, R):
    if not 0 < u < 1: return
    for i in range(22): a = i * math.tau / 22; r1, r0 = R * (1 - (1 - u) ** 3), R * (1 - (1 - u) ** 3) * .74; k = (1 - u) ** .8; y2 = 60 * u * u; cv2.line(fr, (int(x + r0 * math.cos(a)), int(y + r0 * math.sin(a) + y2)), (int(x + r1 * math.cos(a)), int(y + r1 * math.sin(a) + y2)), mul(c, k), 4, cv2.LINE_AA); cv2.circle(glow, (int(x + r1 * math.cos(a)), int(y + r1 * math.sin(a) + y2)), 14, mul(c, .4 * k), -1)


def _fworks(fr, glow, t, x0, x1, y0, y1, R, n=4):
    for i in range(n): q = t * .42 + i / n * 1.0; c = int(q); r = np.random.default_rng(c * 13 + i * 7 + 1); _firework(fr, glow, x0 + (x1 - x0) * r.random(), y0 + (y1 - y0) * r.random(), (q % 1) * 1.15, ((120, 170, 255), (255, 205, 90), (240, 90, 80), (240, 240, 250))[(c + i) % 4], R * (.7 + .5 * r.random()))


def dance(t, kind='street', push=0.0):
    """street = Chișinău dances; hanna = the colonel looks at it from far away"""
    gy = gyo(.80, .635); fr = _stars(grad(H, W, (14, 16, 44), (74, 54, 84)), gy, 140, 12); glow = np.zeros_like(fr); s = 1.1 if not V else .95
    if kind == 'street':
        _fworks(fr, glow, t, W * .1, W * .9, H * (.12 if not V else .30), H * (.32 if not V else .40), 170 * s); r = np.random.default_rng(40)
        for i, x in enumerate(range(-40, W, 170 if not V else 150)): h = H * (.26 + .14 * r.random()) * (1 if not V else .62); cv2.rectangle(fr, (x, int(gy - h)), (x + 164, gy + 10), mul((64, 62, 84), .7 + .4 * r.random()), -1); [cv2.rectangle(fr, (x + 20 + 44 * a, int(gy - h + 24 + 52 * b)), (x + 44 + 44 * a, int(gy - h + 54 + 52 * b)), (246, 206, 126) if r.random() > .4 else (44, 44, 62), -1) for a in range(3) for b in range(int(h / 58))]
        cv2.rectangle(fr, (0, gy), (W, H), (58, 52, 62), -1); q = [(x, int(gy - H * .10 + 46 * math.sin(math.pi * ((x % 480) / 480)))) for x in range(0, W + 1, 16)]; cv2.polylines(fr, [np.array(q)], False, (30, 28, 36), 3, cv2.LINE_AA); [(cv2.circle(fr, p, 7, c, -1, cv2.LINE_AA), cv2.circle(glow, p, 22, mul(c, .4), -1)) for i, p in enumerate(q[::3]) for c in [((255, 205, 90), (240, 100, 90), (120, 190, 255), (120, 220, 140))[i % 4]]]
        ntruck(fr, glow, W * (.80 if not V else .74), gy + 40 * s, .92 * s, -1, .4); C = ((214, 90, 70), (70, 120, 190), (236, 186, 70), (110, 160, 100), (190, 110, 170), (230, 230, 226), *CAMO[:2])
        for i in range(12 if not V else 7): x = W * (.06 + .080 * i if not V else .08 + .135 * i); a = math.sin(t * 4.4 + i * 1.7); stander(fr, x + 20 * a, gy + (108 + 34 * (i % 3)) * s - 16 * s * abs(math.sin(t * 4.4 + i)), (.95 + .06 * (i % 3)) * s, C[i % 8], 1 if a > 0 else -1, ((60, 44, 38), (170, 130, 80), (40, 34, 34))[i % 3], (50, 56, 84), arm=(50 + 16 * a, -274 + 24 * a), bun=i % 3 == 1)
        if not V: notes(fr, glow, W * .80 + 90 * s, gy - 260 * s, s, t, 1, -1, n=6)
    else:
        h0 = gy - int(H * .015); x0 = W * (.30 if not V else .28); [cv2.rectangle(fr, (int(x0 + (i - 6) * 34 * s), int(h0 - (24 + 40 * ((i * 7) % 5) / 4) * s)), (int(x0 + (i - 6) * 34 * s + 28 * s), h0 + 6), (30, 32, 52), -1) for i in range(13)]; [cv2.circle(fr, (int(x0 + (i - 10) * 21 * s), int(h0 - 14 * s - 12 * (i % 3))), 2, (250, 210, 130), -1) for i in range(20)]; cv2.circle(glow, (int(x0), int(h0)), int(200 * s), (60, 44, 30), -1); _fworks(fr, glow, t, x0 - 150 * s, x0 + 150 * s, h0 - 230 * s, h0 - 130 * s, 60 * s, 3); hills, sun = art('rst', lambda: _strip(False)); _roll(fr, sun[0], 300, gy + 40); cv2.rectangle(fr, (0, gy + 30), (W, H), (22, 26, 28), -1); X = W * (.72 if not V else .72); tank(fr, X + 60 * s, gy + 130 * s, 1.9 * s, -1, (52, 64, 60)); stander(fr, X - (330 if not V else 300) * s, gy + 170 * s, 1.35 * s, HAN['col'], -1, HAN['hair'], HAN['legs'], bun=True)
    return _push(fin(fr, glow, 7), push, .55)


def chalkdog(fr, x, y, s, c=(120, 150, 190), u=1.0):
    q = [[(-50, 0), (-50, -34), (-44, -44), (30, -44), (38, -70), (30, -84), (40, -78), (56, -80), (66, -66), (84, -62), (82, -54), (62, -50), (54, -38), (52, 0)], [(36, 0), (34, -22), (-30, -22), (-34, 0)], [(-48, -40), (-68, -66), (-60, -74)]]; L = sum(len(p) - 1 for p in q); n = L * u; k = 0
    for p in q:
        for a, b in zip(p, p[1:]):
            if k < n: li(fr, a, b, c, 5, x, y, s); li(fr, (a[0] + 1, a[1] + 2), (b[0] + 2, b[1] + 1), mul(c, .8), 2, x, y, s)
            k += 1
    u >= 1 and ci(fr, 58, -68, 4, c, x, y, s)


def launcher(fr, glow, x, y, s, up=0.0, d=-1):
    c = (66, 76, 60); [ci(fr, q, -20, 22, (18, 20, 22), x, y, s, d) for q in (-200, -140, -80, 80, 140)]; pg(fr, [(-250, -36), (190, -36), (190, -60), (-250, -60)], mul(c, .8), x, y, s, d); pg(fr, [(110, -60), (196, -60), (196, -120), (176, -150), (110, -150)], c, x, y, s, d); pg(fr, [(150, -104), (190, -104), (176, -140), (150, -140)], (40, 54, 66), x, y, s, d); a = math.radians(88 * up); bx, by = -230, -66; L = 330
    R = lambda q, w: (bx + q * math.cos(a) - w * math.sin(a) * 1, by - q * math.sin(a) - w * math.cos(a)); pg(fr, [R(0, 0), R(L - 60, 0), R(L, 19), R(L - 60, 38), R(0, 38)], (196, 200, 196), x, y, s, d); pg(fr, [R(L - 60, 0), R(L, 19), R(L - 60, 38)], (190, 60, 50), x, y, s, d); pg(fr, [R(0, -14), R(40, 0), R(40, 38), R(0, 52)], mul((196, 200, 196), .7), x, y, s, d); li(fr, (-60, -60), R(150, 0), mul(c, 1.3), 10, x, y, s, d)


def box4(t, kind, T=0.0, push=0.0):
    """Crimea, a wood at night: the white box; lid = close, with the chalk dog; open = the box is empty; tracks = to the missile; radio"""
    fr = art('nwFalse', lambda: _nightwood(False)).copy(); glow = np.zeros_like(fr); gy = gyo(); s = 1.25 if not V else 1.05; cv2.rectangle(fr, (0, gy - 18), (W, H), (24, 34, 30), -1)
    if kind == 'lid':
        X, Y, z = W * .5, H * (.94 if not V else .72), 4.0 if not V else 3.4; fr = cv2.GaussianBlur(fr, (0, 0), 7); wbox(fr, X, Y, z, .92); blit(fr, text_spr('4', 'osw', int(66 * z), (30, 90, 60), 700), X + 26 * z, Y - 172 * z, 1, 'ct') if False else None; chalkdog(fr, X - 6 * z, Y - 84 * z, .56 * z, (70, 110, 170), min(1, max(0, (t - T) / 1.6))); blit(fr, text_spr('4', 'osw', int(40 * z), (30, 90, 60), 700), X - 30 * z, Y - 46 * z, 1, 'cm'); return _push(fr, push, .5)
    X = W * (.40 if not V else .42) if kind != 'tracks' else W * (.17 if not V else .16); y = gy + 100 * s; k = 1.0; op = kind in ('open', 'tracks', 'radio')
    wbox(fr, X, y, k * s * 1.25)
    if op:
        z = 1.25 * s; pg(fr, [(-50, -6), (50, -6), (50, -180), (-50, -180)], (30, 32, 36), X, y, z); pg(fr, [(-50, -6), (50, -6), (34, -26), (-34, -26)], (70, 72, 78), X, y, z); pg(fr, [(-34, -26), (34, -26), (34, -164), (-34, -164)], (18, 19, 23), X, y, z); pg(fr, [(-58, 0), (-58, -186), (-140, -176), (-140, 14)], mul(WHB, .84), X, y, z); chalkdog(fr, X - 104 * z, y - 74 * z, .36 * z, (70, 110, 170)); kind == 'open' and [li(fr, (-34 * dd, -60), (34 * dd, -130), mul((235, 70, 56), fade_in(t, T, .4)), 6, X, y, z) for dd in (-1, 1)]
    else: chalkdog(fr, X - 4 * s, y - 104 * s, .62 * s, (70, 110, 170)); blit(fr, text_spr('4', 'osw', int(44 * s), (30, 90, 60), 700), X, y - 60 * s, 1, 'cm')
    if kind == 'tracks':
        u = ease((t - T) / 2.4); x1 = W * (.76 if not V else .74); a = X + 90 * s
        for j in (0, 1): yy = y + (-10 + 34 * j) * s; n = 40; m = int(n * u); [cv2.ellipse(fr, (int(a + (x1 - 260 * s - a) * i / n), int(yy - 20 * s * i / n)), (int(12 * s), int(5 * s)), 0, 0, 360, (92, 104, 80), -1, cv2.LINE_AA) for i in range(m)]
        w = fade_in(t, T + 1.7, .6); f0 = fr.copy(); launcher(f0, glow, x1, y - 10 * s, 1.15 * s if not V else .98 * s, 0.0); fr = cv2.addWeighted(f0, .25 + .75 * w, fr, .75 - .75 * w, 0); fr = light(fr, x1, y - 90 * s, 330 * s, 200 * s, (90, 80, 50), .55 * w)
        stander(fr, X + 170 * s, y + 24 * s, 1.1 * s, KOS['col'], 1, KOS['hair'], KOS['legs'], arm=(60, -190)); hx, hy = X + 236 * s, y - 185 * s; cv2.circle(glow, (int(hx), int(hy)), int(60 * s), (120, 100, 60), -1); cv2.circle(fr, (int(hx), int(hy)), 9, (255, 250, 226), -1, cv2.LINE_AA)
    else:
        arm = (52, -238) if kind == 'radio' else (56, -120) if kind == 'guard' else (64, -196); kx = X + 210 * s; stander(fr, kx, y + 18 * s, 1.18 * s, KOS['col'], -1, KOS['hair'], KOS['legs'], arm=arm, cap=(78, 88, 60) if kind == 'guard' else None); lx, ly = kx - arm[0] * 1.18 * s, y + 18 * s + arm[1] * 1.18 * s
        if kind == 'radio': pg(fr, [(-10, 24), (10, 24), (10, -24), (-10, -24)], (26, 28, 32), lx, ly, s); li(fr, (6, -24), (6, -78), (120, 126, 134), 4, lx, ly, s); q = (t * 1.4) % 1; [cv2.ellipse(fr, (int(lx), int(ly - 70 * s)), (int((40 + 60 * ((q + j / 3) % 1)) * s),) * 2, 0, 200, 340, mul((120, 190, 255), 1 - (q + j / 3) % 1), 4, cv2.LINE_AA) for j in range(3)]
        else: cv2.circle(fr, (int(lx), int(ly)), 10, (255, 250, 226), -1, cv2.LINE_AA); cv2.circle(glow, (int(lx), int(ly)), int(80 * s), (130, 110, 64), -1)
        fr = light(fr, X + 60 * s, y - 100 * s, 360 * s, 240 * s, (70, 64, 44), .6)
    return _push(fin(fr, glow, 9), push, .6)


def cup(t, T, push=0.0):
    """Jānis with his headphones; the cup falls"""
    fr = art('nwFalse', lambda: _nightwood(False)).copy(); fr = (fr * .7).astype(np.uint8); by = H * (1.02 if not V else .72); h = 860 if not V else 640; bust(fr, 'janis', W * (.36 if not V else .42), by, h, 1); V and cv2.rectangle(fr, (0, int(by) - 20), (W, H), (28, 34, 32), -1); s = 1.5 if not V else 1.2; k = max(0, t - T); x0, y0 = W * (.36 if not V else .42) + h * .345, by - h * .24; x, y = x0 + 60 * k, min(y0 - 30 * k + 700 * k * k, by - 30 if V else H + 200); a = 200 * k; pts = [(-26, -30), (26, -30), (22, 34), (-22, 34)]; c_, s_ = math.cos(math.radians(a)), math.sin(math.radians(a)); pg(fr, [(p[0] * c_ - p[1] * s_, p[0] * s_ + p[1] * c_) for p in pts], (206, 80, 60), x, y, s)
    if 0 < k < 1.2: r = np.random.default_rng(3); [ci(fr, 0, 0, 5 + 5 * r.random(), (150, 96, 50), x0 + (r.random() - .3) * 200 * k * s, y0 - 60 * k + 640 * k * k * (.7 + .6 * r.random()), s) for _ in range(14)]
    r_ = (t * .9) % 1; [cv2.ellipse(fr, (int(W * (.36 if not V else .42) - h * .02), int(by - h * .66)), (int((60 + 200 * ((r_ + j / 3) % 1)) * s),) * 2, 0, 120, 240, mul((120, 190, 255), .8 * (1 - (r_ + j / 3) % 1)), 5, cv2.LINE_AA) for j in range(3)]; return _push(fr, push, .5)


def _steppe():
    im = grad(H, W, (120, 160, 196), (236, 216, 176)); gy = gyo(.66, .56); cv2.rectangle(im, (0, gy), (W, H), (170, 146, 98), -1); r = np.random.default_rng(54); [cv2.line(im, (int(x), int(y)), (int(x + 26), int(y)), (150, 126, 82), 3) for x, y in zip(r.random(160) * W, gy + 8 + r.random(160) * (H - gy))]; [cv2.circle(im, (int(W * x), int(gy - 4)), int(10 + 14 * r.random()), (112, 126, 84), -1, cv2.LINE_AA) for x in r.random(26)]; return im


def test54(t, T_D, T_B, T_W, T_F, push=0.0):
    """1954: the plane, the bomb, the wall of dust, forward"""
    fr = art('stp', _steppe).copy(); gy = gyo(.66, .56); s = 1.0 if not V else .86; cx, cy = W * (.66 if not V else .62), gy - H * (.17 if not V else .10); k = t - T_B; glow = np.zeros_like(fr)
    if t < T_B + .3: u = (t - T_D) / 6.0; px, py = W * (-.05 + .62 * u + .10), H * (.16 if not V else .30); bigplane(fr, px, py, .42 * s, 1, (110, 118, 130)); q = (t - (T_B - 1.6)) / 1.6; 0 < q < 1 and cv2.ellipse(fr, (int(px + (cx - px) * q), int(py + 30 + (cy - py - 30) * q * q)), (7, 13), 0, 0, 360, (30, 32, 38), -1, cv2.LINE_AA)
    if k > 0:
        g = 1 - math.exp(-k * .8); R = 150 * s * (.35 + 1.0 * g); yc = cy - 170 * s * g; r = np.random.default_rng(6); hot = math.exp(-k * .9); c = tuple(int(a * (1 - hot) + b * hot) for a, b in zip((150, 128, 112), (255, 214, 130)))
        pg(fr, [(-46, 0), (46, 0), (30, -(gy - yc) / s), (-30, -(gy - yc) / s)], mul(c, .9), cx, gy, s); [cv2.circle(fr, (int(cx + R * .75 * math.cos(a)), int(yc + R * .36 * math.sin(a))), int(R * (.42 + .14 * r.random())), mul(c, .82 + .3 * r.random()), -1, cv2.LINE_AA) for a in np.arange(0, 6.28, .42)]; cv2.circle(fr, (int(cx), int(yc - R * .15)), int(R * .62), mul(c, 1.08), -1, cv2.LINE_AA)
    w = ease((t - T_W) / 3.2)
    if w > 0: r = np.random.default_rng(15); hh = H * (.34 if not V else .20) * w; [cv2.circle(fr, (int(W * i / 21 + 14 * math.sin(t + i)), int(gy - hh * (.35 + .5 * r.random()))), int(hh * (.34 + .22 * r.random())) + 1, mul((62, 54, 50), .75 + .5 * r.random()), -1, cv2.LINE_AA) for i in range(22)]; cv2.rectangle(fr, (0, int(gy - hh * .5)), (W, gy), (50, 44, 42), -1)
    ty = gyo(.86, .655); f = t > T_F
    if not f: cv2.rectangle(fr, (0, ty), (W, H), (120, 98, 66), -1); pg(fr, [(0, 0), (W, 0), (W, 60), (0, 60)], (72, 56, 42), 0, ty + 18, 1)
    n = 13 if not V else 8
    for i in range(n):
        x = W * (i + .5) / n; c = (112, 108, 72)
        if not f: duck = 26 * s * (ease((t - T_B + .25) / .3) * (1 - ease((t - T_W - 1.2) / .8))); y = ty + 34 + duck; ci(fr, 0, -34, 25, SKIN, x, y, s); pg(fr, [(-34, -34), (-30, -62), (0, -76), (30, -62), (34, -34)], (84, 88, 62), x, y, s); pg(fr, [(-36, 0), (36, 0), (30, -18), (-30, -18)], c, x, y, s); cv2.rectangle(fr, (int(x - 60 * s), int(ty + 32)), (int(x + 60 * s), int(ty + 78)), (72, 56, 42), -1)
        else: runner(fr, x - 60 + (t - T_F) * 50, ty + (30 + 34 * (i % 3)) * s, 1.05 * s, c, (t - T_F) * 6 + i * 1.6, 1)
    if k > 0: a = .93 * math.exp(-k * 1.5) * min(1, k / .10); fr = (fr.astype(np.float32) * (1 - a) + np.array([255, 246, 224], np.float32) * a).astype(np.uint8)
    return _push(fr, push, .6)


def melon(t, T_S, push=0.0):
    """a table, a watermelon, and a paper: not one word"""
    fr = grad(H, W, (150, 142, 116), (108, 98, 78)); ty = gyo(.60, .53); cv2.rectangle(fr, (0, ty), (W, H), (124, 84, 54), -1); [cv2.line(fr, (0, y), (W, y), (104, 70, 44), 5) for y in range(ty + 50, H, 90)]; cv2.rectangle(fr, (0, ty), (W, ty + 12), (150, 106, 70), -1); s = 1.25 if not V else 1.0; mx, my = W * (.28 if not V else .32), ty + (230 if not V else 210) * s
    cv2.ellipse(fr, (int(mx), int(my + 6 * s)), (int(235 * s), int(44 * s)), 0, 0, 360, (96, 62, 40), -1, cv2.LINE_AA); cv2.ellipse(fr, (int(mx - 20 * s), int(my - 100 * s)), (int(180 * s), int(140 * s)), 0, 0, 360, (44, 96, 52), -1, cv2.LINE_AA); [cv2.ellipse(fr, (int(mx - 20 * s), int(my - 100 * s)), (int(abs(180 * math.cos(a)) * s), int(140 * s)), 0, 90 if a < 1.57 else -90, 270 if a < 1.57 else 90, (28, 66, 36), int(10 * s), cv2.LINE_AA) for a in (.5, 1.1, 2.0, 2.6)]
    for i in range(3): x, y = mx + (70 + 120 * i) * s, my + (6 + 26 * i) * s; [cv2.ellipse(fr, (int(x), int(y - 70 * s)), (int(q * s), int(q * .92 * s)), 0, 0, 180, c, -1, cv2.LINE_AA) for q, c in ((104, (44, 96, 52)), (94, (226, 232, 200)), (84, (222, 56, 62)))]; [ci(fr, (j - 2) * 28, -52 + 14 * ((j * 2) % 3), 5, (30, 22, 22), x, y, s) for j in range(5)]
    px, py = W * (.72 if not V else .60), ty + (-190 if not V else 330) * s; q = np.array([(px - 170 * s, py), (px + 190 * s, py + 20 * s), (px + 170 * s, py + 440 * s), (px - 210 * s, py + 420 * s)]); cv2.fillPoly(fr, [(q + 10).astype(np.int32)], (84, 56, 36), cv2.LINE_AA); cv2.fillPoly(fr, [q.astype(np.int32)], (238, 230, 208), cv2.LINE_AA); blit(fr, text_spr('СЕКРЕТНО', 'osw', int(52 * s), (180, 40, 36), 700), px, py + 36 * s, 1, 'ct'); [cv2.line(fr, (int(px - 150 * s), int(py + (130 + 34 * i) * s)), (int(px + (130 - 60 * (i % 2)) * s), int(py + (138 + 34 * i) * s)), (120, 114, 100), int(9 * s), cv2.LINE_AA) for i in range(4)]
    a = fade_in(t, T_S + .9, .3); blit(fr, text_spr('25 ЛЕТ · 25 YEARS', 'osw', int(39 * s), (180, 40, 36), 700), px - 12 * s, py + 280 * s, a, 'ct'); u = min(1, max(0, (t - T_S) / 1.4)); m = int(40 * u); p = [(int(px + (-110 + 6 * j) * s), int(py + (376 + 24 * math.sin(j * .8) * math.exp(-j * .03)) * s)) for j in range(m + 1)]
    if m > 1: cv2.polylines(fr, [np.array(p)], False, (30, 52, 150), int(6 * s), cv2.LINE_AA)
    if 0 < u: x, y = p[-1]; li(fr, (0, 0), (90, -150), (36, 40, 52), 13, x, y, s); li(fr, (90, -150), (150, -110), (112, 108, 72), 60, x, y, s); ci(fr, 74, -112, 30, SKIN, x, y, s)
    return _push(fr, push, .5)


def tent(fr, x, y, s, c=(66, 78, 62)): pg(fr, [(-130, 0), (130, 0), (0, -120)], c, x, y, s); pg(fr, [(-26, 0), (26, 0), (0, -92)], mul(c, .5), x, y, s); pg(fr, [(130, 0), (0, -120), (60, -116), (186, -6)], mul(c, .8), x, y, s)


def camp(t, kind, T=0.0, push=0.0):
    """the brigade sleeps in a field; idea = Nelu raises his hand; radar = the last company"""
    gy = gyo(.78, .625); fr = art('csky', lambda: _stars(grad(H, W, (7, 12, 30), (40, 50, 82)), gyo(.78, .625), 300, 44)).copy(); glow = np.zeros_like(fr); s = 1.1 if not V else .92; hills, sun = art('rst', lambda: _strip(False)); _roll(fr, hills[0], 200, gy + 6); _roll(fr, sun[0], 900, gy + 24); cv2.rectangle(fr, (0, gy + 14), (W, H), (26, 34, 32), -1)
    if kind == 'sleep':
        [tent(fr, W * (i + .5) / (6 if not V else 4) + 40 * (j % 2), gy + (60 + 92 * j) * s, (.72 + .22 * j) * s, mul((66, 80, 64), .75 + .15 * j)) for j in range(3) for i in range(6 if not V else 4)]; [blit(fr, text_spr('z', 'hand', int((40 + 14 * j) * s), (170, 190, 220), 700), W * x + 26 * j * s, gy + (yy - 40 * j) * s - 10 * math.sin(t * 1.5 + j), .8, 'cm') for x, yy in ((.22, 10), (.62, 80)) for j in range(3)]
    if kind == 'idea':
        X = W * .5; k = ease((t - T) / .5); ntruck(fr, glow, X + (440 if not V else 270) * s, gy + 100 * s, 1.0 * s, -1, .35); [tent(fr, W * x, gy + 44 * s, .8 * s) for x in ((.08, .24) if not V else (.10,))]; stander(fr, X - 250 * s, gy + 150 * s, 1.18 * s, HAN['col'], 1, HAN['hair'], HAN['legs'], arm=(60, -150), bun=True); [stander(fr, X - (370 + 104 * i) * s, gy + (140 + 10 * (i % 2)) * s, 1.14 * s, CAMO[i], 1, (60, 44, 38), mul(CAMO[i], .7), cap=mul(CAMO[i], .7)) for i in range(3 if not V else 1)]; nelu(fr, X + 20 * s, gy + 156 * s, 1.12 * s, -1, arm=(30, -210 - 96 * k)); fr = light(fr, X - 60 * s, gy + 20 * s, 480 * s, 230 * s, (70, 58, 36), .6)
    if kind == 'radar':
        X = W * (.62 if not V else .58); c = (70, 84, 78); pg(fr, [(-190, -30), (190, -30), (190, -110), (-190, -110)], c, X, gy + 110 * s, s); [ci(fr, q, -20, 26, (18, 20, 22), X, gy + 110 * s, s) for q in (-140, -60, 60, 140)]; li(fr, (0, -110), (0, -210), mul(c, 1.2), 16, X, gy + 110 * s, s); w = math.cos(t * 2.2); pg(fr, [(-120 * w, -214), (120 * w, -206), (120 * w, -306), (-120 * w, -314)], mul(c, 1.5 if w > 0 else 1.1), X, gy + 110 * s, s); q = (t * .7) % 1; [cv2.ellipse(fr, (int(X), int(gy - 150 * s)), (int(560 * ((q + j / 3) % 1) * s),) * 2, 0, 190, 350, mul((110, 220, 140), .7 * (1 - (q + j / 3) % 1)), 3, cv2.LINE_AA) for j in range(3)]; stander(fr, X - 330 * s, gy + 150 * s, 1.25 * s, HAN['col'], 1, HAN['hair'], HAN['legs'], arm=(62, -170), bun=True); [stander(fr, X - (430 + 100 * i) * s, gy + (134 + 12 * (i % 2)) * s, 1.12 * s, CAMO[i], 1, (60, 44, 38), mul(CAMO[i], .7), cap=mul(CAMO[i], .7)) for i in range(3 if not V else 1)]; not V and tank(fr, X + 420 * s, gy + 130 * s, 1.5 * s, 1, (52, 64, 60)); V and tank(fr, X + 300 * s, gy + 170 * s, 1.1 * s, 1, (52, 64, 60))
    return _push(fin(fr, glow, 9), push, .55)


def missile17(t, T, push=0.0):
    """the missile stands up between the trees"""
    fr = art('nwFalse', lambda: _nightwood(False)).copy(); glow = np.zeros_like(fr); gy = gyo(); s = 1.5 if not V else 1.25; cv2.rectangle(fr, (0, gy - 18), (W, H), (24, 34, 30), -1); launcher(fr, glow, W * .52, gy + 80 * s, s, ease((t - T) / 3.2)); fr = light(fr, W * .56, gy - 80 * s, 420 * s, 340 * s, (90, 80, 56), .5); g = fr.mean(2, keepdims=True); fr = (fr * .35 + g * np.array([.62, .86, .72], np.float32)).clip(0, 255).astype(np.uint8); fr[::3] = (fr[::3] * .86).astype(np.uint8); return _push(fr, push, .55)


def _tunnel():
    im = np.zeros((H, W, 3), np.uint8); cx, cy = W / 2, H * (.47 if not V else .52); im[:] = (28, 22, 20); n = 26; a0 = 1.0 if not V else 1.0
    for i in range(n):
        z = 1.0 / (.10 + .045 * (n - i) * (1 + .05 * (n - i))); w, h = (W * .115 * z, H * .15 * z) if not V else (W * .16 * z, H * .068 * z); k = .16 + .84 * (i / n) ** 1.2; c = mul((196, 170, 132), k * (.94 if i % 2 else 1.0)); P_ = [(cx - w, cy + h), (cx - w, cy - h * .25)] + [(cx - w * math.cos(q), cy - h * .25 - h * .85 * math.sin(q)) for q in np.linspace(0, math.pi, 24)] + [(cx + w, cy - h * .25), (cx + w, cy + h)]; cv2.polylines(im, [np.array(P_).astype(np.int32)], False, c, max(3, int(26 * z * .5)), cv2.LINE_AA)
    return im


def cellar(t, push=0.0, truck_=0.0, still=0.0):
    """a street under the ground: barrels, a sign with the name of a wine, people running into the light"""
    cx, cy = W / 2, H * (.47 if not V else .52); hw, hh = (W * .115, H * .15) if not V else (W * .16, H * .068); fr = art('tun17', _tun17).copy(); glow = np.zeros_like(fr); g = lambda z: (1.0 / z)
    Z = [6.5 - .62 * i for i in range(10)]
    for z in Z:                                                         # lamps and barrels, far to near
        k = min(1, 1.15 / z + .16); f = 1.0 / z
        for d in (-1, 1): x = cx + d * hw * 5.2 * f; y = cy + hh * 5.6 * f; r_ = 118 * f * (1.9 if not V else 1.5); cv2.ellipse(fr, (int(x + d * r_ * .3), int(y - r_)), (int(r_ * .92), int(r_)), 0, 0, 360, mul((124, 78, 46), k), -1, cv2.LINE_AA); cv2.ellipse(fr, (int(x + d * r_ * .3), int(y - r_)), (int(r_ * .92), int(r_)), 0, 0, 360, mul((70, 64, 62), k), max(2, int(13 * f)), cv2.LINE_AA); cv2.ellipse(fr, (int(x + d * r_ * .3), int(y - r_)), (int(r_ * .6), int(r_ * .66)), 0, 0, 360, mul((150, 98, 60), k), -1, cv2.LINE_AA)
        x, y = cx, cy - hh * 5.4 * f; cv2.circle(fr, (int(x), int(y)), max(2, int(16 * f)), (255, 232, 180), -1, cv2.LINE_AA); cv2.circle(glow, (int(x), int(y)), int(90 * f) + 2, mul((150, 112, 60), .8), -1)
    n = 22 if not V else 14; r = np.random.default_rng(8); q = []
    for i in range(n): z0 = r.random(); u = (z0 + t * .16 * (1 - still)) % 1; z = 1.15 + 5.4 * u ** 1.3; q.append((z, r.uniform(-.62, .62), i, u))
    for z, xr, i, u in sorted(q, reverse=True): f = 1 / z; k = min(1, 1.2 / z + .2); runner(fr, cx + xr * hw * 5.0 * f, cy + hh * 5.9 * f, 2.05 * f * (1 if not V else .92), mul(CAMO[i % 5], k), t * 9 + i * 1.3 if not still else i, 1 if xr < 0 else -1)
    sx, sy = W * (.79 if not V else .70), H * (.235 if not V else .415); w = 300 if not V else 280; pg(fr, [(-w * .62, -50), (w * .62, -50), (w * .62, 50), (-w * .62, 50)], (30, 74, 150), sx, sy, 1); pg(fr, [(-w * .62 + 8, -42), (w * .62 - 8, -42), (w * .62 - 8, 42), (-w * .62 + 8, 42)], (240, 240, 236), sx, sy, 1); pg(fr, [(-w * .62 + 14, -36), (w * .62 - 14, -36), (w * .62 - 14, 36), (-w * .62 + 14, 36)], (30, 74, 150), sx, sy, 1); blit(fr, text_spr('STR. CABERNET', 'osw', 48, (255, 255, 255), 700), sx, sy, 1, 'cm')
    return _push(fin(fr, glow, 9), push, .5)


def _tun17():
    cx, cy = W / 2, H * (.47 if not V else .52); hw, hh = (W * .115, H * .15) if not V else (W * .16, H * .068); im = np.zeros((H, W, 3), np.uint8); im[:] = (120, 102, 80)
    for i in range(34):                                                  # rings from near to far: rock vault
        f = 1.0 / (.62 + .19 * i); k = max(.12, min(.95, 1.25 * f)); w, h = hw * 7.4 * f, hh * 7.4 * f; P_ = [(cx - w, cy + h * .86), (cx - w, cy - h * .15)] + [(cx - w * math.cos(q), cy - h * .15 - h * .80 * math.sin(q)) for q in np.linspace(0, math.pi, 24)] + [(cx + w, cy - h * .15), (cx + w, cy + h * .86)]; cv2.fillPoly(im, [np.array(P_).astype(np.int32)], mul((188, 160, 124) if i % 2 else (172, 146, 112), k), cv2.LINE_AA); cv2.fillPoly(im, [np.array([(cx - w, cy + h * .86), (cx + w, cy + h * .86), (cx + w * .93, cy + h * .80), (cx - w * .93, cy + h * .80)]).astype(np.int32)], mul((120, 108, 96), k), cv2.LINE_AA)
    r = np.random.default_rng(1); nz = cv2.resize(r.normal(0, 7, (H // 6, W // 6)).astype(np.float32), (W, H)); return (im + nz[..., None]).clip(0, 255).astype(np.uint8)


def door17(t, music=1.0, people=True, push=0.0, far=0.0, dark=0.0):
    """the door of the cellar: a stone gate in a hill; music = how near the truck is"""
    gy = gyo(.80, .635); fr = art('csky2', lambda: _stars(grad(H, W, (7, 12, 30), (40, 50, 82)), gyo(.80, .635), 260, 45)).copy(); glow = np.zeros_like(fr); s = 1.2 if not V else 1.0; X = W * (.70 if not V else .66); p = [(x, int(gy - H * (.10 if not V else .06) - 330 * s * math.exp(-((x - X - 60) / (420 * s)) ** 2))) for x in range(0, W + 20, 16)]; cv2.fillPoly(fr, [np.array(p + [(W, H), (0, H)])], (34, 46, 42), cv2.LINE_AA); cv2.rectangle(fr, (0, gy + 10), (W, H), (40, 42, 42), -1)
    c = (150, 134, 108); pg(fr, [(-190, 0), (190, 0), (190, -250), (120, -310), (-120, -310), (-190, -250)], c, X, gy + 20, s); r = np.random.default_rng(3); [li(fr, (-190, -40 * j), (190, -40 * j), mul(c, .8), 3, X, gy + 20, s) for j in range(1, 7)]; q = [(-118, 0), (-118, -150)] + [(-118 * math.cos(a), -150 - 88 * math.sin(a)) for a in np.linspace(0, math.pi, 16)] + [(118, -150), (118, 0)]; L = 1 - dark; pg(fr, q, mul((255, 206, 130), max(.10, L)), X, gy + 20, s); pg(fr, [(a * .62, b * .8) for a, b in q], mul((214, 160, 96), max(.10, L)), X, gy + 20, s); cv2.ellipse(glow, (int(X), int(gy - 90 * s)), (int(150 * s), int(170 * s)), 0, 0, 360, mul((120, 84, 40), L), -1); blit(fr, text_spr('1969', 'osw', int(34 * s), (90, 78, 60), 700), X, gy + 20 - 282 * s, 1, 'cm') if False else None
    if people:
        for i in range(10 if not V else 7): u = (i / 10 + t * .16) % 1; x = -100 + (X + 60) * u; runner(fr, x, gy + (64 - 40 * u + 16 * (i % 3)) * s, (.92 - .12 * u) * s, mul(CAMO[i % 5], .65 + .35 * u), t * 9 + i * 1.7, 1)
    else: [stander(fr, X + a * s, gy + (50 + 14 * (i % 2)) * s, 1.0 * s, mul(CAMO[i], .8), -1, (60, 44, 38), mul(CAMO[i], .55), cap=mul(CAMO[i], .6), arm=(26, -262) if i == 1 else None) for i, a in enumerate((-250, -160, 170) if not V else (-250, -160))]
    if music > 0: k = .35 + .65 * music; notes(fr, glow, W * .02, gy - (40 + 120 * music) * s, s * (.45 + .9 * music), t, k, 1, n=5)
    return _push(fin(fr, glow, 10), push, .6)


def white17(t, T, push=0.0):
    """three twelve: a second of dark, then white, then grey dust"""
    k = t - T; fr = art('csky', lambda: _stars(grad(H, W, (7, 12, 30), (40, 50, 82)), gyo(.78, .625), 300, 44)).copy(); gy = gyo(.78, .625); hills, sun = art('rst', lambda: _strip(False)); _roll(fr, hills[0], 200, gy + 6); _roll(fr, sun[0], 900, gy + 24); cv2.rectangle(fr, (0, gy + 14), (W, H), (26, 34, 32), -1)
    if k > 0:
        w = min(1, k / .25); sil = np.zeros((H, W), np.float32); m = art('sil', lambda: cv2.GaussianBlur((lambda q: (cv2.fillPoly(q, [np.array([(0, gyo(.78, .625)), (W, gyo(.78, .625)), (W, H), (0, H)])], 1.0), q)[1])(np.zeros((H, W), np.float32)), (0, 0), 3))[..., None]; out = math.exp(-max(0, k - 1.1) * .75); wh = np.array([255, 250, 236], np.float32); gr = art('dust', _dust17).astype(np.float32); tgt = gr * (1 - out) + wh * out; tgt = tgt * (1 - m * .35 * (1 - out)); fr = (fr.astype(np.float32) * (1 - w) + tgt * w).clip(0, 255).astype(np.uint8)
    return _push(fr, push, .5)


def _dust17():
    r = np.random.default_rng(10); n = sum(cv2.resize(r.random((H // q + 2, W // q + 2)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC) * a for q, a in ((420, .5), (200, .3), (90, .2))); return ((np.array([128, 122, 114], np.float32) * (.55 + .7 * n[..., None]))).clip(0, 255).astype(np.uint8)


def _port(dawn):
    im = grad(H, W, (10, 16, 36), (52, 62, 92)) if not dawn else grad(H, W, (84, 104, 142), (246, 186, 140)); y0 = gyo(.70, .60); (not dawn) and _stars(im, y0, 200, 9); r = np.random.default_rng(5); c = (24, 30, 44) if not dawn else (78, 84, 104); s = 1.0 if not V else .8
    for x in (np.array((.10, .24, .87)) if not V else np.array((.88,))) * W: [li(im, (q, 0), (q, -300), c, 13, x, y0, s) for q in (-50, 50)]; li(im, (-150, -300), (280, -300), c, 16, x, y0, s); li(im, (0, -300), (0, -400), c, 12, x, y0, s); li(im, (0, -400), (270, -302), c, 5, x, y0, s); li(im, (0, -400), (-140, -302), c, 5, x, y0, s)
    return im


def shipc(fr, x, y, s, k=1.0, cargo=True):
    pg(fr, [(-520, -90), (520, -90), (450, 0), (-470, 0)], mul((46, 60, 88), k), x, y, s); pg(fr, [(-520, -90), (520, -90), (514, -74), (-516, -74)], mul((190, 70, 56), k), x, y, s); pg(fr, [(-470, -90), (-300, -90), (-300, -270), (-440, -270)], mul((222, 224, 226), k), x, y, s); [pg(fr, [(q, -226), (q + 24, -226), (q + 24, -250), (q, -250)], mul((250, 210, 130), k), x, y, s) for q in (-424, -386, -348)]
    if cargo: r = np.random.default_rng(2); [pg(fr, [(-270 + 118 * i, -92 - 58 * j), (-160 + 118 * i, -92 - 58 * j), (-160 + 118 * i, -146 - 58 * j), (-270 + 118 * i, -146 - 58 * j)], mul(((176, 70, 54), (60, 110, 150), (196, 150, 60), (90, 120, 90))[int(r.integers(4))], k), x, y, s) for i in range(6) for j in range(2 if i not in (3, 4) else 0)]


def crane17(t, kind, T=0.0, push=0.0):
    """Mihai in his crane; glow = the night turns white in the north; truck = the last load; gone = the ship leaves"""
    dawn = kind != 'glow'; fr = art('port%d' % dawn, lambda: _port(dawn)).copy(); glow = np.zeros_like(fr); y0 = gyo(.70, .60); s = 1.0 if not V else .78
    if kind == 'glow':
        k = t - T; a = min(1, max(0, k) / .5) * (.35 + .65 * math.exp(-max(0, k - 1.2) * .35)); X = W * (.60 if not V else .52)
        if a > .01: m = art('gl', lambda: cv2.GaussianBlur(cv2.ellipse(np.zeros((H // 4, W // 4), np.float32), (int(W * (.60 if not V else .52) / 4), int(gyo(.70, .60) / 4)), (int(W * .16), int(H * (.13 if not V else .07))), 0, 0, 360, 1.0, -1), (0, 0), 46)); m = cv2.resize(m, (W, H))[..., None]; m[y0:] *= .4; fr = (fr.astype(np.float32) * (1 + .5 * a) + m * np.array([250, 240, 214], np.float32) * a * .85).clip(0, 255).astype(np.uint8)
    _s = fr[y0:].copy(); _sea(fr, y0, t, (28, 42, 66) if not dawn else (120, 128, 150), (8, 14, 28) if not dawn else (52, 66, 96)); 
    if kind == 'glow' and t > T: a = min(1, (t - T) / .5) * (.35 + .65 * math.exp(-max(0, t - T - 1.2) * .35)); fr[y0:] = (fr[y0:].astype(np.float32) * (1 + 1.3 * a) + 26 * a).clip(0, 255).astype(np.uint8)
    if kind == 'glow':
        cx, cy = W * (.24 if not V else .30), H * (1.0 if not V else .72); z = 1.5 if not V else 1.05; c = (20, 24, 32); pg(fr, [(-420, 0), (330, 0), (330, -70), (-420, -70)], c, cx, cy, z); li(fr, (310, -70), (310, -640), c, 26, cx, cy, z); li(fr, (-420, -640), (320, -640), c, 40, cx, cy, z); li(fr, (-300, -70), (-300, -640), c, 26, cx, cy, z); li(fr, (310, -330), (-300, -640), c, 8, cx, cy, z) if False else None; stander(fr, cx - 30 * z, cy - 40 * z, 1.75 * z, (46, 66, 92), 1, (60, 56, 58), (24, 28, 38), arm=(62, -170)); li(fr, (90, -70), (90, -190), (60, 66, 76), 12, cx, cy, z); ci(fr, 90, -198, 14, (190, 60, 50), cx, cy, z); V and cv2.rectangle(fr, (0, int(cy) - 4), (W, H), (14, 18, 26), -1)
    else:
        sx = W * (.56 if not V else .50); y = y0 + 90 * s; u = ease((t - T) / 4.5) if kind == 'truck' else 1.0; off = 0 if kind == 'truck' else 80 + 46 * (t - T); shipc(fr, sx + off, y, 1.12 * s if kind == 'truck' else 1.05 * s, 1.0); dx = sx + off + 150 * s; hy = y - (100 + (1 - u) * (330 if not V else 330)) * s * 1.0
        if kind == 'truck': top = H * (.0); [li(fr, (q, 0), (0, -150), (40, 44, 54), 5, dx, hy - 180 * s, s) for q in (-140, 150)]; cv2.line(fr, (int(dx), int(top)), (int(dx), int(hy - 330 * s)), (40, 44, 54), 7, cv2.LINE_AA); pg(fr, [(-26, 0), (26, 0), (26, -34), (-26, -34)], (230, 170, 50), dx, hy - 322 * s, s)
        icetruck(fr, glow, dx, hy, .62 * s, 1, 0, sign=True); q = gyo(.90, .72)
        if kind == 'truck': cv2.rectangle(fr, (0, q), (W, H), (70, 72, 82), -1); cv2.rectangle(fr, (0, q), (W, q + 12), (214, 170, 60), -1)
    return _push(fin(fr, glow, 9), push, .5)


def ash17(t, kind, T=0.0, push=0.0):
    """four in the morning: door = grey outside; ditch = the truck; twelve = eleven people and one empty place"""
    fr = (art('dust', _dust17) * .92).astype(np.uint8).copy(); gy = gyo(.80, .635); glow = np.zeros_like(fr); s = 1.2 if not V else .98; r = np.random.default_rng(33); p = [(x, int(gy - 24 - 16 * math.sin(x * .01) - 9 * math.sin(x * .031))) for x in range(0, W + 20, 20)]; cv2.fillPoly(fr, [np.array(p + [(W, H), (0, H)])], (88, 84, 80), cv2.LINE_AA)
    for i in range(24): x = W * i / 23; li(fr, (0, 0), (12 * (r.random() - .2), -40 - 50 * r.random()), (62, 58, 54), 7, x, gy - 10, s)
    G = (150, 146, 140)
    if kind == 'far': X = W * (.70 if not V else .66); im = np.zeros_like(fr); notes(fr, glow, X - 40 * s, gy - 170 * s, .9 * s, t * .6, fade_in(t, T, .8), -1, (236, 220, 180), 5, wob=1.0); pg(fr, [(-90, 0), (60, -30), (90, 10), (-70, 40)], (120, 116, 112), X, gy - 10, s * .7); [stander(fr, W * a, gy + 130 * s, 1.15 * s, mul(CAMO[i], .7), 1, (60, 50, 46), mul(CAMO[i], .5), cap=mul(CAMO[i], .55)) for i, a in enumerate((.12, .20, .30) if not V else (.12, .30))]
    if kind == 'ditch':
        X = W * (.54 if not V else .52); sp = art('tilt', lambda: _tilt(1.15 * (1.2 if not V else .98))); blit(fr, sp, X, gy + 150 * s, 1, 'cb') if False else None; h, w = sp.shape[:2]; x0, y0 = int(X - w / 2), int(gy + 120 * s - h * .80); sp = sp[:max(1, min(h, H - y0))]; h = sp.shape[0]; a = sp[..., 3:4].astype(np.float32) / 255; x1, x2 = max(0, x0), min(W, x0 + w); fr[y0:y0 + h, x1:x2] = (fr[y0:y0 + h, x1:x2] * (1 - a[:, x1 - x0:x2 - x0]) + sp[:, x1 - x0:x2 - x0, :3] * a[:, x1 - x0:x2 - x0]).astype(np.uint8); pg(fr, [(-W, 70), (-300, 60), (-180, 120), (200, 130), (330, 60), (W, 50), (W, H), (-W, H)], (74, 70, 66), X, gy + 10 * s, s if s < 1 else 1); notes(fr, glow, X - 150 * s, gy - 260 * s, s, t * .6, 1, -1, (236, 220, 180), 5, wob=1.0)
    if kind == 'twelve':
        n = 13; k = fade_in(t, T, .5)
        for i in range(n):
            x, yy, z = (W * (.08 + .070 * i), gy + 110 * s, 1.0 * s) if not V else (W * (.10 + .133 * (i % 7) + .06 * (i // 7)), gy + (-170 + 215 * (i // 7)) * s, .76 * s)
            if i == 8:
                q = [(-24, 0), (-34, -210), (-18, -238), (-26, -284), (4, -300), (32, -280), (22, -238), (34, -208), (24, 0), (-24, 0)]; [li(fr, (a[0] + (b[0] - a[0]) * j / 6, a[1] + (b[1] - a[1]) * j / 6), (a[0] + (b[0] - a[0]) * (j + .5) / 6, a[1] + (b[1] - a[1]) * (j + .5) / 6), (250, 236, 200), 6, x, yy, z) for a, b in zip(q, q[1:]) for j in range(6)] if k > .3 else None; cv2.ellipse(glow, (int(x), int(yy - 150 * z)), (int(60 * z), int(170 * z)), 0, 0, 360, mul((90, 76, 44), k), -1); continue
            if i == 0: nelu(fr, x, yy, z, 1)
            elif i == 7: stander(fr, x, yy, z, (236, 236, 232), 1, (60, 44, 38), (90, 92, 100), arm=None, cap=(244, 244, 240))
            else: stander(fr, x, yy, z, mul(CAMO[i % 5], .95), 1, (60, 44, 38), mul(CAMO[i % 5], .65), cap=mul(CAMO[i % 5], .7))
    fr = _push(fin(fr, glow, 9), push, .55); r = np.random.default_rng(4)
    for _ in range(90): x = (W * r.random() + 30 * math.sin(t * .4 + _)) % W; y = (H * r.random() + t * (26 + 40 * r.random())) % H; cv2.circle(fr, (int(x), int(y)), 1 + int(3 * r.random()), (196, 192, 186), -1, cv2.LINE_AA)
    return fr


def _tilt(z):
    m = 760; a = np.zeros((m, m, 3), np.uint8); g = np.zeros_like(a); ntruck(a, g, m / 2, m * .72, z, 1, 0, back=1.0, dirt=1.0); b = np.full((m, m, 3), 255, np.uint8); ntruck(b, g, m / 2, m * .72, z, 1, 0, back=1.0, dirt=1.0); al = 255 - np.abs(b.astype(int) - a.astype(int)).max(2); n_ = np.random.default_rng(5); q = cv2.resize(n_.random((m // 26 + 1, m // 26 + 1)).astype(np.float32), (m, m), interpolation=cv2.INTER_CUBIC)[..., None]; q = np.clip((q - .35) * 2.2, 0, 1) * .75; a = ((a.astype(np.float32) * .8 + 14) * (1 - q) + np.array([104, 98, 90], np.float32) * q).clip(0, 255).astype(np.uint8); im = np.dstack([a, al.clip(0, 255).astype(np.uint8)]); return cv2.warpAffine(im, cv2.getRotationMatrix2D((m / 2, m * .6), 13, 1), (m, m), flags=cv2.INTER_LINEAR)


def cal17(t, T, push=0.0):
    """the same date, ninety-six years later"""
    fr = grad(H, W, (44, 40, 44), (22, 20, 26)); u = ease((t - T) / .7); w, h = (620, 640) if not V else (760, 760); X, Y = W * .5 if V else W * .60, H * (.50 if not V else .50); x0, y0 = int(X - w / 2), int(Y - h / 2)
    cv2.rectangle(fr, (x0 + 14, y0 + 18), (x0 + w + 14, y0 + h + 18), (12, 11, 14), -1)
    def page(y, paper, ink): 
        im = np.zeros((h, w, 3), np.uint8); im[:] = paper; cv2.rectangle(im, (0, 0), (w, 120), (186, 40, 36), -1); blit_(im, text_spr('ИЮНЬ · JUNE', 'osw', 62, (255, 255, 255), 700), w // 2, 18); blit_(im, text_spr('28', 'osw', 330 if not V else 420, ink, 700), w // 2, 110 if not V else 116); blit_(im, text_spr(y, 'osw', 84, (186, 40, 36), 700), w // 2, h - 128); return im
    old, new = art('cp0', lambda: page('1940', (226, 206, 166), (70, 58, 46))), art('cp1', lambda: page('2036', (240, 240, 238), (26, 30, 40))); fr[y0:y0 + h, x0:x0 + w] = new if u > 0 else old
    if 0 < u < 1: q = cv2.warpPerspective(old, cv2.getPerspectiveTransform(np.float32([(0, 0), (w, 0), (w, h), (0, h)]), np.float32([(0, 0), (w, 0), (w - 60 * u, max(8, h * (1 - u))), (60 * u, max(8, h * (1 - u)))])), (w, h)); m = q.max(2, keepdims=True) > 0; r = fr[y0:y0 + h, x0:x0 + w]; fr[y0:y0 + h, x0:x0 + w] = np.where(m, (q * (1 - .4 * u)).astype(np.uint8), r)
    [cv2.circle(fr, (int(x0 + w * (i + .5) / 8), y0 - 2), 15, (150, 154, 162), 6, cv2.LINE_AA) for i in range(8)]; return _push(fr, push, .5)


def dots17(t, T, push=0.0):
    """4,000 people, one light each; 871 go out"""
    fr = grad(H, W, (14, 18, 32), (8, 10, 18)); glow = np.zeros_like(fr); nx, ny = (100, 40) if not V else (80, 50); x0, y0, sx, sy = (190, 330, 15.5, 15.0) if not V else (82, 740, 11.6, 10.6); s = art('dt', lambda: np.random.default_rng(871).permutation(4000)); u = ease((t - T) / 2.6); off = int(871 * u); a0 = int(4000 * min(1, .25 + (t - S('n49') + .2) / 1.6))
    for i in range(4000):
        q = divmod(i, nx)
        if i > a0: break
        dead = s[i] < off; c = (52, 56, 70) if dead else (255, 214, 130); x, y = int(x0 + sx * q[1]), int(y0 + sy * q[0]); cv2.circle(fr, (x, y), 4 if not V else 3, c, -1, cv2.LINE_AA); (not dead and i % 3 == 0) and cv2.circle(glow, (x, y), 9, (70, 50, 20), -1)
    return _push(fin(fr, glow, 5), push * .5, .5)
