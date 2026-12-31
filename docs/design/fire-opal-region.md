# Fire Opal campaign geography

User-defined Baja, mainland Mexico and Caribbean progression. Morelia is the confirmed fifth gym inspiration; all inspirations follow the requested order. Location names are provisional; in-game names use ASCII pending character-map review.

| Location | Inspiration | Role |
|---|---|---|
| Pueblo Candela | Cabo San Lucas | Start |
| Oasis Lucero | Mulege | Gym 1 |
| Ciudad Espiga | Guasave | Gym 2 |
| Sierra Nival | Durango | Gym 3 |
| Ciudad Neblina | Tepic | Gym 4 |
| Ciudad Cantera | Morelia | Gym 5 |
| Bahia Dorada | Acapulco | Gym 6 |
| Paso Ventoso | Arriaga | Story detour |
| Puerto Estela | Progreso | Evil team encounter 1 |
| Puerto Vigia | Veracruz | Gym 7 |
| Ciudad Obsidia | Mexico City | Gym 8 |
| Isla Cobriza | Cuba | Final evil team encounter |
| Isla Laurel | Jamaica | Box legendary |
| Isla Corona | Dominican Republic | Pokemon League |

## Progression

Candela - Route 201 - Lucero (G1) - ferry - Espiga (G2) - Route 202 - Nival (G3) - Route 203 - Neblina (G4) - Route 204 - Cantera (G5) - Route 205 - Dorada (G6) - Route 206 - Ventoso - Route 207 - Estela (evil team 1) - ferry - Vigia (G7) - Route 208 - Obsidia (G8) - back to Vigia - ferry - Cobriza (evil team finale) - ferry - Laurel (box legendary) - ferry - Corona (League).

Four optional routes are attached to the main campaign. Five ferry links use temporary reciprocal sailor NPCs with direct coordinate warps. These have no story or badge locks yet; implement locks, boat visuals, dock maps, and proper port transitions later. The starting sequence is unchanged. All geography uses placeholder stock tiles; no gyms, story, encounters, legendary, League interiors or region map art yet. REGION_HOENN in map JSON is a build-filter compatibility setting; region section IDs identify REGION_FIRE_OPAL. The Hoenn town map fallback is not a Fire Opal map.

## Map inventory

| Internal map | Display name | Connections | Ferries |
|---|---|---|---|
| FireOpalPuebloCandela | PUEBLO CANDELA | up: FireOpalRoute201, left: FireOpalRoute209 |  |
| FireOpalRoute201 | ROUTE 201 | down: FireOpalPuebloCandela, up: FireOpalOasisLucero |  |
| FireOpalOasisLucero | OASIS LUCERO | down: FireOpalRoute201 | FireOpalCiudadEspiga |
| FireOpalRoute202 | ROUTE 202 | left: FireOpalCiudadEspiga, right: FireOpalSierraNival |  |
| FireOpalCiudadEspiga | CIUDAD ESPIGA | right: FireOpalRoute202 | FireOpalOasisLucero |
| FireOpalRoute203 | ROUTE 203 | up: FireOpalSierraNival, down: FireOpalCiudadNeblina |  |
| FireOpalSierraNival | SIERRA NIVAL | left: FireOpalRoute202, down: FireOpalRoute203, up: FireOpalRoute210 |  |
| FireOpalRoute204 | ROUTE 204 | up: FireOpalCiudadNeblina, down: FireOpalCiudadCantera |  |
| FireOpalCiudadNeblina | CIUDAD NEBLINA | up: FireOpalRoute203, down: FireOpalRoute204 |  |
| FireOpalRoute205 | ROUTE 205 | left: FireOpalCiudadCantera, right: FireOpalBahiaDorada |  |
| FireOpalCiudadCantera | CIUDAD CANTERA | up: FireOpalRoute204, right: FireOpalRoute205 |  |
| FireOpalRoute206 | ROUTE 206 | left: FireOpalBahiaDorada, right: FireOpalPasoVentoso |  |
| FireOpalBahiaDorada | BAHIA DORADA | left: FireOpalRoute205, right: FireOpalRoute206 |  |
| FireOpalRoute207 | ROUTE 207 | down: FireOpalPasoVentoso, up: FireOpalPuertoEstela |  |
| FireOpalPasoVentoso | PASO VENTOSO | left: FireOpalRoute206, up: FireOpalRoute207 |  |
| FireOpalRoute208 | ROUTE 208 | right: FireOpalPuertoVigia, up: FireOpalCiudadObsidia |  |
| FireOpalPuertoEstela | PUERTO ESTELA | down: FireOpalRoute207, right: FireOpalRoute211 | FireOpalPuertoVigia |
| FireOpalRoute209 | ROUTE 209 | right: FireOpalPuebloCandela |  |
| FireOpalRoute210 | ROUTE 210 | down: FireOpalSierraNival |  |
| FireOpalRoute211 | ROUTE 211 | left: FireOpalPuertoEstela |  |
| FireOpalIslaCorona | ISLA CORONA |  | FireOpalIslaLaurel |
| FireOpalPuertoVigia | PUERTO VIGIA | left: FireOpalRoute208 | FireOpalPuertoEstela, FireOpalIslaCobriza |
| FireOpalCiudadObsidia | CIUDAD OBSIDIA | down: FireOpalRoute208, up: FireOpalRoute212 |  |
| FireOpalIslaCobriza | ISLA COBRIZA |  | FireOpalPuertoVigia, FireOpalIslaLaurel |
| FireOpalIslaLaurel | ISLA LAUREL |  | FireOpalIslaCobriza, FireOpalIslaCorona |
| FireOpalRoute212 | ROUTE 212 | down: FireOpalCiudadObsidia |  |

