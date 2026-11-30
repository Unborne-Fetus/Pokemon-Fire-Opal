FireOpalIslaCobriza_Mart_MapScripts::
	.byte 0

FireOpalIslaCobriza_Mart_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart FireOpalIslaCobriza_Mart_Stock
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
FireOpalIslaCobriza_Mart_Stock:
	.2byte ITEM_GREAT_BALL
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_HYPER_POTION
	.2byte ITEM_MAX_POTION
	.2byte ITEM_FULL_RESTORE
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_REVIVE
	.2byte ITEM_MAX_REPEL
	.2byte ITEM_ESCAPE_ROPE
	pokemartlistend

FireOpalIslaCobriza_Mart_Visitor::
	msgbox FireOpalIslaCobriza_Mart_Visitor_Text, MSGBOX_NPC
	end

FireOpalIslaCobriza_Mart_Visitor_Text:
	.string "Prepare before visiting\nthe sanctuary on Laurel.\lBring spare Ultra Balls and\lenough healing supplies.$"
