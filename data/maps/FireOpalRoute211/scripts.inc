FireOpalRoute211_MapScripts::
	.byte 0

FireOpalRoute211_LocalGuide::
	msgbox FireOpalRoute211_LocalGuide_Text, MSGBOX_NPC
	end

FireOpalRoute211_LocalGuide_Text:
	.string "The forest trail is a\ndetour. Puerto Estela is\lwest.$"

FireOpalRoute211_TrainerSofia::
	trainerbattle_single TRAINER_FIRE_OPAL_ROUTE211, FireOpalRoute211_TrainerSofia_Intro, FireOpalRoute211_TrainerSofia_Defeat
	msgbox FireOpalRoute211_TrainerSofia_After, MSGBOX_AUTOCLOSE
	end

FireOpalRoute211_TrainerSofia_Intro:
	.string "Can you keep up with my forest\nfriends?$"

FireOpalRoute211_TrainerSofia_Defeat:
	.string "You have quite a rhythm!$"

FireOpalRoute211_TrainerSofia_After:
	.string "Estela lies west. Be careful\nnear the harbor.$"

FireOpalRoute211_DirectionSign::
	msgbox FireOpalRoute211_DirectionSign_Text, MSGBOX_SIGN
	end

FireOpalRoute211_DirectionSign_Text:
	.string "Route 211\nWest: Puerto Estela$"

FireOpalRoute211_Explorer::
	trainerbattle_single TRAINER_FIRE_OPAL_ROUTE211_EXPLORER, FireOpalRoute211_Explorer_Intro, FireOpalRoute211_Explorer_Defeat
	msgbox FireOpalRoute211_Explorer_After, MSGBOX_AUTOCLOSE
	end

FireOpalRoute211_Explorer_Intro:
	.string "I look for unusual plants.\nMy team can teach you a lot!$"

FireOpalRoute211_Explorer_Defeat:
	.string "That was a great match!$"

FireOpalRoute211_Explorer_After:
	.string "The old trees north of the\nwoodland sign hide surprises\lamong their roots.$"

FireOpalRoute211_Landmark::
    goto_if_unset FLAG_FIRE_OPAL_HOF_RECORDED, FireOpalRoute211_Landmark_Stock
	setvar VAR_0x8004, SPECIES_FO_GUIDE
	specialvar VAR_RESULT, FireOpalLegendaryCaught
	goto_if_eq VAR_RESULT, FALSE, FireOpalRoute211_Landmark_TwinsMissing
	setvar VAR_0x8004, SPECIES_FO_TESTER
	specialvar VAR_RESULT, FireOpalLegendaryCaught
	goto_if_eq VAR_RESULT, FALSE, FireOpalRoute211_Landmark_TwinsMissing
    setvar VAR_0x8004, SPECIES_FO_ECLIPSE
    specialvar VAR_RESULT, FireOpalLegendaryCaught
    goto_if_eq VAR_RESULT, TRUE, FireOpalRoute211_Landmark_Stock
    lockall
    msgbox FireOpalRoute211_Landmark_Legendary_Intro, MSGBOX_YESNO
    goto_if_eq VAR_RESULT, NO, FireOpalRoute211_Landmark_Legendary_End
    closemessage
    setwildbattle SPECIES_FO_ECLIPSE, 70
    special BattleSetup_StartLegendaryBattle
    specialvar VAR_RESULT, GetBattleOutcome
    goto_if_ne VAR_RESULT, B_OUTCOME_CAUGHT, FireOpalRoute211_Landmark_Legendary_End
    setvar VAR_0x8004, SPECIES_FO_ECLIPSE
    special FireOpalLegendaryRecordCaught
FireOpalRoute211_Landmark_Legendary_End:
    releaseall
    end

FireOpalRoute211_Landmark_Legendary_Intro:
    .string "Two lights merge in the clearing.\nSolumbra awaits.\lChallenge Solumbra?$"

FireOpalRoute211_Landmark_TwinsMissing:
	msgbox FireOpalRoute211_Landmark_TwinsMissing_Text, MSGBOX_SIGN
	end

FireOpalRoute211_Landmark_TwinsMissing_Text:
	.string "Two spirits must be known.\nReturn after meeting both.$"

FireOpalRoute211_Landmark_Stock:
    msgbox FireOpalRoute211_Landmark_Text, MSGBOX_SIGN
    end

FireOpalRoute211_Landmark_Text:
	.string "Estela Woodland\nThe old woodland trail\lends in a secluded clearing.$"
