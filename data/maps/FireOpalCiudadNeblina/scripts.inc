FireOpalCiudadNeblina_MapScripts::
	.byte 0

FireOpalCiudadNeblina_LocalGuide::
	msgbox FireOpalCiudadNeblina_LocalGuide_Text, MSGBOX_NPC
	end

FireOpalCiudadNeblina_LocalGuide_Text:
	.string "Fog rolls down from the\nhills. Cantera is south on\lRoute 204. Its stone plazas\lare famous.$"

FireOpalCiudadNeblina_FieldMedic::
	lock
	faceplayer
	msgbox FireOpalCiudadNeblina_FieldMedic_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FireOpalCiudadNeblina_FieldMedic_End
	special HealPlayerParty
	msgbox FireOpalCiudadNeblina_FieldMedic_Done, MSGBOX_DEFAULT
FireOpalCiudadNeblina_FieldMedic_End:
	release
	end

FireOpalCiudadNeblina_FieldMedic_Ask:
	.string "The Pokemon Center is open.\nNeed a quick field heal\lbefore heading there?$"

FireOpalCiudadNeblina_FieldMedic_Done:
	.string "All your Pokemon are rested.\nTravel safely!$"
