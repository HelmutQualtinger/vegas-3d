#!/usr/bin/env python3
"""Level the terrain grid along the ride route: bridge and interchange embankments in the elevation data would otherwise bury the road.

Usage: python3 -I tools/flatten_route.py vegas_buildings.json route.json   (after build_terrain.py and build_route.py; run once per terrain)
"""
import array, base64, json, math, sys

data = json.load(open(sys.argv[1], encoding='utf-8'))
R = json.load(open(sys.argv[2]))['route']
T = data['terrain']
z = array.array('h'); z.frombytes(base64.b64decode(T['z']))
x0, u0, st, nx, nu = (T[k] for k in ('x0', 'u0', 'step', 'nx', 'nu'))


def height(x, u):
    fx, fu = (x - x0) / st, (u - u0) / st
    i, j = int(fx), int(fu); a, b = fx - i, fu - j; k = j * nx + i
    return (z[k] * (1 - a) + z[k + 1] * a) * (1 - b) + (z[k + nx] * (1 - a) + z[k + nx + 1] * a) * b


pts = []                                            # the route every 5 m (decimetres)
for a, b in zip(R, R[1:]):
    n = max(1, int(math.dist(a, b) / 50))
    pts += [(a[0] + (b[0] - a[0]) * q / n, a[1] + (b[1] - a[1]) * q / n) for q in range(n)]
h = [height(*p) for p in pts]


def median(v):
    return sorted(v)[len(v) // 2]


med = [median(h[max(0, i - 30):i + 31]) for i in range(len(h))]                    # 300 m median: removes banks and pits
prof = [sum(med[max(0, i - 20):i + 21]) / len(med[max(0, i - 20):i + 21]) for i in range(len(med))]    # then a 200 m mean
FULL, FADE = 450, 900                               # dm: level within 45 m of the lane, fading out at 90 m
best = {}
for (px, pu), y in zip(pts, prof):
    for j in range(int((pu - FADE - u0) // st), int((pu + FADE - u0) // st) + 2):
        for i in range(int((px - FADE - x0) // st), int((px + FADE - x0) // st) + 2):
            if 0 <= i < nx and 0 <= j < nu:
                d = math.dist((x0 + i * st, u0 + j * st), (px, pu))
                if d < FADE and (j * nx + i not in best or d < best[j * nx + i][0]):
                    best[j * nx + i] = (d, y)
for k, (d, y) in best.items():
    w = min(1.0, (FADE - d) / (FADE - FULL))
    z[k] = round(z[k] + (y - z[k]) * w)
T['z'] = base64.b64encode(z.tobytes()).decode()
json.dump(data, open(sys.argv[1], 'w', encoding='utf-8'), separators=(',', ':'))
print('levelled', len(best), 'nodes; largest change on the lane %.1f m' % (max(abs(a - b) for a, b in zip(h, prof)) / 10))
