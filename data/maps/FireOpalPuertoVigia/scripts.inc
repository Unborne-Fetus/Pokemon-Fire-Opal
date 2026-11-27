FireOpalPuertoVigia_MapScripts::
	.byte 0

FireOpalPuertoVigia_Ferry0::
	lock
	faceplayer
	msgbox FireOpalPuertoVigia_Ferry0_Text, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FireOpalPuertoVigia_Ferry0_Cancel
	closemessage
	warp MAP_FIRE_OPAL_PUERTO_ESTELA, 24, 19
	waitstate
	release
	end

FireOpalPuertoVigia_Ferry0_Cancel:
	release
	end

FireOpalPuertoVigia_Ferry0_Text:
	.string "Sail to Puerto Estela?$"

FireOpalPuertoVigia_Ferry1::
	lock
	faceplayer
	msgbox FireOpalPuertoVigia_Ferry1_Text, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FireOpalPuertoVigia_Ferry1_Cancel
	closemessage
	warp MAP_FIRE_OPAL_ISLA_COBRIZA, 24, 20
	waitstate
	release
	end

FireOpalPuertoVigia_Ferry1_Cancel:
	release
	end

FireOpalPuertoVigia_Ferry1_Text:
	.string "Sail to Isla Cobriza?$"
