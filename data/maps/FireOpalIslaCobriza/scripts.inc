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
