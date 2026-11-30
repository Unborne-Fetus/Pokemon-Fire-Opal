FireOpalPuertoEstela_MapScripts::
	.byte 0

FireOpalPuertoEstela_Ferry0::
	lock
	faceplayer
	goto_if_lt VAR_FIRE_OPAL_GYM_COUNT, 6, FireOpalPuertoEstela_Ferry0_GymHold
	goto_if_lt VAR_FIRE_OPAL_STORY, 1, FireOpalPuertoEstela_Ferry0_StoryHold
	goto_if_not_defeated TRAINER_FIRE_OPAL_CIPHER_ESTELA, FireOpalPuertoEstela_Ferry0_StoryHold
	msgbox FireOpalPuertoEstela_Ferry0_Text, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FireOpalPuertoEstela_Ferry0_Cancel
	closemessage
	warp MAP_FIRE_OPAL_PUERTO_VIGIA, 25, 20
	waitstate
	release
	end

FireOpalPuertoEstela_Ferry0_Cancel:
	release
	end

FireOpalPuertoEstela_Ferry0_Text:
	.string "Sail to Puerto Vigia?$"

FireOpalPuertoEstela_LocalGuide::
	lock
	faceplayer
	goto_if_defeated TRAINER_FIRE_OPAL_GREEVIL, FireOpalPuertoEstela_LocalGuide_Safe
	goto_if_defeated TRAINER_FIRE_OPAL_CIPHER_ESTELA, FireOpalPuertoEstela_LocalGuide_Records
	msgbox FireOpalPuertoEstela_LocalGuide_Text, MSGBOX_DEFAULT
	goto FireOpalPuertoEstela_LocalGuide_End

FireOpalPuertoEstela_LocalGuide_Safe:
	msgbox FireOpalPuertoEstela_LocalGuide_SafeText, MSGBOX_DEFAULT
	goto FireOpalPuertoEstela_LocalGuide_End

FireOpalPuertoEstela_LocalGuide_Records:
	msgbox FireOpalPuertoEstela_LocalGuide_RecordsText, MSGBOX_DEFAULT
	goto FireOpalPuertoEstela_LocalGuide_End

FireOpalPuertoEstela_LocalGuide_End:
	release
	end

FireOpalPuertoEstela_LocalGuide_Text:
	.string "The cargo warehouse is\nnorth of this pier.\lSpeak with Jessie first.$"

FireOpalPuertoEstela_FieldMedic::
	lock
	faceplayer
	msgbox FireOpalPuertoEstela_FieldMedic_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FireOpalPuertoEstela_FieldMedic_End
	special HealPlayerParty
	msgbox FireOpalPuertoEstela_FieldMedic_Done, MSGBOX_DEFAULT
FireOpalPuertoEstela_FieldMedic_End:
	release
	end

FireOpalPuertoEstela_FieldMedic_Ask:
	.string "The Pokemon Center is open.\nNeed a quick field heal\lbefore heading there?$"

FireOpalPuertoEstela_FieldMedic_Done:
	.string "All your Pokemon are rested.\nTravel safely!$"

FireOpalPuertoEstela_StoryJessie::
	lock
	faceplayer
	goto_if_defeated TRAINER_FIRE_OPAL_CIPHER_ESTELA, FireOpalPuertoEstela_StoryJessie_Victory
	goto_if_ge VAR_FIRE_OPAL_STORY, 1, FireOpalPuertoEstela_StoryJessie_Repeat
	msgbox FireOpalPuertoEstela_StoryJessie_Briefing, MSGBOX_DEFAULT
	setvar VAR_FIRE_OPAL_STORY, 1
	release
	end
FireOpalPuertoEstela_StoryJessie_Repeat:
	msgbox FireOpalPuertoEstela_StoryJessie_After, MSGBOX_DEFAULT
	release
	end

FireOpalPuertoEstela_StoryJessie_Briefing:
	.string "Jessie: Cipher is here.\nThe courier is inside the\lwarehouse north of the pier.\lRecover the records so we\lcan follow them to Cobriza.$"

FireOpalPuertoEstela_StoryJessie_After:
	.string "Jessie: The warehouse is\nnorth of the pier. Recover\lthe records, then sail\lto Vigia.$"

FireOpalPuertoEstela_Ferry0_StoryHold:
	msgbox FireOpalPuertoEstela_Ferry0_StoryHoldText, MSGBOX_DEFAULT
	release
	end

FireOpalPuertoEstela_Ferry0_StoryHoldText:
	.string "Speak with Jessie and defeat\nthe Cipher courier before\lsailing.$"

FireOpalPuertoEstela_Ferry0_GymHold:
	msgbox FireOpalPuertoEstela_Ferry0_GymHoldText, MSGBOX_DEFAULT
	release
	end

FireOpalPuertoEstela_Ferry0_GymHoldText:
	.string "Earn the first six regional\nbadges before sailing east.$"

FireOpalPuertoEstela_CipherContact::
	lock
	faceplayer
	goto_if_defeated TRAINER_FIRE_OPAL_CIPHER_ESTELA, FireOpalPuertoEstela_CipherContact_Done
	goto_if_lt VAR_FIRE_OPAL_GYM_COUNT, 6, FireOpalPuertoEstela_CipherContact_Wait
	goto_if_lt VAR_FIRE_OPAL_STORY, 1, FireOpalPuertoEstela_CipherContact_Wait
	trainerbattle_single TRAINER_FIRE_OPAL_CIPHER_ESTELA, FireOpalPuertoEstela_CipherContact_Intro, FireOpalPuertoEstela_CipherContact_Defeat
	goto FireOpalPuertoEstela_CipherContact_Done

FireOpalPuertoEstela_CipherContact_Done:
	msgbox FireOpalPuertoEstela_CipherContact_After, MSGBOX_DEFAULT
	release
	end

FireOpalPuertoEstela_CipherContact_Wait:
	msgbox FireOpalPuertoEstela_CipherContact_WaitText, MSGBOX_DEFAULT
	release
	end

FireOpalPuertoEstela_CipherContact_Intro:
	.string "Cipher: That manifest\nbelongs to us. You will not\linterfere with our shipment!$"

FireOpalPuertoEstela_CipherContact_Defeat:
	.string "Our plans were not meant to\nbe exposed.$"

FireOpalPuertoEstela_CipherContact_After:
	.string "Cipher: The records are\nyours. Our operation has\lalready moved to Cobriza.$"

FireOpalPuertoEstela_CipherContact_WaitText:
	.string "Speak with Jessie and finish\nthe required regional Gyms\lfirst.$"

FireOpalPuertoEstela_StoryJessie_Victory:
	msgbox FireOpalPuertoEstela_StoryJessie_VictoryText, MSGBOX_DEFAULT
	release
	end

FireOpalPuertoEstela_StoryJessie_VictoryText:
	.string "Jessie: We have the records.\nI will meet you on Cobriza.\lFinish the remaining Gyms\land take the ferry.$"

FireOpalPuertoEstela_DirectionSign::
	msgbox FireOpalPuertoEstela_DirectionSign_Text, MSGBOX_SIGN
	end

FireOpalPuertoEstela_DirectionSign_Text:
	.string "Puerto Estela\nNorth: Cipher warehouse\lSouth: Route 207\lEast: Route 211\lFerry: Puerto Vigia$"

FireOpalPuertoEstela_LocalGuide_SafeText:
	.string "The harbor is open again.\nThank you for helping us.$"

FireOpalPuertoEstela_LocalGuide_RecordsText:
	.string "The records have been found.\nVigia is across the water.\lThe ferries are running.$"
