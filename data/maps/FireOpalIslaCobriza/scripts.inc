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
	msgbox FireOpalIslaCobriza_LocalGuide_Text, MSGBOX_NPC
	end

FireOpalIslaCobriza_LocalGuide_Text:
	.string "The old harbor is quiet, but\nCipher has been moving\lequipment through the\lisland.$"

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
	.string "Jessie: The manifest was\nright. Cipher has a facility\lhere. Greevil is still at\llarge. I will follow the\llead. Travel to Laurel and\llearn about its guardian.$"

FireOpalIslaCobriza_StoryJessie_After:
	.string "Jessie: Greevil is still out\nthere. I will keep\linvestigating. The ferry to\lLaurel is ready.$"

FireOpalIslaCobriza_Ferry1_StoryHold:
	msgbox FireOpalIslaCobriza_Ferry1_StoryHoldText, MSGBOX_DEFAULT
	release
	end

FireOpalIslaCobriza_Ferry1_StoryHoldText:
	.string "Speak with Jessie at the\nharbor before sailing to\lIsla Laurel.$"
