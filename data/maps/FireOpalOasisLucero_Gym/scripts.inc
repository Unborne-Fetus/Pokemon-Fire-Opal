FireOpalOasisLucero_Gym_MapScripts::
	.byte 0

FireOpalOasisLucero_Gym_Leader::
	lock
	faceplayer
	goto_if_ge VAR_FIRE_OPAL_GYM_COUNT, 1, FireOpalOasisLucero_Gym_Leader_Done
	trainerbattle_single TRAINER_FIRE_OPAL_GYM1, FireOpalOasisLucero_Gym_Leader_Intro, FireOpalOasisLucero_Gym_Leader_Defeat, FireOpalOasisLucero_Gym_Leader_Award
	goto FireOpalOasisLucero_Gym_Leader_Award

FireOpalOasisLucero_Gym_Leader_Award::
	setvar VAR_FIRE_OPAL_GYM_COUNT, 1
	message FireOpalOasisLucero_Gym_Leader_Badge
	waitmessage
	call Common_EventScript_PlayGymBadgeFanfare
	msgbox FireOpalOasisLucero_Gym_Leader_After, MSGBOX_DEFAULT
	release
	end

FireOpalOasisLucero_Gym_Leader_Done:
	msgbox FireOpalOasisLucero_Gym_Leader_After, MSGBOX_DEFAULT
	release
	end

FireOpalOasisLucero_Gym_Leader_Intro:
	.string "ALMA: Welcome! My Ground team\nis ready. Show me what your\ljourney has taught you.$"

FireOpalOasisLucero_Gym_Leader_Defeat:
	.string "Your team has earned my\nrespect.$"

FireOpalOasisLucero_Gym_Leader_Badge:
	.string "You earned the Dune Badge!$"

FireOpalOasisLucero_Gym_Leader_After:
	.string "You have earned Gym 1 of Fire\nOpal. Keep learning from your\lpartners.$"

FireOpalOasisLucero_Gym_Guide::
	msgbox FireOpalOasisLucero_Gym_GuideText, MSGBOX_NPC
	end

FireOpalOasisLucero_Gym_GuideText:
	.string "This is the Ground Gym.\nLeader ALMA awaits at the far\lend.$"
