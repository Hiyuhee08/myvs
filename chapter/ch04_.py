import random

h = input("가위바위보중 택 1:")
ai = random.choice(["가위", "바위", "보"])

if h == "가위" :

    if ai =="가위" :
     print("비김")

    if ai =="바위" :
     print("짐")

    if ai =="보" :
     print("이김")


if h == "바위" :

    if ai =="가위" :
     print("이김")

    if ai =="바위" :
     print("비김")

    if ai =="보" :
     print("짐")

if h == "보" :

    if ai =="가위" :
     print("짐")

    if ai =="바위" :
     print("이김")

    if ai =="보" :
     print("비김")
