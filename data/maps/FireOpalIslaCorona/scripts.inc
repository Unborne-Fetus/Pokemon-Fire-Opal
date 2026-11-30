FireOpalIslaCorona_MapScripts::
	.byte 0

FireOpalIslaCorona_Ferry0::
	lock
	faceplayer
	msgbox FireOpalIslaCorona_Ferry0_Text, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FireOpalIslaCorona_Ferry0_Cancel
	closemessage
	warp MAP_FIRE_OPAL_ISLA_LAUREL, 23, 22
	waitstate
	release
	end

FireOpalIslaCorona_Ferry0_Cancel:
	release
	end

FireOpalIslaCorona_Ferry0_Text:
	.string "Sail to Isla Laurel?$"

FireOpalIslaCorona_LocalGuide::
	lock
	faceplayer
	goto_if_ge VAR_FIRE_OPAL_LEAGUE_COUNT, 5, FireOpalIslaCorona_LocalGuide_Updated
	msgbox FireOpalIslaCorona_LocalGuide_Text, MSGBOX_DEFAULT
	goto FireOpalIslaCorona_LocalGuide_End

FireOpalIslaCorona_LocalGuide_Updated:
	msgbox FireOpalIslaCorona_LocalGuide_UpdatedText, MSGBOX_DEFAULT
FireOpalIslaCorona_LocalGuide_End:
	release
	end

FireOpalIslaCorona_LocalGuide_Text:
	.string "The League is open. The hall\nto the north awaits\lchallengers. Jessie sent\lword that they are cheering\lfor you.$"

FireOpalIslaCorona_FieldMedic::
	lock
	faceplayer
	msgbox FireOpalIslaCorona_FieldMedic_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, FireOpalIslaCorona_FieldMedic_End
	special HealPlayerParty
	msgbox FireOpalIslaCorona_FieldMedic_Done, MSGBOX_DEFAULT
FireOpalIslaCorona_FieldMedic_End:
	release
	end

FireOpalIslaCorona_FieldMedic_Ask:
	.string "The Pokemon Center is open.\nNeed a quick field heal\lbefore heading there?$"

FireOpalIslaCorona_FieldMedic_Done:
	.string "All your Pokemon are rested.\nTravel safely!$"

FireOpalIslaCorona_LocalGuide_UpdatedText:
	.string "The new Champion of Fire\nOpal! The island towns are\lcelebrating. Jessie has sent\ltheir thanks.$"

FireOpalIslaCorona_DirectionSign::
	msgbox FireOpalIslaCorona_DirectionSign_Text, MSGBOX_SIGN
	end

FireOpalIslaCorona_DirectionSign_Text:
	.string "Isla Corona\nFerry: Isla Laurel\lLeague challenge ahead$"
