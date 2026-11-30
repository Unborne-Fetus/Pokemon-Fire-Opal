FireOpalPuertoEstela_MapScripts::
	.byte 0

FireOpalPuertoEstela_Ferry0::
	lock
	faceplayer
	goto_if_lt VAR_FIRE_OPAL_GYM_COUNT, 6, FireOpalPuertoEstela_Ferry0_GymHold
	goto_if_lt VAR_FIRE_OPAL_STORY, 1, FireOpalPuertoEstela_Ferry0_StoryHold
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
	msgbox FireOpalPuertoEstela_LocalGuide_Text, MSGBOX_NPC
	end

FireOpalPuertoEstela_LocalGuide_Text:
	.string "A ship carrying shadow\nresearch supplies has docked\lhere. Speak with Jessie\lbefore you sail east.$"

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
	.string "Jessie: Cipher is moving\nshadow research through this\lport. I found a manifest\lheaded to Cobriza. Meet me\lthere. We need proof before\lconfronting Greevil.$"

FireOpalPuertoEstela_StoryJessie_After:
	.string "Jessie: The manifest points\nto Cobriza. The ship to\lVigia can take you closer.$"

FireOpalPuertoEstela_Ferry0_StoryHold:
	msgbox FireOpalPuertoEstela_Ferry0_StoryHoldText, MSGBOX_DEFAULT
	release
	end

FireOpalPuertoEstela_Ferry0_StoryHoldText:
	.string "Before you leave, speak with\nJessie about the suspicious\lshipment.$"

FireOpalPuertoEstela_Ferry0_GymHold:
	msgbox FireOpalPuertoEstela_Ferry0_GymHoldText, MSGBOX_DEFAULT
	release
	end

FireOpalPuertoEstela_Ferry0_GymHoldText:
	.string "Earn the first six regional\nbadges before sailing east.$"
