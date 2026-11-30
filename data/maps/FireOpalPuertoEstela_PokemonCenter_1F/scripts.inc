FireOpalPuertoEstela_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, FireOpalPuertoEstela_PokemonCenter_1F_OnTransition
	.byte 0

FireOpalPuertoEstela_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_FIRE_OPAL_PUERTO_ESTELA
	end

FireOpalPuertoEstela_PokemonCenter_1F_Nurse::
	setvar VAR_0x800B, LOCALID_FIRE_OPAL_PUERTO_ESTELA_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

FireOpalPuertoEstela_PokemonCenter_1F_Visitor::
	msgbox FireOpalPuertoEstela_PokemonCenter_1F_Visitor_Text, MSGBOX_NPC
	end

FireOpalPuertoEstela_PokemonCenter_1F_Visitor_Text:
	.string "Rest here before your next\njourney. The PC is available\lto every Trainer.$"
