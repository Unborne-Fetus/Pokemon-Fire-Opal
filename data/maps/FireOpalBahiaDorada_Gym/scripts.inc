FireOpalBahiaDorada_Gym_MapScripts::
	.byte 0

FireOpalBahiaDorada_Gym_Leader::
	lock
	faceplayer
	goto_if_ge VAR_FIRE_OPAL_GYM_COUNT, 6, FireOpalBahiaDorada_Gym_Leader_Done
	goto_if_lt VAR_FIRE_OPAL_GYM_COUNT, 5, FireOpalBahiaDorada_Gym_Leader_Wait
	trainerbattle_single TRAINER_FIRE_OPAL_GYM6, FireOpalBahiaDorada_Gym_Leader_Intro, FireOpalBahiaDorada_Gym_Leader_Defeat, FireOpalBahiaDorada_Gym_Leader_Award
	goto FireOpalBahiaDorada_Gym_Leader_Award

FireOpalBahiaDorada_Gym_Leader_Award::
	setvar VAR_FIRE_OPAL_GYM_COUNT, 6
	message FireOpalBahiaDorada_Gym_Leader_Badge
	waitmessage
	call Common_EventScript_PlayGymBadgeFanfare
	msgbox FireOpalBahiaDorada_Gym_Leader_After, MSGBOX_DEFAULT
	release
	end

FireOpalBahiaDorada_Gym_Leader_Done:
	msgbox FireOpalBahiaDorada_Gym_Leader_After, MSGBOX_DEFAULT
	release
	end

FireOpalBahiaDorada_Gym_Leader_Wait:
	msgbox FireOpalBahiaDorada_Gym_Leader_WaitText, MSGBOX_DEFAULT
	release
	end

FireOpalBahiaDorada_Gym_Leader_WaitText:
	.string "Challenge the previous\nregional Gym before facing\lme.$"

FireOpalBahiaDorada_Gym_Leader_Intro:
	.string "MARINA: Welcome! My Water\nteam is ready. Show me what\lyour journey has taught you.$"

FireOpalBahiaDorada_Gym_Leader_Defeat:
	.string "Your team has earned my\nrespect.$"

FireOpalBahiaDorada_Gym_Leader_Badge:
	.string "You earned the Tide Badge!$"

FireOpalBahiaDorada_Gym_Leader_After:
	.string "You have earned Gym 6 of Fire\nOpal. Keep learning from your\lpartners.$"

FireOpalBahiaDorada_Gym_Guide::
	msgbox FireOpalBahiaDorada_Gym_GuideText, MSGBOX_NPC
	end

FireOpalBahiaDorada_Gym_GuideText:
	.string "This is the Water Gym. Leader\nMARINA awaits at the far end.$"
