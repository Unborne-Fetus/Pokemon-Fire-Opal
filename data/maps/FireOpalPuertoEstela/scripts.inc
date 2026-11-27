FireOpalPuertoEstela_MapScripts::
	.byte 0

FireOpalPuertoEstela_Ferry0::
	lock
	faceplayer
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
