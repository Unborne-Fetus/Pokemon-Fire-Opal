FireOpalCiudadEspiga_Gym_MapScripts::
	.byte 0

FireOpalCiudadEspiga_Gym_Leader::
	lock
	faceplayer
	goto_if_ge VAR_FIRE_OPAL_GYM_COUNT, 2, FireOpalCiudadEspiga_Gym_Leader_Done
	goto_if_lt VAR_FIRE_OPAL_GYM_COUNT, 1, FireOpalCiudadEspiga_Gym_Leader_Wait
	trainerbattle_single TRAINER_FIRE_OPAL_GYM2, FireOpalCiudadEspiga_Gym_Leader_Intro, FireOpalCiudadEspiga_Gym_Leader_Defeat, FireOpalCiudadEspiga_Gym_Leader_Award
	goto FireOpalCiudadEspiga_Gym_Leader_Award

FireOpalCiudadEspiga_Gym_Leader_Award::
	setvar VAR_FIRE_OPAL_GYM_COUNT, 2
	message FireOpalCiudadEspiga_Gym_Leader_Badge
	waitmessage
	call Common_EventScript_PlayGymBadgeFanfare
	msgbox FireOpalCiudadEspiga_Gym_Leader_After, MSGBOX_DEFAULT
	release
	end

FireOpalCiudadEspiga_Gym_Leader_Done:
	msgbox FireOpalCiudadEspiga_Gym_Leader_After, MSGBOX_DEFAULT
	release
	end

FireOpalCiudadEspiga_Gym_Leader_Wait:
	msgbox FireOpalCiudadEspiga_Gym_Leader_WaitText, MSGBOX_DEFAULT
	release
	end

FireOpalCiudadEspiga_Gym_Leader_WaitText:
	.string "Challenge the previous\nregional Gym before facing\lme.$"

FireOpalCiudadEspiga_Gym_Leader_Intro:
	.string "IVAN: Welcome! My Grass team\nis ready. Show me what your\ljourney has taught you.$"

FireOpalCiudadEspiga_Gym_Leader_Defeat:
	.string "Your team has earned my\nrespect.$"

FireOpalCiudadEspiga_Gym_Leader_Badge:
	.string "You earned the Harvest Badge!$"

FireOpalCiudadEspiga_Gym_Leader_After:
	.string "You have earned Gym 2 of Fire\nOpal. Keep learning from your\lpartners.$"

FireOpalCiudadEspiga_Gym_Guide::
	msgbox FireOpalCiudadEspiga_Gym_GuideText, MSGBOX_NPC
	end

FireOpalCiudadEspiga_Gym_GuideText:
	.string "This is the Grass Gym. Leader\nIVAN awaits at the far end.$"

FireOpalCiudadEspiga_Gym_PracticeTrainer::
	lock
	faceplayer
	goto_if_defeated TRAINER_FIRE_OPAL_GYM_PRACTICE2, FireOpalCiudadEspiga_Gym_PracticeTrainer_Done
	goto_if_lt VAR_FIRE_OPAL_GYM_COUNT, 1, FireOpalCiudadEspiga_Gym_PracticeTrainer_Wait
	msgbox FireOpalCiudadEspiga_Gym_PracticeTrainer_Offer, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FireOpalCiudadEspiga_Gym_PracticeTrainer_End
	trainerbattle_single TRAINER_FIRE_OPAL_GYM_PRACTICE2, FireOpalCiudadEspiga_Gym_PracticeTrainer_Intro, FireOpalCiudadEspiga_Gym_PracticeTrainer_Defeat
	goto FireOpalCiudadEspiga_Gym_PracticeTrainer_Done

FireOpalCiudadEspiga_Gym_PracticeTrainer_Done:
	msgbox FireOpalCiudadEspiga_Gym_PracticeTrainer_Hint, MSGBOX_DEFAULT
	goto FireOpalCiudadEspiga_Gym_PracticeTrainer_End

FireOpalCiudadEspiga_Gym_PracticeTrainer_Wait:
	msgbox FireOpalCiudadEspiga_Gym_PracticeTrainer_WaitText, MSGBOX_DEFAULT
	goto FireOpalCiudadEspiga_Gym_PracticeTrainer_End

FireOpalCiudadEspiga_Gym_PracticeTrainer_WaitText:
	.string "Come back after earning\nthe previous Badge.$"

FireOpalCiudadEspiga_Gym_PracticeTrainer_End:
	release
	end

FireOpalCiudadEspiga_Gym_PracticeTrainer_Offer:
	.string "Want a practice battle\nbefore the leader?$"

FireOpalCiudadEspiga_Gym_PracticeTrainer_Intro:
	.string "Show me what your team\nhas learned!$"

FireOpalCiudadEspiga_Gym_PracticeTrainer_Defeat:
	.string "Nice work!$"

FireOpalCiudadEspiga_Gym_PracticeTrainer_Hint:
	.string "Grass teams dislike Fire\nand Flying moves.$"
