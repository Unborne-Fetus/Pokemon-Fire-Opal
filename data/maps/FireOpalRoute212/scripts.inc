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
