import random

win = 0
lose = 0
x = 1

while x < 10001:
    car = random.randint(0,2)
    choice = random.randint(0,2)
    if choice == car:
        lose = lose + 1
    else:
        win = win + 1
    x = x + 1

p = win/100
print('시도횟수 10000번')
print('win = %d' %win)
print('lose = %d' %lose)
print('확률: %f' %p)