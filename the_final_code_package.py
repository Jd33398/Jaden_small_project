from diceroll import roll_the_dice, special_roll
from helpers import generate_surprises

GAME_LIMIT = 100

# Initialize the game with players, snakes, and ladders
def initialise_game() -> dict:
    players = {"Thỏ Xinh": 0, "Gấu Béo": 0, "Green": 0, "White": 0}
    snakes = {"25": 6, "44": 23, "65": 34, "76": 28, "99": 56}
    ladders = {"8": 43, "26": 39, "38": 55, "47": 81, "66": 92}
    return {"players": players, "snakes": snakes, "ladders": ladders}

# Get the number of players from the user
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

# Turn-by-turn gameplay logic
def turn_by_turn_gameplay(game):
    players = {player: game['players'][player] for player in list(game['players'].keys())[:2]}  # Limit to 2 players
    snakes = game["snakes"]
    ladders = game["ladders"]
    surprise_tiles = generate_surprises()

    print(f"Players: {', '.join(players.keys())}")
    print("Type 'roll' to roll the dice or 'quit' to leave the game.\n")

    skip_next_turn = None

    while GAME_LIMIT not in players.values():
        for player in players.keys():
            if skip_next_turn == player:
                print(f"{player} skips their turn due to a surprise tile effect!")
                skip_next_turn = None  # Reset skip flag
                continue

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
                    elif str(players[player]) in ladders:
                        print(f"   !!! Yay! {player} climbed a ladder!")
                        players[player] = ladders[str(players[player])]

                    # Check for surprise tile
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

# Main game logic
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
                continue

            print(f"*** {player}'s turn ***")
            dice_roll = roll_the_dice()
            print(f"{player} rolled a {dice_roll}")

            # Update player's position
            if game["players"][player] + dice_roll <= GAME_LIMIT:
                game["players"][player] += dice_roll

                # Check if player lands on a snake
                position_str = str(game["players"][player])
                if position_str in snakes:
                    print(f"!! {player} stepped on a snake and slid from {position_str} to {game['snakes'][position_str]}")
                    game["players"][player] = game["snakes"][position_str]

                # Check if player lands on a ladder
                elif position_str in ladders:
                    print(f"!! {player} climbed a ladder from {position_str} to {game['ladders'][position_str]}")
                    game["players"][player] = game["ladders"][position_str]

                # Check for surprise tiles
                if game["players"][player] in surprise_tiles:
                    print(f"!! {player} landed on a surprise tile at {game['players'][player]}! Rolling the special dice!")
                    result = special_roll()
                    print(f"Special roll result: {result}")

                    if result == 0:
                        print(f"** {player} gets to roll again! **")
                        dice_roll = roll_the_dice()
                        print(f"{player} rolled a {dice_roll}")
                        if game["players"][player] + dice_roll <= GAME_LIMIT:
                            game["players"][player] += dice_roll
                            print(f"{player} is now at position {game['players'][player]}")

                    elif result == 1:
                        print(f"** The next player loses their turn! **")
                        next_player_index = (players.index(player) + 1) % len(players)
                        skip_next_turn = players[next_player_index]

                    elif result == 2:
                        print(f"** All other players move back 5 spaces! **")
                        for other_player in game["players"]:
                            if other_player != player:
                                game["players"][other_player] = max(0, game["players"][other_player] - 5)
                                print(f"{other_player} moved back to position {game['players'][other_player]}")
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

# Entry point for the game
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
