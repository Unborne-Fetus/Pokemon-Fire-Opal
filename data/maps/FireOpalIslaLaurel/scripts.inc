FireOpalIslaLaurel_MapScripts::
	map_script MAP_SCRIPT_ON_RESUME, FireOpalIslaLaurel_OnResume
	.byte 0

FireOpalIslaLaurel_Ferry0::
	lock
	faceplayer
	msgbox FireOpalIslaLaurel_Ferry0_Text, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FireOpalIslaLaurel_Ferry0_Cancel
	closemessage
	warp MAP_FIRE_OPAL_ISLA_COBRIZA, 24, 20
	waitstate
	release
	end

FireOpalIslaLaurel_Ferry0_Cancel:
	release
	end

FireOpalIslaLaurel_Ferry0_Text:
	.string "Sail to Isla Cobriza?$"

FireOpalIslaLaurel_Ferry1::
	lock
	faceplayer
	goto_if_not_defeated TRAINER_FIRE_OPAL_GREEVIL, FireOpalIslaLaurel_Ferry1_Hold
	goto_if_unset FLAG_FIRE_OPAL_GUARDIAN_RESOLVED, FireOpalIslaLaurel_Ferry1_Hold
	msgbox FireOpalIslaLaurel_Ferry1_Text, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FireOpalIslaLaurel_Ferry1_Cancel
	closemessage
	warp MAP_FIRE_OPAL_ISLA_CORONA, 24, 22
	waitstate
	release
	end

FireOpalIslaLaurel_Ferry1_Cancel:
	release
	end

FireOpalIslaLaurel_Ferry1_Text:
	.string "Sail to Isla Corona?$"

FireOpalIslaLaurel_LocalGuide::
	msgbox FireOpalIslaLaurel_LocalGuide_Text, MSGBOX_NPC
	end

FireOpalIslaLaurel_LocalGuide_Text:
	.string "The guardian waits north of\nthe landing. A victory is\lenough to continue. You may\lreturn to catch it later.$"

FireOpalIslaLaurel_OnResume:
	call_if_set FLAG_SYS_CTRL_OBJ_DELETE, FireOpalIslaLaurel_RemoveCaughtGuardian
	end

FireOpalIslaLaurel_RemoveCaughtGuardian::
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_ne VAR_RESULT, B_OUTCOME_CAUGHT, Common_EventScript_NopReturn
	removeobject LOCALID_FIRE_OPAL_GUARDIAN
	return

FireOpalIslaLaurel_Guardian::
	lockall
	goto_if_not_defeated TRAINER_FIRE_OPAL_GREEVIL, FireOpalIslaLaurel_GuardianWait
	msgbox FireOpalIslaLaurel_GuardianIntro, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FireOpalIslaLaurel_GuardianEnd
	closemessage
	waitse
	playmoncry SPECIES_MINIOR_METEOR_RED, CRY_MODE_ENCOUNTER
	waitmoncry
	setwildbattle SPECIES_MINIOR_METEOR_RED, 58
	setflag FLAG_SYS_CTRL_OBJ_DELETE
	special BattleSetup_StartLegendaryBattle
	clearflag FLAG_SYS_CTRL_OBJ_DELETE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, FireOpalIslaLaurel_GuardianCaught
	goto_if_eq VAR_RESULT, B_OUTCOME_WON, FireOpalIslaLaurel_GuardianWon
	goto FireOpalIslaLaurel_GuardianEnd

FireOpalIslaLaurel_GuardianCaught:
	setflag FLAG_FIRE_OPAL_GUARDIAN_CAUGHT
	setflag FLAG_FIRE_OPAL_GUARDIAN_RESOLVED
	msgbox FireOpalIslaLaurel_GuardianCaughtText, MSGBOX_DEFAULT
	goto FireOpalIslaLaurel_GuardianEnd

FireOpalIslaLaurel_GuardianWon:
	setflag FLAG_FIRE_OPAL_GUARDIAN_RESOLVED
	msgbox FireOpalIslaLaurel_GuardianWonText, MSGBOX_DEFAULT
	goto FireOpalIslaLaurel_GuardianEnd

FireOpalIslaLaurel_GuardianWait:
	msgbox FireOpalIslaLaurel_GuardianWaitText, MSGBOX_DEFAULT

FireOpalIslaLaurel_GuardianEnd:
	releaseall
	end

FireOpalIslaLaurel_Ferry1_Hold:
	msgbox FireOpalIslaLaurel_Ferry1_HoldText, MSGBOX_DEFAULT
	release
	end

FireOpalIslaLaurel_GuardianIntro:
	.string "A radiant guardian watches\n"
	.string "over the island. Challenge\l"
	.string "Minior?$"

FireOpalIslaLaurel_GuardianCaughtText:
	.string "The guardian trusts you.\n"
	.string "The way to Corona is open.$"

FireOpalIslaLaurel_GuardianWonText:
	.string "The guardian accepts your\n"
	.string "strength. You may return\l"
	.string "to challenge it again.$"

FireOpalIslaLaurel_GuardianWaitText:
	.string "Finish the investigation\n"
	.string "on Cobriza first.$"

FireOpalIslaLaurel_Ferry1_HoldText:
	.string "Defeat or catch the island\n"
	.string "guardian before sailing\l"
	.string "to Corona.$"

FireOpalIslaLaurel_DirectionSign::
	msgbox FireOpalIslaLaurel_DirectionSign_Text, MSGBOX_SIGN
	end

FireOpalIslaLaurel_DirectionSign_Text:
	.string "Isla Laurel\nFerries: Cobriza / Corona\lGuardian sanctuary$"
