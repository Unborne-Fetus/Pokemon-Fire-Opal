FireOpalPuebloCandela_MapScripts::
	.byte 0

FireOpalPuebloCandela_LocalGuide::
	lock
	faceplayer
	goto_if_ge VAR_FIRE_OPAL_LEAGUE_COUNT, 5, FireOpalPuebloCandela_LocalGuide_Updated
	msgbox FireOpalPuebloCandela_LocalGuide_Text, MSGBOX_DEFAULT
	goto FireOpalPuebloCandela_LocalGuide_End

FireOpalPuebloCandela_LocalGuide_Updated:
	msgbox FireOpalPuebloCandela_LocalGuide_UpdatedText, MSGBOX_DEFAULT
FireOpalPuebloCandela_LocalGuide_End:
	release
	end

FireOpalPuebloCandela_LocalGuide_Text:
	.string "Jessie: I came from Averra.\nThe unusual energy readings\lhere remind me of home.\lVisit the research lab\lbefore you head north. I\lwill follow the coast.$"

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

FireOpalPuebloCandela_LocalGuide_UpdatedText:
	.string "Jessie: I heard the League\nhas a new Champion. Averra\lis still part of my past,\lbut Fire Opal has a future\lworth protecting.$"
