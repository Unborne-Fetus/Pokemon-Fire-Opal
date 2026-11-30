FireOpalPasoVentoso_MapScripts::
	.byte 0

FireOpalPasoVentoso_LocalGuide::
	msgbox FireOpalPasoVentoso_LocalGuide_Text, MSGBOX_NPC
	end

FireOpalPasoVentoso_LocalGuide_Text:
	.string "Cargo ships have been\npassing at night. I saw one\lheading north to Estela.$"

FireOpalPasoVentoso_FieldMedic::
	lock
	faceplayer
	msgbox FireOpalPasoVentoso_FieldMedic_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FireOpalPasoVentoso_FieldMedic_End
	special HealPlayerParty
	msgbox FireOpalPasoVentoso_FieldMedic_Done, MSGBOX_DEFAULT
FireOpalPasoVentoso_FieldMedic_End:
	release
	end

FireOpalPasoVentoso_FieldMedic_Ask:
	.string "The Pokemon Center is open.\nNeed a quick field heal\lbefore heading there?$"

FireOpalPasoVentoso_FieldMedic_Done:
	.string "All your Pokemon are rested.\nTravel safely!$"
