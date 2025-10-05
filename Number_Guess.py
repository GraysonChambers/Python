# Python Guessing game V2
# Grayson Chambers
#10/2/25
import random
while True:
    a = random.randint (0 , 1001)
    x = 0
    b = input('Guessing Game!\nHigher/Lower\nRange: 0-1,000 inclusive\n8 guesses in total\nType 1 to Exit\nPress any button to continue\n==========================\n')
    if b == "1":
        exit()
    while True:
        x += 1
        guess = int(input(f'Guess number:{x} \nA:'))
        if guess == a:
            print('You did it!\nGreat job!\n==========================')
            break
        elif x == 8:
            print('The number was', a , '\nBetter luck next time\n==========================')
            break
        elif guess < a:
                print('Try higher\n--------------------------')
        elif guess > a:
                print('Try lower\n--------------------------')