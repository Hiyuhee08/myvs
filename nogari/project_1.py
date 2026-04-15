r = float(input("반지름의 길이: "))
h = float(input("높이: "))
circleS = r * r * 3.14
coneS = r * r * 3.14 * h/3
print()
print("원의 넓이: %d㎥" %circleS)
print()
print("원뿔의 넓이: %f㎥" %coneS)


