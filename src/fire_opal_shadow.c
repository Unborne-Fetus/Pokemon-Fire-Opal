#include "global.h"
#include "battle.h"
#include "battle_controllers.h"
#include "fire_opal_shadow.h"
#include "constants/abilities.h"
#include "constants/rgb.h"

// Only ordinary trainer preparation can open this window. This follows the
// Containment Protocol architecture: never write MON_DATA_ABILITY, species
// records, stored parties or the actual battle ability for this encounter trait.
static EWRAM_DATA u8 sShadowOpponentMasks[2] = {0};
static EWRAM_DATA bool8 sShadowSetupOpen = FALSE;

static bool32 ShadowTrainerBattleAllowed(void)
{
#if FIRE_OPAL_ROSTER_ONLY && defined(EMERALD)
    const u32 forbidden = BATTLE_TYPE_LINK | BATTLE_TYPE_RECORDED | BATTLE_TYPE_RECORDED_LINK
        | BATTLE_TYPE_FRONTIER | BATTLE_TYPE_TRAINER_HILL | BATTLE_TYPE_EREADER_TRAINER
        | BATTLE_TYPE_SECRET_BASE | BATTLE_TYPE_SAFARI;
    return (gBattleTypeFlags & BATTLE_TYPE_TRAINER) && !(gBattleTypeFlags & forbidden);
#else
    return FALSE;
#endif
}

void FireOpalShadowReset(void)
{
    sShadowOpponentMasks[0] = sShadowOpponentMasks[1] = 0;
    sShadowSetupOpen = FALSE;
}

void FireOpalShadowBeginTrainerSetup(void)
{
    FireOpalShadowReset();
    sShadowSetupOpen = ShadowTrainerBattleAllowed();
}

void FireOpalShadowEndTrainerSetup(void)
{
    sShadowSetupOpen = FALSE;
}

void FireOpalShadowTrackTrainerMon(struct Pokemon *party, u32 slot, enum Ability ability)
{
    if (!sShadowSetupOpen || slot >= PARTY_SIZE || ability != ABILITY_SHADOW)
        return;
    if (party == gParties[B_TRAINER_OPPONENT_A])
        sShadowOpponentMasks[0] |= 1u << slot;
    else if (party == gParties[B_TRAINER_OPPONENT_B])
        sShadowOpponentMasks[1] |= 1u << slot;
}

bool32 FireOpalShadowIsBattler(enum BattlerId battler)
{
    if (!ShadowTrainerBattleAllowed() || battler >= gBattlersCount || IsOnPlayerSide(battler)
     || gBattlerPartyIndexes[battler] >= PARTY_SIZE)
        return FALSE;

    enum BattleTrainer trainer = GetBattlerTrainer(battler);
    if (trainer == B_TRAINER_OPPONENT_A)
        return (sShadowOpponentMasks[0] >> gBattlerPartyIndexes[battler]) & 1;
    if (trainer == B_TRAINER_OPPONENT_B)
        return (sShadowOpponentMasks[1] >> gBattlerPartyIndexes[battler]) & 1;
    return FALSE;
}

bool32 FireOpalShadowTryEntry(enum BattlerId battler)
{
    static const enum Stat raised[] = {STAT_ATK, STAT_SPATK, STAT_SPEED};
    static const enum Stat lowered[] = {STAT_DEF, STAT_SPDEF};

    if (!FireOpalShadowIsBattler(battler) || !IsBattlerAlive(battler)
     || !gBattleStruct->battlerState[battler].switchIn
     || gBattleStruct->battlerState[battler].shadowEntryApplied)
        return FALSE;

    gBattleStruct->battlerState[battler].shadowEntryApplied = TRUE;
    for (u32 i = 0; i < ARRAY_COUNT(raised); i++)
        gBattleMons[battler].statStages[raised[i]] = min(MAX_STAT_STAGE, gBattleMons[battler].statStages[raised[i]] + 2);
    for (u32 i = 0; i < ARRAY_COUNT(lowered); i++)
        gBattleMons[battler].statStages[lowered[i]] = max(MIN_STAT_STAGE, gBattleMons[battler].statStages[lowered[i]] - 2);
    return TRUE;
}

void FireOpalShadowMakePalette(const u16 *source, u16 *dest)
{
    // Each sprite has its own original indexed palette; no pixel/alpha changes.
    dest[0] = source[0];
    for (u32 i = 1; i < 16; i++)
    {
        u32 r = source[i] & 31;
        u32 g = (source[i] >> 5) & 31;
        u32 b = (source[i] >> 10) & 31;
        u32 l = (2 * r + 5 * g + b + 4) / 8;
        if (l <= 3)
        {
            dest[i] = RGB(r / 2, g / 2, b / 2);
        }
        else
        {
            // Dark violet body; retain pale violet highlights for readability.
            u32 h = l >= 22 ? (l - 21) * 2 : 0;
            dest[i] = RGB(min(31, 2 + (r + l) / 5 + h),
                          min(31, (g + l) / 8 + h / 3),
                          min(31, 6 + (b + l) / 4 + h));
        }
    }
}

s16 FireOpalShadowCryPitchOffset(u32 frame)
{
    // 12 video frames = ~5 Hz; ±1.5 semitones in M4A's 8.8 pitch units.
    static const s16 offsets[] = {0, 128, 256, 384, 256, 128, 0, -128, -256, -384, -256, -128};
    return offsets[frame % ARRAY_COUNT(offsets)];
}
