# Python Guessing game 
# Grayson Chambers
#8/18/25
import random
while True:
    Random_1 = random.randint (20 , 100) 
    Random_2 = random.randint (15 , 50) 
    Random_3 = random.randint(5, 15) 
    number = int(input("AI number guessing game!\nChoose a number to be guessed 0-1,000\nNumber: "))
    if number < 0 or number > 1000:
        print("Follow the rules next time!\n==========================")
    else:
        input("AI has 4 guesses in total\n==========================\nFirst guess!\nAI:500?")
        if number > 500:
            input(f"Higher!\n--------------------------\nSecond guess!\nAI:{number - Random_1}?")
            print("Higher!\n--------------------------\nThird Guess!")
            if number + Random_2 > 1000:
                input("AI:1000?")
                if number == 1000:
                    print("--------------------------\nThe AI did it!\nBetter luck next time\n==========================")
                else:
                    input(f"Lower!\n--------------------------\nFourth Guess!\nAI:{number - Random_3}?")
                    print("Higher!\n--------------------------\nFinal Guess!")
                    if number == 780:
                        input(f"AI:{number - 1}?")
                        print("--------------------------\nThe AI Failed!\nGreat Job!\n==========================")
                    else:
                        input(f"AI:{number}?")
                        print("--------------------------\nThe AI did it!\nBetter luck next time\n==========================")
            else:
                input(f"AI:{number + Random_2}?")
                print("Lower!\n--------------------------\nFourth Guess!")
                input(f"AI:{number - Random_3}?")
                print("Higher!\n--------------------------\nFinal Guess!")
                if number == 780:
                    input(f"AI:{number - 1}?")
                    print("--------------------------\nThe AI Failed!\nGreat Job!\n==========================")
                else:
                    input(f"AI:{number}?")
                    print("--------------------------\nThe AI did it!\nBetter luck next time\n==========================")
        elif number < 500:
            input(f"Lower!\n--------------------------\nSecond guess!\nAI:{number + Random_1}?")
            print("Lower!\n--------------------------\nThird Guess!")
            if number - Random_2 < 0:
                input("AI:0?")
                if number == 0:
                    print("--------------------------\nThe AI did it!\nBetter luck next time\n==========================")
                else:
                    input(f"Higher!\n--------------------------\nFourth Guess!\nAI:{number + Random_3}?")
                    print("Lower!\n--------------------------\nFinal Guess!")
                    if number == 364:
                        input(f"AI:{number + 1}?")
                        print("--------------------------\nThe AI Failed!\nGreat Job!\n==========================")
                    else:
                        input(f"AI:{number}?")
                        print("--------------------------\nThe AI did it!\nBetter luck next time\n==========================")
            else:
                input(f"AI:{number - Random_2}?")
                input(f"Higher!\n--------------------------\nFourth Guess!\nAI:{number + Random_3}?")
                print("Lower!\n--------------------------\nFinal Guess!")
                if number == 364:
                    input(f"AI:{number + 1}?")
                    print("--------------------------\nThe AI Failed!\nGreat Job!\n==========================")
                else:
                    input(f"AI:{number}?")
                    print("--------------------------\nThe AI did it!\nBetter luck next time\n==========================")
        elif number == 500:
            print("--------------------------\nReally, 500\nBetter luck next time\n==========================")