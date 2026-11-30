FireOpalPuebloCandela_MapScripts::
	.byte 0

FireOpalPuebloCandela_LocalGuide::
	msgbox FireOpalPuebloCandela_LocalGuide_Text, MSGBOX_NPC
	end

FireOpalPuebloCandela_LocalGuide_Text:
	.string "Jessie: I came from Averra.\nI am searching for answers.\lFollow the coast to Oasis\lLucero.$"

FireOpalPuebloCandela_FieldMedic::
	lock
	faceplayer
	msgbox FireOpalPuebloCandela_FieldMedic_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FireOpalPuebloCandela_FieldMedic_End
	special HealPlayerParty
	msgbox FireOpalPuebloCandela_FieldMedic_Done, MSGBOX_DEFAULT
FireOpalPuebloCandela_FieldMedic_End:
	release
	end

FireOpalPuebloCandela_FieldMedic_Ask:
	.string "The Pokemon Center is open.\nNeed a quick field heal\lbefore heading there?$"

FireOpalPuebloCandela_FieldMedic_Done:
	.string "All your Pokemon are rested.\nTravel safely!$"

FireOpalPuebloCandela_ReturnFerry::
	lock
	faceplayer
	msgbox FireOpalPuebloCandela_ReturnFerry_Text, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FireOpalPuebloCandela_ReturnFerry_End
	closemessage
	warp MAP_LITTLEROOT_TOWN, 16, 12
	waitstate
FireOpalPuebloCandela_ReturnFerry_End:
	release
	end

FireOpalPuebloCandela_ReturnFerry_Text:
	.string "Return to Littleroot Town?$"
