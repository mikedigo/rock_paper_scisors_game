import sys
import random
print(" ")
player_choice = input("enter...\n1 for rock\n2 for paper\n3 for scissors:\n\n")

player = int(player_choice)
if player <1 or player>3:
    sys.exit("you must enter a value between 1 and 3 exiting the game try again")
    
computer_choice = random.choice("123")
computer = int(computer_choice)

 
print(" ")
print("you chose " + player_choice +".")
print("python chose " + computer_choice +".")
print("")


player_score = 0
computer_score = 0


if player ==1 and computer ==3:
    print("you won")
    player_score = random.randint(81,100)
    computer_score = 100 - player_score
    print(
        f"Final Scores -> player: {player_score}, computer: {computer_score}")
elif player ==2 and computer ==1:
    print("you won")
    player_score = random.randint(81, 100)
    computer_score = 100 - player_score
    print(
        f"Final Scores -> player: {player_score}, computer: {computer_score}")
elif player == 3 and computer ==2:
    print("you won")
    player_score = random.randint(81, 100)
    computer_score = 100 - player_score
    print(
        f"Final Scores -> player: {player_score}, computer: {computer_score}")
elif player == computer:
    print("tie game")
    computer_score =50
    player_score =50
    print(
        f"Final Scores -> Computer: {computer_score}, Player: {player_score}")
else:
    print("computer won")
    computer_score = random.randint(81,100) 
    player_score = 100 - computer_score
    print(
        f"Final Scores -> Computer: {computer_score}, Player: {player_score}")


