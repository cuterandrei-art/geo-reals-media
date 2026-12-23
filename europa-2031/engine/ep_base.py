"""War-simulation renderer: night-lights map + HUD, 9:16 (TikTok/Shorts) or 16:9 (YouTube).

usage: python3 sim_render.py v|h out.mp4 [--sheet] [--from T --to T]
Base map: NASA GIBS VIIRS City Lights 2012 (public domain). Borders: Natural Earth (public domain).
"""
import json, math, os, sys, time, urllib.request
from functools import lru_cache
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
from shapely.geometry import shape, box
from shapely.ops import transform

MODE = sys.argv[1]
OUT = sys.argv[2]
SHEET = '--sheet' in sys.argv
PART = int(sys.argv[sys.argv.index('--part') + 1]) if '--part' in sys.argv else 0
T_FROM = float(sys.argv[sys.argv.index('--from') + 1]) if '--from' in sys.argv else 0.0
T_TO = float(sys.argv[sys.argv.index('--to') + 1]) if '--to' in sys.argv else None
V = MODE == 'v'
W, H = (1080, 1920) if V else (1920, 1080)
SHORT = min(W, H)
FPS = 30
FY = 0.58 if V else 0.56
HERE = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(HERE, 'assets')
CACHE = os.path.join(HERE, '.tiles')
LIGHTS = ("https://gibs.earthdata.nasa.gov/wmts/epsg3857/best/VIIRS_CityLights_2012/default/"
          "default/GoogleMapsCompatible_Level8/{z}/{y}/{x}.jpeg")

TL = json.load(open(os.path.join(HERE, 'timeline.json')))
LN = {x['id']: x for x in TL['lines']}
WORDS = json.load(open(os.path.join(HERE, 'words.json')))
TOTAL = TL['total'] + 0.4
LN_LIST = TL['lines']


def S(i): return LN[i]['start']
def E(i): return LN[i]['start'] + LN[i]['dur']


def word_at(line, key, frac=0.5, nth=1):
    k = 0
    for w in WORDS:
        if w.get('line') == line and key.lower() in w['w'].lower():
            k += 1
            if k == nth:
                return w['s']
    return S(line) + frac * LN[line]['dur']


# ------------------------------------------------------------------ projection & camera
Z8 = 256 * 2 ** 8


def merc(lon, lat):
    lon = np.asarray(lon, dtype=np.float64); lat = np.clip(np.asarray(lat, dtype=np.float64), -85, 85)
    x = (lon + 180.0) / 360.0 * Z8
    s = np.sin(np.radians(lat))
    y = (0.5 - np.log((1 + s) / (1 - s)) / (4 * np.pi)) * Z8
    return x, y


def cam(lon, lat, km):
    x, y = merc(lon, lat)
    mpp = 40075016.686 * math.cos(math.radians(lat)) / Z8
    return np.array([float(x), float(y), SHORT / (km * 1000.0 / mpp)])


def ease(t):
    t = min(max(t, 0.0), 1.0)
    return t * t * (3 - 2 * t)


def lerp_cam(a, b, t):
    t = ease(t)
    return np.array([a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t,
                     math.exp(math.log(a[2]) + (math.log(b[2]) - math.log(a[2])) * t)])


def scr(lon, lat, c):
    x, y = merc(lon, lat)
    return (x - c[0]) * c[2] + W / 2, (y - c[1]) * c[2] + H * FY


def scr8(px, py, c):
    return (px - c[0]) * c[2] + W / 2, (py - c[1]) * c[2] + H * FY


# ------------------------------------------------------------------ high-resolution base map (NASA GIBS, public domain)
GIBS = "https://gibs.earthdata.nasa.gov/wmts/epsg3857/best/{L}/default/{T}GoogleMapsCompatible_Level{M}/{z}/{y}/{x}.{e}"
LAYERS = {
    'bm':  dict(L='VIIRS_Black_Marble', T='2016-01-01/', M=8, e='png', maxz=8),
    'imp': dict(L='Landsat_Global_Man-made_Impervious_Surface', T='', M=12, e='png', maxz=12),
    'rel': dict(L='ASTER_GDEM_Greyscale_Shaded_Relief', T='', M=12, e='jpeg', maxz=12),
}


