FireOpalPuertoEstela_Residence_MapScripts::
	.byte 0

FireOpalPuertoEstela_Residence_Resident1::
	lock
	faceplayer
	goto_if_defeated TRAINER_FIRE_OPAL_GREEVIL, FireOpalPuertoEstela_Residence_Resident1_Safe
	goto_if_defeated TRAINER_FIRE_OPAL_CIPHER_ESTELA, FireOpalPuertoEstela_Residence_Resident1_Recovered
	msgbox FireOpalPuertoEstela_Residence_Resident1_Text, MSGBOX_DEFAULT
	goto FireOpalPuertoEstela_Residence_Resident1_End

FireOpalPuertoEstela_Residence_Resident1_Safe:
	msgbox FireOpalPuertoEstela_Residence_Resident1_SafeText, MSGBOX_DEFAULT
	goto FireOpalPuertoEstela_Residence_Resident1_End

FireOpalPuertoEstela_Residence_Resident1_Recovered:
	msgbox FireOpalPuertoEstela_Residence_Resident1_RecoveredText, MSGBOX_DEFAULT
	goto FireOpalPuertoEstela_Residence_Resident1_End

FireOpalPuertoEstela_Residence_Resident1_End:
	release
	end

FireOpalPuertoEstela_Residence_Resident1_Text:
	.string "My family keeps a record of\nships arriving at this port.\lJessie asked about some\lunusual cargo. We are\lchecking the manifests.$"

FireOpalPuertoEstela_Residence_Resident1_SafeText:
	.string "The ships are returning.\nNow we can spend more time\lwelcoming travelers instead\lof worrying about cargo.$"

FireOpalPuertoEstela_Residence_Resident1_RecoveredText:
	.string "Thanks for recovering\nthe missing records.\lWe will keep checking\levery unusual shipment.$"
