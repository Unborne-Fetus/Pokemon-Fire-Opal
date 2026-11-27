FireOpalIslaCorona_MapScripts::
	.byte 0

FireOpalIslaCorona_Ferry0::
	lock
	faceplayer
	msgbox FireOpalIslaCorona_Ferry0_Text, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FireOpalIslaCorona_Ferry0_Cancel
	closemessage
	warp MAP_FIRE_OPAL_ISLA_LAUREL, 23, 22
	waitstate
	release
	end

FireOpalIslaCorona_Ferry0_Cancel:
	release
	end

FireOpalIslaCorona_Ferry0_Text:
	.string "Sail to Isla Laurel?$"
