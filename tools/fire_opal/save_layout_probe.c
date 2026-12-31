#include "global.h"
#define SIZE(T,N) char N[sizeof(struct T)]
#define OFFSET(T,F,N) char N[1+__builtin_offsetof(struct T,F)]
SIZE(SaveBlock1,size_sb1);SIZE(SaveBlock2,size_sb2);SIZE(SaveBlock3,size_sb3);SIZE(Pokedex,size_pokedex);
OFFSET(SaveBlock1,dexSeen,offset_seen);OFFSET(SaveBlock1,dexCaught,offset_caught);
OFFSET(SaveBlock1,trainerHillTimes,offset_trainer_hill);OFFSET(SaveBlock2,pokedex,offset_pokedex);
OFFSET(Pokedex,filler,offset_retired_dex);OFFSET(SaveBlock2,playerTrainerId,offset_trainer_id);
char official_dex_flags[NUM_DEX_FLAG_BYTES];

OFFSET(SaveBlock1,filler1,offset_extra_retired_dex);
