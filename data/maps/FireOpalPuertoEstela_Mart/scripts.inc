FireOpalPuertoEstela_Mart_MapScripts::
	.byte 0

FireOpalPuertoEstela_Mart_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart FireOpalPuertoEstela_Mart_Stock
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
FireOpalPuertoEstela_Mart_Stock:
	.2byte ITEM_POKE_BALL
	.2byte ITEM_GREAT_BALL
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_SUPER_POTION
	.2byte ITEM_HYPER_POTION
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_REVIVE
	.2byte ITEM_SUPER_REPEL
	.2byte ITEM_ESCAPE_ROPE
	pokemartlistend

FireOpalPuertoEstela_Mart_Visitor::
	msgbox FireOpalPuertoEstela_Mart_Visitor_Text, MSGBOX_NPC
	end

FireOpalPuertoEstela_Mart_Visitor_Text:
	.string "Cargo ships bring supplies\nfrom the east. Check with\lthe ferry crew before\lleaving the harbor.$"
