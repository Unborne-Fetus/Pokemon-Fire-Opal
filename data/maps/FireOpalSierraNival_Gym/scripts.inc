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
	.string "NIEVES: Welcome! My Ice team\nis ready. Show me what your\ljourney has taught you.$"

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
	.string "This is the Ice Gym. Leader\nNIEVES awaits at the far end.$"
