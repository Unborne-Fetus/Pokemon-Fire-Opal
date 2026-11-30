FireOpalIslaCobriza_Residence_MapScripts::
	.byte 0

FireOpalIslaCobriza_Residence_Resident1::
	msgbox FireOpalIslaCobriza_Residence_Resident1_Text, MSGBOX_NPC
	end

FireOpalIslaCobriza_Residence_Resident1_Text:
	.string "The island is more than its\nharbor. Families here\lpreserve songs and stories\lcarried across the sea.$"

FireOpalIslaCobriza_Residence_Resident2::
	lock
	faceplayer
	goto_if_defeated TRAINER_FIRE_OPAL_GREEVIL, FireOpalIslaCobriza_Residence_Resident2_Safe
	msgbox FireOpalIslaCobriza_Residence_Resident2_Text, MSGBOX_DEFAULT
	goto FireOpalIslaCobriza_Residence_Resident2_End

FireOpalIslaCobriza_Residence_Resident2_Safe:
	msgbox FireOpalIslaCobriza_Residence_Resident2_SafeText, MSGBOX_DEFAULT
	goto FireOpalIslaCobriza_Residence_Resident2_End

FireOpalIslaCobriza_Residence_Resident2_End:
	release
	end

FireOpalIslaCobriza_Residence_Resident2_Text:
	.string "We hope to welcome peaceful\ntravelers from every island\lagain.$"

FireOpalIslaCobriza_Residence_Resident2_SafeText:
	.string "Visitors are welcome again!\nWe can share our island\lstories with new friends.$"
