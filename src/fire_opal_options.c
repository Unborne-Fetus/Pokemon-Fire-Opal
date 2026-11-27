#include "global.h"
#include "event_data.h"
#include "fire_opal_options.h"
#include "pokemon.h"
#include "constants/vars.h"

// Saved option zero preserves the base game's current configured shiny odds.
u32 FireOpalShinyThreshold(void)
{
    static const u16 sDenominators[FIRE_OPAL_SHINY_CHOICES] =
        {8192, 4096, 2048, 1024, 512, 256, 128, 100, 50};
    u32 option = VarGet(VAR_FIRE_OPAL_SHINY_ODDS);

    if (option == 0 || option > ARRAY_COUNT(sDenominators))
        return SHINY_ODDS;
    u32 denom = sDenominators[option - 1];
    return (65536 + denom / 2) / denom;
}

bool32 FireOpalOverworldEncountersEnabled(void)
{
    return gSaveBlock1Ptr != NULL && VarGet(VAR_FIRE_OPAL_OW_DISABLED) == 0;
}

// Default (0) = vanilla cadence. Invalid saved values fail closed to 1x.
u32 FireOpalBattleSpeedScale(void)
{
    u32 setting = gSaveBlock1Ptr != NULL ? VarGet(VAR_FIRE_OPAL_BATTLE_SPEED) : 0;
    return setting <= 3 ? setting + 1 : 1;
}

u32 FireOpalOverworldSpeedScale(void)
{
    u32 setting = gSaveBlock1Ptr != NULL ? VarGet(VAR_FIRE_OPAL_WORLD_SPEED) : 0;
    return setting <= 3 ? (1u << setting) : 1;
}
