FireOpalBahiaDorada_Mart_MapScripts::
	.byte 0

FireOpalBahiaDorada_Mart_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart FireOpalBahiaDorada_Mart_Stock
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
FireOpalBahiaDorada_Mart_Stock:
	.2byte ITEM_POKE_BALL
	.2byte ITEM_GREAT_BALL
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_SUPER_POTION
	.2byte ITEM_HYPER_POTION
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_REVIVE
	.2byte ITEM_SUPER_REPEL
	.2byte ITEM_ESCAPE_ROPE
	.2byte ITEM_NET_BALL
	pokemartlistend

FireOpalBahiaDorada_Mart_Visitor::
	msgbox FireOpalBahiaDorada_Mart_Visitor_Text, MSGBOX_NPC
	end

FireOpalBahiaDorada_Mart_Visitor_Text:
	.string "Going along the coast?\nNet Balls work well on\lWater and Bug Pokemon.$"