## Fifth gym: Ciudad Cantera

Inspired by Morelia: inland highland city with pink cantera-stone architecture, historic plazas and aqueducts. Route 204 leads inland from Ciudad Neblina; Route 205 descends toward Bahia Dorada. The fifth gym remains in the same campaign slot, not on the coast. Custom architecture and gym interiors remain pending.

## Outdoor layout polish

Variable-size maps now use native stock-compatible architectural facades, distinct terrain styles, winding routes, side loops, public plazas and individually selected secondary tilesets. All building doors are deliberately sealed until interiors are implemented. Snow and custom Mexico-inspired tiles remain future art passes because the local checkout lacks the registered custom assets. Ferry NPCs remain temporary and use coordinate warps, with landings updated for new dimensions.

| Map | Size | Tileset | Outdoor features |
|---|---|---|---|
| FireOpalPuebloCandela | 40x34 | petalburg | research lab facade, Pokemon Center facade, house, flower courts |
| FireOpalRoute201 | 32x54 | petalburg | bending trail, connected side loops, natural terrain pockets |
| FireOpalOasisLucero | 42x36 | lavaridge | gym facade, Pokemon Center facade, shop facade, house, oasis pool |
| FireOpalRoute202 | 54x30 | mauville | bending trail, connected side loops, natural terrain pockets |
| FireOpalCiudadEspiga | 46x36 | mauville | gym facade, Pokemon Center facade, shop facade, house, crop rows |
| FireOpalRoute203 | 34x58 | fallarbor | bending trail, connected side loops, natural terrain pockets |
| FireOpalSierraNival | 44x40 | fallarbor | gym facade, Pokemon Center facade, shop facade, house |
| FireOpalRoute204 | 34x52 | fortree | bending trail, connected side loops, natural terrain pockets |
| FireOpalCiudadNeblina | 44x40 | mauville | gym facade, Pokemon Center facade, shop facade, house, flower courts |
| FireOpalRoute205 | 56x32 | rustboro | bending trail, connected side loops, natural terrain pockets |
| FireOpalCiudadCantera | 50x42 | rustboro | gym facade, Pokemon Center facade, shop facade, house, flower courts |
| FireOpalRoute206 | 58x32 | slateport | bending trail, connected side loops, natural terrain pockets |
| FireOpalBahiaDorada | 48x38 | lilycove | gym facade, Pokemon Center facade, shop facade, house |
| FireOpalRoute207 | 34x56 | fortree | bending trail, connected side loops, natural terrain pockets |
| FireOpalPasoVentoso | 40x34 | petalburg | Pokemon Center facade, house, flower courts |
| FireOpalRoute208 | 42x42 | rustboro | bending trail, connected side loops, natural terrain pockets |
| FireOpalPuertoEstela | 48x38 | slateport | harbor headquarters facade, Pokemon Center facade, shop facade, house |
| FireOpalRoute209 | 44x32 | petalburg | bending trail, connected side loops, natural terrain pockets |
| FireOpalRoute210 | 32x48 | fallarbor | bending trail, connected side loops, natural terrain pockets |
| FireOpalRoute211 | 48x32 | fortree | bending trail, connected side loops, natural terrain pockets |
| FireOpalIslaCorona | 48x44 | ever_grande | league facade, Pokemon Center facade, house |
| FireOpalPuertoVigia | 50x40 | slateport | harbor headquarters facade, gym facade, Pokemon Center facade, shop facade, house |
| FireOpalCiudadObsidia | 56x46 | rustboro | gym facade, Pokemon Center facade, shop facade, house, flower courts |
| FireOpalIslaCobriza | 48x40 | lilycove | harbor headquarters facade, Pokemon Center facade, shop facade, house |
| FireOpalIslaLaurel | 46x44 | fortree | legendary clearing |
| FireOpalRoute212 | 34x46 | lavaridge | bending trail, connected side loops, natural terrain pockets |

