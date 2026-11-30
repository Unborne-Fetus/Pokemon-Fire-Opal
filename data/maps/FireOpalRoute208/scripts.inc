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
