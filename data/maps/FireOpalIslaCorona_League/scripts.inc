FireOpalIslaCorona_League_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, FireOpalIslaCorona_League_Transition
	.byte 0

FireOpalIslaCorona_League_Transition:
	setrespawn HEAL_LOCATION_FIRE_OPAL_ISLA_CORONA
	end

FireOpalIslaCorona_League_Nurse::
	setvar VAR_0x800B, LOCALID_FIRE_OPAL_LEAGUE_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

FireOpalIslaCorona_League_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart FireOpalIslaCorona_League_Stock
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
FireOpalIslaCorona_League_Stock:
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_HYPER_POTION
	.2byte ITEM_MAX_POTION
	.2byte ITEM_FULL_RESTORE
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_REVIVE
	.2byte ITEM_MAX_REPEL
	pokemartlistend

FireOpalIslaCorona_League_Registrar::
	lock
	faceplayer
	goto_if_lt VAR_FIRE_OPAL_GYM_COUNT, 8, FireOpalIslaCorona_League_Registrar_Wait
	goto_if_not_defeated TRAINER_FIRE_OPAL_GREEVIL, FireOpalIslaCorona_League_Registrar_Wait
	goto_if_unset FLAG_FIRE_OPAL_GUARDIAN_RESOLVED, FireOpalIslaCorona_League_Registrar_Wait
	goto_if_ge VAR_FIRE_OPAL_LEAGUE_COUNT, 5, FireOpalIslaCorona_League_Registrar_Champion
	msgbox FireOpalIslaCorona_League_Registrar_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FireOpalIslaCorona_League_Registrar_End
	closemessage
	goto_if_ge VAR_FIRE_OPAL_LEAGUE_COUNT, 4, FireOpalIslaCorona_League_Registrar_Enter5
	goto_if_ge VAR_FIRE_OPAL_LEAGUE_COUNT, 3, FireOpalIslaCorona_League_Registrar_Enter4
	goto_if_ge VAR_FIRE_OPAL_LEAGUE_COUNT, 2, FireOpalIslaCorona_League_Registrar_Enter3
	goto_if_ge VAR_FIRE_OPAL_LEAGUE_COUNT, 1, FireOpalIslaCorona_League_Registrar_Enter2
	goto_if_ge VAR_FIRE_OPAL_LEAGUE_COUNT, 0, FireOpalIslaCorona_League_Registrar_Enter1
	goto FireOpalIslaCorona_League_Registrar_End

FireOpalIslaCorona_League_Registrar_Enter1:
	warp MAP_FIRE_OPAL_ISLA_CORONA_LEAGUE_ROOM1, 6, 12
	waitstate
	goto FireOpalIslaCorona_League_Registrar_End

FireOpalIslaCorona_League_Registrar_Enter2:
	warp MAP_FIRE_OPAL_ISLA_CORONA_LEAGUE_ROOM2, 6, 12
	waitstate
	goto FireOpalIslaCorona_League_Registrar_End

FireOpalIslaCorona_League_Registrar_Enter3:
	warp MAP_FIRE_OPAL_ISLA_CORONA_LEAGUE_ROOM3, 6, 12
	waitstate
	goto FireOpalIslaCorona_League_Registrar_End

FireOpalIslaCorona_League_Registrar_Enter4:
	warp MAP_FIRE_OPAL_ISLA_CORONA_LEAGUE_ROOM4, 6, 12
	waitstate
	goto FireOpalIslaCorona_League_Registrar_End

FireOpalIslaCorona_League_Registrar_Enter5:
	warp MAP_FIRE_OPAL_ISLA_CORONA_LEAGUE_ROOM5, 6, 11
	waitstate
	goto FireOpalIslaCorona_League_Registrar_End

FireOpalIslaCorona_League_Registrar_Wait:
	msgbox FireOpalIslaCorona_League_Registrar_WaitText, MSGBOX_DEFAULT
	goto FireOpalIslaCorona_League_Registrar_End

FireOpalIslaCorona_League_Registrar_Champion:
	goto_if_set FLAG_FIRE_OPAL_HOF_RECORDED, FireOpalIslaCorona_League_Registrar_Recorded
	msgbox FireOpalIslaCorona_League_Registrar_RecordAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FireOpalIslaCorona_League_Registrar_End
	closemessage
	setrespawn HEAL_LOCATION_FIRE_OPAL_ISLA_CORONA
	fadescreen FADE_TO_BLACK
	special GameClear
	end

FireOpalIslaCorona_League_Registrar_Recorded:
	msgbox FireOpalIslaCorona_League_Registrar_ChampionText, MSGBOX_DEFAULT
FireOpalIslaCorona_League_Registrar_End:
	release
	end

FireOpalIslaCorona_League_Registrar_Ask:
	.string "Ready to face your next\nLeague opponent? You can\lreturn here between matches.$"

FireOpalIslaCorona_League_Registrar_WaitText:
	.string "Earn eight regional badges,\nstop Cipher and visit the\lguardian on Laurel first.$"

FireOpalIslaCorona_League_Registrar_ChampionText:
	.string "Welcome back, Champion! Fire\nOpal celebrates your\lvictory.$"

FireOpalIslaCorona_League_Registrar_RecordAsk:
	.string "Champion! Shall we record\nyour team in the Hall of\lFame and close the journey?$"
