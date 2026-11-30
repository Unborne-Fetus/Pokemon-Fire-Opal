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
