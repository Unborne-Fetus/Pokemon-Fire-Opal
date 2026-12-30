FireOpalCiudadObsidia_Gym_MapScripts::
	.byte 0

FireOpalCiudadObsidia_Gym_Leader::
	lock
	faceplayer
	goto_if_ge VAR_FIRE_OPAL_GYM_COUNT, 8, FireOpalCiudadObsidia_Gym_Leader_Done
	goto_if_lt VAR_FIRE_OPAL_GYM_COUNT, 7, FireOpalCiudadObsidia_Gym_Leader_Wait
	trainerbattle_single TRAINER_FIRE_OPAL_GYM8, FireOpalCiudadObsidia_Gym_Leader_Intro, FireOpalCiudadObsidia_Gym_Leader_Defeat, FireOpalCiudadObsidia_Gym_Leader_Award
	goto FireOpalCiudadObsidia_Gym_Leader_Award

FireOpalCiudadObsidia_Gym_Leader_Award::
	setvar VAR_FIRE_OPAL_GYM_COUNT, 8
	message FireOpalCiudadObsidia_Gym_Leader_Badge
	waitmessage
	call Common_EventScript_PlayGymBadgeFanfare
	msgbox FireOpalCiudadObsidia_Gym_Leader_After, MSGBOX_DEFAULT
	release
	end

FireOpalCiudadObsidia_Gym_Leader_Done:
	msgbox FireOpalCiudadObsidia_Gym_Leader_After, MSGBOX_DEFAULT
	release
	end

FireOpalCiudadObsidia_Gym_Leader_Wait:
	msgbox FireOpalCiudadObsidia_Gym_Leader_WaitText, MSGBOX_DEFAULT
	release
	end

FireOpalCiudadObsidia_Gym_Leader_WaitText:
	.string "Challenge the previous\nregional Gym before facing\lme.$"

FireOpalCiudadObsidia_Gym_Leader_Intro:
	.string "SANTIAGO: Welcome! My armored\nteam is ready. Show me what\lyour journey has taught you.$"

FireOpalCiudadObsidia_Gym_Leader_Defeat:
	.string "Your team has earned my\nrespect.$"

FireOpalCiudadObsidia_Gym_Leader_Badge:
	.string "You earned the Forge Badge!$"

FireOpalCiudadObsidia_Gym_Leader_After:
	.string "You have earned Gym 8 of Fire\nOpal. Keep learning from your\lpartners.$"

FireOpalCiudadObsidia_Gym_Guide::
	msgbox FireOpalCiudadObsidia_Gym_GuideText, MSGBOX_NPC
	end

FireOpalCiudadObsidia_Gym_GuideText:
	.string "This is the Armor Gym. Leader\nSANTIAGO awaits at the far\lend.$"

FireOpalCiudadObsidia_Gym_PracticeTrainer::
	lock
	faceplayer
	goto_if_defeated TRAINER_FIRE_OPAL_GYM_PRACTICE8, FireOpalCiudadObsidia_Gym_PracticeTrainer_Done
	goto_if_lt VAR_FIRE_OPAL_GYM_COUNT, 7, FireOpalCiudadObsidia_Gym_PracticeTrainer_Wait
	msgbox FireOpalCiudadObsidia_Gym_PracticeTrainer_Offer, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FireOpalCiudadObsidia_Gym_PracticeTrainer_End
	trainerbattle_single TRAINER_FIRE_OPAL_GYM_PRACTICE8, FireOpalCiudadObsidia_Gym_PracticeTrainer_Intro, FireOpalCiudadObsidia_Gym_PracticeTrainer_Defeat
	goto FireOpalCiudadObsidia_Gym_PracticeTrainer_Done

FireOpalCiudadObsidia_Gym_PracticeTrainer_Done:
	msgbox FireOpalCiudadObsidia_Gym_PracticeTrainer_Hint, MSGBOX_DEFAULT
	goto FireOpalCiudadObsidia_Gym_PracticeTrainer_End

FireOpalCiudadObsidia_Gym_PracticeTrainer_Wait:
	msgbox FireOpalCiudadObsidia_Gym_PracticeTrainer_WaitText, MSGBOX_DEFAULT
	goto FireOpalCiudadObsidia_Gym_PracticeTrainer_End

FireOpalCiudadObsidia_Gym_PracticeTrainer_WaitText:
	.string "Come back after earning\nthe previous Badge.$"

FireOpalCiudadObsidia_Gym_PracticeTrainer_End:
	release
	end

FireOpalCiudadObsidia_Gym_PracticeTrainer_Offer:
	.string "Want a practice battle\nbefore the leader?$"

FireOpalCiudadObsidia_Gym_PracticeTrainer_Intro:
	.string "Show me what your team\nhas learned!$"

FireOpalCiudadObsidia_Gym_PracticeTrainer_Defeat:
	.string "Nice work!$"

FireOpalCiudadObsidia_Gym_PracticeTrainer_Hint:
	.string "Armored Pokemon can be\nchallenged with Fighting.$"
