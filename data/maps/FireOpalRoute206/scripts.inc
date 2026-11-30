FireOpalRoute206_MapScripts::
	.byte 0

FireOpalRoute206_LocalGuide::
	msgbox FireOpalRoute206_LocalGuide_Text, MSGBOX_NPC
	end

FireOpalRoute206_LocalGuide_Text:
	.string "Bahia Dorada is west. Paso\nVentoso is east. The winds\lgrow stronger near the pass.$"

FireOpalRoute206_TrainerElena::
	trainerbattle_single TRAINER_FIRE_OPAL_ROUTE206, FireOpalRoute206_TrainerElena_Intro, FireOpalRoute206_TrainerElena_Defeat
	msgbox FireOpalRoute206_TrainerElena_After, MSGBOX_AUTOCLOSE
	end

FireOpalRoute206_TrainerElena_Intro:
	.string "I train with the rhythm of the\nwaves.$"

FireOpalRoute206_TrainerElena_Defeat:
	.string "You broke our rhythm!$"

FireOpalRoute206_TrainerElena_After:
	.string "The winds grow strong near\nPaso Ventoso.$"

FireOpalRoute206_DirectionSign::
	msgbox FireOpalRoute206_DirectionSign_Text, MSGBOX_SIGN
	end

FireOpalRoute206_DirectionSign_Text:
	.string "Route 206\nWest: Bahia Dorada\lEast: Paso Ventoso$"

FireOpalRoute206_Explorer::
	trainerbattle_single TRAINER_FIRE_OPAL_ROUTE206_EXPLORER, FireOpalRoute206_Explorer_Intro, FireOpalRoute206_Explorer_Defeat
	msgbox FireOpalRoute206_Explorer_After, MSGBOX_AUTOCLOSE
	end

FireOpalRoute206_Explorer_Intro:
	.string "The sea is calm today.\nTime for a battle on land!$"

FireOpalRoute206_Explorer_Defeat:
	.string "That was a great match!$"

FireOpalRoute206_Explorer_After:
	.string "The tide leaves little gifts\nalong the shore southwest of\lthe Golden Dunes sign.$"

FireOpalRoute206_Landmark::
	msgbox FireOpalRoute206_Landmark_Text, MSGBOX_SIGN
	end

FireOpalRoute206_Landmark_Text:
	.string "Golden Dunes\nThe grass behind the beach\lhelps hold the dunes in place.$"
