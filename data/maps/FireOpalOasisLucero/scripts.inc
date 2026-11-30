FireOpalOasisLucero_MapScripts::
	.byte 0

FireOpalOasisLucero_Ferry0::
	lock
	faceplayer
	msgbox FireOpalOasisLucero_Ferry0_Text, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FireOpalOasisLucero_Ferry0_Cancel
	closemessage
	warp MAP_FIRE_OPAL_CIUDAD_ESPIGA, 23, 18
	waitstate
	release
	end

FireOpalOasisLucero_Ferry0_Cancel:
	release
	end

FireOpalOasisLucero_Ferry0_Text:
	.string "Sail to Ciudad Espiga?$"

FireOpalOasisLucero_LocalGuide::
	msgbox FireOpalOasisLucero_LocalGuide_Text, MSGBOX_NPC
	end

FireOpalOasisLucero_LocalGuide_Text:
	.string "Our oasis shelters Maractus.\nThe ferry here crosses to\lCiudad Espiga on the\lmainland.$"

FireOpalOasisLucero_FieldMedic::
	lock
	faceplayer
	msgbox FireOpalOasisLucero_FieldMedic_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FireOpalOasisLucero_FieldMedic_End
	special HealPlayerParty
	msgbox FireOpalOasisLucero_FieldMedic_Done, MSGBOX_DEFAULT
FireOpalOasisLucero_FieldMedic_End:
	release
	end

FireOpalOasisLucero_FieldMedic_Ask:
	.string "The Pokemon Center is open.\nNeed a quick field heal\lbefore heading there?$"

FireOpalOasisLucero_FieldMedic_Done:
	.string "All your Pokemon are rested.\nTravel safely!$"
