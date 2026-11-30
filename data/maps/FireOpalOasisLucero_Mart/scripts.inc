FireOpalOasisLucero_Mart_MapScripts::
	.byte 0

FireOpalOasisLucero_Mart_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart FireOpalOasisLucero_Mart_Stock
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
FireOpalOasisLucero_Mart_Stock:
	.2byte ITEM_POKE_BALL
	.2byte ITEM_POTION
	.2byte ITEM_ANTIDOTE
	.2byte ITEM_PARALYZE_HEAL
	.2byte ITEM_AWAKENING
	.2byte ITEM_REPEL
	pokemartlistend

FireOpalOasisLucero_Mart_Visitor::
	msgbox FireOpalOasisLucero_Mart_Visitor_Text, MSGBOX_NPC
	end

FireOpalOasisLucero_Mart_Visitor_Text:
	.string "Pack Potions for the dry\ntrails. The ferry leaves\lfor Ciudad Espiga after\lyour first Gym victory.$"
