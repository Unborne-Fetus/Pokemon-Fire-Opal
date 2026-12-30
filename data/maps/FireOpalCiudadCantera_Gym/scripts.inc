FireOpalCiudadCantera_Gym_MapScripts::
	.byte 0

FireOpalCiudadCantera_Gym_Leader::
	lock
	faceplayer
	goto_if_ge VAR_FIRE_OPAL_GYM_COUNT, 5, FireOpalCiudadCantera_Gym_Leader_Done
	goto_if_lt VAR_FIRE_OPAL_GYM_COUNT, 4, FireOpalCiudadCantera_Gym_Leader_Wait
	trainerbattle_single TRAINER_FIRE_OPAL_GYM5, FireOpalCiudadCantera_Gym_Leader_Intro, FireOpalCiudadCantera_Gym_Leader_Defeat, FireOpalCiudadCantera_Gym_Leader_Award
	goto FireOpalCiudadCantera_Gym_Leader_Award

FireOpalCiudadCantera_Gym_Leader_Award::
	setvar VAR_FIRE_OPAL_GYM_COUNT, 5
	message FireOpalCiudadCantera_Gym_Leader_Badge
	waitmessage
	call Common_EventScript_PlayGymBadgeFanfare
	msgbox FireOpalCiudadCantera_Gym_Leader_After, MSGBOX_DEFAULT
	call FireOpalCiudadCantera_Gym_Leader_SurfGift
	release
	end

FireOpalCiudadCantera_Gym_Leader_Done:
	msgbox FireOpalCiudadCantera_Gym_Leader_After, MSGBOX_DEFAULT
	call FireOpalCiudadCantera_Gym_Leader_SurfGift
	release
	end

FireOpalCiudadCantera_Gym_Leader_SurfGift:
	checkitem ITEM_HM_SURF, 1
	goto_if_eq VAR_RESULT, TRUE, Common_EventScript_NopReturn
	checkitemspace ITEM_HM_SURF, 1
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_NopReturn
	msgbox FireOpalCiudadCantera_Gym_Leader_SurfGiftText, MSGBOX_DEFAULT
	giveitem ITEM_HM_SURF
	return

FireOpalCiudadCantera_Gym_Leader_SurfGiftText:
	.string "Use Surf to explore the waters\nof Bahia Dorada and the coast.$"

FireOpalCiudadCantera_Gym_Leader_Wait:
	msgbox FireOpalCiudadCantera_Gym_Leader_WaitText, MSGBOX_DEFAULT
	release
	end

FireOpalCiudadCantera_Gym_Leader_WaitText:
	.string "Challenge the previous\nregional Gym before facing\lme.$"

FireOpalCiudadCantera_Gym_Leader_Intro:
	.string "MARCOS: Welcome! My Rock team\nis ready. Show me what your\ljourney has taught you.$"

FireOpalCiudadCantera_Gym_Leader_Defeat:
	.string "Your team has earned my\nrespect.$"

FireOpalCiudadCantera_Gym_Leader_Badge:
	.string "You earned the Cantera Badge!$"

FireOpalCiudadCantera_Gym_Leader_After:
	.string "You have earned Gym 5 of Fire\nOpal. Keep learning from your\lpartners.$"

FireOpalCiudadCantera_Gym_Guide::
	msgbox FireOpalCiudadCantera_Gym_GuideText, MSGBOX_NPC
	end

FireOpalCiudadCantera_Gym_GuideText:
	.string "This is the Rock Gym. Leader\nMARCOS awaits at the far end.$"

FireOpalCiudadCantera_Gym_PracticeTrainer::
	lock
	faceplayer
	goto_if_defeated TRAINER_FIRE_OPAL_GYM_PRACTICE5, FireOpalCiudadCantera_Gym_PracticeTrainer_Done
	goto_if_lt VAR_FIRE_OPAL_GYM_COUNT, 4, FireOpalCiudadCantera_Gym_PracticeTrainer_Wait
	msgbox FireOpalCiudadCantera_Gym_PracticeTrainer_Offer, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FireOpalCiudadCantera_Gym_PracticeTrainer_End
	trainerbattle_single TRAINER_FIRE_OPAL_GYM_PRACTICE5, FireOpalCiudadCantera_Gym_PracticeTrainer_Intro, FireOpalCiudadCantera_Gym_PracticeTrainer_Defeat
	goto FireOpalCiudadCantera_Gym_PracticeTrainer_Done

FireOpalCiudadCantera_Gym_PracticeTrainer_Done:
	msgbox FireOpalCiudadCantera_Gym_PracticeTrainer_Hint, MSGBOX_DEFAULT
	goto FireOpalCiudadCantera_Gym_PracticeTrainer_End

FireOpalCiudadCantera_Gym_PracticeTrainer_Wait:
	msgbox FireOpalCiudadCantera_Gym_PracticeTrainer_WaitText, MSGBOX_DEFAULT
	goto FireOpalCiudadCantera_Gym_PracticeTrainer_End

FireOpalCiudadCantera_Gym_PracticeTrainer_WaitText:
	.string "Come back after earning\nthe previous Badge.$"

FireOpalCiudadCantera_Gym_PracticeTrainer_End:
	release
	end

FireOpalCiudadCantera_Gym_PracticeTrainer_Offer:
	.string "Want a practice battle\nbefore the leader?$"

FireOpalCiudadCantera_Gym_PracticeTrainer_Intro:
	.string "Show me what your team\nhas learned!$"

FireOpalCiudadCantera_Gym_PracticeTrainer_Defeat:
	.string "Nice work!$"

FireOpalCiudadCantera_Gym_PracticeTrainer_Hint:
	.string "Rock types fear Water\nand Ground moves.$"