## Campaign atmosphere and first story pass

Every outdoor map now has a local guide with geographic directions, regional flavor, or a story clue. Temporary field medics provide actual party healing while Center interiors are not implemented. Jessie appears with a stock trainer sprite pending custom art. The first Cipher investigation has two persistent checkpoints: speak to Jessie at Puerto Estela to learn about the manifest, then speak to Jessie on Isla Cobriza to investigate the facility. Forward ferries to Vigia and Laurel require the relevant briefing; reverse ferries remain unrestricted. This is a reconnaissance arc, not the final Greevil battle. The guardian encounter, gym battles, League, interiors and the full Fire Opal opening remain unfinished. No old Hoenn badge flags are reused.

The placement generator checks collision/elevation, keeps ferry arrivals and borders clear, and ensures each added stationary NPC leaves every previously reachable walking tile reachable except its own occupied tile.

## Transitional campaign entrance

After receiving the running shoes, speak to the Littleroot town guide (the twin) to travel to Pueblo Candela. A sailor in Candela offers return travel. This preserves the original starter and Pokedex sequence until the custom opening is ready. It is a temporary access path, not the final narrative opening.

## Town services pass

Thirteen Pokemon Centers now have native nursing, PC access, local respawn registration and an upstairs rest lounge. Ten existing shop facades now lead to stocked marts. Their inventory expands across the planned campaign. All outdoor entrances reuse the original door behavior and have verified reachable approaches and reciprocal exits. The upstairs link rooms remain closed pending dedicated testing. Field medics remain available as a transitional service. Isla Laurel remains a sanctuary without commercial buildings.

## Route trainers

Twelve unique native trainer battles are placed along the regional routes with provisional level-scaled teams. Trainer defeat flags for IDs 864-927 use reserved persistent flags 0x4A0-0x4DF instead of shifting the original system flag block. Existing trainer IDs and save flag offsets remain unchanged; partner IDs are compiled using the updated capacity. Runtime save compatibility and battle testing are still required.

## Eight-gym first pass

Eight challenge halls use a native stock interior as a temporary layout, with unique named leaders, themed teams, and independent sequential progression in VAR_FIRE_OPAL_GYM_COUNT. Forward ferries require the appropriate regional badge count; returns stay open. The badge dialogue and fanfare are implemented, but the Hoenn trainer card badge display and obedience rules are not yet wired to regional progression. Custom puzzles, art, difficulty-specific teams and runtime verification remain future passes.

## Cipher confrontation pass

Puerto Estela has a courier battle after the six-gym briefing. Isla Cobriza has a single-battle confrontation with Greevil after all eight gyms and the Estela victory. The existing briefing variable retains its original meaning; ferry progression independently checks native defeated-trainer flags, including on older saves. Jessie has distinct post-victory dialogue. Stock art and ordinary battle mechanics are placeholders; this pass does not implement shadow Pokemon mechanics or a full Cipher facility interior. Reverse ferries remain unrestricted.

