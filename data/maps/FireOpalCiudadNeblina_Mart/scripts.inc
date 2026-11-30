FireOpalCiudadNeblina_Mart_MapScripts::
	.byte 0

FireOpalCiudadNeblina_Mart_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart FireOpalCiudadNeblina_Mart_Stock
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
FireOpalCiudadNeblina_Mart_Stock:
	.2byte ITEM_POKE_BALL
	.2byte ITEM_GREAT_BALL
	.2byte ITEM_POTION
	.2byte ITEM_SUPER_POTION
	.2byte ITEM_ANTIDOTE
	.2byte ITEM_PARALYZE_HEAL
	.2byte ITEM_AWAKENING
	.2byte ITEM_REPEL
	.2byte ITEM_ESCAPE_ROPE
	pokemartlistend

FireOpalCiudadNeblina_Mart_Visitor::
	msgbox FireOpalCiudadNeblina_Mart_Visitor_Text, MSGBOX_NPC
	end

FireOpalCiudadNeblina_Mart_Visitor_Text:
	.string "The southern route winds\nthrough the hills. Repels\lare handy if you want to\lreach Cantera quickly.$"
