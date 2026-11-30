FireOpalRoute204_MapScripts::
	.byte 0

FireOpalRoute204_LocalGuide::
	msgbox FireOpalRoute204_LocalGuide_Text, MSGBOX_NPC
	end

FireOpalRoute204_LocalGuide_Text:
	.string "Neblina is north. Cantera is\nsouth. Look for the\lflowering gardens along the\ltrail.$"

FireOpalRoute204_TrainerInes::
	trainerbattle_single TRAINER_FIRE_OPAL_ROUTE204, FireOpalRoute204_TrainerInes_Intro, FireOpalRoute204_TrainerInes_Defeat
	msgbox FireOpalRoute204_TrainerInes_After, MSGBOX_AUTOCLOSE
	end

FireOpalRoute204_TrainerInes_Intro:
	.string "The mist makes a lovely\ntraining spot.$"

FireOpalRoute204_TrainerInes_Defeat:
	.string "You found your way through!$"

FireOpalRoute204_TrainerInes_After:
	.string "Cantera is just south of these\ngardens.$"

FireOpalRoute204_DirectionSign::
	msgbox FireOpalRoute204_DirectionSign_Text, MSGBOX_SIGN
	end

FireOpalRoute204_DirectionSign_Text:
	.string "Route 204\nNorth: Ciudad Neblina\lSouth: Ciudad Cantera$"

FireOpalRoute204_Explorer::
	trainerbattle_single TRAINER_FIRE_OPAL_ROUTE204_EXPLORER, FireOpalRoute204_Explorer_Intro, FireOpalRoute204_Explorer_Defeat
	msgbox FireOpalRoute204_Explorer_After, MSGBOX_AUTOCLOSE
	end

FireOpalRoute204_Explorer_Intro:
	.string "I watch the forest insects.\nLet me show you my partners!$"

FireOpalRoute204_Explorer_Defeat:
	.string "That was a great match!$"

FireOpalRoute204_Explorer_After:
	.string "Mushrooms thrive in the shade\nsouth of Mistwood Clearing.\lLook near the trees.$"

FireOpalRoute204_Landmark::
	msgbox FireOpalRoute204_Landmark_Text, MSGBOX_SIGN
	end

FireOpalRoute204_Landmark_Text:
	.string "Mistwood Clearing\nWildflowers grow here\lbeneath the forest canopy.$"
