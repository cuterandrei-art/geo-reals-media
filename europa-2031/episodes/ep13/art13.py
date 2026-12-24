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
