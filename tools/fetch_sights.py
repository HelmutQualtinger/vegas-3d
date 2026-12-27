#!/usr/bin/env python3
"""Download the landmark models from Sketchfab (CC BY 4.0 / CC0 only).

Usage: SKETCHFAB_TOKEN=... python3 -I tools/fetch_sights.py sights_models [KEY ...]
"""
import io, json, os, ssl, sys, urllib.request, zipfile

CTX = ssl.create_default_context(cafile='/etc/ssl/cert.pem')
UA = 'Mozilla/5.0'
OK = {'CC Attribution', 'CC0 Public Domain'}
MODELS = {'luxor': '7517e308471140bf86e9220d2e12dbfe', 'bellagio': 'dcbb36f96feb4dbebf665653e910dfbc',
          'eiffel': 'ba8a39a7219447a0b734a3d17b076d4f', 'colosseum': '927b247480ed4628860abc2c2c05dead',
          'sphinx': 'd8993c32fab9429ab76a0ece0c16d3ed', 'lion': '81cd3931a639402f9bc9a41391f634ec',
          'augustus': '42b5fd63307b48cfb073370be3ff259b', 'trevi': '36bea7ec68844e0f94f2e2effa7e05eb',
          'ship': 'fe0ea2cee119476fb1a7524d5ff380dc', 'ship2': '58dc459da0f6454abcc2b9a13eb00954',
          'gondola': '96b119c7b37643f0ab198b50e22ae906', 'tent': '8908c5144b9349c4a98c89895bd3c26a',
          'tiger': '9dd099d283e54f99b7cbd40b531b1a29'}


def main(out, only):
    tok = os.environ['SKETCHFAB_TOKEN'].strip()

    def get(url, auth=False):
        h = {'User-Agent': UA}
        if auth:
            h['Authorization'] = 'Token ' + tok
        return urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=300, context=CTX).read()

    os.makedirs(out, exist_ok=True)
    meta_path = os.path.join(out, 'meta.json')
    meta = json.load(open(meta_path)) if os.path.exists(meta_path) else {}
    for key, uid in MODELS.items():
        if only and key not in only:
            continue
        try:
            m = json.loads(get('https://api.sketchfab.com/v3/models/' + uid))
            lic = (m.get('license') or {}).get('label')
            if lic not in OK:
                print(key, 'skipped, licence', lic); continue
            info = json.loads(get('https://api.sketchfab.com/v3/models/%s/download' % uid, True))
            d = os.path.realpath(os.path.join(out, key)); os.makedirs(d, exist_ok=True)
            with zipfile.ZipFile(io.BytesIO(get(info['gltf']['url']))) as z:
                for n in z.namelist():
                    p = os.path.realpath(os.path.join(d, n))
                    if p.startswith(d + os.sep) and not n.endswith('/'):
                        os.makedirs(os.path.dirname(p), exist_ok=True)
                        open(p, 'wb').write(z.read(n))
        except Exception as e:
            print(key, 'failed:', type(e).__name__, getattr(e, 'code', '')); continue
        meta[key] = {'title': m['name'], 'author': m['user']['displayName'], 'licence': lic, 'url': m['viewerUrl']}
        json.dump(meta, open(meta_path, 'w'), indent=1)
        print('OK', key)


main(sys.argv[1], sys.argv[2:])
