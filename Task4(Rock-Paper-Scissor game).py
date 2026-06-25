# TASK 4: ROCK-PAPER-SCISSOR GAME
import random

your_score = 0
computer_score = 0

print("******** ROCK PAPER SCISSORS GAME ********")

while True:

    print("\nChoose one:")
    print("Rock")
    print("Paper")
    print("Scissors")

    user_choice = input("Enter your choice (rock/paper/scissors): ").lower()

    if user_choice not in ["rock", "paper", "scissors"]:
        print("Invalid Choice! Please try again.")
        continue

    computer_choice = random.choice(["rock", "paper", "scissors"])

    print("\nYour Choice:", user_choice)
    print("Computer Choice:", computer_choice)

    if user_choice == computer_choice:
        print("!!!!! TIE !!!!!")

    elif (
        (user_choice == "rock" and computer_choice == "scissors")
        or (user_choice == "paper" and computer_choice == "rock")
        or (user_choice == "scissors" and computer_choice == "paper")
    ):

        print("Congratulations! You Win.")
        your_score += 1

    else:
        print("Computer Wins!")
        computer_score += 1

    print("\nScore:-")
    print("Your Score:", your_score)
    print("Computer Score:", computer_score)

    while True:
        play_again = input("\nDo you want to play again? (yes/no): ").lower()

        if play_again == "yes":
            break

        elif play_again == "no":
            print("\nFinal Score")
            print("Your Score:", your_score)
            print("Computer Score:", computer_score)
            print("Thanks for Playing")
            exit()

        else:
            print("Please enter only yes or no")
