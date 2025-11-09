from diceroll import roll_the_dice, special_roll
from helpers import generate_surprises

GAME_LIMIT = 100

def initialise_game() -> dict:
    players = {"Red": 0, "Blue": 0, "Green": 0, "White": 0}  # Players and their positions
    snakes = {"25": 6, "44": 23, "65": 34, "76": 28, "99": 56}  # Snake heads as strings, tails as integers
    ladders = {"8": 43, "26": 39, "38": 55, "47": 81, "66": 92}  # Ladder bases as strings, tops as integers
    return {"players": players, "snakes": snakes, "ladders": ladders}

def get_num_players() -> int:
    print("Welcome to Snakes and Ladders!")
    attempt_limit = 3
    attempts = 0
    while attempts < attempt_limit:
        user_input = input("Enter the number of players (1-4): ")
        if user_input.isnumeric():
            num_players = int(user_input)
            if 1 <= num_players <= 4:
                return num_players
            else:
                print("Invalid input. Please enter a number between 1 and 4.")
        else:
            print("Invalid input. Please enter a valid integer.")
        attempts += 1
    print("Too many invalid attempts. Defaulting to 2 players.")
    return 2

def handle_special_roll(player, game, surprise_tiles, skip_next_turn):
    """
    Handle the effects of landing on a surprise tile and rolling the special dice.
    """
    result = special_roll()
    print(f"Special roll result: {result}")

    if result == 0:
        # Player gets to roll again
        print(f"** {player} gets to roll again! **")
        dice_roll = roll_the_dice()
        print(f"{player} rolled a {dice_roll}")
        if game["players"][player] + dice_roll <= GAME_LIMIT:
            game["players"][player] += dice_roll
            print(f"{player} moves to position {game['players'][player]}")
        else:
            print(f"{player} rolled too high and stays at position {game['players'][player]}")

    elif result == 1:
        # Next player loses their turn
        print(f"** The next player loses their turn! **")
        next_player_index = (list(game["players"].keys()).index(player) + 1) % len(game["players"])
        skip_next_turn = list(game["players"].keys())[next_player_index]
        print(f"The next player to lose their turn is {skip_next_turn}")

    elif result == 2:
        # All other players move back 5 spaces
        print(f"** All other players move back 5 spaces! **")
        for other_player in game["players"]:
            if other_player != player:
                old_position = game["players"][other_player]
                new_position = max(0, old_position - 5)
                game["players"][other_player] = new_position
                print(f"{other_player} moves back to position {new_position}")

    return skip_next_turn

def play_game(game):
    surprise_tiles = generate_surprises()
    players = list(game["players"].keys())
  
    snakes = game["snakes"]
    ladders = game["ladders"]

    print(f"Surprise tiles are located at: {surprise_tiles}")
    
    skip_next_turn = None

    while GAME_LIMIT not in game["players"].values():
        for player in players:
            if skip_next_turn == player:
                print(f"{player} skips their turn due to a surprise tile effect!")
                skip_next_turn = None
                break

            print(f"*** {player}'s turn ***")
            dice_roll = roll_the_dice()
            print(f" {player} rolled a {dice_roll}")

            # Update player's position
            if game["players"][player] + dice_roll <= GAME_LIMIT:
                game["players"][player] += dice_roll

                # Check if player lands on a snake
                position_str = str(game["players"][player])
                if position_str in snakes:
                    print(f"!! {player} stepped on a snake and slid from {position_str} to {snakes[position_str]}")
                    game["players"][player] = snakes[position_str]

                # Check if player lands on a ladder
                elif position_str in ladders:
                    print(f"!! {player} climbed a ladder from {position_str} to {game['ladders'][position_str]}")
                    game["players"][player] = game["ladders"][position_str]
                # Check for suprisetiles
                if game["players"][player] in [int(tile) for tile in surprise_tiles]:
                    print(f"!! {player} landed on a surprise tile at {game['players'][player]}! Rolling the special dice!")
                    skip_next_turn = handle_special_roll(player, game, surprise_tiles, skip_next_turn)

            
            else:
                print(f"@@ {player} rolled too high to move. Position remains at {game['players'][player]}")

            print(f"{player} is now at position {game['players'][player]}")

            # Check if player has won
            if game["players"][player] == GAME_LIMIT:
                print(f"{player} has reached {GAME_LIMIT} first and is the winner!")
                return player

