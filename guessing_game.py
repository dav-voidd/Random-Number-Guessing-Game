import random

wins = 0
loses = 0

def play():
        global wins, loses
        print("-------------------------------")
        print("Guess the random number 1-100!")

        number = random.randint(0, 100)
        tries = 10
        print(f"You have {tries} tries")
        for i in range(tries):
            user_input = int(input("Put the number: "))

            if number == user_input:
                print(f"Correct! The number was {number}")
                print(f"You have {tries} tries left")
                wins += 1
                break

            if user_input < number:
                print("Your guess was too low!")
                tries -= 1
                print(f"You have {tries} tries left")


            if user_input > number:
                print("Your guess was too high!")
                tries -= 1
                print(f"You have {tries} tries left")


            if tries == 0:
                print(f"You lost! The number was: {number}")
                loses += 1
                break


        return wins, loses




def stats():

    if wins+loses == 0:
        print("You have 0 games.")
    else:
        print(f"Total Games: {wins+loses} \nYou have {wins} Win(s) | {loses} Lose(s)")


while True:

    print("------------GUESS THE NUMBER--------------")
    print("Option 1 => Play the guessing game")
    print("Option 2 => Show game stats")
    print("Option 3 => Exit the game")
    print("------------------------------------------")

    option = int(input("Enter an option from 1-3: "))


    if option == 1:
        play()

    if option == 2:
        stats()

    elif option == 3:
        print("You have exited the game.")
        break

    











