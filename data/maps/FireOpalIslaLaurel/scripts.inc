FireOpalIslaLaurel_MapScripts::
	.byte 0

FireOpalIslaLaurel_Ferry0::
	lock
	faceplayer
	msgbox FireOpalIslaLaurel_Ferry0_Text, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FireOpalIslaLaurel_Ferry0_Cancel
	closemessage
	warp MAP_FIRE_OPAL_ISLA_COBRIZA, 24, 20
	waitstate
	release
	end

FireOpalIslaLaurel_Ferry0_Cancel:
	release
	end

FireOpalIslaLaurel_Ferry0_Text:
	.string "Sail to Isla Cobriza?$"

FireOpalIslaLaurel_Ferry1::
	lock
	faceplayer
	msgbox FireOpalIslaLaurel_Ferry1_Text, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FireOpalIslaLaurel_Ferry1_Cancel
	closemessage
	warp MAP_FIRE_OPAL_ISLA_CORONA, 24, 22
	waitstate
	release
	end

FireOpalIslaLaurel_Ferry1_Cancel:
	release
	end

FireOpalIslaLaurel_Ferry1_Text:
	.string "Sail to Isla Corona?$"

FireOpalIslaLaurel_LocalGuide::
	msgbox FireOpalIslaLaurel_LocalGuide_Text, MSGBOX_NPC
	end

FireOpalIslaLaurel_LocalGuide_Text:
	.string "The forest clearing is\nsacred. Its guardian is said\lto answer a peaceful heart.$"
