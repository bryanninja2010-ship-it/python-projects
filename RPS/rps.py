
import random 
def get_choices():
    rps_options = ['rock', 'paper', 'scissors']
    player_choice = input("Enter your choice (rock, paper, scissors): ")
    computer_choice = random.choice(rps_options)
    choices = {'player': player_choice, 'computer': computer_choice}
    return choices

def who_wins(player, computer):
    if player == computer :
        return "it's a tie!"
    elif player == "rock":
        if computer == "scissors":
            return "player wins!"
        else:
            return "computer wins!"
    elif player == "paper":
        if computer == "scissors":
            return "You lose!"
        else:
            return "You win!"
    elif player == "scissors":
        if computer == "rock":
            return "You lose!"
        else:
            return "You win!"

continueornot = input("Do you want to play? (yes/no) ")

while continueornot == "yes":   
    choices = get_choices()
    run = who_wins(choices["player"], choices["computer"])
    print(run)
    continueornot = input("Do you want to play again? (yes/no) ")