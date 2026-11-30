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
	msgbox FireOpalRoute208_Landmark_Text, MSGBOX_SIGN
	end

FireOpalRoute208_Landmark_Text:
	.string "Obsidian Pass\nGlossy obsidian veins here\lhint at the volcanic past.$"