## Laurel guardian

Ho-Oh is a provisional level-58 guardian pending the final box legendary selection. Capturing it hides the encounter permanently; defeating it unlocks Corona but allows another attempt. Fleeing does not unlock the ferry. Fire Opal-specific flags avoid changing the native Ho-Oh event. Greevil victory remains a prerequisite. Runtime battle and capture verification are pending.

## Corona League first pass

The League facade opens to a staffed lobby with healing, supplies and a registrar. Five native-layout chambers contain four Elite Four members and Champion Valeria. An independent persistent checkpoint records each victory; the registrar resumes the next challenge, and every chamber has an exit to Corona. This is a checkpoint-style League, not yet a traditional uninterrupted gauntlet. The final battle records the regional champion state and shows a victory message; native Hall of Fame registration, rematches, original art and credits remain future work. All teams and names are provisional.

## Research station and story continuity

Candela has a research lab with a local professor and researcher, explaining the regional challenge and the unusual energy readings. Its dialogue changes after the Estela briefing, Greevil victory and championship. Six existing guides now relay evolving story clues and post-story reactions. This is still a transitional opening following the existing starter sequence, not a replacement for that sequence.

## First residential pass

Twelve towns gain an accessible residential interior, using two native house layouts with 18 local residents and original dialogue about regional geography, crafts, Pokemon habitats and local life. Remaining sealed facades are reserved for later development. Existing map IDs and travel paths are preserved; runtime door testing is still required.

## Route exploration rewards

Each of Routes 201-212 has a one-time item pickup away from the main travel corridor. Native pickup scripts handle bag capacity and persistent collection. Twelve previously unused flags (0x4E2-0x4ED) are allocated independently of trainer and guardian flags. Static reachability checks ensure the item objects do not disconnect any previously reachable walking tiles. Runtime collection and save/reload testing remain pending.

## Gym navigation pass

Seven independent corridor layouts replace the shared Rustboro layout; Cantera retains its rocky maze. Native tiles, entrances, leader positions and map IDs are preserved. All seven paths and open corridor tiles passed static reachability checks. Runtime rendering and collision testing remain outstanding.

## Regional field survey

The Candela researcher checks victories against the four side-route trainers (209-212), gives directions to the next undefeated trainer, and awards three Rare Candies once all four are defeated. A full bag leaves the reward available for retry. The quest is optional and does not gate the main campaign.

## Mid-campaign Jessie meetings

Two optional meetings at Sierra Nival and Paso Ventoso connect Averra, the research lab readings and the cargo investigation before Estela. Dialogue adapts to the local badge milestone and Greevil victory. No new flags or mandatory barriers are introduced; both placements preserve walking connectivity. Existing sprites are temporary.

## Regional championship recording

After winning the fifth League battle, the registrar offers a one-time native Hall of Fame registration and credits. A regional flag unlocks the existing Hall of Fame PC menu without setting Hoenn game-clear or champion quest flags. The existing native record sectors are shared, and the continue warp returns to Corona. Existing credits visuals remain placeholders; runtime save, credits and reload verification are required.

## Regional arrival briefing

A one-time arrival event in Candela introduces the research station, Jessie and the eight gyms and sets a local respawn location. Existing progressed saves skip the briefing. The original starter sequence is retained. Runtime testing is pending.

## Regional wayfinding signs

All 26 outdoor maps now have a readable sign with the local place name and map-connection directions. Ferry notices are included where appropriate; they describe destinations rather than bypassing travel requirements. The native General tileset sign metatile was used, and all placements preserve the existing connected walking area. Runtime sign interaction remains to be tested.

## Fire Opal regional map

Dedicated schematic navigation and Pokedex habitat graphics use the 26 existing section coordinates and distinguish land paths from ferry links. The map displays regional town names without permitting Fly shortcuts; destination unlock rules remain a separate task. Native and runtime rendering tests are tracked separately.

## Returning-player dialogue

