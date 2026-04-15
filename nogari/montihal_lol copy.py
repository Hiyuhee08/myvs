import random

n = int(input("얼마나 실행할까욤??: "))
lose = 0
win = 0

for i in range(0 , n):
    car = random.randint(0 , 2)
    goat = random.randint(0 , 2)

    if car == goat:
        lose = lose + 1
    
    else: 
        win = win + 1

pwin = win / n * 100
plose = lose / n * 100

print('시도한 횟수: %d' %n)
print('선택을 바꿨을때 성공 횟수: %d' %win)
print('선택을 바꿨을때 실패 횟수: %d' %lose)
print('이긴 확률: %0.1f' %pwin)
print('진 확률: %0.1f' %plose)

        
