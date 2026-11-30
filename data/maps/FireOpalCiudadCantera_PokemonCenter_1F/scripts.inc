FireOpalCiudadCantera_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, FireOpalCiudadCantera_PokemonCenter_1F_OnTransition
	.byte 0

FireOpalCiudadCantera_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_FIRE_OPAL_CIUDAD_CANTERA
	end

FireOpalCiudadCantera_PokemonCenter_1F_Nurse::
	setvar VAR_0x800B, LOCALID_FIRE_OPAL_CIUDAD_CANTERA_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

FireOpalCiudadCantera_PokemonCenter_1F_Visitor::
	msgbox FireOpalCiudadCantera_PokemonCenter_1F_Visitor_Text, MSGBOX_NPC
	end

FireOpalCiudadCantera_PokemonCenter_1F_Visitor_Text:
	.string "Rest here before your next\njourney. The PC is available\lto every Trainer.$"
