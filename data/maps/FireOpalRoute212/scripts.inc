FireOpalRoute212_MapScripts::
	.byte 0

FireOpalRoute212_LocalGuide::
	msgbox FireOpalRoute212_LocalGuide_Text, MSGBOX_NPC
	end

FireOpalRoute212_LocalGuide_Text:
	.string "This is a volcanic foothill\ndetour. Return south to\lObsidia.$"

FireOpalRoute212_TrainerCesar::
	trainerbattle_single TRAINER_FIRE_OPAL_ROUTE212, FireOpalRoute212_TrainerCesar_Intro, FireOpalRoute212_TrainerCesar_Defeat
	msgbox FireOpalRoute212_TrainerCesar_After, MSGBOX_AUTOCLOSE
	end

FireOpalRoute212_TrainerCesar_Intro:
	.string "The volcanic foothills are\nfull of surprises.$"

FireOpalRoute212_TrainerCesar_Defeat:
	.string "That was an eruption of skill!$"

FireOpalRoute212_TrainerCesar_After:
	.string "Head south to Obsidia for\nsupplies.$"

FireOpalRoute212_DirectionSign::
	msgbox FireOpalRoute212_DirectionSign_Text, MSGBOX_SIGN
	end

FireOpalRoute212_DirectionSign_Text:
	.string "Route 212\nSouth: Ciudad Obsidia$"

FireOpalRoute212_Explorer::
	trainerbattle_single TRAINER_FIRE_OPAL_ROUTE212_EXPLORER, FireOpalRoute212_Explorer_Intro, FireOpalRoute212_Explorer_Defeat
	msgbox FireOpalRoute212_Explorer_After, MSGBOX_AUTOCLOSE
	end

FireOpalRoute212_Explorer_Intro:
	.string "Volcanic stones fascinate me.\nMy team has adapted to them!$"

FireOpalRoute212_Explorer_Defeat:
	.string "That was a great match!$"

FireOpalRoute212_Explorer_After:
	.string "Check the rocks northwest of\nCinder Lookout. Heat can\lleave unusual stones.$"

FireOpalRoute212_Landmark::
	goto_if_unset FLAG_FIRE_OPAL_HOF_RECORDED, FireOpalRoute212_Landmark_Stock
	goto_if_set FLAG_FIRE_OPAL_VOLCANION_CAUGHT, FireOpalRoute212_Landmark_Stock
	lockall
	msgbox FireOpalRoute212_Landmark_Mythical_Intro, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FireOpalRoute212_Landmark_Mythical_End
	closemessage
	setwildbattle SPECIES_VOLCANION, 65
	special BattleSetup_StartLegendaryBattle
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_ne VAR_RESULT, B_OUTCOME_CAUGHT, FireOpalRoute212_Landmark_Mythical_End
	setflag FLAG_FIRE_OPAL_VOLCANION_CAUGHT
FireOpalRoute212_Landmark_Mythical_End:
	releaseall
	end

FireOpalRoute212_Landmark_Mythical_Intro:
	.string "Steam billows from the basin.\nVolcanion rises from the rocks!\lChallenge Volcanion?$"

FireOpalRoute212_Landmark_Stock:
	msgbox FireOpalRoute212_Landmark_Text, MSGBOX_SIGN
	end

FireOpalRoute212_Landmark_Text:
	.string "Cinder Lookout\nA glowing basin lies below.\lObsidia lies to the south.$"
