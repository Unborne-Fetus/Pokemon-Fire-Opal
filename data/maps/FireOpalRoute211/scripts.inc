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
