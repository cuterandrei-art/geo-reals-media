# ================================================================== drawn scenes of episode 18: the base in the snow, the weatherman, the chess board, the cook of 1944, the war game, the three bears, the kitchen in Constanța, the letter of 1939, the port and the scale
CHD = 11.0      # seconds from the first answer to the end of the game (set in places18.py)
PARK = ((70, 96, 122), (92, 104, 84), (112, 96, 78), (84, 92, 112), (120, 78, 66)); SNOW, SNSH, BEARC = (230, 237, 246), (178, 198, 224), (236, 222, 184)


def _fnt(size): return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', size)


def _bust18(kind):
    im = np.zeros((1120, 840, 3), np.uint8); m = np.zeros((1120, 840, 3), np.uint8); sk = {'semyon': (214, 164, 136), 'femke': (228, 184, 158), 'mihai': (208, 162, 132)}.get(kind, SKIN)
    def g(q, c): pg(im, q, c, 0, 0, 2); pg(m, q, (255, 255, 255), 0, 0, 2)
    def c_(a, b, r, c): ci(im, a, b, r, c, 0, 0, 2); ci(m, a, b, r, (255, 255, 255), 0, 0, 2)
    def l_(a, b, c, w): li(im, a, b, c, w, 0, 0, 2); li(m, a, b, (255, 255, 255), w, 0, 0, 2)
    coat = dict(semyon=(158, 58, 52), komm=(74, 88, 78), femke=(242, 120, 34), mihai=(62, 84, 108), minister=(44, 50, 66))[kind]
    g([(80, 560), (92, 340), (142, 280), (244, 280), (296, 340), (312, 560)], coat); g([(262, 340), (396, 446), (386, 488), (244, 424)], mul(coat, .82)); c_(396, 458, 24, sk); g([(172, 240), (228, 240), (232, 292), (168, 292)], mul(sk, .92)); c_(200, 192, 62, sk); g([(256, 186), (274, 206), (256, 212)], sk)
    if kind == 'semyon':
        g([(146, 214), (262, 220), (258, 262), (226, 290), (180, 286), (152, 254)], (206, 206, 210)); g([(214, 218), (262, 214), (268, 230), (214, 236)], (224, 224, 228)); g([(130, 178), (134, 128), (172, 98), (232, 98), (264, 130), (270, 172)], (52, 92, 128)); g([(126, 160), (272, 154), (274, 182), (126, 188)], (232, 226, 210)); c_(200, 92, 20, (232, 226, 210)); g([(140, 278), (252, 278), (246, 312), (146, 312)], mul(coat, .78))
        for q in range(5): [g([(100 + 34 * j + (17 if q % 2 else 0), 340 + 40 * q), (110 + 34 * j + (17 if q % 2 else 0), 330 + 40 * q), (120 + 34 * j + (17 if q % 2 else 0), 340 + 40 * q), (110 + 34 * j + (17 if q % 2 else 0), 350 + 40 * q)], (232, 226, 210)) for j in range(6)]
    if kind == 'komm':
        g([(124, 180), (128, 118), (170, 92), (236, 92), (270, 118), (276, 176)], (96, 90, 84)); g([(126, 140), (272, 140), (274, 184), (124, 188)], (126, 118, 108)); c_(236, 150, 10, (200, 40, 36)); g([(128, 176), (152, 180), (156, 240), (138, 246)], (112, 104, 96)); g([(96, 330), (148, 284), (164, 300), (116, 346)], (150, 160, 120)); g([(170, 286), (200, 316), (234, 286), (226, 340), (180, 340)], (150, 156, 130)); g([(194, 306), (210, 306), (212, 380), (202, 392), (192, 380)], (40, 46, 34)); l_((222, 184), (262, 180), (60, 48, 42), 7)
    if kind == 'femke':
        g([(134, 226), (128, 150), (170, 106), (240, 108), (266, 156), (220, 150), (178, 170), (166, 236), (172, 300), (140, 306)], (226, 190, 110)); g([(120, 158), (130, 112), (170, 84), (236, 84), (270, 116), (290, 150), (290, 162), (120, 166)], (246, 246, 244)); [g([(92, 400 + 80 * q), (302, 400 + 80 * q), (304, 426 + 80 * q), (90, 426 + 80 * q)], (236, 240, 214)) for q in range(2)]; g([(130, 292), (156, 282), (150, 560), (122, 560)], (236, 240, 214)); g([(238, 282), (262, 296), (274, 560), (246, 560)], (236, 240, 214))
    if kind == 'mihai':
        g([(214, 214), (264, 210), (272, 228), (238, 236), (212, 232)], (150, 146, 144)); g([(136, 200), (134, 170), (156, 160), (160, 214), (148, 226)], (140, 136, 136)); g([(128, 172), (136, 128), (176, 108), (240, 110), (268, 140), (304, 166), (300, 176), (128, 178)], (52, 56, 66)); g([(158, 280), (200, 324), (240, 280)], (214, 208, 190))
    if kind == 'minister':
        g([(136, 206), (130, 146), (172, 110), (238, 112), (264, 152), (200, 146), (170, 176), (160, 216)], (58, 46, 42)); g([(166, 282), (202, 362), (238, 282)], (232, 234, 238)); g([(194, 300), (212, 300), (214, 372), (203, 384), (192, 372)], (60, 90, 160)); r = np.random.default_rng(3)
        for _ in range(170): a, b = 90 + 210 * r.random(), 285 + 270 * r.random() ** 1.7; w = abs(a - 195) < (105 if b > 340 else 60); w and c_(a, b, 1.5 + 4.5 * r.random(), (168, 164, 160))
        [c_(150 + 100 * r.random(), 118 + 24 * r.random(), 3, (168, 164, 160)) for _ in range(16)]
    return np.dstack([im, m[..., 0]])


for _k in ('semyon', 'komm', 'femke', 'mihai', 'minister'): art('B' + _k, lambda: _bust18(_k))


# ---- outside, in the snow
def _arctic():
    gy = gyo(.66, .56); im = grad(H, W, (112, 164, 210), (226, 234, 240)); im = light(im, W * .80, gy - H * .10, W * .22, W * .22, (255, 226, 170), .16); cv2.circle(im, (int(W * .80), int(gy - H * .085)), 34, (255, 248, 226), -1, cv2.LINE_AA); r = np.random.default_rng(8)
    for q, c, a in ((0, (186, 204, 224), .11), (1, (206, 220, 236), .065)): p = [(x, int(gy - H * a * (.55 + .30 * math.sin(x * .0042 + q * 2) + .20 * math.sin(x * .011 + q)))) for x in range(0, W + 20, 20)]; cv2.fillPoly(im, [np.array(p + [(W, H), (0, H)])], c, cv2.LINE_AA)
    im[gy:] = grad(H - gy, W, (214, 226, 240), (240, 244, 250))
    for _ in range(90): u = r.random() ** 1.5; y = gy + 6 + (H - gy) * u; x = W * r.random(); w = 30 + 220 * u * r.random(); cv2.line(im, (int(x), int(y)), (int(x + w), int(y - 3)), (196, 212, 232), 2, cv2.LINE_AA)
    return im


def trefoil(fr, glow, x, y, s, flagt=0.0):
    """the base: three wings in white, blue and red, a glass dome in the middle"""
    W_h, B_, R_c = (240, 242, 246), (48, 92, 178), (204, 52, 46)
    pg(fr, [(-480, 6), (480, 6), (430, 24), (-420, 24)], SNSH, x, y, s); [pg(fr, [(q - 7, 0), (q + 7, 0), (q + 7, -44), (q - 7, -44)], (86, 96, 112), x, y, s) for q in range(-430, 431, 72)]
    for d in (-1, 1):
        for a0, a1, c in ((0, 1, W_h), (.34, .67, B_), (.67, 1, R_c)): h = lambda u, v: -186 + 146 * v + 10 * u * (1 - v); pg(fr, [(60, h(0, a0)), (450, h(1, a0)), (450, h(1, a1)), (60, h(0, a1))], mul(c, .92 if d < 0 else 1), x, y, s, d)
        [pg(fr, [(q, -168), (q + 26, -168), (q + 26, -146), (q, -146)], (60, 80, 104), x, y, s, d) for q in range(150, 430, 46)]
    pg(fr, [(-128, -30), (128, -30), (150, -210), (-150, -210)], W_h, x, y, s); pg(fr, [(-136, -90), (136, -90), (143, -148), (-143, -148)], B_, x, y, s); pg(fr, [(-128, -30), (128, -30), (136, -90), (-136, -90)], R_c, x, y, s); [pg(fr, [(q, -196), (q + 32, -196), (q + 32, -164), (q, -164)], (255, 226, 160), x, y, s) for q in range(-122, 110, 48)]
    cv2.ellipse(fr, (int(x), int(y - 210 * s)), (int(104 * s), int(70 * s)), 0, 180, 360, (120, 156, 186), -1, cv2.LINE_AA); [cv2.ellipse(fr, (int(x), int(y - 210 * s)), (int(104 * s * abs(math.cos(q))), int(70 * s)), 0, 180, 360, (220, 232, 242), 3, cv2.LINE_AA) for q in (0, .7, 1.1)]; li(fr, (0, -280), (0, -400), (90, 98, 112), 8, x, y, s); rusflag(fr, int(x), int(y - 400 * s), .55 * s, flagt)
    li(fr, (-330, -186), (-330, -330), (90, 98, 112), 10, x, y, s); [pg(fr, [(-330, -318), (-330 + dd * 58, -346), (-330 + dd * 58, -290)], (120, 128, 140), x, y, s) for dd in (-1, 1)]


def skidoo(fr, x, y, s, c, t, i=0, d=1, two=False, spray=1.0):
    y = y + 5 * s * math.sin(t * 13 + i * 2.1); r = np.random.default_rng(int(t * 30) * 31 + i)
    if spray: [ci(fr, -150 - 190 * r.random(), -6 - 86 * r.random(), 7 + 17 * r.random(), (250, 252, 255), x, y, s, d) for _ in range(9)]
    pg(fr, [(-130, 0), (20, 0), (34, -20), (-120, -26)], (38, 42, 52), x, y, s, d); li(fr, (40, -2), (150, -4), (60, 66, 78), 9, x, y, s, d); li(fr, (150, -4), (168, -20), (60, 66, 78), 9, x, y, s, d); li(fr, (70, -40), (110, -6), (60, 66, 78), 8, x, y, s, d); pg(fr, [(-124, -26), (10, -24), (120, -34), (96, -76), (44, -94), (20, -58), (-118, -58)], c, x, y, s, d); pg(fr, [(44, -94), (60, -126), (74, -124), (84, -80)], (170, 200, 222), x, y, s, d)
    for q in ((0, -62) if two else (0,)):
        p = PARK[(i + (2 if q else 0)) % 5]; li(fr, (-28 + q, -64), (24 + q, -72), mul(p, .55), 24, x, y, s, d); li(fr, (24 + q, -72), (30 + q, -30), mul(p, .5), 20, x, y, s, d); pg(fr, [(-52 + q, -62), (-42 + q, -156), (-14 + q, -174), (16 + q, -156), (0 + q, -62)], p, x, y, s, d); li(fr, (-6 + q, -148), (52 + q, -104), mul(p, .8), 16, x, y, s, d); ci(fr, 0 + q, -192, 25, mul(p, .74), x, y, s, d); ci(fr, 10 + q, -190, 16, SKIN, x, y, s, d); li(fr, (4 + q, -196), (26 + q, -196), (30, 34, 44), 9, x, y, s, d)


