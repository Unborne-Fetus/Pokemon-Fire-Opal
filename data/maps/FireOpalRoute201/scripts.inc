FireOpalRoute201_MapScripts::
	.byte 0

FireOpalRoute201_LocalGuide::
	msgbox FireOpalRoute201_LocalGuide_Text, MSGBOX_NPC
	end

FireOpalRoute201_LocalGuide_Text:
	.string "Candela lies south. Lucero\nis north. Follow the trail\laround the cactus beds.$"

FireOpalRoute201_TrainerMateo::
	trainerbattle_single TRAINER_FIRE_OPAL_ROUTE201, FireOpalRoute201_TrainerMateo_Intro, FireOpalRoute201_TrainerMateo_Defeat
	msgbox FireOpalRoute201_TrainerMateo_After, MSGBOX_AUTOCLOSE
	end

FireOpalRoute201_TrainerMateo_Intro:
	.string "The desert trail is my\ntraining ground!$"

FireOpalRoute201_TrainerMateo_Defeat:
	.string "Your team handled the heat!$"

FireOpalRoute201_TrainerMateo_After:
	.string "Grass patches are a good place\nto catch a new partner.$"

FireOpalRoute201_DirectionSign::
	msgbox FireOpalRoute201_DirectionSign_Text, MSGBOX_SIGN
	end

FireOpalRoute201_DirectionSign_Text:
	.string "Route 201\nSouth: Pueblo Candela\lNorth: Oasis Lucero$"
