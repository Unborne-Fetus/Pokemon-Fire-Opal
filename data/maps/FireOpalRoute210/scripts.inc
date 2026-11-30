FireOpalRoute210_MapScripts::
	.byte 0

FireOpalRoute210_LocalGuide::
	msgbox FireOpalRoute210_LocalGuide_Text, MSGBOX_NPC
	end

FireOpalRoute210_LocalGuide_Text:
	.string "This highland trail ends\nhere. Return south to Sierra\lNival when you are ready.$"

FireOpalRoute210_TrainerPablo::
	trainerbattle_single TRAINER_FIRE_OPAL_ROUTE210, FireOpalRoute210_TrainerPablo_Intro, FireOpalRoute210_TrainerPablo_Defeat
	msgbox FireOpalRoute210_TrainerPablo_After, MSGBOX_AUTOCLOSE
	end

FireOpalRoute210_TrainerPablo_Intro:
	.string "The best views are earned one\nstep at a time.$"

FireOpalRoute210_TrainerPablo_Defeat:
	.string "You earned that view!$"

FireOpalRoute210_TrainerPablo_After:
	.string "Return south to Nival when you\nare done.$"

FireOpalRoute210_DirectionSign::
	msgbox FireOpalRoute210_DirectionSign_Text, MSGBOX_SIGN
	end

FireOpalRoute210_DirectionSign_Text:
	.string "Route 210\nSouth: Sierra Nival$"

FireOpalRoute210_Explorer::
	trainerbattle_single TRAINER_FIRE_OPAL_ROUTE210_EXPLORER, FireOpalRoute210_Explorer_Intro, FireOpalRoute210_Explorer_Defeat
	msgbox FireOpalRoute210_Explorer_After, MSGBOX_AUTOCLOSE
	end

FireOpalRoute210_Explorer_Intro:
	.string "The air is cooler up here.\nMy team is used to it!$"

FireOpalRoute210_Explorer_Defeat:
	.string "That was a great match!$"

FireOpalRoute210_Explorer_After:
	.string "Cold winds scour the rocks\nnorth of the lookout. Look\lwhere the snow meets stone.$"

FireOpalRoute210_Landmark::
	msgbox FireOpalRoute210_Landmark_Text, MSGBOX_SIGN
	end

FireOpalRoute210_Landmark_Text:
	.string "Highland Lookout\nThis quiet path ends here.\lSierra Nival lies south.$"
