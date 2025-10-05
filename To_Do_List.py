#To Do list
#Grayson Chambers
#8/20/25
import random
import array as arr
list = []
running = True
while running:
    print(f"To Do List!\nCurrent List\n{list}\n(1)Add\n(2)Remove\n(3)Exit")
    choice = int(input("Choice: "))
    if choice < 1 or choice > 3:
        print("Thats not a choice!\n==========================")
    match choice:
        case 1:
            print("--------------------------\nYou chose add!\n(Event name: month/day/year)")
            list.append(input("Event Name And Date: "))
            print('==========================')
        case 2:
            a = int(input("--------------------------\nYou chose remove!\nNumber event you wish to remove: "))
            a -= 1
            list.pop(a)
            print('==========================')
        case 3:
            exit()