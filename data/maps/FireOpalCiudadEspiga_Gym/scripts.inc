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
