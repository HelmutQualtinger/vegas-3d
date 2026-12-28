# Attribution

## Landmark 3D models (Sketchfab)

Simplified, textures resized to 512 px (WebP), meshopt-compressed, rescaled and embedded in `sights_data.js`. The Trevi scan is cropped to the fountain,
the lion's backdrop is removed and it is recoloured gold, the Bellagio model's fountain cones are hidden, the Luxor model is
reduced in height and its own sphinx is cut out. The sphinx scan is simplified (relief kept in a normal map, 2048 px) and repainted. No endorsement by the authors.

| Key | Title | Author | Licence | Source |
|---|---|---|---|---|
| luxor | Luxor, Las Vegas (night lit) | Dimiter | CC Attribution | https://sketchfab.com/3d-models/luxor-las-vegas-night-lit-7517e308471140bf86e9220d2e12dbfe |
| bellagio | Bellagio, Las Vegas (night lit) | Dimiter | CC Attribution | https://sketchfab.com/3d-models/bellagio-las-vegas-night-lit-dcbb36f96feb4dbebf665653e910dfbc |
| eiffel | Eiffel Tower (night lit) | Dimiter | CC Attribution | https://sketchfab.com/3d-models/eiffel-tower-night-lit-ba8a39a7219447a0b734a3d17b076d4f |
| colosseum | Colosseum, Rome (night lit) | Dimiter | CC Attribution | https://sketchfab.com/3d-models/colosseum-rome-night-lit-927b247480ed4628860abc2c2c05dead |
| sphinx | Crystal Palace Sphinx | artfletch | CC Attribution | https://sketchfab.com/3d-models/crystal-palace-sphinx-d8993c32fab9429ab76a0ece0c16d3ed |
| lion | high quality animated lion model | blam | CC Attribution | https://sketchfab.com/3d-models/high-quality-animated-lion-model-81cd3931a639402f9bc9a41391f634ec |
| augustus | Augustus of Prima Porta - IA | VATICAN CITY | Arqueomodel3D | CC Attribution | https://sketchfab.com/3d-models/augustus-of-prima-porta-ia-vatican-city-42b5fd63307b48cfb073370be3ff259b |
| trevi | Fontana di Trevi - Rome, Italy - 1732 | Raiz | CC Attribution | https://sketchfab.com/3d-models/fontana-di-trevi-rome-italy-1732-36bea7ec68844e0f94f2e2effa7e05eb |
| ship | Pirate Ship | Oleg Muzyka | CC Attribution | https://sketchfab.com/3d-models/pirate-ship-fe0ea2cee119476fb1a7524d5ff380dc |
| ship2 | Pirate ship | MatthewBlake | CC Attribution | https://sketchfab.com/3d-models/pirate-ship-58dc459da0f6454abcc2b9a13eb00954 |
| tent | Circus Tent | Katarina 3D | CC Attribution | https://sketchfab.com/3d-models/circus-tent-8908c5144b9349c4a98c89895bd3c26a |
| gondola | Gondola | yanix | CC Attribution | https://sketchfab.com/3d-models/gondola-96b119c7b37643f0ab198b50e22ae906 |
| statue_of_liberty | Statue Of Liberty Low Poly | e-sfera | CC Attribution | https://sketchfab.com/3d-models/e899267a0951468aaa868e5daf22c290 |
| empire_state_building | Empire State Building | NanoRay | CC Attribution | https://sketchfab.com/3d-models/empire-state-building-2174e71baa1d43e896461ed149dad54a |
| chrysler_building | Chrysler Building | NanoRay | CC Attribution | https://sketchfab.com/3d-models/chrysler-building-26be9287b12d4234af009e4162135897 |

CC BY 4.0: https://creativecommons.org/licenses/by/4.0/

## Map and terrain

