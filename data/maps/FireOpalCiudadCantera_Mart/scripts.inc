FireOpalCiudadCantera_Mart_MapScripts::
	.byte 0

FireOpalCiudadCantera_Mart_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart FireOpalCiudadCantera_Mart_Stock
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
FireOpalCiudadCantera_Mart_Stock:
	.2byte ITEM_POKE_BALL
	.2byte ITEM_GREAT_BALL
	.2byte ITEM_POTION
	.2byte ITEM_SUPER_POTION
	.2byte ITEM_ANTIDOTE
	.2byte ITEM_PARALYZE_HEAL
	.2byte ITEM_AWAKENING
	.2byte ITEM_REPEL
	.2byte ITEM_ESCAPE_ROPE
	.2byte ITEM_BURN_HEAL
	pokemartlistend

FireOpalCiudadCantera_Mart_Visitor::
	msgbox FireOpalCiudadCantera_Mart_Visitor_Text, MSGBOX_NPC
	end

FireOpalCiudadCantera_Mart_Visitor_Text:
	.string "Stock up for Route 205.\nThe rocky hills give way\lto the coast near Dorada.$"
