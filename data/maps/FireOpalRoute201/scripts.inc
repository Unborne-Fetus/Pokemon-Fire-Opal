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

FireOpalRoute201_Explorer::
	trainerbattle_single TRAINER_FIRE_OPAL_ROUTE201_EXPLORER, FireOpalRoute201_Explorer_Intro, FireOpalRoute201_Explorer_Defeat
	msgbox FireOpalRoute201_Explorer_After, MSGBOX_AUTOCLOSE
	end

FireOpalRoute201_Explorer_Intro:
	.string "I camp beside the canyon.\nCare for a friendly match?$"

FireOpalRoute201_Explorer_Defeat:
	.string "That was a great match!$"

FireOpalRoute201_Explorer_After:
	.string "Wind exposes interesting sand\nby the rocks northeast of\lCactus Bend.$"

FireOpalRoute201_Landmark::
	msgbox FireOpalRoute201_Landmark_Text, MSGBOX_SIGN
	end

FireOpalRoute201_Landmark_Text:
	.string "Cactus Bend\nThe shaded bend shelters\lPokemon from the midday sun.$"
