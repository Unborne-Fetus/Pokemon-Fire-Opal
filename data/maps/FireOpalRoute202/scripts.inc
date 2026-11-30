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
