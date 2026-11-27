FireOpalCiudadEspiga_MapScripts::
	.byte 0

FireOpalCiudadEspiga_Ferry0::
	lock
	faceplayer
	msgbox FireOpalCiudadEspiga_Ferry0_Text, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FireOpalCiudadEspiga_Ferry0_Cancel
	closemessage
	warp MAP_FIRE_OPAL_OASIS_LUCERO, 21, 18
	waitstate
	release
	end

FireOpalCiudadEspiga_Ferry0_Cancel:
	release
	end

FireOpalCiudadEspiga_Ferry0_Text:
	.string "Sail to Oasis Lucero?$"
