#ifndef GUARD_FIRE_OPAL_SHADOW_H
#define GUARD_FIRE_OPAL_SHADOW_H

#include "global.h"
#include "battle.h"

// Shadow is enemy-only encounter metadata, not a stored or copyable ability.
// Mark the exact generated party slot, including trainer pool selections.
void FireOpalShadowBeginTrainerSetup(void);
void FireOpalShadowEndTrainerSetup(void);
void FireOpalShadowReset(void);
void FireOpalShadowTrackTrainerMon(struct Pokemon *party, u32 slot, enum Ability ability);
bool32 FireOpalShadowIsBattler(enum BattlerId battler);
bool32 FireOpalShadowTryEntry(enum BattlerId battler);
void FireOpalShadowMakePalette(const u16 *source, u16 *dest);
s16 FireOpalShadowCryPitchOffset(u32 frame);

#endif
