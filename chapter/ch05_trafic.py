a = 10000

while True:

    if a <= 1000 :
        print("유거지")

        c = input("충전할 거? Y/N: ")

        if c == "Y":
           d = int(input("how much you charge on? "))

           a = a + d
           print("you have %dwon" %a)

        else :
           print("ok 이 거지야")

    else :
        s = input("버스or지하춸: ")
        if s == "버스":
            a = a - 1200
            print("now your money: %d" %a)
     

        elif s == "지하철":
            a = a - 1500
            print("now your money: %d" %a)
     
    


