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
