# CLAUDE.md

`vegas.html` is derived from `~/Manhatten/manhattan.html`; see that project's CLAUDE.md for the conventions (units, VE, sky, navigation, ride).

- Local frame: x east, u north (`GRID_ANGLE` 0). `GROUND_Y` is `meta.elev0` metres above sea level.
- Sights: `LANDMARKS` and `BUILD`; a model in `sights_data.js` with the same key wins over `build`. Footprints under a sight are dropped in `tools/build_data.py` (`DROP`).
- The route is embedded twice: `BIKE_ROUTE_DM` and `PALM_ROUTE`. Ride physics and resistance rule must stay in step with Manhattan and `~/roma/roma3d.html`.
- `.sketchfab_token` is secret: never print or commit it.
