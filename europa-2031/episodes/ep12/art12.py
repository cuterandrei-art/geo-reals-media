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
