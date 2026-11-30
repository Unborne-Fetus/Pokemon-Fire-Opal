FireOpalRoute209_MapScripts::
	.byte 0

FireOpalRoute209_LocalGuide::
	msgbox FireOpalRoute209_LocalGuide_Text, MSGBOX_NPC
	end

FireOpalRoute209_LocalGuide_Text:
	.string "This is a quiet coastal side\ntrail. Return east to Pueblo\lCandela.$"

FireOpalRoute209_TrainerNico::
	trainerbattle_single TRAINER_FIRE_OPAL_ROUTE209, FireOpalRoute209_TrainerNico_Intro, FireOpalRoute209_TrainerNico_Defeat
	msgbox FireOpalRoute209_TrainerNico_After, MSGBOX_AUTOCLOSE
	end

FireOpalRoute209_TrainerNico_Intro:
	.string "The tide brought me a new\nfriend!$"

FireOpalRoute209_TrainerNico_Defeat:
	.string "What a catch!$"

FireOpalRoute209_TrainerNico_After:
	.string "This is a quiet side trail\nnear Candela.$"

FireOpalRoute209_DirectionSign::
	msgbox FireOpalRoute209_DirectionSign_Text, MSGBOX_SIGN
	end

FireOpalRoute209_DirectionSign_Text:
	.string "Route 209\nEast: Pueblo Candela$"

FireOpalRoute209_Explorer::
	trainerbattle_single TRAINER_FIRE_OPAL_ROUTE209_EXPLORER, FireOpalRoute209_Explorer_Intro, FireOpalRoute209_Explorer_Defeat
	msgbox FireOpalRoute209_Explorer_After, MSGBOX_AUTOCLOSE
	end

FireOpalRoute209_Explorer_Intro:
	.string "I came to watch the waves.\nWould you like to battle?$"

FireOpalRoute209_Explorer_Defeat:
	.string "That was a great match!$"

FireOpalRoute209_Explorer_After:
	.string "The beach west of the cove\nsign is a good place to look\lfor washed-up treasures.$"

FireOpalRoute209_Landmark::
	msgbox FireOpalRoute209_Landmark_Text, MSGBOX_SIGN
	end

FireOpalRoute209_Landmark_Text:
	.string "Candela Cove\nA sheltered beach lies\lbeyond the dunes.$"