Buildings, streets, lakes, pools, parks, runways and taxiways: (c) OpenStreetMap contributors, ODbL (https://www.openstreetmap.org/copyright).
Heights: AWS Open Data "Terrain Tiles" (https://registry.opendata.aws/terrain-tiles/).

## Messier photographs (NASA / ESA public domain, plus CC0 and CC BY 4.0)

The photographs in the window that opens when a Messier object is clicked in the night sky come from Wikimedia Commons. Only files whose Commons licence is
"Public domain" and whose credit names NASA, ESA, STScI or a similar agency are used, plus a few photos under CC0 (M7, M48) or CC BY 4.0 (M97, M109) for objects
without such an image; their credit and licence are shown in the photo window (`tools/build_messier_images.py` checks the licences again when it runs).
They are scaled to 320 px and embedded in `messier_images.js`; the raw downloads are not committed (`data_raw/`). For the public domain images no credit is legally required, it is given anyway.
The descriptions are written for this project.

| Object | Commons file | Credit |
|---|---|---|
| M1 | Crab Nebula.jpg | NASA , ESA , J. Hester and A. Loll (Arizona State University) |
| M3 | NASA’s Hubble Spots Star-Spangled Cosmic Scene (M3).jpg | NASA, ESA, and A. Sarajedini (Florida Atlantic University); Processing: Gladys Kober (NASA/Catholic University of America) |
| M28 | M28 - HST-U-V-IR.jpg | Credits: NASA, ESA, STScI, R. Buonanno (Universita di Roma Tor Vergata), K. Gebhardt (University of Texas at Austin), J. Grindlay (Harvard U |
| M42 | Orion Nebula - Hubble 2006 mosaic 18000.jpg | NASA, ESA, M. Robberto (Space Telescope Science Institute/ESA) and the Hubble Space Telescope Orion Treasury Project Team |
| M43 | M43 HST.jpg | NASA, ESA, M. Robberto (Space Telescope Science Institute/ESA) and the Hubble Space Telescope Orion Treasury Project Team |
| M51 | Messier51 sRGB.jpg | NASA and European Space Agency |
| M56 | Messier 56 Hubble WikiSky.jpg | en:NASA , en:STScI , en:WikiSky |
| M63 | M63 (NGC 5055).jpg | NASA/ESA - The Hubble Legacy Archive (HLA): Space Telescope Science Institute (STScI), the Space Telescope European Coordinating Facility (S |
| M65 | Messier 65 through the years.jpg | ESA/Hubble NASA |
| M68 | Messier 68 Hubble WikiSky.jpg | en:NASA , en:STScI , en:WikiSky |
| M72 | M72 Hubble WikiSky.jpg | en:NASA , en:STScI , en:WikiSky |
| M74 | Webb and Hubble’s Views of Spiral Galaxy NGC 628 (2024-105).png | Image: NASA, ESA, CSA, STScI, Janice Lee (STScI), Thomas Williams (Oxford), PHANGS Team |
| M77 | Messier 77 spiral galaxy by HST.jpg | NASA, ESA A. van der Hoeven |
| M81 | Messier 81 HST.jpg | NASA, ESA and the Hubble Heritage Team (STScI/AURA) |
| M82 | M82 HST ACS 2006-14-a-large web.jpg | NASA, ESA, and The Hubble Heritage Team (STScI/AURA) |
| M87 | Messier 87 Hubble WikiSky.jpg | en:NASA , en:STScI , en:WikiSky |
| M92 | M92 Hubble WikiSky.jpg | en:NASA , en:STScI , en:WikiSky |
| M106 | Messier 106 visible and infrared composite.jpg | NASA, ESA, the Hubble Heritage Team (STScI/AURA), and R. Gendler (for the Hubble Heritage Team). Acknowledgment: J. GaBany |
| M107 | Messier 107 Hubble WikiSky.jpg | en:NASA , en:STScI , en:WikiSky |
| M7 | Messier 7 (52109057649).jpg | Stephen Rahn (CC0) |
| M48 | Messier 48 (49606671857).jpg | Stephen Rahn from Macon, GA, USA (CC0) |
| M61 | Messier 61 looks straight into the camera.jpg | ESA/Hubble NASA Acknowledgements: G. Chapdelaine, L. Limatola, and R. Gendler. (Public domain) |
| M70 | Messier 70 Hubble WikiSky.jpg | en:NASA , en:STScI , en:WikiSky (Public domain) |
| M85 | Messier 85 Hubble WikiSky.jpg | en:NASA , en:STScI , en:WikiSky (Public domain) |
| M94 | Messier 94 - GALEX - WIKISKY.png | NASA/JPL-Caltech (Public domain) |
| M97 | Owl Nebula, M97, NGC 3587 (noao0310a).jpg | Karen Kwitter (Williams College), Ron Downes (STScI), You-Hua Chu (University of Illinois) and NOIRLab/ NSF /AURA (CC BY 4.0) |
| M102 | Ngc5866 hst big.jpg | NASA, ESA, and The Hubble Heritage Team (STScI/AURA) (Public domain) |
| M108 | Messier 108 Hubble WikiSky.jpg | en:NASA , en:STScI , en:WikiSky (Public domain) |
| M109 | M109, NGC 3992 (noao-m109).jpg | NOIRLab/ NSF /AURA (CC BY 4.0) |


## Messier photos of the Huchenfeld Observatory (linked, not copied)

For Messier objects without an embedded NASA/ESA photo the info window shows a photo from the series of the Sternwarte Huchenfeld (Bernd Weisheit),
https://www.pro-bw.de/messier/. The rights to these photos belong to the observatory. They are **not** part of this repository: `messier_photo_urls.js`
(built by `tools/build_messier_urls.py`) only lists their addresses, and the visitor's browser loads each image from the original server when the window
is opened (without a referrer). The window names the author and links to the page. Without `messier_photo_urls.js` the window shows only the embedded NASA/ESA photos.


## Milky Way

The Milky Way in the night sky is the NASA Scientific Visualization Studio image "Deep Star Maps 2020" (starmap_2020_4k_print.jpg, 1024 x 512, equatorial
coordinates), https://svs.gsfc.nasa.gov/4851/, credit NASA/Goddard Space Flight Center Scientific Visualization Studio, Gaia DR2: ESA/Gaia/DPAC, Ernie Wright.
NASA media are not copyrighted. The image was blurred slightly and embedded as `milkyway_data.js`. It is hidden by the "City light pollution" option and
dimmed by a bright Moon.


## Rider model (Ergometer ride)

"Cyclist - racing position - free 3d printable" by Andy woodhead, https://sketchfab.com/3d-models/cyclist-racing-position-free-3d-printable-f97acacd76be484dbf0243d82f6a1c44,
licensed CC BY 4.0 (http://creativecommons.org/licenses/by/4.0/). Changes: cobblestone base, chain and the legs below the hips removed (replaced by procedural pedalling legs), meshes decimated (about 35,000 triangles),
wheels separated so they can roll, texture reduced to 1024 px WebP; embedded as `rider_data.js`. In this page the riders are dressed as show cowboys at load time: shirt and shorts recoloured with sequins, helmet covered by a cowboy hat, rainbow neckerchief, hat band and fringe, twinkles and a night glow (all drawn by `vegas.html`). Companions get a coloured frame. There is no fallback rider: the riders appear once the model is parsed.


## White tiger model (Ergometer ride)

"White Tiger (RIGGED ANIMATED)" by MotionStreamStudios, https://sketchfab.com/3d-models/white-tiger-rigged-animated-9dd099d283e54f99b7cbd40b531b1a29,
licensed CC BY 4.0 (http://creativecommons.org/licenses/by/4.0/). Changes: idle animation removed, textures re-encoded as WebP, mesh compressed
(`tools/build_tiger_data.sh`); embedded as `tiger_data.js`. The page shows two of them, drives the skeleton with its own walk, trot and gallop and adds a slight glow.

## Stars

[d3-celestial](https://github.com/ofrohn/d3-celestial) by Olaf Frohn (BSD-3-Clause). three.js: MIT.

## Sounds

Lion roar: [recording](https://commons.wikimedia.org/wiki/File:Lion_raring-sound1TamilNadu178.ogg) by the Wikimedia Commons user த*உழவன், public domain (converted to mono MP3).

## Live data on the zeppelin

- Temperature: [Open-Meteo](https://open-meteo.com/) (CC BY 4.0).
- Name of the town: [BigDataCloud](https://www.bigdatacloud.com/) reverse geocoding for browsers.

Both are only asked with the position rounded to about 1 km, and only after the browser permits geolocation (otherwise the temperature of Las Vegas is requested).
