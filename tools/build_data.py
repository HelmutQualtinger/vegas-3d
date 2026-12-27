#!/usr/bin/env python3
"""OpenStreetMap (Overpass JSON, see tools/overpass.ql) -> vegas_buildings.json.

Usage: python3 -I tools/build_data.py data_raw/osm.json vegas_buildings.json
Local frame: x east, u north, stored as integer decimetres. The download is untrusted: only numbers and strings are read.
"""
import base64, json, math, re, sys
from array import array

LAT0, LON0 = 36.115, -115.167
LAT_S, LAT_N = 36.070, 36.160
OU = (LAT_S - LAT0) * 111132.0
ISLAND_LEN = (LAT_N - LAT_S) * 111132.0

# facade colour index (palette in vegas.html): by name first, then by the resort circle the building lies in
NAMES = [(r'caesar|augustus|julius|octavius|palace tower|forum|colosseum|nobu', 1), (r'venetian|palazzo|venezia|campanile', 2),
         (r'bellagio', 3), (r'mandalay|four seasons|wynn|encore', 4), (r'\bmgm grand|signature at mgm', 5), (r'luxor', 6),
         (r'treasure island|mirage', 7), (r'circus|adventuredome', 8), (r'excalibur', 9), (r'paris|arc de', 10),
         (r'aria|cosmopolitan|veer|vdara|waldorf|crystals|park mgm|fontainebleau|sahara|hilton|marriott|w las vegas', 11),
         (r'resorts world|conrad|crockfords', 12), (r'flamingo', 13), (r'new york', 14), (r'sphere', 6)]
CIRCLES = [(36.1166, -115.1757, 230, 1), (36.1214, -115.1699, 200, 2), (36.1254, -115.1698, 130, 2), (36.1128, -115.1765, 200, 3),
           (36.1374, -115.1650, 230, 8), (36.0985, -115.1757, 190, 9), (36.0918, -115.1752, 200, 4), (36.1023, -115.1745, 140, 14),
           (36.1024, -115.1697, 220, 5), (36.1125, -115.1707, 140, 10), (36.1247, -115.1715, 150, 7), (36.1162, -115.1710, 110, 13),
           (36.1282, -115.1655, 230, 4)]
# heights in metres for big buildings that OpenStreetMap has without height (approximate, from public figures; low podiums stay low)
HEIGHTS = {'Treasure Island Hotel and Casino': 30, 'Harrah\'s Las Vegas': 35, 'Flamingo Las Vegas': 45, 'Sahara Las Vegas Hotel & Casino': 30,
           'Caesars Palace Hotel and Casino': 16, 'Mandalay Bay': 16, 'Excalibur Hotel & Casino': 22, 'Circus Circus Las Vegas': 11,
           'The Adventuredome': 14, 'The Strat': 16, 'The Venetian Las Vegas': 17, 'The Palazzo': 17, 'Encore': 18, 'Fontainebleau Resort & Casino': 24,
           'Resorts World Las Vegas': 16, 'Westgate Las Vegas Resort & Casino': 40, 'Gold Coast Hotel & Casino': 30, 'Rio All Suite Hotel and Casino': 16,
           'T-Mobile Arena': 36, 'Las Vegas Convention Center': 16, 'Venetian Expo': 16, 'Mandalay Bay Convention Center': 18}


# footprints replaced by detailed or procedural models in vegas.html: Luxor, Sphere, STRAT tower, Eiffel Tower, Campanile, Paris balloon,
# Arc de Triomphe, Bellagio (tower and podium)
DROP = {27858544, 976405284, 135457469, 27831699, 43875964, 364846544, 114697074, 25723909, 1599958, 114703388, 114716305, 691478555}


def num(v):
    m = re.match(r'\s*(\d+(\.\d+)?)', str(v)) if v is not None else None
    return float(m.group(1)) if m else None


def proj(lon, lat):
    return (lon - LON0) * 111320.0 * math.cos(math.radians(lat)), (lat - LAT0) * 111132.0 - OU


def geom(g):
    out = []
    for p in g or []:
        if isinstance(p, dict):
            lat, lon = p.get('lat'), p.get('lon')
            if isinstance(lat, (int, float)) and isinstance(lon, (int, float)) and 35.5 < lat < 36.7 and -116 < lon < -114.5:
                out.append(proj(lon, lat))
    return out


