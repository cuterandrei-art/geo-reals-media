# ================================================================== drawn scenes of episode 16: the train, the wagon, the padlocks, the shipyard, the pot of soup, the barrels, the handcar, the bomber, the petrol station
KH, WHB, BRASS, STEEL = (88, 100, 70), (226, 230, 234), (206, 164, 78), (150, 156, 164)
gyo = lambda h=.80, v=.64: int(H * (h if not V else v))


def _nightwood(day=False):
    im = grad(H, W, (8, 14, 30), (38, 54, 74)) if not day else grad(H, W, (96, 122, 142), (206, 196, 176)); r = np.random.default_rng(31); gy = gyo()
    if not day: [im.__setitem__((int(gy * .6 * r.random()), int(W * r.random())), int(60 + 130 * r.random())) for _ in range(220)]; cv2.circle(im, (int(W * (.67 if not V else .16)), int(H * (.17 if not V else .30))), 40, (226, 230, 222), -1, cv2.LINE_AA)
    a, b = ((22, 38, 44), (15, 28, 32)) if not day else ((92, 118, 104), (58, 84, 70)); _pines(im, r, gy - 40, 60, H * .30, a); _pines(im, r, gy - 14, 46, H * .36, b); cv2.rectangle(im, (0, gy - 18), (W, H), (17, 27, 26) if not day else (92, 108, 78), -1); return im


def rails(fr, y, day=False):
    c = (38, 44, 48) if not day else (96, 88, 80); cv2.rectangle(fr, (0, int(y)), (W, int(y) + 26), c, -1); [cv2.rectangle(fr, (x, int(y) + 6), (x + 34, int(y) + 20), mul(c, .6), -1) for x in range(-20, W, 74)]; cv2.line(fr, (0, int(y) + 3), (W, int(y) + 3), (120, 128, 136), 5)


def wagon(fr, glow, x, y, s, lamp=1.0, open_=0.0, day=False, lock=0.0):
    """a long green wagon, x = the middle, y = the rail; open_ = the sliding door"""
    c = mul(KH, .62 if not day else 1.0); [ci(fr, d, -24, 24, (20, 22, 24), x, y, s) for d in (-370, -310, 310, 370)]; [ci(fr, d, -24, 10, (90, 96, 102), x, y, s) for d in (-370, -310, 310, 370)]
    pg(fr, [(-450, -48), (450, -48), (450, -330), (-450, -330)], c, x, y, s); pg(fr, [(-462, -326), (462, -326), (440, -356), (-440, -356)], mul(c, .72), x, y, s); [li(fr, (-450 + 60 * k, -52), (-450 + 60 * k, -326), mul(c, .86), 4, x, y, s) for k in range(1, 15)]; pg(fr, [(-450, -48), (450, -48), (450, -64), (-450, -64)], mul(c, .6), x, y, s)
    warm = tuple(int(a * (.12 + .88 * lamp)) for a in (250, 190, 104)); pg(fr, [(-92, -64), (92, -64), (92, -312), (-92, -312)], warm if open_ > .02 else c, x, y, s)
    if open_ > .02:
        for q in range(2): pg(fr, [(-70 + 74 * q, -64), (-8 + 74 * q, -64), (-8 + 74 * q, -176), (-70 + 74 * q, -176)], tuple(int(v * (.25 + .75 * lamp)) for v in WHB), x, y, s)
        gx, gy_ = int(x), int(y - 180 * s); cv2.circle(glow, (gx, gy_), int(150 * s * open_), mul((96, 58, 22), lamp), -1)
    dx = -184 * open_; pg(fr, [(-94 + dx, -60), (94 + dx, -60), (94 + dx, -316), (-94 + dx, -316)], mul(c, 1.12), x, y, s); li(fr, (-94 + dx, -60), (94 + dx, -316), mul(c, .9), 6, x, y, s); li(fr, (-94 + dx, -316), (94 + dx, -60), mul(c, .9), 6, x, y, s)
    if lock > 0: ci(fr, 84, -186, 13, BRASS, x, y, s); ci(fr, 84, -204, 9, (190, 196, 204), x, y, s); cv2.circle(glow, (int(x + 84 * s), int(y - 190 * s)), int(60 * s * lock), (190, 150, 60), -1)


def icetruck(fr, glow, x, y, s, d=1, lamps=1.0, sign=False, back=0.0):
    c = (232, 234, 236); [ci(fr, q, -30, 32, (22, 24, 28), x, y, s, d) for q in (-150, 170)]; [ci(fr, q, -30, 14, (120, 126, 134), x, y, s, d) for q in (-150, 170)]
    pg(fr, [(-250, -44), (90, -44), (90, -280), (-250, -280)], c, x, y, s, d); pg(fr, [(98, -44), (246, -44), (246, -130), (204, -224), (98, -224)], mul(c, .92), x, y, s, d); pg(fr, [(128, -140), (226, -140), (196, -210), (128, -210)], (60, 84, 104), x, y, s, d); pg(fr, [(-250, -44), (246, -44), (246, -62), (-250, -62)], (70, 76, 84), x, y, s, d)
    if back > 0: pg(fr, [(-250, -62), (-250 - 70 * back, -84), (-250 - 70 * back, -262), (-250, -276)], mul(c, .8), x, y, s, d)
    if sign: pg(fr, [(-110, -84), (-138, -168), (-82, -168)], (226, 170, 96), x, y, s, d); ci(fr, -124, -184, 24, (244, 150, 176), x, y, s, d); ci(fr, -96, -184, 24, (250, 240, 214), x, y, s, d); ci(fr, -110, -212, 24, (170, 104, 74), x, y, s, d); pg(fr, [(-250, -76), (90, -76), (90, -92), (-250, -92)], (240, 130, 160), x, y, s, d) if False else li(fr, (-248, -260), (88, -260), (240, 130, 160), 14, x, y, s, d)
    if lamps > 0: cv2.circle(fr, (int(x + 242 * s * d), int(y - 84 * s)), int(9 * s) + 1, (255, 246, 214), -1, cv2.LINE_AA); cv2.circle(glow, (int(x + 262 * s * d), int(y - 80 * s)), int(80 * s), mul((210, 180, 120), lamps), -1)


def wbox(fr, x, y, s, k=1.0, a=1.0):
    """a white box, as big as a fridge"""
    c = mul(WHB, k); pg(fr, [(-58, 0), (58, 0), (58, -186), (-58, -186)], c, x, y, s); pg(fr, [(-58, 0), (58, 0), (58, -10), (-58, -10)], mul(c, .55), x, y, s); pg(fr, [(-58, -186), (58, -186), (66, -198), (-46, -198)], mul(c, .84), x, y, s); [li(fr, (-46, q), (46, q), mul(c, .78), 3, x, y, s) for q in (-60, -132)]; pg(fr, [(34, -80), (44, -80), (44, -112), (34, -112)], mul(c, .5), x, y, s); pg(fr, [(-40, -146), (-12, -146), (-26, -170)], (236, 176, 40), x, y, s)


def dog(fr, x, y, s, t, d=1):
    c = (142, 104, 70); w = 10 * math.sin(t * 9); [li(fr, (q, -34), (q, 0), mul(c, .8), 9, x, y, s, d) for q in (-34, -22, 24, 34)]; cv2.ellipse(fr, (int(x), int(y - 46 * s)), (int(48 * s), int(20 * s)), 0, 0, 360, c, -1, cv2.LINE_AA); li(fr, (-44, -52), (-70, -84 + w), c, 8, x, y, s, d); ci(fr, 54, -72, 20, c, x, y, s, d); pg(fr, [(58, -82), (92, -70), (90, -60), (58, -58)], mul(c, .92), x, y, s, d); pg(fr, [(40, -84), (52, -92), (46, -58), (36, -60)], mul(c, .6), x, y, s, d); ci(fr, 90, -67, 4, (20, 18, 18), x, y, s, d)


