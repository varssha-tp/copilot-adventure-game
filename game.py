# Create a simple command line "choose your own adventure" game.
# The player wakes up in a mysterious forest.
# The player can choose different actions such as:
# - following a path
# - entering a cave
# - climbing a tree
# Each choice leads to different outcomes.
# The game should use functions and user input.
# The game ends when the player either wins or loses.

# def start_game():
#     print("You wake up in a mysterious forest. You see a path, a cave, and a tree.")
#     choice = input("What do you want to do? (follow path/enter cave/climb tree) ")
    
#     if choice == "follow path":
#         follow_path()
#     elif choice == "enter cave":
#         enter_cave()
#     elif choice == "climb tree":
#         climb_tree()
#     else:
#         print("Invalid choice. Please try again.")
#         start_game()
        
# def follow_path():
#     print("You follow the path and find a treasure chest. You win!")    

# def enter_cave():
#     print("You enter the cave and encounter a monster. You lose!")
    
# def climb_tree():
#     print("You climb the tree and find a bird's nest with a golden egg. You win!")
    
# start_game()

# Improve the adventure game by adding more story branches.
# The game should have:
# - 3 main starting choices (path, cave, tree)
# - Each choice should lead to another decision
# - At least 6 possible endings total
# - At least 3 winning endings
# - At least 3 losing endings
# - Clear printed messages explaining what happens
# - Input validation for invalid choices
# - A function that allows the player to restart the game after an ending
# Keep the game simple and use functions for each story branch.

def start_game():
    print("You wake up in a mysterious forest. You see a path, a cave, and a tree.")
    choice = input("What do you want to do? (follow path/enter cave/climb tree) ")
    
    if choice == "follow path":
        follow_path()
    elif choice == "enter cave":
        enter_cave()
    elif choice == "climb tree":
        climb_tree()
    else:
        print("Invalid choice. Please try again.")
        start_game()
        
def follow_path():
    print("You follow the path and find a fork in the road. Do you go left or right?")
    choice = input("Choose left or right: ")
    
    if choice == "left":
        print("You find a hidden treasure chest filled with gold. You win!")
        restart_game()
    elif choice == "right":
        print("You encounter a wild animal and get injured. You lose!")
        restart_game()
    else:
        print("Invalid choice. Please try again.")
        follow_path()
        
def enter_cave():
    print("You enter the cave and find a sleeping dragon. Do you try to sneak past it or attack it?")
    choice = input("Choose sneak or attack: ")
    
    if choice == "sneak":
        print("You successfully sneak past the dragon and find a pile of treasure. You win!")
        restart_game()
    elif choice == "attack":
        print("The dragon wakes up and defeats you. You lose!")
        restart_game()
    else:
        print("Invalid choice. Please try again.")
        enter_cave()
        
def climb_tree():
    print("You climb the tree and find a bird's nest with a golden egg. Do you take the egg or leave it?")
    choice = input("Choose take or leave: ")
    
    if choice == "take":
        print("The bird wakes up and attacks you for taking its egg. You lose!")
        restart_game()
    elif choice == "leave":
        print("You leave the egg alone and find a hidden path that leads you out of the forest. You win!")
        restart_game()
    else:
        print("Invalid choice. Please try again.")
        climb_tree()
        
def restart_game():
    choice = input("Do you want to play again? (yes/no) ")
    
    if choice == "yes":
        start_game()
    elif choice == "no":
        print("Thanks for playing! Goodbye!")
    else:
        print("Invalid choice. Please try again.")
        restart_game()
        
start_game()
