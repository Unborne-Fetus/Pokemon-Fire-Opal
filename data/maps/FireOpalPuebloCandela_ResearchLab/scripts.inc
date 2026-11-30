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
	lock
	faceplayer
	goto_if_set FLAG_FIRE_OPAL_FIELD_SURVEY_REWARD, FireOpalPuebloCandela_ResearchLab_Researcher_Done
	goto_if_not_defeated TRAINER_FIRE_OPAL_ROUTE209, FireOpalPuebloCandela_ResearchLab_Researcher_Route209
	goto_if_not_defeated TRAINER_FIRE_OPAL_ROUTE210, FireOpalPuebloCandela_ResearchLab_Researcher_Route210
	goto_if_not_defeated TRAINER_FIRE_OPAL_ROUTE211, FireOpalPuebloCandela_ResearchLab_Researcher_Route211
	goto_if_not_defeated TRAINER_FIRE_OPAL_ROUTE212, FireOpalPuebloCandela_ResearchLab_Researcher_Route212
	msgbox FireOpalPuebloCandela_ResearchLab_Researcher_RewardText, MSGBOX_DEFAULT
	giveitem ITEM_RARE_CANDY, 3
	goto_if_eq VAR_RESULT, FALSE, FireOpalPuebloCandela_ResearchLab_Researcher_Full
	setflag FLAG_FIRE_OPAL_FIELD_SURVEY_REWARD
	goto FireOpalPuebloCandela_ResearchLab_Researcher_Done

FireOpalPuebloCandela_ResearchLab_Researcher_Route209:
	msgbox FireOpalPuebloCandela_ResearchLab_Researcher_Route209Text, MSGBOX_DEFAULT
	goto FireOpalPuebloCandela_ResearchLab_Researcher_End

FireOpalPuebloCandela_ResearchLab_Researcher_Route210:
	msgbox FireOpalPuebloCandela_ResearchLab_Researcher_Route210Text, MSGBOX_DEFAULT
	goto FireOpalPuebloCandela_ResearchLab_Researcher_End

FireOpalPuebloCandela_ResearchLab_Researcher_Route211:
	msgbox FireOpalPuebloCandela_ResearchLab_Researcher_Route211Text, MSGBOX_DEFAULT
	goto FireOpalPuebloCandela_ResearchLab_Researcher_End

FireOpalPuebloCandela_ResearchLab_Researcher_Route212:
	msgbox FireOpalPuebloCandela_ResearchLab_Researcher_Route212Text, MSGBOX_DEFAULT
	goto FireOpalPuebloCandela_ResearchLab_Researcher_End

FireOpalPuebloCandela_ResearchLab_Researcher_Full:
	msgbox FireOpalPuebloCandela_ResearchLab_Researcher_FullText, MSGBOX_DEFAULT
	goto FireOpalPuebloCandela_ResearchLab_Researcher_End

FireOpalPuebloCandela_ResearchLab_Researcher_Done:
	msgbox FireOpalPuebloCandela_ResearchLab_Researcher_DoneText, MSGBOX_DEFAULT
FireOpalPuebloCandela_ResearchLab_Researcher_End:
	release
	end

FireOpalPuebloCandela_ResearchLab_Researcher_Route209Text:
	.string "Our field survey needs data\nfrom four side trails.\lFirst, test your team with\lNico on Route 209, west of\lCandela.$"

FireOpalPuebloCandela_ResearchLab_Researcher_Route210Text:
	.string "Next, meet Hiker Pablo on\nRoute 210, north of Nival.$"

FireOpalPuebloCandela_ResearchLab_Researcher_Route211Text:
	.string "Next, battle Sofia on Route\n211, east of Puerto Estela.$"

FireOpalPuebloCandela_ResearchLab_Researcher_Route212Text:
	.string "Last, battle Cesar on Route\n212, north of Obsidia.$"

FireOpalPuebloCandela_ResearchLab_Researcher_RewardText:
	.string "All four field tests are\ncomplete! Your work helps\lus understand the region.\lPlease take this reward.$"

FireOpalPuebloCandela_ResearchLab_Researcher_FullText:
	.string "Make some space in your bag.\nYour reward will be here.$"

FireOpalPuebloCandela_ResearchLab_Researcher_DoneText:
	.string "Thank you for completing the\nfield survey. Keep exploring!$"
