
import random

print("===== DIGITAL DICE ROLLER =====")

while True:
    choice = input("\nPress Enter to Roll Dice or Q to Quit: ")

    if choice.lower() == 'q':
        print("Game Over! Thank You.")
        break

    dice = random.randint(1, 6)

    print("You Got:", dice)

    if dice == 6:
        print("Wow! You got Six!")
    elif dice == 1:
        print("Better Luck Next Time!")
    else:
        print("Good Roll!")
