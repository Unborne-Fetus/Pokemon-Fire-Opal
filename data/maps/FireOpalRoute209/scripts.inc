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