def pick_winner(players):
    for player, position in players.items():
        if position == GAME_LIMIT:
            return player  # Winner found
    return None  # No winner

def turn_by_turn_gameplay(game):
    players = {player: game['players'][player] for player in list(game['players'].keys())[:2]}  # Limit to 2 players
    snakes = game["snakes"]
    ladders = game["ladders"]
    surprise_tiles = generate_surprises()

    print(f"Surprise tiles are located at: {surprise_tiles}")
    print(f"Players: {', '.join(players.keys())}")
    print("Type 'roll' to roll the dice or 'quit' to leave the game.\n")

    skip_next_turn = None

    while GAME_LIMIT not in players.values():
        for player in players.keys():
            if skip_next_turn == player:
                print(f"{player} skips their turn due to a surprise tile effect!")
                skip_next_turn = None  # Reset skip flag
                break

            action = ""
            while action not in ["roll", "quit"]:
                print(f"*** {player}'s turn ***")
                action = input(f"{player}, enter 'roll' to roll the dice or 'quit' to exit: ").strip().lower()

                if action not in ["roll", "quit"]:
                    print("Invalid input. Please type 'roll' or 'quit'.")

            if action == "quit":
                print(f"////////////{player} has quit the game. Game over.////////////////")
                return

            if action == "roll":
                # Roll the dice
                dice_roll = roll_the_dice()
                print(f"  {player} rolled a {dice_roll}")

                # Update position if within game limits
                if players[player] + dice_roll <= GAME_LIMIT:
                    players[player] += dice_roll

                    # Check for snakes
                    if str(players[player]) in snakes:
                        print(f"   !!! Oh no! {player} slid down a snake!")
                        players[player] = snakes[str(players[player])]

                    # Check for ladders
                    elif str (players[player]) in ladders:
                        print(f"   !!! Yay! {player} climbed a ladder!")
                        players[player] = ladders[str(players[player])]

                    # Check for suprise tile
                    if players[player] in surprise_tiles:
                        print(f"  !! {player} landed on a surprise tile at {players[player]}! Rolling the special dice!")
                        result = special_roll()
                        print(f"  Special roll result: {result}")

                        if result == 0:
                            print(f"  ** {player} gets to roll again! **")
                            dice_roll = roll_the_dice()
                            print(f"  {player} rolled a {dice_roll}")
                            if players[player] + dice_roll <= GAME_LIMIT:
                                players[player] += dice_roll
                                print(f"  {player} is now at position {players[player]}")

                        elif result == 1:
                            print(f"  ** The next player loses their turn! **")
                            next_player_index = (list(players.keys()).index(player) + 1) % len(players)
                            skip_next_turn = list(players.keys())[next_player_index]

                        elif result == 2:
                            print(f"  ** All other players move back 5 spaces! **")
                            for other_player in players.keys():
                                if other_player != player:
                                    players[other_player] = max(0, players[other_player] - 5)
                                    print(f"  {other_player} moved back to position {players[other_player]}.")

                else:
                    print(f"@@  {player} rolled too high and stays at position {players[player]}.")

                print(f"  {player} is now at position {players[player]}.")

                # Check for winner
                if players[player] == GAME_LIMIT:
                    print(f"Congratulations! {player} wins!")
                    return

def main():
    num_players = get_num_players()
    game = initialise_game()
    game["players"] = {player: 0 for player in list(game["players"].keys())[:num_players]}
    if num_players == 2:
        turn_by_turn_gameplay(game)
    else:
        winner = play_game(game)
        print(f"The winner is {winner}!")
if __name__ == '__main__':
    main()
