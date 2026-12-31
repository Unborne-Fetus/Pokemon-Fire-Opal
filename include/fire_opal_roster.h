#ifndef GUARD_FIRE_OPAL_ROSTER_H
#define GUARD_FIRE_OPAL_ROSTER_H
#include "constants/species.h"
#include "constants/pokedex.h"
bool32 FireOpalRosterContains(enum Species species);
bool32 FireOpalRosterAllowsCapture(enum Species species, enum Species originalSpecies);
enum Species FireOpalRosterSpeciesAt(u32 index);
enum NationalDexOrder FireOpalRosterNationalAt(u32 index);
u32 FireOpalRosterIndexFromNational(enum NationalDexOrder nationalNum);
enum Species FireOpalRosterSpeciesFromNational(enum NationalDexOrder nationalNum);
s8 FireOpalFakemonDexFlag(enum NationalDexOrder nationalNum, u8 caseID);
void FireOpalResetFakemonDexFlags(void);
#endif