JAN = dict(col=(64, 98, 88), hair=(196, 160, 96)); KOS = dict(col=(104, 116, 82), hair=(84, 66, 50), legs=(74, 84, 58))


def handcar_(fr, x, y, s, ph, rider=True, d=1):
    k = math.sin(ph); [ci(fr, q, -20, 22, (30, 32, 36), x, y, s, d) for q in (-80, 80)]; [ci(fr, q, -20, 9, (130, 136, 142), x, y, s, d) for q in (-80, 80)]; pg(fr, [(-128, -38), (128, -38), (128, -54), (-128, -54)], (120, 84, 54), x, y, s, d); li(fr, (10, -54), (10, -150), (90, 96, 104), 12, x, y, s, d); a = 30 * k; li(fr, (-68, -150 + a), (88, -150 - a), (176, 60, 48), 11, x, y, s, d); li(fr, (-68, -164 + a), (-68, -136 + a), (190, 196, 202), 8, x, y, s, d)
    if rider: stander(fr, x - 128 * s * d, y - 54 * s, s * (1.02 + .02 * k), JAN['col'], d, JAN['hair'], arm=(60, -112 + a))


def trainsc(t, kind, T=0.0, push=0.0, **k_):
    """the train in the forest: cold / leave / arrive / truck / close"""
    day = kind == 'leave'; fr = art('nw' + str(day), lambda: _nightwood(day)).copy(); glow = np.zeros_like(fr); gy = gyo(); s = 1.22 if not V else (1.18 if kind != 'truck' else .98); X = W * (.56 if not V else (.52 if kind != 'truck' else .40)); rails(fr, gy, day)
    if kind == 'cold':
        wagon(fr, glow, X - 940 * s, gy, s, 0); wagon(fr, glow, X + 940 * s, gy, s, 0); wagon(fr, glow, X, gy, s, 1, 1); stander(fr, X + 8 * s, gy - 60 * s, .78 * s, JAN['col'], 1, JAN['hair'], arm=(62, -182 + 5 * math.sin(t * 2)))
        lx, ly = X + 8 * s + 62 * .78 * s, gy - 60 * s - 176 * .78 * s; cv2.circle(fr, (int(lx), int(ly)), 9, (255, 250, 226), -1, cv2.LINE_AA); cv2.circle(glow, (int(lx), int(ly)), 46, (120, 100, 60), -1)
    if kind == 'leave':
        for q in (-1, 0, 1): wagon(fr, glow, X + (q * 940 + 60) * s, gy, s, .10, 1.0, True)
        p = max(0, t - T)
        for i in range(17): xx = X + (430 - 95 * i - 62 * p) * s; b = 5 * abs(math.sin(t * 5 + i)); stander(fr, xx, gy + (100 + 13 * (i % 3)) * s - b, .84 * s, (112, 122, 88), -1, (74, 60, 48), (84, 94, 66), cap=(78, 88, 60) if i % 3 else None); pg(fr, [(4, -150), (52, -146), (52, -214), (4, -218)], (92, 80, 58), xx, gy + (100 + 13 * (i % 3)) * s - b, .84 * s)
    if kind == 'arrive':
        o_ = 0 if not V else 130; wagon(fr, glow, X + (200 + o_) * s, gy, s, 1, .85); wagon(fr, glow, X + (1140 + o_) * s, gy, s, 0); u = ease((t - T) / 4.0); handcar_(fr, -160 + (X - (330 - .85 * o_) * s + 160) * u, gy, s, (t - T) * 4.4 * (1 - .8 * u))
    if kind == 'truck':
        wagon(fr, glow, X + 480 * s, gy - 8, s, 1, 1); wagon(fr, glow, X - 460 * s, gy - 8, s, 0); y2 = gy + (120 if not V else 150) * s; icetruck(fr, glow, X - (330 if not V else 170) * s, y2, 1.02 * s, -1, 1, back=1.0); q = ease((t - T) / 4.5); bx = X + (460 - (320 if not V else 170) * q) * s
        for i, dx in enumerate((-116, 116)): stander(fr, bx + dx * s, y2 + 6, .90 * s, KOS['col'], 1 if dx < 0 else -1, (74, 60, 48), KOS['legs'], arm=(54, -110), cap=(78, 88, 60))
        wbox(fr, bx, y2 - 26 * s, .86 * s); [stander(fr, X + a * s, y2 + 34 * s, .98 * s, (30, 32, 40), d, (30, 28, 30), (22, 24, 30), arm=(66, -190) if j == 0 else None) for j, (a, d) in enumerate(((620, -1), (-10, 1), (-640 if not V else -430, 1), (330, -1)) if not V else ((590, -1), (60, 1), (-420, 1)))]
        px, py = X + (620 if not V else 590) * s - 78 * s, y2 - 158 * s; pg(fr, [(-26, 18), (26, 12), (22, -58), (-30, -50)], (240, 236, 222), px, py, s); [li(fr, (-20, -40 + 12 * z), (14, -43 + 12 * z), (90, 90, 96), 3, px, py, s) for z in range(3)]; li(fr, (-14, 4), (12, -2), (40, 70, 180), 4, px, py, s)
    if kind == 'close':
        c = ease((t - T) / 1.3); wagon(fr, glow, X - 940 * s, gy, s, 0); wagon(fr, glow, X + 940 * s, gy, s, 0); wagon(fr, glow, X, gy, s, 1, 1 - c, lock=fade_in(t, T + 1.9, .2) * max(.25, 1 - (t - T - 1.9) / 2)); hx = X + (150 - 30 * c) * s; stander(fr, hx + 60 * s, gy + 40 * s, .98 * s, JAN['col'], -1, JAN['hair'], arm=(70, -190)); stander(fr, X + 330 * s, gy + 44 * s, .98 * s, KOS['col'], -1, KOS['hair'], KOS['legs']); dog(fr, X + 440 * s, gy + 46 * s, 1.1 * s, t, -1)
    if kind == 'run':
        wagon(fr, glow, X + 330 * s, gy, s, 0, 0, lock=.3); stander(fr, X + 110 * s, gy + 44 * s, .98 * s, KOS['col'], -1, KOS['hair'], KOS['legs'], arm=(76, -226)); dog(fr, X + 230 * s, gy + 46 * s, 1.1 * s, t, -1); u = ease((t - T) / 4.0); handcar_(fr, X - (250 + 700 * u) * s, gy, s, (t - T) * 6, d=-1); fr, glow = beams(fr, glow, t, .8)
    return _push(fin(fr, glow, 9), push, .6)


