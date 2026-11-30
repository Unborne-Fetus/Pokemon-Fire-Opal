FireOpalCiudadEspiga_Mart_MapScripts::
	.byte 0

FireOpalCiudadEspiga_Mart_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart FireOpalCiudadEspiga_Mart_Stock
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
FireOpalCiudadEspiga_Mart_Stock:
	.2byte ITEM_POKE_BALL
	.2byte ITEM_POTION
	.2byte ITEM_ANTIDOTE
	.2byte ITEM_PARALYZE_HEAL
	.2byte ITEM_AWAKENING
	.2byte ITEM_REPEL
	pokemartlistend

FireOpalCiudadEspiga_Mart_Visitor::
	msgbox FireOpalCiudadEspiga_Mart_Visitor_Text, MSGBOX_NPC
	end

FireOpalCiudadEspiga_Mart_Visitor_Text:
	.string "Stock up before leaving town.\nDifferent ports and cities\lcarry different supplies.$"
