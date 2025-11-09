#Dice roll function
import numpy as np

def roll_the_dice():
    return np.random.randint(1, 7)
#Game info set up
def start_info():
    print ("Welcome to the Snake and Ladder Game!")
    print ("The game will be played by at least 1 and up to 4 players.")
    print ("The game will be played on a board with 100 squares.")
    print ("The game will have 5 snakes and 5 ladders.")
    print ("The snakes will be at squares 25, 44, 65, 76, and 99.")
    print ("The tails of the snakes will be at squares 6, 23, 34, 28, and 56.")
    print ("The ladders will be at squares 8, 26, 38, 47, and 66.")
    print ("The tops of the ladders will be at squares 43, 39, 55, 81, and 92.")
    a = input("are you ready to play?(yes/no):")
    if a == "yes":
        print ("Let's start the game!")
    else:
        print ("Goodbye")
        exit()
start_info()
# Game info set up
# the player
p1_name = "Red"
p2_name = "Blue"
p1_position = 0
p2_position = 0
winner = 100

# the game
snake_heads = [25,44,65,76,99]
snake_tails = [6,23,34,28,56]
ladder_bases = [8,26,38,47,66]
ladder_tops = [43,39,55,81,92]

# Commence the roll

while True:
    print (f"***{p1_name}'s turn***")
    diceroll = roll_the_dice()
    print (f" Player {p1_name} roll a {diceroll}")
    if p1_position + diceroll <= 100:
        p1_position += diceroll
        if p1_position in snake_heads:
            snake_index = snake_heads.index(p1_position)
            p1_position = snake_tails[snake_index]
            print ("  !!Player", p1_name, "stepped on a snake and is now in position", p1_position)
        elif p1_position in ladder_bases:
            ladder_index = ladder_bases.index(p1_position)
            p1_position = ladder_tops[ladder_index]
            print ("  !!Player", p1_name, "climbed a ladder and is now in", p1_position)
    else:
        print(f"Player {p1_name} rolled too high to move. Position remains at {p1_position}")
    print (f" Player {p1_name} is now in {p1_position}")
    
    if p1_position == winner:
        print("Player",p1_name,"has reached 100 first and is the winner!" )
        break
# player red (2) turn
    print (f"***{p2_name}'s turn***")
    diceroll = roll_the_dice()
    print (f" Player {p2_name} roll a {diceroll}")
    if p2_position + diceroll <= 100:
        p2_position += diceroll
        if p2_position in snake_heads:
            snake_index = snake_heads.index(p2_position)
            p2_position = snake_tails[snake_index]
            print ("  !!Player", p2_name, "stepped on a snake and is now in position", p2_position)
        elif p2_position in ladder_bases:
            ladder_index = ladder_bases.index(p2_position)
            p2_position = ladder_tops[ladder_index]
            print ("  !!Player", p2_name, "climbed a ladder and is now in", p2_position)
    else:
        print(f"Player {p2_name} rolled too high to move. Position remains at {p2_position}")
    print (f" Player {p2_name} is now in {p2_position}")
    
    if p2_position == winner:
        print("Player",p2_name,"has reached 100 first and is the winner!" )
        break
