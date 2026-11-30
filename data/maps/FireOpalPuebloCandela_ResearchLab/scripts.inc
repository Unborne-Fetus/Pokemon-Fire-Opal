FireOpalPuebloCandela_ResearchLab_MapScripts::
	.byte 0

FireOpalPuebloCandela_ResearchLab_Professor::
	lock
	faceplayer
	goto_if_ge VAR_FIRE_OPAL_LEAGUE_COUNT, 5, FireOpalPuebloCandela_ResearchLab_Professor_Champion
	goto_if_defeated TRAINER_FIRE_OPAL_GREEVIL, FireOpalPuebloCandela_ResearchLab_Professor_Victory
	goto_if_ge VAR_FIRE_OPAL_STORY, 1, FireOpalPuebloCandela_ResearchLab_Professor_Cipher
	msgbox FireOpalPuebloCandela_ResearchLab_Professor_Intro, MSGBOX_DEFAULT
	goto FireOpalPuebloCandela_ResearchLab_Professor_End

FireOpalPuebloCandela_ResearchLab_Professor_Champion:
	msgbox FireOpalPuebloCandela_ResearchLab_Professor_ChampionText, MSGBOX_DEFAULT
	goto FireOpalPuebloCandela_ResearchLab_Professor_End

FireOpalPuebloCandela_ResearchLab_Professor_Victory:
	msgbox FireOpalPuebloCandela_ResearchLab_Professor_VictoryText, MSGBOX_DEFAULT
	goto FireOpalPuebloCandela_ResearchLab_Professor_End

FireOpalPuebloCandela_ResearchLab_Professor_Cipher:
	msgbox FireOpalPuebloCandela_ResearchLab_Professor_CipherText, MSGBOX_DEFAULT
	goto FireOpalPuebloCandela_ResearchLab_Professor_End

FireOpalPuebloCandela_ResearchLab_Professor_End:
	release
	end

FireOpalPuebloCandela_ResearchLab_Professor_Intro:
	.string "Professor: Welcome to our\nfield station! Study the\lPokemon of Fire Opal as you\ltravel. The eight Gyms mark\lthe path to the island\lLeague. Jessie is\linvestigating strange\lreadings from the coast.$"

FireOpalPuebloCandela_ResearchLab_Professor_CipherText:
	.string "Professor: Jessie sent word\nfrom Estela. The readings\lmatch the equipment in the\lshipment records. Keep the\lPokemon safe.$"

FireOpalPuebloCandela_ResearchLab_Professor_VictoryText:
	.string "Professor: The strange\nreadings have faded since\lCobriza. The Laurel\lsanctuary should be peaceful\lagain.$"

FireOpalPuebloCandela_ResearchLab_Professor_ChampionText:
	.string "Professor: Champion! The\nnotes you gathered on your\ljourney will help our field\lstation protect these\lhabitats.$"

FireOpalPuebloCandela_ResearchLab_Researcher::
	msgbox FireOpalPuebloCandela_ResearchLab_ResearcherText, MSGBOX_NPC
	end

FireOpalPuebloCandela_ResearchLab_ResearcherText:
	.string "The desert, mountains and\ncoastal forests all have\ldistinct Pokemon\lpopulations. Take notes on\lthe optional routes, too.$"
