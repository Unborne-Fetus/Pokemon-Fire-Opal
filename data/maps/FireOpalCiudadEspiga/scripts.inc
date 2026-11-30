FireOpalCiudadEspiga_MapScripts::
	.byte 0

FireOpalCiudadEspiga_Ferry0::
	lock
	faceplayer
	msgbox FireOpalCiudadEspiga_Ferry0_Text, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FireOpalCiudadEspiga_Ferry0_Cancel
	closemessage
	warp MAP_FIRE_OPAL_OASIS_LUCERO, 21, 18
	waitstate
	release
	end

FireOpalCiudadEspiga_Ferry0_Cancel:
	release
	end

FireOpalCiudadEspiga_Ferry0_Text:
	.string "Sail to Oasis Lucero?$"

FireOpalCiudadEspiga_LocalGuide::
	msgbox FireOpalCiudadEspiga_LocalGuide_Text, MSGBOX_NPC
	end

FireOpalCiudadEspiga_LocalGuide_Text:
	.string "These fields feed the whole\ncoast. Head east on Route\l202 toward Sierra Nival.$"

FireOpalCiudadEspiga_FieldMedic::
	lock
	faceplayer
	msgbox FireOpalCiudadEspiga_FieldMedic_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FireOpalCiudadEspiga_FieldMedic_End
	special HealPlayerParty
	msgbox FireOpalCiudadEspiga_FieldMedic_Done, MSGBOX_DEFAULT
FireOpalCiudadEspiga_FieldMedic_End:
	release
	end

FireOpalCiudadEspiga_FieldMedic_Ask:
	.string "The Pokemon Center is open.\nNeed a quick field heal\lbefore heading there?$"

FireOpalCiudadEspiga_FieldMedic_Done:
	.string "All your Pokemon are rested.\nTravel safely!$"

FireOpalCiudadEspiga_DirectionSign::
	msgbox FireOpalCiudadEspiga_DirectionSign_Text, MSGBOX_SIGN
	end

FireOpalCiudadEspiga_DirectionSign_Text:
	.string "Ciudad Espiga\nEast: Route 202\lFerry: Oasis Lucero$"
