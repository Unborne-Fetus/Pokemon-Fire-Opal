FireOpalRoute203_MapScripts::
	.byte 0

FireOpalRoute203_LocalGuide::
	msgbox FireOpalRoute203_LocalGuide_Text, MSGBOX_NPC
	end

FireOpalRoute203_LocalGuide_Text:
	.string "Nival is north. Neblina is\nsouth. The mountain trails\lhave sheltered resting\lplaces.$"

FireOpalRoute203_TrainerDario::
	trainerbattle_single TRAINER_FIRE_OPAL_ROUTE203, FireOpalRoute203_TrainerDario_Intro, FireOpalRoute203_TrainerDario_Defeat
	msgbox FireOpalRoute203_TrainerDario_After, MSGBOX_AUTOCLOSE
	end

FireOpalRoute203_TrainerDario_Intro:
	.string "The mountains teach patience.\nAre you ready?$"

FireOpalRoute203_TrainerDario_Defeat:
	.string "You climbed right past us!$"

FireOpalRoute203_TrainerDario_After:
	.string "The cold trails have some\nunusual Pokemon.$"

FireOpalRoute203_DirectionSign::
	msgbox FireOpalRoute203_DirectionSign_Text, MSGBOX_SIGN
	end

FireOpalRoute203_DirectionSign_Text:
	.string "Route 203\nNorth: Sierra Nival\lSouth: Ciudad Neblina$"

FireOpalRoute203_Explorer::
	trainerbattle_single TRAINER_FIRE_OPAL_ROUTE203_EXPLORER, FireOpalRoute203_Explorer_Intro, FireOpalRoute203_Explorer_Defeat
	msgbox FireOpalRoute203_Explorer_After, MSGBOX_AUTOCLOSE
	end

FireOpalRoute203_Explorer_Intro:
	.string "We came to see the peaks.\nHow about a warm-up battle?$"

FireOpalRoute203_Explorer_Defeat:
	.string "That was a great match!$"

FireOpalRoute203_Explorer_After:
	.string "The rocks east of the overlook\nshelter things from the snow.\lLook beside the grass.$"

FireOpalRoute203_Landmark::
	msgbox FireOpalRoute203_Landmark_Text, MSGBOX_SIGN
	end

FireOpalRoute203_Landmark_Text:
	.string "Nival Overlook\nThe sheltered trail offers\la view of the highlands.$"
