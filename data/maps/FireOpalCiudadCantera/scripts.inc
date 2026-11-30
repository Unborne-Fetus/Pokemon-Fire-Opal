FireOpalCiudadCantera_MapScripts::
	.byte 0

FireOpalCiudadCantera_LocalGuide::
	lock
	faceplayer
	goto_if_defeated TRAINER_FIRE_OPAL_GREEVIL, FireOpalCiudadCantera_LocalGuide_Updated
	msgbox FireOpalCiudadCantera_LocalGuide_Text, MSGBOX_DEFAULT
	goto FireOpalCiudadCantera_LocalGuide_End

FireOpalCiudadCantera_LocalGuide_Updated:
	msgbox FireOpalCiudadCantera_LocalGuide_UpdatedText, MSGBOX_DEFAULT
FireOpalCiudadCantera_LocalGuide_End:
	release
	end

FireOpalCiudadCantera_LocalGuide_Text:
	.string "Our builders carve pink\nstone. A traveler from\lAverra was asking about\lequipment headed to the\lcoast. Follow Route 205\least.$"

FireOpalCiudadCantera_FieldMedic::
	lock
	faceplayer
	msgbox FireOpalCiudadCantera_FieldMedic_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FireOpalCiudadCantera_FieldMedic_End
	special HealPlayerParty
	msgbox FireOpalCiudadCantera_FieldMedic_Done, MSGBOX_DEFAULT
FireOpalCiudadCantera_FieldMedic_End:
	release
	end

FireOpalCiudadCantera_FieldMedic_Ask:
	.string "The Pokemon Center is open.\nNeed a quick field heal\lbefore heading there?$"

FireOpalCiudadCantera_FieldMedic_Done:
	.string "All your Pokemon are rested.\nTravel safely!$"

FireOpalCiudadCantera_LocalGuide_UpdatedText:
	.string "The artisans are preparing a\ncelebration for the island\lLeague. The coast is east on\lRoute 205.$"

FireOpalCiudadCantera_DirectionSign::
	msgbox FireOpalCiudadCantera_DirectionSign_Text, MSGBOX_SIGN
	end

FireOpalCiudadCantera_DirectionSign_Text:
	.string "Ciudad Cantera\nNorth: Route 204\lEast: Route 205$"