def tile(layer, z, x, y):
    n = 2 ** z; x %= n
    cfg = LAYERS[layer]
    ch = 4 if layer == 'imp' else 3
    if y < 0 or y >= n:
        return np.zeros((256, 256, ch), np.uint8)
    p = os.path.join(CACHE, layer, str(z), str(x), f'{y}.{cfg["e"]}')
    if not os.path.exists(p):
        os.makedirs(os.path.dirname(p), exist_ok=True)
        url = GIBS.format(L=cfg['L'], T=cfg['T'], M=cfg['M'], z=z, y=y, x=x, e=cfg['e'])
        data = b''
        for k in range(4):
            try:
                data = urllib.request.urlopen(url, timeout=30).read(); break
            except urllib.error.HTTPError as e:
                if e.code in (400, 404): break
                time.sleep(1 + k)
            except Exception:
                time.sleep(1 + k)
        open(p, 'wb').write(data)
    im = cv2.imread(p, cv2.IMREAD_UNCHANGED) if os.path.getsize(p) else None
    if im is None:
        return np.zeros((256, 256, ch), np.uint8)
    if im.ndim == 2:
        im = cv2.cvtColor(im, cv2.COLOR_GRAY2BGR)
    if ch == 4 and im.shape[2] == 3:
        im = np.dstack([im, np.full(im.shape[:2], 255, np.uint8)])
    if ch == 3 and im.shape[2] == 4:
        im = im[..., :3]
    return im  # BGR(A)


def mosaic(layer, z, tx0, tx1, ty0, ty1):
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(16) as ex:
        list(ex.map(lambda q: tile(layer, z, *q), [(tx, ty) for ty in range(ty0, ty1 + 1) for tx in range(tx0, tx1 + 1)]))
    return np.concatenate([np.concatenate([tile(layer, z, tx, ty) for tx in range(tx0, tx1 + 1)], 1)
                           for ty in range(ty0, ty1 + 1)], 0)


