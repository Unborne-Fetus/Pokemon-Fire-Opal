FireOpalRoute208_MapScripts::
	.byte 0

FireOpalRoute208_LocalGuide::
	msgbox FireOpalRoute208_LocalGuide_Text, MSGBOX_NPC
	end

FireOpalRoute208_LocalGuide_Text:
	.string "Puerto Vigia is east. Ciudad\nObsidia is north. The\lvolcanic plateau lies ahead.$"

FireOpalRoute208_TrainerBruno::
	trainerbattle_single TRAINER_FIRE_OPAL_ROUTE208, FireOpalRoute208_TrainerBruno_Intro, FireOpalRoute208_TrainerBruno_Defeat
	msgbox FireOpalRoute208_TrainerBruno_After, MSGBOX_AUTOCLOSE
	end

FireOpalRoute208_TrainerBruno_Intro:
	.string "The volcanic rock here hides\nancient secrets.$"

FireOpalRoute208_TrainerBruno_Defeat:
	.string "My research needs more work!$"

FireOpalRoute208_TrainerBruno_After:
	.string "Obsidia is north of this\nplateau.$"

FireOpalRoute208_DirectionSign::
	msgbox FireOpalRoute208_DirectionSign_Text, MSGBOX_SIGN
	end

FireOpalRoute208_DirectionSign_Text:
	.string "Route 208\nEast: Puerto Vigia\lNorth: Ciudad Obsidia$"

FireOpalRoute208_Explorer::
	trainerbattle_single TRAINER_FIRE_OPAL_ROUTE208_EXPLORER, FireOpalRoute208_Explorer_Intro, FireOpalRoute208_Explorer_Defeat
	msgbox FireOpalRoute208_Explorer_After, MSGBOX_AUTOCLOSE
	end

FireOpalRoute208_Explorer_Intro:
	.string "I collect unusual stones.\nMy team likes this terrain!$"

FireOpalRoute208_Explorer_Defeat:
	.string "That was a great match!$"

FireOpalRoute208_Explorer_After:
	.string "Look southwest of the pass\nsign, beside the dark rock.\lRed fragments turn up there.$"

FireOpalRoute208_Landmark::
    goto_if_unset FLAG_FIRE_OPAL_HOF_RECORDED, FireOpalRoute208_Landmark_Stock
    setvar VAR_0x8004, SPECIES_FO_TESTER
    specialvar VAR_RESULT, FireOpalLegendaryCaught
    goto_if_eq VAR_RESULT, TRUE, FireOpalRoute208_Landmark_Stock
    lockall
    msgbox FireOpalRoute208_Landmark_Legendary_Intro, MSGBOX_YESNO
    goto_if_eq VAR_RESULT, NO, FireOpalRoute208_Landmark_Legendary_End
    closemessage
    setwildbattle SPECIES_FO_TESTER, 65
    special BattleSetup_StartLegendaryBattle
    specialvar VAR_RESULT, GetBattleOutcome
    goto_if_ne VAR_RESULT, B_OUTCOME_CAUGHT, FireOpalRoute208_Landmark_Legendary_End
    setvar VAR_0x8004, SPECIES_FO_TESTER
    special FireOpalLegendaryRecordCaught
FireOpalRoute208_Landmark_Legendary_End:
    releaseall
    end

FireOpalRoute208_Landmark_Legendary_Intro:
    .string "A shadow rises from the pass.\nUmbrarro awaits.\lChallenge Umbrarro?$"

FireOpalRoute208_Landmark_Stock:
    msgbox FireOpalRoute208_Landmark_Text, MSGBOX_SIGN
    end

FireOpalRoute208_Landmark_Text:
	.string "Obsidian Pass\nGlossy obsidian veins here\lhint at the volcanic past.$"
