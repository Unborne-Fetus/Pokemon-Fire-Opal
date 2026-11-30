FireOpalIslaCorona_LeagueRoom1_MapScripts::
	.byte 0

FireOpalIslaCorona_LeagueRoom1_Opponent::
	lock
	faceplayer
	goto_if_lt VAR_FIRE_OPAL_GYM_COUNT, 8, FireOpalIslaCorona_LeagueRoom1_Opponent_Wait
	goto_if_not_defeated TRAINER_FIRE_OPAL_GREEVIL, FireOpalIslaCorona_LeagueRoom1_Opponent_Wait
	goto_if_unset FLAG_FIRE_OPAL_GUARDIAN_RESOLVED, FireOpalIslaCorona_LeagueRoom1_Opponent_Wait
	goto_if_ge VAR_FIRE_OPAL_LEAGUE_COUNT, 1, FireOpalIslaCorona_LeagueRoom1_Opponent_Done
	trainerbattle_single TRAINER_FIRE_OPAL_LEAGUE1, FireOpalIslaCorona_LeagueRoom1_Opponent_Intro, FireOpalIslaCorona_LeagueRoom1_Opponent_Defeat, FireOpalIslaCorona_LeagueRoom1_Opponent_Award
	goto FireOpalIslaCorona_LeagueRoom1_Opponent_Award

FireOpalIslaCorona_LeagueRoom1_Opponent_Award::
	setvar VAR_FIRE_OPAL_LEAGUE_COUNT, 1
	goto FireOpalIslaCorona_LeagueRoom1_Opponent_Done

FireOpalIslaCorona_LeagueRoom1_Opponent_Done:
	msgbox FireOpalIslaCorona_LeagueRoom1_Opponent_Advance, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FireOpalIslaCorona_LeagueRoom1_Opponent_End
	closemessage
	warp MAP_FIRE_OPAL_ISLA_CORONA_LEAGUE_ROOM2, 6, 12
	waitstate
	goto FireOpalIslaCorona_LeagueRoom1_Opponent_End

FireOpalIslaCorona_LeagueRoom1_Opponent_Wait:
	msgbox FireOpalIslaCorona_LeagueRoom1_Opponent_WaitText, MSGBOX_DEFAULT
FireOpalIslaCorona_LeagueRoom1_Opponent_End:
	release
	end

FireOpalIslaCorona_LeagueRoom1_Opponent_Intro:
	.string "RAMON: My Dark team will\ntest everything you learned\lon your journey.$"

FireOpalIslaCorona_LeagueRoom1_Opponent_Defeat:
	.string "You have earned this\nvictory.$"

FireOpalIslaCorona_LeagueRoom1_Opponent_WaitText:
	.string "Complete the previous stages\nof the regional challenge\lfirst.$"

FireOpalIslaCorona_LeagueRoom1_Opponent_Advance:
	.string "You have passed my\nchallenge. Continue to the\lnext chamber?$"
