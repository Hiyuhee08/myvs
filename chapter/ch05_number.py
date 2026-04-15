import random

ai = random.randint(1, 100)
ch = 8


while True:
    hu = int(input("찍기: "))
    ch = ch - 1
    print("목숨: " + str(ch))
    if ch == 0:
        print("you failed!!!!")
        print("Ai's number was %d" %ai)
    elif ai > hu:
        print("up")
    elif ai < hu:
        print("down")
    elif ai == hu:
        print("correct!!")
    continue