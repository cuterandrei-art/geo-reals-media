"""Outbreak model for DEAD LIGHTS: arrival day of the outbreak for every ~3 km cell of Europe.
Front speed depends on settlement density (NASA night lights); trains and flights seed new clusters before borders close;
sea stops it. Output arrival.npz (days, on the zoom-5 web-mercator pixel grid) + stats.json (people / cities reached per day)."""
import json, math, os, urllib.request
import numpy as np, cv2
from shapely.geometry import shape, box
from skimage.graph import MCP_Geometric

Z = 5; N = 256 * 2 ** Z
def px(lon, lat):
    s = math.sin(math.radians(lat))
    return (lon + 180) / 360 * N, (0.5 - math.log((1 + s) / (1 - s)) / (4 * math.pi)) * N
X0, Y1 = map(int, px(-12, 34)); X1, Y0 = map(int, px(48, 66))
gw, gh = X1 - X0, Y1 - Y0
# lights
os.makedirs('.model', exist_ok=True)
U = "https://gibs.earthdata.nasa.gov/wmts/epsg3857/best/VIIRS_Black_Marble/default/2016-01-01/GoogleMapsCompatible_Level8/5/%d/%d.png"
bm = np.zeros((N // 256 * 0 + gh, gw), np.float32)
for ty in range(Y0 // 256, Y1 // 256 + 1):
    for tx in range(X0 // 256, X1 // 256 + 1):
        p = f'.model/{ty}_{tx}.png'
        if not os.path.exists(p): open(p, 'wb').write(urllib.request.urlopen(U % (ty, tx), timeout=60).read())
        im = cv2.imread(p).max(2).astype(np.float32) / 255
        ax0, ay0 = tx * 256 - X0, ty * 256 - Y0
        sx0, sy0 = max(0, -ax0), max(0, -ay0); ex, ey = min(256, gw - ax0), min(256, gh - ay0)
        if ex > sx0 and ey > sy0: bm[ay0 + sy0:ay0 + ey, ax0 + sx0:ax0 + ex] = im[sy0:ey, sx0:ex]
dens = np.clip((bm - 0.12) / 0.6, 0, 1); dens = cv2.GaussianBlur(dens, (0, 0), 1.6)
# land
land = np.zeros((gh, gw), np.uint8)
gb = np.zeros((gh, gw), np.uint8)
for ft in json.load(open('assets/ne_10m_admin_0_countries.geojson'))['features']:
    g = shape(ft['geometry'])
    if not g.intersects(box(-14, 32, 50, 68)): continue
    g = g.intersection(box(-20, 28, 60, 72))
    for poly in getattr(g, 'geoms', [g]):
        if poly.geom_type != 'Polygon': continue
        q = np.array([px(a, b) for a, b in np.asarray(poly.exterior.coords)[:, :2]]) - [X0, Y0]
        cv2.fillPoly(land, [np.round(q).astype(np.int32)], 1)
        if ft['properties']['ADM0_A3'] in ('GBR', 'IRL'): cv2.fillPoly(gb, [np.round(q).astype(np.int32)], 1)
# speed km/day
lat = np.degrees(np.arctan(np.sinh(np.pi * (1 - 2 * (np.arange(gh) + Y0 + .5) / N))))
kmpx = (40075.0 * np.cos(np.radians(lat)) / N)[:, None]
rng = np.random.default_rng(8)
def noise(s): 
    n = cv2.GaussianBlur(rng.normal(0, 1, (gh, gw)).astype(np.float32), (0, 0), s); return n / n.std()
rough = np.exp(0.28 * noise(3) + 0.22 * noise(9) + 0.15 * noise(25))
speed = (6.5 + 25.0 * dens ** 0.8) * rough
cost = np.where(land > 0, kmpx / speed, 1e6)
SEEDS = [  # (name, lon, lat, day)
    ('Antwerp', 4.40, 51.22, 0.25), ('Brussels', 4.36, 50.85, 1.36), ('Ghent', 3.72, 51.05, 1.6), ('Rotterdam', 4.48, 51.92, 1.7),
    ('Paris', 2.36, 48.88, 2.0), ('Cologne', 6.99, 50.94, 3.84), ('Amsterdam', 4.90, 52.37, 2.2), ('Frankfurt', 8.57, 50.05, 2.4), ('Lyon', 4.85, 45.75, 3.4),
    ('Milan', 9.19, 45.46, 3.2), ('Berlin', 13.40, 52.52, 3.3), ('Madrid', -3.70, 40.42, 3.6), ('Vienna', 16.37, 48.21, 4.2),
    ('Rome', 12.50, 41.90, 4.6), ('Barcelona', 2.17, 41.39, 4.9), ('Warsaw', 21.01, 52.23, 5.2), ('Bucharest', 26.10, 44.43, 6.0),
    ('Istanbul', 28.98, 41.01, 6.5), ('Copenhagen', 12.57, 55.68, 5.5), ('Athens', 23.73, 37.98, 7.5), ('Kyiv', 30.52, 50.45, 8.5), ('Moscow', 37.62, 55.75, 8.0), ('Lisbon', -9.14, 38.72, 6.8)]
arr = np.full((gh, gw), 999.0, np.float32)
for nm, lo, la, d in SEEDS:
    x, y = px(lo, la); x, y = int(x - X0), int(y - Y0)
    if land[y, x] == 0:
        yy, xx = np.nonzero(land); k = np.argmin((yy - y) ** 2 + (xx - x) ** 2); y, x = yy[k], xx[k]
    if arr[y, x] < d: print(nm, 'already reached', round(float(arr[y, x]), 1)); continue
    c, _ = MCP_Geometric(cost, fully_connected=True).find_costs([(y, x)])
    arr = np.minimum(arr, (c + d).astype(np.float32))
arr[(land == 0)] = 999
arr[gb > 0] = 999                     # Britain and Ireland close at hour 40: episode 2
arr[arr > 400] = 999
np.savez_compressed('arrival.npz', arr=arr, land=land, x0=X0, y0=Y0, z=Z)
# towns (Natural Earth, pop_max) reached per day, scaled to the region's population
P = []
for ft in json.load(open('assets/places.geojson'))['features']:
    lo, la = ft['geometry']['coordinates'][:2]
    if abs(la) > 80: continue
    p = ft['properties']
    x, y = px(lo, la); x, y = int(x - X0), int(y - Y0)
    if not (0 <= x < gw and 0 <= y < gh): continue
    w = arr[max(0, y - 1):y + 2, max(0, x - 1):x + 2].min()
    P.append((p['name'], lo, la, p['pop_max'], float(w), p['adm0_a3']))
def at(nm): return [q for q in P if q[0] == nm]
for nm in ('Antwerpen', 'Brussels', 'Rotterdam', 'Lille', 'Paris', 'Köln', 'Frankfurt', 'Hamburg', 'Berlin', 'Lyon', 'Geneva', 'Milan', 'Munich', 'Madrid', 'Vienna', 'Budapest', 'Warsaw', 'Bucharest', 'Constanta', 'Stockholm', 'Oslo', 'Athens', 'Kiev', 'Moscow', 'Innsbruck'):
    print(nm, [round(q[4], 1) for q in at(nm)][:1])
EU = [q for q in P if q[1] < 45]
tot = sum(q[3] for q in EU)
print('towns', len(EU), 'pop', tot / 1e6)
st = {}
for d in (0.5, 1, 1.5, 2, 2.5, 3, 4, 5, 7, 10, 14, 21, 28, 40):
    r = [q for q in EU if q[4] <= d]
    st[d] = dict(people=sum(q[3] for q in r), towns=len(r), big=sum(q[3] >= 1e6 for q in r), land=float((arr <= d).sum() / (arr < 900).sum()))
    print(d, f"{st[d]['people'] / 1e6:.1f}M", st[d]['towns'], st[d]['big'], round(st[d]['land'], 3))
json.dump(dict(days=st, towns=[(q[0], q[1], q[2], q[3], round(q[4], 3)) for q in EU]), open('stats.json', 'w'))
v = np.zeros((gh, gw, 3), np.uint8); v[land > 0] = (60, 50, 40)
for d in (28, 21, 14, 7, 3): v[arr <= d] = cv2.applyColorMap(np.uint8([[int(255 * d / 28)]]), cv2.COLORMAP_JET)[0, 0]
v = np.maximum(v, (dens[..., None] * 255).astype(np.uint8)); cv2.imwrite('model.jpg', v)
