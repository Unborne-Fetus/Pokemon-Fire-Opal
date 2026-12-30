FireOpalPuebloCandela_MapScripts::
	map_script MAP_SCRIPT_ON_FRAME_TABLE, FireOpalPuebloCandela_OnFrame
	.byte 0

FireOpalPuebloCandela_OnFrame:
	map_script_2 VAR_FIRE_OPAL_ARRIVAL_SEEN, 0, FireOpalPuebloCandela_Arrival
	.2byte 0

FireOpalPuebloCandela_Arrival::
	lockall
	setrespawn HEAL_LOCATION_FIRE_OPAL_PUEBLO_CANDELA
	@ Existing regional saves should not replay the opening.
	goto_if_ge VAR_FIRE_OPAL_GYM_COUNT, 1, FireOpalPuebloCandela_ArrivalDone
	goto_if_ge VAR_FIRE_OPAL_STORY, 1, FireOpalPuebloCandela_ArrivalDone
	msgbox FireOpalPuebloCandela_ArrivalText, MSGBOX_DEFAULT
	closemessage
#if FIRE_OPAL_ROSTER_ONLY
	goto_if_set FLAG_SYS_POKEMON_GET, FireOpalPuebloCandela_ArrivalDone
FireOpalPuebloCandela_ChooseStarter:
	special ChooseStarter
	waitstate
	getpartysize
	goto_if_eq VAR_RESULT, 0, FireOpalPuebloCandela_ChooseStarter
	setflag FLAG_SYS_POKEMON_GET
	setflag FLAG_SYS_POKEDEX_GET
	special SetUnlockedPokedexFlags
	setflag FLAG_RECEIVED_POKEDEX_FROM_BIRCH
	setflag FLAG_RECEIVED_RUNNING_SHOES
	giveitem ITEM_POKE_BALL, 5
#endif
FireOpalPuebloCandela_ArrivalDone:
	setvar VAR_FIRE_OPAL_ARRIVAL_SEEN, 1
	releaseall
	end

FireOpalPuebloCandela_ArrivalText:
	.string "Welcome to Fire Opal!\p"
	.string "The field station is north\n"
	.string "of the landing. Meet the\l"
	.string "researchers and Jessie\l"
	.string "before you set out.\p"
	.string "Eight Gyms await across the\n"
	.string "mainland and islands. Your\l"
	.string "first stop is Oasis Lucero\l"
	.string "on the northern trail.$"

FireOpalPuebloCandela_LocalGuide::
	lock
	faceplayer
	goto_if_ge VAR_FIRE_OPAL_LEAGUE_COUNT, 5, FireOpalPuebloCandela_LocalGuide_Updated
	goto_if_defeated TRAINER_FIRE_OPAL_GREEVIL, FireOpalPuebloCandela_LocalGuide_Guardian
	goto_if_defeated TRAINER_FIRE_OPAL_CIPHER_ESTELA, FireOpalPuebloCandela_LocalGuide_Cobriza
	goto_if_ge VAR_FIRE_OPAL_STORY, 1, FireOpalPuebloCandela_LocalGuide_Courier
	goto_if_ge VAR_FIRE_OPAL_GYM_COUNT, 6, FireOpalPuebloCandela_LocalGuide_Estela
	goto_if_ge VAR_FIRE_OPAL_GYM_COUNT, 3, FireOpalPuebloCandela_LocalGuide_Mountains
	msgbox FireOpalPuebloCandela_LocalGuide_Text, MSGBOX_DEFAULT
	goto FireOpalPuebloCandela_LocalGuide_End

FireOpalPuebloCandela_LocalGuide_Guardian:
	msgbox FireOpalPuebloCandela_LocalGuide_GuardianText, MSGBOX_DEFAULT
	goto FireOpalPuebloCandela_LocalGuide_End

FireOpalPuebloCandela_LocalGuide_Cobriza:
	msgbox FireOpalPuebloCandela_LocalGuide_CobrizaText, MSGBOX_DEFAULT
	goto FireOpalPuebloCandela_LocalGuide_End

