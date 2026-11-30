FireOpalIslaCorona_LeagueRoom5_MapScripts::
	.byte 0

FireOpalIslaCorona_LeagueRoom5_Opponent::
	lock
	faceplayer
	goto_if_lt VAR_FIRE_OPAL_GYM_COUNT, 8, FireOpalIslaCorona_LeagueRoom5_Opponent_Wait
	goto_if_not_defeated TRAINER_FIRE_OPAL_GREEVIL, FireOpalIslaCorona_LeagueRoom5_Opponent_Wait
	goto_if_unset FLAG_FIRE_OPAL_GUARDIAN_RESOLVED, FireOpalIslaCorona_LeagueRoom5_Opponent_Wait
	goto_if_lt VAR_FIRE_OPAL_LEAGUE_COUNT, 4, FireOpalIslaCorona_LeagueRoom5_Opponent_Wait
	goto_if_ge VAR_FIRE_OPAL_LEAGUE_COUNT, 5, FireOpalIslaCorona_LeagueRoom5_Opponent_Done
	trainerbattle_single TRAINER_FIRE_OPAL_LEAGUE5, FireOpalIslaCorona_LeagueRoom5_Opponent_Intro, FireOpalIslaCorona_LeagueRoom5_Opponent_Defeat, FireOpalIslaCorona_LeagueRoom5_Opponent_Award
	goto FireOpalIslaCorona_LeagueRoom5_Opponent_Award

FireOpalIslaCorona_LeagueRoom5_Opponent_Award::
	setvar VAR_FIRE_OPAL_LEAGUE_COUNT, 5
	playfanfare MUS_OBTAIN_BADGE
	msgbox FireOpalIslaCorona_LeagueRoom5_Opponent_Victory, MSGBOX_DEFAULT
	waitfanfare
	goto FireOpalIslaCorona_LeagueRoom5_Opponent_End

FireOpalIslaCorona_LeagueRoom5_Opponent_Done:
	msgbox FireOpalIslaCorona_LeagueRoom5_Opponent_Victory, MSGBOX_DEFAULT
	goto FireOpalIslaCorona_LeagueRoom5_Opponent_End

FireOpalIslaCorona_LeagueRoom5_Opponent_Wait:
	msgbox FireOpalIslaCorona_LeagueRoom5_Opponent_WaitText, MSGBOX_DEFAULT
FireOpalIslaCorona_LeagueRoom5_Opponent_End:
	release
	end

FireOpalIslaCorona_LeagueRoom5_Opponent_Intro:
	.string "VALERIA: Every place in Fire\nOpal has shaped my team.\lShow me the bonds you have\lmade.$"

FireOpalIslaCorona_LeagueRoom5_Opponent_Defeat:
	.string "You have earned this\nvictory.$"

FireOpalIslaCorona_LeagueRoom5_Opponent_WaitText:
	.string "Complete the previous stages\nof the regional challenge\lfirst.$"

FireOpalIslaCorona_LeagueRoom5_Opponent_Victory:
	.string "You are Fire Opal Champion!\nVisit the League registrar\lto record your winning team\lin the Hall of Fame.$"
