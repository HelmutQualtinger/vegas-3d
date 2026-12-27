#!/usr/bin/env python3
"""Prepare the Crystal Palace Sphinx scan for the Luxor.

- The relief of all 2 million triangles goes into an object-space normal map, so the model can be simplified afterwards.
- The photo texture has the light of the day baked in; it is replaced by plain sandstone with a painted headdress, eyes and beard.
  Only the fine grain of the photo is kept.

Usage: python3 -I tools/bake_sphinx.py sights_models/sphinx sights_models/sphinx_painted      (needs numpy, scipy, Pillow)
"""
import glob, json, os, shutil, sys
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

Image.MAX_IMAGE_PIXELS = None
src, dst, S = sys.argv[1], sys.argv[2], 2048
g = json.load(open(src + '/scene.gltf')); raw = open(src + '/scene.bin', 'rb').read()


def acc(i):
    a = g['accessors'][i]; v = g['bufferViews'][a['bufferView']]; n = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3}[a['type']]
    dt = np.dtype({5126: '<f4', 5125: '<u4', 5123: '<u2'}[a['componentType']]); o = v.get('byteOffset', 0) + a.get('byteOffset', 0); s = v.get('byteStride', 0) or n * dt.itemsize
    return np.ndarray((a['count'], n), dt, raw, o, (s, dt.itemsize)).copy()


P, U, I, o = [], [], [], 0
for m in g['meshes']:
    p = m['primitives'][0]; a = p['attributes']; q = acc(a['POSITION']).astype(float)
    P.append(q); U.append(acc(a['TEXCOORD_0']).astype(float)); I.append(acc(p['indices']).reshape(-1, 3).astype(int) + o); o += len(q)
P, U, I = np.concatenate(P), np.concatenate(U), np.concatenate(I)

# one normal per place, also across the texture seams
w = np.unique(np.round(P, 5), axis=0, return_inverse=True)[1].ravel()
T = P[I]; fn = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]); nr = np.zeros((w.max() + 1, 3))
for k in range(3):
    for c in range(3):
        nr[:, c] += np.bincount(w[I[:, k]], fn[:, c], len(nr))
nr = (nr / (np.linalg.norm(nr, axis=1, keepdims=True) + 1e-30))[w]

# sample every triangle densely and collect normal and position per texel
uv = U * S; A = uv[I]
ar = np.abs((A[:, 1, 0] - A[:, 0, 0]) * (A[:, 2, 1] - A[:, 0, 1]) - (A[:, 2, 0] - A[:, 0, 0]) * (A[:, 1, 1] - A[:, 0, 1])) / 2
rnd = np.random.default_rng(1); k = np.repeat(np.arange(len(I)), np.maximum(3, np.ceil(ar * 6)).astype(int))
a, b = rnd.random((2, len(k))); f = a + b > 1; a[f] = 1 - a[f]; b[f] = 1 - b[f]; W = (1 - a - b, a, b)
mix = lambda X: sum(W[j][:, None] * X[I[k, j]] for j in range(3))
q = np.clip(mix(uv).astype(int), 0, S - 1); ix = q[:, 1] * S + q[:, 0]; cnt = np.maximum(np.bincount(ix, minlength=S * S), 1)
per = lambda X: np.stack([np.bincount(ix, X[:, j], S * S) for j in range(3)], 1)
N = per(mix(nr)); Q = per(mix(P)) / cnt[:, None] * [1, -1, -1]          # Q: x forward, y up
ln = np.linalg.norm(N, axis=1); full = ln > 1e-6; N /= np.maximum(ln, 1e-9)[:, None]
near = ndimage.distance_transform_edt(~full.reshape(S, S), return_distances=False, return_indices=True)
fill = lambda X: X.reshape(S, S, 3)[near[0], near[1]]                    # spread over the gaps between the pieces

# ---- paint, by place on the statue (front view: z across, y up)
x, y, z = Q.T; ZC = 0.98


def poly(pts):
    ins = np.zeros(len(x), bool); j = len(pts) - 1
    for i in range(len(pts)):
        (az, ay), (bz, by) = pts[i], pts[j]
        ins ^= ((ay > y) != (by > y)) & (z < (bz - az) * (y - ay) / (by - ay + 1e-12) + az); j = i
    return ins


face = (x > 2.68) & poly([(0, 3.72), (.25, 4.0), (.6, 4.13), (1, 4.19), (1.35, 4.13), (1.7, 3.92), (2.0, 3.72), (2.3, 3.62), (2.45, 3.3), (2.35, 3.0), (2.12, 2.68), (1.95, 2.62), (1.85, 2.2),
                          (1.6, 1.7), (1.5, 1.2), (.4, 1.2), (.38, 1.7), (.3, 2.1), (.06, 2.6), (-.05, 2.72), (-.35, 3.02), (-.47, 3.5), (-.25, 3.72)])
