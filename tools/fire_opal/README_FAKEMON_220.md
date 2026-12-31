# Fire Opal – private native 293-entry exact approved roster
Second approved batch: 116 individual designs (ranks 337–768, exact selected
source), preserving first 104 designs and all 71 original official entries.
Explicit corrections original Hawlucha and original Maractus added.
Total 220 custom + 73 official = 293. No unapproved relatives, forms, or art.

- Initial 104 registry rows and artwork byte-identical; stable IDs and regional
  indices. Custom species 1573–1792, National IDs 1026–1245, regional #72–#291.
  Original 71 keep #1–#71; Hawlucha #292, Maractus #293. Native membership checked
  all 293 index routes and every 1,793 current species candidate.
- 220 unique provisional names, original source typing and editable refined
  profiles; 108 changed source typings, 62 unordered type combinations, BST310–535.
  113 directly obtainable custom roots, 107 adjacent approved-stage evolutions.
  Missing unapproved intermediate designs never reconstructed. All 47 existing
  trainer teams unchanged.
- Hawlucha Route211 morning/fallback, Lv38–42, 1%; Maractus Route205 morning,
  Lv29–32, 1%, exact stock stats/type/art. Both replace repeated slots and keep
  older official species availability.
- Original 41 route table structures, all prior 104 custom placements, original
  slot odds and levels retained. 24 new native water-only active time headers
  on six existing large coastal Surf habitats, without geometry edits; 20
  additional aquatic roots. Actual encounter-water tiles / accessible shore:
  Bahia 231/34, Estela 177/33, Vigia 241/35, Cobriza 690/113, Laurel 706/122,
  Corona 726/128. Existing badge5 Surf, badge6+Cipher, badge8+Cipher, Greevil,
  guardian ferry gates unchanged. All new standalone final stages lv43+ rare.
- Actual owner indexed battle front/back/shiny palettes and footprint, two-frame
  battle animation. Six-frame overworld derived from actual owner art; closest
  native palette reindexed party icon. No substitute images. No original owner
  cries supplied: records intentionally use CRY_NONE.
- Fixed retired SB2 Dex filler version2: 48-byte seen +48-byte caught +8-byte
  marker, 384 capacity. Earlier private 104-preview version1 migrates on first
  write. ARM-native layout matched strict-71 baseline 11 metrics exactly:
  SaveBlock1 0x3cd0, SaveBlock2 0xf2c, SaveBlock3 4, Dex0x78, flags129,
  selected offsets unchanged. No real user save touched.

## Verified native build
Free ARM GCC14.2.1 native build/link succeeded. Linked content 28,088,060 B
(83.71% native capacity), EWRAM 229,680 B (87.62%), IWRAM 28,392 B (86.65%).
Padded private native ROM CRC32 F1AC9B34 SHA256
99f160e9b4c7802e3c60facc9bbdaec794ec32bc21c462286e098132f5b0c946.
Raw ROM NOT included. Actual linked 220 records verified exact stats, types,
names, National IDs, graphics and learnset pointers; 107 native evolution
targets/terminators, native 293 roster, GBA header checksum and fixed v2 Dex marker.
1540 native graphic outputs: 880 byte-exact tile graphics, 440 source-exact RGB555
palettes, 220 footprint sizes. 220-ID save logic, preview migration, cold-copy
reload and actual ARM save-layout probe pass. 91 maps, 172 door warps,
40 seams, 20 scripted landings, 8 gym and 5 League gates verified.

## Reproduce
Combined source-only Git patch against strict-71 source tree
7a66fbe807899d85b18ac5220d842d97f35def34 (local equivalent
44258c45d6f172950ffabf4e0f3e40da4cc8b7d9). Incremental patch applies to
compile-verified 104 source checkpoint dc9a1ff03c479ffe89215c6612c75f1f1b995d81.
Run git apply --check then git apply on the intended clean source. Existing
private owner source manifests/archive and maintainable import/profile scripts
support future changes; do not rerun importer on already-mutated source.
Private code-only checkpoint, not a public release or actual playthrough.
No public hosting, raw ROM, music fetch, or gameplay testing.