FireOpalPuebloCandela_LocalGuide_Courier:
	msgbox FireOpalPuebloCandela_LocalGuide_CourierText, MSGBOX_DEFAULT
	goto FireOpalPuebloCandela_LocalGuide_End

FireOpalPuebloCandela_LocalGuide_Estela:
	msgbox FireOpalPuebloCandela_LocalGuide_EstelaText, MSGBOX_DEFAULT
	goto FireOpalPuebloCandela_LocalGuide_End

FireOpalPuebloCandela_LocalGuide_Mountains:
	msgbox FireOpalPuebloCandela_LocalGuide_MountainsText, MSGBOX_DEFAULT
	goto FireOpalPuebloCandela_LocalGuide_End

FireOpalPuebloCandela_LocalGuide_Updated:
	msgbox FireOpalPuebloCandela_LocalGuide_UpdatedText, MSGBOX_DEFAULT
FireOpalPuebloCandela_LocalGuide_End:
	release
	end

FireOpalPuebloCandela_LocalGuide_Text:
	.string "Jessie: I came from Averra.\nThe unusual energy readings\lhere remind me of home.\lVisit the research lab\lbefore you head north. I\lwill follow the coast.$"

FireOpalPuebloCandela_FieldMedic::
	lock
	faceplayer
	msgbox FireOpalPuebloCandela_FieldMedic_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FireOpalPuebloCandela_FieldMedic_End
	special HealPlayerParty
	msgbox FireOpalPuebloCandela_FieldMedic_Done, MSGBOX_DEFAULT
FireOpalPuebloCandela_FieldMedic_End:
	release
	end

FireOpalPuebloCandela_FieldMedic_Ask:
	.string "The Pokemon Center is open.\nNeed a quick field heal\lbefore heading there?$"

FireOpalPuebloCandela_FieldMedic_Done:
	.string "All your Pokemon are rested.\nTravel safely!$"

FireOpalPuebloCandela_ReturnFerry::
	lock
	faceplayer
#if FIRE_OPAL_ROSTER_ONLY
	msgbox FireOpalPuebloCandela_ReturnFerry_ClosedText, MSGBOX_DEFAULT
#else
	msgbox FireOpalPuebloCandela_ReturnFerry_Text, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FireOpalPuebloCandela_ReturnFerry_End
	closemessage
	warp MAP_LITTLEROOT_TOWN, 16, 12
	waitstate
#endif
FireOpalPuebloCandela_ReturnFerry_End:
	release
	end

FireOpalPuebloCandela_ReturnFerry_ClosedText:
	.string "The northbound ferry is\nclosed for now.$"

FireOpalPuebloCandela_ReturnFerry_Text:
	.string "Return to Littleroot Town?$"

FireOpalPuebloCandela_LocalGuide_UpdatedText:
	.string "Jessie: I heard the League\nhas a new Champion. Averra\lis still part of my past,\lbut Fire Opal has a future\lworth protecting.$"

FireOpalPuebloCandela_DirectionSign::
	msgbox FireOpalPuebloCandela_DirectionSign_Text, MSGBOX_SIGN
	end

FireOpalPuebloCandela_DirectionSign_Text:
	.string "Pueblo Candela\nNorth: Route 201\lWest: Route 209\lFerry: Closed$"

FireOpalPuebloCandela_LocalGuide_GuardianText:
	.string "Jessie: Cipher is finished.\nLaurel holds the guardian.\lThe League waits beyond it.$"

FireOpalPuebloCandela_LocalGuide_CobrizaText:
	.string "Jessie: The records point\nto Cobriza. Finish the\leight Gyms, then sail\lfrom Vigia.$"

FireOpalPuebloCandela_LocalGuide_CourierText:
	.string "Jessie: We still need the\ncargo manifest in Estela.\lReturn to the harbor.$"

FireOpalPuebloCandela_LocalGuide_EstelaText:
	.string "Jessie: The trail leads\nto Estela. Follow Route\l207 north from Ventoso.$"

FireOpalPuebloCandela_LocalGuide_MountainsText:
	.string "Jessie: The readings point\ntoward the coast. Continue\lthrough Neblina and Cantera.$"
