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
	goto_if_lt VAR_FIRE_OPAL_GYM_COUNT, 8, FireOpalPuertoVigia_Ferry1_GymHold
	goto_if_not_defeated TRAINER_FIRE_OPAL_CIPHER_ESTELA, FireOpalPuertoVigia_Ferry1_CipherHold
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

FireOpalPuertoVigia_LocalGuide::
	msgbox FireOpalPuertoVigia_LocalGuide_Text, MSGBOX_NPC
	end

FireOpalPuertoVigia_LocalGuide_Text:
	.string "Ships sail west to Estela\nand onward to Cobriza.\lObsidia lies beyond Route\l208.$"

FireOpalPuertoVigia_FieldMedic::
	lock
	faceplayer
	msgbox FireOpalPuertoVigia_FieldMedic_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FireOpalPuertoVigia_FieldMedic_End
	special HealPlayerParty
	msgbox FireOpalPuertoVigia_FieldMedic_Done, MSGBOX_DEFAULT
FireOpalPuertoVigia_FieldMedic_End:
	release
	end

FireOpalPuertoVigia_FieldMedic_Ask:
	.string "The Pokemon Center is open.\nNeed a quick field heal\lbefore heading there?$"

FireOpalPuertoVigia_FieldMedic_Done:
	.string "All your Pokemon are rested.\nTravel safely!$"

FireOpalPuertoVigia_Ferry1_GymHold:
	msgbox FireOpalPuertoVigia_Ferry1_GymHoldText, MSGBOX_DEFAULT
	release
	end

FireOpalPuertoVigia_Ferry1_GymHoldText:
	.string "Earn all eight regional\nbadges before sailing to\lCobriza.$"

FireOpalPuertoVigia_Ferry1_CipherHold:
	msgbox FireOpalPuertoVigia_Ferry1_CipherHoldText, MSGBOX_DEFAULT
	release
	end

FireOpalPuertoVigia_Ferry1_CipherHoldText:
	.string "Return to Estela and recover\nthe Cipher shipment records\lfirst.$"

FireOpalPuertoVigia_DirectionSign::
	msgbox FireOpalPuertoVigia_DirectionSign_Text, MSGBOX_SIGN
	end

FireOpalPuertoVigia_DirectionSign_Text:
	.string "Puerto Vigia\nWest: Route 208\lFerries: Estela / Cobriza$"
