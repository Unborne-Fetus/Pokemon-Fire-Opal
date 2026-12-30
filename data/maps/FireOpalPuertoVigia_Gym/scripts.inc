FireOpalPuertoVigia_Gym_MapScripts::
	.byte 0

FireOpalPuertoVigia_Gym_Leader::
	lock
	faceplayer
	goto_if_ge VAR_FIRE_OPAL_GYM_COUNT, 7, FireOpalPuertoVigia_Gym_Leader_Done
	goto_if_lt VAR_FIRE_OPAL_GYM_COUNT, 6, FireOpalPuertoVigia_Gym_Leader_Wait
	trainerbattle_single TRAINER_FIRE_OPAL_GYM7, FireOpalPuertoVigia_Gym_Leader_Intro, FireOpalPuertoVigia_Gym_Leader_Defeat, FireOpalPuertoVigia_Gym_Leader_Award
	goto FireOpalPuertoVigia_Gym_Leader_Award

FireOpalPuertoVigia_Gym_Leader_Award::
	setvar VAR_FIRE_OPAL_GYM_COUNT, 7
	message FireOpalPuertoVigia_Gym_Leader_Badge
	waitmessage
	call Common_EventScript_PlayGymBadgeFanfare
	msgbox FireOpalPuertoVigia_Gym_Leader_After, MSGBOX_DEFAULT
	release
	end

FireOpalPuertoVigia_Gym_Leader_Done:
	msgbox FireOpalPuertoVigia_Gym_Leader_After, MSGBOX_DEFAULT
	release
	end

FireOpalPuertoVigia_Gym_Leader_Wait:
	msgbox FireOpalPuertoVigia_Gym_Leader_WaitText, MSGBOX_DEFAULT
	release
	end

FireOpalPuertoVigia_Gym_Leader_WaitText:
	.string "Challenge the previous\nregional Gym before facing\lme.$"

FireOpalPuertoVigia_Gym_Leader_Intro:
	.string "DIEGO: Welcome! My coastal\nteam is ready. Show me what\lyour journey has taught you.$"

FireOpalPuertoVigia_Gym_Leader_Defeat:
	.string "Your team has earned my\nrespect.$"

FireOpalPuertoVigia_Gym_Leader_Badge:
	.string "You earned the Beacon Badge!$"

FireOpalPuertoVigia_Gym_Leader_After:
	.string "You have earned Gym 7 of Fire\nOpal. Keep learning from your\lpartners.$"

FireOpalPuertoVigia_Gym_Guide::
	msgbox FireOpalPuertoVigia_Gym_GuideText, MSGBOX_NPC
	end

FireOpalPuertoVigia_Gym_GuideText:
	.string "This is the Harbor Gym.\nLeader DIEGO awaits at the\lfar end.$"

FireOpalPuertoVigia_Gym_PracticeTrainer::
	lock
	faceplayer
	goto_if_defeated TRAINER_FIRE_OPAL_GYM_PRACTICE7, FireOpalPuertoVigia_Gym_PracticeTrainer_Done
	goto_if_lt VAR_FIRE_OPAL_GYM_COUNT, 6, FireOpalPuertoVigia_Gym_PracticeTrainer_Wait
	msgbox FireOpalPuertoVigia_Gym_PracticeTrainer_Offer, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FireOpalPuertoVigia_Gym_PracticeTrainer_End
	trainerbattle_single TRAINER_FIRE_OPAL_GYM_PRACTICE7, FireOpalPuertoVigia_Gym_PracticeTrainer_Intro, FireOpalPuertoVigia_Gym_PracticeTrainer_Defeat
	goto FireOpalPuertoVigia_Gym_PracticeTrainer_Done

FireOpalPuertoVigia_Gym_PracticeTrainer_Done:
	msgbox FireOpalPuertoVigia_Gym_PracticeTrainer_Hint, MSGBOX_DEFAULT
	goto FireOpalPuertoVigia_Gym_PracticeTrainer_End

FireOpalPuertoVigia_Gym_PracticeTrainer_Wait:
	msgbox FireOpalPuertoVigia_Gym_PracticeTrainer_WaitText, MSGBOX_DEFAULT
	goto FireOpalPuertoVigia_Gym_PracticeTrainer_End

FireOpalPuertoVigia_Gym_PracticeTrainer_WaitText:
	.string "Come back after earning\nthe previous Badge.$"

FireOpalPuertoVigia_Gym_PracticeTrainer_End:
	release
	end

FireOpalPuertoVigia_Gym_PracticeTrainer_Offer:
	.string "Want a practice battle\nbefore the leader?$"

FireOpalPuertoVigia_Gym_PracticeTrainer_Intro:
	.string "Show me what your team\nhas learned!$"

FireOpalPuertoVigia_Gym_PracticeTrainer_Defeat:
	.string "Nice work!$"

FireOpalPuertoVigia_Gym_PracticeTrainer_Hint:
	.string "Coastal teams bring\nmany different attacks.$"
