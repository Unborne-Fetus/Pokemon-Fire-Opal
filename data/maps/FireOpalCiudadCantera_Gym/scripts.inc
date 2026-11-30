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
	release
	end

FireOpalCiudadCantera_Gym_Leader_Done:
	msgbox FireOpalCiudadCantera_Gym_Leader_After, MSGBOX_DEFAULT
	release
	end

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
