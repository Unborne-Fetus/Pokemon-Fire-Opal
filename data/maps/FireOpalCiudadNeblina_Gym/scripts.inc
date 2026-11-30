FireOpalCiudadNeblina_Gym_MapScripts::
	.byte 0

FireOpalCiudadNeblina_Gym_Leader::
	lock
	faceplayer
	goto_if_ge VAR_FIRE_OPAL_GYM_COUNT, 4, FireOpalCiudadNeblina_Gym_Leader_Done
	goto_if_lt VAR_FIRE_OPAL_GYM_COUNT, 3, FireOpalCiudadNeblina_Gym_Leader_Wait
	trainerbattle_single TRAINER_FIRE_OPAL_GYM4, FireOpalCiudadNeblina_Gym_Leader_Intro, FireOpalCiudadNeblina_Gym_Leader_Defeat, FireOpalCiudadNeblina_Gym_Leader_Award
	goto FireOpalCiudadNeblina_Gym_Leader_Award

FireOpalCiudadNeblina_Gym_Leader_Award::
	setvar VAR_FIRE_OPAL_GYM_COUNT, 4
	message FireOpalCiudadNeblina_Gym_Leader_Badge
	waitmessage
	call Common_EventScript_PlayGymBadgeFanfare
	msgbox FireOpalCiudadNeblina_Gym_Leader_After, MSGBOX_DEFAULT
	release
	end

FireOpalCiudadNeblina_Gym_Leader_Done:
	msgbox FireOpalCiudadNeblina_Gym_Leader_After, MSGBOX_DEFAULT
	release
	end

FireOpalCiudadNeblina_Gym_Leader_Wait:
	msgbox FireOpalCiudadNeblina_Gym_Leader_WaitText, MSGBOX_DEFAULT
	release
	end

FireOpalCiudadNeblina_Gym_Leader_WaitText:
	.string "Challenge the previous\nregional Gym before facing\lme.$"

FireOpalCiudadNeblina_Gym_Leader_Intro:
	.string "LINA: Welcome! My Flying team\nis ready. Show me what your\ljourney has taught you.$"

FireOpalCiudadNeblina_Gym_Leader_Defeat:
	.string "Your team has earned my\nrespect.$"

FireOpalCiudadNeblina_Gym_Leader_Badge:
	.string "You earned the Cloud Badge!$"

FireOpalCiudadNeblina_Gym_Leader_After:
	.string "You have earned Gym 4 of Fire\nOpal. Keep learning from your\lpartners.$"

FireOpalCiudadNeblina_Gym_Guide::
	msgbox FireOpalCiudadNeblina_Gym_GuideText, MSGBOX_NPC
	end

FireOpalCiudadNeblina_Gym_GuideText:
	.string "This is the Flying Gym.\nLeader LINA awaits at the far\lend.$"

FireOpalCiudadNeblina_Gym_PracticeTrainer::
	lock
	faceplayer
	goto_if_defeated TRAINER_FIRE_OPAL_GYM_PRACTICE4, FireOpalCiudadNeblina_Gym_PracticeTrainer_Done
	goto_if_lt VAR_FIRE_OPAL_GYM_COUNT, 3, FireOpalCiudadNeblina_Gym_PracticeTrainer_Wait
	msgbox FireOpalCiudadNeblina_Gym_PracticeTrainer_Offer, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FireOpalCiudadNeblina_Gym_PracticeTrainer_End
	trainerbattle_single TRAINER_FIRE_OPAL_GYM_PRACTICE4, FireOpalCiudadNeblina_Gym_PracticeTrainer_Intro, FireOpalCiudadNeblina_Gym_PracticeTrainer_Defeat
	goto FireOpalCiudadNeblina_Gym_PracticeTrainer_Done

FireOpalCiudadNeblina_Gym_PracticeTrainer_Done:
	msgbox FireOpalCiudadNeblina_Gym_PracticeTrainer_Hint, MSGBOX_DEFAULT
	goto FireOpalCiudadNeblina_Gym_PracticeTrainer_End

FireOpalCiudadNeblina_Gym_PracticeTrainer_Wait:
	msgbox FireOpalCiudadNeblina_Gym_PracticeTrainer_WaitText, MSGBOX_DEFAULT
	goto FireOpalCiudadNeblina_Gym_PracticeTrainer_End

FireOpalCiudadNeblina_Gym_PracticeTrainer_WaitText:
	.string "Come back after earning\nthe previous Badge.$"

FireOpalCiudadNeblina_Gym_PracticeTrainer_End:
	release
	end

FireOpalCiudadNeblina_Gym_PracticeTrainer_Offer:
	.string "Want a practice battle\nbefore the leader?$"

FireOpalCiudadNeblina_Gym_PracticeTrainer_Intro:
	.string "Show me what your team\nhas learned!$"

FireOpalCiudadNeblina_Gym_PracticeTrainer_Defeat:
	.string "Nice work!$"

FireOpalCiudadNeblina_Gym_PracticeTrainer_Hint:
	.string "Electric and Rock moves\nare useful against Flying.$"
