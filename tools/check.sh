#!/bin/sh
# syntax check of the module script
python3 -I - <<'PY'
import re
s = open('vegas.html').read()
open('/tmp/vegas_mod.mjs', 'w').write(re.search(r'<script type="module">(.*?)</script>', s, re.S).group(1))
PY
node --check /tmp/vegas_mod.mjs && echo syntax ok
