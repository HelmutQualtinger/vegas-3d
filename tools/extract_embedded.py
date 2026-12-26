#!/usr/bin/env python3
"""Take embedded data out of a page or data file again.

Usage: python3 -I tools/extract_embedded.py data vegas.html vegas_buildings.json
       python3 -I tools/extract_embedded.py glb sights_data.js OUT_DIR KEY ...
The input may be a download: it is only read as text, JSON and base64.
"""
import base64, json, os, re, sys

mode, src = sys.argv[1:3]
text = open(src, encoding='utf-8').read()
if mode == 'data':
    raw = re.search(r'<script type="application/json" id="vegasData">(.*?)</script>', text, re.S).group(1).strip()
    raw = raw.replace('<\\/', '</')
    json.loads(raw)
    open(sys.argv[3], 'w', encoding='utf-8').write(raw)
else:
    out = sys.argv[3]
    for key in sys.argv[4:]:
        if not re.fullmatch(r'[a-z0-9_]+', key):
            sys.exit('bad key ' + key)
        b64 = re.search(r'"%s"\s*:\s*"([A-Za-z0-9+/=]+)"' % key, text).group(1)
        open(os.path.join(out, key + '.glb'), 'wb').write(base64.b64decode(b64))
