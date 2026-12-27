#!/bin/sh
# sights_models/ -> sights_opt/ -> sights_data.js (run from the project folder, after tools/fetch_sights.py)
set -e
g() { npx -y @gltf-transform/cli "$@" >/dev/null; }
opt() { g optimize "$1" "sights_opt/$2.glb" --compress meshopt --texture-compress webp --texture-size 512 --simplify-error 0.01 --simplify-ratio "${3:-1}"; }
mkdir -p sights_opt
for k in luxor bellagio eiffel colosseum ship tent; do opt sights_models/$k/scene.gltf $k; done
opt sights_models/augustus/scene.gltf augustus 0.03
opt sights_models/ship2/scene.gltf ship2 0.4
opt sights_models/gondola/scene.gltf gondola 0.2                    # cloned several times on the Venetian canal
# the lion is rigged and animated: keep every triangle, so that the skin stays intact
g optimize sights_models/lion/scene.gltf sights_opt/lion.glb --compress meshopt --texture-compress webp --texture-size 1024 --simplify false
# the sphinx scan (2 million triangles): its relief goes into a normal map, the headdress is painted, then the mesh is simplified
python3 -I tools/bake_sphinx.py sights_models/sphinx sights_models/sphinx_painted
g optimize sights_models/sphinx_painted/scene.gltf sights_opt/sphinx_a.glb --compress false --texture-compress false --texture-size 2048 --simplify-ratio 0.035 --simplify-error 0.002
g webp sights_opt/sphinx_a.glb sights_opt/sphinx_b.glb --quality 88
g meshopt sights_opt/sphinx_b.glb sights_opt/sphinx.glb; rm sights_opt/sphinx_a.glb sights_opt/sphinx_b.glb
# Trevi and Liberty use the old specular-glossiness materials, which three.js no longer reads
g metalrough sights_models/trevi/scene.gltf sights_opt/trevi_mr.glb; opt sights_opt/trevi_mr.glb trevi 0.5; rm sights_opt/trevi_mr.glb
# three models come from the Manhattan game (tools/restore_assets.sh takes them out of its sights_data.js)
g metalrough sights_models/manhattan/statue_of_liberty.glb sights_opt/lib_mr.glb; opt sights_opt/lib_mr.glb statue_of_liberty; rm sights_opt/lib_mr.glb
opt sights_models/manhattan/empire_state_building.glb empire_state_building
cp sights_models/manhattan/chrysler_building.glb sights_opt/
python3 -I tools/build_sights_data.py sights_opt sights_data.js
