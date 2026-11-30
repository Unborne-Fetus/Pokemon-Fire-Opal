FireOpalRoute211_MapScripts::
	.byte 0

FireOpalRoute211_LocalGuide::
	msgbox FireOpalRoute211_LocalGuide_Text, MSGBOX_NPC
	end

FireOpalRoute211_LocalGuide_Text:
	.string "The forest trail is a\ndetour. Puerto Estela is\lwest.$"

FireOpalRoute211_TrainerSofia::
	trainerbattle_single TRAINER_FIRE_OPAL_ROUTE211, FireOpalRoute211_TrainerSofia_Intro, FireOpalRoute211_TrainerSofia_Defeat
	msgbox FireOpalRoute211_TrainerSofia_After, MSGBOX_AUTOCLOSE
	end

FireOpalRoute211_TrainerSofia_Intro:
	.string "Can you keep up with my forest\nfriends?$"

FireOpalRoute211_TrainerSofia_Defeat:
	.string "You have quite a rhythm!$"

FireOpalRoute211_TrainerSofia_After:
	.string "Estela lies west. Be careful\nnear the harbor.$"

FireOpalRoute211_DirectionSign::
	msgbox FireOpalRoute211_DirectionSign_Text, MSGBOX_SIGN
	end

FireOpalRoute211_DirectionSign_Text:
	.string "Route 211\nWest: Puerto Estela$"

FireOpalRoute211_Explorer::
	trainerbattle_single TRAINER_FIRE_OPAL_ROUTE211_EXPLORER, FireOpalRoute211_Explorer_Intro, FireOpalRoute211_Explorer_Defeat
	msgbox FireOpalRoute211_Explorer_After, MSGBOX_AUTOCLOSE
	end

FireOpalRoute211_Explorer_Intro:
	.string "I look for unusual plants.\nMy team can teach you a lot!$"

FireOpalRoute211_Explorer_Defeat:
	.string "That was a great match!$"

FireOpalRoute211_Explorer_After:
	.string "The old trees north of the\nwoodland sign hide surprises\lamong their roots.$"

FireOpalRoute211_Landmark::
	msgbox FireOpalRoute211_Landmark_Text, MSGBOX_SIGN
	end

FireOpalRoute211_Landmark_Text:
	.string "Estela Woodland\nThe old woodland trail\lends in a secluded clearing.$"
