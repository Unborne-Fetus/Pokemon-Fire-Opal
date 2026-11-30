FireOpalRoute205_MapScripts::
	.byte 0

FireOpalRoute205_LocalGuide::
	msgbox FireOpalRoute205_LocalGuide_Text, MSGBOX_NPC
	end

FireOpalRoute205_LocalGuide_Text:
	.string "Cantera is west. Bahia\nDorada is east. The road\ldescends toward the ocean.$"

FireOpalRoute205_TrainerRaul::
	trainerbattle_single TRAINER_FIRE_OPAL_ROUTE205, FireOpalRoute205_TrainerRaul_Intro, FireOpalRoute205_TrainerRaul_Defeat
	msgbox FireOpalRoute205_TrainerRaul_After, MSGBOX_AUTOCLOSE
	end

FireOpalRoute205_TrainerRaul_Intro:
	.string "A good match needs balance and\ntechnique.$"

FireOpalRoute205_TrainerRaul_Defeat:
	.string "Your technique was excellent!$"

FireOpalRoute205_TrainerRaul_After:
	.string "The coast is east of here.$"

FireOpalRoute205_DirectionSign::
	msgbox FireOpalRoute205_DirectionSign_Text, MSGBOX_SIGN
	end

FireOpalRoute205_DirectionSign_Text:
	.string "Route 205\nWest: Ciudad Cantera\lEast: Bahia Dorada$"
