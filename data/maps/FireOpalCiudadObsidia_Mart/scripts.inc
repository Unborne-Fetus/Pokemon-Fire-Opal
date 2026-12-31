FireOpalCiudadObsidia_Mart_MapScripts::
	.byte 0

FireOpalCiudadObsidia_Mart_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart FireOpalCiudadObsidia_Mart_Stock
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
FireOpalCiudadObsidia_Mart_Stock:
	.2byte ITEM_GREAT_BALL
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_HYPER_POTION
	.2byte ITEM_MAX_POTION
	.2byte ITEM_FULL_RESTORE
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_REVIVE
	.2byte ITEM_MAX_REPEL
	.2byte ITEM_ESCAPE_ROPE
	.2byte ITEM_SUN_STONE
#if !FIRE_OPAL_ROSTER_ONLY
	.2byte ITEM_SHINY_STONE
	.2byte ITEM_DUSK_STONE
	.2byte ITEM_DRAGON_SCALE
	.2byte ITEM_MAGMARIZER
	.2byte ITEM_REAPER_CLOTH
#endif
	.2byte ITEM_LINKING_CORD
	.2byte ITEM_METAL_COAT
	pokemartlistend

FireOpalCiudadObsidia_Mart_Visitor::
	msgbox FireOpalCiudadObsidia_Mart_Visitor_Text, MSGBOX_NPC
	end

FireOpalCiudadObsidia_Mart_Visitor_Text:
	.string "This is a good place to\nprepare for the islands.\lBuy healing supplies before\lreturning to Vigia.$"
