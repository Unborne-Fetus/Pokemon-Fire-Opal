FireOpalOasisLucero_MapScripts::
	.byte 0

FireOpalOasisLucero_Ferry0::
	lock
	faceplayer
	msgbox FireOpalOasisLucero_Ferry0_Text, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FireOpalOasisLucero_Ferry0_Cancel
	closemessage
	warp MAP_FIRE_OPAL_CIUDAD_ESPIGA, 23, 18
	waitstate
	release
	end

FireOpalOasisLucero_Ferry0_Cancel:
	release
	end

FireOpalOasisLucero_Ferry0_Text:
	.string "Sail to Ciudad Espiga?$"