Candela, Nival, Ventoso, Estela and Cobriza now acknowledge completed story milestones and direct the player toward the next objective. No battle, badge, ferry or story requirements change. Jessie still uses provisional NPC placements; the dialogue explains revisiting earlier leads.

## Local shop character

All ten regional Mart visitors now offer area-specific advice. Nival carries Ice Heals, Cantera carries Burn Heals, and Dorada carries Net Balls. Existing inventory, prices and unlock requirements are unchanged; the additions are standard consumables.

Estela and Cobriza residential dialogue also changes after the courier and Greevil battles, with no new progression conditions.

## Optional gym practice battles

Each regional gym has one optional practice trainer with a type-matched two-Pokemon team. Players may decline the battle or go straight to the leader; later practice trainers require the previous regional badge. Placement preserves the original walking area, and existing trainer IDs remain unchanged.

## Cipher facilities

The Estela courier and Cobriza Greevil encounters move into dedicated accessible facilities. Existing battle IDs, briefing requirements and ferry gates remain intact; both interiors have reciprocal exits and an optional records researcher. Native facility graphics are reused with independent layouts and unused stairs sealed.

The Estela warehouse entrance is north of the pier at (20, 7); Cobriza headquarters is northeast of the pier at (32, 8). Local guides, Jessie and direction signs identify these destinations.

## Route surface finish

Routes 201–212 now use region-tinted surface details to break up repeated ground tiles. The desert, shoreline, farm, forest, mountain, snow, and volcanic routes use differently oriented patterns. The pass keeps changes away from map joins and event approaches and checks that each replacement has identical metatile attributes, collision, and elevation. The 12 layouts retain their original paths, encounters, events, and connections.

## Route scenery pass

The second environment pass composes terrain around specific landmarks instead of scattering isolated details: dry washes, sheltered forest turnouts, shaded moss around Estela Woodland, brighter snow clearings, and ash-colored volcanic ground. Coastal foam stays on contiguous water tiles rather than creating detached details on the beach. Native edge metatiles soften trail and shoreline seams. The pass leaves collision, exits, encounter patches, objects, scripts, town layouts, and progression unchanged. The Route Overview shows the actual map tile render, not an illustration.

## Current map set

The [outdoor atlas](../../fire-opal-map-previews/RegionOverview.png) covers the 14 settlements and islands plus [Routes 201–212](../../fire-opal-map-previews/RouteOverview.png). The [interior atlas](../../fire-opal-map-previews/Interiors.png) covers 65 rooms. Each of the 91 maps now has its own layout. The 56 rooms that previously borrowed an upstream layout use appended layout IDs so edits to furniture and collision stay local to Fire Opal.

Candela has a sheltered landing below the research station. Espiga has a crop market beside the canal. Cantera has an aqueduct and two fountain courts. Vigia has paired ferry piers. The last three islands have a freight inlet, a guardian clearing between springs, and a ceremonial walk to the League. The five League rooms have south-facing exits across both tiles of their doorways.

The exterior tilesets use the same tile atlas and metatile tables in `data/tilesets/primary/fire_opal_plaza`. Coast, canyon, highland and volcanic maps supply different palettes. The camera keeps primary tiles in VRAM between connected maps. Keep secondary art outside the connection strip when the neighbor uses a different secondary tileset. The dedicated Fire Opal tiles support rose paving, planters, lamps, benches, stalls, fountains, arcades, piers, shoreline foam and flowering trees. Cacti use 0x1E3 and obsidian seams use 0x1E7.

### Checks and previews

Run these from the repository root with Python 3.9 or newer. Rendering also needs Pillow 10.1 or newer.

```sh
python3 dev_scripts/fire_opal_region_qa.py
python3 dev_scripts/fire_opal_route_qa.py
python3 dev_scripts/fire_opal_trails.py
python3 dev_scripts/fire_opal_render_previews.py
python3 dev_scripts/fire_opal_interior_previews.py
```

The trail generator does a dry run unless passed `--apply`. The earlier blockout and polish scripts target historical revisions. The PNGs show the static tile layers and omit sprites, weather and animated frames. The walking checks assume every stationary object is present and ignore story locks. When testing an existing save, enter from outside the region to avoid loading an old position inside new scenery.