def bear(fr, x, y, s, d=1, ph=0.0, c=BEARC, run=0.0, up=0.0):
    k = mul(c, .84); b = 14 * run
    for i, q in enumerate((-78, -48, 44, 76)): z = math.sin(ph + i * 1.7) * (8 + 22 * run); li(fr, (q, -64), (q + z, 0), k if i % 2 else c, 30, x, y, s, d)
    cv2.ellipse(fr, (int(x), int(y - 96 * s)), (int(120 * s), int(56 * s)), 0, 0, 360, c, -1, cv2.LINE_AA); pg(fr, [(70, -140), (118, -152 - 40 * up), (150, -120 - 40 * up), (90, -76)], c, x, y, s, d); hx, hy = 140, -138 - 44 * up; ci(fr, hx, hy, 34, c, x, y, s, d); pg(fr, [(hx + 14, hy - 20), (hx + 62, hy + 2), (hx + 58, hy + 18), (hx + 8, hy + 28)], c, x, y, s, d); ci(fr, hx + 60, hy + 5, 7, (30, 28, 30), x, y, s, d); ci(fr, hx + 22, hy - 8, 4.5, (30, 28, 30), x, y, s, d); ci(fr, hx - 14, hy - 30, 11, k, x, y, s, d); cv2.ellipse(fr, (int(x), int(y + 4 * s)), (int(140 * s), int(11 * s)), 0, 0, 360, SNSH, -1, cv2.LINE_AA) if False else None


def back_(fr, x, y, s, c):
    """a person in a winter coat, seen from behind"""
    pg(fr, [(-24, 0), (-22, -80), (22, -80), (24, 0), (5, 0), (0, -60), (-5, 0)], mul(c, .5), x, y, s); pg(fr, [(-36, -66), (-40, -170), (-22, -206), (22, -206), (40, -170), (36, -66)], c, x, y, s); [li(fr, (dd * 34, -186), (dd * 46, -96), mul(c, .82), 17, x, y, s) for dd in (-1, 1)]; ci(fr, 0, -224, 27, mul(c, .8), x, y, s); ci(fr, 0, -224, 27, mul(c, .8), x, y, s)


def ice18(t, kind='wide', push=0.0, T=0.0):
    fr = art('arc', _arctic).copy(); glow = np.zeros_like(fr); gy = gyo(.66, .56); s = 1.05 if not V else .74; bx, by = (W * .40, gy + 90) if not V else (W * .50, gy + 70)
    if kind == 'ride': bx = W * (.24 if not V else .34)
    trefoil(fr, glow, bx, by, s if kind != 'ride' else .8 * s, t)
    r = np.random.default_rng(2)
    if kind == 'ride':
        sp = 330 * (1 if not V else .7)
        for row, (yy, z) in enumerate(((.10, .50), (.17, .72), (.27, 1.02)) if not V else ((.045, .44), (.085, .60), (.135, .80))):
            n = 6 if not V else 5; w = W + 700
            for i in range(n): x = (i * w / n + 190 * row + 60 * r.random() + t * sp * (.8 + .4 * row)) % w - 340; skidoo(fr, x, gy + H * yy, z, ((206, 60, 48), (52, 96, 176), (236, 180, 60))[(i + row) % 3], t, i + row * 7, 1, (i + row) % 2 == 0)
    if kind == 'two':
        u = (t - T) * (190 if not V else 100); skidoo(fr, bx + 250 * s + u * .9, gy + H * (.17 if not V else .09), 1.0 if not V else .74, (52, 96, 176), t, 3, 1, True)
        for i in range(26): ci(fr, 0, 0, 4, (168, 188, 214), bx + 250 * s + u * .9 * i / 26, gy + H * (.172 if not V else .092))
    if kind == 'wide':
        for i in range(3): x = W * (.70 + .07 * i) if not V else W * (.30 + .22 * i); stander(fr, x, gy + H * (.23 if not V else .13), .72, PARK[i], (1, -1, 1)[i], mul(PARK[i], .74), mul(PARK[i], .5))
    for i in range(70): x = (W * r.random() + t * (40 + 60 * r.random())) % W; y = (H * r.random() + t * (24 + 40 * r.random())) % H; cv2.circle(fr, (int(x), int(y)), 1 + int(2.6 * r.random()), (252, 253, 255), -1, cv2.LINE_AA)
    return _push(fin(fr, glow, 8), push, .56)


def sat18(t, T0, T1, T2, push=0.0):
    """from space: the base like a clover, the dots drive to the old station; at T2 two more"""
    im = art('sat', _sat); fr = im.copy(); glow = np.zeros_like(fr); (bx, by), (ox, oy) = satp(); r = np.random.default_rng(18); u = min(1, max(0, (t - T0) / max(.5, T1 - T0)))
    for i in range(150):
        a, b, q = r.normal() * 46, r.normal() * 34, r.random(); k = min(1, max(0, u * 1.35 - .35 * q)) if i < 148 else min(1, max(0, (t - T2) / 1.6)) * .30
        if i >= 148 and t < T2: continue
        k = ease(k); x = bx + (ox + a - bx) * k; y = by + (oy + b - by) * k + 60 * math.sin(k * math.pi) * (q - .5) + 40 * math.sin(k * math.pi); c = (214, 40, 34) if i < 148 else (235, 140, 20); cv2.circle(fr, (int(x), int(y)), 5 if i < 148 else 9, c, -1, cv2.LINE_AA)
        if i >= 148: cv2.circle(fr, (int(x), int(y)), int(18 + 14 * ((t * 1.4) % 1)), c, 3, cv2.LINE_AA)
    fr = _push(fr, push, .5); m = 60; c = (40, 52, 74); L = 70; q = [(m, H * .13 if V else m + 40), (W - m, H * .13 if V else m + 40), (m, H - (H * .335 if V else m + 40)), (W - m, H - (H * .335 if V else m + 40))]
    [(cv2.line(fr, (int(a), int(b)), (int(a + dx * L), int(b)), c, 4), cv2.line(fr, (int(a), int(b)), (int(a), int(b + dy * L)), c, 4)) for (a, b), dx, dy in zip(q, (1, -1, 1, -1), (1, 1, -1, -1))]; return fr


def satp(): return ((W * .24, H * .50), (W * .64, H * .74)) if not V else ((W * .28, H * .565), (W * .74, H * .475))


