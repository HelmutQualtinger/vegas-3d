#!/bin/sh
# tiger.gltf (extracted Sketchfab download) -> tiger_data.js; run from the project folder: sh tools/build_tiger_data.sh path/to/scene.gltf
# The page drives the skeleton itself, so the model's idle clip is dropped; textures stay at 2048 px (WebP), geometry is meshopt compressed.
set -e
T=$(mktemp -d)
python3 -I -c "import json,sys; g=json.load(open(sys.argv[1])); g.pop('animations',None); json.dump(g,open(sys.argv[2],'w'))" "$1" "$(dirname "$1")/noanim.gltf"
npx -y @gltf-transform/cli optimize "$(dirname "$1")/noanim.gltf" "$T/tiger.glb" --compress meshopt --texture-compress webp --texture-size 2048 --simplify false --flatten false --join false >/dev/null
python3 -I -c "import base64,sys; open('tiger_data.js','w').write('window.TIGER_GLB=\"'+base64.b64encode(open(sys.argv[1],'rb').read()).decode()+'\";\n')" "$T/tiger.glb"
rm -r "$T"
