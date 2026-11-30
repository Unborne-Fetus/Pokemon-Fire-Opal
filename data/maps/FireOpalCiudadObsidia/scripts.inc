FireOpalCiudadObsidia_MapScripts::
	.byte 0

FireOpalCiudadObsidia_LocalGuide::
	lock
	faceplayer
	goto_if_defeated TRAINER_FIRE_OPAL_GREEVIL, FireOpalCiudadObsidia_LocalGuide_Updated
	msgbox FireOpalCiudadObsidia_LocalGuide_Text, MSGBOX_DEFAULT
	goto FireOpalCiudadObsidia_LocalGuide_End

FireOpalCiudadObsidia_LocalGuide_Updated:
	msgbox FireOpalCiudadObsidia_LocalGuide_UpdatedText, MSGBOX_DEFAULT
FireOpalCiudadObsidia_LocalGuide_End:
	release
	end

FireOpalCiudadObsidia_LocalGuide_Text:
	.string "Our researchers found the\nsame energy readings in the\lCobriza shipment. Earn your\lfinal badge, then return to\lVigia for the ferry.$"

FireOpalCiudadObsidia_FieldMedic::
	lock
	faceplayer
	msgbox FireOpalCiudadObsidia_FieldMedic_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FireOpalCiudadObsidia_FieldMedic_End
	special HealPlayerParty
	msgbox FireOpalCiudadObsidia_FieldMedic_Done, MSGBOX_DEFAULT
FireOpalCiudadObsidia_FieldMedic_End:
	release
	end

FireOpalCiudadObsidia_FieldMedic_Ask:
	.string "The Pokemon Center is open.\nNeed a quick field heal\lbefore heading there?$"

FireOpalCiudadObsidia_FieldMedic_Done:
	.string "All your Pokemon are rested.\nTravel safely!$"

FireOpalCiudadObsidia_LocalGuide_UpdatedText:
	.string "The readings have\nstabilized. Route 212\lremains a good place to\lstudy the volcanic\lfoothills.$"

FireOpalCiudadObsidia_DirectionSign::
	msgbox FireOpalCiudadObsidia_DirectionSign_Text, MSGBOX_SIGN
	end

FireOpalCiudadObsidia_DirectionSign_Text:
	.string "Ciudad Obsidia\nSouth: Route 208\lNorth: Route 212$"
