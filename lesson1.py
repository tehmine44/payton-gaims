import random

def roll_dice():
    d1 = random.randint(1, 6)
    d2 = random.randint(1, 6)
    dice_sum = d1 + d2

    print(f"The sum of dice is {d1} + {d2} = {dice_sum}")

    return dice_sum


def play_craps():

    first_sum = roll_dice()

    if first_sum in (7, 11):
        print("You won")

    elif first_sum in (2, 3, 12):
        print("You lose")

    else:
        goal = first_sum

        while True:
            current_sum = roll_dice()

            if current_sum == goal:
                print("You won")
                break

            elif current_sum == 7:
                print("You lose")
                break


play_craps()