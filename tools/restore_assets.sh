#!/bin/sh
# Rebuild the assets that are not in the repository. Run from the project folder: sh tools/restore_assets.sh
# Needs curl, python3, Node (npx) and a Sketchfab API token, in .sketchfab_token or in SKETCHFAB_TOKEN.
set -e
M=https://raw.githubusercontent.com/HelmutQualtinger/manhattan-3d/main
get() { curl -sSfL -A vegas-3d-viewer/1.0 "$1" -o "$2"; }
TOK=${SKETCHFAB_TOKEN:-$(cat .sketchfab_token 2>/dev/null || true)}
[ -n "$TOK" ] || { echo "no Sketchfab token: put it into .sketchfab_token" >&2; exit 1; }

echo "1/5 files shared with the Manhattan game"
for f in rider_data.js stars_data.js milkyway_data.js messier_images.js messier_photo_urls.js; do get $M/$f $f; done
mkdir -p sights_models/manhattan sights_opt
get $M/sights_data.js sights_models/manhattan/sights_data.js
python3 -I tools/extract_embedded.py glb sights_models/manhattan/sights_data.js sights_models/manhattan statue_of_liberty empire_state_building chrysler_building
rm sights_models/manhattan/sights_data.js
echo "2/5 street and building data (from vegas.html)"
python3 -I tools/extract_embedded.py data vegas.html vegas_buildings.json
echo "3/5 models from Sketchfab"
SKETCHFAB_TOKEN="$TOK" python3 -I tools/fetch_sights.py sights_models
echo "4/5 sights"
sh tools/optimize_sights.sh
echo "5/5 white tiger"
sh tools/build_tiger_data.sh sights_models/tiger/scene.gltf
echo "done: open vegas.html"
