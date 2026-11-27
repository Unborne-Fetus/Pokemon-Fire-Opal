#include "global.h"
#include "battle.h"
#include "fire_opal_battle_retry.h"
#include "event_data.h"
#include "item.h"
#include "pokemon.h"

// EWRAM survives heap resets between battle setup and retry.
static EWRAM_DATA struct Pokemon sRetryParties[MAX_BATTLE_TRAINERS][PARTY_SIZE] = {0};
static EWRAM_DATA struct Bag sRetryBag = {0};
static EWRAM_DATA u32 sRetryFlags = 0;
static EWRAM_DATA bool8 sRetryValid = FALSE;
static EWRAM_DATA bool8 sRetryTeraCharged = FALSE;

void FireOpalCaptureBattleRetry(void)
{
    // Link, special, partner and facility fights have independent state lifecycles.
    sRetryValid = !(gBattleTypeFlags & (BATTLE_TYPE_LINK | BATTLE_TYPE_RECORDED
        | BATTLE_TYPE_RECORDED_LINK | BATTLE_TYPE_FRONTIER | BATTLE_TYPE_TRAINER_HILL
        | BATTLE_TYPE_SECRET_BASE | BATTLE_TYPE_EREADER_TRAINER | BATTLE_TYPE_FIRST_BATTLE
        | BATTLE_TYPE_CATCH_TUTORIAL | BATTLE_TYPE_POKEDUDE | BATTLE_TYPE_SAFARI
        | BATTLE_TYPE_ROAMER | BATTLE_TYPE_RAID | BATTLE_TYPE_GHOST
        | BATTLE_TYPE_MULTI | BATTLE_TYPE_INGAME_PARTNER))
        && (B_FLAG_SKY_BATTLE == 0 || !FlagGet(B_FLAG_SKY_BATTLE));
    if (!sRetryValid)
        return;
    memcpy(sRetryParties, gParties, sizeof(sRetryParties));
    sRetryBag = gSaveBlock1Ptr->bag;
    sRetryFlags = gBattleTypeFlags;
    sRetryTeraCharged = FlagGet(B_FLAG_TERA_ORB_CHARGED);
}

void FireOpalCaptureRetryOpponents(void)
{
    if (!sRetryValid)
        return;
    memcpy(sRetryParties[B_TRAINER_OPPONENT_A], gParties[B_TRAINER_OPPONENT_A], sizeof(sRetryParties[0]));
    memcpy(sRetryParties[B_TRAINER_OPPONENT_B], gParties[B_TRAINER_OPPONENT_B], sizeof(sRetryParties[0]));
}

bool32 FireOpalBattleRetryAvailable(void)
{
    return sRetryValid;
}

void FireOpalRestoreBattleRetry(void)
{
    if (!sRetryValid)
        return;
    memcpy(gParties, sRetryParties, sizeof(sRetryParties));
    gSaveBlock1Ptr->bag = sRetryBag;
    gBattleTypeFlags = sRetryFlags;
    if (sRetryTeraCharged)
        FlagSet(B_FLAG_TERA_ORB_CHARGED);
    else
        FlagClear(B_FLAG_TERA_ORB_CHARGED);
    for (u32 trainer = 0; trainer < MAX_BATTLE_TRAINERS; trainer++)
        gPartiesCount[trainer] = CalculatePartyCount(trainer);
    for (u32 slot = 0; slot < gPartiesCount[B_TRAINER_PLAYER]; slot++)
        HealPokemon(&gParties[B_TRAINER_PLAYER][slot]);
}
