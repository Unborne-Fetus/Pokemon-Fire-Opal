FireOpalSierraNival_MapScripts::
	.byte 0

FireOpalSierraNival_LocalGuide::
	msgbox FireOpalSierraNival_LocalGuide_Text, MSGBOX_NPC
	end

FireOpalSierraNival_LocalGuide_Text:
	.string "Cold winds sweep through\nNival. Route 210 is a side\ltrail. Head south to\lNeblina.$"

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
