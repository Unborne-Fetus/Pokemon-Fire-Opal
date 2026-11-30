FireOpalPasoVentoso_MapScripts::
	.byte 0

FireOpalPasoVentoso_LocalGuide::
	lock
	faceplayer
	goto_if_defeated TRAINER_FIRE_OPAL_GREEVIL, FireOpalPasoVentoso_LocalGuide_Updated
	msgbox FireOpalPasoVentoso_LocalGuide_Text, MSGBOX_DEFAULT
	goto FireOpalPasoVentoso_LocalGuide_End

FireOpalPasoVentoso_LocalGuide_Updated:
	msgbox FireOpalPasoVentoso_LocalGuide_UpdatedText, MSGBOX_DEFAULT
FireOpalPasoVentoso_LocalGuide_End:
	release
	end

FireOpalPasoVentoso_LocalGuide_Text:
	.string "Jessie left a message:\nfollow the cargo ship to\lEstela. The harbor is north,\lbeyond Route 207.$"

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

FireOpalPasoVentoso_LocalGuide_UpdatedText:
	.string "The cargo routes are open\nagain. Estela is north on\lRoute 207.$"
