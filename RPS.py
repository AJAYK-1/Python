# Rock Paper Scissors game...
import random
import sys
from enum import Enum


class RPS(Enum):
    ROCK = 1
    PAPER = 2
    SCISSORS = 3


print("")
user_choice = input(
    "Choose...\n 1 for Rock \n 2 for Paper \n 3 for Scissors \n Enter your choice: "
)
print("")

player = int(user_choice)

if player < 1 or player > 3:
    sys.exit("You must enter 1, 2 or 3.")

computer = int(random.choice("123"))

print("")
print("You chose => ", str(RPS(player)).replace("RPS.", ""))
print("Computer chose => ", str(RPS(computer)).replace("RPS.", ""))
print("")

if player == computer:
    print("⚠️ It's a draw. Try again!")
elif player == 2 and computer == 1:
    print("🥳 You win...! 🎉")
elif player == 3 and computer == 2:
    print("🥳 You win...! 🎉")
elif player == 1 and computer == 3:
    print("🥳 You win...! 🎉")
else:
    print("🖥️ You lost! Computer Won...!")
