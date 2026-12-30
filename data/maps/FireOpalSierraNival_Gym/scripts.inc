FireOpalSierraNival_Gym_MapScripts::
	.byte 0

FireOpalSierraNival_Gym_Leader::
	lock
	faceplayer
	goto_if_ge VAR_FIRE_OPAL_GYM_COUNT, 3, FireOpalSierraNival_Gym_Leader_Done
	goto_if_lt VAR_FIRE_OPAL_GYM_COUNT, 2, FireOpalSierraNival_Gym_Leader_Wait
	trainerbattle_single TRAINER_FIRE_OPAL_GYM3, FireOpalSierraNival_Gym_Leader_Intro, FireOpalSierraNival_Gym_Leader_Defeat, FireOpalSierraNival_Gym_Leader_Award
	goto FireOpalSierraNival_Gym_Leader_Award

FireOpalSierraNival_Gym_Leader_Award::
	setvar VAR_FIRE_OPAL_GYM_COUNT, 3
	message FireOpalSierraNival_Gym_Leader_Badge
	waitmessage
	call Common_EventScript_PlayGymBadgeFanfare
	msgbox FireOpalSierraNival_Gym_Leader_After, MSGBOX_DEFAULT
	release
	end

FireOpalSierraNival_Gym_Leader_Done:
	msgbox FireOpalSierraNival_Gym_Leader_After, MSGBOX_DEFAULT
	release
	end

FireOpalSierraNival_Gym_Leader_Wait:
	msgbox FireOpalSierraNival_Gym_Leader_WaitText, MSGBOX_DEFAULT
	release
	end

FireOpalSierraNival_Gym_Leader_WaitText:
	.string "Challenge the previous\nregional Gym before facing\lme.$"

FireOpalSierraNival_Gym_Leader_Intro:
	.string "NIEVES: Welcome! My alpine team\nis ready. Show me what your\ljourney has taught you.$"

FireOpalSierraNival_Gym_Leader_Defeat:
	.string "Your team has earned my\nrespect.$"

FireOpalSierraNival_Gym_Leader_Badge:
	.string "You earned the Frost Badge!$"

FireOpalSierraNival_Gym_Leader_After:
	.string "You have earned Gym 3 of Fire\nOpal. Keep learning from your\lpartners.$"

FireOpalSierraNival_Gym_Guide::
	msgbox FireOpalSierraNival_Gym_GuideText, MSGBOX_NPC
	end

FireOpalSierraNival_Gym_GuideText:
	.string "This is the Alpine Gym. Leader\nNIEVES awaits at the far end.$"

FireOpalSierraNival_Gym_PracticeTrainer::
	lock
	faceplayer
	goto_if_defeated TRAINER_FIRE_OPAL_GYM_PRACTICE3, FireOpalSierraNival_Gym_PracticeTrainer_Done
	goto_if_lt VAR_FIRE_OPAL_GYM_COUNT, 2, FireOpalSierraNival_Gym_PracticeTrainer_Wait
	msgbox FireOpalSierraNival_Gym_PracticeTrainer_Offer, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FireOpalSierraNival_Gym_PracticeTrainer_End
	trainerbattle_single TRAINER_FIRE_OPAL_GYM_PRACTICE3, FireOpalSierraNival_Gym_PracticeTrainer_Intro, FireOpalSierraNival_Gym_PracticeTrainer_Defeat
	goto FireOpalSierraNival_Gym_PracticeTrainer_Done

FireOpalSierraNival_Gym_PracticeTrainer_Done:
	msgbox FireOpalSierraNival_Gym_PracticeTrainer_Hint, MSGBOX_DEFAULT
	goto FireOpalSierraNival_Gym_PracticeTrainer_End

FireOpalSierraNival_Gym_PracticeTrainer_Wait:
	msgbox FireOpalSierraNival_Gym_PracticeTrainer_WaitText, MSGBOX_DEFAULT
	goto FireOpalSierraNival_Gym_PracticeTrainer_End

FireOpalSierraNival_Gym_PracticeTrainer_WaitText:
	.string "Come back after earning\nthe previous Badge.$"

FireOpalSierraNival_Gym_PracticeTrainer_End:
	release
	end

FireOpalSierraNival_Gym_PracticeTrainer_Offer:
	.string "Want a practice battle\nbefore the leader?$"

FireOpalSierraNival_Gym_PracticeTrainer_Intro:
	.string "Show me what your team\nhas learned!$"

FireOpalSierraNival_Gym_PracticeTrainer_Defeat:
	.string "Nice work!$"

FireOpalSierraNival_Gym_PracticeTrainer_Hint:
	.string "Ice is weak to Fire\nand Fighting moves.$"
