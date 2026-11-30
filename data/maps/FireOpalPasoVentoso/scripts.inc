FireOpalPasoVentoso_MapScripts::
	.byte 0

FireOpalPasoVentoso_LocalGuide::
	lock
	faceplayer
	goto_if_defeated TRAINER_FIRE_OPAL_GREEVIL, FireOpalPasoVentoso_LocalGuide_Updated
	msgbox FireOpalPasoVentoso_LocalGuide_Text, MSGBOX_DEFAULT
	goto FireOpalPasoVentoso_LocalGuide_End

FireOpalPasoVentoso_LocalGuide_Updated:
	msgbox FireOpalPasoVentoso_LocalGuide_UpdatedText, MSGBOX_DEFAULT
FireOpalPasoVentoso_LocalGuide_End:
	release
	end

FireOpalPasoVentoso_LocalGuide_Text:
	.string "Jessie left a message:\nfollow the cargo ship to\lEstela. The harbor is north,\lbeyond Route 207.$"

FireOpalPasoVentoso_FieldMedic::
	lock
	faceplayer
	msgbox FireOpalPasoVentoso_FieldMedic_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FireOpalPasoVentoso_FieldMedic_End
	special HealPlayerParty
	msgbox FireOpalPasoVentoso_FieldMedic_Done, MSGBOX_DEFAULT
FireOpalPasoVentoso_FieldMedic_End:
	release
	end

FireOpalPasoVentoso_FieldMedic_Ask:
	.string "The Pokemon Center is open.\nNeed a quick field heal\lbefore heading there?$"

FireOpalPasoVentoso_FieldMedic_Done:
	.string "All your Pokemon are rested.\nTravel safely!$"

FireOpalPasoVentoso_LocalGuide_UpdatedText:
	.string "The cargo routes are open\nagain. Estela is north on\lRoute 207.$"

FireOpalPasoVentoso_JessieMeeting::
	lock
	faceplayer
	goto_if_defeated TRAINER_FIRE_OPAL_GREEVIL, FireOpalPasoVentoso_JessieMeeting_After
	goto_if_defeated TRAINER_FIRE_OPAL_CIPHER_ESTELA, FireOpalPasoVentoso_JessieMeeting_Records
	goto_if_ge VAR_FIRE_OPAL_STORY, 1, FireOpalPasoVentoso_JessieMeeting_Courier
	goto_if_ge VAR_FIRE_OPAL_GYM_COUNT, 6, FireOpalPasoVentoso_JessieMeeting_Ready
	msgbox FireOpalPasoVentoso_JessieMeeting_EarlyText, MSGBOX_DEFAULT
	goto FireOpalPasoVentoso_JessieMeeting_End

FireOpalPasoVentoso_JessieMeeting_Ready:
	msgbox FireOpalPasoVentoso_JessieMeeting_ReadyText, MSGBOX_DEFAULT
	goto FireOpalPasoVentoso_JessieMeeting_End

FireOpalPasoVentoso_JessieMeeting_Records:
	msgbox FireOpalPasoVentoso_JessieMeeting_RecordsText, MSGBOX_DEFAULT
	goto FireOpalPasoVentoso_JessieMeeting_End

FireOpalPasoVentoso_JessieMeeting_Courier:
	msgbox FireOpalPasoVentoso_JessieMeeting_CourierText, MSGBOX_DEFAULT
	goto FireOpalPasoVentoso_JessieMeeting_End

FireOpalPasoVentoso_JessieMeeting_After:
	msgbox FireOpalPasoVentoso_JessieMeeting_AfterText, MSGBOX_DEFAULT
FireOpalPasoVentoso_JessieMeeting_End:
	release
	end

FireOpalPasoVentoso_JessieMeeting_EarlyText:
	.string "Jessie: The shipments are\nheading north to Estela.\lFinish the coastal Gym\lfirst. I will wait near the\lharbor.$"

FireOpalPasoVentoso_JessieMeeting_ReadyText:
	.string "Jessie: The harbor records\nmention Cobriza. Meet me in\lEstela, north along Route\l207. We will find out who is\lbehind this.$"

FireOpalPasoVentoso_JessieMeeting_AfterText:
	.string "Jessie: The harbor is safe\nagain. Keep going toward the\lisland League. I am glad we\lmade it this far.$"

FireOpalPasoVentoso_DirectionSign::
	msgbox FireOpalPasoVentoso_DirectionSign_Text, MSGBOX_SIGN
	end

FireOpalPasoVentoso_DirectionSign_Text:
	.string "Paso Ventoso\nWest: Route 206\lNorth: Route 207$"

FireOpalPasoVentoso_JessieMeeting_RecordsText:
	.string "Jessie: I came back to\ncheck our old leads. The\lmanifest points to Cobriza.\lFinish the remaining Gyms.$"

FireOpalPasoVentoso_JessieMeeting_CourierText:
	.string "Jessie: I traced the cargo\nto Estela. Meet me there\lto recover the manifest.$"
