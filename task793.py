import random

choices = {0: "stone", 1: "scissors", 2: "paper"}

print("0 stone")
print("1 scissors")
print("2 paper")

while True:
    comp = random.randint(0, 2)
    player = int(input("0-1-2 -> "))

    print(f"Computer chose {choices[comp]}")

    if player == comp:
        print("draw")
    elif (player == 0 and comp == 1) or (player == 1 and comp == 2) or (player == 2 and comp == 0):
        print("you won!")
    else:
        print("you lose!")

    cont = input("Continue? (y/n) ")
    if cont.lower() != "y":
        print("Thanks for game!")
        break
