FireOpalCiudadObsidia_MapScripts::
	.byte 0

FireOpalCiudadObsidia_LocalGuide::
	msgbox FireOpalCiudadObsidia_LocalGuide_Text, MSGBOX_NPC
	end

FireOpalCiudadObsidia_LocalGuide_Text:
	.string "The volcanic stone holds\ntraces of unusual energy.\lRoute 212 is a side trail\lnorth of town.$"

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
