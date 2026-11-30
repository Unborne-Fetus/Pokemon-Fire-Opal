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

FireOpalSierraNival_JessieMeeting::
	lock
	faceplayer
	goto_if_defeated TRAINER_FIRE_OPAL_GREEVIL, FireOpalSierraNival_JessieMeeting_After
	goto_if_defeated TRAINER_FIRE_OPAL_CIPHER_ESTELA, FireOpalSierraNival_JessieMeeting_Records
	goto_if_ge VAR_FIRE_OPAL_STORY, 1, FireOpalSierraNival_JessieMeeting_Courier
	goto_if_ge VAR_FIRE_OPAL_GYM_COUNT, 3, FireOpalSierraNival_JessieMeeting_Ready
	msgbox FireOpalSierraNival_JessieMeeting_EarlyText, MSGBOX_DEFAULT
	goto FireOpalSierraNival_JessieMeeting_End

FireOpalSierraNival_JessieMeeting_Ready:
	msgbox FireOpalSierraNival_JessieMeeting_ReadyText, MSGBOX_DEFAULT
	goto FireOpalSierraNival_JessieMeeting_End

FireOpalSierraNival_JessieMeeting_Records:
	msgbox FireOpalSierraNival_JessieMeeting_RecordsText, MSGBOX_DEFAULT
	goto FireOpalSierraNival_JessieMeeting_End

FireOpalSierraNival_JessieMeeting_Courier:
	msgbox FireOpalSierraNival_JessieMeeting_CourierText, MSGBOX_DEFAULT
	goto FireOpalSierraNival_JessieMeeting_End

FireOpalSierraNival_JessieMeeting_After:
	msgbox FireOpalSierraNival_JessieMeeting_AfterText, MSGBOX_DEFAULT
FireOpalSierraNival_JessieMeeting_End:
	release
	end

FireOpalSierraNival_JessieMeeting_EarlyText:
	.string "Jessie: The field station\ntracked a signal through\lthese mountains. I\lrecognized it from Averra. I\lwant proof before we act.$"

FireOpalSierraNival_JessieMeeting_ReadyText:
	.string "Jessie: You earned the Frost\nBadge! I will investigate\lthe cargo records. Follow\lthe road south to Neblina.$"

FireOpalSierraNival_JessieMeeting_AfterText:
	.string "Jessie: The mountain\nreadings are quiet again.\lThank you for seeing this\lthrough.$"

FireOpalSierraNival_DirectionSign::
	msgbox FireOpalSierraNival_DirectionSign_Text, MSGBOX_SIGN
	end

FireOpalSierraNival_DirectionSign_Text:
	.string "Sierra Nival\nWest: Route 202\lSouth: Route 203\lNorth: Route 210$"

FireOpalSierraNival_JessieMeeting_RecordsText:
	.string "Jessie: I came back to\ncheck our old leads. The\lmanifest points to Cobriza.\lFinish the remaining Gyms.$"

FireOpalSierraNival_JessieMeeting_CourierText:
	.string "Jessie: I traced the cargo\nto Estela. Meet me there\lto recover the manifest.$"
