# Las Vegas Strip 3D

![Night ride on the Strip: show-cowboy riders and two white tigers passing the Paris Eiffel Tower](docs/night.jpg)

A stylized 3D Las Vegas Strip in the browser with a ride for an indoor bike: a 20 km loop, five glittering show cowboys, two white tigers, day and night with a real star sky, fireworks at the STRAT and a rocket launch at the finish. It is the [Manhattan 3D game](https://github.com/HelmutQualtinger/manhattan-3d) moved to Las Vegas.

**Play it: https://helmutqualtinger.github.io/vegas-3d/** (Chrome, Edge or Brave; about 23 MB to load).

The published page counts visits with [GoatCounter](https://www.goatcounter.com/) (no cookies); local copies are not counted.

Locally, open `vegas.html` (internet needed for three.js). `sh tools/deploy_pages.sh` publishes the current page to the `gh-pages` branch.

## After cloning

Models and other large data are not in the repository. Rebuild them once (curl, python3, Node and a free [Sketchfab API token](https://sketchfab.com/settings/password) in `.sketchfab_token`):

```sh
sh tools/restore_assets.sh
```

Shared files come from [manhattan-3d](https://github.com/HelmutQualtinger/manhattan-3d), the models from Sketchfab, the street data from `vegas.html`.

## Ride

- Loop of about 20 km: Welcome sign, north on Las Vegas Boulevard to the STRAT, back on Sammy Davis Jr. and Frank Sinatra Drive to Russell Road (400 m north of the start).
- Rules and settings as in Manhattan: same power physics, resistance levels 7 to 15 (range adjustable in the Ergometer panel), four companion riders, two white tigers, camera modes, ride log, traffic, sounds, night sky.
- Rat Pack radio: a ride plays an internet radio stream in the page: [Crooner Radio](https://www.croonerradio.fr/), Exclusively Frank Sinatra or [Ella Radio: Sinatra Style](https://www.ella-radio.de/). Station and on/off in the options.
- Riders: glittering show cowboys with cowboy hats and rainbow trim, one colour each, glowing at night; your own rider wears a dark red jersey.
- Camera button or V: drone behind you, three wide views circling you with the horizon in the middle, your own eyes, a close circling drone.
- `vegas.html?ride=sim` starts a simulated ride (Up/Down arrows set the speed). With the ergometer: *Connect ergometer (Bluetooth)*, or in `~/Ergometer` run `uv run ergometer.py --panel --site ~/Vegas` and open `http://127.0.0.1:8050/site/vegas.html?ride=1`.
- The log is saved as `vegas_log_YYYYMMDD_HHMM.csv`.

## Day and night

Panel "Sky", or `?night=1&time=2026-12-26T19:30` (Las Vegas time).

## Sights

Downloaded models: Luxor, Sphinx (scan, repainted by `tools/bake_sphinx.py`; needs numpy, scipy and Pillow), Bellagio, Eiffel Tower, Colosseum, Trevi fountain, Augustus, Allegiant Stadium (procedural), MGM lion (sitting, animated: it rises and roars), two ships, Circus Circus tent, New York-New York.
Procedural: Welcome sign, Excalibur, temple, Campanile, Doge's Palace, Rialto, High Roller, Sphere, clown sign, Adventuredome, STRAT, resort signs, fountains.
Harry Reid airport: runways and taxiways from OpenStreetMap, a control tower and jumbo jets that take off and land.

## Rebuild the map data from OpenStreetMap

Only needed to change the map; OpenStreetMap changes over time.

```sh
curl -A vegas-3d-viewer/1.0 --data-urlencode data@tools/overpass.ql https://overpass-api.de/api/interpreter -o data_raw/osm.json
python3 -I tools/build_data.py data_raw/osm.json vegas_buildings.json
python3 -I tools/build_terrain.py data_raw/terrain_tiles vegas_buildings.json
python3 -I tools/inline_data.py vegas.html vegas_buildings.json
python3 -I tools/build_route.py data_raw/osm.json vegas_buildings.json route.json   # then paste into BIKE_ROUTE_DM and PALM_ROUTE
python3 -I tools/flatten_route.py vegas_buildings.json route.json               # then run inline_data.py again
SKETCHFAB_TOKEN="$(cat .sketchfab_token)" python3 -I tools/fetch_sights.py sights_models
sh tools/optimize_sights.sh
sh tools/check.sh
```

## Known limits

- Many building heights are estimated, and the procedural sights are stylized.
- Sight names and model credits are not translated.
- Tested with a real ergometer AX4000 from Christopeit.

## Credits

Models and data with their licences: [ATTRIBUTION.md](ATTRIBUTION.md). Map data © OpenStreetMap contributors (ODbL).

## Session log

The sanitised chat log of the build sessions is in [`Vegas_chat.html`](Vegas_chat.html) (collapsible; download and open in a browser) and [`Vegas_chat.md`](Vegas_chat.md).