class HiResMap:
    """Per-scene base (dark land with high-res relief) and lights (built-up surfaces x Black Marble radiance)."""

    def __init__(self, cams):
        smax = max(c[2] for c in cams)
        z = int(min(11, max(3, math.floor(8 + math.log2(smax)) + 1)))
        zf = min(12, z + 1)
        xs, ys = [], []
        for c in cams:
            xs += [c[0] - W / 2 / c[2] * 1.12, c[0] + W / 2 / c[2] * 1.12]
            ys += [c[1] - H * FY / c[2] * 1.08, c[1] + H * (1 - FY) / c[2] * 1.08]
        while True:
            f = 2 ** (zf - 8)
            tx0, tx1 = int(min(xs) * f // 256), int(max(xs) * f // 256)
            ty0, ty1 = int(max(min(ys) * f, 0) // 256), int(min(max(ys) * f, 256 * 2 ** zf - 1) // 256)
            if (tx1 - tx0 + 1) * (ty1 - ty0 + 1) <= 520 or zf <= 4:
                break
            zf -= 1
        t0 = time.time()
        imp = mosaic('imp', zf, tx0, tx1, ty0, ty1)
        rel = mosaic('rel', zf, tx0, tx1, ty0, ty1)
        zb = min(8, zf)
        fb = 2 ** (zf - zb)
        bm = mosaic('bm', zb, tx0 // fb, tx1 // fb, ty0 // fb, ty1 // fb)
        hm, wm = imp.shape[:2]
        # Black Marble resampled onto the fine grid
        ox_b, oy_b = (tx0 // fb) * 256 * fb, (ty0 // fb) * 256 * fb
        bm = cv2.resize(bm, (bm.shape[1] * fb, bm.shape[0] * fb), interpolation=cv2.INTER_CUBIC)
        bm = bm[ty0 * 256 - oy_b: ty0 * 256 - oy_b + hm, tx0 * 256 - ox_b: tx0 * 256 - ox_b + wm]
        bmL = bm.max(2).astype(np.float32) * (1 / 255.0); del bm
        bmL = np.clip((bmL - 0.12) / 0.88, 0, 1)
        g = imp[..., 1].astype(np.float32); a = imp[..., 3] > 0; del imp
        I = np.where(a, np.clip(1 - (g - 50) / 182.0, 0, 1), 0).astype(np.float32) ** 0.6; del g, a
        city = cv2.GaussianBlur(bmL, (0, 0), 1.5)
        core = np.clip(I * (0.55 + 2.6 * city) + 0.9 * np.clip(bmL - 0.06, 0, 1) ** 1.1, 0, 1.6).astype(np.float32)
        del I, city
        sig = max(1.0, 1.2 * fb ** 0.5)
        g1 = cv2.GaussianBlur(core, (0, 0), sig * 1.6)
        g2 = cv2.GaussianBlur(bmL, (0, 0), sig * 6); del bmL
        hm2, wm2 = hm // 2, wm // 2
        chans = []
        for cc, c1, c2 in [(1.0, 1.0, 0.95), (0.90, 0.62, 0.50), (0.70, 0.28, 0.20)]:
            ch = core * cc + g1 * (c1 * 0.95) + g2 * (c2 * 0.85)
            chans.append((cv2.resize(ch, (wm2, hm2), interpolation=cv2.INTER_AREA) * 120).clip(0, 255).astype(np.uint8))
        del core, g1, g2
        self.lights = np.dstack(chans); del chans
        # land / sea with relief
        land = np.zeros((hm, wm), np.uint8)
        ox, oy = tx0 * 256, ty0 * 256
        fz = 2 ** (zf - 8)
        for iso in COUNTRIES_RAW:
            for p in polys(iso, 0.05 / fz * 4):
                q = np.round(np.c_[p[:, 0] * fz - ox, p[:, 1] * fz - oy]).astype(np.int32)
                cv2.fillPoly(land, [q], 255, cv2.LINE_AA)
        landf = cv2.GaussianBlur(land, (0, 0), 0.8).astype(np.float32)[..., None] / 255
        r = cv2.cvtColor(rel, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255.0
        shade = np.clip(0.6 + 2.6 * (r - 0.52), 0.2, 1.6)[..., None]
        landc = np.array([25, 30, 42], np.float32) * shade
        seac = np.array([5, 9, 19], np.float32)
        base = landc * landf + seac * (1 - landf)
        self.base = cv2.resize(base, (wm2, hm2), interpolation=cv2.INTER_AREA).clip(0, 255).astype(np.uint8)
        del base
        self.f = fz / 2.0
        self.ox, self.oy = ox / 2.0, oy / 2.0
        print(f'  map z{zf} {wm}x{hm} tiles={(tx1 - tx0 + 1) * (ty1 - ty0 + 1)} {time.time() - t0:.0f}s', flush=True)

    def _M(self, c):
        s = c[2] / self.f
        return np.float32([[s, 0, (self.ox / self.f - c[0]) * c[2] + W / 2],
                           [0, s, (self.oy / self.f - c[1]) * c[2] + H * FY]])

    def render(self, c):
        M = self._M(c)
        b = cv2.warpAffine(self.base, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT,
                           borderValue=(5, 9, 19))
        l = cv2.warpAffine(self.lights, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
        return b, l


# ------------------------------------------------------------------ countries
NATO = set('ALB BEL BGR HRV CZE DNK EST FIN FRA DEU GRC HUN ISL ITA LVA LTU LUX MNE NLD MKD NOR POL PRT ROU SVK '
           'SVN ESP SWE TUR GBR'.split())
RED = {'RUS', 'BLR'}


def _load_countries():
    d = json.load(open(os.path.join(A, 'ne_10m_admin_0_countries.geojson')))
    out = {}
    region = box(-25, 25, 70, 75)
    for ft in d['features']:
        g = shape(ft['geometry'])
        if not g.intersects(region):
            continue
        g = g.intersection(box(-30, 20, 90, 80))
        g8 = transform(lambda x, y, z=None: merc(x, y), g)
        out[ft['properties']['ADM0_A3']] = g8
    return out


COUNTRIES = _load_countries()
COUNTRIES_RAW = list(COUNTRIES.keys())


@lru_cache(maxsize=None)
def polys(iso, tol):
    g = COUNTRIES[iso].simplify(tol, preserve_topology=False)
    geoms = getattr(g, 'geoms', [g])
    return [np.asarray(p.exterior.coords, np.float64) for p in geoms if p.geom_type == 'Polygon' and not p.is_empty]


def tol_for(c):
    return max(0.04, 0.7 / c[2])


def scr_polys(isos, c):
    tol = round(tol_for(c), 2)
    vx0, vx1 = c[0] - W / 2 / c[2] - 20 / c[2], c[0] + W / 2 / c[2] + 20 / c[2]
    vy0, vy1 = c[1] - H * FY / c[2] - 20 / c[2], c[1] + H * (1 - FY) / c[2] + 20 / c[2]
    out = []
    for iso in isos:
        if iso not in COUNTRIES:
            continue
        b = COUNTRIES[iso].bounds
        if b[2] < vx0 or b[0] > vx1 or b[3] < vy0 or b[1] > vy1:
            continue
        for p in polys(iso, tol):
            q = np.empty_like(p)
            q[:, 0] = (p[:, 0] - c[0]) * c[2] + W / 2
            q[:, 1] = (p[:, 1] - c[1]) * c[2] + H * FY
            out.append(np.round(q).astype(np.int32))
    return out


# ------------------------------------------------------------------ text
FONTS = {'osw': 'Oswald.ttf', 'mont': 'Montserrat.ttf', 'mono': 'IBMPlexMono-Medium.ttf'}


@lru_cache(maxsize=None)
def font(name, size, weight=700):
    f = ImageFont.truetype(os.path.join(A, FONTS[name]), size)
    try:
        f.set_variation_by_axes([weight])
    except Exception:
        pass
    return f


@lru_cache(maxsize=4096)
def text_spr(txt, name, size, fill=(255, 255, 255), weight=700, stroke=0, sfill=(0, 0, 0), track=0):
    f = font(name, size, weight)
    if track:
        widths = [f.getlength(ch) + track for ch in txt]
        w = int(sum(widths)) + 2 * stroke + 8
    else:
        bb = f.getbbox(txt, stroke_width=stroke); w = bb[2] - bb[0] + 2 * stroke + 8
    asc, desc = f.getmetrics()
    h = asc + desc + 2 * stroke + 6
    im = Image.new('RGBA', (max(w, 1), h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if track:
        x = stroke + 2
        for ch, cw in zip(txt, widths):
            d.text((x, stroke + 2), ch, font=f, fill=fill + (255,), stroke_width=stroke, stroke_fill=sfill + (255,))
            x += cw
    else:
        d.text((stroke + 2 - f.getbbox(txt, stroke_width=stroke)[0], stroke + 2), txt, font=f, fill=fill + (255,),
               stroke_width=stroke, stroke_fill=sfill + (255,))
    return np.array(im)


def blit(fr, spr, x, y, alpha=1.0, anchor='lt'):
    h, w = spr.shape[:2]
    if 'c' in anchor[0]: x -= w // 2
    if anchor[0] == 'r': x -= w
    if anchor[1] == 'm': y -= h // 2
    if anchor[1] == 'b': y -= h
    x, y = int(x), int(y)
    x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + w, W), min(y + h, H)
    if x0 >= x1 or y0 >= y1 or alpha <= 0:
        return
    s = spr[y0 - y:y1 - y, x0 - x:x1 - x]
    a = s[..., 3:4].astype(np.float32) / 255.0 * alpha
    reg = fr[y0:y1, x0:x1].astype(np.float32)
    fr[y0:y1, x0:x1] = (reg * (1 - a) + s[..., :3].astype(np.float32) * a).astype(np.uint8)


def rect(fr, x0, y0, x1, y1, color, alpha):
    x0, y0, x1, y1 = max(int(x0), 0), max(int(y0), 0), min(int(x1), W), min(int(y1), H)
    if x0 >= x1 or y0 >= y1: return
    reg = fr[y0:y1, x0:x1].astype(np.float32)
    fr[y0:y1, x0:x1] = (reg * (1 - alpha) + np.array(color, np.float32) * alpha).astype(np.uint8)


def pill(fr, txt, x, y, size, fg=(255, 255, 255), bg=(10, 14, 22), alpha=1.0, anchor='lm', bar=None):
    s = text_spr(txt, 'osw', size, fg, 600, track=1)
    h, w = s.shape[:2]
    pad = int(size * 0.45)
    bw, bh = w + 2 * pad, h + int(pad * 0.4)
    if anchor[0] == 'c': x -= bw // 2
    if anchor[0] == 'r': x -= bw
    if anchor[1] == 'm': y -= bh // 2
    rect(fr, x, y, x + bw, y + bh, bg, 0.82 * alpha)
    if bar:
        rect(fr, x, y, x + max(4, size // 6), y + bh, bar, alpha)
    blit(fr, s, x + pad, y + int(pad * 0.2), alpha)
    return bw, bh


# ------------------------------------------------------------------ drawing primitives
def bez(p0, p1, curv, n=90):
    p0, p1 = np.array(p0, float), np.array(p1, float)
    m = (p0 + p1) / 2
    d = p1 - p0
    nrm = np.array([-d[1], d[0]])
    c = m + nrm * curv
    t = np.linspace(0, 1, n)[:, None]
    return (1 - t) ** 2 * p0 + 2 * (1 - t) * t * c + t ** 2 * p1


def draw_arrow(fr, glow, pts, p, color, width):
    k = max(2, int(len(pts) * p))
    path = pts[:k]
    if len(path) < 2: return
    head = path[-1]; back = path[max(0, len(path) - 6)]
    ang = math.atan2(head[1] - back[1], head[0] - back[0])
    body = path[:-3] if len(path) > 5 else path
    cv2.polylines(fr, [body.astype(np.int32)], False, (0, 0, 0), width + 6, cv2.LINE_AA)
    cv2.polylines(fr, [body.astype(np.int32)], False, color, width, cv2.LINE_AA)
    cv2.polylines(glow, [body.astype(np.int32)], False, color, width + 4, cv2.LINE_AA)
    L = width * 2.6
    tri = np.array([head, head - L * np.array([math.cos(ang - 0.45), math.sin(ang - 0.45)]),
                    head - L * np.array([math.cos(ang + 0.45), math.sin(ang + 0.45)])], np.int32)
    cv2.fillPoly(fr, [tri], (0, 0, 0), cv2.LINE_AA)
    tri2 = (tri - (tri.mean(0) - head) * 0.0).astype(np.int32)
    cv2.fillPoly(fr, [tri2], color, cv2.LINE_AA)


def draw_missile(fr, glow, pts, p, color):
    k = max(2, int(len(pts) * min(p, 1)))
    path = pts[:k].astype(np.int32)
    for i in range(0, len(path) - 1, 3):
        cv2.line(fr, tuple(path[i]), tuple(path[min(i + 1, len(path) - 1)]), color, 3, cv2.LINE_AA)
    cv2.polylines(glow, [path], False, color, 5, cv2.LINE_AA)
    if p < 1:
        hx, hy = path[-1]
        cv2.circle(fr, (int(hx), int(hy)), 7, (255, 245, 220), -1, cv2.LINE_AA)
        cv2.circle(glow, (int(hx), int(hy)), 18, (255, 160, 60), -1, cv2.LINE_AA)


def draw_blast(fr, glow, x, y, age, size):
    if age < 0 or age > 4.5: return
    r = size * (1 + 2.5 * ease(age / 0.8))
    a = max(0.0, 1 - age / 4.5)
    cv2.circle(glow, (int(x), int(y)), int(size * 2.2 * (0.6 + 0.4 * a)), (255, 120, 30), -1, cv2.LINE_AA)
    if age < 0.6:
        cv2.circle(fr, (int(x), int(y)), int(size * (0.5 + age)), (255, 250, 230), -1, cv2.LINE_AA)
    rr = int(size * 0.8 + size * 4 * ease(age / 1.6))
    if age < 1.6:
        cv2.circle(fr, (int(x), int(y)), rr, (255, 190, 90), 3, cv2.LINE_AA)
    cv2.circle(fr, (int(x), int(y)), max(3, int(size * 0.35)), (255, 215, 150), -1, cv2.LINE_AA)


def pin(fr, x, y, label, size, side='r', color=(235, 60, 50), alpha=1.0):
    cv2.circle(fr, (int(x), int(y)), int(size * 0.42), (0, 0, 0), -1, cv2.LINE_AA)
    cv2.circle(fr, (int(x), int(y)), int(size * 0.32), color, -1, cv2.LINE_AA)
    cv2.circle(fr, (int(x), int(y)), int(size * 0.14), (255, 255, 255), -1, cv2.LINE_AA)
    if label:
        off = int(size * 0.8)
        if side == 'r':
            pill(fr, label, x + off, y, size, alpha=alpha, anchor='lm')
        elif side == 'l':
            pill(fr, label, x - off, y, size, alpha=alpha, anchor='rm')
        elif side == 't':
            pill(fr, label, x, y - off - size, size, alpha=alpha, anchor='cm')
        else:
            pill(fr, label, x, y + off + size * 0.6, size, alpha=alpha, anchor='cm')



# ------------------------------------------------------------------ subtitles, radio, TV wall, statements
def _norm(w):
    import re, unicodedata
    w = unicodedata.normalize('NFKD', w).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]', '', w)


def line_words(ln):
    """English subtitle words with times: matched to whisper words (English lines) or spread over the line."""
    import difflib
    sw = ln['text'].split()
    t0, t1 = ln['start'], ln['start'] + ln['dur']
    ww = [w for w in WORDS if w.get('line') == ln['id']]
    st, en = [None] * len(sw), [None] * len(sw)
    if ww and not ln.get('orig'):
        sm = difflib.SequenceMatcher(None, [_norm(x) for x in sw], [_norm(x['w']) for x in ww], autojunk=False)
        for blk in sm.get_matching_blocks():
            for k in range(blk.size):
                st[blk.a + k] = ww[blk.b + k]['s']; en[blk.a + k] = ww[blk.b + k]['e']
    known = [i for i in range(len(sw)) if st[i] is not None]
    if not known:  # foreign line: spread by characters
        tot = sum(len(x) + 1 for x in sw); acc = 0
        for i, x in enumerate(sw):
            st[i] = t0 + (t1 - t0) * acc / tot; acc += len(x) + 1; en[i] = t0 + (t1 - t0) * acc / tot
    else:
        for i in range(len(sw)):
            if st[i] is None:
                prv = max([k for k in known if k < i], default=None); nxt = min([k for k in known if k > i], default=None)
                ta = en[prv] if prv is not None else t0; tb = st[nxt] if nxt is not None else t1
                n0 = prv if prv is not None else -1; n1 = nxt if nxt is not None else len(sw)
                st[i] = ta + (tb - ta) * ((i - n0 - 1) / max(n1 - n0 - 1, 1))
                en[i] = ta + (tb - ta) * ((i - n0) / max(n1 - n0 - 1, 1))
    return [dict(w=w, s=st[i], e=max(en[i], st[i] + 0.1), last=i == len(sw) - 1) for i, w in enumerate(sw)]


def chunks():
    mx = 4 if V else 6
    out = []
    for ln in TL['lines']:
        if ln['kind'] in ('card', 'chapter'):
            continue
        ws = line_words(ln)
        phrases, cur = [], []
        for w in ws:
            cur.append(w)
            if w['w'].endswith(('.', ',', '?', '!', ':')) or w['last']:
                phrases.append(cur); cur = []
        for ph in phrases:
            k = math.ceil(len(ph) / mx); size = math.ceil(len(ph) / k)
            for i in range(0, len(ph), size):
                c = ph[i:i + size]
                out.append((c[0]['s'], c[-1]['e'] + 0.12, ' '.join(x['w'] for x in c), ln))
    return out


CHUNKS = chunks()


def wrap(txt, name, size, maxw):
    f = font(name, size, 600)
    lines, cur = [], ''
    for w in txt.split():
        cand = (cur + ' ' + w).strip()
        if f.getlength(cand) > maxw and cur:
            lines.append(cur); cur = w
        else:
            cur = cand
    if cur: lines.append(cur)
    return lines


def draw_subs(fr, t):
    for a, b, txt, ln in CHUNKS:
        if a - 0.05 <= t < b:
            y = 1420 if V else 1000
            col = (255, 226, 120) if ln.get('orig') else (255, 255, 255)
            s = text_spr(txt, 'mont', 52 if V else 46, col, 800, stroke=6)
            blit(fr, s, W // 2, y, 1.0, 'cm')
            if ln.get('orig'):
                tag = f"[{ln['meta'].get('lang', '')}] "
                ols = wrap(tag + ln['orig'], 'mont', 26 if V else 24, (W - 140) if V else 1300)
                for i, o in enumerate(ols[:2]):
                    blit(fr, text_spr(o, 'mont', 26 if V else 24, (205, 210, 220), 600, stroke=4), W // 2,
                         y - (70 if V else 62) - (len(ols[:2]) - 1 - i) * (34 if V else 30), 1.0, 'cm')
            return


def in_line(t, lid, pre=0.2, post=0.3):
    return S(lid) - pre <= t <= E(lid) + post


def fade2(t, t0, t1, d=0.25):
    return max(0.0, min(1.0, (t - t0) / d, (t1 - t) / d))


def lower_third(fr, t, lid, title, lang):
    t0, t1 = S(lid), E(lid)
    if not (t0 - 0.2 <= t <= t1 + 0.3): return
    a = fade2(t, t0 - 0.2, t1 + 0.3)
    x, y = (40, 1150) if V else (60, 800)
    wbox = 900 if V else 860
    rect(fr, x, y, x + wbox, y + 100, (8, 12, 20), 0.88 * a)
    rect(fr, x, y, x + 8, y + 100, (235, 64, 52), a)
    if int(t * 3) % 2 == 0:
        cv2.circle(fr, (x + 34, y + 30), 9, (235, 64, 52), -1, cv2.LINE_AA)
    blit(fr, text_spr(f"{globals().get('RADIO_TAG', 'RADIO INTERCEPT')} · {lang}", 'mono', 22, (235, 64, 52), 500), x + 54, y + 16, a)
    blit(fr, text_spr(title, 'osw', 36, (255, 255, 255), 600), x + 30, y + 46, a)
    for i in range(14):
        hgt = 8 + 28 * abs(math.sin(t * 9 + i * 1.7)) * (0.5 + 0.5 * math.sin(t * 3 + i))
        bx = x + wbox - 210 + i * 13
        rect(fr, bx, y + 50 - hgt / 2, bx + 7, y + 50 + hgt / 2, (235, 64, 52), a)


@lru_cache(maxsize=None)
def flag(code, h):
    p = os.path.join(A, 'flags', f'{code}.png')
    im = Image.open(p).convert('RGBA')
    w = int(im.width * h / im.height)
    return np.array(im.resize((w, h), Image.LANCZOS))


def statement(fr, t, lid):
    ln = LN[lid]; m = ln['meta']
    t0, t1 = S(lid), E(lid)
    if not (t0 - 0.25 <= t <= t1 + 0.4): return
    a = fade2(t, t0 - 0.25, t1 + 0.4)
    x, y = (40, 1130) if V else (60, 780)
    wbox = 1000 if V else 900
    rect(fr, x, y, x + wbox, y + 120, (8, 12, 20), 0.9 * a)
    rect(fr, x, y, x + wbox, y + 6, (240, 170, 70), a)
    fl = flag(m['flag'], 64)
    blit(fr, fl, x + 24, y + 30, a)
    tx = x + 24 + fl.shape[1] + 22
    blit(fr, text_spr(f"{m.get('tag', 'OFFICIAL STATEMENT')} · {m['lang']}", 'mono', 22, (240, 170, 70), 500), tx, y + 22, a)
    blit(fr, text_spr(m['who'], 'osw', 40, (255, 255, 255), 600), tx, y + 52, a)


CH_COL = {'WORLD NOW': (200, 30, 40), 'EUROPA 24': (30, 90, 200), 'ȘTIRI LIVE': (230, 140, 20),
          'GLOBAL ONE': (140, 40, 170), 'POLSKA INFO': (215, 35, 60), 'BERLIN DIREKT': (230, 190, 30),
          'UA NOW': (25, 110, 220)}
GRIDS = {}
for _ln in TL['lines']:
    if _ln['kind'] == 'tv':
        GRIDS.setdefault(_ln['meta']['grid'], []).append(_ln['id'])


def tv_wall(fr, t):
    for g, ids in GRIDS.items():
        g0, g1 = S(ids[0]) - 0.35, E(ids[-1]) + 0.35
        if not (g0 <= t <= g1): continue
        a = fade2(t, g0, g1, 0.2)
        n = len(ids)
        src = fr.copy()
        if V:
            cols = 2; tw, th = 480, 300; gx = (W - (cols * tw + 20)) // 2; gy = 520
            pos = [(gx + (i % cols) * (tw + 20), gy + (i // cols) * (th + 20)) for i in range(n)]
            title_y = gy - 56
        else:
            cols = n; tw = 430 if n == 4 else 520; th = int(tw * 0.62); gx = (W - (cols * tw + (cols - 1) * 20)) // 2; gy = 330
            pos = [(gx + i * (tw + 20), gy) for i in range(n)]
            title_y = gy - 56
        rect(fr, 0, title_y - 20, W, pos[-1][1] + th + 26, (2, 4, 8), 0.55 * a)
        blit(fr, text_spr('THE WORLD REACTS · LIVE', 'osw', 34, (255, 255, 255), 600, track=3), W // 2, title_y, a, 'ct')
        active = next((i for i, lid in enumerate(ids) if S(lid) - 0.1 <= t <= E(lid) + 0.1), None)
        for i, lid in enumerate(ids):
            m = LN[lid]['meta']; x, y = pos[i]
            col = CH_COL.get(m['ch'], (120, 120, 120))
            cx, cy = int(W * 0.5 + (i - n / 2) * 60), int(H * 0.55)
            crop = src[max(0, cy - th): cy + th, max(0, cx - tw): cx + tw]
            crop = cv2.resize(crop, (tw, th), interpolation=cv2.INTER_AREA).astype(np.float32)
            crop = np.clip(crop * 1.25 + 12, 0, 255) * 0.85 + np.array(col, np.float32) * 0.15
            on = (active == i)
            dim = 1.0 if on else 0.55
            fr[y:y + th, x:x + tw] = (fr[y:y + th, x:x + tw].astype(np.float32) * (1 - a) + crop * dim * a).clip(0, 255).astype(np.uint8)
            rect(fr, x, y, x + tw, y + 44, col, 0.95 * a * (1 if on else 0.7))
            blit(fr, text_spr(m['ch'], 'osw', 28, (255, 255, 255), 700), x + 14, y + 4, a)
            blit(fr, text_spr(m['lang'], 'mono', 20, (255, 255, 255), 500), x + tw - 12, y + 10, a, 'rt')
            if int(t * 2) % 2 == 0 or not on:
                rect(fr, x + tw - 110, y + 56, x + tw - 54, y + 82, (220, 30, 30), a)
                blit(fr, text_spr('LIVE', 'osw', 20, (255, 255, 255), 700), x + tw - 82, y + 58, a, 'ct')
            rect(fr, x, y + th - 62, x + tw, y + th, (6, 8, 14), 0.9 * a)
            hl = wrap(m['head'], 'osw', 24, tw - 24)
            for j, hline in enumerate(hl[:2]):
                blit(fr, text_spr(hline, 'osw', 24, (255, 255, 255), 600), x + 12, y + th - 58 + j * 28, a * (1 if on else 0.7))
            if on:
                cv2.rectangle(fr, (x - 3, y - 3), (x + tw + 3, y + th + 3), (255, 255, 255), 3, cv2.LINE_AA)
                for k in range(10):
                    hgt = 6 + 20 * abs(math.sin(t * 10 + k * 1.3))
                    bx = x + 16 + k * 10
                    rect(fr, bx, y + th - 80 - hgt, bx + 6, y + th - 80, (255, 255, 255), a)

