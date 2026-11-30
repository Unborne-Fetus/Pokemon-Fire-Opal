FireOpalIslaCobriza_MapScripts::
	.byte 0

FireOpalIslaCobriza_Ferry0::
	lock
	faceplayer
	msgbox FireOpalIslaCobriza_Ferry0_Text, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FireOpalIslaCobriza_Ferry0_Cancel
	closemessage
	warp MAP_FIRE_OPAL_PUERTO_VIGIA, 25, 20
	waitstate
	release
	end

FireOpalIslaCobriza_Ferry0_Cancel:
	release
	end

FireOpalIslaCobriza_Ferry0_Text:
	.string "Sail to Puerto Vigia?$"

FireOpalIslaCobriza_Ferry1::
	lock
	faceplayer
	goto_if_lt VAR_FIRE_OPAL_STORY, 2, FireOpalIslaCobriza_Ferry1_StoryHold
	goto_if_not_defeated TRAINER_FIRE_OPAL_GREEVIL, FireOpalIslaCobriza_Ferry1_StoryHold
	msgbox FireOpalIslaCobriza_Ferry1_Text, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FireOpalIslaCobriza_Ferry1_Cancel
	closemessage
	warp MAP_FIRE_OPAL_ISLA_LAUREL, 23, 22
	waitstate
	release
	end

FireOpalIslaCobriza_Ferry1_Cancel:
	release
	end

FireOpalIslaCobriza_Ferry1_Text:
	.string "Sail to Isla Laurel?$"

FireOpalIslaCobriza_LocalGuide::
	lock
	faceplayer
	goto_if_defeated TRAINER_FIRE_OPAL_GREEVIL, FireOpalIslaCobriza_LocalGuide_Safe
	msgbox FireOpalIslaCobriza_LocalGuide_Text, MSGBOX_DEFAULT
	goto FireOpalIslaCobriza_LocalGuide_End

FireOpalIslaCobriza_LocalGuide_Safe:
	msgbox FireOpalIslaCobriza_LocalGuide_SafeText, MSGBOX_DEFAULT
	goto FireOpalIslaCobriza_LocalGuide_End

FireOpalIslaCobriza_LocalGuide_End:
	release
	end

FireOpalIslaCobriza_LocalGuide_Text:
	.string "Cipher headquarters lies\nnortheast of the pier.\lSpeak with Jessie first.$"

FireOpalIslaCobriza_FieldMedic::
	lock
	faceplayer
	msgbox FireOpalIslaCobriza_FieldMedic_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FireOpalIslaCobriza_FieldMedic_End
	special HealPlayerParty
	msgbox FireOpalIslaCobriza_FieldMedic_Done, MSGBOX_DEFAULT
FireOpalIslaCobriza_FieldMedic_End:
	release
	end

FireOpalIslaCobriza_FieldMedic_Ask:
	.string "The Pokemon Center is open.\nNeed a quick field heal\lbefore heading there?$"

FireOpalIslaCobriza_FieldMedic_Done:
	.string "All your Pokemon are rested.\nTravel safely!$"

FireOpalIslaCobriza_StoryJessie::
	lock
	faceplayer
	goto_if_defeated TRAINER_FIRE_OPAL_GREEVIL, FireOpalIslaCobriza_StoryJessie_Victory
	goto_if_ge VAR_FIRE_OPAL_STORY, 2, FireOpalIslaCobriza_StoryJessie_Repeat
	goto_if_lt VAR_FIRE_OPAL_STORY, 1, FireOpalIslaCobriza_StoryJessie_Wait
	msgbox FireOpalIslaCobriza_StoryJessie_Briefing, MSGBOX_DEFAULT
	setvar VAR_FIRE_OPAL_STORY, 2
	release
	end
FireOpalIslaCobriza_StoryJessie_Repeat:
	msgbox FireOpalIslaCobriza_StoryJessie_After, MSGBOX_DEFAULT
	release
	end