def rings(e):
    """closed outer and inner rings of a way or multipolygon relation: (outers, inners)"""
    if e.get('type') == 'way':
        g = geom(e.get('geometry'))
        return ([g[:-1]] if len(g) > 3 and math.dist(g[0], g[-1]) < 0.1 else []), []
    res = {'outer': [], 'inner': []}
    for role in res:
        parts = [geom(m.get('geometry')) for m in e.get('members', []) if m.get('role') == role]
        parts = [p for p in parts if len(p) > 1]
        while parts:
            cur = parts.pop()
            grown = True
            while grown and math.dist(cur[0], cur[-1]) > 0.1:
                grown = False
                for i, p in enumerate(parts):
                    for q in (p, p[::-1]):
                        if math.dist(cur[-1], q[0]) < 0.1:
                            cur = cur + q[1:]; parts.pop(i); grown = True
                            break
                    if grown:
                        break
            if len(cur) > 3 and math.dist(cur[0], cur[-1]) < 0.1:
                res[role].append(cur[:-1])
    return res['outer'], res['inner']


def dp(pts, tol):
    if len(pts) < 3:
        return pts
    keep = [False] * len(pts); keep[0] = keep[-1] = True
    stack = [(0, len(pts) - 1)]
    while stack:
        a, b = stack.pop()
        (ax, ay), (bx, by) = pts[a], pts[b]
        dx, dy = bx - ax, by - ay; L = math.hypot(dx, dy)
        md, mi = -1.0, -1
        for i in range(a + 1, b):
            px, py = pts[i]
            d = abs((px - ax) * dy - (py - ay) * dx) / L if L > 0 else math.hypot(px - ax, py - ay)
            if d > md:
                md, mi = d, i
        if md > tol:
            keep[mi] = True; stack += [(a, mi), (mi, b)]
    return [p for p, k in zip(pts, keep) if k]


def dp_ring(pts, tol):
    if len(pts) < 4:
        return pts
    far = max(range(len(pts)), key=lambda i: math.dist(pts[i], pts[0]))
    return dp(pts[:far + 1], tol)[:-1] + dp(pts[far:] + [pts[0]], tol)[:-1]


def area2(p):
    return sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))


def inside(p, x, u):
    c, j = False, len(p) - 1
    for i in range(len(p)):
        if (p[i][1] > u) != (p[j][1] > u) and x < (p[j][0] - p[i][0]) * (u - p[i][1]) / (p[j][1] - p[i][1]) + p[i][0]:
            c = not c
        j = i
    return c


def enc(pts):
    return [v for x, u in pts for v in (int(round(x * 10)), int(round(u * 10)))]


def b64(a):
    return base64.b64encode(a.tobytes()).decode('ascii')


def colour(name, x, u, area):
    low = name.lower()
    for rx, c in NAMES:
        if name and re.search(rx, low):
            return c
    if area > 400:
        for lat, lon, r, c in CIRCLES:
            cx, cu = proj(lon, lat)
            if math.hypot(x - cx, u - cu) < r:
                return c
    return 0


