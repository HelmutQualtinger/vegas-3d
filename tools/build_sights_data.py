#!/usr/bin/env python3
"""Embed the optimized GLB files in sights_data.js (base64) so vegas.html works from file://.

Usage: python3 -I tools/build_sights_data.py sights_opt sights_data.js
"""
import base64, glob, json, os, sys

with open(sys.argv[2], 'w') as f:
    f.write('window.SIGHTS={\n')
    for p in sorted(glob.glob(os.path.join(sys.argv[1], '*.glb'))):
        f.write('%s:"%s",\n' % (json.dumps(os.path.basename(p)[:-4]), base64.b64encode(open(p, 'rb').read()).decode()))
    f.write('};\n')
print(os.path.getsize(sys.argv[2]), 'bytes')