def _sat():
    r = np.random.default_rng(4); n = sum(cv2.resize(r.random((H // q + 2, W // q + 2)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC) * a for q, a in ((340, .5), (120, .3), (40, .2)))[..., None]; im = (np.array([208, 220, 236], np.float32) * (.84 + .28 * n)).clip(0, 255).astype(np.uint8); (bx, by), (ox, oy) = satp(); p = [(x, int(H * (.24 if not V else .30) + 40 * math.sin(x * .006) + 22 * math.sin(x * .019))) for x in range(0, W + 20, 20)]; cv2.fillPoly(im, [np.array(p + [(W, 0), (0, 0)])], (44, 66, 96), cv2.LINE_AA)
    for _ in range(46): x, y = W * r.random(), H * (.20 if not V else .27) * r.random(); cv2.ellipse(im, (int(x), int(y)), (int(10 + 44 * r.random()), int(6 + 18 * r.random())), int(180 * r.random()), 0, 360, (222, 232, 242), -1, cv2.LINE_AA)
    cv2.line(im, (int(bx - 260), int(by + 150)), (int(bx + 330), int(by + 220)), (150, 158, 170), 26, cv2.LINE_AA); cv2.line(im, (int(bx - 240), int(by + 152)), (int(bx + 310), int(by + 218)), (240, 240, 240), 2, cv2.LINE_AA)
    for a, c in ((-90, (240, 242, 246)), (30, (48, 92, 178)), (150, (204, 52, 46))): q = math.radians(a); e = (int(bx + 62 * math.cos(q)), int(by + 62 * math.sin(q))); cv2.line(im, (int(bx + 6), int(by + 10)), (e[0] + 6, e[1] + 10), (150, 168, 194), 40, cv2.LINE_AA); cv2.line(im, (int(bx), int(by)), e, c, 38, cv2.LINE_AA)
    cv2.circle(im, (int(bx), int(by)), 26, (120, 156, 186), -1, cv2.LINE_AA); [pg(im, [(-34, -14), (34, -14), (34, 14), (-34, 14)], (110, 92, 74), ox + a, oy + b, z) for a, b, z in ((-110, -60, 1), (-60, -96, .7), (96, 70, .8))]; return im


# ---- the old German station
def _ruin(im, x, y, s):
    c = (104, 82, 62); pg(im, [(-200, 0), (190, 0), (190, -110), (110, -96), (60, -150), (-200, -138)], c, x, y, s); [li(im, (-200, -26 * q), (190, -26 * q), mul(c, .7), 4, x, y, s) for q in range(1, 5)]; pg(im, [(-70, 0), (-10, 0), (-10, -92), (-70, -92)], (40, 34, 32), x, y, s); pg(im, [(60, -44), (120, -44), (120, -88), (60, -88)], (40, 34, 32), x, y, s); pg(im, [(-230, -132), (-40, -206), (74, -146), (60, -138), (-40, -184), (-214, -120)], mul(c, .8), x, y, s); li(im, (250, 10), (236, -330), (84, 70, 58), 11, x, y, s); [li(im, (238, -316 + 60 * q), (300 - 30 * q, -300 + 60 * q), (84, 70, 58), 7, x, y, s) for q in range(2)]; pg(im, [(-240, 6), (230, 6), (200, -16), (120, -4), (20, -18), (-90, -4), (-200, -20)], SNOW, x, y, s)
    [pg(im, [(a - 20, 14), (a + 20, 14), (a + 20, -34), (a - 20, -34)], (92, 60, 44), x, y, s) for a in (-280, -236)]


def old18(t, kind='look', push=0.0, T=0.0):
    fr = art('arc', _arctic).copy(); glow = np.zeros_like(fr); gy = gyo(.66, .56); s = 1.0 if not V else .72; r = np.random.default_rng(6)
    if kind in ('look', 'talk'):
        _ruin(fr, W * (.24 if not V else .32), gy + 60 * s, 1.25 * s)
        if kind == 'look':
            sw = 1 if (t * .55) % 2 < 1 else -1
            for row, (yy, z) in enumerate(((.07, .52), (.13, .68), (.215, .92)) if not V else ((.035, .40), (.07, .52), (.115, .68))):
                n = (22, 17, 12)[row] if not V else (13, 10, 7)[row]
                for i in range(n): x = W * (.04 + .94 * (i + .5 * (row % 2)) / n) + 16 * r.normal(); q = r.random(); d = sw if q < .72 else -sw; p = PARK[(i * 3 + row) % 5]; (row == 0 and x < W * .42) or stander(fr, x, gy + H * yy, z, p, d, mul(p, .74), mul(p, .5), arm=(38, -268) if q > .86 else None)
        else:
            for x, k, d in ((.42, 'komm', 1), (.80, 'semyon', -1)) if not V else ((.23, 'komm', 1), (.79, 'semyon', -1)): bust(fr, k, W * x, H * (.99 if not V else .665), H * (.78 if not V else .285), d)
    if kind in ('bears', 'run'):
        cv2.rectangle(fr, (0, gy - 4), (W, gy + 30), (92, 130, 168), -1); [cv2.ellipse(fr, (int((W * r.random())), int(gy + 14)), (int(30 + 90 * r.random()), 9), 0, 0, 360, (236, 242, 248), -1, cv2.LINE_AA) for _ in range(12)]
        k = fade_in(t, T, .4) if kind == 'bears' else 1; run = 1.0 if kind == 'run' else 0.0; X = W * (.42 if not V else .46) + (0 if not run else (t - T) * 150); y = gy + H * (.20 if not V else .115); z = 1.5 if not V else 1.02; ph = t * (3 if not run else 14); X += 14 * (t - T) if not run else 0; bear(fr, X, y, z, 1, ph, run=run, up=0 if run else .5 + .5 * math.sin(t * .8))
        for i in range(3): a = fade_in(t, T + (.9 + .55 * i if kind == 'bears' else 0), .25); a > .5 and bear(fr, X - (290 + 150 * i) * z * .82, y + (12 + 14 * (i % 2)) * z - 16 * z * abs(math.sin(t * 5 + i * 1.4)) * (1 if i == 1 or run else .3), z * .46, 1, ph * 1.4 + i, run=run, up=.4)
    if kind in ('back', 'flash'):
        k = max(0.0, t - T) if kind == 'flash' else 0.0; f = min(1, k / .18) if k > 0 else 0.0
        by, bz = gy + (52 if not V else 40), .56 if not V else .42; run = 1 if k > .8 else 0; bx = W * .52 + (90 * (k - .8) if run else 0)
        if f > 0:                                          # light from behind the camera: the snow is white, the shadows run away from us
            fr = (fr.astype(np.float32) * (1 - .55 * f) + np.array([255, 250, 238], np.float32) * .55 * f).astype(np.uint8)
        P_ = []
        for row, (yy, z) in enumerate(((.10, .62), (.19, .92), (.33, 1.36)) if not V else ((.045, .46), (.085, .66), (.14, .96))):
            n = (17, 12, 8)[row] if not V else (14, 10, 7)[row]; P_ += [(W * (.03 + .96 * (i + .5 * (row % 2)) / n) + 12 * r.normal(), gy + H * yy, z, PARK[(i * 2 + row) % 5]) for i in range(n)]
        P_ = [q for q in P_ if abs(q[0] - W * (.50 if not V else .48)) > (W * (.185 if not V else .25) * (1 - .55 * (q[2] > (1.2 if not V else .9))))]
        if f > 0:
            sh = fr.copy(); [cv2.fillPoly(sh, [np.array([(x - 26 * z, y), (x + 26 * z, y), (x + (W * .5 - x) * -.10 + 14 * z, gy + 8), (x + (W * .5 - x) * -.10 - 14 * z, gy + 8)]).astype(np.int32)], (120, 132, 156), cv2.LINE_AA) for x, y, z, _ in P_ if y > gy + 60]; fr = cv2.addWeighted(sh, .8 * f, fr, 1 - .8 * f, 0)
        bear(fr, bx, by, bz, 1, t * (3 if not run else 14), run=run, up=.3, c=BEARC if not f else mul(BEARC, .9)); [bear(fr, bx - (92 + 44 * i) * (bz / .34), by + 9 * i, bz * .46, 1, t * 4 + i, run=run, c=BEARC if not f else mul(BEARC, .9)) for i in range(3)]
        for x, y, z, p in P_: back_(fr, x, y, z, p)
        if k > .22: w = min(1, (k - .22) / .3) * math.exp(-max(0, k - 1.0) * 1.25); fr = (fr.astype(np.float32) * (1 - w) + np.array([255, 253, 246], np.float32) * w).astype(np.uint8)
    if kind == 'column':
        k = max(0.0, t - T); X = W * (.60 if not V else .56); hh = H * (.34 if not V else .22) * (.55 + .45 * ease(k / 7)); c = (176, 170, 166)
        ly = np.zeros_like(fr); mk = np.zeros((H, W), np.uint8); hc = 1.0 if not V else .74
        def puff(a, b, rr, cc): cv2.circle(ly, (int(a), int(b)), int(rr), cc, -1, cv2.LINE_AA); cv2.circle(mk, (int(a), int(b)), int(rr), 255, -1, cv2.LINE_AA)
        for q in range(26): u = q / 25; puff(X + 5 * math.sin(q * 1.1 + t * .4), gy - hh * u, (30 + 60 * (1 - u) ** 5 + 16 * u) * hc, mul((222, 212, 204), .84 + .10 * math.sin(q * .9)))
        for q in range(30): a = q * 2.4; rr = .25 + .75 * math.sqrt(q / 30); puff(X + 165 * hc * rr * math.cos(a) , gy - hh - 44 * hc - 58 * hc * rr * math.sin(a), (64 - 14 * rr) * hc, mul((236, 226, 216), .80 + .20 * (.5 + .5 * math.sin(a))))
        [puff(X + dd * (60 + 46 * q) * hc, gy - 6 - 10 * hc * math.sin(q), (34 - 3 * q) * hc, (226, 222, 222)) for q in range(6) for dd in (-1, 1)]
        ly = cv2.GaussianBlur(ly, (0, 0), 7); m_ = cv2.GaussianBlur(mk, (0, 0), 7).astype(np.float32)[..., None] / 255; fr = (fr * (1 - m_) + ly).clip(0, 255).astype(np.uint8)
        for i in range(12 if not V else 7): x = W * (.05 + .90 * i / (11 if not V else 6)); p = PARK[(i * 2) % 5]; back_(fr, x, gy + H * (.33 if not V else .14) + 10 * (i % 2), (1.30 if not V else .92), p)
    for i in range(60): x = (W * r.random() + t * (40 + 60 * r.random())) % W; y = (H * r.random() + t * (24 + 40 * r.random())) % H; cv2.circle(fr, (int(x), int(y)), 1 + int(2.6 * r.random()), (252, 253, 255), -1, cv2.LINE_AA)
    return _push(fin(fr, glow, 8), push, .56)


# ---- rooms with a desk
def _room(wall, floor, win, snow=False):
    im = grad(H, W, wall, mul(wall, .72)); ty = gyo(.80, .635); x0, y0, x1, y1 = (int(W * .60), int(H * .20), int(W * .92), int(H * .58)) if not V else (int(W * .56), int(H * .39), int(W * .94), int(H * .52)); im[y0:y1, x0:x1] = grad(y1 - y0, x1 - x0, *win)
    if snow: cv2.rectangle(im, (x0, int(y1 - (y1 - y0) * .30)), (x1, y1), (236, 242, 248), -1)
    else: r = np.random.default_rng(5); [pg(im, [(-26, 0), (26, 0), (0, -90 - 60 * r.random())], mul((40, 74, 56), .8 + .4 * r.random()), x0 + (x1 - x0) * (i + .5) / 9, y1, .95 if not V else .8) for i in range(9)]
    cv2.rectangle(im, (x0, y0), (x1, y1), (222, 216, 204), 14); cv2.line(im, ((x0 + x1) // 2, y0), ((x0 + x1) // 2, y1), (222, 216, 204), 9); cv2.rectangle(im, (0, ty), (W, H), floor, -1); cv2.rectangle(im, (0, ty), (W, ty + 12), mul(floor, 1.4), -1); return im


def radio18(fr, glow, x, y, s, t, on=1.0):
    pg(fr, [(-190, 0), (190, 0), (190, -170), (-190, -170)], (58, 66, 72), x, y, s); pg(fr, [(-176, -96), (60, -96), (60, -156), (-176, -156)], (18, 40, 34), x, y, s); q = [(-172 + 6 * i, -126 + (22 * math.sin(i * .9 + t * 13) * math.exp(-((i - 19) / 9) ** 2) * on)) for i in range(39)]; cv2.polylines(fr, [np.array([(x + a * s, y + b * s) for a, b in q]).astype(np.int32)], False, (120, 240, 170), 3, cv2.LINE_AA); [ci(fr, 104 + 52 * i, -126, 20, (176, 182, 186), x, y, s) for i in range(2)]; [li(fr, (104 + 52 * i, -126), (104 + 52 * i + 12 * math.cos(t * .3 + i), -126 + 12 * math.sin(t * .3 + i)), (40, 44, 50), 5, x, y, s) for i in range(2)]; [li(fr, (-170, -20 - 14 * j), (40, -20 - 14 * j), (40, 46, 52), 5, x, y, s) for j in range(5)]; ci(fr, 120, -50, 10, (235, 70, 50) if on > .3 and (t * 2) % 1 < .6 else (90, 40, 36), x, y, s); on > .3 and cv2.circle(glow, (int(x + 120 * s), int(y - 50 * s)), int(40 * s), (110, 26, 18), -1)


def mic18(fr, x, y, s): cv2.ellipse(fr, (int(x), int(y)), (int(60 * s), int(12 * s)), 0, 0, 360, (40, 44, 52), -1, cv2.LINE_AA); li(fr, (0, 0), (0, -150), (70, 76, 86), 12, x, y, s); li(fr, (0, -150), (-40, -200), (70, 76, 86), 12, x, y, s); cv2.ellipse(fr, (int(x - 54 * s), int(y - 222 * s)), (int(30 * s), int(42 * s)), -38, 0, 360, (150, 156, 166), -1, cv2.LINE_AA); [li(fr, (-80 + 8 * q, -232 + 12 * q), (-46 + 8 * q, -252 + 12 * q), (96, 102, 112), 4, x, y, s) for q in range(4)]


def board3(fr, x, y, s, r_=5):
    """a small chess board on the desk, from the side"""
    pg(fr, [(-120, 0), (120, 0), (84, -46), (-84, -46)], (214, 184, 140), x, y, s); [pg(fr, [(-120 + 30 * i + 4.5 * j, -5.75 * j), (-90 + 30 * i + (4.5 - 1.1) * j, -5.75 * j), (-90 + 30 * i + 3.4 * (j + 1), -5.75 * (j + 1)), (-120 + 30 * i + 4.5 * (j + 1), -5.75 * (j + 1))], (120, 84, 58), x, y, s) for i in range(8) for j in range(8) if (i + j) % 2 == 0]; r = np.random.default_rng(r_)
    for i in range(12): a, b, c = -92 + 184 * r.random(), -4 - 36 * r.random(), (240, 234, 220) if i % 2 else (40, 34, 34); h = 18 + 18 * r.random(); pg(fr, [(-7, 0), (7, 0), (3, -h), (-3, -h)], c, x + a * s, y + b * s, s); ci(fr, 0, -h - 4, 6, c, x + a * s, y + b * s, s)


def desk18(t, kind, push=0.0, T=0.0):
    """janis = Latvia, green window; mic / cold / msg / win = Semyon's weather room, white window; office = the commander"""
    jan = kind.startswith('janis'); off = kind.startswith('office'); fr = (art('rmJ', lambda: _room((92, 104, 98), (96, 70, 52), ((150, 196, 226), (226, 226, 200)))) if jan else art('rmO', lambda: _room((128, 122, 108), (84, 58, 42), ((206, 222, 238), (236, 242, 248)), True)) if off else art('rmS', lambda: _room((92, 122, 144), (112, 92, 74), ((206, 222, 238), (236, 242, 248)), True))).copy(); glow = np.zeros_like(fr); ty = gyo(.80, .635); s = 1.0 if not V else .74; bh = H * (.70 if not V else .30)
    if jan:
        bust(fr, 'janis', W * (.45 if not V else .32), ty + 6, bh); radio18(fr, glow, W * (.77 if not V else .71), ty + 34 * s, 1.35 * s, t, 1.0 if kind == 'janis' else fade_in(t, T, .3)); board3(fr, W * (.22 if not V else .46), ty + 120 * s, 1.5 * s)
    elif off:
        x0, y0 = (W * .12, H * .17) if not V else (W * .10, H * .39); z = 1.0 if not V else .8; pg(fr, [(0, 0), (190, 0), (190, 240), (0, 240)], (150, 120, 70), x0, y0, z); pg(fr, [(12, 12), (178, 12), (178, 228), (12, 228)], (196, 190, 176), x0, y0, z)     # an empty frame: no portrait
        bust(fr, 'komm', W * (.44 if not V else .34), ty + 6, bh); X, Y = W * (.66 if not V else .66), ty + 44 * s; z = .62 * s; c = (196, 34, 30); lift = fade_in(t, T, .4) if kind == 'office' else 0; pg(fr, [(-170, 0), (170, 0), (118, -124), (-118, -124)], c, X, Y, z); ci(fr, 0, -56, 47, (236, 232, 222), X, Y, z); hy = Y - 130 * lift * z; pg(fr, [(-176, -138), (-126, -168), (126, -168), (176, -138), (170, -196), (-170, -196)], mul(c, 1.08), X, hy, z)
        if kind == 'office2': u = fade_in(t, T, .8); bust(fr, 'semyon', W * (.86 if not V else .88) + (1 - u) * W * .3, ty + 6, bh * .96, -1); pg(fr, [(-110, 30), (110, 24), (120, -2), (-100, 4)], (238, 236, 228), W * (.53 if not V else .47), ty + 60 * s, s); [li(fr, (-86, 18 - 7 * j), (60, 14 - 7 * j), (120, 120, 126), 3, W * (.53 if not V else .47), ty + 60 * s, s) for j in range(3)]
    else:
        X = W * (.44 if not V else .33); talk = 7 * abs(math.sin(t * 9)) if kind == 'mic' else 0; bust(fr, 'semyon', X, ty + 6 - talk, bh); mic18(fr, W * (.655 if not V else .60), ty + 34 * s, 1.35 * s); radio18(fr, glow, W * (.84 if not V else .82), ty + 44 * s, 1.0 * s, t, 1.0 if kind in ('msg', 'mic') else .2); board3(fr, W * (.17 if not V else .22), ty + 130 * s, 1.35 * s)
        if kind == 'mic': [cv2.ellipse(fr, (int(W * (.52 if not V else .54)), int(ty - 290 * s)), (int((60 + 44 * q) * s), int((60 + 44 * q) * s)), 0, 130, 230, mul((255, 236, 180), .4 + .6 * abs(math.sin(t * 7 - q))), 6, cv2.LINE_AA) for q in range(3)] if False else None
        if kind == 'cold':
            x0, y0 = (W * .64, H * .24) if not V else (W * .60, H * .395); z = 1.0 if not V else .72; q = int((t - T) / .8) % 5
            pg(fr, [(0, 0), (500, 0), (500, 330), (0, 330)], (36, 74, 60), x0, y0, z); blit(fr, text_spr('ПОГОДА · WEATHER', 'osw', int(38 * z), (236, 240, 230), 600), x0 + 250 * z, y0 + 14 * z, 1, 'ct')
            for i, d_ in enumerate(('MON', 'TUE', 'WED', 'THU', 'FRI')): i <= max(q, 0 if t - T < 4 else 5) and (blit(fr, text_spr(d_, 'mono', int(26 * z), (200, 220, 206), 500), x0 + 40 * z, y0 + (76 + 48 * i) * z), blit(fr, text_spr('COLD', 'hand', int(50 * z), (250, 252, 246), 700), x0 + 250 * z, y0 + (62 + 48 * i) * z))
    return _push(fin(fr, glow, 7), push, .55)


def chess18(t, T_MOVE, push=0.0, big=''):
    """the board from above: white opened with the pawn to d4; the black knight answers on f6"""
    fr = grad(H, W, (62, 48, 40), (34, 26, 24)); n = 744 if not V else 536; q = n // 8; x0, y0 = (int(W * .55), 226) if not V else ((W - n) // 2, 744); glow = np.zeros_like(fr); cv2.rectangle(fr, (x0 - 26, y0 - 26), (x0 + n + 26, y0 + n + 26), (92, 62, 42), -1); [cv2.rectangle(fr, (x0 + i * q, y0 + j * q), (x0 + i * q + q, y0 + j * q + q), (226, 204, 168) if (i + j) % 2 == 0 else (150, 104, 70), -1) for i in range(8) for j in range(8)]
    gl = lambda ch, w: art(f'cg{ch}{w}{n}', lambda: _glyph(ch, q, w)); R = '♜♞♝♛♚♝♞♜'
    u = ease((t - T_MOVE) / .9); k = fade_in(t, T_MOVE, .2)
    for i in range(8):
        i == 6 or blit(fr, gl(R[i], 0), x0 + i * q, y0); blit(fr, gl('♟', 0), x0 + i * q, y0 + q); blit(fr, gl('♟', 1), x0 + i * q, y0 + (6 if i != 3 else 4) * q); blit(fr, gl(R[i], 1), x0 + i * q, y0 + 7 * q)
    if k > 0: ov = fr.copy(); [cv2.rectangle(ov, (x0 + a * q, y0 + b * q), (x0 + a * q + q, y0 + b * q + q), (250, 210, 80), -1) for a, b in ((6, 0), (5, 2))]; fr = cv2.addWeighted(ov, .45 * k, fr, 1 - .45 * k, 0)
    blit(fr, gl('♞', 0), x0 + (6 - u) * q, y0 + 2 * u * q - 40 * math.sin(u * math.pi)); return _push(fr, push * .5, .5)


def _glyph(ch, q, white):
    im = Image.new('RGBA', (q, q), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = _fnt(int(q * .82)); d.text((q / 2, q / 2), ch, font=f, anchor='mm', fill=(250, 246, 236, 255) if white else (30, 26, 28, 255), stroke_width=3, stroke_fill=(60, 44, 36, 255) if white else (210, 190, 160, 255)); return np.asarray(im).copy()


def minister18(t, push=0.0):
    """a meeting room: Moldova is on the big screen"""
    fr = grad(H, W, (24, 32, 54), (14, 18, 32)); glow = np.zeros_like(fr); w, h = (1000, 600) if not V else (860, 520); X, Y = (W - w) // 2 + (260 if not V else 0), int(H * (.18 if not V else .39)); sc = grad(h, w, (92, 90, 92), (56, 54, 58)); r = np.random.default_rng(5)
    q_ = art('mnB', lambda: cv2.resize(art('Bminister', None), (int(h * .92 * .75), int(h * .92)), interpolation=cv2.INTER_AREA)); hh, ww = q_.shape[:2]; a = q_[..., 3:4].astype(np.float32) / 255; ox = w // 2 - int(ww * .47); reg = sc[h - hh:, ox:ox + ww]; sc[h - hh:, ox:ox + ww] = (reg * (1 - a) + q_[..., :3] * a).astype(np.uint8)
    for i in range(70): x = (w * r.random() + 20 * math.sin(t * .5 + i)) % w; y = (h * r.random() + t * (20 + 34 * r.random())) % h; cv2.circle(sc, (int(x), int(y)), 1 + int(3 * r.random()), (186, 182, 178), -1, cv2.LINE_AA)
    cv2.rectangle(sc, (0, h - 54), (w, h), (12, 16, 28), -1); blit_(sc, text_spr('CHIȘINĂU · LIVE', 'mono', 28, (230, 234, 240), 500), w // 2, h - 46); sc[::3] = (sc[::3] * .9).astype(np.uint8); fr[Y:Y + h, X:X + w] = sc; cv2.rectangle(fr, (X, Y), (X + w, Y + h), (90, 104, 136), 8); cv2.rectangle(glow, (X, Y), (X + w, Y + h), (40, 44, 60), 40); gy = gyo(.98, .775)
    for i in range(11 if not V else 6): x = W * (.02 + .096 * i) if not V else W * (.03 + .19 * i); ci(fr, 0, -196, 40, (8, 11, 20), x, gy, 1.0 if not V else .9); pg(fr, [(-74, 40), (-66, -110), (-28, -152), (28, -152), (66, -110), (74, 40)], (8, 11, 20), x, gy, 1.0 if not V else .9)
    cv2.rectangle(fr, (0, gy + 20), (W, H), (8, 11, 20), -1); return _push(fin(fr, glow, 10), push, .45)


# ---- 1944
def st44(t, kind, push=0.0, T=0.0):
    s = 1.0 if not V else .74
    if kind in ('hut', 'plane', 'gone'):
        fr = art('arc', _arctic).copy(); glow = np.zeros_like(fr); gy = gyo(.66, .56); X = W * (.36 if not V else .42); y = gy + 80 * s; c = (120, 88, 62); pg(fr, [(-210, 0), (210, 0), (210, -140), (-210, -140)], c, X, y, 1.2 * s); [li(fr, (-210, -28 * q), (210, -28 * q), mul(c, .75), 4, X, y, 1.2 * s) for q in range(1, 5)]; pg(fr, [(-240, -134), (0, -234), (240, -134), (226, -120), (0, -214), (-226, -120)], SNOW, X, y, 1.2 * s); pg(fr, [(-210, -138), (0, -222), (210, -138)], mul(c, .85), X, y, 1.2 * s); [pg(fr, [(a, -50), (a + 66, -50), (a + 66, -102), (a, -102)], (255, 214, 140) if kind != 'gone' else (50, 50, 58), X, y, 1.2 * s) for a in (-170, 96)]; pg(fr, [(-36, 0), (36, 0), (36, -108), (-36, -108)], mul(c, .6) if kind != 'gone' else (30, 28, 30), X, y, 1.2 * s); li(fr, (290, 0), (290, -420), (90, 84, 80), 9, X, y, s); [li(fr, (290, -410), (290 + a, 0), (120, 116, 112), 3, X, y, s) for a in (-90, 90)]
        if kind == 'hut': [cv2.ellipse(fr, (int(X + 290 * s), int(y - 420 * s)), (int((40 + 40 * q + 20 * (t % 1)) * s),) * 2, 0, 200, 340, (120, 150, 190), 4, cv2.LINE_AA) for q in range(3)]; [stander(fr, X + a * s, y + (46 + 12 * (i % 2)) * s, .84 * s, (96, 104, 100), (1, -1, 1, -1, 1, -1)[i], (70, 74, 72), (54, 58, 60), arm=(44, -230) if i == 2 else None) for i, a in enumerate((-420, -330, 60, 420, 520, 610) if not V else (-330, -230, 90, 400))]
        if kind == 'plane':
            u = ease((t - T + 3.0) / 3.0); br = fade_in(t, T, .2); px = W * (1.25 - .52 * u) if not V else W * (1.5 - .84 * u); py = gy + (-260 + 300 * u) * s + 30 * br * s; bigplane(fr, px, py, 1.15 * s, -1, (96, 106, 112)); [li(fr, (a, 20), (a, 76), (60, 64, 70), 9, px, py, 1.15 * s) for a in ((-60, 110) if br < .5 else (110,))]; [ci(fr, a, 84, 24, (34, 36, 42), px, py, 1.15 * s) for a in ((-60, 110) if br < .5 else (110,))]
            if br > .5: ci(fr, 0, 0, 27 * s, (34, 36, 42), px - 340 * s - 240 * s * min(1, (t - T) / 1.4), py + 90 * s - 90 * s * abs(math.sin(min(1, (t - T) / 1.4) * math.pi * 2)) * (1 - min(1, (t - T) / 1.4))); [ci(fr, 0, 0, (14 + 20 * abs(math.sin(q))) * s, (250, 252, 255), px + (-160 + 34 * q) * s, py + 86 * s + 10 * math.sin(t * 9 + q)) for q in range(11)]
        if kind == 'gone': bear(fr, W * (.70 if not V else .74), y + 80 * s, 1.0 * s, -1, t * 2.4, up=.3 + .3 * math.sin(t))
        r = np.random.default_rng(3); [cv2.circle(fr, (int((W * r.random() + t * 50) % W), int((H * r.random() + t * 40) % H)), 2, (252, 253, 255), -1) for _ in range(60)]; return _push(fin(fr, glow, 8), push, .55)
    fr = grad(H, W, (104, 76, 54), (64, 46, 36)); [cv2.line(fr, (0, y), (W, y), (84, 60, 44), 4) for y in range(40, H, 74)]; ty = gyo(.74, .60); glow = np.zeros_like(fr); cv2.circle(fr, (int(W * .5), int(H * (.10 if not V else .36))), 26, (255, 226, 150), -1, cv2.LINE_AA); fr = light(fr, W * .5, H * (.40 if not V else .50), W * .42, H * (.42 if not V else .16), (255, 200, 120), .30)
    n = 9 if not V else 5; k = fade_in(t, T, .4); ve = n - 2
    for i in range(n):
        x = W * (.13 + .092 * i) if not V else W * (.12 + .19 * i); g_ = (i == ve); c = (96, 104, 100) if not g_ else (150, 150, 140); d = 1 if i < n / 2 else -1; b = 6 * abs(math.sin(t * 6 + i)) if not g_ and kind == 'eat' else 0; stander(fr, x, ty + 150 * s + b, 1.35 * s, c, d, ((150, 110, 60), (80, 60, 44), (190, 160, 100))[i % 3], arm=(44, -226 - 24 * abs(math.sin(t * 6 + i))) if not g_ else ((58, -250) if k > .5 else None))
    x = W * (.93 if not V else .5); not V and (stander(fr, x, ty + 170 * s, 1.5 * s, (238, 238, 234), -1, (150, 110, 60), arm=(70, -190)), pg(fr, [(-34, -290), (30, -290), (44, -360), (10, -380), (-40, -372), (-52, -340)], (246, 246, 244), x, ty + 170 * s, 1.5 * s, -1)); cv2.rectangle(fr, (0, ty), (W, ty + int(70 * s)), (150, 112, 76), -1); cv2.rectangle(fr, (0, ty + int(70 * s)), (W, H), (52, 38, 30), -1); [cv2.rectangle(fr, (int(a * W), ty + int(70 * s)), (int(a * W) + 34, H), (110, 80, 54), -1) for a in (.06, .92)]
    for i in range(n):
        x = W * (.13 + .092 * i) + (40 if i < n / 2 else -40) * s if not V else W * (.12 + .19 * i) + 20; cv2.ellipse(fr, (int(x), ty + int(20 * s)), (int(52 * s), int(14 * s)), 0, 0, 360, (236, 236, 230), -1, cv2.LINE_AA)
        if i == ve and k > .5: li(fr, (-30, 14), (20, 6), (240, 140, 40), 13, x, ty, s); li(fr, (20, 6), (40, -4), (80, 150, 60), 6, x, ty, s)
        else: cv2.ellipse(fr, (int(x), ty + int(12 * s)), (int(30 * s), int(14 * s)), 0, 0, 360, (186, 44, 48), -1, cv2.LINE_AA); ci(fr, 0, 4, 8, (250, 200, 60), x, ty, s)
    return _push(fin(fr, glow, 8), push, .55)


# ---- 1983
def game83(t, kind, push=0.0, T=0.0):
    fr = grad(H, W, (44, 50, 54), (22, 26, 30)); glow = np.zeros_like(fr); s = 1.0 if not V else .72
    if kind == 'report':
        x0, y0, w, h = (int(W * .55), 206, 660, 760) if not V else (int(W * .5) - 300, 744, 600, 540); fr[:] = grad(H, W, (74, 60, 48), (44, 36, 30)); cv2.rectangle(fr, (x0 + 14, y0 + 16), (x0 + w + 14, y0 + h + 16), (26, 20, 18), -1); cv2.rectangle(fr, (x0, y0), (x0 + w, y0 + h), (232, 224, 204), -1); blit(fr, text_spr('PROUD PROPHET', 'mono', 50, (40, 38, 40), 500), x0 + 40, y0 + 46); blit(fr, text_spr('JUNE 1983', 'mono', 30, (90, 84, 80), 500), x0 + 40, y0 + 116); r = np.random.default_rng(7)
        for j in range((h - 220) // 38): x = x0 + 40; [cv2.rectangle(fr, (int(x + a), y0 + 180 + 38 * j), (int(x + a + b), y0 + 204 + 38 * j), (24, 22, 24) if r.random() < .62 else (176, 168, 152), -1) for a, b in ((0, 150 + 100 * r.random()), (280, 90 + 60 * r.random()), (460, 100))]
        u = min(1, max(0, (t - T) / 2.2)); st = text_spr('SECRET', 'osw', 120, (200, 34, 30), 700); a = 1 - fade_in(t, T + 2.2, .3) * .75; blit(fr, st, x0 + w / 2, y0 + h * .52, a, 'cm'); return _push(fr, push, .5)
    ty = gyo(.60, .53); poly = [(int(W * .06), H), (int(W * .20), ty), (int(W * .80), ty), (int(W * .94), H)] if not V else [(0, int(H * .74)), (int(W * .10), ty), (int(W * .90), ty), (W, int(H * .74))]
    for i in range(9 if not V else 5):
        x = W * (.14 + .09 * i) if not V else W * (.10 + .20 * i); c = ((86, 98, 78), (62, 74, 104), (96, 96, 90))[i % 3]; stander(fr, x, ty + 150 * s, 1.42 * s, c, 1 if i < (4 if not V else 2) else -1, ((90, 64, 46), (60, 50, 46), (150, 130, 100))[i % 3], arm=(60, -176) if i % 3 == 1 else None, cap=mul(c, .8) if i % 3 == 0 else None)
    cv2.fillPoly(fr, [np.array(poly)], (40, 66, 78), cv2.LINE_AA); cv2.polylines(fr, [np.array(poly)], True, (150, 116, 76), 14, cv2.LINE_AA); M = cv2.getPerspectiveTransform(np.float32([(0, 0), (1000, 0), (1000, 500), (0, 500)]), np.float32([poly[1], poly[2], poly[3], poly[0]])); pt = lambda a, b: tuple(cv2.perspectiveTransform(np.float32([[(a, b)]]), M)[0, 0])
    for q in range(1, 10): cv2.line(fr, tuple(map(int, pt(100 * q, 0))), tuple(map(int, pt(100 * q, 500))), (52, 82, 94), 2, cv2.LINE_AA); q < 5 and cv2.line(fr, tuple(map(int, pt(0, 100 * q))), tuple(map(int, pt(1000, 100 * q))), (52, 82, 94), 2, cv2.LINE_AA)
    r = np.random.default_rng(83); p = [pt(500 + 60 * math.sin(b * .013) + 26 * math.sin(b * .05), b) for b in range(0, 501, 20)]; cv2.polylines(fr, [np.array(p).astype(np.int32)], False, (236, 220, 170), 5, cv2.LINE_AA)
    if kind != 'chain' or t < T: [(lambda x, y, z: pg(fr, [(-22, 0), (22, 0), (22, -30), (-22, -30)], (70, 130, 240) if i % 2 else (226, 70, 56), x, y, z))(*pt((250 + 180 * r.random()) if i % 2 else (580 + 190 * r.random()), 60 + 400 * r.random()), .8 * s + .5 * s * (i % 3) / 2) for i in range(22)]
    if kind == 'msg':
        for i in range(3): u = (t - T - .35 * i); x, y = pt(600 + 40 * i, 160 + 90 * i); u > 0 and (ci(fr, 0, 0, (12 + 26 * min(1, u * 3)) * s, (255, 214, 120), x, y - 10), cv2.circle(glow, (int(x), int(y)), int(80 * s), mul((210, 140, 50), .4 + .6 * math.exp(-u)), -1))
    if kind == 'chain':
        dur = max(3.0, CHD); n = int(3 * 1.9 ** min(7.2, max(0, (t - T) / dur * 7.2)))
        for i in range(min(n, 230)):
            a, b, z = 40 + 920 * r.random(), 20 + 460 * r.random(), .5 + 1.4 * min(1, i / 60) * r.random() + .4; x, y = pt(a, b); f = .75 + .25 * math.sin(t * 9 + i); ci(fr, 0, 0, 17 * z * s, (255, 226, 150) if i % 3 else (255, 150, 70), x, y - 6); cv2.circle(glow, (int(x), int(y)), int(44 * z * s), mul((190, 84, 24), f), -1)
    return _push(fin(fr, glow, 10), push, .55)


# ---- the quiet days
def quiet18(t, kind, push=0.0, T=0.0):
    s = 1.0 if not V else .78
    if kind == 'phone':
        fr = grad(H, W, (58, 74, 104), (28, 34, 54)); w, h = (420, 720) if not V else (330, 520); X, Y = (int(W * .66), 246) if not V else (int(W / 2 - w / 2), 760); v = cv2.resize(art('arc', _arctic)[int(H * .25):int(H * .95), int(W * .30):int(W * .30) + int(H * .70 * w / h) if not V else int(W * .8)], (w, h), interpolation=cv2.INTER_AREA); yb = int(h * .70); b_ = (t % 6) * 9; bear(v, w * .56 + b_, yb, .78, 1, t * 3, up=.5 + .5 * math.sin(t)); [bear(v, w * (.20 - .02 * q) + b_ + 34 * q, yb + 50 + 44 * q - 12 * abs(math.sin(t * 5 + q)), .40, 1, t * 5 + q, up=.4) for q in range(3)]; cv2.rectangle(v, (0, h - 74), (w, h), (18, 22, 30), -1); blit_(v, text_spr('FRANZ JOSEF LAND', 'mono', 26, (230, 234, 240), 500), w // 2, h - 56)
        cv2.rectangle(fr, (X - 20, Y - 40), (X + w + 20, Y + h + 40), (12, 14, 18), -1); fr[Y:Y + h, X:X + w] = v; li(fr, (X + w - 46, Y + h * .52), (X + w - 46, Y + h * .52 + 1), (255, 255, 255), 1); [cv2.circle(fr, (X + w - 44, int(Y + h * (.50 + .11 * q))), 25, (250, 250, 252), 4, cv2.LINE_AA) for q in range(3)]; pg(fr, [(-12, -4), (0, -14), (12, -4), (0, 14)], (240, 60, 70), X + w - 44, int(Y + h * .50), 1.3); r = np.random.default_rng(1)
        for i in range(9): u = (t * .5 + i / 9) % 1; ci(fr, 0, 0, 13 * (1 - u) + 2, mul((240, 70, 90), 1), X + w - 44 + 26 * math.sin(i * 2 + t * 2), Y + h * .50 - 330 * u)
        return _push(fr, push, .5)
    if kind == 'paris':
        gy = gyo(.80, .635); fr = grad(H, W, (110, 176, 226), (250, 234, 204)); r = np.random.default_rng(9); c = (214, 204, 186)
        for i in range(9 if not V else 6): x = i * W / (9 if not V else 6); w = W / (9 if not V else 6); h = H * ((.50 + .08 * r.random()) if not V else (.26 + .04 * r.random())); q = mul(c, .92 + .14 * r.random()); cv2.rectangle(fr, (int(x), int(gy - h)), (int(x + w), gy), q, -1); pg(fr, [(0, 0), (w, 0), (w - 20, -60), (20, -60)], (92, 104, 122), x, gy - h, 1); [cv2.rectangle(fr, (int(x + w * a), int(gy - h * b)), (int(x + w * a + w * .16), int(gy - h * b + h * .15)), (110, 130, 150), -1) for a in (.14, .42, .70) for b in (.90, .66)]
        [pg(fr, [(j * 40, 0), (j * 40 + 40, 0), (j * 40 + 46, 34), (j * 40 - 6, 34)], (206, 52, 46) if j % 2 else (250, 246, 238), 0, gy - H * (.20 if not V else .10), 1.0) for j in range(W // 40 + 1)]; cv2.rectangle(fr, (0, gy), (W, H), (196, 184, 166), -1); C = ((224, 96, 70), (80, 130, 190), (236, 190, 70), (120, 170, 110), (180, 110, 170))
        for i in range(6 if not V else 3):
            x, y, z = (W * (.10 + .165 * i), gy + 60 * s, 1.12 * s) if not V else (W * (.20 + .31 * i), gy + 40 * s, 1.05 * s)
            for d in (-1, 1): c_ = C[(i * 2 + (d > 0)) % 5]; X = x - d * 86 * z; b = 3 * math.sin(t * 2.4 + i + d); li(fr, (-6, -66), (44, -66), (70, 80, 110), 24, X, y, z, d); li(fr, (44, -66), (44, 0), (60, 70, 96), 20, X, y, z, d); pg(fr, [(-26, -58), (-30, -156), (-12, -178), (18, -178), (30, -152), (24, -58)], c_, X, y + b, z, d); li(fr, (8, -160), (52, -112 - 16 * abs(math.sin(t * 1.3 + i))), mul(c_, .8), 14, X, y + b, z, d); ci(fr, 4, -204, 25, SKIN, X, y + b, z, d); pg(fr, [(-24, -194), (-26, -224), (-4, -238), (24, -232), (30, -212), (0, -212), (-12, -186)], ((110, 74, 46), (50, 38, 34), (190, 150, 90))[(i + (d > 0)) % 3], X, y + b, z, d); li(fr, (-34, 0), (-34, -60), (60, 60, 66), 6, X, y, z, d)
            cv2.ellipse(fr, (int(x), int(y - 100 * z)), (int(58 * z), int(12 * z)), 0, 0, 360, (246, 244, 240), -1, cv2.LINE_AA); li(fr, (0, -94), (0, 0), (80, 84, 92), 8, x, y, z); [ci(fr, a, -112, 9, (250, 250, 250), x, y, z) for a in (-20, 22)]
        return _push(light(fr, W * .8, H * (.1 if not V else .3), W * .4, H * .3, (255, 220, 140), .25), push, .55)
    fr = grad(H, W, (26, 34, 62), (14, 18, 34)); glow = np.zeros_like(fr); gy = gyo(.78, .62); x0, y0, x1, y1 = (int(W * .62), int(H * .16), int(W * .88), int(H * .50)) if not V else (int(W * .56), int(H * .39), int(W * .92), int(H * .49)); fr[y0:y1, x0:x1] = _stars(grad(y1 - y0, x1 - x0, (16, 26, 66), (60, 76, 124)).copy(), 1, 0); cv2.circle(fr, (int(x0 + (x1 - x0) * .7), int(y0 + (y1 - y0) * .3)), 26, (240, 240, 226), -1, cv2.LINE_AA); cv2.rectangle(fr, (x0, y0), (x1, y1), (86, 96, 124), 10); X = W * .42; b = 3 * math.sin(t * 1.4)       # Rūta asleep, the phone beside her
    pg(fr, [(-420, 60), (420, 60), (420, -30), (-420, -30)], (112, 80, 60), X, gy, s); pg(fr, [(-440, 80), (-400, 80), (-400, -170), (-440, -170)], (134, 96, 70), X, gy, s); pg(fr, [(-390, -30), (-220, -30), (-230, -86), (-380, -86)], (226, 230, 240), X, gy, s); ci(fr, -290, -104, 36, SKIN, X, gy, s); pg(fr, [(-330, -96), (-332, -140), (-290, -152), (-250, -132), (-262, -118), (-306, -116), (-316, -74), (-350, -70)], (150, 96, 56), X, gy, s); pg(fr, [(-236, -30), (-230, -92 + b), (-120, -128 + b), (90, -112 + b), (400, -78), (420, -30)], (92, 116, 176), X, gy, s); X2 = X + 560 * s if not V else X + 470 * s; pg(fr, [(-90, 90), (90, 90), (90, -20), (-90, -20)], (112, 80, 60), X2, gy, s); c = (196, 34, 30); pg(fr, [(-60, -20), (60, -20), (42, -64), (-42, -64)], c, X2, gy, s); pg(fr, [(-66, -66), (-46, -84), (46, -84), (66, -66), (60, -94), (-60, -94)], mul(c, 1.1), X2, gy, s); cv2.rectangle(fr, (0, int(gy + 86 * s)), (W, H), (18, 20, 32), -1); cv2.circle(glow, (int(X2), int(gy - 60 * s)), int(110 * s), mul((120, 24, 18), .5 + .3 * math.sin(t * 2)), -1); return _push(fin(fr, glow, 9), push, .55)


def cat18(fr, x, y, s, t, d=1, c=(220, 150, 80)):
    q = [(-50, -6), (-80, -20), (-92, -50 + 10 * math.sin(t * 2)), (-80, -80 + 10 * math.sin(t * 2))]; [li(fr, a, b, c, 13, x, y, s, d) for a, b in zip(q, q[1:])]; pg(fr, [(-56, 0), (44, 0), (40, -60), (18, -86), (-30, -66)], c, x, y, s, d); ci(fr, 30, -104, 32, c, x, y, s, d); [pg(fr, [(a, -122), (a + 24, -126), (a + 14, -154)], c, x, y, s, d) for a in (4, 34)]; [ci(fr, a, -106, 4.5, (30, 40, 30), x, y, s, d) for a in (30, 50)]; [li(fr, (-30 + 18 * j, -60), (-26 + 18 * j, -24), mul(c, .78), 7, x, y, s, d) for j in range(3)]


def kitchen18(t, kind, push=0.0, T=0.0):
    """Mihai at breakfast: eat, stop (the bread stays in the air), count (on the phone)"""
    fr = art('kt', _kitchen).copy(); glow = np.zeros_like(fr); ty = gyo(.80, .635); s = 1.0 if not V else .76; st = kind != 'eat'; bust(fr, 'mihai', W * (.47 if not V else .40), ty + 8 - (0 if st else 6 * abs(math.sin(t * 4))), H * (.72 if not V else .31)); hx, hy = (W * .47 + H * .72 * .75 * .50, ty - H * .72 * .19) if not V else (W * .40 + H * .31 * .75 * .50, ty - H * .31 * .19)
    if kind == 'count': pg(fr, [(-24, 60), (24, 60), (24, -60), (-24, -60)], (24, 28, 38), hx, hy, 1.1 * s); pg(fr, [(-19, 46), (19, 46), (19, -46), (-19, -46)], (150, 200, 250), hx, hy, 1.1 * s); cv2.circle(glow, (int(hx), int(hy)), int(120 * s), (40, 60, 90), -1)
    else: pg(fr, [(-60, 10), (56, 10), (62, -22), (40, -46), (-44, -46), (-66, -20)], (206, 150, 86), hx, hy - 4, .9 * s); pg(fr, [(-52, 2), (48, 2), (52, -18), (-56, -18)], (246, 226, 180), hx, hy - 4, .9 * s)
    x = W * (.72 if not V else .68); pg(fr, [(-40, 0), (40, 0), (46, -76), (-46, -76)], (236, 236, 232), x, ty + 60 * s, s); cv2.ellipse(fr, (int(x), int(ty + 60 * s - 76 * s)), (int(46 * s), int(10 * s)), 0, 0, 360, (70, 46, 34), -1, cv2.LINE_AA); [cv2.polylines(fr, [np.array([(x + (a + 9 * math.sin(b * .06 + t * 3 + a)) * s, ty - (30 + b) * s) for b in range(0, 100, 8)]).astype(np.int32)], False, (150, 156, 160), 4, cv2.LINE_AA) for a in (-14, 14)]
    cv2.ellipse(fr, (int(W * (.22 if not V else .19)), int(ty + 56 * s)), (int(110 * s), int(22 * s)), 0, 0, 360, (240, 240, 236), -1, cv2.LINE_AA); [ci(fr, a, 46 + 6 * (a % 2), 17, c, W * (.22 if not V else .19), ty, s) for a, c in ((-50, (210, 50, 44)), (-14, (246, 246, 240)), (22, (210, 50, 44)), (54, (90, 150, 70)))]; cat18(fr, W * (.86 if not V else .87), ty + 40 * s, 1.35 * s, t, -1); return _push(fin(fr, glow, 9), push, .55)


def _kitchen():
    im = grad(H, W, (222, 206, 170), (184, 164, 130)); ty = gyo(.80, .635); x0, y0, x1, y1 = (int(W * .60), int(H * .14), int(W * .92), int(H * .54)) if not V else (int(W * .56), int(H * .39), int(W * .94), int(H * .52)); im[y0:y1, x0:x1] = grad(y1 - y0, x1 - x0, (150, 200, 232), (250, 226, 190)); z = (y1 - y0) / 420; b = int(y1 - 90 * z); cv2.rectangle(im, (x0, b), (x1, y1), (96, 130, 164), -1); [(li(im, (q, 0), (q, -220), (90, 100, 120), 9, x0 + (x1 - x0) * a, b, z), li(im, (q - 70, -220), (q + 150, -220), (90, 100, 120), 11, x0 + (x1 - x0) * a, b, z)) for a in (.22, .62) for q in (0, 36)]; cv2.rectangle(im, (x0, y0), (x1, y1), (246, 244, 238), 16); cv2.line(im, ((x0 + x1) // 2, y0), ((x0 + x1) // 2, y1), (246, 244, 238), 10)
    for i in range(3): x = W * (.06 + .09 * i) if not V else W * (.07 + .14 * i); y = H * (.24 if not V else .42); cv2.circle(im, (int(x + 40), int(y)), 44 if not V else 40, (240, 238, 230), -1, cv2.LINE_AA); cv2.circle(im, (int(x + 40), int(y)), 30 if not V else 27, (70, 110, 160), 4, cv2.LINE_AA)
    cv2.rectangle(im, (0, ty), (W, H), (150, 100, 66), -1); cv2.rectangle(im, (0, ty), (W, ty + 14), (190, 136, 94), -1); return im


def _nelutv(sc, t):
    """television: Nelu, the medal, and the only truck, still in its ditch"""
    h, w = sc.shape[:2]; sc[:] = grad(h, w, (120, 170, 214), (236, 220, 180)); z = h / 600; gy = int(h * .74); cv2.rectangle(sc, (0, gy), (w, h), (132, 150, 96), -1); u = np.zeros_like(sc); g = np.zeros_like(sc); ntruck(sc, g, w * .62, gy + 34 * z, .84 * z, 1, 0, dirt=1.0); pg(sc, [(-300, 40), (-250, 8), (-60, 26), (180, 4), (330, 40), (330, 90), (-300, 90)], (108, 122, 82), w * .62, gy, z); stander(sc, w * .27, gy + 96 * z, 1.35 * z, (238, 238, 236), 1, (190, 190, 194), (70, 80, 104), arm=(70, -170), cap=(240, 130, 160)); x, y = w * .27 + 6 * z, gy + (96 - 1.35 * 170) * z; li(sc, (-12, -44), (0, 0), (60, 90, 200), 9, x, y, z); li(sc, (14, -44), (0, 0), (220, 60, 50), 9, x, y, z); ci(sc, 0, 10, 17, (250, 204, 80), x, y, z); mx = w * .27 + 104 * z; li(sc, (0, 0), (60, 90), (40, 44, 54), 13, mx, gy + (96 - 1.35 * 170) * z, z); ci(sc, 0, 0, 18, (60, 66, 78), mx, gy + (96 - 1.35 * 170) * z, z)


# ---- 1939
def let39(t, kind, push=0.0, T=0.0):
    s = 1.0 if not V else .76
    if kind == 'boat':                                            # a harbour of 1939; a small boat with one box comes in
        y0 = gyo(.66, .56); fr = grad(H, W, (150, 160, 166), (226, 214, 188)); r = np.random.default_rng(39); [cv2.rectangle(fr, (int(W * (.46 + .06 * i)), int(y0 - H * (.12 + .16 * r.random()) * (1 if not V else .6))), (int(W * (.46 + .06 * i) + W * .055), y0), mul((120, 114, 106), .8 + .3 * r.random()), -1) for i in range(9)]; [(li(fr, (0, 0), (0, -230), (88, 84, 80), 12, W * a, y0, s), li(fr, (-20, -220), (150, -300), (88, 84, 80), 9, W * a, y0, s)) for a in (.52, .74, .90)]; _sea(fr, y0, t, (112, 128, 136), (62, 78, 90)); u = ease((t - T) / 7); x = W * (-.05 + .50 * u); y = y0 + H * (.17 if not V else .09) + 5 * math.sin(t * 1.8); pg(fr, [(-230, -50), (240, -62), (190, 20), (-190, 20)], (72, 58, 50), x, y, 1.15 * s); pg(fr, [(-230, -50), (240, -62), (238, -46), (-228, -36)], (206, 196, 176), x, y, 1.15 * s); pg(fr, [(-180, -48), (-80, -50), (-84, -130), (-176, -130)], (214, 206, 188), x, y, 1.15 * s); li(fr, (-130, -130), (-130, -210), (60, 52, 48), 14, x, y, 1.15 * s); pg(fr, [(10, -56), (130, -58), (130, -150), (10, -150)], (150, 110, 66), x, y, 1.15 * s); [li(fr, (10, -56 - 31 * q), (130, -58 - 31 * q), (104, 74, 46), 5, x, y, 1.15 * s) for q in range(4)]; blit(fr, text_spr('1', 'osw', int(60 * s), (60, 40, 30), 700), x + 70 * 1.15 * s, y - 104 * 1.15 * s, 1, 'cm')
        [ci(fr, 0, 0, (12 + 26 * q / 7) * s, mul((150, 146, 140), 1.0), x - 150 * s - 34 * q * s - 10 * math.sin(t + q), y - (240 + 22 * q) * s) for q in range(7)]; return _push(fr, push, .55)
    if kind == 'house':
        gy = gyo(.72, .59); fr = grad(H, W, (138, 190, 222), (248, 232, 200)); y0 = int(gy - H * (.10 if not V else .05)); _sea(fr, y0, t, (112, 160, 190), (80, 128, 164)); x = (W * .80 + 14 * t) % (W * 1.2) - W * .05 if not V else W * .80 + 6 * math.sin(t * .4); pg(fr, [(-70, 0), (70, 0), (46, 24), (-50, 24)], (240, 238, 230), x, y0 + 26, s); pg(fr, [(-4, -8), (-4, -190), (-76, -8)], (252, 250, 244), x, y0 + 26, s); pg(fr, [(4, -8), (4, -170), (60, -8)], (236, 232, 222), x, y0 + 26, s); cv2.rectangle(fr, (0, gy), (W, H), (176, 176, 120), -1); X = W * (.30 if not V else .30); z = 1.35 * s; pg(fr, [(-230, 40), (210, 40), (210, -170), (-230, -170)], (236, 232, 220), X, gy, z); [li(fr, (-230, 40 - 26 * q), (210, 40 - 26 * q), (208, 204, 192), 3, X, gy, z) for q in range(8)]; pg(fr, [(-262, -164), (-10, -290), (242, -164)], (112, 122, 128), X, gy, z); [pg(fr, [(a, -60), (a + 70, -60), (a + 70, -130), (a, -130)], (110, 150, 176), X, gy, z) for a in (-190, 90)]; pg(fr, [(-40, 40), (40, 40), (40, -120), (-40, -120)], (110, 82, 60), X, gy, z)
        X, y = W * (.63 if not V else .72), gy + 170 * s; li(fr, (-110, -70), (170, -70), (134, 96, 66), 15, X, y, 1.2 * s); [li(fr, (a, -66), (a, 10), (120, 86, 60), 11, X, y, 1.2 * s) for a in (-90, 150)]; pg(fr, [(20, -78), (110, -78), (124, -92), (34, -92)], (250, 248, 240), X, y, 1.2 * s); q = -150; c = (120, 116, 128); li(fr, (q, -46), (q + 60, -46), (90, 86, 90), 26, X, y, 1.2 * s); li(fr, (q + 60, -46), (q + 62, 10), (90, 86, 90), 20, X, y, 1.2 * s); pg(fr, [(q - 30, -36), (q - 34, -140), (q - 12, -164), (q + 22, -164), (q + 34, -136), (q + 26, -36)], c, X, y, 1.2 * s); li(fr, (q + 8, -146), (q + 110, -88), mul(c, .82), 15, X, y, 1.2 * s); li(fr, (q + 110, -88), (q + 128 + 6 * math.sin(t * 7), -112), (40, 40, 50), 5, X, y, 1.2 * s); ci(fr, q + 6, -192, 26, SKIN, X, y, 1.2 * s); [ci(fr, q + 6 - 26 * math.cos(a), -198 - 24 * math.sin(a), 15, (236, 236, 240), X, y, 1.2 * s) for a in np.arange(-.7, 2.0, .35)]; return _push(fr, push, .55)
    fr = grad(H, W, (110, 80, 58), (66, 48, 38)); w, h = (900, 770) if not V else (960, 540); x0, y0 = (int(W * .47), 206) if not V else (60, 744); cv2.rectangle(fr, (x0 + 16, y0 + 18), (x0 + w + 16, y0 + h + 18), (36, 26, 22), -1); cv2.rectangle(fr, (x0, y0), (x0 + w, y0 + h), (238, 230, 208), -1); z = 1.0        # the letter, typed
    blit(fr, text_spr('Peconic, Long Island', 'mono', 28, (60, 56, 56), 500), x0 + w - 40, y0 + 36, 1, 'rt'); blit(fr, text_spr('August 2nd, 1939', 'mono', 28, (60, 56, 56), 500), x0 + w - 40, y0 + 76, 1, 'rt'); r = np.random.default_rng(3)
    if kind == 'page':
        blit(fr, text_spr('Sir:', 'mono', 32, (40, 38, 40), 500), x0 + 46, y0 + 150); nl = (h - 260) // 46; u = min(1, max(0, (t - T) / 6)) * nl
        for j in range(nl): k = min(1, max(0, u - j)); x = 0; [(cv2.rectangle(fr, (int(x0 + 46 + a), y0 + 216 + 46 * j), (int(x0 + 46 + a + b), y0 + 230 + 46 * j), (120, 112, 104), -1) if (a + b) < (w - 92) * k else None) for a, b in ((0, 120), (136, 60 + 90 * r.random()), (310, 170), (500, 60 + 60 * r.random()), (640, 200))]
    else:
        for j, (ln, tm) in enumerate(BOATL):
            k = min(1, max(0, (t - T - tm) / .8)); m = int(len(ln) * k); m and blit(fr, text_spr(ln[:m], 'mono', 40 if not V else 42, (150, 26, 24) if j in (1, 2) else (36, 34, 38), 500), x0 + 46, y0 + (230 + 92 * j if not V else 150 + 74 * j))
    return _push(fr, push, .5)


BOATL = [('"A single bomb of this type,', .3), ('carried by boat', 1.6), ('and exploded in a port,', 2.5), ('might very well destroy', 3.8), ('the whole port ..."', 4.9)]


# ---- Rotterdam
def _rott():
    im = grad(H, W, (128, 168, 204), (250, 228, 196)); y0 = gyo(.62, .53); r = np.random.default_rng(31); k = 1.0 if not V else .62
    for i in range(5 if not V else 4):
        x = W * (.08 + .22 * i) if not V else W * (.06 + .30 * i); c = ((52, 96, 160), (190, 60, 48))[i % 2]; [li(im, (q, 0), (q, -330), c, 15, x, y0, k) for q in (-50, 60)]; li(im, (-190, -330), (210, -330), c, 17, x, y0, k); li(im, (0, -330), (0, -430), c, 11, x, y0, k); li(im, (0, -430), (200, -334), c, 5, x, y0, k); li(im, (0, -430), (-180, -334), c, 5, x, y0, k); li(im, (120, -326), (120, -210), (70, 76, 88), 4, x, y0, k)
    for i in range(34): x = W * r.random(); [pg(im, [(0, 0), (74, 0), (74, -32), (0, -32)], ((176, 70, 54), (60, 110, 150), (206, 160, 70), (90, 130, 100), (150, 154, 160))[int(r.integers(5))], x, y0 - 32 * j * k * 1.0, k) for j in range(1 + int(r.integers(3)))]
    im[y0:] = grad(H - y0, W, (112, 116, 124), (74, 78, 88)); [cv2.line(im, (int(W * (.1 + .2 * i)), H), (int(W * (.3 + .1 * i)), y0), (150, 148, 130), 4, cv2.LINE_AA) for i in range(5)]; return im


def port18(t, kind, push=0.0, T=0.0):
    fr = art('rot', _rott).copy(); glow = np.zeros_like(fr); gy = gyo(.80, .625); s = 1.2 if not V else .92; X = W * (.50 if not V else .54); y = gy + 60 * s; HV = (242, 120, 34)
    if kind == 'office':
        ty = gyo(.80, .635); im = np.full_like(fr, 0); im[:] = grad(H, W, (66, 78, 96), (42, 50, 66)); a, b, c, d = (int(W * .08), int(H * .12), int(W * .95), int(H * .62)) if not V else (int(W * .04), int(H * .385), int(W * .96), int(H * .57)); src = cv2.resize(fr[:, :], (c - a, d - b)) if not V else fr[b:d, a:c]; im[b:d, a:c] = src; [cv2.line(im, (a + (c - a) * q // 4, b), (a + (c - a) * q // 4, d), (42, 50, 66), 16) for q in range(5)]; cv2.rectangle(im, (a, b), (c, d), (42, 50, 66), 16); al = T > 0 and t > T
        bust(im, 'femke', W * (.46 if not V else .42), ty + 8, H * (.74 if not V else .315)); hx, hy = (W * .46 + H * .74 * .75 * .50, ty - H * .74 * .19) if not V else (W * .42 + H * .315 * .75 * .50, ty - H * .315 * .19); pg(im, [(-24, 60), (24, 60), (24, -60), (-24, -60)], (24, 28, 38), hx, hy, 1.0 * s); cv2.rectangle(im, (0, ty), (W, H), (96, 100, 110), -1); cv2.rectangle(im, (0, ty), (W, ty + 12), (140, 146, 158), -1)
        for i, a in enumerate((.76, .91) if not V else (.76,)): pg(im, [(-150, 0), (150, 0), (150, -190), (-150, -190)], (24, 28, 36), W * a, ty + 30, .9 * s); pg(im, [(-138, -12), (138, -12), (138, -178), (-138, -178)], (40, 90, 120), W * a, ty + 30, .9 * s); [li(im, (-120, -34 - 26 * j), (-120 + 190 * abs(math.sin(j * 1.7 + i)), -34 - 26 * j), (150, 220, 240), 8, W * a, ty + 30, .9 * s) for j in range(5)]
        if al: k = .5 + .5 * math.sin(t * 6); im = (im.astype(np.float32) * (1 - .30 * k) + np.array([230, 30, 20], np.float32) * .30 * k).astype(np.uint8)
        return _push(im, push, .55)
    if kind in ('truck', 'open', 'scale'):
        if kind == 'scale':
            pg(fr, [(-330, 12), (330, 12), (356, 40), (-356, 40)], (60, 64, 74), X, y - 4 * s, s); pg(fr, [(-330, 12), (330, 12), (330, 20), (-330, 20)], (236, 190, 60), X, y - 4 * s, s)
        icetruck(fr, glow, X, y, 1.12 * s, 1, 0, sign=True, back=1.0 if kind == 'open' else 0)
        if kind == 'truck': n = fade_in(t, T, .4); stander(fr, X - 420 * s if not V else X - 330 * s, y + 24 * s, 1.0 * s, HV, 1, (226, 190, 110), (60, 66, 84), arm=(64, -200) if n > .5 else None, cap=(246, 246, 244)); [stander(fr, X + a * s, y + 30 * s, .96 * s, HV, -1, (70, 54, 44), (60, 66, 84), cap=(246, 246, 244)) for a in ((420, 520) if not V else (330,))]
        if kind == 'open':
            [cone(fr, X - (262 + 17 * q) * 1.12 * s, y - (120 + 46 * (q % 3)) * s, .7 * s, ((250, 240, 214), (110, 66, 46), (214, 50, 70))[q % 3]) for q in range(4)]
            for i in range(4 if not V else 3): x = X + ((-470, -620, 410, 560)[i] if not V else (-400, 330, 440)[i]) * s; d = 1 if x < X else -1; k = fade_in(t, T, .3) if i == 0 else 0; c = (24, 40, 78) if i != 1 else HV; stander(fr, x, y + (24 + 10 * (i % 2)) * s - 6 * s * abs(math.sin(t * 7 + i)) * (t > T), 1.04 * s, c, d, (226, 190, 110) if i == 1 else (60, 46, 40), (28, 36, 62), arm=(56, -206) if k > 0 else None, cap=(246, 246, 244) if i == 1 else (24, 40, 78)); i != 1 and li(fr, (-30, -160), (30, -160), (230, 236, 90), 12, x, y + 24 * s, 1.04 * s); k > 0 and cone(fr, x + 58 * s * d, y - 196 * s, s, (214, 50, 70))
        if kind == 'scale':
            u = ease((t - T) / 1.6); v = int(2410 * u) if t > T else 0; bx, by, bw, bh = (int(W * .70), int(H * .205), 480, 250) if not V else (int(W / 2 - 260), 730, 520, 230); by = by if not V else 715; cv2.rectangle(fr, (bx, by), (bx + bw, by + bh), (16, 18, 24), -1); cv2.rectangle(fr, (bx, by), (bx + bw, by + bh), (90, 98, 112), 8); ov = v > 2000; blit(fr, text_spr(f'{v:,}', 'mono', 124, (255, 70, 50) if ov else (120, 255, 150), 500), bx + bw - 30, by + 26, 1, 'rt'); blit(fr, text_spr('KG', 'mono', 32, (150, 156, 168), 500), bx + bw - 34, by + bh - 52, 1, 'rt'); blit(fr, text_spr('PAPERS: 2,000', 'mono', 32, (230, 234, 240), 500), bx + 26, by + bh - 52); li(fr, (0, 0), (0, 1), (90, 98, 112), 1, bx, by); not V and cv2.line(fr, (bx + bw // 2, by + bh), (bx + bw // 2, int(y)), (70, 76, 88), 16, cv2.LINE_AA); [stander(fr, X + a * s, y + 34 * s, .98 * s, c, d, (226, 190, 110) if a < 0 else (60, 46, 40), (50, 56, 74), cap=(246, 246, 244) if a < 0 else (24, 40, 78), arm=(60, -180) if a < 0 else None) for a, c, d in ((-440 if not V else -400, HV, 1), (430 if not V else 390, (24, 40, 78), -1))]
    if kind == 'siren':
        r = np.random.default_rng(12); k = .5 + .5 * math.sin(t * 6)
        for i in range(3): x = W * (.18 + .32 * i); a = t * 4 + i; yy = gy - H * (.24 if not V else .13); li(fr, (0, 0), (0, 150), (60, 66, 78), 10, x, yy, s); ci(fr, 0, -6, 24, (255, 60, 40), x, yy, s); cv2.ellipse(glow, (int(x), int(yy)), (int(340 * s), int(40 * s)), math.degrees(a), 0, 360, (70, 14, 10), -1, cv2.LINE_AA)
        for row, (yy, z) in enumerate(((.00, .62), (.05, .82), (.115, 1.05)) if not V else ((.00, .52), (.028, .66), (.06, .82))):
            n = 11 if not V else 9; w = W + 400
            for i in range(n): x = w - (i * w / n + 70 * r.random() + t * (300 + 80 * row) * s) % w - 150; c = HV if r.random() < .6 else PARK[int(r.integers(5))]; runner(fr, x, gy + H * yy, s * z, c, t * 11 + i * 1.9 + row, -1, pack=False)
        if not V: x = (W * 1.1 - (t - T) * 250); pg(fr, [(-150, 0), (150, 0), (150, -60), (90, -110), (-90, -110), (-150, -70)], (236, 180, 60), x, gy + H * .16, 1.2); [ci(fr, a, 0, 28, (24, 26, 30), x, gy + H * .16, 1.2) for a in (-90, 90)]
        fr = (fr.astype(np.float32) * (1 - .22 * k) + np.array([220, 30, 20], np.float32) * .22 * k).astype(np.uint8)
    return _push(fin(fr, glow, 9), push, .55)


def wall18(t, T, push=0.0):
    """inside the truck: the ice cream slides away, and there is a wall"""
    fr = grad(H, W, (196, 206, 216), (140, 152, 168)); glow = np.zeros_like(fr); x0, y0, x1, y1 = (int(W * .20), int(H * .10), int(W * .80), int(H * .86)) if not V else (int(W * .07), int(H * .385), int(W * .93), int(H * .675)); cv2.rectangle(fr, (0, 0), (W, H), (214, 220, 226), -1); cv2.rectangle(fr, (x0, y0), (x1, y1), (92, 104, 120), -1); a, b, c, d = x0 + 70, y0 + 50, x1 - 70, y1 - 60; [cv2.line(fr, p, q, (130, 142, 158), 4, cv2.LINE_AA) for p, q in (((x0, y0), (a, b)), ((x1, y0), (c, b)), ((x0, y1), (a, d)), ((x1, y1), (c, d)))]; cv2.rectangle(fr, (a, b), (c, d), (112, 118, 126), -1); [cv2.circle(fr, (int(a + 24 + (c - a - 48) * i / 9), y), 7, (70, 76, 84), -1, cv2.LINE_AA) for i in range(10) for y in (b + 22, d - 22)]; cx, cy = (a + c) // 2, (b + d) // 2; cv2.line(fr, (cx, b), (cx, d), (52, 56, 64), 7); k = .5 + .5 * math.sin(t * 5); v = fade_in(t, T + .8, .6)
    cv2.line(fr, (cx, b + 10), (cx, d - 10), mul((255, 70, 40), .3 + .7 * k * v), 5); cv2.line(glow, (cx, b + 10), (cx, d - 10), mul((255, 40, 20), k * v), 60)
    [cv2.ellipse(fr, (cx, cy), (int(60 + 60 * q + 60 * (t * .8 % 1)), int((60 + 60 * q + 60 * (t * .8 % 1)) * .9)), 0, 0, 360, mul((255, 130, 100), max(0, .8 - .2 * q) * v), 4, cv2.LINE_AA) for q in range(3)] if v > .1 else None
    u = ease((t - T) / 1.1); C = ((250, 240, 214), (110, 66, 46), (214, 50, 70))
    for j in range(4):
        for i in range(8 if not V else 6): side = -1 if i < (4 if not V else 3) else 1; w = (c - a) / (8 if not V else 6); h = (d - b) / 4; x = a + w * i + side * u * (c - a) * .56; y = b + h * j; q = max(x0 + 4, x + 5), min(x1 - 4, x + w - 5); q[1] > q[0] + 4 and (cv2.rectangle(fr, (int(q[0]), int(y + h * .24)), (int(q[1]), int(y + h - 8)), C[(i + j) % 3], -1), cv2.rectangle(fr, (int(q[0]), int(y + h * .12)), (int(q[1]), int(y + h * .28)), (246, 248, 250), -1))
    cv2.rectangle(fr, (0, 0), (x0, H), (222, 226, 230), -1); cv2.rectangle(fr, (x1, 0), (W, H), (222, 226, 230), -1); cv2.rectangle(fr, (x0, y0), (x1, y1), (70, 78, 90), 12); return _push(fin(fr, glow, 12), push, .5)


def whiteN(t, T, push=0.0):
    """the phone line in the kitchen: a white window, far away"""
    fr = np.zeros((H, W, 3), np.float32); k = max(0.0, t - T); w = min(1, k / .12) * math.exp(-max(0, k - .9) * 1.1); fr[:] = np.array([8, 9, 12], np.float32) * (1 - w) + np.array([255, 253, 246], np.float32) * w; return fr.astype(np.uint8)