def main(src, dst):
    els = json.load(open(src, encoding='utf-8'))['elements']
    blds, parts, streets, water, pools, park = [], [], [], [], [], []
    for e in els:
        t = e.get('tags') or {}
        name = str(t.get('name', ''))[:80]
        if 'highway' in t and e.get('type') == 'way':
            hw = t['highway']
            if hw in ('motorway', 'trunk', 'primary', 'secondary', 'tertiary', 'unclassified', 'residential', 'motorway_link', 'primary_link', 'secondary_link') and t.get('tunnel') != 'yes':
                g = dp(geom(e.get('geometry')), 1.0)
                if len(g) >= 2:
                    streets.append(enc(g))
        elif 'building' in t or 'building:part' in t:
            if e.get('id') in DROP:
                continue
            if t.get('building') in ('roof', 'construction') or t.get('location') == 'underground' or (num(t.get('layer')) == -1):
                continue
            for r in rings(e)[0]:
                pts = dp_ring(r, 0.5)
                tol = 0.5
                while len(pts) > 255:
                    tol *= 1.6; pts = dp_ring(r, tol)
                if len(pts) < 3:
                    continue
                if area2(pts) < 0:
                    pts = pts[::-1]
                A = area2(pts) / 2
                if A < 20:
                    continue
                h = num(t.get('height'))
                if not h:
                    lv = num(t.get('building:levels'))
                    h = lv * 3.3 + 1 if lv else None
                if name in HEIGHTS and (not h or h < HEIGHTS[name] * 0.7 or name in ('Circus Circus Las Vegas',)):
                    h = HEIGHTS[name]
                if not h:
                    jit = (e['id'] * 2654435761 % 997) / 997
                    h = 3.5 + 2 * jit if t.get('building') in ('house', 'residential', 'detached', 'garage', 'shed') or A < 250 else (6 + 3 * jit if A < 3000 else 10 + 3 * jit)
                rec = {'p': pts, 'h': min(h, 360.0), 'a': A, 'n': name, 'id': e['id'], 'part': 'building:part' in t and 'building' not in t}
                (parts if rec['part'] else blds).append(rec)
        elif t.get('natural') == 'water':
            out, inn = rings(e)
            for r in out:
                pts = dp_ring(r, 1.0)
                if len(pts) >= 3 and abs(area2(pts)) / 2 > 60:
                    water.append({'o': enc(pts), 'h': [enc(dp_ring(q, 1.0)) for q in inn if inside(r, *q[0])]})
        elif t.get('leisure') == 'swimming_pool' or t.get('amenity') == 'fountain':
            for r in rings(e)[0]:
                pts = dp_ring(r, 0.5)
                if len(pts) >= 3 and abs(area2(pts)) / 2 > 40:
                    pools.append(enc(pts))
        elif t.get('leisure') in ('park', 'golf_course', 'garden'):
            for r in rings(e)[0]:
                pts = dp_ring(r, 2.0)
                if len(pts) >= 3 and abs(area2(pts)) / 2 > 400:
                    park.append(enc(pts))
    # an outline that is filled by building:part pieces would hide them: drop its height to the podium
    for b in blds:
        x0, x1 = min(p[0] for p in b['p']), max(p[0] for p in b['p']); u0, u1 = min(p[1] for p in b['p']), max(p[1] for p in b['p'])
        covered = 0
        for q in parts:
            cx = sum(p[0] for p in q['p']) / len(q['p']); cu = sum(p[1] for p in q['p']) / len(q['p'])
            if x0 <= cx <= x1 and u0 <= cu <= u1 and inside(b['p'], cx, cu):
                covered += q['a']
        if covered > 0.5 * b['a']:
            b['h'] = min(b['h'], 6.0)
    allb = blds + parts
    for b in allb:
        cx = sum(p[0] for p in b['p']) / len(b['p']); cu = sum(p[1] for p in b['p']) / len(b['p'])
        b['c'] = colour(b['n'], cx, cu, b['a'])
    allb.sort(key=lambda b: min(p[1] for p in b['p']))
    nv, hh, cc, start, deltas = array('B'), array('H'), array('B'), array('i'), array('h')
    kept = 0
    for b in allb:
        q = [(int(round(x * 10)), int(round(u * 10))) for x, u in b['p']]
        if any(abs(q[i][0] - q[i - 1][0]) > 32000 or abs(q[i][1] - q[i - 1][1]) > 32000 for i in range(1, len(q))):
            continue
        nv.append(len(q)); hh.append(int(round(b['h'] * 10))); cc.append(b['c']); start.extend(q[0]); kept += 1
        for i in range(1, len(q)):
            deltas.extend((q[i][0] - q[i - 1][0], q[i][1] - q[i - 1][1]))
    land = [enc([(-9000, -5000), (9000, -5000), (9000, 16000), (-9000, 16000)])]
    data = {'meta': {'source': '(c) OpenStreetMap contributors (ODbL)', 'gridDeg': 0, 'lat0': LAT0, 'lon0': LON0, 'ox': 0.0, 'ou': OU,
                     'islandLen': ISLAND_LEN, 'unit': 'decimetres', 'buildings': kept},
            'land': land, 'park': park, 'streets': streets, 'water': water, 'pools': pools, 'paths': [], 'meadows': [],
            'b': {'n': kept, 'nv': b64(nv), 'h': b64(hh), 'c': b64(cc), 'start': b64(start), 'd': b64(deltas)}}
    with open(dst, 'w', encoding='utf-8') as f:
        json.dump(data, f, separators=(',', ':'))
    print('buildings', kept, 'streets', len(streets), 'water', len(water), 'pools', len(pools), 'parks', len(park))


main(sys.argv[1], sys.argv[2])
