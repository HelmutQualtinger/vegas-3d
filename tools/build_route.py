#!/usr/bin/env python3
"""Loop route for the ergometer ride over the OpenStreetMap streets (one-way directions respected).

Usage: python3 -I tools/build_route.py data_raw/osm.json vegas_buildings.json route.json
Welcome sign -> north on Las Vegas Boulevard -> STRAT -> back south behind the casinos (Sammy Davis Jr. / Frank Sinatra Drive) -> Russell Road, 400 m north of the start.
"""
import collections, heapq, json, math, sys

src, data, dst = sys.argv[1:4]
M = json.load(open(data))['meta']
# waypoints (lat, lon) and, for the leg that ends there, the streets to prefer
BLVD, BACK = r'Las Vegas Boulevard', r'Frank Sinatra|Sammy Davis'
WAY = [((36.0828, -115.1727), None), ((36.1025, -115.1727), BLVD), ((36.1215, -115.1720), BLVD), ((36.1480, -115.1556), BLVD),
       ((36.1440, -115.1600), None), ((36.1290, -115.1735), BACK), ((36.1100, -115.1825), BACK), ((36.0880, -115.1800), BACK), ((36.0862, -115.1727), r'Russell')]


def proj(lat, lon):
    return (lon - M['lon0']) * 111320 * math.cos(math.radians(lat)) - M['ox'], (lat - M['lat0']) * 111132 - M['ou']


pos, adj, name = {}, collections.defaultdict(list), {}
for e in json.load(open(src))['elements']:
    t = e.get('tags') or {}
    hw = t.get('highway')
    if e.get('type') != 'way' or hw not in ('trunk', 'primary', 'secondary', 'tertiary', 'unclassified', 'residential', 'primary_link', 'secondary_link', 'tertiary_link', 'trunk_link') or t.get('tunnel') == 'yes':
        continue
    ids, g = e.get('nodes', []), e.get('geometry', [])
    ow = t.get('oneway')
    for (a, pa), (b, pb) in zip(zip(ids, g), zip(ids[1:], g[1:])):
        pos[a], pos[b] = proj(pa['lat'], pa['lon']), proj(pb['lat'], pb['lon'])
        w = math.dist(pos[a], pos[b]); nm = str(t.get('name', ''))
        if ow != '-1':
            adj[a].append((b, w, nm))
        if ow not in ('yes', '1', 'true'):
            adj[b].append((a, w, nm))

# largest strongly connected part (Kosaraju), so that every leg can be driven
order, seen = [], set()
for k in list(pos):
    if k in seen:
        continue
    seen.add(k); st = [(k, iter(adj[k]))]
    while st:
        n, it = st[-1]
        for m, _, _ in it:
            if m not in seen:
                seen.add(m); st.append((m, iter(adj[m]))); break
        else:
            order.append(n); st.pop()
radj = collections.defaultdict(list)
for a in list(adj):
    for b, _, _ in adj[a]:
        radj[b].append(a)
seen, big = set(), []
for k in reversed(order):
    if k in seen:
        continue
    seen.add(k); comp = [k]; st = [k]
    while st:
        for m in radj[st.pop()]:
            if m not in seen:
                seen.add(m); st.append(m); comp.append(m)
    if len(comp) > len(big):
        big = comp
big = set(big)
import re


def near(p, pref):
    named = [k for k in big if not pref or any(re.search(pref, nm) for _, _, nm in adj[k])]
    return min(named, key=lambda k: math.dist(pos[k], p))


def leg(a, b, pref, prev0):
    best, back, pq = {(a, prev0): 0}, {}, [(0, a, prev0)]
    while pq:
        cost, k, p = heapq.heappop(pq)
        if cost > best.get((k, p), 1e18):
            continue
        if k == b:
            path, s = [], (k, p)
            while s != (a, prev0):
                path.append(s[0]); s = back[s]
            return path[::-1]
        for k2, w, nm in adj[k]:
            if k2 == p or k2 not in big:
                continue
            pen = 0
            if p is not None:
                v1 = (pos[k][0] - pos[p][0], pos[k][1] - pos[p][1]); v2 = (pos[k2][0] - pos[k][0], pos[k2][1] - pos[k][1])
                ang = abs(math.atan2(v1[0] * v2[1] - v1[1] * v2[0], v1[0] * v2[0] + v1[1] * v2[1]))
                if ang > math.radians(150):
                    pen = 3000                      # turning round
                elif ang > math.radians(40):
                    pen = 120
            nc = cost + w * (1 if pref and re.search(pref, nm) else 2.5) + pen
            if nc < best.get((k2, k), 1e18):
                best[(k2, k)] = nc; back[(k2, k)] = (k, p); heapq.heappush(pq, (nc, k2, k))
    sys.exit('no route')


path = [near(proj(*WAY[0][0]), BLVD)]
for i, (p, pref) in enumerate(WAY[1:], 1):
    b = near(proj(*p), pref)
    path += leg(path[-1], b, pref, path[-2] if len(path) > 1 else None)
pts = [pos[k] for k in path]
out = [pts[0]]
for i in range(1, len(pts) - 1):                    # drop nearly collinear points
    v1 = (pts[i][0] - out[-1][0], pts[i][1] - out[-1][1]); v2 = (pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1])
    if abs(v1[0] * v2[1] - v1[1] * v2[0]) > 0.02 * math.hypot(*v1) * math.hypot(*v2) or math.hypot(*v1) > 150:
        out.append(pts[i])
out.append(pts[-1])
names = collections.OrderedDict()
for a, b in zip(path, path[1:]):
    nm = next((n for k, _, n in adj[a] if k == b), '')
    names[nm] = names.get(nm, 0) + math.dist(pos[a], pos[b])
print('length km %.2f, %d points; start-end gap %.0f m' % (sum(math.dist(a, b) for a, b in zip(out, out[1:])) / 1000, len(out), math.dist(out[0], out[-1])))
print('streets:', ', '.join('%s %.1f km' % (n or '(unnamed)', v / 1000) for n, v in names.items() if v > 150))
json.dump({'route': [[round(x * 10), round(u * 10)] for x, u in out]}, open(dst, 'w'))
