#include "global.h"
#include "pokemon.h"
#include "fire_opal_roster.h"

static const enum Species sFireOpalRoster[] = {
    SPECIES_TREECKO,
    SPECIES_FUECOCO,
    SPECIES_MUDKIP,
    SPECIES_ALOMOMOLA,
    SPECIES_BALTOY,
    SPECIES_BARBOACH,
    SPECIES_BOUNSWEET,
    SPECIES_BRUXISH,
    SPECIES_CARBINK,
    SPECIES_CARVANHA,
    SPECIES_CATERPIE,
    SPECIES_CHATOT,
    SPECIES_CLAUNCHER,
    SPECIES_CLOBBOPUS,
    SPECIES_CORPHISH,
    SPECIES_CORSOLA,
    SPECIES_CRAMORANT,
    SPECIES_CUTIEFLY,
    SPECIES_DUCKLETT,
    SPECIES_DURANT,
    SPECIES_DUSKULL,
    SPECIES_DWEBBLE,
    SPECIES_ESPURR,
    SPECIES_FLABEBE_RED,
    SPECIES_FRILLISH,
    SPECIES_GOLETT,
    SPECIES_GROOKEY,
    SPECIES_HEATMOR,
    SPECIES_HOOTHOOT,
    SPECIES_HORSEA,
    SPECIES_KECLEON,
    SPECIES_KRABBY,
    SPECIES_LARVESTA,
    SPECIES_LILLIPUP,
    SPECIES_LITWICK,
    SPECIES_MAGBY,
    SPECIES_MANTINE,
    SPECIES_MAREANIE,
    SPECIES_MILTANK,
    SPECIES_MINIOR_METEOR_RED,
    SPECIES_NACLI,
    SPECIES_NATU,
    SPECIES_NOIBAT,
    SPECIES_NYMBLE,
    SPECIES_PASSIMIAN,
    SPECIES_PIKIPEK,
    SPECIES_POOCHYENA,
    SPECIES_PURRLOIN,
    SPECIES_ROWLET,
    SPECIES_SABLEYE,
    SPECIES_SALANDIT,
    SPECIES_SANDILE,
    SPECIES_SHUPPET,
    SPECIES_SILICOBRA,
    SPECIES_SLUGMA,
    SPECIES_SNOM,
    SPECIES_SUNKERN,
    SPECIES_TAROUNTULA,
    SPECIES_TAUROS_PALDEA_COMBAT,
    SPECIES_TIRTOUGA,
    SPECIES_TRAPINCH,
    SPECIES_TYMPOLE,
    SPECIES_WIGLETT,
    SPECIES_WIMPOD,
    SPECIES_WOOBAT,
    SPECIES_ZUBAT,
    SPECIES_TANDEMAUS,
    SPECIES_MAUSHOLD_THREE,
    SPECIES_EXEGGUTOR_ALOLA,
    SPECIES_DIANCIE,
    SPECIES_VOLCANION,
};

enum Species FireOpalRosterSpeciesAt(u32 index)
{
    return index >= 1 && index <= ARRAY_COUNT(sFireOpalRoster) ? sFireOpalRoster[index - 1] : SPECIES_NONE;
}
bool32 FireOpalRosterContains(enum Species species)
{
    if (species == SPECIES_MINIOR_CORE_RED || species == SPECIES_MAUSHOLD_FOUR)
        return TRUE; // Same dex species, native family/Shield Down forms.
    for (u32 i = 0; i < ARRAY_COUNT(sFireOpalRoster); i++)
        if (sFireOpalRoster[i] == species)
            return TRUE;
    return FALSE;
}
enum NationalDexOrder FireOpalRosterNationalAt(u32 index)
{
    return SpeciesToNationalPokedexNum(FireOpalRosterSpeciesAt(index));
}
u32 FireOpalRosterIndexFromNational(enum NationalDexOrder nationalNum)
{
    if (nationalNum != NATIONAL_DEX_NONE)
        for (u32 i = 1; i <= ARRAY_COUNT(sFireOpalRoster); i++)
            if (FireOpalRosterNationalAt(i) == nationalNum)
                return i;
    return 0;
}
enum Species FireOpalRosterSpeciesFromNational(enum NationalDexOrder nationalNum)
{
    return FireOpalRosterSpeciesAt(FireOpalRosterIndexFromNational(nationalNum));
}
