'''
WHILE game_running is True
	IF current_room is "basement_bedroom"
		CALL basement_bedroom
	ELIF current_room is "basement_bathroom"
		CALL basement_bathroom
	ELIF current_room is "basement_vent"
		CALL basement_vent
	ELIF current_room is "kitchen_1"
		CALL kitchen_1
	ELIF current_room is "garage_1"
		CALL garage_1
	ELIF current_room is "fridge_1"
		CALL fridge_1
	ELIF current_room is "secondary_bedroom"
		CALL secondary_bedroom
	ELIF current_room is "secondary_bathroom"
		CALL secondary_bathroom
	ELIF current_room is "attic_final"
		CALL attic_final

	IF health is less than or equal to 0
		OUTPUT "GAME OVER! Do you want to play again? (yes or no)"
		GET replay
		IF replay is "yes"
			CALL reset_game
		ELSE
			SET game_running to False
			BREAK

	ELIF current_room is "escaped_ending" OR current_room is "win_ending"
		OUTPUT "CONGRATULATIONS, YOU BEAT THE GAME! Play again? (yes or no)"
		GET replay
		IF replay is "yes"
			CALL reset_game
		ELSE
			SET game_running to False
			BREAK
'''