lappets = (x > 2.7) & (x < 3.62) & (poly([(-1.0, 2.1), (-.62, 1.4), (-.48, .8), (-.36, .45), (0, .27), (.29, .23), (.29, 1.5), (.3, 2.3), (-.4, 3)])
                                    | poly([(1.47, .16), (1.9, .18), (2.17, .35), (2.4, 1.0), (2.7, 1.55), (3.0, 1.93), (3.3, 2.4), (2.4, 3), (1.9, 2.65), (1.62, 1.8), (1.55, 1.0)]))
hood = (x > .42) & (y > np.interp(x, [.4, 1.0, 2.0, 2.6, 2.95], [2.58, 2.52, 2.22, 1.97, 1.62])) & ((x < 2.98) | (y > 2.0))
queue = (x > -1.1) & (x <= .45) & (abs(z - 1.0) < .45) & (y > 2.24 + .25 * (x + 1))
cloth = (hood | lappets | queue) & ~face
y0 = 2.2 + .22 * (np.minimum(x, 2.95) - 2.95); th = np.where(y > y0, np.arctan2(abs(z - ZC), y - y0), np.pi / 2 + (y0 - y) / 1.7)
stripe = np.where(queue, np.sin(x * 2 * np.pi / .2) > 0, np.sin(th * 2 * np.pi / .15) > -.1)
BLUE, GOLD, DARK = (28, 74, 150), (222, 166, 58), (44, 36, 40)
col = np.empty((len(x), 3)); col[:] = (214, 176, 124); col[y < -2.12] = (196, 164, 120)
col[cloth & stripe] = BLUE; col[cloth & ~stripe] = GOLD
beard = (x > 3.3 + (1.95 - y) * .06) & (abs(z - .92) < .5) & (y < 1.93) & (y > .4) & ~lappets
col[beard] = GOLD; col[beard & (np.sin(y * 2 * np.pi / .2) > 0)] = BLUE
col[(x > 3.7) & (abs(z - ZC) < .17) & (y > 3.76) & (y < 4.5)] = (236, 180, 60)
f = face & (x > 3.4)
for s in (-1, 1):
    dz = (z - ZC - s * .5) * s; dy = y - 3.29 + .05 * dz
    col[f & ((dz / .27) ** 2 + (dy / .125) ** 2 < 1)] = DARK; col[f & (dz > .15) & (dz < .42) & (abs(dy + .01) < .028)] = DARK
    col[f & ((dz / .21) ** 2 + (dy / .078) ** 2 < 1)] = (238, 230, 214); col[f & ((dz / .075) ** 2 + (dy / .075) ** 2 < 1)] = (36, 24, 20)
    col[f & (abs(dz) < .3) & (abs(dy - .24 + .7 * dz * dz) < .03)] = DARK
grey = np.asarray(Image.open(glob.glob(src + '/textures/*baseColor*')[0]).convert('L').resize((S, S), 1)).astype(float) + 4
col *= np.clip(grey / ndimage.gaussian_filter(grey, 14), .6, 1.25).reshape(-1, 1) ** .9

os.makedirs(dst, exist_ok=True)
Image.fromarray(np.uint8(np.clip(fill(col), 0, 255))).filter(ImageFilter.GaussianBlur(.6)).save(dst + '/color.png')
Image.fromarray(np.uint8(np.round(fill(N) * 127.5 + 127.5))).save(dst + '/normal.png')
g['images'] = [{'uri': 'color.png'}, {'uri': 'normal.png'}]; g['samplers'] = [{'magFilter': 9729, 'minFilter': 9987}]
g['textures'] = [{'source': 0, 'sampler': 0}, {'source': 1, 'sampler': 0}]
g['materials'] = [{'name': 'sphinx', 'doubleSided': True, 'pbrMetallicRoughness': {'baseColorTexture': {'index': 0}, 'metallicFactor': 0, 'roughnessFactor': 0.85}, 'normalTexture': {'index': 1}}]
for m in g['meshes']:
    for p in m['primitives']:
        p['material'] = 0; p['attributes'].pop('NORMAL', None)
json.dump(g, open(dst + '/scene.gltf', 'w')); shutil.copy(src + '/scene.bin', dst)
print('sphinx painted:', len(I), 'triangles, empty texels %.0f %%' % (100 * (1 - full.mean())))
