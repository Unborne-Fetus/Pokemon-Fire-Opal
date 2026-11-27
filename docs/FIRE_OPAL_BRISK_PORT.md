# Approved Brisk gameplay systems in Fire Opal

This local integration ports the following user-approved pieces without copying
Brisk's regional plot, difficulty modes, followers, Mega Mode or randomizer.

## Settings

Open OPTIONS and press L or R to switch to page 2:
- SHINY ODDS: DEFAULT (preserves Fire Opal's configured rate) or 1/8192,
  1/4096, 1/2048, 1/1024, 1/512, 1/256, 1/128, 1/100, 1/50.
  This applies to newly generated player-OT Pokémon; it never rerolls a
  caught Pokémon's shiny status.
- OW ENCOUNTERS: ON by default. Generated overworld Pokémon appear
  in eligible habitat; OFF falls back to ordinary random encounters.
  Scripted encounters are unaffected.
- BATTLE SPEED: 1X, 2X, 3X, 4X. Normal battles gain extra battle
  animation/controller ticks. Player selection, retry prompts, palette fades,
  link/recorded, facility, raids and partner battles run at their normal
  cadence. Hold L to temporarily return to 1X in battle.
- WORLD SPEED: 1X, 2X, 4X, 8X. Sprite/camera updates are accelerated while
  script and input handling stays synchronized. Hold R temporarily for 1X.
  A selected multiplier is a target, not a guaranteed hardware frame rate.
  The old FAST ANIMS toggle stored at 0x4091 migrates transparently:
  OFF (0) -> 1X and ON (1) -> 2X.

Battle retry is available for ordinary lost trainer/wild battles. A retries
with the same opponent party, healed original player party, restored bag and
pre-battle Tera charge. B continues the normal whiteout sequence. Special,
link, partner, raid and facility fights do not offer retry.

Options and retry are adapted from Brisk Emerald, with Fire Opal
namespacing and source differences considered. Existing saves have no
new SaveBlock fields, and all four option variables default to zero.

## Verification checklist
- Build a normal ROM (and test target when available).
- Fresh/old save -> options page 2 -> move between pages -> save/reload.
- Try each shiny setting and verify only new generated Pokémon are affected.
- Toggle OW encounters on grass and water; ensure OFF still yields random encounters.
- Lose a standard wild and trainer battle; test A retry and B continue.
- Check battle bag, PP, enemy party, held items, and Tera charge after retry.
- Verify 1X/2X/3X/4X battle rates, especially pause-for-move selection,
  battle retry A/B, palette fades and post-battle transition.
- Verify 1X/2X/4X/8X overworld sprite/camera movement, R temporary
  slowdown, scripted scenes, doors, ledges and map transitions.
- Check loading a save with the old FAST ANIMS=ON retains 2X world speed.
- Check special battles do not offer retry.
