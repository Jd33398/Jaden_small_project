import numpy as np
player_name = ["Red","Blue","Green","White"]
player_position = 0
winner = 100

snake_heads = [25,44,65,76,99]
snake_tails = [6,23,34,28,56]
ladder_bases = [8,26,38,47,66]
ladder_tops = [43,39,55,81,92]


def roll_the_dice():
    return np.random.randint(1, 7)

def Lets_roll(player_name, player_position,snake_heads,snake_tails,ladder_bases,ladder_tops,winner_position):
    while True:
    
        print (f"***{player_name}'s turn***")
        diceroll = roll_the_dice()
        print (f" Player {player_name} roll a {diceroll}")
        if player_position + diceroll <= winner: #update position after role the dice
            player_position += diceroll
            if player_position in snake_heads:#check if player landed on a snake or ladder and update position
                snake_index = snake_heads.index(player_position)
                player_position = snake_tails[snake_index]
                print ("  !!Player", player_name, "stepped on a snake and is now in position", player_position)
            elif player_position in ladder_bases:
                ladder_index = ladder_bases.index(player_position)
                player_position = ladder_tops[ladder_index]
                print ("  !!Player", player_name, "climbed a ladder and is now in", player_position)
        else:
            print(f"Player {player_name} rolled too high to move. Position remains at {player_position}")
            
        print (f" Player {player_name} is now in {player_position}")
            
        if player_position == winner:
            print("Player",player_name,"has reached 100 first and is the winner!" )
            break
    

def Game_opening():
    print ("Welcome to the snake and ladder game!")
    while True:
         num_players = int(input("Enter the number of players (1 to 4): "))
         if num_players < 1:
                print("The number of players cannot be less than 1.")
            elif num_players > 4:
                print("The number of players cannot be more than 4.")
            else:
                break
    player_name = ["Red", "Blue", "Green", "White"]