FireOpalIslaCobriza_StoryJessie_Wait:
	msgbox FireOpalIslaCobriza_StoryJessie_WaitText, MSGBOX_DEFAULT
	release
	end

FireOpalIslaCobriza_StoryJessie_WaitText:
	.string "We need to investigate the\nshipment at Puerto Estela\lfirst.$"

FireOpalIslaCobriza_StoryJessie_Briefing:
	.string "Jessie: The records led us\nhere. Greevil is in the\lbase northeast of the pier.\lI lost Averra to this same\lobsession. We must stop it\lfrom happening again.$"

FireOpalIslaCobriza_StoryJessie_After:
	.string "Jessie: The headquarters\nis northeast of the pier.\lDefeat Greevil so we can\lput this chapter behind us.$"

FireOpalIslaCobriza_Ferry1_StoryHold:
	msgbox FireOpalIslaCobriza_Ferry1_StoryHoldText, MSGBOX_DEFAULT
	release
	end

FireOpalIslaCobriza_Ferry1_StoryHoldText:
	.string "Speak with Jessie and defeat\nGreevil before sailing to\lIsla Laurel.$"

FireOpalIslaCobriza_Greevil::
	lock
	faceplayer
	goto_if_defeated TRAINER_FIRE_OPAL_GREEVIL, FireOpalIslaCobriza_Greevil_Done
	goto_if_lt VAR_FIRE_OPAL_GYM_COUNT, 8, FireOpalIslaCobriza_Greevil_Wait
	goto_if_lt VAR_FIRE_OPAL_STORY, 2, FireOpalIslaCobriza_Greevil_Wait
	goto_if_not_defeated TRAINER_FIRE_OPAL_CIPHER_ESTELA, FireOpalIslaCobriza_Greevil_Wait
	trainerbattle_single TRAINER_FIRE_OPAL_GREEVIL, FireOpalIslaCobriza_Greevil_Intro, FireOpalIslaCobriza_Greevil_Defeat
	goto FireOpalIslaCobriza_Greevil_Done

FireOpalIslaCobriza_Greevil_Done:
	msgbox FireOpalIslaCobriza_Greevil_After, MSGBOX_DEFAULT
	release
	end

FireOpalIslaCobriza_Greevil_Wait:
	msgbox FireOpalIslaCobriza_Greevil_WaitText, MSGBOX_DEFAULT
	release
	end

FireOpalIslaCobriza_Greevil_Intro:
	.string "Greevil: You have followed\nCipher all the way here. I\lwill show you the strength I\lsought in Averra.$"

FireOpalIslaCobriza_Greevil_Defeat:
	.string "So this is the strength of a\ntrue bond.$"

FireOpalIslaCobriza_Greevil_After:
	.string "Greevil: Cipher has lost its\nhold here. I will answer for\lwhat I have done.$"

FireOpalIslaCobriza_Greevil_WaitText:
	.string "Speak with Jessie and finish\nthe required regional Gyms\lfirst.$"

FireOpalIslaCobriza_StoryJessie_Victory:
	msgbox FireOpalIslaCobriza_StoryJessie_VictoryText, MSGBOX_DEFAULT
	release
	end

FireOpalIslaCobriza_StoryJessie_VictoryText:
	.string "Jessie: Averra cannot be\nrestored, but we can protect\lthe people here. Thank you.\lThe guardian on Laurel\lawaits you.$"

FireOpalIslaCobriza_DirectionSign::
	msgbox FireOpalIslaCobriza_DirectionSign_Text, MSGBOX_SIGN
	end

FireOpalIslaCobriza_DirectionSign_Text:
	.string "Isla Cobriza\nNortheast: Cipher HQ\lFerries: Vigia / Laurel\lRespect the island refuge$"

FireOpalIslaCobriza_LocalGuide_SafeText:
	.string "The harbor is open again.\nThank you for helping us.$"
