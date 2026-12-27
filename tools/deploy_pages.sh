#!/bin/sh
# Publish the playable page to GitHub Pages: run from the project folder after the assets exist (sh tools/restore_assets.sh).
# The gh-pages branch is rebuilt as one commit each time, so old model files do not pile up; main stays without them.
set -e
FILES="vegas.html i18n.js sights_data.js rider_data.js tiger_data.js stars_data.js milkyway_data.js messier_images.js messier_photo_urls.js roar_data.js ATTRIBUTION.md og-image.jpg"
REMOTE=$(git remote get-url origin)
T=$(mktemp -d)
for f in $FILES; do cp "$f" "$T/"; done        # only these files: never the token
# the start address redirects to the game; link previews do not run scripts, so it carries the preview tags of vegas.html itself
{ printf '<!doctype html><meta charset="utf-8"><title>Las Vegas Strip 3D</title>\n'
  grep -E '^<meta (property="og:|name="twitter:)' vegas.html
  printf '<script>try { sessionStorage.setItem("from", document.referrer) } catch {}; location.replace("vegas.html" + location.search + location.hash)</script>\n<a href="vegas.html">Las Vegas Strip 3D</a>\n'; } > "$T/index.html"
touch "$T/.nojekyll"
NAME=$(git config user.name); MAIL=$(git config user.email)
git -C "$T" init -q -b gh-pages
git -C "$T" add -A
git -C "$T" -c user.name="$NAME" -c user.email="$MAIL" commit -q -m "Publish the page"
git -C "$T" push -q -f "$REMOTE" gh-pages
rm -rf "$T"
echo "pushed gh-pages"
