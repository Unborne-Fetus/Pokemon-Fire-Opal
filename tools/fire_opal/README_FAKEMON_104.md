# Fire Opal – 104 individually approved artwork designs
Private source checkpoint; do not publish the owner's artwork or raw game.
Base source tree: strict approved 71 roster (remote 7a66fbe807899d85b18ac5220d842d97f35def34;
local equivalent tree at 44258c45d6f172950ffabf4e0f3e40da4cc8b7d9).

- 104 exact owner-approved candidate IDs (47 original theme families), appended by stable original card rank. No additional designs, no changes to original 71 approved official species. Editable provisional name and theme-based type profiles in fakemon_profiles.json; generated registry lists each exact asset fingerprint, new type(s), stats, learns, encounter and evolution.
- 47 wild roots, 57 directly adjacent approved-family native level evolutions. Repeated slots only; no old official wild species removed. All 41 existing encounter header structures, 47 existing trainer teams, 91 regional maps and original progression gates preserved.
- 53 of 104 designs have a theme-refined dual/single typing; 38 distinct unordered type combinations. Seven root placements refined: Fernshark lv30–38 coastal water (1%), Sandoracle/Sandmirage rare native lv47–52, early Route201 max 10% added roots per active table, Route203 max 9%; rare Tidalume/Pomreef midgame water BST capped 505/500. Native move IDs only. Base stat total 300–535, progression, stage catch rate and native stats similarly balanced.
- All 208 supplied indexed front/back images exactly match owner-transparent normal and shiny variants, 104 native animated two-frame fronts used (first frame equals exact supplied front), actual owner footprint and battle palette. Party icon shape from owner sheet remapped to closest of six engine-native palettes. The owner archive has no separate overworld assets: six 32x32 frames derived from actual owner source front/back/animation, with mirrored 3/4 view and 1px north bounce. No substitute species or placeholder art. No owner cries supplied; records intentionally use CRY_NONE, not an unrelated species cry.
- Permanent IDs 1573–1676 fit the 11-bit boxed species field. New dex IDs 1026–1129. Maintain exact original 129-byte seen/caught arrays in SaveBlock1. Custom seen/caught flags use existing retired SB2 Pokédex filler (8-byte version signature, fixed 48 bytes seen, 48 caught; capacity 384 future designs); unknown save signature reads uncaught without writing; hypothetical private early 104-source version1 migrates on first mutation; no other saved fields move. Regional sort modes now use actual approved roster.
- Existing official entries retained in their original order; appended custom entries supported by numerical, A–Z, height, weight and native search data. TV seen-species selection and Dex counting use only the approved roster. Existing native solo starter/quest/trainers untouched.
- Code-only tests: check_roster_only.py dispatches strict expanded 175 roster check; check_fakemon_104.py independently validates native graphics dimensions/identity, direct wild roots and evolution closure, original wild slot shape and trainer metadata, and compiles exact custom flag code to exercise every ID, bounds, cold-copy reload and untouched old padding. check_badge_displays.py and check_region_progression.py pass. No actual gameplay testing or user saves.
- Import reproducibility from a clean strict-71 source and the private owner-approved archive and manifest: python tools/fire_opal/import_approved_fakemon.py manifest.json assets.zip. The integration source diff also includes native Dex/save logic; use it instead of rerunning the importer on an already-mutated source.

Native build is independently verified by local free ARM toolchain only when the
linker/build reports completion. This source checkpoint is not a public ROM,
not a release, and no actual user save was changed.

## Final private native build verification
ARM GCC 14.2.1 full build and exact incremental rebuild completed. Final native
ROM padded 32 MiB, CRC32 EC70211E, SHA256 05e64c99815a72a4023007d298f483bc3ef18ab720650dfc59ad00aaa62b5a1c.
Linker actual ROM content 27,677,708 B (82.49% capacity); EWRAM 229,680 B
(87.62%), IWRAM 28,392 B (86.65%). No ROM included in this source bundle.
check_linked_fakemon_records.py validated 104 actual linked native records,
104 exact names/stats/types/national IDs and source-asset/learnset pointers,
57 native level evolution targets and terminators, original roster and
fixed v2 Dex marker, GBA header checksum. check_native_fakemon_assets.py
validated 728 actual converted binary assets, including 416 tile graphics
byte-exact, 208 RGB555 palettes source-exact. ARM baseline-vs-candidate
check_native_save_layout.py confirmed 11 exact native structure/offset values:
SaveBlock1 0x3cd0, SaveBlock2 0xf2c, SaveBlock3 4, Pokédex 0x78,
official 129-byte flag arrays and all selected offsets identical. No
gameplay playthrough, no public release, no real user save opened.
