name = input("roll and dice?(y/n): ")
if name.lower() == 'y' or name.lower() == 'n':
    import random
    dice1 = random.randint(1, 6)
    dice2 = random.randint(1, 6)
    print(f"{dice1} , {dice2}")
    print("Thanks for playing :D")
else:
    print("Invalid input, please enter 'y' or 'n'")
