FireOpalRoute202_MapScripts::
	.byte 0

FireOpalRoute202_LocalGuide::
	msgbox FireOpalRoute202_LocalGuide_Text, MSGBOX_NPC
	end

FireOpalRoute202_LocalGuide_Text:
	.string "Espiga is west. Sierra Nival\nis east. The land climbs as\lyou approach the mountains.$"

FireOpalRoute202_TrainerLucia::
	trainerbattle_single TRAINER_FIRE_OPAL_ROUTE202, FireOpalRoute202_TrainerLucia_Intro, FireOpalRoute202_TrainerLucia_Defeat
	msgbox FireOpalRoute202_TrainerLucia_After, MSGBOX_AUTOCLOSE
	end

FireOpalRoute202_TrainerLucia_Intro:
	.string "My Pokemon help tend our\norchard. Battle us!$"

FireOpalRoute202_TrainerLucia_Defeat:
	.string "That was a fine harvest!$"

FireOpalRoute202_TrainerLucia_After:
	.string "The highland road leads to\nSierra Nival.$"

FireOpalRoute202_DirectionSign::
	msgbox FireOpalRoute202_DirectionSign_Text, MSGBOX_SIGN
	end

FireOpalRoute202_DirectionSign_Text:
	.string "Route 202\nWest: Ciudad Espiga\lEast: Sierra Nival$"

FireOpalRoute202_Explorer::
	trainerbattle_single TRAINER_FIRE_OPAL_ROUTE202_EXPLORER, FireOpalRoute202_Explorer_Intro, FireOpalRoute202_Explorer_Defeat
	msgbox FireOpalRoute202_Explorer_After, MSGBOX_AUTOCLOSE
	end

FireOpalRoute202_Explorer_Intro:
	.string "My partners help on the farm.\nThey have plenty of energy!$"

FireOpalRoute202_Explorer_Defeat:
	.string "That was a great match!$"

FireOpalRoute202_Explorer_After:
	.string "Look between the orchard rows\nnorth of the landmark. I saw\la fallen berry there.$"

FireOpalRoute202_Landmark::
	msgbox FireOpalRoute202_Landmark_Text, MSGBOX_SIGN
	end

FireOpalRoute202_Landmark_Text:
	.string "Orchard Lane\nThe fields supply Espiga\lwith food and berries.$"
