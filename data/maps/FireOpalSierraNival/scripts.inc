FireOpalSierraNival_MapScripts::
	.byte 0

FireOpalSierraNival_LocalGuide::
	lock
	faceplayer
	goto_if_defeated TRAINER_FIRE_OPAL_GREEVIL, FireOpalSierraNival_LocalGuide_Updated
	msgbox FireOpalSierraNival_LocalGuide_Text, MSGBOX_DEFAULT
	goto FireOpalSierraNival_LocalGuide_End

FireOpalSierraNival_LocalGuide_Updated:
	msgbox FireOpalSierraNival_LocalGuide_UpdatedText, MSGBOX_DEFAULT
FireOpalSierraNival_LocalGuide_End:
	release
	end

FireOpalSierraNival_LocalGuide_Text:
	.string "The cold winds are not the\nonly strange thing here.\lJessie asked about unusual\lshipments crossing the\lmountains. Neblina lies\lsouth.$"

FireOpalSierraNival_FieldMedic::
	lock
	faceplayer
	msgbox FireOpalSierraNival_FieldMedic_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FireOpalSierraNival_FieldMedic_End
	special HealPlayerParty
	msgbox FireOpalSierraNival_FieldMedic_Done, MSGBOX_DEFAULT
FireOpalSierraNival_FieldMedic_End:
	release
	end

FireOpalSierraNival_FieldMedic_Ask:
	.string "The Pokemon Center is open.\nNeed a quick field heal\lbefore heading there?$"

FireOpalSierraNival_FieldMedic_Done:
	.string "All your Pokemon are rested.\nTravel safely!$"

FireOpalSierraNival_LocalGuide_UpdatedText:
	.string "The mountain stations report\nnormal readings again. Thank\lyou for protecting our\lregion.$"
