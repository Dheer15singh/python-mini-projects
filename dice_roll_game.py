import random

dice_number = input("How many dice you want to use? (1/2) : ")
if dice_number == "1":
    print("You choose to play with 1 dice, let's continue to roll it!")
elif dice_number == "2":
    print("You choose to play with 2 dice, let's continue to roll it!")
else:
    print("Invalid input! Please enter 1 or 2.")

while True:
    
    if dice_number == "1":
        choice = input("Do you want to roll the dice ? (Y/N) : ").lower()
        if choice == "y":
            dice1 = random.randint(1, 6)
            print(f'{dice1}')
        elif choice == "n":
            print("You choose not to roll dice, See you later.")
            break
        else:
            print("Invalid  choice! Please try again.")
    else:
        choice = input("Do you wants to roll the dice ? (Y/N) : ").lower()
        if choice == "y":
            dice1 = random.randint(1, 6)
            dice2 = random.randint(1, 6)
            print(f'({dice1}, {dice2})')
        elif choice == "n":
            print("You choose not to roll dice, See you later!")
            break
        else:
            print("Invalid  choice! Please enter Y or N.")