def beams(fr, glow, t, k=1.0):
    """search lights from helicopters"""
    m = np.zeros((H // 4, W // 4), np.float32)
    for i in range(3):
        x = W * (.2 + .32 * i) + 90 * math.sin(t * .5 + i * 2); y = H * (.13 if not V else .28) + 16 * math.sin(t + i); gx = x + 420 * math.sin(t * .8 + 2.1 * i) * (1 if not V else .6); yb = H * (.92 if not V else .74); cv2.fillPoly(m, [(np.array([(x - 6, y), (x + 6, y), (gx + 120, yb), (gx - 120, yb)]) / 4).astype(np.int32)], .55); pg(fr, [(-56, -8), (30, -16), (52, 0), (30, 16), (-30, 14), (-110, -2), (-112, -12)], (58, 66, 78), x, y); w = 90 * abs(math.sin(t * 22 + i)); cv2.line(fr, (int(x - w), int(y - 24)), (int(x + w), int(y - 24)), (70, 76, 84), 3); cv2.circle(glow, (int(x), int(y + 16)), 22, (150, 160, 170), -1)
    m = cv2.resize(cv2.GaussianBlur(m, (0, 0), 5), (W, H))[..., None] * k; return (fr.astype(np.float32) * (1 + .9 * m) + np.array([92, 102, 112], np.float32) * m).clip(0, 255).astype(np.uint8), glow


def _inwagon():
    im = grad(H, W, (74, 80, 62), (54, 58, 46)); [cv2.line(im, (x, 0), (x, H), (46, 50, 40), 5) for x in range(40, W, 120)]; fy = gyo(.71, .565); cv2.rectangle(im, (0, fy), (W, H), (46, 40, 36), -1); [cv2.line(im, (0, y), (W, y), (36, 32, 28), 4) for y in range(fy + 40, H, 60)]; cv2.rectangle(im, (0, fy - 12), (W, fy), (34, 36, 30), -1); return im


BOXES = lambda: [((W * (.335 + .073 * i) if not V else 262 + 146 * i), 0 if j == 0 else 1, i) for j in range(2) for i in range(6)]


def inwagon(t, marks, lamp2=0.0, push=0.0, list_=0.0, kos=0.0, jan=True):
    """marks = moments when the boxes are counted; one place on the floor is empty"""
    fr = art('inw', _inwagon).copy(); glow = np.zeros_like(fr); fy = gyo(.71, .565); s = 1.06 if not V else 1.08
    for n, (x, j, i) in enumerate(BOXES()):
        y = fy - 2 if j == 0 else fy + (150 if not V else 170); sz = s * (.86 if j == 0 else 1.0); on = n < len(marks) and t > marks[n]
        if n == 11:
            for z in range(4): p = [(-58, 0), (58, 0), (40, -44), (-40, -44)]; a, b = p[z], p[(z + 1) % 4]; li(fr, a, b, mul((235, 70, 56), .6 + .4 * math.sin(t * 5)), 6, x, y, sz)
            blit(fr, text_spr('?', 'osw', int(110 * sz), (235, 70, 56), 700), x, y - 110 * sz, .65 + .35 * math.sin(t * 5), 'cm'); continue
        wbox(fr, x, y, sz, 1.0 if on else .66)
        if on: k = max(0, 1 - (t - marks[n]) / .5); blit(fr, text_spr(str(n + 1), 'osw', int(74 * sz), (30, 90, 60), 700), x, y - (96 if j else 122) * sz, 1, 'cm'); k > 0 and cv2.circle(glow, (int(x), int(y - 96 * sz)), int(100 * sz), mul((120, 200, 140), k), -1)
    # the list on the wall
    lx, ly, ls = (W * .845, H * .195, .92) if not V else (W * .5, H * .262, 1.02); pg(fr, [(-112, 0), (112, 0), (112, 330), (-112, 330)], (236, 230, 212), lx, ly, ls); blit(fr, text_spr('СПИСОК · LIST', 'osw', 32, (40, 40, 46), 700), lx, ly + 12, 1, 'ct'); [(li(fr, (-92, 66 + 21 * q), (-60, 66 + 21 * q), (50, 80, 170), 5, lx, ly, ls), li(fr, (-48, 66 + 21 * q), (88 - 12 * (q % 3), 66 + 21 * q), (110, 110, 116), 5, lx, ly, ls)) for q in range(12)]
    if list_ > 0: cv2.ellipse(fr, (int(lx), int(ly + 298 * ls)), (int(126 * ls), int(20 * ls)), 0, 0, 360 * list_, (235, 64, 52), 6, cv2.LINE_AA)
    tx = W * (.075 if not V else -.5); pg(fr, [(-90, 0), (90, 0), (90, -10), (-90, -10)], (110, 78, 52), tx, fy + 40 - 110 * s, s); [li(fr, (q, 0), (q, 112), (90, 62, 42), 9, tx, fy + 40 - 110 * s, s) for q in (-76, 76)]; pg(fr, [(-20, -10), (16, -10), (20, -52), (-24, -52)], (196, 70, 56), tx, fy + 40 - 110 * s, s); [li(fr, (-6 + 12 * q, -62 - 10 * q), (-2 + 12 * q + 6 * math.sin(t * 2 + q), -96 - 10 * q), (150, 146, 138), 3, tx, fy + 40 - 110 * s, s) for q in range(2)]
    jy = fy + (190 if not V else 330)
    if jan: jx = W * (.215 if not V else .10); stander(fr, jx, jy, 1.45 * s if not V else 1.36 * s, JAN['col'], 1, JAN['hair'], arm=(78, -206 + 6 * math.sin(t * 1.7))); k = (1.45 if not V else 1.36) * s; hx, hy = jx + 80 * k, jy - 208 * k; cv2.circle(fr, (int(hx), int(hy)), 13, (255, 250, 226), -1, cv2.LINE_AA); cv2.circle(glow, (int(hx), int(hy)), 80, (120, 100, 60), -1)
    if kos > 0:
        kx = W * (.915 if not V else .92) + (1 - kos) * 260; k = (1.45 if not V else 1.36) * s; stander(fr, kx, jy, k, KOS['col'], -1, KOS['hair'], KOS['legs'], arm=(72, -214)); dog(fr, kx - 128 * k, jy + 8, 1.2 * s, t, -1); hx, hy = kx - 74 * k, jy - 218 * k; cv2.circle(fr, (int(hx), int(hy)), 14, (255, 226, 160), -1, cv2.LINE_AA); cv2.circle(glow, (int(hx), int(hy)), int(110 * lamp2) + 1, (120, 84, 40), -1)
    d = .86 + .30 * lamp2; m = art('inm', lambda: cv2.GaussianBlur(cv2.ellipse(np.zeros((H, W), np.float32), (int(W * (.52 if not V else .5)), int(fy - 20)), (int(W * (.42 if not V else .56)), int(H * (.46 if not V else .24))), 0, 0, 360, 1.0, -1), (0, 0), 90)[..., None]); fr = (fr.astype(np.float32) * (d * .45 + (.75 * d) * m) * np.array([1.05, 1.0, .90], np.float32)).clip(0, 255).astype(np.uint8); return _push(fin(fr, glow, 11), push, .55)


def padlock(t, kind, T=0.0, push=0.0):
    """close-up of a padlock: saw (1993), old (1994), new (2036)"""
    fr = art('pl' + kind, lambda: _lockbg(kind)).copy(); glow = np.zeros_like(fr); X, Y, s = W * .5, H * (.55 if not V else .52), 1.95 if not V else 1.6; k = t - T
    body, sh = dict(saw=((112, 104, 98), (134, 130, 126)), old=((104, 78, 54), (90, 84, 80)), new=(BRASS, (196, 202, 210)))[kind]; up = 0.0; cutx = None; sway = 0.0
    if kind == 'new': up = 46 * (1 - ease(k / .35)) if k < .5 else 0.0
    if kind == 'saw': cut = min(1, max(0, k / 2.6)); up = 60 * ease((k - 2.7) / .5); sway = 20 * ease((k - 2.7) / .8)
    y1 = -150 - up
    for d in (-1, 1): li(fr, (62 * d + sway, y1 + 10), (62 * d + sway, (-40 if d < 0 or kind != 'saw' or up == 0 else y1 + 60) - (up if d > 0 and kind == 'new' else 0)), sh, 27, X, Y, s)
    cv2.ellipse(fr, (int(X + sway * s), int(Y + (y1 + 12) * s)), (int(62 * s), int(66 * s)), 0, 180, 360, sh, int(27 * s), cv2.LINE_AA)
    pg(fr, [(-112, -46), (112, -46), (120, 30), (104, 122), (-104, 122), (-120, 30)] if kind != 'old' else [(-100, -46), (100, -46), (118, 40), (0, 150), (-118, 40)], body, X, Y, s); pg(fr, [(-112, -46), (112, -46), (110, -30), (-110, -30)], mul(body, 1.18), X, Y, s); ci(fr, 0, 24, 21, (24, 22, 22), X, Y, s); pg(fr, [(-8, 26), (8, 26), (14, 74), (-14, 74)], (24, 22, 22), X, Y, s)
    if kind == 'old': [ci(fr, a, b, 8, mul(body, 1.5), X, Y, s) for a, b in ((-84, -24), (84, -24), (-94, 36), (94, 36), (0, 126))]; r = np.random.default_rng(3); [ci(fr, -80 + 160 * r.random(), -30 + 90 * r.random(), 3 + 7 * r.random(), (134, 82, 48), X, Y, s) for _ in range(40)]
    if kind == 'saw' and k < 2.7:
        q = 46 * math.sin(t * 13) if k > 0 else 0; yy = -104 + 13 * cut; li(fr, (-30 + q, yy), (330 + q, yy - 34), (196, 202, 208), 8, X, Y, s); li(fr, (-30 + q, yy - 2), (-26 + q, yy - 78), (60, 90, 150), 11, X, Y, s); li(fr, (-26 + q, yy - 78), (330 + q, yy - 112), (60, 90, 150), 13, X, Y, s); li(fr, (330 + q, yy - 112), (350 + q, yy - 10), (120, 60, 44), 26, X, Y, s); ci(fr, 346 + q, yy - 50, 34, (40, 44, 56), X, Y, s); r = np.random.default_rng(int(t * 18))
        if k > 0: [cv2.circle(fr, (int(X + (62 + 40 * r.random()) * s), int(Y + (yy + 120 * r.random() ** 2) * s)), 3, (255, 210, 120), -1, cv2.LINE_AA) for _ in range(12)]; cv2.circle(glow, (int(X + 62 * s), int(Y + yy * s)), 50, (150, 100, 40), -1)
    if kind == 'new':
        f = max(0, 1 - abs(k - .4) / .5); cv2.circle(glow, (int(X), int(Y - 40 * s)), int(150 * f) + 1, mul((130, 104, 50), f), -1); a = fade_in(t, T - 9, .1); tx, ty = X + 176 * s, Y + 70 * s; li(fr, (92 , 60), (150, 74), (220, 214, 200), 4, X, Y, s); pg(fr, [(-40, 0), (0, -44), (118, -44), (118, 44), (0, 44)], (244, 240, 226), tx, ty, s); blit(fr, text_spr('€11', 'osw', int(62 * s), (190, 40, 36), 700), tx + 60 * s, ty, 1, 'cm')
    return _push(fin(fr, glow, 9), push, .5, .08)


def _lockbg(kind):
    c = dict(saw=(84, 104, 118), old=(120, 92, 66), new=mul(KH, .8))[kind]; im = np.zeros((H, W, 3), np.uint8); im[:] = c; r = np.random.default_rng(12); n = 230
    for x in range(0, W + n, n): cv2.rectangle(im, (x, 0), (x + n - 8, H), mul(c, .82 + .3 * r.random()), -1); [cv2.line(im, (int(x + n * r.random()), int(H * r.random())), (int(x + n * r.random()), int(H * r.random())), mul(c, .9), 2) for _ in range(4)] if kind != 'new' else None
    Y = int(H * (.55 if not V else .52)); cv2.rectangle(im, (0, Y - 136), (W, Y - 46), mul((90, 94, 100), 1), -1); cv2.rectangle(im, (0, Y - 52), (W, Y - 46), (50, 52, 56), -1); [cv2.circle(im, (x, Y - 92), 15, (128, 134, 142), -1, cv2.LINE_AA) for x in range(80, W, 260)]; v = cv2.GaussianBlur(cv2.ellipse(np.zeros((H, W), np.float32), (W // 2, Y), (int(W * .42), int(H * .42)), 0, 0, 360, 1.0, -1), (0, 0), 130)[..., None]; return (im * (.30 + .70 * v)).astype(np.uint8)


def _yard():
    im = grad(H, W, (14, 22, 42), (46, 62, 88)); gy = gyo(.80, .62); r = np.random.default_rng(17); x0 = W * (.60 if not V else .50)
    for q in range(5): x = W * (.06 + .2 * q); cv2.line(im, (int(x), gy), (int(x), int(gy - H * .34)), (30, 40, 54), 14); cv2.line(im, (int(x), int(gy - H * .34)), (int(x + 190), int(gy - H * .30)), (30, 40, 54), 10)          # cranes
    cv2.rectangle(im, (0, gy - 10), (W, H), (150, 164, 184), -1); s = 1.15 if not V else 1.0; pg(im, [(-60, 0), (640, 0), (640, -340), (-60, -340)], (82, 78, 84), x0, gy, s); pg(im, [(-90, -334), (670, -334), (640, -372), (-60, -372)], (190, 202, 216), x0, gy, s); [li(im, (-60, -40 * q), (640, -40 * q), (70, 66, 72), 3, x0, gy, s) for q in range(1, 9)]; return im


def yard(t, T_IN, T_DOOR, push=0.0):
    """Murmansk 1993: a hole in the fence, a man, a back door that stays open"""
    fr = art('yard', _yard).copy(); glow = np.zeros_like(fr); gy = gyo(.80, .62); s = 1.15 if not V else 1.0; x0 = W * (.60 if not V else .50); out = t > T_DOOR; dx = x0 + 150 * s; pg(fr, [(-70, 0), (70, 0), (70, -250), (-70, -250)], (22, 20, 24) if out else (104, 72, 54), dx, gy, s)
    if out: pg(fr, [(-70, 0), (-150, 24), (-150, -262), (-70, -250)], (104, 72, 54), dx, gy, s)
    lx, ly = dx, gy - 292 * s; cv2.circle(fr, (int(lx), int(ly)), 10, (255, 226, 160), -1, cv2.LINE_AA); cv2.circle(glow, (int(lx), int(ly + 40)), 110, (74, 56, 28), -1)
    fx = W * (.27 if not V else .20); fy = gy + 60 * s; u = ease((t - T_IN) / 3.2)
    if not out: px = fx - 190 * s + (dx - 120 * s - fx + 190 * s) * u; duck = math.exp(-((px - fx) / (70 * s)) ** 2); stander(fr, px, fy - 6 + 4 * math.sin(t * 8) * (u < .98), (1.05 - .28 * duck) * s, (34, 40, 58), 1, (40, 34, 34), (24, 28, 40), cap=(22, 26, 40))
    else: q = ease((t - T_DOOR) / 4.0); px = dx - 200 * s - (dx - 200 * s + 200) * q; stander(fr, px, fy - 6 + 4 * math.sin(t * 8), 1.05 * s, (34, 40, 58), -1, (40, 34, 34), (24, 28, 40), cap=(22, 26, 40)); pg(fr, [(-34, 0), (34, 0), (30, -52), (-30, -52)], (120, 104, 72), px - 6, fy - 70 * s, s)
    for x in np.arange(-40, W + 60, 92 * s):                                    # the fence, with a hole
        cv2.line(fr, (int(x), int(fy + 6)), (int(x), int(fy - 210 * s)), (92, 104, 122), 8)
    for q in range(9):
        y = fy - (12 + 24 * q) * s; hole = 88 * s * math.sqrt(max(0, 1 - ((q - 3.2) / 3.6) ** 2)); cv2.line(fr, (0, int(y)), (int(fx - hole), int(y)), (112, 126, 144), 2, cv2.LINE_AA); cv2.line(fr, (int(fx + hole), int(y)), (W, int(y)), (112, 126, 144), 2, cv2.LINE_AA)
    r = np.random.default_rng(2)
    for i in range(170): x = (W * r.random() + 50 * t * (.4 + r.random())) % W; y = (H * r.random() + 90 * t * (.5 + r.random())) % H; cv2.circle(fr, (int(x), int(y)), 2 + i % 3, (206, 216, 230), -1, cv2.LINE_AA)
    return _push(fin(fr, glow, 9), push, .6)


def garage(t, T_P, push=0.0):
    """a sack of potatoes behind a chain, and a small box that nobody guards"""
    fr = art('gar', lambda: _lockbg('saw')).copy(); fr = (fr * .55).astype(np.uint8); glow = np.zeros_like(fr); fy = gyo(.80, .62); cv2.rectangle(fr, (0, fy), (W, H), (52, 46, 44), -1); s = 1.35 if not V else 1.05; xl, xr = W * (.36 if not V else .27), W * (.70 if not V else .75); a = fade_in(t, T_P, .5)
    fr = light(fr, xl, fy - 140, 330 * s, 260 * s, (120, 90, 50), .5 + .5 * a); fr = light(fr, xr, fy - 60, 200 * s, 130 * s, (60, 110, 80), .8)
    pg(fr, [(-120, 0), (120, 0), (136, -110), (96, -230), (-96, -230), (-136, -110)], (150, 118, 78), xl, fy + 40, s); r = np.random.default_rng(6); [ci(fr, -80 + 160 * (i % 6) / 5, -232 - 26 * (i % 3) - 10 * r.random(), 34, mul((186, 146, 92), .8 + .3 * r.random()), xl, fy + 40, s) for i in range(12)]; blit(fr, text_spr('POTATOES', 'osw', int(44 * s), (70, 50, 34), 700), xl, fy + 40 - 42 * s, 1, 'cm')
    if a > 0: [ci(fr, -140 + 280 * k * (1), -150 + 20 * math.sin(k * 3.14), 11, (190, 196, 204), xl, fy + 40, s) for k in np.linspace(0, a, 18)]; pg(fr, [(-30, -132), (30, -132), (30, -80), (-30, -80)], BRASS, xl, fy + 24, s); cv2.ellipse(fr, (int(xl), int(fy + 24 - 132 * s)), (int(20 * s), int(24 * s)), 0, 180, 360, (200, 206, 212), int(8 * s), cv2.LINE_AA)
    pg(fr, [(-74, 0), (74, 0), (74, -84), (-74, -84)], (118, 126, 116), xr, fy + 40, s); pg(fr, [(-80, -84), (80, -84), (74, -100), (-74, -100)], (140, 148, 138), xr, fy + 40, s); blit(fr, text_spr('URANIUM', 'osw', int(32 * s), (236, 200, 60), 700), xr, fy + 40 - 42 * s, 1, 'cm'); [li(fr, (-140 + 60 * k, -230), (-150 + 60 * k + 26, -190), (84, 88, 92), 2, xr, fy + 40, s) for k in range(5)]; cv2.circle(glow, (int(xr), int(fy)), int(90 * s), (24, 80, 40), -1); return _push(fin(fr, glow, 9), push, .55)


def gate(t, T, push=0.0):
    """Sonya with a pot of soup, two guards at a gate"""
    fr = art('dacha', _dacha).copy(); gy = gyo(.80, .665); s = 1.18 if not V else .96; gx = W * (.60 if not V else .60); u = ease((t - T) / 3.4)
    for d in (-1, 1): pg(fr, [(d * 118, 20), (d * 158, 20), (d * 158, -330), (d * 118, -330)], (126, 92, 66), gx, gy, s); [li(fr, (d * q, 14), (d * q, -290), (64, 70, 78), 9, gx, gy, s) for q in range(12, 118, 26)]
    li(fr, (-118, -300), (118, -300), (64, 70, 78), 12, gx, gy, s)
    for d in (-1, 1): stander(fr, gx + d * 230 * s, gy + 46 * s, 1.08 * s, (62, 74, 58), -1, (50, 42, 38), (46, 54, 44), cap=(48, 58, 46)); li(fr, (-30, -210), (34, -120), (24, 24, 26), 9, gx + d * 230 * s, gy + 46 * s, 1.08 * s)
    x = -120 + ((gx - (500 if not V else 420) * s) + 120) * u; y = gy + 60 * s - 5 * abs(math.sin(t * 6)) * (u < .98); stander(fr, x, y, 1.04 * s, (206, 98, 66), 1, (104, 58, 40), (52, 60, 84), arm=(66, -150), bun=True); pot(fr, x + 88 * s, y - 128 * s, .52 * s, t); return _push(fr, push, .6)


def pot(fr, x, y, s, t, cut=0.0):
    """a pot; cut = we look through the side"""
    c = (190, 56, 46); pg(fr, [(-120, -110), (120, -110), (112, 60), (-112, 60)], c, x, y, s); [li(fr, (d * 120, -70), (d * 156, -70), (60, 60, 64), 16, x, y, s) for d in (-1, 1)]
    if cut > 0:
        k = cut; pg(fr, [(-104, -100), (104, -100), (100, 48), (-100, 48)], tuple(int(a * (1 - k) + b * k) for a, b in zip(c, (30, 26, 28))), x, y, s); pg(fr, [(-102, -78), (102, -78), (101, -26), (-101, -26)], (214, 104, 48), x, y, s); [ci(fr, q, -70 + 6 * math.sin(t * 2 + q), 11, (240, 196, 90) if q % 40 else (90, 150, 70), x, y, s) for q in (-80, -50, -10, 30, 70)]; pg(fr, [(-102, -26), (102, -26), (102, -16), (-102, -16)], (150, 156, 164), x, y, s); pg(fr, [(-40, 34), (48, 34), (48, -4), (-40, -4)], (20, 22, 28), x, y, s); pg(fr, [(-34, 29), (42, 29), (42, 1), (-34, 1)], (130, 190, 250), x, y, s)
    for q in range(3): pts = [(x + (-50 + 50 * q + 12 * math.sin(t * 1.6 + q + j * .7)) * s, y - (122 + 22 * j) * s) for j in range(6)]; cv2.polylines(fr, [np.array(pts).astype(np.int32)], False, (206, 208, 206), max(1, int(5 * s)), cv2.LINE_AA)


def soup(t, T_CUT, push=0.0):
    fr = grad(H, W, (86, 108, 96), (54, 70, 62)); r = np.random.default_rng(4); [cv2.circle(fr, (int(W * r.random()), int(H * r.random())), int(40 + 90 * r.random()), mul((104, 132, 104), .7 + .4 * r.random()), -1) for _ in range(50)]; fr = cv2.resize(cv2.GaussianBlur(cv2.resize(fr, (W // 8, H // 8)), (0, 0), 7), (W, H)); y, s = H * (.55 if not V else .56), 2.7 if not V else 2.3; k = ease((t - T_CUT) / .7)
    for d in (-1, 1): X = W / 2 + d * W * (.40 if not V else .52); pg(fr, [(-90, 420), (90, 420), (100, -190), (54, -250), (-54, -250), (-100, -190)], (62, 74, 58), X, y, 1.25); ci(fr, 0, -310, 66, SKIN, X, y, 1.25); pg(fr, [(-76, -320), (-60, -396), (60, -396), (76, -320), (d * -112, -306)], (48, 58, 46), X, y, 1.25)
    glow = np.zeros_like(fr); pot(fr, W / 2, y, s, t, k); k > 0 and cv2.circle(glow, (int(W / 2), int(y + 14 * s)), int(66 * s * .7), mul((34, 54, 84), k), -1); return _push(fin(fr, glow, 9), push, .55, .07)


def pmroom(t, T, push=0.0):
    """the prime minister at a kitchen table, with the phone from the pot"""
    fr = grad(H, W, (120, 92, 66), (84, 62, 46)); [cv2.line(fr, (0, y), (W, y), (92, 68, 48), 4) for y in range(60, H, 84)]; ty = int(H * (.80 if not V else .66)); glow = np.zeros_like(fr); wx = int(W * (.70 if not V else .70)); wy = int(H * (.16 if not V else .29)); cv2.rectangle(fr, (wx - 170, wy), (wx + 170, wy + 340), (222, 214, 196), -1); cv2.rectangle(fr, (wx - 152, wy + 18), (wx + 152, wy + 322), (150, 182, 196), -1); r = np.random.default_rng(1); [cv2.line(fr, (wx - 130 + 52 * q, wy + 18), (wx - 130 + 52 * q, wy + 322), (232, 232, 226), 11) for q in range(6)]; cv2.line(fr, (wx, wy + 18), (wx, wy + 322), (222, 214, 196), 13); gx = wx + 90 * math.sin(t * .35); ci(fr, gx, wy + 262, 25, (52, 58, 60)); cv2.rectangle(fr, (int(gx - 40), wy + 284), (int(gx + 40), wy + 322), (30, 33, 42), -1)
    h = 760 if not V else 620; X = W * (.36 if not V else .36); bust(fr, 'man', X, ty + 10, h, 1); cv2.rectangle(fr, (0, ty), (W, H), (132, 92, 58), -1); cv2.rectangle(fr, (0, ty), (W, ty + 14), (166, 120, 80), -1); k = h / 1120 * 2; hx, hy = X + (396 - 200) * k, ty + 10 - (560 - 446) * k; pg(fr, [(-20, 34), (20, 30), (20, -46), (-20, -42)], (18, 20, 26), hx, hy, 1.3); pg(fr, [(-16, 26), (16, 23), (16, -38), (-16, -35)], (150, 200, 250), hx, hy, 1.3); cv2.circle(glow, (int(hx), int(hy)), 110, (40, 70, 110), -1); pot(fr, W * (.72 if not V else .76), ty - 58 * .95, .95 if not V else .84, t)
    q = min(1, max(0, (t - T) / 60)); return _push(fin(fr, glow, 9), push, .55)


def barrels(t, u, push=0.0):
    """1994: white barrels, a team in blue, one after the other"""
    fr = art('bar', lambda: (_lockbg('old') * .72).astype(np.uint8)).copy(); fy = gyo(.80, .625); cv2.rectangle(fr, (0, fy - 210), (W, fy), mul((120, 92, 66), .42), -1); cv2.rectangle(fr, (0, fy), (W, H), (70, 62, 56), -1); glow = np.zeros_like(fr); s = 1.1 if not V else .95; n = 14 if not V else 8
    for x in (W * .2, W * .5, W * .8): cv2.line(fr, (int(x), 0), (int(x), int(H * (.16 if not V else .27))), (30, 28, 28), 5); cv2.circle(fr, (int(x), int(H * (.17 if not V else .28))), 18, (255, 236, 190), -1, cv2.LINE_AA); cv2.circle(glow, (int(x), int(H * (.19 if not V else .30))), 90, (70, 54, 28), -1)
    for i in range(n * 2):
        j, q = divmod(i, n); x = W * (q + .5) / n; y = fy - 6 + 86 * j * s; k = fade_in(u * n * 2, i, .8)
        if k > 0: y -= 60 * (1 - k); pg(fr, [(-46, 0), (46, 0), (46, -118), (-46, -118)], (190, 196, 200), x, y, s); cv2.ellipse(fr, (int(x), int(y - 118 * s)), (int(46 * s), int(11 * s)), 0, 0, 360, (216, 220, 224), -1, cv2.LINE_AA); [li(fr, (-46, z), (46, z), (150, 156, 162), 4, x, y, s) for z in (-40, -80)]
    for i in range(4 if not V else 3): x = W * (.14 + .25 * i if not V else .2 + .3 * i) + 40 * math.sin(t * .7 + i * 2); stander(fr, x, fy + (180 if not V else 210) * s, 1.12 * s, (52, 86, 140), 1 if math.cos(t * .7 + i * 2) > 0 else -1, ((60, 44, 38), (150, 110, 60), (40, 34, 34), (90, 60, 44))[i], (44, 72, 118), arm=(60, -130))
    return _push(fin(fr, glow, 9), push, .55)


def bigplane(fr, x, y, s, d=1, c=(120, 130, 142)):
    """a giant transport plane in the air, seen from the side"""
    pg(fr, [(-330, -20), (-300, -52), (250, -60), (330, -30), (352, 0), (320, 22), (180, 34), (-180, 30)], c, x, y, s, d); pg(fr, [(-330, -20), (-372, -190), (-300, -190), (-226, -52)], mul(c, .9), x, y, s, d); pg(fr, [(-400, -186), (-268, -186), (-290, -204), (-390, -204)], mul(c, 1.1), x, y, s, d); pg(fr, [(90, -44), (-30, -44), (-150, 62), (-96, 62)], mul(c, .74), x, y, s, d); [pg(fr, [(a, b), (a + 74, b), (a + 74, b + 30), (a, b + 30)], mul(c, .6), x, y, s, d) for a, b in ((-30, 0), (-92, 40))]; pg(fr, [(286, -44), (322, -28), (300, -24), (278, -30)], (30, 40, 54), x, y, s, d)


def planes3(t, T, push=0.0):
    fr = grad(H, W, (28, 40, 74), (206, 150, 110)); r = np.random.default_rng(8); gy = gyo(.86, .70)
    for q in range(10): pg(fr, [(-W * .16, 0), (W * .16, 0), (0, -H * (.10 + .12 * r.random()))], (82, 84, 110), W * q / 9, gy)
    cv2.rectangle(fr, (0, gy), (W, H), (196, 200, 212), -1); k = t - T
    for i in range(3): u = k * .055 + .30 - .27 * i if not V else k * .075 + .42 - .42 * i; s = (.86 - .12 * i) * (1.0 if not V else .80); x = W * (u + .10); y = H * ((.42 if not V else .44) - .16 * (u) + .035 * i); bigplane(fr, x, y, s)
    return _push(fr, push, .5)


def bordercar(t, T_G, push=0.0):
    """the border at night: Lena, Jānis, a car and a handcar"""
    fr = art('nwFalse', lambda: _nightwood(False)).copy(); glow = np.zeros_like(fr); gy = gyo(); s = 1.22 if not V else 1.0; X = W * (.56 if not V else .54); rails(fr, gy); handcar_(fr, X + 330 * s, gy, s, 0, False)
    pg(fr, [(-210, 0), (150, 0), (160, -60), (90, -74), (40, -134), (-110, -134), (-160, -76), (-214, -64)], (74, 88, 116), X - 420 * s, gy + 70 * s, s); pg(fr, [(-96, -78), (62, -78), (30, -122), (-92, -122)], (30, 40, 56), X - 420 * s, gy + 70 * s, s); [ci(fr, q, 0, 31, (18, 20, 24), X - 420 * s, gy + 70 * s, s) for q in (-130, 86)]; cv2.circle(glow, (int(X - 262 * s), int(gy + 26 * s)), int(66 * s), (130, 116, 80), -1); cv2.circle(fr, (int(X - 262 * s), int(gy + 26 * s)), 11, (255, 250, 226), -1, cv2.LINE_AA)
    for q in range(5): pg(fr, [(0, -44 * q), (22, -44 * q), (22, -44 * q - 44), (0, -44 * q - 44)], (222, 60, 54) if q % 2 else (232, 234, 236), X + 170 * s, gy + 30, s)
    k = ease((t - T_G) / 1.0); stander(fr, X - 130 * s, gy + 84 * s, 1.1 * s, (58, 74, 104), 1, (180, 146, 92), (44, 54, 78), arm=(66, -178), bun=True); stander(fr, X + 74 * s, gy + 84 * s, 1.1 * s, JAN['col'], -1, JAN['hair'], arm=(66, -178) if k > .3 else None)
    x, y = X + (-52 + 50 * k) * s, gy - 108 * s; pg(fr, [(-20, 0), (20, 0), (20, 30), (-20, 30)], BRASS, x, y, 1.3 * s); cv2.ellipse(fr, (int(x), int(y)), (int(17 * s), int(24 * s)), 0, 180, 360, (206, 212, 218), int(7 * s), cv2.LINE_AA); cv2.circle(glow, (int(x), int(y + 14)), int(60 * s), (130, 100, 40), -1); return _push(fin(fr, glow, 10), push, .6)


def handcar(t, chase=False, push=0.0, morning=0.0):
    """thirty kilometres through the forest; chase = search lights"""
    d = -1 if chase else 1; sp = 330 if not chase else 520; bg = art('hbg', _hbg); fr = grad(H, W, (8, 14, 30), (38, 54, 74)) if morning <= 0 else grad(H, W, tuple(int(8 + 80 * morning) for _ in 'abc'), (int(38 + 170 * morning), int(54 + 90 * morning), int(74 + 50 * morning))); glow = np.zeros_like(fr); gy = gyo(); cv2.circle(fr, (int(W * .78), int(H * (.18 if not V else .30))), 52, (228, 232, 224), -1, cv2.LINE_AA)
    for i, (im, k) in enumerate(bg): im = im[-min(im.shape[0], gy + 6):]; o = int(t * sp * k * d) % im.shape[1]; w = np.take(im, (np.arange(W) + o) % im.shape[1], axis=1); y0 = gy - im.shape[0] + 10; a = w[..., 3:4].astype(np.float32) / 255; fr[y0:y0 + im.shape[0]] = (fr[y0:y0 + im.shape[0]] * (1 - a) + w[..., :3] * (1 + .9 * morning) * a).clip(0, 255).astype(np.uint8)
    cv2.rectangle(fr, (0, gy - 4), (W, H), (17, 27, 26), -1); cv2.rectangle(fr, (0, gy), (W, gy + 26), (38, 44, 48), -1); [cv2.rectangle(fr, (int(x), gy + 6), (int(x) + 34, gy + 20), (22, 26, 28), -1) for x in np.arange(-80 - (t * sp * d) % 74, W + 40, 74)]; cv2.line(fr, (0, gy + 3), (W, gy + 3), (120, 128, 136), 5); s = 1.5 if not V else 1.35; x = W * (.52 if not V else .54); handcar_(fr, x, gy, s, t * (4.6 if not chase else 7.4), d=d)
    lx, ly = x + 126 * s * d, gy - 66 * s; cv2.circle(fr, (int(lx), int(ly)), 11, (255, 250, 220), -1, cv2.LINE_AA); m = np.zeros((H // 8, W // 8), np.float32); cv2.fillPoly(m, [(np.array([(lx, ly - 6), (lx, ly + 6), (lx + 900 * d, ly + 170), (lx + 900 * d, ly - 170)]) / 8).astype(np.int32)], 1.0); m = cv2.resize(cv2.GaussianBlur(m, (0, 0), 4), (W, H))[..., None] * .5; fr = (fr.astype(np.float32) * (1 + .8 * m) + np.array([60, 54, 34], np.float32) * m).clip(0, 255).astype(np.uint8); cv2.circle(glow, (int(lx), int(ly)), 70, (190, 160, 100), -1)
    if chase and morning <= .4: fr, glow = beams(fr, glow, t, 1.0)
    for i in range(7): x = (W + 300) * ((i * .37 - t * sp * 1.9 * d / W) % 1.0) - 150; cv2.rectangle(fr, (int(x), gy + 60), (int(x) + 26, H), (8, 13, 14), -1) if not V else None
    return _push(fin(fr, glow, 9), push, .6)


def _hbg():
    o = []
    for k, (hh, n, c) in ((.16, (.34, 46, (22, 38, 44))), (.42, (.44, 30, (15, 28, 32))), (.8, (.58, 11, (9, 18, 21)))):
        h, w = int(H * hh * 1.25), 2400; im = np.zeros((h, w, 3), np.uint8); m = np.zeros((h, w), np.uint8); r = np.random.default_rng(int(n * 7))
        for _ in range(n):
            x = r.random() * w; z = H * hh * (.75 + .4 * r.random()) * (.8 if V else 1); wd = z * .19
            for q in range(5):
                a, b = h - z * (.08 + .17 * q), h - z * (.08 + .17 * q) - z * .32
                for sh in (-w, 0, w): T_ = np.array([(x + sh - wd * (1 - .17 * q), a), (x + sh + wd * (1 - .17 * q), a), (x + sh, b)]).astype(np.int32); cv2.fillPoly(im, [T_], mul(c, .9 + .05 * q), cv2.LINE_AA); cv2.fillPoly(m, [T_], 255, cv2.LINE_AA)
            for sh in (-w, 0, w): cv2.rectangle(im, (int(x + sh - 5), int(h - z * .1)), (int(x + sh + 5), h), mul(c, .7), -1); cv2.rectangle(m, (int(x + sh - 5), int(h - z * .1)), (int(x + sh + 5), h), 255, -1)
        o.append((np.dstack([im, m]), k))
    return o


def bomber(t, kind, T=0.0, push=0.0):
    """night: a bomber with missiles under the wing; look = one man with a flashlight"""
    fr = grad(H, W, (10, 16, 34), (42, 54, 78)); r = np.random.default_rng(9); [fr.__setitem__((int(H * .5 * r.random()), int(W * r.random())), int(80 + 120 * r.random())) for _ in range(160)]; gy = gyo(.82, .64); cv2.rectangle(fr, (0, gy), (W, H), (44, 48, 56), -1); [cv2.line(fr, (int(x), gy + 60), (int(x + 120), gy + 60), (150, 146, 110), 7) for x in range(0, W, 240)]; glow = np.zeros_like(fr); s = 1.32 if not V else .82; X = W * (.50 if not V else .52); c = (84, 94, 108); y = gy - 210 * s
    pg(fr, [(-700, -40), (-640, -74), (560, -84), (650, -50), (690, 0), (640, 34), (400, 48), (-420, 40)], c, X, y, s); pg(fr, [(-700, -40), (-740, -270), (-660, -270), (-500, -72)], mul(c, .9), X, y, s); pg(fr, [(590, -62), (640, -44), (612, -36), (574, -48)], (24, 32, 44), X, y, s); [(li(fr, (q, 40), (q, 170), (60, 66, 74), 12, X, y, s), ci(fr, q - 18, 186, 24, (18, 20, 24), X, y, s), ci(fr, q + 24, 186, 24, (18, 20, 24), X, y, s)) for q in (-330, 330)]
    pg(fr, [(-250, -20), (300, -28), (260, 22), (-300, 34)], mul(c, .72), X, y, s); u = t - T
    for i in range(6):
        a, b = -214 + 160 * (i % 3), 62 + 44 * (i // 3); on = u > .22 * i if kind == 'night' else u > 0; cc = (236, 236, 238) if not on else (240, 110, 80); pg(fr, [(0, 0), (126, 0), (150, 9), (126, 18), (0, 18)], cc, X + a * s, y + b * s, s); pg(fr, [(0, 0), (-16, -14), (12, 0)], mul(cc, .8), X + a * s, y + b * s, s); on and cv2.circle(glow, (int(X + (a + 130) * s), int(y + (b + 9) * s)), int(34 * s), (190, 50, 26), -1); li(fr, (a + 60, 24), (a + 60, b), (60, 66, 74), 6, X, y, s)
    if kind == 'look':
        q = ease(u / 1.6 + 1); fx = X + (-430 if not V else -470) * s; stander(fr, fx, gy + 40, 1.0 if not V else .95, (84, 96, 70), 1, (60, 44, 38), (70, 82, 58), arm=(70, -214), cap=(64, 76, 54)); hs = 1.0 if not V else .95; hx, hy = fx + 74 * hs, gy + 40 - 216 * hs; m = np.zeros((H // 4, W // 4), np.float32); ex, ey = X + 30 * s, y + 84 * s; w = 100 * s; cv2.fillPoly(m, [(np.array([(hx, hy - 6), (hx, hy + 6), (ex, ey + w), (ex, ey - w)]) / 4).astype(np.int32)], 1.0); m = cv2.resize(cv2.GaussianBlur(m, (0, 0), 5), (W, H))[..., None] * .8; fr = (fr.astype(np.float32) * (.62 + .9 * m) + np.array([70, 66, 48], np.float32) * m).clip(0, 255).astype(np.uint8); cv2.circle(fr, (int(hx), int(hy)), 9, (255, 250, 226), -1, cv2.LINE_AA)
    return _push(fin(fr, glow, 9), push, .55)


def petrol(t, T, push=0.0):
    """one camera, one petrol station: a truck with an ice cream, and a boy who waves"""
    fr = grad(H, W, (120, 158, 184), (222, 206, 180)); r = np.random.default_rng(14); gy = gyo(.80, .635); _pines(fr, r, gy - 6, 30, H * .20, (84, 116, 98)); cv2.rectangle(fr, (0, gy - 10), (W, H), (104, 106, 112), -1); s = 1.2 if not V else .94; X = W * .52
    pg(fr, [(-560, -430), (330, -430), (330, -372), (-560, -372)], (220, 224, 228), X, gy, s); pg(fr, [(-560, -390), (330, -390), (330, -372), (-560, -372)], (60, 130, 190), X, gy, s); [li(fr, (q, 0), (q, -380), (176, 182, 188), 20, X, gy, s) for q in (-440, 220)]; [(pg(fr, [(q - 34, 0), (q + 34, 0), (q + 34, -170), (q - 34, -170)], (206, 210, 214), X, gy, s), pg(fr, [(q - 24, -100), (q + 24, -100), (q + 24, -150), (q - 24, -150)], (40, 56, 70), X, gy, s)) for q in (-440, 220)]
    u = ease((t - T) / 2.6); glow = np.zeros_like(fr); v = max(0, t - T - 6.5) if False else 0; icetruck(fr, glow, X + (-1250 + 1180 * u) * s if not V else X + (-900 + 830 * u) * s, gy + 80 * s, 1.18 * s, 1, 0, sign=True)
    bx = X + (410 if not V else 430) * s; stander(fr, bx, gy + 110 * s, .66 * s, (224, 186, 60), -1, (120, 80, 46), (60, 90, 150), arm=(48 + 14 * math.sin(t * 8), -300)); g = fr.mean(2, keepdims=True); fr = (fr * .62 + g * np.array([.80, 1.0, .92], np.float32) * .32).clip(0, 255).astype(np.uint8); fr[::4] = (fr[::4] * .86).astype(np.uint8)
    x, y = (60, 210) if not V else (60, 560); blit(fr, text_spr('CAM 07 · 22 JUN 2036 · 06:42', 'mono', 30 if not V else 32, (240, 250, 244), 500, stroke=2), x, y, 1); (int(t * 1.6) % 2) and cv2.circle(fr, (int(x + (560 if not V else 610)), y + 18), 11, (235, 50, 40), -1, cv2.LINE_AA); return _push(fr, push, .6)


def _thief(sc, t):
    """the picture that the general shows"""
    h, w = sc.shape[:2]; sc[:] = grad(h, w, (30, 44, 40), (16, 24, 22)); gy = int(h * .86); cv2.rectangle(sc, (0, gy), (w, h), (22, 30, 28), -1); cv2.rectangle(sc, (int(w * .30), int(h * .10)), (w, gy), (56, 72, 58), -1); cv2.rectangle(sc, (int(w * .44), int(h * .17)), (int(w * .72), gy), (178, 190, 150), -1); [cv2.rectangle(sc, (int(w * (.60 + .055 * q)), int(h * .48)), (int(w * (.60 + .055 * q)) + 42, gy), (214, 224, 210), -1) for q in range(2)]; stander(sc, w * .52, gy + 6, 1.18 * h / 600, (72, 100, 90), 1, (170, 160, 120), arm=(66, -190)); sc[::4] = (sc[::4] * .8).astype(np.uint8); cv2.circle(sc, (int(w * .53), int(h * .48)), int(h * .34), (235, 60, 48), 8, cv2.LINE_AA)


def twopics(t, T, push=0.0):
    """two pictures, two halves of the world"""
    fr = grad(H, W, (24, 28, 44), (12, 14, 24)); w, h = (700, 470) if not V else (480, 420); y = int(H * (.20 if not V else .36)); xs = (W // 2 - w - 40, W // 2 + 40) if not V else (W // 2 - w - 16, W // 2 + 16); r_ = ease((t - T) / .6)
    a = np.zeros((h, w, 3), np.uint8); a[:] = (36, 40, 56); pw = int(w * .62); x0 = (w - pw) // 2; cv2.rectangle(a, (x0, 20), (x0 + pw, h), (238, 232, 216), -1); blit_(a, text_spr('ПРИКАЗ', 'osw', 44, (30, 30, 36), 700), w // 2, 36); [cv2.rectangle(a, (x0 + 36, 116 + 34 * q), (x0 + pw - 36 - 50 * (q % 2), 130 + 34 * q), (120, 118, 116), -1) for q in range(5)]; blit_(a, text_spr('1 ×', 'osw', 60, (190, 40, 36), 700), int(x0 + pw * .30), h - 160); wbox(a, x0 + pw * .62, h - 88, .42); p = [(int(x0 + pw * .30 + 6 * q), int(h - 46 + 18 * math.sin(q * 1.1) * math.exp(-q * .05))) for q in range(26)]; cv2.polylines(a, [np.array(p)], False, (28, 50, 150), 4, cv2.LINE_AA)
    b = np.zeros((h, w, 3), np.uint8); _thief(b, t)
    for im, x, c, tx in ((a, xs[0], EUC, 'BRUSSELS SHOWS THIS'), (b, xs[1], (235, 80, 64), 'MOSCOW SHOWS THIS')): cv2.rectangle(fr, (x - 8, y - 8), (x + w + 8, y + h + 8), c, -1); fr[y:y + h, x:x + w] = im; blit(fr, text_spr(tx, 'osw', 40 if not V else 36, (255, 255, 255), 700), x + w / 2, y - 66, 1, 'ct')
    bw = xs[1] + w - xs[0]; by = y + h + 60; m = .5 * r_; k = .012 * math.sin(t * 2.4); cv2.rectangle(fr, (xs[0], by), (xs[0] + bw, by + 64), (36, 40, 52), -1); cv2.rectangle(fr, (xs[0], by), (int(xs[0] + bw * (m + k * r_)), by + 64), mul(EUC, .8), -1); cv2.rectangle(fr, (int(xs[0] + bw * (1 - m + k * r_)), by), (xs[0] + bw, by + 64), (196, 56, 46), -1); blit(fr, text_spr('HALF OF THE WORLD', 'osw', 34, (255, 255, 255), 700), xs[0] + 24, by + 10, r_); blit(fr, text_spr('THE OTHER HALF', 'osw', 34, (255, 255, 255), 700), xs[0] + bw - 24, by + 10, r_, 'rt'); return _push(fr, push, .5)


def headset(t, T, push=0.0):
    """Jānis takes off the headphones and calls"""
    fr = art('nwFalse', lambda: _nightwood(False)).copy() if False else art('nwTrue', lambda: _nightwood(True)).copy(); fr = (fr * .78).astype(np.uint8); by = H * (1.02 if not V else .70); k = ease((t - T) / .8); s = 1.0 if not V else .84
    gy = gyo(.80, .64); [(li(fr, (0, 0), (0, -150), (70, 78, 86), 8, W * x, gy + 60, s), cv2.ellipse(fr, (int(W * x), int(gy + 60 - 170 * s)), (int(30 * s), int(42 * s)), 0, 0, 360, (50, 58, 66), -1, cv2.LINE_AA)) for x in (.58, .72, .86)]; bust(fr, 'janis' if k < .3 else 'janis0', W * (.32 if not V else .40), by, 860 if not V else 640, 1)
    if V: cv2.rectangle(fr, (0, int(by) - 20), (W, H), (52, 60, 48), -1)
    h = 860 if not V else 640; q = h / 560; X = W * (.32 if not V else .40) + (396 - 200) * q * .98; Y = by - (560 - 440) * q; pg(fr, [(-20, 34), (20, 30), (20, -46), (-20, -42)], (18, 20, 26), X, Y, 1.5); pg(fr, [(-16, 26), (16, 23), (16, -38), (-16, -35)], (150, 200, 250), X, Y, 1.5); return _push(fr, push, .5)
