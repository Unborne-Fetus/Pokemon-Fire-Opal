FireOpalBahiaDorada_MapScripts::
	.byte 0

FireOpalBahiaDorada_LocalGuide::
	msgbox FireOpalBahiaDorada_LocalGuide_Text, MSGBOX_NPC
	end

FireOpalBahiaDorada_LocalGuide_Text:
	.string "The bay is beautiful at\nsunset. Follow Route 206\least to the windy pass.$"

FireOpalBahiaDorada_FieldMedic::
	lock
	faceplayer
	msgbox FireOpalBahiaDorada_FieldMedic_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FireOpalBahiaDorada_FieldMedic_End
	special HealPlayerParty
	msgbox FireOpalBahiaDorada_FieldMedic_Done, MSGBOX_DEFAULT
FireOpalBahiaDorada_FieldMedic_End:
	release
	end

FireOpalBahiaDorada_FieldMedic_Ask:
	.string "The Pokemon Center is open.\nNeed a quick field heal\lbefore heading there?$"

FireOpalBahiaDorada_FieldMedic_Done:
	.string "All your Pokemon are rested.\nTravel safely!$"

FireOpalBahiaDorada_DirectionSign::
	msgbox FireOpalBahiaDorada_DirectionSign_Text, MSGBOX_SIGN
	end

FireOpalBahiaDorada_DirectionSign_Text:
	.string "Bahia Dorada\nWest: Route 205\lEast: Route 206$"
