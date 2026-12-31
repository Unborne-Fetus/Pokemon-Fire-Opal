FireOpalRoute207_MapScripts::
	.byte 0

FireOpalRoute207_LocalGuide::
	msgbox FireOpalRoute207_LocalGuide_Text, MSGBOX_NPC
	end

FireOpalRoute207_LocalGuide_Text:
	.string "Ventoso is south. Puerto\nEstela is north. Sailors\lhave reported strange cargo\lat the port.$"

FireOpalRoute207_TrainerTomas::
	trainerbattle_single TRAINER_FIRE_OPAL_ROUTE207, FireOpalRoute207_TrainerTomas_Intro, FireOpalRoute207_TrainerTomas_Defeat
	msgbox FireOpalRoute207_TrainerTomas_After, MSGBOX_AUTOCLOSE
	end

FireOpalRoute207_TrainerTomas_Intro:
	.string "My forest team knows every\nturn in this trail.$"

FireOpalRoute207_TrainerTomas_Defeat:
	.string "You knew the trail better!$"

FireOpalRoute207_TrainerTomas_After:
	.string "I saw strange cargo heading to\nEstela.$"

FireOpalRoute207_DirectionSign::
	msgbox FireOpalRoute207_DirectionSign_Text, MSGBOX_SIGN
	end

FireOpalRoute207_DirectionSign_Text:
	.string "Route 207\nSouth: Paso Ventoso\lNorth: Puerto Estela$"

FireOpalRoute207_Explorer::
	trainerbattle_single TRAINER_FIRE_OPAL_ROUTE207_EXPLORER, FireOpalRoute207_Explorer_Intro, FireOpalRoute207_Explorer_Defeat
	msgbox FireOpalRoute207_Explorer_After, MSGBOX_AUTOCLOSE
	end

FireOpalRoute207_Explorer_Intro:
	.string "My partners love the woods.\nCan you match their speed?$"

FireOpalRoute207_Explorer_Defeat:
	.string "That was a great match!$"

FireOpalRoute207_Explorer_After:
	.string "Check the roots northwest of\nWindwood Grove. Mushrooms\lsometimes grow there.$"

FireOpalRoute207_Landmark::
    goto_if_unset FLAG_FIRE_OPAL_HOF_RECORDED, FireOpalRoute207_Landmark_Stock
    setvar VAR_0x8004, SPECIES_FO_GUIDE
    specialvar VAR_RESULT, FireOpalLegendaryCaught
    goto_if_eq VAR_RESULT, TRUE, FireOpalRoute207_Landmark_Stock
    lockall
    msgbox FireOpalRoute207_Landmark_Legendary_Intro, MSGBOX_YESNO
    goto_if_eq VAR_RESULT, NO, FireOpalRoute207_Landmark_Legendary_End
    closemessage
    setwildbattle SPECIES_FO_GUIDE, 65
    special BattleSetup_StartLegendaryBattle
    specialvar VAR_RESULT, GetBattleOutcome
    goto_if_ne VAR_RESULT, B_OUTCOME_CAUGHT, FireOpalRoute207_Landmark_Legendary_End
    setvar VAR_0x8004, SPECIES_FO_GUIDE
    special FireOpalLegendaryRecordCaught
FireOpalRoute207_Landmark_Legendary_End:
    releaseall
    end

FireOpalRoute207_Landmark_Legendary_Intro:
    .string "A gentle light appears beneath\nthe trees. Lumicharro awaits.\lChallenge Lumicharro?$"

FireOpalRoute207_Landmark_Stock:
    msgbox FireOpalRoute207_Landmark_Text, MSGBOX_SIGN
    end

FireOpalRoute207_Landmark_Text:
	.string "Windwood Grove\nTravelers rest here before\lcontinuing to Puerto Estela.$"
