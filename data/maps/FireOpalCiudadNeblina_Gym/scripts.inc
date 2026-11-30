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
