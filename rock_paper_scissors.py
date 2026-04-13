# rough code

import random
import time

print("Hi human 🙋‍♀️,\n")
time.sleep(1)

print("This is Codecrusher, your computer opponent. 🤖\n")
time.sleep(1)

print("This is a Rock 🪨, Paper 📃, and Scissor ✂️ game.\n")
time.sleep(1)

print("Are you really sure you want to play ....because I am pro at this game.😈\n")
time.sleep(1)

print("So let's see if you can beat me\n\n")
time.sleep(1)
print("Here are some things to remember 💡:-\n")
time.sleep(1)
print('''Abbrevations used in the game:
      1) Rock 🪨 = r 
      2) Paper 📃= p
      3) Scissor ✂️ = s''')
time.sleep(1)

print("You can type exit ❌ whenever you want to quit.\n")
time.sleep(1)

print("Let's start the game! 😁\n")
time.sleep(1)

user_input = input("For round 1 , Please enter (r/p/s ): ").lower()

while user_input not in "rps":
    print("invalid input\n")
    user_input = input("enter r/p/s: ").lower()


print(f"you chose {user_input}")


choices = ["r", "p", "s"]
computer_choice = (random.choice(choices))
print(f"computer chose {computer_choice}")

user_count = 0
computer_count = 0
i = 1
while (user_input != "exit"):
    if computer_choice == user_input:
        print("OOps it's a draw\n")

    elif (computer_choice == "r" and user_input == "p") or (computer_choice == "p" and user_input == "s") or (computer_choice == "s" and user_input == "r"):
        print("you won")
        user_count += 1

    elif (computer_choice == "p" and user_input == "r") or (computer_choice == "s" and user_input == "p") or (computer_choice == "r" and user_input == "s"):
        print("computer won")
        computer_count += 1

    i += 1
    user_input = input(f"round {i} or exit... :  ").lower()

    if user_input != "exit":
        while user_input not in "rps":
            print("invalid input\n")
            user_input = input("enter correct r/p/s: \n").lower()
            continue

    if user_input != "exit":
        computer_choice = (random.choice(choices))
        print(f"computer chose {computer_choice}\n")


print(f'''\nthanks for playing the game
you quit after {i-1} rounds and,\n''')
time.sleep(1)

if user_count > computer_count:
    print(f"You won with a score of {user_count} - {computer_count}\n")

elif user_count < computer_count:
    print(f"You lost with a score of {user_count} - {computer_count}\n")

if user_count == computer_count:
    print(
        f"The match is a draw with a score of {user_count} - {computer_count}\n")
    
time.sleep(1) 
print("See you next time! 😉")
