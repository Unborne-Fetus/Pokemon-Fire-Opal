FireOpalCiudadCantera_MapScripts::
	.byte 0

FireOpalCiudadCantera_LocalGuide::
	msgbox FireOpalCiudadCantera_LocalGuide_Text, MSGBOX_NPC
	end

FireOpalCiudadCantera_LocalGuide_Text:
	.string "Our builders carve pink\nstone. The coast is east,\lbeyond Route 205.$"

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
	.string "The Center is not open yet.\nShall I heal your Pokemon\lhere?$"

FireOpalCiudadCantera_FieldMedic_Done:
	.string "All your Pokemon are rested.\nTravel safely!$"
